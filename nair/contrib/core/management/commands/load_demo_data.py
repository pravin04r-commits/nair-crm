"""
Load demo/sample data non-interactively.

The application ships a browser-based demo-data loader, but it is only reachable
while the database has zero users. On a hosted deployment the first admin is
created during the build, which closes that door permanently — and on Render's
free tier there is no shell to open it again.

This command exposes the same loading logic to the command line so a demo
environment can be seeded from the build script.

Usage
-----
    python manage.py load_demo_data
    python manage.py load_demo_data --records 1000
    python manage.py load_demo_data --flush --force

Fixtures are the ones each app declares in its ``demo_data`` attribute, loaded
in the order the apps specify.
"""

import contextlib
import gc
import json
import tempfile
import time
from pathlib import Path

from django.apps import apps as django_apps
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction

from nair.auth.models import User
from nair.contrib.core.views.load_data import inject_timestamps_into_fixture_data


class Command(BaseCommand):
    """Seed the database with the demo dataset shipped in each app."""

    help = "Load demo data (accounts, contacts, leads, opportunities, campaigns)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--records",
            type=int,
            default=150,
            help="Max records per entity file (default: 150). Higher values get slow "
            "on small database instances.",
        )
        parser.add_argument(
            "--flush",
            action="store_true",
            help="Delete all existing users before loading. Required on a database "
            "that already has an admin, otherwise fixture primary keys collide.",
        )
        parser.add_argument(
            "--force",
            action="store_true",
            help="Load even if demo data appears to be present already.",
        )

    # ------------------------------------------------------------------ #
    # helpers
    # ------------------------------------------------------------------ #

    def get_data_files(self):
        """Collect every app's demo fixtures, sorted by their declared order."""
        data_files = []

        for app_config in django_apps.get_app_configs():
            demo_data = getattr(app_config, "demo_data", None)
            if not demo_data:
                continue

            app_path = Path(app_config.path)
            configs = demo_data if isinstance(demo_data, list) else [demo_data]

            for cfg in configs:
                for order, relative_file in cfg.get("files", []):
                    file_path = app_path / relative_file
                    if file_path.exists():
                        data_files.append((order, str(file_path)))
                    else:
                        self.stderr.write(f"  ! missing fixture: {file_path}")

        return [path for _, path in sorted(data_files, key=lambda item: item[0])]

    @contextlib.contextmanager
    def auditlog_suppressed(self):
        """
        Turn off django-auditlog for the duration of the load, if available.

        Degrades to a no-op on any auditlog version that doesn't expose the
        context manager — slower, but never a crash.
        """
        try:
            from auditlog.context import disable_auditlog
        except ImportError:
            self.stdout.write("  (auditlog suppression unavailable — slower load)")
            yield
            return

        self.stdout.write("  (auditlog suppressed for the load)")
        with disable_auditlog():
            yield

    def fixture_models(self, files):
        """Read the `model` label out of each fixture, preserving load order."""
        labels = []
        for path in files:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            if isinstance(data, list) and data:
                label = data[0].get("model")
                if label and label not in labels:
                    labels.append(label)
        return labels

    def flush_demo_tables(self, files):
        """
        Empty every table the fixtures own, plus anything pointing at them.

        A plain ``User.objects.all().delete()`` cannot work here: Account,
        Contact, Lead, Opportunity and ListColumnVisibility all reference the
        user with ``on_delete=PROTECT``, so Django refuses the delete rather
        than cascading. PROTECT is a Django-level rule, not a database one.

        On PostgreSQL, TRUNCATE ... CASCADE clears the target tables and every
        table with a foreign key into them, in one statement and in the right
        order. Other backends fall back to deleting dependants first.
        """
        labels = self.fixture_models(files)
        models = []
        for label in labels:
            try:
                models.append(django_apps.get_model(label))
            except LookupError:
                self.stderr.write(f"  ! unknown model in fixture: {label}")

        if not models:
            self.stdout.write("Nothing to flush.")
            return

        self.stdout.write(f"Flushing {len(models)} table(s) and their dependants...")

        if connection.vendor == "postgresql":
            quoted = ", ".join(
                connection.ops.quote_name(m._meta.db_table) for m in models
            )
            # TRUNCATE needs an ACCESS EXCLUSIVE lock. The previous deploy is
            # still serving traffic during a build, so a request mid-transaction
            # can hold us off. Time out rather than hang the build for minutes.
            try:
                with transaction.atomic():
                    with connection.cursor() as cursor:
                        cursor.execute("SET LOCAL lock_timeout = '45s'")
                        cursor.execute(
                            f"TRUNCATE TABLE {quoted} RESTART IDENTITY CASCADE"
                        )
            except Exception as exc:
                raise CommandError(
                    f"Could not clear demo tables: {type(exc).__name__}: {exc}\n"
                    "If this is a lock timeout, the running instance was busy — "
                    "retry the deploy."
                ) from exc
            self.stdout.write("  cleared via TRUNCATE ... RESTART IDENTITY CASCADE")
            return

        # Portable fallback (SQLite/MySQL local dev): breadth-first walk of
        # incoming relations, deleting the deepest dependants first.
        seen, ordered, queue = set(models), [], list(models)
        while queue:
            model = queue.pop(0)
            for rel in model._meta.related_objects:
                child = rel.related_model
                if child not in seen:
                    seen.add(child)
                    ordered.append(child)
                    queue.append(child)

        for model in reversed(ordered):
            model.objects.all().delete()
        for model in reversed(models):
            model.objects.all().delete()
        self.stdout.write(f"  cleared {len(seen)} table(s) by ordered delete")

    def load_file(self, filename, limit):
        """Load one fixture, truncated to `limit` records and re-timestamped."""
        with open(filename, "r", encoding="utf-8") as handle:
            data = json.load(handle)

        if not isinstance(data, list):
            call_command("loaddata", str(filename), verbosity=0)
            return 1

        subset = data[:limit] if limit else data

        # The shipped fixtures are large (account.json alone is 24 MB / 15k rows)
        # and Render's free tier only has 512 MB. Drop the full parse as soon as
        # the slice is taken so peak memory tracks the subset, not the file.
        if limit and len(data) > limit:
            subset = list(subset)
            del data
            gc.collect()

        inject_timestamps_into_fixture_data(subset)

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False, encoding="utf-8"
        ) as tmp:
            json.dump(subset, tmp, ensure_ascii=False)
            tmp_name = tmp.name

        try:
            call_command("loaddata", tmp_name, verbosity=0)
        finally:
            Path(tmp_name).unlink(missing_ok=True)

        return len(subset)

    # ------------------------------------------------------------------ #
    # entry point
    # ------------------------------------------------------------------ #

    def handle(self, *args, **options):
        limit = options["records"]
        do_flush = options["flush"]
        force = options["force"]

        files = self.get_data_files()
        if not files:
            raise CommandError("No demo fixtures found in any installed app.")

        # Guard against double-loading, which would raise primary key conflicts.
        already_seeded = User.objects.count() > 5
        if already_seeded and not force:
            self.stdout.write(
                self.style.WARNING(
                    f"Database already has {User.objects.count()} users — looks seeded. "
                    "Nothing loaded. Re-run with --flush --force to reload."
                )
            )
            return

        if do_flush:
            self.flush_demo_tables(files)

        self.stdout.write(f"Loading {len(files)} fixture(s), max {limit} records each")

        total = 0
        # settings.AUDITLOG_INCLUDE_ALL_MODELS is True, so every single save
        # fires a signal and writes a second row to the audit table. Over a few
        # thousand fixture records on a small Postgres instance that more than
        # doubles the work for history nobody will ever read. Suppress it for
        # the duration of the load.
        with self.auditlog_suppressed():
            for path in files:
                name = Path(path).name
                started = time.monotonic()
                try:
                    with transaction.atomic():
                        count = self.load_file(path, limit)
                except Exception as exc:
                    raise CommandError(
                        f"Failed while loading '{name}' (previous files kept): "
                        f"{type(exc).__name__}: {exc}"
                    ) from exc
                total += count
                elapsed = time.monotonic() - started
                # Flushed immediately so the build log shows live progress
                # instead of appearing to hang.
                self.stdout.write(
                    f"  + {name:<28} {count:>6} records  ({elapsed:5.1f}s)"
                )
                self.stdout.flush()

        self.stdout.write(
            self.style.SUCCESS(f"Demo data loaded — {total} records across {len(files)} files")
        )
        self.stdout.write(
            "Note: fixtures include a superuser named 'admin'. Its password is not "
            "known, so keep DJANGO_SUPERUSER_USERNAME set to something else "
            "(e.g. 'nairadmin') and log in with that account."
        )

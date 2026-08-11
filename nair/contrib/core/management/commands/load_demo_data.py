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

import gc
import json
import tempfile
from pathlib import Path

from django.apps import apps as django_apps
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from nair.auth.models import User
from nair.contrib.core.views.load_data import inject_timestamps_into_fixture_data


class Command(BaseCommand):
    """Seed the database with the demo dataset shipped in each app."""

    help = "Load demo data (accounts, contacts, leads, opportunities, campaigns)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--records",
            type=int,
            default=500,
            help="Max records per entity file (default: 500). Fixtures ship up to 10000.",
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
            deleted = User.objects.count()
            self.stdout.write(f"Flushing {deleted} existing user(s)...")
            User.objects.all().delete()

        self.stdout.write(f"Loading {len(files)} fixture(s), max {limit} records each")

        total = 0
        for path in files:
            name = Path(path).name
            try:
                with transaction.atomic():
                    count = self.load_file(path, limit)
            except Exception as exc:
                raise CommandError(
                    f"Failed while loading '{name}' (previous files kept): "
                    f"{type(exc).__name__}: {exc}"
                ) from exc
            total += count
            self.stdout.write(f"  + {name:<28} {count:>6} records")

        self.stdout.write(
            self.style.SUCCESS(f"Demo data loaded — {total} records across {len(files)} files")
        )
        self.stdout.write(
            "Note: fixtures include a superuser named 'admin'. Its password is not "
            "known, so keep DJANGO_SUPERUSER_USERNAME set to something else "
            "(e.g. 'nairadmin') and log in with that account."
        )

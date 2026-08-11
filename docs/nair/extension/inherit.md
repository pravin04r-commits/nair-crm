# Nair extension system

The Nair **platform** supports extending installed apps in separate packages without forking target-app migrations or form/view classes. CRM modules (`nair_crm.*`) are common targets; core modules (`nair.contrib.core`, etc.) work the same way.

| Mechanism | Doc | Package | Status |
|-----------|-----|---------|--------|
| **`_inherit_model`** — add DB columns to existing models | [models/inherit.md](./models/inherit.md) | `nair/extension/models/` | Implemented |
| **`_inherit_form`** — extend create/edit forms | [forms/inherit.md](./forms/inherit.md) | `nair/extension/forms/` | Implemented |
| **`_inherit_list`** — extend list views (`NairListView`) | [list/inherit.md](./list/inherit.md) | `nair/extension/list/` | Implemented |
| **`_inherit_card`** — extend card views (`NairCardView`) | [card/inherit.md](./card/inherit.md) | `nair/extension/card/` | Implemented |
| **`_inherit_kanban`** — extend kanban views (`NairKanbanView`) | [kanban/inherit.md](./kanban/inherit.md) | `nair/extension/kanban/` | Implemented |
| **`_inherit_detail`** — extend detail views (`NairDetailView`) | [detail/inherit.md](./detail/inherit.md) | `nair/extension/detail/` | Implemented |
| **`_inherit_filter`** — extend filtersets (`NairFilterSet`) | [filter/inherit.md](./filter/inherit.md) | `nair/extension/filter/` | Implemented |
| **`_inherit_nav`** — extend nav bars (`NairNavView`) | [nav/inherit.md](./nav/inherit.md) | `nair/extension/nav/` | Implemented |

## Package layout

```text
nair/extension/
├── __init__.py           # model API + makemigrations/migrate autodetector patch
├── bootstrap.py          # bootstrap_extensions() — compose all layers (URLconf hook)
├── models/               # _inherit_model (metaclass, migrations, registry)
├── forms/                # _inherit_form (registry, compose, resolve, bootstrap, cache)
├── filter/               # _inherit_filter (registry, compose, resolve, bootstrap, cache)
├── nav/                  # _inherit_nav (registry, compose, resolve, bootstrap, cache)
├── list/                 # _inherit_list (registry, compose, resolve, bootstrap, cache)
├── card/                 # _inherit_card (registry, compose, resolve, bootstrap, cache)
├── kanban/               # _inherit_kanban (registry, compose, resolve, bootstrap, cache)
└── detail/               # _inherit_detail (registry, compose, resolve, bootstrap, cache)
```

Each view/form subpackage includes a **`cache.py`** module (resolver cache + bootstrap fingerprint) with **no imports** of `compose`, `bootstrap`, or `resolve`. That breaks cyclic imports between `registry`, `compose`, `bootstrap`, and `resolve` while keeping behavior unchanged.

## Typical extension app

**CRM example** (`my_lead_extensions`):

```text
my_lead_extensions/
├── apps.py               # AppLauncher; auto_import_modules = ["models", "forms", "filters", "navbars", "lists", ...]
├── models.py             # _inherit_model = "leads.Lead"
├── forms.py              # _inherit_form = "nair_crm.leads.forms.LeadSingleForm"
├── filters.py            # _inherit_filter = "nair_crm.leads.filters.LeadFilter"
├── navbars.py            # _inherit_nav = "nair_crm.leads.views.core.LeadNavbar"
├── lists.py              # _inherit_list = "nair_crm.leads.views.core.LeadListView"
├── cards.py              # _inherit_card = "nair_crm.leads.views.core.LeadCardView"
├── kanbans.py            # _inherit_kanban = "...LeadKanbanView"
├── details.py            # _inherit_detail = "...LeadDetailView"
└── migrations/
```

**Core platform example** (same mechanics; see `nair/extension/*/tests.py`):

```text
# Model: _inherit_model = "core.Department"
# Form:  _inherit_form = "nair.contrib.core.forms.base.HolidayForm"
# List:  _inherit_list = "nair.contrib.core.views.users.UserListView"
# Detail: _inherit_detail = "nair.contrib.core.views.users.UserDetailView"
# Kanban: _inherit_kanban = "nair.contrib.core.views.users.UserKanbanView"
```

```python
# Client local_settings.py only — do not edit nair/settings/base.py or nair_apps.py
INSTALLED_APPS += [
    "my_lead_extensions",  # after target apps (nair_crm.*, core, etc.) is OK
]
```

## Bootstrap

| Layer | When it composes | Entry point |
|-------|------------------|-------------|
| **Models** | Import / `makemigrations` | `ExtensionModelBase` + `NairAutodetector` (no `ready()` hook) |
| **Forms** | Startup + each `get_form_class()` | `apply_form_extensions()` via `bootstrap_extensions()` and `resolve_form_class()` |
| **Filters** | Startup + each `get_filterset_class()` | `apply_filter_extensions()` via `bootstrap_extensions()` and `resolve_filterset_class()` |
| **Nav** | Startup + each navbar HTTP request | `apply_nav_extensions()` via `bootstrap_extensions()` and `NairNavView.as_view()` wrapper |
| **Lists** | Startup + each list HTTP request | `apply_list_extensions()` via `bootstrap_extensions()` and `NairListView.as_view()` wrapper |
| **Cards** | Startup + each card HTTP request | `apply_card_extensions()` + `resolve_card_view_class()` via `NairListView.as_view()` (`NairCardView`) |
| **Kanban** | Startup + each kanban HTTP request | `apply_kanban_extensions()` + `resolve_kanban_view_class()` via `NairListView.as_view()` |
| **Detail** | Startup + each detail HTTP request | `apply_detail_extensions()` + `resolve_detail_view_class()` via `NairDetailView.as_view()` |

**Unified startup** — after all apps are loaded, `nair/urls/project.py` calls:

```python
from nair.extension.bootstrap import bootstrap_extensions

bootstrap_extensions()
```

`bootstrap_extensions()` runs `apply_form_extensions`, `apply_filter_extensions`, `apply_nav_extensions`, `apply_list_extensions`, `apply_card_extensions`, `apply_kanban_extensions`, and `apply_detail_extensions` (all `force=True`).

**Naming:** Under `nair/`, types and functions omit a redundant `Nair` prefix when the import path already provides context — e.g. `ListExtension`, `FormExtension`, `bootstrap_extensions()` (not `NairListExtension`). Framework types such as `NairCoreModel` in `nair.contrib.core` keep their established names.

`CoreConfig.ready()` also invokes all `apply_*_extensions` hooks when `django.apps.ready` is already true; in practice the **URLconf call above** is what matters for extension apps listed after their target apps.

Extension apps may load **after** the apps they extend in `INSTALLED_APPS`; no `nair_apps.py` / `base.py` edits are required.

**Migrations:** `nair/extension/__init__.py` patches `makemigrations` / `migrate` to use `NairAutodetector` so injected model fields generate migrations in the **owning extension app**, not in the target app.

| Layer | Load-order sensitivity |
|-------|-------------------------|
| Form / filter | No — `get_form_class()` / `get_filterset_class()` resolve when called |
| Nav / list / card / kanban / detail | No for authors — per-request `as_view()` wrapper (see [nav/inherit.md](./nav/inherit.md), [list/inherit.md](./list/inherit.md#why-request-time-resolution), [card/inherit.md](./card/inherit.md)) |

Filter panel field options come from `_get_model_fields()` and composed `Meta.exclude` — see [filter/inherit.md](./filter/inherit.md#how-the-filter-panel-uses-your-filterset).

## Registration and cache invalidation

When an extension class is defined (`__init_subclass__`):

| Step | Module | Action |
|------|--------|--------|
| 1 | `metaclass.py` | Build `*ExtensionSpec`, call `register_*_extension()` |
| 2 | `registry.py` | Append spec to `*_EXTENSION_REGISTRY`; invalidate resolver cache (`list`/`kanban`/`detail`: `invalidate_after_registry_change()`; `filter`: `invalidate_all()`) |
| 3 | `metaclass.py` | Call `_compose_registered_target()` → `apply_*_extensions()` when `django.apps.ready` |

`registry.py` does **not** import `compose` or `resolve`. `compose.py` loads `get_*_extensions_for()` via a **lazy import inside** `compose_*_view_class()`. `bootstrap` and `resolve` read/write shared state only through `cache.py` (`RESOLVER_CACHE`, `LAST_FINGERPRINT` / `BOOTSTRAP_APPLIED`).

```text
registry  →  cache          (invalidate only)
bootstrap →  compose → registry   (lazy get_* inside compose)
resolve   →  bootstrap (lazy apply_*)
          →  registry  (COMPOSED_MAP)
          →  cache     (RESOLVER_CACHE)
```

Do not import `nair.extension` from `nair/__init__.py` (risk of `AppRegistryNotReady`).

## Public API (extension authors)

| Layer | Import | Registration class |
|-------|--------|-------------------|
| Model | `from nair.contrib.core.models import NairCoreModel` | Subclass + `_inherit_model = "app_label.Model"` |
| Form | `from nair.extension.forms import FormExtension` | Subclass + `_inherit_form = "module.FormClass"` |
| Filter | `from nair.extension.filter import FilterExtension` | Subclass + `_inherit_filter = "module.FilterClass"` |
| Nav | `from nair.extension.nav import NavExtension` | Subclass + `_inherit_nav = "module.NavbarClass"` |
| List | `from nair.extension.list import ListExtension` | Subclass + `_inherit_list = "module.ListViewClass"` |
| Card | `from nair.extension.card import CardExtension` | Subclass + `_inherit_card = "module.CardViewClass"` |
| Kanban | `from nair.extension.kanban import KanbanExtension` | Subclass + `_inherit_kanban = "module.KanbanViewClass"` |
| Detail | `from nair.extension.detail import DetailExtension` | Subclass + `_inherit_detail = "module.DetailViewClass"` |

Startup (platform — already wired in `nair/urls/project.py`):

```python
from nair.extension.bootstrap import bootstrap_extensions
```

Debug helpers:

```python
from nair.extension.forms import resolve_form_class, print_form_mro, get_form_extensions
from nair.extension.filter import resolve_filterset_class, print_filter_mro, get_filter_extensions
from nair.extension.nav import resolve_nav_view_class, print_nav_view_mro, get_nav_extensions
from nair.extension.list import resolve_list_view_class, print_list_view_mro, get_list_extensions
from nair.extension.card import resolve_card_view_class, print_card_view_mro, get_card_extensions
from nair.extension.kanban import resolve_kanban_view_class, print_kanban_view_mro, get_kanban_extensions
from nair.extension.detail import resolve_detail_view_class, print_detail_view_mro, get_detail_extensions
```

```bash
python manage.py check   # includes form/filter/nav extension check IDs (E001+)
```

## Architecture

See [Plan_NAIR_INHERIT_MIGRATION.md](../../Plan_NAIR_INHERIT_MIGRATION.md) for HR → CRM mapping and design decisions.

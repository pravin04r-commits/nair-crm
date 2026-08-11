Repository coding rules. Add new topics as additional `##` sections below.

---

## Avoid direct Django usage

Nair re-exports common Django APIs under `nair.*` packages so app code has one consistent import path.

**Rule:** If Nair exposes the symbol (see table below), import from Nair. If not, import from Django or the third-party package as usual.

| Situation | Import from |
|-----------|-------------|
| Symbol listed in a Nair package below | `nair.<package>` |
| Symbol not re-exported by Nair | `django.*` (or third-party) |
| Code that implements the re-export | `django.*` only inside the Nair wrapper module |

### Nair import map (use these instead of Django)

#### Database & ORM

| Import from | Instead of | Symbols (common) |
|-------------|------------|------------------|
| `nair.db` | `django.db` | `models`, `transaction`, `connection` |
| `nair.db.models.signals` | `django.db.models.signals` | `post_save`, `pre_save`, `post_delete`, `m2m_changed`, … |
| `nair.db.models` | `django.db.models` | `Q`, `F`, `Count`, `ForeignKey`, … (via `nair.db.models` re-export) |

Details: [docs/nair/contrib/core/models.md](nair/contrib/core/models.md)

#### HTTP, views, URLs

| Import from | Instead of | Symbols (common) |
|-------------|------------|------------------|
| `nair.web` | `django.http` | `HttpResponse`, `JsonResponse`, `QueryDict`, `Http404`, `StreamingHttpResponse`, `HttpNotFound`, `RedirectResponse`, … |
| `nair.shortcuts` | `django.shortcuts` | `redirect`, `render`, `get_object_or_404` |
| `nair.urls` | `django.urls` | `path`, `re_path`, `include`, `reverse`, `reverse_lazy`, `resolve` |

> **Note:** The platform package was renamed from `nair.http` to **`nair.web`**. The old name shadowed Python’s standard-library `http` module when Django management commands ran from inside the `nair/` directory (for example `makemessages`). Update any remaining `from nair.http import …` imports to `from nair.web import …`. Do not keep a `nair/http/` compatibility shim — it would restore the import conflict.

Details: [docs/nair/web/web.md](nair/web/web.md), [docs/nair/shortcuts/shortcuts.md](nair/shortcuts/shortcuts.md), [docs/nair/urls/urls.md](nair/urls/urls.md)

#### Apps, auth, exceptions

| Import from | Instead of | Symbols (common) |
|-------------|------------|------------------|
| `nair.apps` | `django.apps` | `AppLauncher`, `AppConfig`, `apps` (registry) |
| `nair.auth.models` | `django.contrib.auth.models` | `User` (wraps `AUTH_USER_MODEL`) |
| `nair.core.exceptions` | `django.core.exceptions` | `ValidationError`, `PermissionDenied`, `ObjectDoesNotExist`, … |

Details: [docs/nair/apps/apps.md](nair/apps/apps.md), [docs/nair/contrib/core/user_model.md](nair/contrib/core/user_model.md), [docs/nair/core/exceptions.md](nair/core/exceptions.md)

#### Utilities (i18n, time, HTML, text, functional, decorators)

| Import from | Instead of | Symbols (common) |
|-------------|------------|------------------|
| `nair.utils.translation` | `django.utils.translation` | `gettext_lazy`, `gettext`, `ngettext_lazy`, `activate`, `override`, … |
| `nair.utils` or `nair.utils.timezone` | `django.utils.timezone` | `timezone.now()`, `make_aware`, `localtime`, `UTC`, … |
| `nair.utils.html` | `django.utils.html` | `format_html`, `format_html_join`, `escape`, `strip_tags`, `conditional_escape`, … |
| `nair.utils.text` | `django.utils.text` | `slugify`, `Truncator`, `capfirst`, `get_valid_filename`, … |
| `nair.utils.functional` | `django.utils.functional` | `cached_property`, `lazy`, `Promise`, `SimpleLazyObject`, … |
| `nair.utils.decorators` | `django.utils.decorators` + custom | `method_decorator`, `permission_required`, `htmx_required`, `db_initialization`, … |

Details: [docs/nair/utils/translation.md](nair/utils/translation.md), [docs/nair/utils/html.md](nair/utils/html.md), [docs/nair/utils/text.md](nair/utils/text.md), [docs/nair/utils/functional.md](nair/utils/functional.md), [docs/nair/utils/utils.md](nair/utils/utils.md), [docs/nair/utils/decorators.md](nair/utils/decorators.md)

#### Framework types (not Django re-exports — still use Nair)

| Import from | Role |
|-------------|------|
| `nair.contrib.core.models` | `NairCoreModel`, `CompanyFilteredManager`, … |
| `nair.contrib.generics` | `NairListView`, `NairModelForm`, … |
| `nair.menu` | `floating_menu`, `main_section_menu`, … |
| `nair.registry.feature` | `register_model_for_feature`, `FEATURE_REGISTRY` |

When adding a new Nair wrapper, document it under `docs/nair/<package>/` and add a row to the tables above.

### Examples

```python
# ❌ Avoid when Nair re-exports the symbol
from django.db import models, transaction
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.utils.html import format_html
from django.utils.text import slugify
from django.utils.functional import cached_property
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.apps import apps

# ✅ Prefer — Nair import map
from nair.db import models, transaction
from nair.web import HttpResponse
from nair.urls import reverse_lazy
from nair.shortcuts import render, redirect
from nair.utils.translation import gettext_lazy as _
from nair.utils import timezone
from nair.utils.html import format_html, escape
from nair.utils.text import slugify
from nair.utils.functional import cached_property
from nair.core.exceptions import ValidationError
from nair.auth.models import User
from nair.apps import apps, AppLauncher
from nair.utils.decorators import permission_required, htmx_required

# ✅ OK — not wrapped by Nair (use Django directly)
from django.db import IntegrityError, migrations
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import close_old_connections
```

### Still import from Django when Nair does not wrap it

Examples (not exhaustive):

- `LoginRequiredMixin`, `DeleteView`, other CBV bases not re-exported
- `IntegrityError`, `migrations`, `close_old_connections`
- Third-party: `djmoney`, `rest_framework`, Channels, etc.
- Migration files: `from django.db import migrations`

### Exceptions (intentional `django.*` imports)

- **Migrations** — `from django.db import migrations` in `migrations/*.py` only.
- **Early bootstrap** — e.g. `nair/extension/models/metaclass.py` uses Django `Field` only (no `nair.db` at import time) to avoid `AppRegistryNotReady`; see [docs/Plan_NAIR_INHERIT_MIGRATION.md](Plan_NAIR_INHERIT_MIGRATION.md).
- **Re-export implementation** — only the Nair wrapper module (e.g. `nair/db/__init__.py`, `nair/web/__init__.py`) may import the symbol from Django.
- **Gaps** — any symbol not in the Nair package’s `__all__` / docs stays on Django.

### Import order and section comments

Group imports in this order. Use the **exact** section headers below so reviewers and tools can scan files consistently.

| Order | Section header | What goes here |
|-------|----------------|----------------|
| 1 | `# Standard library imports` | `import os`, `from pathlib import Path`, … |
| 2 | `# Third-party imports (Django)` | `django.*` only (symbols **not** re-exported by Nair) |
| 3 | `# Third-party imports (other)` | Optional — `rest_framework`, `djmoney`, `celery`, … |
| 4 | `# First party imports (Nair)` | **Every** `from nair…` / `import nair…` import |
| 5 | `# Local imports` | Same-app modules — relative imports (`.models`, `.forms`) or `nair_crm.*` / client extension apps |

**Mandatory:** Any import whose top-level package is `nair` (`nair.db`, `nair.contrib.*`, `nair_crm` does **not** apply — that is CRM app code, usually under **Local imports**) must appear only under `# First party imports (Nair)`, never under Django or third-party blocks.

Within **stdlib**, **Django**, and **other** sections, sort imports alphabetically by module path.

Within **`# First party imports (Nair)`**, use **two sub-blocks** (do not mix):

| Sub-order | Packages | Notes |
|-----------|----------|--------|
| **1 — Platform** | `nair.apps`, `nair.auth`, `nair.core`, `nair.db`, `nair.web`, `nair.menu`, `nair.registry`, `nair.shortcuts`, `nair.urls`, `nair.utils`, … | Top-level Nair infrastructure — **not** `nair.contrib` |
| **2 — Contrib apps** | `nair.contrib.*` | Always **last** in the Nair block; contrib is a bundle of nair apps (core, generics, mail, …) |

Sort **alphabetically by full module path** inside each sub-block. Typical platform order (all before any `nair.contrib` line):

```text
nair.apps → nair.auth → nair.core → nair.db → nair.web → nair.menu
→ nair.registry → nair.shortcuts → nair.urls → nair.utils → …
```

#### Example (correct)

```python
# Standard library imports
import json
import logging

# Third-party imports (Django)
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import IntegrityError
from django.views.generic import View

# Third-party imports (other)
from djmoney.models.fields import MoneyField

# First party imports (Nair)
from nair.apps import apps
from nair.auth.models import User
from nair.db import models, transaction
from nair.web import HttpResponse
from nair.shortcuts import redirect, render
from nair.urls import reverse_lazy
from nair.utils import timezone
from nair.utils.decorators import permission_required
from nair.utils.translation import gettext_lazy as _
from nair.contrib.core.models import NairCoreModel
from nair.contrib.generics.views import NairListView

# Local imports
from .models import Lead
```

#### Anti-pattern (wrong)

```python
# Third-party imports (Django)
from django.contrib.auth.mixins import LoginRequiredMixin
from nair.db import transaction  # ❌ nair.* must not be in Django block

# First party imports (Nair)
from nair.contrib.generics.views import NairListView  # ❌ contrib before platform
from nair.db import models
```

Use `# First party imports (Nair)` (not `First party / Nair` or other variants) in new and touched files.

See also [.claude/rules/nair-coding-style.md](../.claude/rules/nair-coding-style.md).

### Reviewer checklist

- [ ] All `nair.*` imports are under `# First party imports (Nair)` only.
- [ ] Within First party: platform (`nair.db`, `nair.auth`, `nair.web`, …) before `nair.contrib.*`.
- [ ] Django block contains only `django.*` (and no `nair.*`).
- [ ] Database: `models`, `transaction`, `connection`, and model signals use `nair.db` / `nair.db.models.signals`.
- [ ] HTTP/views: responses and shortcuts use `nair.web` / `nair.shortcuts` when listed above.
- [ ] URLs: `path`, `reverse`, `reverse_lazy` use `nair.urls`.
- [ ] i18n / time / HTML / text / functional / decorators: use `nair.utils.translation`, `nair.utils.timezone` (or `from nair.utils import timezone`), `nair.utils.html`, `nair.utils.text`, `nair.utils.functional`, `nair.utils.decorators`.
- [ ] User model and registry: `nair.auth.models.User`, `nair.apps.apps` — not `django.contrib.auth.models.User`.
- [ ] Exceptions: `nair.core.exceptions` — not `django.core.exceptions` for re-exported types.
- [ ] Re-raised exceptions use `raise NewError(...) from exc` when translating caught errors (see [Exception chaining](#exception-chaining-raise--from)).
- [ ] `@cached_property` values are read via accessor methods or explicit resolution — not passed as descriptors into ORM filters (see [`@cached_property` on views](#cached_property-on-views)).
- [ ] New direct `django.*` imports are justified (not in Nair map) or documented.

---

## Exception chaining (`raise ... from`)

When handling a caught exception and raising a different one (validation error, `HttpNotFound`, `ValueError`, serializer error), chain the cause:

```python
except ValueError as exc:
    raise forms.ValidationError(_("Invalid JSON file.")) from exc
```

Do **not** swallow the original exception unless the handler fully recovers. Details and examples: [docs/nair/core/exceptions.md](docs/nair/core/exceptions.md#exception-chaining-raise--from).

---

## `@cached_property` on views

`nair.utils.functional.cached_property` (re-export of Django’s helper) caches a **computed value** on the instance. The attribute name is not the value itself.

```python
@cached_property
def get_company_for_user(self):
    return self.request.active_company or Company.objects.filter(...).first()

def company_for_user(self):
    """Return the resolved company (or None)."""
    return self.get_company_for_user
```

| Pattern | Guidance |
|---------|----------|
| ORM filters / FK assignment | `company = self.company_for_user()` then `if company is not None:` |
| Boolean tests | Prefer `if company is not None:` over `if company:` when pylint W0125 flags constant-test false positives on ternaries |
| Currency / display fallbacks | Initialize default, then assign inside `if company is not None:` |

Example (forecast views): [docs/nair_crm/forecast/forecast_type_tab.md](docs/nair_crm/forecast/forecast_type_tab.md#forecasttypetabmixin--cached-context-accessors).

---

## Naming

Conventions for **functions**, **classes**, and **variables**. Follow PEP 8 unless a rule below overrides it.

**Related docs**

- Import map and section headers: [Avoid direct Django usage](#avoid-direct-django-usage) (same file)
- Extension system: [docs/nair/extension/inherit.md](docs/nair/extension/inherit.md)
- ORM / `nair.db`: [docs/nair/contrib/core/models.md](docs/nair/contrib/core/models.md)
- Commit format: [CLAUDE.md](CLAUDE.md) (`[ADD/FIX/UPDT/REMOVE] SECTION: description`)

### General Python style

| Kind | Style | Example |
|------|--------|---------|
| **Classes** | `PascalCase` | `LeadListView`, `FormExtension` |
| **Functions / methods** | `snake_case` | `resolve_list_view_class`, `bootstrap_extensions` |
| **Variables / attributes** | `snake_case` | `target_path`, `composed_map` |
| **Constants** | `UPPER_SNAKE_CASE` | `LIST_EXTENSION_REGISTRY`, `FORM_COMPOSED_MAP` |
| **Modules / packages** | `snake_case` | `metaclass.py`, `nair_crm` |
| **Private (module)** | Leading `_` | `_patch_migration_autodetectors` |
| **Django apps** | `snake_case` package name | `my_lead_extensions`, `nair_crm.leads` |

Avoid abbreviations unless they are domain-standard (`pk`, `fk`, `url`, `htmx`).

### The `Nair` prefix — when to use it

The package is already named `nair`. **Do not repeat `Nair` in every symbol** inside `nair/` when the import path or base class already makes the context clear.

#### Omit redundant `Nair` (preferred inside `nair/`)

Use short, domain-specific names:

| Do | Do not |
|----|--------|
| `ListExtension` | `NairListExtension` |
| `DetailExtension` | `NairDetailExtension` |
| `FormExtension` | `NairFormExtension` |
| `bootstrap_extensions()` | `bootstrap_nair_extensions()` |
| `_is_list_extension` | `_is_nair_list_extension` |
| `_is_form_extension` | `_is_nair_form_extension` |
| `apply_list_extensions()` | `apply_nair_list_extensions()` |

#### Keep `Nair` for established framework types

These names are public API across apps and templates. **Do not rename** for consistency with generics, core, and docs:

| Keep as-is | Role |
|------------|------|
| `NairCoreModel` | Base model (`nair.contrib.core`) |
| `NairListView`, `NairDetailView`, … | Generic CBVs (`nair.contrib.generics`) |
| `NairModelForm`, `NairFormMixin` | Form stack |
| `NairFilterSet` | Filters |
| `NairUser` | Auth user model |

**Rule of thumb:** If the symbol lives in `nair.contrib.*` and is imported by many CRM apps, it likely keeps the `Nair` prefix. If it lives in `nair.extension.*` or other internal platform code added for extensions, prefer the short name.

#### Client / third-party extension apps

Extension apps (e.g. `my_lead_extensions`) sit **outside** `nair/`:

- **Classes:** describe the target + role — `LeadListExtension`, `LeadSingleFormExtension`, `LeadExtension` (model).
- **Do not** prefix every class with `Nair` — the app is already Nair-specific.
- **Functions:** `snake_case` helpers — `_clean_industry_code_value`, `_make_industry_optional` (module-private with `_`).

### Classes

#### Views and forms (CRM modules)

```python
# Good — matches nair_crm patterns
class LeadListView(LoginRequiredMixin, NairListView):
    ...

class LeadSingleForm(NairModelForm):
    ...
```

#### Extension registration classes

Subclass the platform base and set the registration attribute on the class body:

```python
from nair.extension.list import ListExtension

class LeadListExtension(ListExtension):
    _inherit_list = "nair_crm.leads.views.core.LeadListView"
    columns_insert = [("industry", "industry_code")]
```

```python
# Kanban — see docs/nair/extension/kanban/inherit.md
from nair.extension.kanban import KanbanExtension

class LeadKanbanExtension(KanbanExtension):
    _inherit_kanban = "nair_crm.leads.views.core.LeadKanbanView"
```

```python
# Detail — see docs/nair/extension/detail/inherit.md
from nair.extension.detail import DetailExtension

class LeadDetailExtension(DetailExtension):
    _inherit_detail = "nair_crm.leads.views.core.LeadDetailView"
```

```python
from nair.extension.forms import FormExtension

class LeadSingleFormExtension(FormExtension):
    _inherit_form = "nair_crm.leads.forms.LeadSingleForm"
```

```python
from nair.extension.filter import FilterExtension

class LeadFilterExtension(FilterExtension):
    _inherit_filter = "nair_crm.leads.filters.LeadFilter"
    search_fields_append = ["industry_code"]
```

```python
from nair.extension.nav import NavExtension

class LeadNavbarExtension(NavExtension):
    _inherit_nav = "nair_crm.leads.views.core.LeadNavbar"
    column_selector_exclude_fields_append = ["industry_code"]
```

```python
from nair.contrib.core.models import NairCoreModel

class LeadExtension(NairCoreModel):
    _inherit_model = "leads.Lead"
```

#### Composed runtime classes

Platform-generated classes may carry **marker attributes** (do not use these names on hand-written classes):

| Attribute | Meaning |
|-----------|---------|
| `__nair_list_composed__` | Composed list view |
| `__nair_list_path__` | Original list view import path |
| `__wrapped_list_view__` | Core list view behind composed list |
| `__nair_kanban_composed__` | Composed kanban view |
| `__nair_kanban_path__` | Original kanban view import path |
| `__wrapped_kanban_view__` | Core kanban view behind composed kanban |
| `__nair_detail_composed__` | Composed detail view |
| `__nair_detail_path__` | Original detail view import path |
| `__wrapped_detail_view__` | Core detail view behind composed detail |
| `__nair_composed__` | Composed form |
| `__nair_form_path__` | Original form import path |
| `__nair_filter_path__` | Original filterset import path |
| `__wrapped_filter__` | Core filterset behind composed filter |
| `__nair_nav_composed__` | Composed nav view |
| `__nair_nav_path__` | Original nav view import path |
| `__wrapped_nav_view__` | Core nav view behind composed nav |

#### App config

```python
class MyLeadExtensionsConfig(AppLauncher):  # PascalCase + Config suffix
    name = "my_lead_extensions"
```

### Functions

| Rule | Example |
|------|---------|
| **Verbs** for actions | `apply_list_extensions`, `resolve_form_class`, `compose_list_view_class` |
| **get_** for accessors | `get_list_extensions`, `get_form_extensions`, `get_filter_extensions` |
| **get_filterset_class** on list views | Resolves composed filterset (`LeadFilterExtended`) |
| **is_ / has_** for booleans | `is_composed_view`, checks in validators |
| **setup_*_extension** for extension hooks | `setup_list_view_extension`, `setup_nav_view_extension`, `setup_filter_extension` |
| **clean_<field>** on forms | `clean_industry_code` |
| **No** `Nair` in new platform helpers under `nair/extension/` | `bootstrap_extensions()` not `bootstrap_nair_extensions()` |

Module-level “script” helpers in extension apps may use a leading `_` if not part of the public API.

### Variables and attributes

#### Registration and hook attributes (extensions)

Use the **declared hook names** exactly — the metaclass reads these class attributes:

| Mechanism | Registration key | Hook examples |
|-----------|------------------|---------------|
| Model | `_inherit_model` | field names on class body |
| Form | `_inherit_form` | `field_order_insert`, `step_fields_append`, `fields_append` |
| Filter | `_inherit_filter` | `exclude_append` (filter panel dropdown), `search_fields_append`, `fields_append` |
| Nav | `_inherit_nav` | `actions_append`, `custom_view_type_update`, `column_selector_exclude_fields_append` |
| List | `_inherit_list` | `columns_insert`, `bulk_update_fields_append` |

Optional on extension classes:

- `_extension_priority` — `int`, lower runs earlier in merge order.

#### Django model / view conventions

| Use | Name |
|-----|------|
| Model Meta | `class Meta:` with `verbose_name`, `ordering` |
| Managers | `objects` (company-filtered), `all_objects` (unfiltered) |
| Owner filtering | `OWNER_FIELDS = ["lead_owner"]` |
| URL names | `snake_case` — `lead_list`, `lead_detail` |
| `app_name` | package segment — `leads`, `opportunities` |

#### Registries and maps (platform)

`UPPER_SNAKE_CASE` for module-level registries:

- `LIST_EXTENSION_REGISTRY`, `LIST_COMPOSED_MAP`
- `FORM_EXTENSION_REGISTRY`, `FORM_COMPOSED_MAP`
- `INJECTION_MAP` (model field injection)

#### Request / instance state

`snake_case` on `self` — `self.request`, `self.object`, `self.columns`.

### Import paths and string references

Extension `_inherit_*` values are **full dotted paths** to an existing class:

```python
_inherit_list = "nair_crm.leads.views.core.LeadListView"
_inherit_form = "nair_crm.leads.forms.LeadSingleForm"
_inherit_model = "leads.Lead"  # app_label.ModelName for models only
```

- Use the real module path from the codebase (MCP `search_codebase` / `get_url_map` before guessing).
- Model `_inherit_model` uses `"app_label.ModelName"`, not the full module path.

### Naming — reviewer checklist

- [ ] New code under `nair/extension/` avoids redundant `Nair*` on classes and functions.
- [ ] Public framework types in `nair.contrib.*` keep existing `Nair*` names.
- [ ] Extension apps use `*Extension` class names and `_inherit_model` / `_inherit_form` / `_inherit_list`.
- [ ] Functions and variables are `snake_case`; constants are `UPPER_SNAKE_CASE`.
- [ ] No new `NairNair*` or duplicated prefix typos.
- [ ] Client-only apps are registered via `local_settings.py` (`INSTALLED_APPS += [...]`), not by editing `nair/settings/base.py` unless you are core maintainers.

### Naming — examples

```python
# Platform (nair/extension/bootstrap.py)
def bootstrap_extensions() -> None: ...

# Platform (nair/extension/list/metaclass.py)
class ListExtension: ...

# CRM view (nair_crm)
class LeadListView(LoginRequiredMixin, NairListView): ...

# Client extension (my_lead_extensions/lists.py)
class LeadListExtension(ListExtension):
    _inherit_list = "nair_crm.leads.views.core.LeadListView"
```

When in doubt: **match the nearest existing file in the same package**, then check [docs/nair/extension/inherit.md](docs/nair/extension/inherit.md).

---

_Add further rule sections here as `## <Topic>` (e.g. Views, Migrations). See also [Avoid direct Django usage](#avoid-direct-django-usage)._

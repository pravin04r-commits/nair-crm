# Forms package init (`nair_generics/forms/__init__.py`)

## Purpose

`nair_generics/forms/__init__.py` is the package export hub for generic forms.

It re-exports form classes from internal submodules so callers can import from a single namespace:

```python
from nair_generics.forms import NairModelForm, NairMultiStepForm, PhoneField
```

instead of importing each submodule directly.

---

## What this file does

The module imports and re-exports from internal submodules:

- `nair_generics.forms.constants` — `NAIR_FORM_EXCLUDE`
- `nair_generics.forms.generics` — helper/config forms and widgets
- `nair_generics.forms.multi_step` — `NairMultiStepForm`
- `nair_generics.forms.single_step` — `NairModelForm`

This exposes:

- `NairModelForm` (single-step base form)
- `NairMultiStepForm` (wizard/multi-step base form)
- `NAIR_FORM_EXCLUDE` (core field exclude list)
- `PhoneWidget` — country-code Select2 + number input widget
- `PhoneField` — `MultiValueField` that compresses to `+XX NNNNNN` in a CharField
- generic helper forms from `generics.py` (e.g., settings/selection/helper forms)

---

## `NAIR_FORM_EXCLUDE`

Defined in `nair_generics/forms/constants.py` and re-exported here:

```python
NAIR_FORM_EXCLUDE = [
    "company",
    "is_active",
    "created_at",
    "updated_at",
    "created_by",
    "updated_by",
    "additional_info",
]
```

These are `NairCoreModel` audit/tenant fields that should not appear on
create/edit forms.

`NairModelForm.__init_subclass__` reads this list automatically and merges it
into every subclass `Meta.exclude` at class definition time — child forms do not
need to reference this constant directly.

It lives in `constants.py` (a leaf module with no internal imports) so both
`single_step.py` and any other module can import it without circular dependency.

---

## Why this pattern is used

Benefits:

- simpler import paths for app code
- consistent API surface for generic form consumers
- easier migration/refactor of internal module layout without changing all import sites

Trade-offs:

- wildcard exports can obscure exact symbol origin
- possible naming collisions if multiple submodules export same symbol names

---

## Typical usage patterns

### Aggregated import from package

```python
from nair_generics.forms import NairModelForm, NairMultiStepForm
```

### Direct import when explicit origin is preferred

```python
from nair_generics.forms.single_step import NairModelForm
from nair_generics.forms.multi_step import NairMultiStepForm
```

Both are valid; package-level import is mainly for convenience.

---

## Relationship to form architecture

This `__init__.py` sits above three form layers:

- `single_step.py`: base form behavior for normal forms (`NairModelForm`)
- `multi_step.py`: step-wise/wizard behavior (`NairMultiStepForm`)
- `generics.py`: helper/config forms used by generic views

By exporting all of them, the package becomes a single entry point for form classes used across `nair_generics.views`.

---

## Maintenance guidance

When adding a new commonly used form in forms submodules:

1. define/export it in its module,
2. ensure module is included here (already true for the three core modules),
3. verify there are no name collisions with existing wildcard exports.

If collision risk exists, consider moving to explicit `__all__` declarations in submodules.

---

## Summary

`nair_generics/forms/__init__.py` is a convenience aggregation layer that re-exports forms from core submodules, enabling clean package-level imports and a unified public interface for Nair generic form classes.

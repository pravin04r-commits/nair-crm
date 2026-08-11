# Nair functional utilities (`nair.utils.functional`)

## Purpose

`nair/utils/functional.py` is a thin wrapper around Django’s `django.utils.functional` helpers.

It exists so app code can keep one standard import path:

- instead of `from django.utils.functional import cached_property, lazy, …`
- use `from nair.utils.functional import cached_property, lazy, …`

This matches the pattern used by `nair.utils.translation`, `nair.utils.html`, and `nair.utils.text`.

---

## Module layout

```text
nair/utils/
└── functional.py   # re-exports django.utils.functional helpers
```

This page is `docs/nair/utils/functional.md`.

---

## What it re-exports

`nair.utils.functional` re-exports these names from `django.utils.functional`:

- `LazyObject`
- `Promise`
- `SimpleLazyObject`
- `cached_property`
- `classproperty`
- `empty`
- `keep_lazy`
- `keep_lazy_text`
- `lazy`
- `lazystr`
- `partition`

---

## Common usage

```python
from nair.utils.functional import cached_property, lazy, Promise

class MyView:
    @cached_property
    def related_list_config(self):
        return {...}
```

`cached_property` is widely used on Nair list/detail views for computed config. See also [coding_rule.md](../../coding_rule.md) guidance on `@cached_property` on views.

---

## Coding rule

If Nair re-exports the symbol, import from `nair.utils.functional` — not `django.utils.functional`.

See [coding_rule.md](../../coding_rule.md) and the package overview in [utils.md](./utils.md).

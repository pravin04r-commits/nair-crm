# Nair HTML utilities (`nair.utils.html`)

## Purpose

`nair/utils/html.py` is a thin wrapper around Django’s `django.utils.html` helpers.

It exists so app code can keep one standard import path:

- instead of `from django.utils.html import format_html, escape, …`
- use `from nair.utils.html import format_html, escape, …`

This matches the pattern used by `nair.utils.translation` and `nair.utils.timezone`.

---

## Module layout

```text
nair/utils/
└── html.py   # re-exports django.utils.html functions
```

This page is `docs/nair/utils/html.md`.

---

## What it re-exports

`nair.utils.html` re-exports these names from `django.utils.html`:

- `avoid_wrapping`
- `conditional_escape`
- `escape`
- `escapejs`
- `format_html`
- `format_html_join`
- `html_safe`
- `json_script`
- `linebreaks`
- `strip_spaces_between_tags`
- `strip_tags`
- `urlize`

---

## Common usage

```python
from nair.utils.html import format_html, format_html_join, escape

html = format_html('<span class="badge">{}</span>', label)

joined = format_html_join(
    " ",
    "{}",
    ((chip,) for chip in chips),
)
```

Use `format_html` / `format_html_join` when building Safe HTML in models, views, or templatetags (for example user chips in `display_tags.py`, `get_avatar_with_name()` on `NairUser`).

---

## Coding rule

If Nair re-exports the symbol, import from `nair.utils.html` — not `django.utils.html`.

See [coding_rule.md](../../coding_rule.md) and the package overview in [utils.md](./utils.md).

# Nair text utilities (`nair.utils.text`)

## Purpose

`nair/utils/text.py` is a thin wrapper around Django’s `django.utils.text` helpers.

It exists so app code can keep one standard import path:

- instead of `from django.utils.text import slugify, …`
- use `from nair.utils.text import slugify, …`

This matches the pattern used by `nair.utils.translation`, `nair.utils.timezone`, and `nair.utils.html`.

---

## Module layout

```text
nair/utils/
└── text.py   # re-exports django.utils.text functions
```

This page is `docs/nair/utils/text.md`.

---

## What it re-exports

`nair.utils.text` re-exports these names from `django.utils.text`:

- `Truncator`
- `camel_case_to_spaces`
- `capfirst`
- `compress_sequence`
- `compress_string`
- `get_text_list`
- `get_valid_filename`
- `normalize_newlines`
- `phone2numeric`
- `slugify`
- `smart_split`
- `unescape_string_literal`
- `wrap`

---

## Common usage

```python
from nair.utils.text import slugify, Truncator, capfirst

name = slugify("My Report Title")  # "my-report-title"
```

Used across import/export, upload path generation, charts, and group-by views.

---

## Coding rule

If Nair re-exports the symbol, import from `nair.utils.text` — not `django.utils.text`.

See [coding_rule.md](../../coding_rule.md) and the package overview in [utils.md](./utils.md).

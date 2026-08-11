# NOTICE

## Attribution

**N.A.I.R. Solutions CRM** is a modified distribution of **Horilla CRM**, an open
source CRM published by Cybrosys Technologies / the Horilla project.

- Upstream project: Horilla CRM — https://github.com/horilla/horilla-crm
- Upstream website: https://www.horilla.com
- Upstream licence: GNU Lesser General Public License, version 2.1 (LGPL-2.1)

Copyright in the original work remains with the original authors. The full
licence text is preserved unmodified in [`LICENSE`](./LICENSE).

## Statement of changes

As required by section 2(a) of the LGPL-2.1, the following changes were made by
N.A.I.R. Solutions to the original work.

**Date of modification:** 11 August 2026
**Base version:** Horilla CRM 1.13.4 (`master`, commit fetched 11 Aug 2026)

| Area | Change |
| --- | --- |
| Python packages | `horilla/` renamed to `nair/`; `horilla_crm/` renamed to `nair_crm/` |
| Identifiers | All `Horilla*` class names, `horilla_*` modules and `HORILLA_*` constants renamed to the `Nair*` / `nair_*` / `NAIR_*` equivalents |
| Branding | Product name changed to "N.A.I.R. Solutions CRM" throughout the user interface |
| Assets | Logo, wordmark, favicons and error-page artwork replaced with N.A.I.R. Solutions artwork |
| URLs | References to `horilla.com` and the upstream GitHub repository replaced with N.A.I.R. Solutions endpoints (except in this file, which retains them for attribution) |
| Settings | Added `nair/settings/deploy.py` with environment-driven production overrides |
| Deployment | Added `render.yaml`, `render-build.sh`, `.python-version` and `DEPLOY.md` for Render deployment |
| Translations | `.po` catalogues updated to reflect the renamed identifiers |

No functional changes were made to the application's business logic.

## Your obligations under LGPL-2.1

If you distribute this software — including running it as a hosted service that
users interact with, if you also hand out the code — you must:

1. **Keep `LICENSE` and this `NOTICE.md` intact.** Removing the attribution is a
   licence violation, not a branding decision.
2. **Make source available.** Anyone who receives the software is entitled to the
   corresponding source of the LGPL-licensed portions, including your
   modifications to them.
3. **Not claim sole authorship.** N.A.I.R. Solutions may present this as its
   product and its customisation, but not as software it wrote from scratch.
4. **Not use the "Horilla" name or logo as your branding.** Trademark is separate
   from copyright: the licence lets you reuse the code, it does not grant rights
   to the upstream name or marks. Removing Horilla branding (as done here) is
   both permitted and appropriate. Referring to the origin factually, as this
   file does, is also permitted.

Suggested public phrasing:

> N.A.I.R. Solutions CRM is built on Horilla CRM, an open source project licensed
> under LGPL-2.1, customised and deployed by N.A.I.R. Solutions.

## Third-party components

This project depends on the packages listed in `requirements.txt`, each governed
by its own licence (Django — BSD-3-Clause; Channels — BSD-3-Clause; and others).
Their licences are not superseded by this notice.

## Disclaimer

This summary is provided for convenience and is not legal advice. Confirm your
obligations with a qualified lawyer before distributing this software or offering
it commercially.

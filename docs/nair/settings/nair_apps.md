# `nair_apps.py`

## 🎯 Purpose

This file extends `INSTALLED_APPS` beyond what is defined in `base.py`.

It does:
- imports `INSTALLED_APPS` from `nair.settings.base`
- appends Nair/CRM app packages (accounts, contacts, leads, etc.)

## What it adds (current)

It extends with:
- `nair_crm.accounts`
- `nair_crm.contacts`
- `nair_crm.leads`
- `nair_crm.scoring_rules`
- `nair_crm.campaigns`
- `nair_crm.opportunities`
- `nair_crm.forecast`
- `booking`

`booking` is documented in [../contrib/booking/booking.md](../contrib/booking/booking.md).

## When it runs

It is loaded automatically when:
- Django imports `nair.settings.__init__`
- that file imports `nair.settings.nair_apps`

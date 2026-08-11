"""
init file for core forms. This file can be used to import all the forms in the core app, so that they can be easily imported in other apps using from nair.contrib.core.forms import *
"""

from nair.contrib.core.forms.base import (
    FiscalYearForm,
    HolidayForm,
    BusinessHourForm,
    BusinessHourHolidayForm,
    RegionalFormattingForm,
    ChangePasswordForm,
)
from nair.contrib.core.forms.shift_hour import ShiftHourForm

from nair.contrib.core.forms.users import (
    UserFormClass,
    UserFormSingle,
    UserFormClassSingle,
    ChangeUserCompanyForm,
)

from nair.contrib.core.forms.currency import (
    CurrencyForm,
    ConversionRateForm,
    DatedConversionRateForm,
)

from nair.contrib.core.forms.company import (
    CompanyMultistepFormClass,
    CompanyFormClass,
    CompanyFormClassSingle,
)

from nair.contrib.core.forms.permission import (
    AddUsersToRoleForm,
    AddSuperUsersForm,
)

__all__ = [
    # Base forms
    "FiscalYearForm",
    "HolidayForm",
    "BusinessHourForm",
    "BusinessHourHolidayForm",
    "ShiftHourForm",
    "RegionalFormattingForm",
    "ChangePasswordForm",
    "ChangeUserCompanyForm",
    # Currency forms
    "CurrencyForm",
    "ConversionRateForm",
    "DatedConversionRateForm",
    # User forms
    "UserFormClass",
    "UserFormSingle",
    "UserFormClassSingle",
    # Company forms
    "CompanyMultistepFormClass",
    "CompanyFormClass",
    "CompanyFormClassSingle",
    # Permission forms
    "AddUsersToRoleForm",
    "AddSuperUsersForm",
]

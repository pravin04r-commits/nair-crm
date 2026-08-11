from django.db import migrations

TABLE_RENAMES = [
    # ================= CORE =================
    ("nair_core_activetab", "core_activetab"),
    ("nair_core_businesshour", "core_businesshour"),
    ("nair_core_company", "core_company"),
    ("nair_core_customerrole", "core_customerrole"),
    ("nair_core_datedconversionrate", "core_datedconversionrate"),
    ("nair_core_department", "core_department"),
    ("nair_core_detailfieldvisibility", "core_detailfieldvisibility"),
    ("nair_core_exportschedule", "core_exportschedule"),
    ("nair_core_fieldpermission", "core_fieldpermission"),
    ("nair_core_fiscalyear", "core_fiscalyear"),
    ("nair_core_fiscalyearinstance", "core_fiscalyearinstance"),
    ("nair_core_holiday", "core_holiday"),
    ("nair_core_holiday_specific_users", "core_holiday_specific_users"),
    ("nair_core_nairattachment", "core_nairattachment"),
    ("nair_core_nairuser", "core_nairuser"),
    ("nair_core_nairuser_groups", "core_nairuser_groups"),
    ("nair_core_nairuser_user_permissions", "core_nairuser_user_permissions"),
    ("nair_core_importhistory", "core_importhistory"),
    ("nair_core_kanbangroupby", "core_kanbangroupby"),
    ("nair_core_listcolumnvisibility", "core_listcolumnvisibility"),
    ("nair_core_multiplecurrency", "core_multiplecurrency"),
    ("nair_core_partnerrole", "core_partnerrole"),
    ("nair_core_period", "core_period"),
    ("nair_core_pinnedview", "core_pinnedview"),
    ("nair_core_quarter", "core_quarter"),
    ("nair_core_quickfilter", "core_quickfilter"),
    ("nair_core_recentlyviewed", "core_recentlyviewed"),
    ("nair_core_recyclebin", "core_recyclebin"),
    ("nair_core_recyclebinpolicy", "core_recyclebinpolicy"),
    ("nair_core_role", "core_role"),
    ("nair_core_role_permissions", "core_role_permissions"),
    ("nair_core_savedfilterlist", "core_savedfilterlist"),
    ("nair_core_teamrole", "core_teamrole"),
    ("nair_core_timelinespanby", "core_timelinespanby"),
    # ================= ACTIVITY =================
    ("nair_activity_activity", "activity_activity"),
    ("nair_activity_activity_assigned_to", "activity_activity_assigned_to"),
    ("nair_activity_activity_participants", "activity_activity_participants"),
    # ================= AUTOMATIONS =================
    ("nair_automations_automationcondition", "automations_automationcondition"),
    ("nair_automations_automationrunlog", "automations_automationrunlog"),
    ("nair_automations_nairautomation", "automations_nairautomation"),
    (
        "nair_automations_nairautomation_also_sent_to",
        "automations_nairautomation_also_sent_to",
    ),
    # ================= CADENCES =================
    ("nair_cadences_cadence", "cadences_cadence"),
    ("nair_cadences_cadencecondition", "cadences_cadencecondition"),
    ("nair_cadences_cadencefollowup", "cadences_cadencefollowup"),
    # ================= CALENDAR =================
    ("nair_calendar_customcalendar", "calendar_customcalendar"),
    ("nair_calendar_customcalendarcondition", "calendar_customcalendarcondition"),
    ("nair_calendar_googlecalendarconfig", "calendar_googlecalendarconfig"),
    ("nair_calendar_googleintegrationsetting", "calendar_googleintegrationsetting"),
    ("nair_calendar_useravailability", "calendar_useravailability"),
    ("nair_calendar_usercalendarpreference", "calendar_usercalendarpreference"),
    # ================= DASHBOARD =================
    ("nair_dashboard_componentcriteria", "dashboard_componentcriteria"),
    ("nair_dashboard_dashboard", "dashboard_dashboard"),
    ("nair_dashboard_dashboard_favourited_by", "dashboard_dashboard_favourited_by"),
    ("nair_dashboard_dashboardcomponent", "dashboard_dashboardcomponent"),
    ("nair_dashboard_dashboardfolder", "dashboard_dashboardfolder"),
    (
        "nair_dashboard_dashboardfolder_favourited_by",
        "dashboard_dashboardfolder_favourited_by",
    ),
    ("nair_dashboard_defaulthomelayoutorder", "dashboard_defaulthomelayoutorder"),
    # ================= DUPLICATES =================
    ("nair_duplicates_duplicaterule", "duplicates_duplicaterule"),
    ("nair_duplicates_duplicaterulecondition", "duplicates_duplicaterulecondition"),
    ("nair_duplicates_matchingrule", "duplicates_matchingrule"),
    ("nair_duplicates_matchingrulecriteria", "duplicates_matchingrulecriteria"),
    # ================= KEYS =================
    ("nair_keys_shortcutkey", "keys_shortcutkey"),
    # ================= MAIL =================
    ("nair_mail_nairmail", "mail_nairmail"),
    ("nair_mail_nairmailattachment", "mail_nairmailattachment"),
    ("nair_mail_nairmailconfiguration", "mail_nairmailconfiguration"),
    ("nair_mail_nairmailtemplate", "mail_nairmailtemplate"),
    # ================= NOTIFICATIONS =================
    ("nair_notifications_notification", "notifications_notification"),
    (
        "nair_notifications_notificationtemplate",
        "notifications_notificationtemplate",
    ),
    # ================= REPORTS =================
    ("nair_reports_report", "reports_report"),
    ("nair_reports_report_shared_with", "reports_report_shared_with"),
    ("nair_reports_reportfolder", "reports_reportfolder"),
    # ================= THEME =================
    ("nair_theme_companytheme", "theme_companytheme"),
    ("nair_theme_naircolortheme", "theme_naircolortheme"),
]


def rename_tables(apps, schema_editor):
    connection = schema_editor.connection
    existing_tables = connection.introspection.table_names()

    for old, new in TABLE_RENAMES:
        if old in existing_tables:
            schema_editor.execute(f'ALTER TABLE "{old}" RENAME TO "{new}";')


def reverse_rename_tables(apps, schema_editor):
    connection = schema_editor.connection
    existing_tables = connection.introspection.table_names()

    for old, new in TABLE_RENAMES:
        if new in existing_tables:
            schema_editor.execute(f'ALTER TABLE "{new}" RENAME TO "{old}";')


class Migration(migrations.Migration):

    dependencies = []

    operations = [
        migrations.RunPython(rename_tables, reverse_rename_tables),
    ]

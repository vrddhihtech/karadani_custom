app_name = "karadani_custom"
app_title = "Karadani Custom"
app_publisher = "Vrddhih"
app_description = "ERP Customizations for KEPL"
app_email = "hello@vrddhih.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "karadani_custom",
# 		"logo": "/assets/karadani_custom/logo.png",
# 		"title": "Karadani Custom",
# 		"route": "/karadani_custom",
# 		"has_permission": "karadani_custom.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/karadani_custom/css/karadani_custom.css"
# app_include_js = "/assets/karadani_custom/js/karadani_custom.js"

# include js, css files in header of web template
# web_include_css = "/assets/karadani_custom/css/karadani_custom.css"
# web_include_js = "/assets/karadani_custom/js/karadani_custom.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "karadani_custom/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "karadani_custom/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "karadani_custom.utils.jinja_methods",
# 	"filters": "karadani_custom.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "karadani_custom.install.before_install"
# after_install = "karadani_custom.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "karadani_custom.uninstall.before_uninstall"
# after_uninstall = "karadani_custom.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "karadani_custom.utils.before_app_install"
# after_app_install = "karadani_custom.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "karadani_custom.utils.before_app_uninstall"
# after_app_uninstall = "karadani_custom.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "karadani_custom.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "karadani_custom.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"karadani_custom.tasks.all"
# 	],
# 	"daily": [
# 		"karadani_custom.tasks.daily"
# 	],
# 	"hourly": [
# 		"karadani_custom.tasks.hourly"
# 	],
# 	"weekly": [
# 		"karadani_custom.tasks.weekly"
# 	],
# 	"monthly": [
# 		"karadani_custom.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "karadani_custom.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "karadani_custom.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "karadani_custom.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "karadani_custom.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["karadani_custom.utils.before_request"]
# after_request = ["karadani_custom.utils.after_request"]

# Job Events
# ----------
# before_job = ["karadani_custom.utils.before_job"]
# after_job = ["karadani_custom.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"karadani_custom.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


# ---- Karadani customizations: exported with `bench export-fixtures`, reloaded on every migrate ----
_M = [["module", "=", "Karadani Custom"]]
fixtures = [
    {"dt": "Custom Field", "filters": _M},
    {"dt": "Property Setter", "filters": _M},
    {"dt": "Server Script", "filters": _M},
    {"dt": "Client Script", "filters": _M},
    {"dt": "Report", "filters": _M},
    {"dt": "Print Format", "filters": _M},
    {"dt": "Notification", "filters": _M},
    {"dt": "Number Card", "filters": _M},
    {"dt": "DocType", "filters": [["name", "in", ["Appointment Attendee"]]]},
    {"dt": "Letter Head", "filters": [["name", "in", ["Sales LH", "Purchase LH"]]]},
    {"dt": "Custom DocPerm", "filters": [["parent", "in", [
        "Address", "Blanket Order", "CRM Industry", "CRM Territory", "Industry Type",
        "Item Attribute", "Letter Head", "Print Format", "Project Type",
        "Purchase Taxes and Charges Template", "Sales Taxes and Charges Template",
        "Email Account", "Notification", "Desktop Layout"]]]},
]

after_migrate = ["karadani_custom.setup.after_migrate"]

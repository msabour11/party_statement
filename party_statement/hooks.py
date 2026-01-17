app_name = "party_statement"
app_title = "Party Statement"
app_publisher = "Mohamed Sabour"
app_description = "Party Statement"
app_email = "eng.mohammed.sabour@gmail.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/party_statement/css/party_statement.css"
# app_include_js = "/assets/party_statement/js/party_statement.js"

# include js, css files in header of web template
# web_include_css = "/assets/party_statement/css/party_statement.css"
# web_include_js = "/assets/party_statement/js/party_statement.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "party_statement/public/scss/website"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "party_statement.utils.jinja_methods",
# 	"filters": "party_statement.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "party_statement.install.before_install"
# after_install = "party_statement.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "party_statement.uninstall.before_uninstall"
# after_uninstall = "party_statement.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "party_statement.utils.before_app_install"
# after_app_install = "party_statement.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "party_statement.utils.before_app_uninstall"
# after_app_uninstall = "party_statement.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "party_statement.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
# 		"party_statement.tasks.all"
# 	],
# 	"daily": [
# 		"party_statement.tasks.daily"
# 	],
# 	"hourly": [
# 		"party_statement.tasks.hourly"
# 	],
# 	"weekly": [
# 		"party_statement.tasks.weekly"
# 	],
# 	"monthly": [
# 		"party_statement.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "party_statement.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "party_statement.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "party_statement.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["party_statement.utils.before_request"]
# after_request = ["party_statement.utils.after_request"]

# Job Events
# ----------
# before_job = ["party_statement.utils.before_job"]
# after_job = ["party_statement.utils.after_job"]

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
# 	"party_statement.auth.validate"
# ]

app_name = "workshop_board"
app_title = "Workshop Board"
app_publisher = "Shivanand Banahatti"
app_description = "Excalidraw workshop boards for Frappe and ERPNext"
app_email = "shivanandbanahatti@gmail.com"
app_license = "mit"
# Desk routes: workspace /desk/workshop-boards, editor /desk/wb-editor, list /desk/workshop-board

required_apps = []

app_include_css = [
	"/assets/workshop_board/css/workshop_board.css",
	"/assets/workshop_board/css/excalidraw.css",
]

boot_session = "workshop_board.boot.boot_session"

add_to_apps_screen = [
	{
		"name": "workshop_board",
		"logo": "/assets/workshop_board/images/workshop_board.svg",
		"title": "Workshop Board",
		"route": "/desk/wb-editor",
		"has_permission": "workshop_board.api.permission.has_app_permission",
	}
]

page_js = {
	"wb-editor": [
		"public/js/workshop_board_common.js",
		"public/js/workshop_board_page.js",
	],
}

app_include_js = "/assets/workshop_board/js/workshop_board_common.js"

doctype_list_js = {
	"Workshop Board": "public/js/workshop_board_list.js",
}

doctype_js = {
	"Workshop Board": "public/js/workshop_board_form.js",
	"Project": "public/js/erpnext_project.js",
	"Task": "public/js/erpnext_task.js",
}

after_install = "workshop_board.install.after_install"
after_migrate = "workshop_board.install.after_migrate"

doc_events = {
	"Project": {
		"after_insert": "workshop_board.integrations.erpnext.on_project_insert",
	},
}

fixtures = [
	{
		"dt": "Role",
		"filters": [["name", "in", ["Workshop Board User", "Workshop Board Manager"]]],
	},
]

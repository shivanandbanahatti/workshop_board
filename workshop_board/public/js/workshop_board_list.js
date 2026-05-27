frappe.listview_settings["Workshop Board"] = {
	onload(listview) {
		frappe.require("/assets/workshop_board/js/workshop_board_common.js", () => {
			listview.page.add_menu_item(__("New Board (Editor)"), () => {
				frappe.workshop_board.prompt_new_board();
			});

			listview.page.add_inner_button(__("New Board"), () => {
				frappe.workshop_board.prompt_new_board();
			}, __("Create"));
		});
	},
};

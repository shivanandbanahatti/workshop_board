frappe.ui.form.on("Project", {
	refresh(frm) {
		if (frm.is_new() || !frappe.boot.workshop_board_erpnext) {
			return;
		}
		frm.add_custom_button(__("Open Workshop Board"), () => {
			const opts = { reference_doctype: "Project", reference_name: frm.doc.name };
			if (frm.doc.workshop_board) {
				frappe.set_route("wb-editor", frm.doc.workshop_board);
				return;
			}
			frappe.route_options = opts;
			frappe.set_route("wb-editor");
		});
	},
});

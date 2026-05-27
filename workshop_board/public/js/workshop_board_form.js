frappe.ui.form.on("Workshop Board", {
	refresh(frm) {
		if (frm.is_new()) {
			return;
		}
		frm.add_custom_button(__("Open in editor"), () => {
			frappe.set_route("wb-editor", frm.doc.name);
		});
	},
});

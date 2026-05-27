frappe.provide("frappe.workshop_board");

frappe.workshop_board.prompt_new_board = function (options = {}) {
	const { on_created, route_after = true } = options;

	return new Promise((resolve) => {
		frappe.prompt(
			[
				{
					fieldname: "title",
					fieldtype: "Data",
					label: __("Board Title"),
					reqd: 1,
					default: __("Untitled Board"),
				},
			],
			(values) => {
				frappe
					.call({
						method: "workshop_board.api.board.create_board",
						args: {
							title: values.title,
							reference_doctype: options.reference_doctype,
							reference_name: options.reference_name,
						},
						freeze: true,
						freeze_message: __("Creating board…"),
					})
					.then((r) => {
						const name = r.message.name;
						if (on_created) {
							on_created(name);
						}
						if (route_after) {
							frappe.set_route("wb-editor", name);
						}
						resolve(name);
					});
			},
			__("New Workshop Board"),
			__("Create")
		);
	});
};

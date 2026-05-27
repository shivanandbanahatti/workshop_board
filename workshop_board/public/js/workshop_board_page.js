frappe.pages["wb-editor"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Workshop Board"),
		single_column: true,
	});

	page.set_primary_action(__("Save"), () => {
		if (page.workshop_board_editor) {
			page.workshop_board_editor.save();
		}
	});

	page.add_inner_button(__("New Board"), () => {
		frappe.workshop_board.prompt_new_board();
	});

	page.add_inner_button(__("Back to list"), () => {
		frappe.set_route("List", "Workshop Board");
	});

	load_workshop_board_page(page, wrapper);
};

frappe.pages["wb-editor"].on_page_show = function (wrapper) {
	const route = frappe.get_route();
	const has_board = route.length > 1 && route[1] !== "new";
	if (wrapper.page?.workshop_board_editor && has_board) {
		return;
	}
	load_workshop_board_page(wrapper.page, wrapper);
};

function load_workshop_board_page(page, wrapper) {
	const route = frappe.get_route();
	let board_name = null;
	let reference_doctype = null;
	let reference_name = null;

	if (route.length > 1 && route[1] !== "new") {
		board_name = route[1];
	}
	if (route.length > 1 && route[1] === "new") {
		return ensure_workshop_board_common().then(() => {
			frappe.workshop_board.prompt_new_board({
				reference_doctype: frappe.route_options?.reference_doctype,
				reference_name: frappe.route_options?.reference_name,
			});
		});
	}
	if (frappe.route_options) {
		reference_doctype = frappe.route_options.reference_doctype;
		reference_name = frappe.route_options.reference_name;
		board_name = frappe.route_options.board || board_name;
		frappe.route_options = null;
	}

	if (!board_name && !reference_doctype && !reference_name) {
		return ensure_workshop_board_common().then(() => {
			frappe.workshop_board.prompt_new_board();
		});
	}

	return ensure_workshop_board_common().then(() => {
		return frappe.require([
			"/assets/workshop_board/css/excalidraw.css",
			"workshop_board.bundle.js",
		]).then(() => {
			if (page.workshop_board_editor) {
				page.workshop_board_editor.load(board_name, reference_doctype, reference_name);
				return;
			}
			if (!frappe.workshop_board?.ui?.WorkshopBoardEditor) {
				frappe.msgprint(__("Workshop Board editor failed to load. Please refresh the page."));
				return;
			}
			const editor = new frappe.workshop_board.ui.WorkshopBoardEditor({
				wrapper,
				page,
			});
			page.workshop_board_editor = editor;
			return editor.load(board_name, reference_doctype, reference_name);
		});
	});
}

const WORKSHOP_BOARD_COMMON_JS = "/assets/workshop_board/js/workshop_board_common.js";

function ensure_workshop_board_common() {
	if (frappe.workshop_board?.prompt_new_board) {
		return Promise.resolve();
	}
	return frappe.require(WORKSHOP_BOARD_COMMON_JS);
}

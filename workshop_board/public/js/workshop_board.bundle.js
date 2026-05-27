/**
 * Workshop Board — Excalidraw desk editor (esbuild → workshop_board.bundle.js).
 * Namespace must be frappe.workshop_board.* — see README “JavaScript namespace”.
 */
import React from "react";
import { createRoot } from "react-dom/client";
// UMD build only: package main.js reads process.env (undefined in the browser).
import * as ExcalidrawPackage from "@excalidraw/excalidraw/dist/excalidraw.production.min.js";

const { Excalidraw } = ExcalidrawPackage;

frappe.provide("frappe.workshop_board.ui");

function normalize_initial_data(scene) {
	if (scene && Array.isArray(scene.elements)) {
		return {
			elements: scene.elements,
			appState: scene.appState || {},
			files: scene.files || {},
			scrollToContent: true,
		};
	}
	return {
		elements: [],
		appState: {
			viewBackgroundColor: "#ffffff",
		},
		scrollToContent: true,
	};
}

frappe.workshop_board.ui.WorkshopBoardEditor = class WorkshopBoardEditor {
	constructor({ wrapper, page }) {
		this.wrapper = wrapper;
		this.page = page;
		this.board_name = null;
		this.scene = null;
		this.excalidrawAPI = null;
		this.root = null;
		this.$parent = $(wrapper).find(".layout-main-section");
		this.$parent.empty().css({ padding: 0, overflow: "hidden" });
		this.mount_node = document.createElement("div");
		this.mount_node.className = "workshop-board-excalidraw-root";
		this.$parent[0].appendChild(this.mount_node);
	}

	load(board_name, reference_doctype, reference_name) {
		const args = {};
		if (board_name) args.name = board_name;
		if (reference_doctype) args.reference_doctype = reference_doctype;
		if (reference_name) args.reference_name = reference_name;

		return frappe
			.call({
				method: "workshop_board.api.board.get_board",
				args,
			})
			.then((r) => {
				const data = r.message;
				this.board_name = data.name;
				this.scene = data.scene || {};
				if (this.page) {
					this.page.set_title(data.title || data.name);
				}
				this.render();
				return data;
			})
			.catch(() => {
				frappe.msgprint({
					title: __("Could not open board"),
					message: __("Use <b>New Board</b> to create one, or pick a board from the list."),
					indicator: "orange",
				});
			});
	}

	render() {
		if (this.root) {
			this.root.unmount();
		}
		this.root = createRoot(this.mount_node);
		const initialData = normalize_initial_data(this.scene);
		const self = this;
		this.root.render(
			React.createElement(
				"div",
				{
					style: { height: "100%", width: "100%" },
				},
				React.createElement(Excalidraw, {
					initialData,
					excalidrawAPI: (api) => {
						self.excalidrawAPI = api;
					},
				})
			)
		);
	}

	save() {
		if (!this.board_name || !this.excalidrawAPI) {
			frappe.msgprint(__("Nothing to save."));
			return Promise.resolve();
		}
		const elements = this.excalidrawAPI.getSceneElements();
		const appState = this.excalidrawAPI.getAppState();
		const files = this.excalidrawAPI.getFiles();
		const scene = {
			type: "excalidraw",
			version: 2,
			source: "workshop_board",
			elements,
			appState,
			files,
		};
		return frappe
			.call({
				method: "workshop_board.api.board.save_board",
				args: {
					name: this.board_name,
					scene_json: JSON.stringify(scene),
					title: this.page?.title || undefined,
				},
				freeze: true,
				freeze_message: __("Saving…"),
			})
			.then((r) => {
				frappe.show_alert({
					message: __("Board saved"),
					indicator: "green",
				});
				return r.message;
			});
	}
};

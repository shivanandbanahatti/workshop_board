# Copyright (c) 2026, Workshop Board contributors
# License: MIT

from __future__ import annotations

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def erpnext_installed() -> bool:
	return "erpnext" in frappe.get_installed_apps()


def setup_erpnext_integration():
	if not erpnext_installed():
		return
	if not frappe.db.exists("DocType", "Workshop Board"):
		return

	create_custom_fields(
		{
			"Project": [
				{
					"fieldname": "workshop_board",
					"label": "Workshop Board",
					"fieldtype": "Link",
					"options": "Workshop Board",
					"insert_after": "project_name",
					"read_only": 1,
				},
			],
			"Task": [
				{
					"fieldname": "workshop_board",
					"label": "Workshop Board",
					"fieldtype": "Link",
					"options": "Workshop Board",
					"insert_after": "subject",
					"read_only": 1,
				},
			],
		},
		update=True,
	)


def get_or_create_board_for_reference(doctype: str, name: str, title: str | None = None) -> str:
	existing = frappe.db.get_value(
		"Workshop Board",
		{"reference_doctype": doctype, "reference_name": name},
		"name",
	)
	if existing:
		return existing

	doc = frappe.new_doc("Workshop Board")
	doc.title = title or f"{doctype} {name}"
	doc.reference_doctype = doctype
	doc.reference_name = name
	doc.status = "Draft"
	doc.insert(ignore_permissions=True)
	return doc.name


def on_project_insert(doc, method=None):
	if not erpnext_installed():
		return
	if not frappe.db.get_single_value("Workshop Board Settings", "auto_create_for_erpnext"):
		return
	board = get_or_create_board_for_reference("Project", doc.name, doc.project_name or doc.name)
	frappe.db.set_value("Project", doc.name, "workshop_board", board, update_modified=False)

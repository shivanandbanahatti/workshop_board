# Copyright (c) 2026, Workshop Board contributors
# License: MIT

from __future__ import annotations

import json

import frappe
from frappe import _
from frappe.utils import cstr


@frappe.whitelist()
def get_board(name: str | None = None, reference_doctype: str | None = None, reference_name: str | None = None):
	"""Load board scene for Excalidraw editor."""
	doc = _resolve_board(name, reference_doctype, reference_name, create_if_missing=True)
	scene = {}
	if doc.scene_json:
		try:
			scene = json.loads(doc.scene_json)
		except (TypeError, ValueError):
			frappe.throw(_("Stored scene JSON is invalid."))
	return {
		"name": doc.name,
		"title": doc.title,
		"reference_doctype": doc.reference_doctype,
		"reference_name": doc.reference_name,
		"status": doc.status,
		"scene": scene,
	}


@frappe.whitelist()
def save_board(
	name: str,
	scene_json: str,
	title: str | None = None,
	preview_svg: str | None = None,
):
	"""Persist Excalidraw scene from desk page."""
	doc = frappe.get_doc("Workshop Board", name)
	_validate_json(scene_json)
	doc.scene_json = scene_json
	if title:
		doc.title = title
	if preview_svg is not None:
		doc.preview_svg = preview_svg
	if doc.status == "Draft":
		doc.status = "Active"
	doc.save()
	return {"name": doc.name, "title": doc.title}


@frappe.whitelist()
def create_board(
	title: str,
	reference_doctype: str | None = None,
	reference_name: str | None = None,
):
	doc = frappe.new_doc("Workshop Board")
	doc.title = title
	doc.reference_doctype = reference_doctype
	doc.reference_name = reference_name
	doc.status = "Draft"
	doc.insert()
	return {"name": doc.name}


def _resolve_board(
	name: str | None,
	reference_doctype: str | None,
	reference_name: str | None,
	create_if_missing: bool = False,
):
	if name:
		return frappe.get_doc("Workshop Board", name)

	if reference_doctype and reference_name:
		existing = frappe.db.get_value(
			"Workshop Board",
			{"reference_doctype": reference_doctype, "reference_name": reference_name},
			"name",
		)
		if existing:
			return frappe.get_doc("Workshop Board", existing)

		if create_if_missing:
			doc = frappe.new_doc("Workshop Board")
			doc.title = f"{reference_doctype} / {reference_name}"
			doc.reference_doctype = reference_doctype
			doc.reference_name = reference_name
			doc.status = "Draft"
			doc.insert(ignore_permissions=True)
			_link_reference(doc)
			return doc

	frappe.throw(_("Workshop Board not found."), frappe.DoesNotExistError)


def _link_reference(doc) -> None:
	if doc.reference_doctype == "Project" and doc.reference_name:
		if frappe.db.has_column("Project", "workshop_board"):
			frappe.db.set_value(
				"Project",
				doc.reference_name,
				"workshop_board",
				doc.name,
				update_modified=False,
			)
	elif doc.reference_doctype == "Task" and doc.reference_name:
		if frappe.db.has_column("Task", "workshop_board"):
			frappe.db.set_value(
				"Task",
				doc.reference_name,
				"workshop_board",
				doc.name,
				update_modified=False,
			)


def _validate_json(raw: str) -> None:
	try:
		json.loads(raw)
	except (TypeError, ValueError) as e:
		frappe.throw(_("Invalid scene JSON: {0}").format(cstr(e)))

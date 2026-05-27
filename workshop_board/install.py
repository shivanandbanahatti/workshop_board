# Copyright (c) 2026, Workshop Board contributors
# License: MIT

import frappe

from workshop_board.integrations.erpnext import setup_erpnext_integration


def after_install():
	_ensure_roles()
	_ensure_settings()
	setup_erpnext_integration()


def after_migrate():
	_ensure_roles()
	_ensure_settings()
	_migrate_routes()
	setup_erpnext_integration()


def _migrate_routes():
	"""Avoid slug clash: workspace, Page, and DocType were all ``workshop-board``."""
	if frappe.db.exists("Page", "workshop-board") and not frappe.db.exists("Page", "wb-editor"):
		frappe.rename_doc("Page", "workshop-board", "wb-editor", force=True, merge=True)

	if frappe.db.exists("Workspace", "Workshop Board") and not frappe.db.exists("Workspace", "Workshop Boards"):
		frappe.rename_doc("Workspace", "Workshop Board", "Workshop Boards", force=True, merge=True)


def _ensure_roles():
	for role_name, desk_access in (
		("Workshop Board User", 1),
		("Workshop Board Manager", 1),
	):
		if frappe.db.exists("Role", role_name):
			continue
		role = frappe.new_doc("Role")
		role.role_name = role_name
		role.desk_access = desk_access
		role.insert(ignore_permissions=True)


def _ensure_settings():
	if not frappe.db.exists("DocType", "Workshop Board Settings"):
		return
	if frappe.db.exists("Workshop Board Settings", "Workshop Board Settings"):
		return
	doc = frappe.new_doc("Workshop Board Settings")
	doc.flags.ignore_permissions = True
	doc.insert()

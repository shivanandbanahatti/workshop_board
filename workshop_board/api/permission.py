# Copyright (c) 2026, Workshop Board contributors
# License: MIT

import frappe


def has_app_permission():
	if frappe.session.user == "Guest":
		return False
	return frappe.has_permission("Workshop Board", "read")

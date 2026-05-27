# Copyright (c) 2026, Workshop Board contributors
# License: MIT

import frappe


def boot_session(bootinfo):
	bootinfo.workshop_board_erpnext = "erpnext" in frappe.get_installed_apps()

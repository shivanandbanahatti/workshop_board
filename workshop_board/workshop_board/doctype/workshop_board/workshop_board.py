# Copyright (c) 2026, Workshop Board contributors
# License: MIT

import frappe
from frappe.model.document import Document


class WorkshopBoard(Document):
	def validate(self):
		if not self.title:
			self.title = self.name or "Untitled Board"

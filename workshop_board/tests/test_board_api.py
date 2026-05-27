# Copyright (c) 2026, Workshop Board contributors
# License: MIT

import json

import frappe
from frappe.tests import IntegrationTestCase


class TestWorkshopBoardAPI(IntegrationTestCase):
	def test_create_save_load_board(self):
		out = frappe.call(
			"workshop_board.api.board.create_board",
			title="Test Board",
		)
		name = out["name"]
		scene = {
			"type": "excalidraw",
			"version": 2,
			"source": "test",
			"elements": [],
			"appState": {},
			"files": {},
		}
		frappe.call(
			"workshop_board.api.board.save_board",
			name=name,
			scene_json=json.dumps(scene),
		)
		loaded = frappe.call("workshop_board.api.board.get_board", name=name)
		self.assertEqual(loaded["name"], name)
		self.assertEqual(loaded["scene"]["type"], "excalidraw")

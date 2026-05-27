# Changelog

All notable changes to **Workshop Board** are documented here.

## [0.1.0] — 2026-05-21

### Added

- **Workshop Board** DocType with Excalidraw scene storage (`scene_json`, optional `preview_svg`)
- Desk page **wb-editor** with full-height Excalidraw canvas and toolbar **Save**
- **Workshop Boards** workspace with shortcuts (New Board, list, editor, settings)
- Roles: **Workshop Board User**, **Workshop Board Manager**
- Optional ERPNext integration: Project/Task link field, **Open Workshop Board** button, auto-create on new Project (settings)
- API: `create_board`, `get_board`, `save_board`
- Integration tests for board API

### Fixed

- Route slug clash between workspace, Page, and DocType (editor page renamed to `wb-editor`)
- JavaScript namespace: `frappe.provide("frappe.workshop_board.*")` (Frappe `provide` attaches to `window`, not `frappe` unless prefixed)
- Browser bundle: import Excalidraw production UMD (avoids `process is not defined`)
- ERPNext custom fields deferred until Workshop Board DocType exists on install

# Workshop Board

Excalidraw-powered workshop boards for [Frappe](https://frappe.io) and [ERPNext](https://erpnext.com).

Draw on a full-height canvas inside the desk, save scenes to the database, and optionally link boards to Projects and Tasks.

## Features

- Create and edit boards with [Excalidraw](https://excalidraw.com) on desk page **wb-editor**
- Link boards to any document via **Reference DocType** / **Reference Name** (Dynamic Link)
- Workspace **Workshop Boards** with shortcuts for new boards, list, and settings
- Roles **Workshop Board User** and **Workshop Board Manager** for permission boundaries
- Optional ERPNext: Project/Task `workshop_board` link, **Open Workshop Board** button, auto-create board on new Project (configurable)
- MIT licensed

## Requirements

| Component | Version |
|-----------|---------|
| Frappe | v15 or v16 |
| Node.js (asset build) | **≥ 24** on Frappe v16; v18+ typically fine on v15 |
| Yarn | 1.x (installed with bench) |

## Installation

From your bench directory:

```bash
# If the app is not on the bench yet:
bench get-app /path/to/workshop_board
# or: bench get-app https://github.com/YOUR_ORG/workshop_board

bench --site your.site install-app workshop_board
```

Install frontend dependencies and build assets (required before opening the editor):

```bash
cd apps/workshop_board
yarn install   # or: npm install

cd ../..       # back to bench root
export PATH="/path/to/node-v24/bin:$PATH"   # Frappe v16 needs Node ≥ 24
bench build --app workshop_board
bench --site your.site migrate
bench --site your.site clear-cache
```

Add `workshop_board` to `sites/apps.txt` if you manage apps manually, then run `bench migrate`.

## Desk URLs

| What | Route |
|------|--------|
| Workspace | `/desk/workshop-boards` |
| Editor (new) | `/desk/wb-editor/new` |
| Editor (board) | `/desk/wb-editor/WB-00001` |
| List | `/desk/workshop-board/view/list` |
| Settings | `/desk/workshop-board-settings` |

The editor page slug is **`wb-editor`** (not `workshop-board`) to avoid clashing with the DocType list route.

## Usage

1. Open **Workshop Boards** from the app screen or workspace.
2. Click **New Board**, enter a title, then draw on the canvas.
3. Click **Save** on the page toolbar (primary action).
4. From a **Workshop Board** form, use **Open in editor** to return to the canvas.

### ERPNext (optional)

When ERPNext is installed:

- **Workshop Board Settings** → *Auto-create board for new Projects* (default on).
- **Project** / **Task** forms show **Open Workshop Board**. If no board exists yet, the editor creates one from the reference and links it back.
- Custom fields `workshop_board` (Link → Workshop Board) are added on install/migrate.

Assign roles under **User** → **Roles**:

| Role | Typical use |
|------|-------------|
| Workshop Board User | Create/edit own boards (no delete) |
| Workshop Board Manager | Full board access + settings |
| Projects User / Manager | ERPNext project teams (included on DocType permissions) |

System Managers have full access by default.

## Development

### Rebuild assets after JS/CSS changes

```bash
export PATH="/path/to/node-v24/bin:$PATH"
bench build --app workshop_board
bench --site your.site clear-cache
```

Hard-refresh the browser (Ctrl+Shift+R) after deploy.

### JavaScript namespace

Frappe `frappe.provide()` walks from `window`. Use the **`frappe.`** prefix for desk globals:

```javascript
frappe.provide("frappe.workshop_board.ui");
frappe.workshop_board.ui.WorkshopBoardEditor = class { ... };
```

`frappe.provide("workshop_board.ui")` only creates `window.workshop_board`, so `frappe.workshop_board` stays undefined.

### Frontend stack

| File | Purpose |
|------|---------|
| `workshop_board/public/js/workshop_board.bundle.js` | Source for esbuild bundle (React + Excalidraw UMD) |
| `workshop_board/public/js/workshop_board_common.js` | New-board prompt, shared API helper |
| `workshop_board/public/js/workshop_board_page.js` | `wb-editor` page |
| `workshop_board/public/css/excalidraw.css` | Pinned Excalidraw **0.17.6** styles (from package dist) |
| `workshop_board/public/css/workshop_board.css` | Editor layout (full viewport height) |

Excalidraw is imported from `@excalidraw/excalidraw/dist/excalidraw.production.min.js` because the package `main.js` expects Node `process.env`.

### Tests

```bash
bench --site your.site run-tests --app workshop_board
```

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|----------------|-----|
| `Cannot read properties of undefined (reading 'ui')` | Wrong `frappe.provide` namespace | Use `frappe.workshop_board`; rebuild assets |
| Blank canvas, no toolbar | Missing CSS | Ensure `excalidraw.css` is built/linked; hard refresh |
| `process is not defined` | Wrong Excalidraw import | Use production UMD in bundle source |
| Build fails on Frappe v16 | Node too old | Use Node ≥ 24 in `PATH` for `bench build` |
| Shortcut opens workspace again | Old slug collision | Run migrate (renames Page → `wb-editor`, Workspace → **Workshop Boards**) |

## API (whitelisted)

- `workshop_board.api.board.create_board`
- `workshop_board.api.board.get_board`
- `workshop_board.api.board.save_board`

## License

MIT — see [LICENSE](LICENSE).

### Third-party

- [Excalidraw](https://excalidraw.com) (@excalidraw/excalidraw 0.17.6) — MIT
- [React](https://react.dev/) 18.3 — MIT

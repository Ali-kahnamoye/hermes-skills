---
name: adobe-suite-automation
description: Drive Photoshop/After Effects/Premiere via ExtendScript or MCP.
version: 1.0.0
author: Hermes Agent (verified against upstream repos 2026-12)
license: MIT
platforms: [windows, macos]
metadata:
  hermes:
    tags: [photoshop, after-effects, premiere, adobe, extendscript, jsx, uxp, mcp, automation, retouch]
    category: creative
    related_skills: [remotion, hermes-video-editing, pro-video-director, flux-image-prompting, comfyui]
    requires_toolsets: [terminal]
---

# Adobe app automation (Photoshop · After Effects · Premiere)

Two routes, in order of reliability:

1. **ExtendScript (`.jsx`) run from the terminal** — no plugins, no extra servers. Works the moment the app is installed. This is the default.
2. **MCP bridge** — richer, but needs a UXP plugin install + a running proxy. Only worth it when the job is a long interactive session, not a one-shot batch.

## 0. Reality check before promising anything

```bash
ls -d "/c/Program Files/Adobe/"* 2>/dev/null                                  # which versions exist
powershell -NoProfile -Command "(Get-Process Photoshop,AfterFX -ErrorAction SilentlyContinue | Measure-Object).Count"   # running?
```

**Verified 2026-12-12 on this machine: both apps are installed and both routes work.** `C:\Program Files\Adobe\Adobe Photoshop 2027` (PS 28.0.1, COM → ExtendScript OK) and `C:\Program Files\Adobe\Adobe After Effects 2027` (reports version `27.0x78`, `AfterFX.exe -r` OK). Real outputs were produced: a 1200x630 PNG from Photoshop and a 1 s H.264 1280x720 MP4 from After Effects. Re-run the two probes above at the start of a session; if `C:\Program Files\Adobe` is missing, say so plainly and offer (a) install Creative Cloud first, (b) the ffmpeg/Remotion/ComfyUI route that needs no Adobe. Do not write scripts and imply they ran.

## 1. After Effects — the easy one (has a real CLI)

```bash
"C:/Program Files/Adobe/Adobe After Effects 2026/Support Files/AfterFX.exe" -r "C:/work/build.jsx" -noui
```

- `-r <file>` runs the script; `-noui` keeps the UI from stealing focus; `-re` renders after the script.
- **If AE is already open, `-r` is forwarded into that running instance** — no second window appears and the user's open project is the one scripted (verified: process count stayed at 1). So target the user's live project instead of `app.newProject()`, which would replace their work.
- The call returns as soon as AE picks up the job: poll for the output file (or a log the script writes) in a loop, don't assume `exit 0` means finished.
- Rendering: script builds the comp and calls `app.project.renderQueue.render()`; to keep the app closed afterwards, end the script with `app.quit()` **after** a `while (app.project.renderQueue.numItemsInQueue > ...)` guard — never quit while a render is in flight.
- Always wrap mutations in `app.beginUndoGroup("hermes: <task>")` / `app.endUndoGroup()`.
- Starter: `templates/aftereffects-basic.jsx` (new comp, import media, text layer, keyframes, add to render queue, optional render).

## 2. Photoshop — no CLI, so go through COM (Windows) or AppleScript (macOS)

Windows: a 6-line VBScript calls Photoshop's COM interface and runs a JSX file inside it.

```bash
cscript //nologo "C:/work/run-photoshop-jsx.vbs" "C:/work/edit.jsx"
```

**`DoJavaScriptFile` needs an ABSOLUTE Windows path.** A relative path fails with `Illegal argument - Expected a reference to an existing File/Folder` even though the file is there. Note bash/MSYS: a path containing a backtick in the user name must be single-quoted, or bash eats it as command substitution.

**The VBScript's `result = app.DoJavaScriptFile(path)` returns the JSX's last expression** — end every JSX with a string expression (`"TAG:: " + log.join(" | ")`) so the terminal call prints what actually happened instead of a bare `OK`.

`templates/run-photoshop-jsx.vbs` is exactly that wrapper (`CreateObject("Photoshop.Application")` → `.DoJavaScriptFile`). Photoshop must be **idle** — a modal dialog blocks the call and it hangs forever; check with the user first, or ask them to close dialogs.

macOS:

```bash
osascript -e 'tell application "Adobe Photoshop 2026" to do javascript file "/work/edit.jsx"'
```

Starter: `templates/photoshop-basic.jsx` (open a copy, add a text layer, resize, export PNG, never overwrite the source).

## 3. Cross-app scripting inside one run

ExtendScript can call other Adobe apps via BridgeTalk, so one entry script can do Photoshop prep and AE assembly:

```javascript
var bt = new BridgeTalk();
bt.target = "aftereffects";           // or "photoshop"
bt.body   = "app.project.items.length;";
bt.send();
```

Use it only when both apps are open; a BridgeTalk call to a closed app silently times out.

## 5. MCP bridges (verified repos, 2026-12)

| Repo | Covers | Notes |
|---|---|---|
| `mikechambers/adb-mcp` (200 OK) | Photoshop 26+, Premiere beta | PoC by an Adobe engineer; needs Python 3, Node, **UXP Developer Tool** to sideload the plugin, plus `node adb-proxy-socket/proxy.js` running. Chain: MCP → proxy → UXP plugin → app. Unneeded for one-shot jobs: the COM route above already works on this machine. |
| `Dakkshin/after-effects-mcp` (200 OK) | After Effects 2022+ | Node MCP server: `npm i && npm run build`, then `node build/index.js`. Tools: comps, layers, keyframes, expressions, render queue. Also runs `npm run install-bridge` to install its ExtendScript bridge. |
| `Loong-T/photoshop-mcp` | — | **Does not exist** (GitHub 404). Ignore any list that names it; use adb-mcp or the COM route. |

Register a local server with the CLI, not by hand-editing YAML:

```bash
hermes mcp add aftereffects --command node --args C:/work/after-effects-mcp/build/index.js
hermes mcp test aftereffects
```

Tools then appear as `mcp_aftereffects_*`. For a catalog option instead, `manage_catalog search photoshop` lists community skills (e.g. `ajsmonty/adobe-mcp`); offer, don't auto-install.

## 4. Pitfalls that each cost a run (measured 2026-12-12)

Photoshop:
- `textItem.position` wants a **flat** point: `ti.position = Array(80, 230)`. Wrapping it (`[Array(a, b)]`) throws `Point value (optionally in units) expected`, and a throw leaves the scratch document open — wrap in `try/catch` with a `layer.translate(x, y)` fallback and close leftover docs by name on entry.
- A closed document/layer is an **invalid object**: read `.name` into a variable *before* `.close()`, or the next line throws `Object is invalid`.
- `doc.saveAs(file, new PNGSaveOptions(), true, Extension.LOWERCASE)` is the reliable PNG export (Save-for-Web options are version-sensitive; `saveAs` + `asCopy=true` never overwrites).
- `app.scriptingEnabled_` does not exist; do not use it as a health check.
- `#target photoshop` in the file + `cscript` = one script per task, no interactive loops.

After Effects:
- **`BridgeTalk` from Photoshop into the open AE is unreliable** — `bt.send()` returns true and creates 0-byte files (message lands, writes don't). Use `AfterFX.exe -r` instead; both apps are then scriptable in sequence from bash.
- `om.name` is **read-only**; setting it aborts the whole script after the output module already exists (and leaves a stray render-queue item — look for an existing item with `rq.item(i).comp.name === compName` and reuse it).
- Output-module templates are machine/version specific: enumerate `om.templates` and match a name exactly. On this install the list had 18 entries with **no name starting `PNG`**, so setting `om.file` to `x_[#####].png` was silently coerced to the active template's extension and it rendered `ae-demo.mp4`. Choose the template first, then the file extension.
- `rq.render()` blocks and works with the UI open; keep comps short (1 s @ 24 fps rendered in seconds). The comp stays in the user's project — name it something obvious (`hermes-demo`) and say so.
- `app.name` and `renderQueue.numItemsInQueue` come back `undefined` in AE's engine; use `app.project.numItems` and `project.renderQueue.numItems`.
- Fonts: `td.font = "Arial-BoldMT"` may not exist (`textDocument.font`); set it in `try/catch` and let AE fall back.

## 6. Rules that keep the user's work safe

- **Never write over a source file.** `app.activeDocument.saveAs` a copy; PSD → new path; AE project → `saveAs` a new `.aep`. The user's originals are untouchable.
- **Batch mode, one script per task**, no interactive loops. A hung Photoshop means a hung conversation.
- **Non-ASCII strings in JSX need a UTF-8 BOM** — ExtendScript reads BOM-less UTF-8 Persian text as mojibake. Keep script strings English and put Persian text in a JSON/CSV read with `File` + `encoding="UTF-8"`.
- **Verify the output file, not the script exit code**: check the exported PNG/MP4 with a real file probe (`ffprobe`, Pillow `Image.open`) and report dimensions/size. `cscript` returning 0 with no file is a silent failure.
- **Version paths differ per year** (`Adobe After Effects 2026`, `Adobe Photoshop 2026`) — glob for the folder, don't hardcode a year you saw in a blog post.
- **macOS path is `osascript`, Windows path is COM** — an `AfterFX.exe -r` line never works on a Mac and an AppleScript line never works on Windows. The user is on **Windows**.

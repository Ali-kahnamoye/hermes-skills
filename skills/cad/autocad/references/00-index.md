# AutoCAD skill — index & how to navigate

This skill is a working manual for **AutoCAD 2026 (R25.1)**. It was compiled from the installed product (CUIX menus,
acad.pgp, acadiso.pat/.lin, templates, fonts), 1,038 system variables, the 2026-updated 74mph command/sysvar
reference, three full-length AutoCAD books, and live headless verification in `accoreconsole.exe`. Nothing here is
generic filler: every command name exists in the 996-row catalogue in `../data/commands.tsv`.

## Fast answers — "where do I look for…"

| You need… | Open |
|---|---|
| The exact prompt sequence of a command | the topic reference below, or `../data/commands.tsv` (one-line description + alias + flags) |
| Which alias maps to what (`L`, `PL`, `TR`…) | `../data/aliases.tsv` or `19-customization-cui-pgp.md` |
| A system variable's meaning / default | `27-sysvars-key.md` (curated + 332 described), `../data/sysvars.tsv` (all 1,038), or `scripts/acad_lookup.py --sysvar NAME` |
| How to script it headlessly / write AutoLISP | `16-automation-scripts-macros.md`, `17-autolisp-reference.md`, `18-vla-and-dcl.md` |
| DXF group codes / entget / entmake | `04-objects-and-dxf.md` + `../data/entity_dxf_dump.txt` |
| A full, verified 2D → PDF project | `21-workflows-2d.md` (WF1 floor plan, WF2 layout+plot) |
| A verified 3D project | `22-workflows-3d.md` (WF3 solids) |
| A heavy 3D assembly + drawing sheet (26 solids, interference-verified) | `35-heavy-3d-assembly-playbook.md` + `scripts/examples/wf4_gear_pump.lsp`, `wf4_sheet.lsp` |
| What the learning sites offer / dataset of 3,795 projects / real-DWG anatomy | `36-project-corpus-and-dataset.md` + `E:/auto cad ai/Dataset_Index/` |
| "My hatch / dimension / plot does X wrong" | `23-troubleshooting.md`, `10-hatch-boundary.md` |
| Notes, dims, tables, leaders | `08-text-fields-tables.md`, `09-dimensions-leaders.md` |
| Layers, linetypes, lineweights | `06-layers-properties.md` |
| Blocks, attributes, dynamic blocks | `07-blocks-attributes.md` |
| Layouts, viewports, plotting, sheet sets | `11-layouts-viewports-plot.md` |
| Xrefs, images, PDF underlays | `12-xrefs-underlays.md` |
| 3D solids/surfaces/meshes, rendering | `13-3d-modeling.md`, `14-rendering-visualization.md` |
| Parametric constraints | `15-parametrics.md` |
| Data exchange (DXF, DATAEXTRACTION, ETRANSMIT…) | `20-data-exchange-files.md` |
| Express Tools | `24-express-tools.md` |
| English / Persian terminology | `25-glossary-en.md`, `26-glossary-fa.md` |
| Where the facts came from & what was NOT verified | `32-sources-and-limits.md` |
| A 6-hour study plan / mastery checklist (فارسی) | `33-learning-path-fa.md` |

## Reference files (reading order)

**Foundations**
- `01-interface-input-coords.md` — UI, command line, dynamic input, coordinates, UCS, snaps, selection, shortcuts
- `04-objects-and-dxf.md` — every entity/object type, DXF codes, entget/entmake, selection filters, xdata

**2D drafting**
- `02-draw.md` — LINE, PLINE, CIRCLE, ARC, ELLIPSE, SPLINE, POLYGON, HELIX, POINT, XLINE, RAY, MLINE, WIPEOUT, …
- `03-modify.md` — MOVE, COPY, ROTATE, SCALE, MIRROR, OFFSET, ARRAY, TRIM, EXTEND, FILLET, CHAMFER, JOIN, PEDIT, …
- `05-inquiry.md` — DIST, AREA, MEASUREGEOM, LIST, MASSPROP, COUNT, ID, STATUS, TIME
- `06-layers-properties.md` — layers, colours, linetypes, lineweight, transparency, layer states & tools, MATCHPROP
- `10-hatch-boundary.md` — HATCH/-HATCH, patterns, gradients, BOUNDARY, REGION, WIPEOUT, REVCLOUD
- `15-parametrics.md` — geometric/dimensional constraints, parameters manager

**Organisation & annotation**
- `07-blocks-attributes.md` — blocks, attributes, WBLOCK, block editor, dynamic blocks, smart blocks (2025+)
- `08-text-fields-tables.md` — TEXT/MTEXT + formatting codes, styles, fields, tables, spell, FIND
- `09-dimensions-leaders.md` — all DIM commands + DIM* variables, dim text codes, MLEADER/LEADER/TOLERANCE

**Output**
- `11-layouts-viewports-plot.md` — layouts, viewports & scales, page setup, CTB/STB, PDF, PUBLISH, sheet sets
- `12-xrefs-underlays.md` — XREF/CLIP/BIND/REFEDIT, images, PDF/DWF/DGN underlays, PDFIMPORT

**3D**
- `13-3d-modeling.md` — UCS, primitives, EXTRUDE/REVOLVE/LOFT/SWEEP, booleans, SOLIDEDIT, SLICE, surfaces, meshes
- `14-rendering-visualization.md` — visual styles, materials, lights, sun, cameras, RENDER, viewbase

**Automation & customisation**
- `16-automation-scripts-macros.md` — .scr, command-line switches, accoreconsole, action recorder, macros, batch
- `17-autolisp-reference.md` — AutoLISP functions & idioms, entity/selection functions, error handling, reactors
- `18-vla-and-dcl.md` — ActiveX (vlax-*), DCL dialogs
- `19-customization-cui-pgp.md` — acad.pgp, CUIx menus/toolbars, linetype/hatch definitions, fonts, templates, options
- `20-data-exchange-files.md` — DWG/DXF versions, DXF structure, import/export, DATAEXTRACTION, ATTEXT, ETRANSMIT

**End-to-end & meta**
- `21-workflows-2d.md` — verified projects: floor plan → dims → blocks → layout → PDF; template; dimstyle; xrefs; sheets
- `22-workflows-3d.md` — verified 3D solids → massprop; bracket modelling; views; STL
- `23-troubleshooting.md` — symptom → cause → fix
- `24-express-tools.md` — the Express Tools command set
- `25-glossary-en.md`, `26-glossary-fa.md` — terminology (English; Persian)
- `27-sysvars-key.md` — the sysvars that matter + all 332 described sysvars grouped
- `28/29/30-command-reference-*.md` — full alphabetical catalogue A–H, I–P, Q–Z (+ removed commands)
- `31-commands-by-category.md` — the same commands grouped by ribbon panel / menu
- `32-sources-and-limits.md` — sources, counts, verification status, what is out of scope
- `33-learning-path-fa.md` — Persian 6-hour roadmap
- `35-heavy-3d-assembly-playbook.md` — assembly-level 3D: gear pump verified demo, involute gear generator, fasteners/fits, interference & mass checks, A3 sheet recipe, accoreconsole quirks
- `36-project-corpus-and-dataset.md` — the 14 sources, catalog of 3,795 projects, anatomy of 174 measured DWGs, record grammar, licences

## Data files (`../data/`)

| File | Rows | Columns |
|---|---|---|
| `commands.tsv` | 996 | command, name, description, category, aliases, scriptable, hyphen_variant, status, notes, console |
| `sysvars.tsv` | 1,038 | name, default (acadiso.dwt), readonly, description, type, script, since, notes |
| `aliases.tsv` / `synonyms.tsv` | 412 / 84 | alias → command |
| `hatch_patterns.tsv` | 150 | pattern, description, file (acadiso.pat / acad.pat) |
| `linetypes.tsv` | 104 | linetype, description, pattern, file |
| `accelerators.tsv` | 43 | key combo → command (Ctrl+1… from CUIX) |
| `doubleclick.tsv` / `mouse.tsv` | 52 / 15 | object double-click action / mouse button macros |
| `fonts.txt`, `templates.txt`, `plotstyles.txt` | 79 / 18 / 13 | SHX/TTF fonts, DWT templates, CTB/STB tables |
| `entity_dxf_dump.txt` | 33 KB | real `entget` dumps: 25+ entity types + 9 tables + dicts |
| `tmpl_acadiso.dwt.txt`, `tmpl_acad.dwt.txt` | | default template state: sysvars, layers, styles, dimstyles, layouts |
| `verified_wf1_floorplan.log`, `verified_wf2_layout_plot.log`, `verified_wf3_solids.log` | | step-by-step logs of the headless verifications |

Flags used everywhere: **S** scriptable (74mph "YES") · **H** hyphen variant needed · **N** interactive only ·
**C** present in core console (`getcname` hit) · **E** Express Tools.

## Scripts (`../scripts/`)

| Script | Purpose |
|---|---|
| `acad_lookup.py` | offline search: `python acad_lookup.py HATCH`, `--cmd`, `--sysvar`, `--alias`, `--cat`, `--json` |
| `run_console.py` | run a `.lsp`/`.scr` in `accoreconsole.exe` with the risk-free wrapper; prints decoded transcript + problems |
| `examples/wf1_floorplan.lsp` | verified 2D project (layers → geometry → hatch → dims → block/attrib → save) |
| `examples/wf2_layout_plot.lsp` | verified layout + viewport 1:50 + title block + `-PLOT` to PDF (run on wf1.dwg) |
| `examples/wf3_solids.lsp` | verified 3D: box−cylinder, extrude, loft, sweep, revolve, slice, massprop |
| `examples/dump_entity_dxf.lsp` | reproduces `data/entity_dxf_dump.txt` |
| `examples/wf4_gear_pump.lsp` | verified 26-solid gear-pump assembly (involute gears, booleans, 29 interference checks, volume/mass log) |
| `examples/wf4_sheet.lsp` | A3 GA sheet for wf4: 5 viewports (exact 1:2 in model), BOM, notes, title block, `-PLOT` PDF |
| `examples/nc_interf_control.lsp` | negative controls proving the interference test (10304 mm³ / 690.5 mm³ / 0) |
| `acad_anatomy.py` + `anatomy_dump.lsp` | batch-measure anatomy of DWG files (layers, blocks, entity histogram, 3D, texts, layouts) |

Example lookup:
```
python scripts/acad_lookup.py --cmd -hatch
python scripts/acad_lookup.py --sysvar DIMSCALE
python scripts/acad_lookup.py --alias tr
python scripts/run_console.py --lsp scripts/examples/wf1_floorplan.lsp --cmd WF1
```

## Environment assumptions

- AutoCAD 2026 installed at `E:/AutoCAD 2026/` (acad.exe GUI; accoreconsole.exe headless). Other installs: adjust
  the path in `run_console.py` (`--exe` or `EXE_DEFAULT`).
- Default metric template `acadiso.dwt` (INSUNITS 4 = mm, MEASUREMENT 1, DIMSTYLE ISO-25, limits 420×297);
  imperial `acad.dwt` (INSUNITS 1, MEASUREMENT 0, DIMSTYLE Standard).
- `accoreconsole` cannot pick points / objects on screen: use LISP selection sets, entity names, `L`/`ALL` text, or
  filters — see `32-sources-and-limits.md` for the list of console gaps discovered.

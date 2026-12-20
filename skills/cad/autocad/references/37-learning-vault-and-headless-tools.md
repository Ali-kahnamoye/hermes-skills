# 37 — Learning vault and headless 3D tool chain (2026-12-19)

All training data now lives on E: (C: is nearly full): `E:/AutoCAD 2026/_learning/` (548 MB) and
`E:/AutoCAD 2026/_tools/` (the five headless CAD tools).

## Vault layout

| path | content |
|---|---|
| `_learning/solidtorial/` | **24 lessons x 20 files = 480 files (52 MB)**: `01-coordinates` .. `24-exploded-view-drawing`; per lesson metric ISO first-angle (a) + inch ASME third-angle (ia) sheets, practice part (b), DWG/DXF/PDF/STEP/STL; `catalog.json/.md`, `manifest.json` (url + sha256 per file), `NOTES.md` (143-command index, 6-module path). Licence: free to learn/teach, keep title block, no resale |
| `_learning/draftsperson/` | 150 free DWG blocks (145 DWG + 5 ZIP=31 DWG; 48 subcategories), `_manifest.jsonl`, `_batch_report.json` |
| `_learning/learnmech/` | 2 mechanical practice PDFs (298 p + 63 p) |
| `_learning/AutoCADPortfolio/` | MIT repo copy: 57 DWG + 50 PDF + 50 PNG (181 files) |
| `_learning/drills/` | `drill01_coordinates.lsp/.log/.dwg`, `drill02_offset.lsp/.log/.dwg`, `run_lsp.py`, README — headless rebuilds verified against analytic area/volume |
| `_learning/scripts/` | `solidtorial_harvest.py` (idempotent, --workers/--force/--catalog-only), `draftsperson_batch.py` |
| `_learning/skills_staging/` | source copies of the two staged skills before registration |
| `_learning/installers/` | openscad.zip, freecad.7z (361 MB), ODAFileConverter.msi (kept for re-install) |
| `_learning/catalog_sources.md`, `TOOLS_REPORT.md` | combined catalogue (source/files/MB/licence) and tool report |

studycadcam.blogspot.com is gone (Blogger 404; studycadcam.com times out) — recorded in
`_learning/studycadcam/_failure_report.json`; do not retry.

## Headless tool chain (see skill `headless-3d-cad-tools` for full recipes)

| tool | entry point on this host |
|---|---|
| AutoCAD 2026 accoreconsole | `E:/AutoCAD 2026/accoreconsole.exe /i file.dwg /s script.scr /l en-US` |
| ODA File Converter 27.11 | `E:/AutoCAD 2026/_tools/ODAFileConverter/SourceDir/ODAFileConverter.exe inDir outDir ACAD2018 DWG 0 1 "*.DXF"` |
| CadQuery 2.8.0 (Python 3.12 venv) | `E:/AutoCAD 2026/_tools/cq-venv/Scripts/python.exe script.py` |
| FreeCAD 26.3 (headless) | `E:/AutoCAD 2026/_tools/freecad/FreeCAD_26.3-Windows-x86_64/bin/freecadcmd.exe script.py` |
| OpenSCAD 2021.01 | `E:/AutoCAD 2026/_tools/openscad/openscad-2021.01/openscad.com -o out.stl in.scad` |
| Blender 5.3.1 | `E:/apps/blender-5.3.1-windows-x64/blender.exe -b --factory-startup --python s.py` |
| trimesh / numpy-stl | inside cq-venv (mesh validation, watertight test) |

Workflow: **CadQuery/FreeCAD** for parametric parts + STEP, **OpenSCAD** for quick CSG, **ODA** for
DWG↔DXF without AutoCAD, **AutoCAD** for DWG authoring/plot/sheets, **trimesh** for mesh verdicts.

## Drill harness (practice loop)

`E:/AutoCAD 2026/_learning/drills/run_lsp.py <file.lsp> <cmd> --out out.dwg` runs a .lsp in
accoreconsole on the blank seed DXF, prints `[DRn]` log lines, and can SAVEAS 2018. Lesson→drill
pattern: state dims → entmake / vl-cmdf sequence → `AREA _O` + `(getvar "AREA")` → `EXTRUDE` +
`MASSPROP ... _Y file` → parse `Volume:` → compare with the analytic value, log CHECK|OK/MISMATCH.

| drill | lesson | checks | result |
|---|---|---|---|
| drill01 | SL-006 coordinates (stepped plate 6 mm 100x60, step 30 over 40, chamfer 20x20) | area 4600.0000 mm², perimeter 308.2843, volume 27600.0000 mm³ | OK |
| drill02 | SL-008 offset (gasket 3 mm, 120x80 R15, band 12, 4xØ8) | volume 11512.566 mm³ = 3·[(120·80−(4−π)225) − (96·56−(4−π)9) − 4π·16] | OK |

Next: SL-007 two-boss link (R30/Ø30 + R18/Ø16, 90 apart), SL-009 angle bracket, SL-010 bell crank —
statements extracted in `_learning/drills/README.md`.

## Skill map after this pass

- `solidtorial-24-lessons` (new, cad/) — 24-lesson index + 317-line digest with dims/commands/rules.
- `headless-3d-cad-tools` (new, cad/) — tool matrix, verified CLI recipes, gotchas.
- `autocad` (this skill, v1.2.0) — + ref 37 (this file).

# Headless full-project pipeline (ezdxf → AutoCAD 2026 → DWG → PDF) — verified working set

Used 2026-12-18 to build `Desktop/AutoCAD-Full-Building-Project` (7 A1 sheets at 1:75 + 3D solid model). Working copy:
`C:\ProgramData\hermes\autocad\proj1\` (`gen/` generators, `out/` outputs, `source/` benchmark DWGs).

## Pipeline

1. **Author 2D in Python + ezdxf** (`gen/bldata.py` data, `gen/gen2d.py` helpers, `gen/gen2d_main.py` sheet layout).
   - Model in mm 1:1; one model-space region per sheet (x offset = 100000·k); draw annotation at `1:75` scale (`PS=75`,
     i.e. paper-mm × 75); 7 layouts = paper-space border + title block + ONE viewport: `view_height = 500*75`, ratio
     `view_height/height` = plot scale (75) — verify after save.
   - Set `doc.styles.get("Standard").dxf.font = "arial.ttf"` (SHX `txt.shx` has no `²`/`±`).
   - Dims: matplotlib-free manual chains (ext lines + line + oblique ticks + TEXT) on `A-DIMS` — immune to dim render issues.
   - Write a DXF (`doc.saveas`), then convert: `python dxf2dwg.py out.dxf out.dwg` → opens DXF in accoreconsole,
     `(command "_.AUDIT" "_Y")`, `(vl-cmdf "_.SAVEAS" "2018" path)`, `QUIT _Y`. Result: real DWG, AUDIT 0 errors.
2. **Plot every layout in ONE accoreconsole session** (`plot_layouts.py`):
   `-PLOT Y <layout> "DWG To PDF.pc3" "ISO full bleed A1 (841.00 x 594.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <pdf> Y Y`
   repeated per layout; ~15-25 s per sheet in one session vs 2 min per sheet cold start. Rasterize with pypdfium2.
3. **3D model**: Python emits `build3d.lsp` (data from `bldata.py`): `mkbox` = (command "_.BOX" "_non" p1 "_non" p2 h)
   with `CLAYER` preset; `mkcyl` = CYLINDER; `mk3dp` = entmake POLYLINE/3d polyline + VERTEX/SEQEND; layers via `-LAYER`.
   Open a blank ezdxf DXF (`blank3d.dxf`) → `(load "build3d.lsp")` → SAVEAS → `building_3d_model.dwg`.
4. **3D views**: one session, per view: `-VPOINT "1,-1,1"`, `ZOOM _E`, `-PLOT ... _E _F 0,0 Y acad.ctb Y <shade> <pdf> N Y`.

## Pitfalls (all hit and fixed)

- **SAVEAS to an existing file** asks `replace? <N>` and hangs the script → delete target first (or send `_Y`).
- **`-LAYER _OFF "A-*"`** turned OFF every layer in the drawing, not just A-* → pass an explicit comma list.
- **`-PLOT` shade plot** `_H` (legacy Hidden) silently drops 3D polylines (line-only entities vanish) → use `_A` (wireframe)
  for conduit-only views; `_H` is fine for solids-only isometric views. In paper-space layout plots the shade prompt is absent.
- **IMAGE entities (PNG) are NOT plotted** by accoreconsole (black-box: entity exists, plot is blank) → keep sheets vector.
- **ezdxf `if block:` is falsy for a fresh (empty) BlockLayout** → `if b is not None:` else blocks stay empty.
- **Shift helpers must also shift opening coordinates** (`op` s/e) — otherwise door arcs / window lines for horizontal walls
  are drawn at the origin (shows up as stray geometry on another sheet's viewport).
- **`setvar "DIMSTYLE" name` is rejected** → `(command "_.-DIMSTYLE" name)`.
- **Layout cleanup**: create all layouts BEFORE `doc.layouts.delete("Layout1")` (cannot delete last paperspace layout);
  after creating layouts, set the main paper-space viewport (id=1) layer to "0" or AUDIT reports `Paperspace vport layer Not "0"`.
- **`-PLOT` window corners** for a rotated 3D view are interpreted in the view, not WCS → use plot area `_E` for 3D views.
- Model/text styles inherited from `ezdxf.new(setup=True)` include OpenSans/Liberation styles; AutoCAD substitutes SHX fonts
  for them in accoreconsole (harmless warning lines in the log).
- Windows `cmd`-style tools: paths with backtick (username) break font/loading paths → stage work under `C:/ProgramData/hermes/...`.

## QA loop that worked

Render PDF → JPG (pypdfium2) → vision check per sheet with a fixed checklist (title block fields, dims present, overlaps,
clipping, missing symbols) → fix → bump version → re-plot. 8 versions (v1…v8) took ~3.5 h with ~15 vision passes.
Also numeric checks: dark-pixel row scans on the sheet raster to prove a dimension line exists at an expected paper position;
ezdxf bbox queries to find stray entities inside another sheet's viewport region.

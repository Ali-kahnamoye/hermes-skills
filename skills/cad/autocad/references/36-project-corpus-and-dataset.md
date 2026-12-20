# 35 — The AutoCAD project corpus: 14 sources, 3,795 records, 174 measured DWGs

Built 2026-12-18 from a live survey of the learning sites and a measured anatomy run over real
drawing files. Full evidence lives in `E:/auto cad ai/Dataset_Index/` (catalog, reports, tools).
Use this file when you must **think like the sites present projects**, imitate real drawing
conventions, or add/consume dataset records.

## 1. The sources — what they really are (measured, not claimed)

| # | source | records | what it really is | presentation | licence |
|---|---|---|---|---|---|
| 1 | **Autodesk Mechanical sample files** (download.autodesk.com, 12 DWG) | 12 | real mechanical parts/assemblies (gear_pump_subassy, gripper_assembly_new, robot_handling_cell, trolley_structure, pump_cover, pump_wheel…) | file list only: name + size + direct `.dwg` link. No statement/steps | none stated |
| 2 | **CADArtifex** 100 AutoCAD Exercises (+bundles) | 100 | book page: *"practice book… no step-by-step instructions"*; bundles 40 basic / 41 advanced / 15 assembly ($2.99–7.99); files behind login | title, author, ISBN, description, main features | paid product |
| 3 | **Solidtorial** AutoCAD bootcamp | 24 | **the only complete exercise record**: statement with key dimensions, dimensioned A3 sheet (ISO first-angle metric + ASME third-angle inch), command table, literal step-by-step input, second practice drawing, solution files DWG/DXF/PDF/STEP/STL | see §2 | free to learn/teach, keep title block, no collection resale |
| 4 | **shyamTGR/AutoCADPortfolio** (GitHub) | 57 | 30 2D drills (dimensioned PNG + DWG + PDF), 20 3D models (ACIS 3DSOLID), 7 practical projects (floor plan, foundation, elevations/section, stairs, door-bell circuit) | numbered files + dimensioned image; no text | MIT |
| 5 | **Autodesk AutoCAD sample files** | 19 | list of 18 DWG + 1 DWF (architectural/civil/mechanical examples, title blocks, visualization) | name + size + link | none stated |
| 6 | **LearnMech** | 2 | 298-page PDF (≈500 dimensioned practice drawings, images, assemblies list) + 63-page 3D lab manual (Exercises I–VII) | post text lists contents; PDF is the exercise | none stated |
| 7 | **AutoCAD Details** (autocaddetails.net) | 121 | paid library: 9,078 details in 115 priced categories; **lines only, no hatches/dims**; sample DWG links are dead (401/404), only a 13 MB PDF catalogue is alive | category + count + price; no per-detail info | proprietary, no refunds |
| 8 | **Draftsperson.net** | 3,342 | free block library (3,342 `/download/` links): furniture, people, doors, windows, symbols, MEP/HVAC, electrical, plumbing, steel, concrete, details, vehicles, title blocks, floor plans | block page: title, preview PNG, description, size, category, licence | free incl. commercial; no resale/re-hosting |
| 9 | **Autodesk AutoCAD LT sample files** | 22 | 22 DWG list (air_suspension, house_plan, landscape_plan, pumping_station, tallship, title blocks…) | name + link | none stated |
| 10 | Civil 3D KB article | 0 | only says samples live in the C3D 2015 install folder | — | — |
| 11 | Electrical symbols KB article | — | could not be reached (403 + no archive capture) | — | — |
| 12 | YouTube AutoCAD MEP course video | 0 | 25-topic course launch; practice-file link truncated | video only | — |
| 13 | **numikel/cad-drawings** (GitHub, MIT) | tool | agent skill: read/find/dump/diff/convert/render/measure/edit/plot/qa for DWG/DXF (needs ezdxf; DWG via ODA or AutoCAD COM) — see `reports/cad_drawings_adoption.md`; eval scenarios carry `expected_output` + assertions | the only source with pass/fail criteria | MIT |
| 14 | Autodesk Help "Part 1: 2D to 3D" seat-assembly | tutorial | UI step list for AutoCAD Electrical → Inventor export; files ship with the product | numbered UI steps | none |

Blocked from this host: `www.autodesk.com` (403 Akamai) → read via `web.archive.org`; Direct
downloads from `download.autodesk.com` and `solidtorial.com/files/` work.

## 2. How a project is presented (the "project record" grammar)

Only **Solidtorial** has all fields; use its structure as the canonical training-project template:

1. **Title** — short part/assembly name ("Stepped Plate", "Vise Jaw", "Gear Pump Subassy").
2. **Statement with key dimensions in words** — *"The part is a stepped plate 6 mm thick. Its outline
   is 100 mm wide at the bottom and 60 mm high on the left side; on the right a step drops the height
   to 30 mm over the last 40 mm, and the top left corner is chamfered 20 x 20."*
3. **Dimensioned drawing sheet** — A3, ISO first-angle (metric) or ANSI B third-angle (inch),
   1:1 in model space, layer per line type, dimstyle to copy, title block kept.
4. **Command table** — Command | Alias | what it does here.
5. **Step-by-step** with literal input (`@100,0`, `@0,28.2843<225`).
6. **Second practice drawing** — same geometry family with different sizes.
7. **Solution files** — DWG, DXF, PDF, STEP, STL.
8. **Rules/grading** — compare with the solution, measure lines (true size), volume check in 3D.
9. Estimated time 20–75 min per exercise.

Designing new projects (or records) → follow that order. Fields that no site publishes: tolerances,
surface finish, material specs as rules (Solidtorial lesson 20 covers surface-finish symbols as a
*drawing topic* only), scores/rubrics.

## 3. The catalog (`E:/auto cad ai/Dataset_Index`)

- **3,795 records**: DP 3,342 · AD 121 · CA 100 · AS 96 · AP 57 · ST 24 · LT 22 · AX 19 · AM 12 · LM 2
  (prefixes: DP draftsperson, AD autocaddetails, CA cadartifex, AP AutoCADPortfolio, AS AutoCAD 2026
  installed Sample, AM Autodesk mechanical, LT Autodesk LT, AX Autodesk sample files, LM learnmech,
  ST solidtorial).
- **By category**: Architecture 2,390 · Drafting_2D 401 · Civil 377 · Mechanical 368 ·
  MEP_Industrial 182 · Electrical 52 · 3D_Modeling 25.
- **examined**: listed 3,621 · inspected 174 (**174 DWG opened + measured in AutoCAD 2026**:
  96 installed samples + 57 portfolio + 12 Autodesk mechanical + 4 Solidtorial + 5 Draftsperson).
  A `solved` level exists too — see `01_Mechanical/Gear_Pump_Assembly_3D/`.
- Record schema: `project_id, title, category, subcategory, source, source_url, local_path, formats,
  difficulty, examined, description, skills[], tasks[], validation[], anatomy{slug, entities, layers,
  blocks_user, extent_xyz, has_3d, entity_3d}`. Files: `projects.json` / `.jsonl` / `.csv`.
- Difficulty rule used: Beginner = single views/blocks; Intermediate = would need multi-view
  judgement; Advanced = assemblies/complex; Expert (solved) = the gear pump.
- **Tasks / validation templates** used per category: e.g. mechanical → ["identify components",
  "read dimensions", "reproduce part", "check volume/mass"]; architecture → ["interpret plan",
  "lay out axes/walls", "add doors/windows/stairs", "dimension + title block"]; validation strings are
  honest and generic unless the source states them (`["Result matches reference drawing",
  "Dimensions/scale correct"]`).
- Multi-digit scale-up path: 3,342 Draftsperson blocks give breadth; the 174 inspected files give
  real conventions; the solved project gives ground truth with machine-checkable expectations.

## 4. Measured anatomy of real files (174 DWG, AutoCAD 2026) — imitate this

Numbers from `reports/anatomy_summary.md` (153 core files; the 21 downloaded samples behave the same):

- **Units**: Inches 44 %, Millimetres 44 %, Feet 7 %, Unitless 4.5 %. Autodesk samples are mixed;
  portfolio 2D is mm; the 3D parts are unitless/mm. Always set `INSUNITS`, `MEASUREMENT`, `LUNITS`.
- **Size**: entities/file median 42 (mean 617, max 12,994). A normal sheet = tens to a few hundred
  entities. Top entities: LINE 51 %, INSERT 14.5 %, LWPOLYLINE 11.8 %, ARC 6.2 %, TEXT 5.9 %,
  POLYLINE 2.2 %, DIMENSION 1.8 %, CIRCLE 1.5 %, MTEXT 1.2 %, HATCH 0.9 %. `LAYER 0` in 153/153,
  `Defpoints` in 102.
- **Layers**: mean 26, **median 6** (max 337 = xref-heavy sheet sets). Names: 63 % UPPER-CASE, 48 %
  hyphens (`A-WALL`), 28 % underscores, 12 % spaces. Common: 0, Defpoints, Dim, Title, MD_Visible,
  MD_Hidden, Text, Dimensions, Visible Edges, TB_* (title-block sets). Linetypes 81 % Continuous;
  hidden/center/dashed for the rest.
- **Blocks**: INSERT in 131/153 files; title blocks are blocks named `Title`/`Title Block`/`title`
  with ATTDEF tags (DATE, SHEET, PROJECT…). A sheet without INSERTs looks wrong.
- **Text styles**: median 3 (Standard, Annotative, ROMANS-115, SANSSERIFBOLD…); fonts txt/simplex/
  romans/arial. **Dimstyles**: median 2 — `Standard` 59 %, `ISO-25` 38 %; 51 % of files carry
  DIMENSION entities.
- **Layouts**: 69 % of files put entities in paper space; 31 % have a real sheet viewport (≥2
  viewports); custom layout names exist ("Plan 1 of 4", "Cover Sheet", "ELEVATIONS").
- **3D**: only 20/153 files (the portfolio 3D set): **all ACIS 3DSOLID**, 31 solids, 1–8 per file,
  volumes 5.5–3.8 M units³; **zero MESH / REGION / SURFACE** in the whole corpus. 3D files still live
  in model space with default Layout1/Layout2.
- **XREFs**: only 16/153 (Sheet Set samples, `.\Res\*.dwg`), drag in hundreds of `XREF|LAYER` layers.
- **Title-block vocabulary**: DATE, SHEET, PROJECT, CLIENT, SCALE, REVISION, REV, PLAN, SECTION,
  CHECKED, DRAWN BY, DRAWING NO., NAME, PHASE, CITY, CONTENT — spellings inconsistent (`DATE;` etc).
- **Sanity gate for generated drawings**: has layer 0 (+Defpoints), ≥1 INSERT, ≥1 text, dimensions for
  2D sheets, declared units; a file with 0 text/0 blocks/0 dims/INSUNITS 20 (the three broken desktop
  DXFs) is obviously not a real drawing.
- **Autodesk Mechanical samples** contain `ACAD_PROXY_ENTITY` (AutoCAD Mechanical parts/surfaces,
  4–46 layers, 5–76 blocks) — usable as reference, not editable in plain AutoCAD.
- **Solidtorial lesson DWGs**: 12 layers, 11 blocks, 46 LWPOLYLINE + 13 TEXT + 8 DIMENSION — the
  model of a clean exercise sheet.

## 5. Reusing this corpus in practice

- Ask the catalog first: `json.load(open("E:/auto cad ai/Dataset_Index/projects.json"))` → filter
  `category`, `source`, `examined == "inspected"`, `anatomy.has_3d`.
- For a new exercise: pick a category + difficulty from the catalog, then write the record fields
  (§2), model it with the playbook (`35-heavy-3d-assembly-playbook.md`), add `expected_result.json`
  (solid count, volumes, interference 0, mass, sheet PDF 1 page) like the solved gear pump.
- For a new dataset record: use the same schema; set `examined: listed|inspected|solved` truthfully;
  never invent counts (this corpus was built with measured numbers only).
- Licences: see §1 — do not publish Draftsperson/Solidtorial collections; Autodesk sample pages carry
  no licence text (personal/educational use); MIT applies only to the GitHub repos.
- Tools for batch work: `Dataset_Index/tools/acad_anatomy.py` (+ `anatomy_dump.lsp`,
  `anatomy_report.py`) measures any DWG folder; `build_dataset.py` + `write_readmes.py` regenerate
  the index and READMEs.


## 6. Second solved seed project (same day): 4-storey office building package

`E:/auto cad ai/Project_4Storey_Building/` — full multidiscipline conceptual package built from one parametric
data set (`05_SCRIPTS/bdata.py` + `bmep.py`): **2,662 3DSOLID objects** in 8 discipline DWGs (ARC 1347, STR 330,
ELE 421, PLB 118, GAS 10, HVAC 204, FIRE 199, ELEVATOR 33) + `MASTER_3D.dwg` with 8 relative XREFs, 26 A1 sheets
(layouts in `DRAWINGS_2D_SET_26sheets.dwg`, one merged 26-page PDF), 0 cross-discipline clashes after 4 fix
passes (73→16→1→0 groups), maintenance-clearance checks, xlsx schedules, contact-sheet board, zip package.
Working pattern: Python data → (a) LISP emitter → accoreconsole builds solids (SAVEAS 2018), (b) ezdxf sheet
generator (paper*scale local coords, layout viewport centre = 420.5·S, 327.5·S so local = paper×S) → dxf2dwg →
one-session `-PLOT` per layout (quote the PDF path: spaces in "E:/auto cad ai" break unquoted -PLOT scripts!) →
pymupdf merge → previews. Corridor lane plan + clash-fix log in `00_DOCS/CLASH_REPORT.md`; assumptions in
`00_DOCS/ASSUMPTIONS.md`.

**Rebuild from scratch** — `05_SCRIPTS/run_all.py`, an 11-step orchestrator in dependency order:
clash.py → gen3d.py → build3d_all.py → rename `ELEV_3D.dwg`→`ELEVATOR_3D.dwg` → MASTER_3D.dwg → gen_sheets.py →
make_pdf.py → clash_report.py → schedules.py → 3d_views.py → assemble.py. Each step logs `[OK]/[FAIL] name N.Ns` to
`_work/log/run_all.log`; a failed step stops the run, fix it and resume with `--from N`; the tail prints the measured
verification (clash groups/volume, merged PDF page count, zip MB, TOTAL SOLIDS from the build logs = 2662). A full rebuild reproduces the same solids/clash counts (DWG byte sizes drift slightly with handle order); on this
host it is ≈3 min (8 DWGs 40 s, MASTER 8 s, 26 plots 25 s, 6 views 46 s, assemble 12 s).
The MASTER step must run with `cwd = _work/dwg` — relative XREF attaches resolve against the process CWD (SKILL.md
golden rule), otherwise it "cannot be found" while the step still exits 0. Verification pass after a rebuild: solids
sum from `_work/log/build_*.out` (`BUILD3D_COMPLETE solids=`), `clash_pairs.json` = 0 groups, merged PDF = 26 pages
841×594, reopen `01_DWG/MASTER_3D.dwg` in accoreconsole → `Total Xref(s): 8` + `AUDIT` 0 errors.

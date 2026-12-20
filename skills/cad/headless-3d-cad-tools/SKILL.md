---
name: headless-3d-cad-tools
description: "Headless 3D CAD: FreeCAD, CadQuery, OpenSCAD, Blender CLI."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [cad, 3d, headless, freecad, cadquery, openscad, blender]
---

# Headless 3D CAD tools

## When to Use

Use when the task is 3D CAD without a GUI (parametric parts, scripted booleans, STEP/STL export, DWG↔DXF batch conversion, mesh checks, Blender CLI) — every tool listed is already installed on E:.

Use when the job is 3D CAD / solid modelling **without a GUI**: parametric parts, scripted booleans, STL/STEP export, mesh sanity checks, batch DWG<->DXF conversion, or driving Blender from the command line. All paths below are verified on this Windows host (2026-12-19); tools live on `E:` - never install to `C:`.

## Tool matrix (all verified installed)

| Tool | Licence | Path on this host | CLI entry point | Script language | Exports | Status |
|---|---|---|---|---|---|---|
| OpenSCAD 2021.01 | GPL-2.0-or-later | `E:/AutoCAD 2026/_tools/openscad/openscad-2021.01/` | `openscad.com -o out.stl in.scad` | OpenSCAD (.scad) | STL, OFF, AMF, 3MF, DXF, SVG, PNG | verified |
| FreeCAD 26.3.0 | LGPL-2.1-or-later | `E:/AutoCAD 2026/_tools/freecad/FreeCAD_26.3-Windows-x86_64/bin/` | `freecadcmd.exe script.py` or `-c "code"` | Python (FreeCAD / Part / Mesh API) | STEP, STL, IGES, DXF, FCStd | verified |
| CadQuery 2.8.0 (OCP 7.9.3) | Apache-2.0 | venv: `E:/AutoCAD 2026/_tools/cq-venv/` | `.../cq-venv/Scripts/python.exe script.py` | Python (CadQuery API) | STEP, STL, DXF, SVG, 3MF | verified |
| ODA File Converter 27.11 | free, proprietary (ODA EULA, no redistribution) | `E:/AutoCAD 2026/_tools/ODAFileConverter/SourceDir/` | `ODAFileConverter.exe inDir outDir ACAD2018 DWG 0 1 "*.DXF"` | positional args only | DWG <-> DXF (R12..ACAD2018) | verified |
| Blender 5.3.1 | GPL-3.0-or-later | `E:/apps/blender-5.3.1-windows-x64/` | `blender.exe -b --factory-startup --python s.py` | Python (bpy) | STL, OBJ, GLB, FBX, PNG | verified |
| trimesh 5.2.5 + numpy-stl 4.1.4 | MIT / BSD-3-Clause | inside `cq-venv` | `cq-venv/Scripts/python.exe` | Python | mesh checks, repairs | verified |

## Verified recipes (actual outputs from this host)

Set these once per shell:
```bash
T="E:/AutoCAD 2026/_tools"; L="E:/AutoCAD 2026/_learning/tmp"
```

### OpenSCAD - CSG, STL and PNG preview
```bash
cd "$T/openscad/openscad-2021.01" && ./openscad.com --version      # -> OpenSCAD version 2021.01
./openscad.com -o "$L/cube.stl" "$L/cube.scad"
./openscad.com -o "$L/cube.png" --imgsize=400,300 --camera=0,0,0,60,0,45,120 "$L/cube.scad"
```

### FreeCAD - Python API via freecadcmd (STEP + STL)
```bash
"$T/freecad/FreeCAD_26.3-Windows-x86_64/bin/freecadcmd.exe" --version
#   -> FreeCAD 26.3.0 Revision: 20261203 (Git shallow)
"$T/freecad/FreeCAD_26.3-Windows-x86_64/bin/freecadcmd.exe" "$L/fc_test.py"
#   fc_test.py: import FreeCAD as App, Part; box=doc.addObject("Part::Box","Box"); shape.exportStep("fc_part.step"); shape.exportStl("fc_part.stl")
#   -> FC_OK volume= 4000.0 faces= 6 ; fc_part.step 6854 B ; fc_part.stl 3869 B (8 verts, 12 faces, watertight)
"$T/freecad/FreeCAD_26.3-Windows-x86_64/bin/freecadcmd.exe" -c "import FreeCAD; print(FreeCAD.Version()[:3])"   # -> ['26', '3', '0']
```
Plain `python.exe` cannot `import FreeCAD` - always go through `freecadcmd.exe`.

### CadQuery - 10-line part to STEP + STL
```bash
"$T/cq-venv/Scripts/python.exe" "$L/cq_test.py"
#   cq_test.py: cq.Workplane("XY").box(20,20,10).faces(">Z").workplane().hole(6); cq.exporters.export(r,"cq_part.step"/"cq_part.stl")
#   -> cq ok; solids: 1 vol: 3717.26 ; cq_part.step 20216 B ; cq_part.stl 26084 B (260 verts, 520 faces, watertight)
"$T/cq-venv/Scripts/python.exe" -c "import cadquery; print(cadquery.__version__)"        # -> 2.8.0
```

### ODA File Converter - batch DWG <-> DXF (works headless, blocks until done)
```bash
ODA="$T/ODAFileConverter/SourceDir/ODAFileConverter.exe"
"$ODA" "E:\\AutoCAD 2026\\_learning\\tmp\\oda_in"  "E:\\AutoCAD 2026\\_learning\\tmp\\oda_out"  "ACAD2018" "DWG" 0 1 "*.DXF"
#   -> oda_out/test.dwg 11385 B, header AC1032 (AutoCAD 2018) ; exit 0
"$ODA" "E:\\AutoCAD 2026\\_learning\\tmp\\oda_out" "E:\\AutoCAD 2026\\_learning\\tmp\\oda_back" "ACAD2018" "DXF" 0 1 "*.DWG"
#   -> oda_back/test.dxf 74034 B ; exit 0
```
Args: `<inDir> <outDir> <outVersion> <outType> <recurse 0|1> <audit 0|1> [filter]`. Use native backslash Windows paths; both dirs must exist; write output to a fresh dir.

### Blender 5.3.1 - headless mesh -> STL
```bash
"E:/apps/blender-5.3.1-windows-x64/blender.exe" -b --factory-startup --python "$L/bl_test.py"
#   bl_test.py: bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.mesh.primitive_cube_add(size=20, location=(0,0,10));
#               bpy.ops.wm.stl_export(filepath=r"E:\AutoCAD 2026\_learning\tmp\bl_part.stl")
#   -> BL_OK ['Cube'] ; bl_part.stl 684 B
```
Blender 5.x removed `bpy.ops.export_mesh.stl` - use `bpy.ops.wm.stl_export(filepath=...)`.

### STL sanity check with trimesh
```bash
"$T/cq-venv/Scripts/python.exe" - <<'EOF'
import trimesh
m = trimesh.load("E:/AutoCAD 2026/_learning/tmp/fc_part.stl", force="mesh")
print(len(m.vertices), len(m.faces), m.is_watertight, m.extents.round(2), round(m.volume, 2))
EOF
#   -> fc_part: 8 12 True [20. 20. 10.] 4000.0 ; cube.stl: 104 208 True [20. 20. 10.] 3216.84 (hole dia 10)
```

## Gotchas

- **Spaces in paths**: quote everything. Give native Windows paths with forward slashes to native exes (`uv`, `python.exe`, `freecadcmd.exe`); git-bash `/e/...` paths get mangled (uv turned `/e/.../cq-venv` into `E:\e\...`).
- **OpenSCAD on Windows**: call `openscad.com` (console wrapper), not `openscad.exe`, for CLI. Stable release is 2021.01.
- **CadQuery venv**: Python 3.12.16 installed by `uv python install 3.12`; host 3.14 has no pip. cq-venv is ~1.1 GB (OCP/OCCT + numpy + scipy + vtk); first `import cadquery` takes a few seconds.
- **ODA**: downloaded directly (`https://www.opendesign.com/guestfiles/get?filename=ODAFileConverter_QT6_vc16_amd64dll.msi`, 33 794 048 B) but `msiexec /i ... /qn` and `/a` both hung (needs elevation). Unpacked with lessmsi (`E:/AutoCAD 2026/_tools/lessmsi/lessmsi.exe`) into `ODAFileConverter/SourceDir/`; the exe runs standalone. Keep the output type a bare word (`DWG`/`DXF`) and filter quoted (`"*.DXF"`).
- **No GUI**: never invoke `openscad.exe`, `freecad.exe`, `ODAFileConverter` with no args, `blender.exe` without `-b` - they open windows or block.
- **Network**: GitHub API is rate-limited on this IP; uv pip against default PyPI worked; if it stalls retry with `--index-url https://pypi.tuna.tsinghua.edu.cn/simple`. Big downloads need `curl -L -m 600` and sometimes a retry.

## Use from Hermes

1. `terminal` runs bash - call tools by full quoted path, e.g. `"E:/AutoCAD 2026/_tools/cq-venv/Scripts/python.exe" part.py`.
2. Write the CAD script to `E:/AutoCAD 2026/_learning/tmp/` and export next to it; copy deliverables where the user wants them.
3. Pick by task: quick CSG/preview -> OpenSCAD; STEP + parametric Python -> CadQuery (or FreeCAD if OCC/Part API or FCStd is wanted); DWG/DXF exchange with AutoCAD 2026 -> ODA; meshes/renders/animation -> Blender; STL validation -> trimesh in cq-venv.
4. Paths are host-specific; on Linux/macOS re-install (`openscad`, `freecad`, `uv venv` + `uv pip install cadquery trimesh numpy-stl`, ODA from the same URL) and swap the paths.

## Install queue for the user

All five tools are installed and verified on `E:`; nothing is blocking. Optional follow-ups:

- **ODA proper install (GUI/elevation)**: right-click `E:/AutoCAD 2026/_learning/installers/ODAFileConverter.msi` -> Install (default target `C:\Program Files\ODA\...`). Not required - the portable copy in `_tools/ODAFileConverter/SourceDir/` already works. Do NOT let it install to `C:` if space matters.
- **Re-run installs** (archives kept in `E:/AutoCAD 2026/_learning/installers/`): OpenSCAD zip, FreeCAD 7z (361 MB), CadQuery via uv venv python 3.12. See `E:/AutoCAD 2026/_learning/TOOLS_REPORT.md` for exact URLs.
- **Not installed / not needed**: FreeCAD weekly builds, CQ-editor GUI, ODA Viewer.

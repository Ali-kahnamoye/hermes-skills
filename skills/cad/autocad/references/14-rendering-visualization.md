# 14 — Rendering & Visualization (AutoCAD 2026)

How a 3D model looks on screen and in output: visual styles, materials, lights, sun/sky, cameras, rendering, animation, ViewCube/navigation and how to publish the result. Most presentation commands are GUI-only in AutoCAD 2026 (`console=0` in `data/commands.tsv` — absent from `accoreconsole.exe`); the ones that do work headless are flagged. **(verified)** marks behaviour confirmed in our AutoCAD 2026 core-console probes.

## 1. What runs where

| Works in `accoreconsole` (`console=1`) | GUI-only (`console=0`) |
|---|---|
| `VSCURRENT` (verified), `SHADEMODE`, `HIDE`, `REGEN`, `REGENALL` | `VISUALSTYLES` (VSM) |
| `LIGHTINGUNITS`, `DEFAULTLIGHTING`, `LIGHTGLYPHDISPLAY`, `SUNSTATUS`, `SKYSTATUS`, `LATITUDE`, `LONGITUDE`, `TIMEZONE`, `NORTHDIRECTION` | `LIGHT`, `LIGHTLIST`, `POINTLIGHT`, `SPOTLIGHT`, `DISTANTLIGHT`, `WEBLIGHT`, `SUNPROPERTIES`, `SUNSTUDY`, `GEOGRAPHICLOCATION` |
| `CAMERADISPLAY` (command form), `NAVVCUBE`, `NAVSWHEEL`, `NAVBAR`, `WALKFLYSETTINGS`, `3DWALK`, `3DFLY` (interactive — need a pointer), `-VPOINT`, `PLAN`, `ZOOM`, `-VIEW` | `CAMERA`, `ANIPATH`, `VIEW`, `NEWVIEW` |
| `3DORBIT`, `3DFORBIT`, `3DCORBIT`, `3DPAN`, `3DZOOM`, `3DSWIVEL`, `3DDISTANCE`, `3DCLIP` | `RENDER`, `RENDERWIN`, `RENDERWINDOW`, `RENDERCROP`, `RENDERPRESETS`, `RPREF`, `RENDEREXPOSURE`, `RENDERENVIRONMENT`, `RENDERONLINE`, `SHOWRENDERGALLERY` |
| `3DDWF`, `PUBLISH`, `-PLOT`, `EXPORTPDF` | `MATERIALS`, `MATBROWSEROPEN` (MAT, RMAT), `MATEDITOROPEN`, `MATLIB`, `MATERIALATTACH`, `MATERIALASSIGN`, `MATERIALMAP` (SETUV), `PNGOUT`, `JPGOUT`, `BMPOUT`, `WMFOUT` |

**Headless bottom line:** with `accoreconsole.exe` you can set the visual style on the current viewport (`VSCURRENT`), set the view (`-VPOINT`, `PERSPECTIVE`, `LENSLENGTH`), toggle lighting/sky/camera sysvars, and plot/export — but you cannot open material, light, camera, render or palette dialogs. Plan renders and material edits for the GUI session.

---

## 2. Visual styles

```
Command: VSCURRENT
Enter an option [2dwireframe/Wireframe/Hidden/Realistic/Conceptual/Shaded/shaded with Edges/shades of Gray/SKetchy/X-ray/Other] <2dwireframe>:
```
(**verified** — verbatim in the AutoCAD 2026 core console. Capitals are the shortcut letters: `X` = X-ray, `E` = shaded with Edges, `G` = shades of Gray, `SK` = Sketchy; `Other` applies a user-defined style by name.)

| Style | Look | Best for |
|---|---|---|
| `2dwireframe` | 2D wireframe pipeline: all edges, linetypes/lineweights honoured, no hidden-line removal | drafting on top of a model, fastest |
| `Wireframe` | 3D wireframe: all edges including back faces, no linetypes/lineweights | inspecting topology, quick orbit |
| `Hidden` | Wireframe with back edges removed (hidden-line removal) | checking silhouettes, plotting line views |
| `Realistic` | Shaded + materials + textures + smooth edges | material review, presentation; slowest of the shading styles |
| `Conceptual` | Smooth-shaded with flat colour by face and visible edges; ignores materials/textures (uses tone) | design review, diagrams |
| `Shaded` | Smooth Gouraud-shaded faces, no edges | quick form checks |
| `shaded with Edges` | Shaded plus visible (and optionally occluded) edges drawn | technical presentation, default "3D modelling" look |
| `shades of Gray` | Shaded in monochrome grey tones, edges shown | clean architecture/engineering visuals |
| `Sketchy` | Hand-drawn look: jittered edges, overhang, extended lines | concept sketches |
| `X-ray` | Semi-transparent faces (opacity), edges visible | seeing inside assemblies |
| `Other` | Any custom style defined in Visual Styles Manager | named in-house styles |

- **`VISUALSTYLES`** (alias `VSM`) opens the Visual Styles Manager: duplicate a built-in style, edit face/edge/background/lighting settings, set current or delete. GUI only.
- Visual style is a **per-viewport** property (saved with the drawing/viewport, and with named views). Set it on each layout viewport; `CVPORT` selects the viewport for scripts.
- **`SHADEMODE`** (aliases `SHA`, `SHADE`): legacy shading command (Gouraud/Gouraud+edges era). It still exists; prefer `VSCURRENT` in new work.
- **`HIDE`** (`HI`) regenerates the model with hidden lines suppressed in wireframe modes. `REGEN`/`REGENALL` re-tessellate after changing `FACETRES`/`ISOLINES`/`DISPSILH`.
- Display-quality sysvars (not styles): `FACETRES 0.5` (curved-surface tessellation 0.01–10), `ISOLINES 4` (wireframe lines per curved face), `DISPSILH 0` (silhouette-only wireframe), `VIEWRES` (circle/arc smoothness for zoomed display), `3DCONVERSIONMODE 1`.

**Visual-style sysvars** (per current viewport; defaults from `data/sysvars.tsv`)

| Sysvar | Def. | Controls |
|---|---|---|
| `VSEDGES` | 1 | Edge display mode (0 none, 1 isolines/edges, …) |
| `VSEDGECOLOR`, `VSEDGEJITTER`, `VSEDGEOVERHANG`, `VSEDGELEX`, `VSEDGESMOOTH` | BYENTITY, −2, −6, −6, 1 | Edge colour; sketch jitter/overhang/extensions; smooth edges |
| `VSFACESTYLE`, `VSFACECOLORMODE`, `VSFACEOPACITY`, `VSFACEHIGHLIGHT` | 0, 0, −60, −30 | Face shading style, colour mode, opacity (X-ray), highlight |
| `VSLIGHTINGQUALITY` | 1 | Lighting quality (0 none, 1 per-vertex, 2 per-pixel) |
| `VSMATERIALMODE` | 0 | 0 off, 1 materials on, 2 textures on |
| `VSSHADOWS` | 0 | Display shadows in viewport |
| `VSBACKGROUNDS` | 1 | Use style backgrounds |
| `VSSILHEDGES`, `VSSILHWIDTH` | 0, 5 | Silhouette edges and width |
| `VSINTERSECTIONEDGES`, `VSINTERSECTIONCOLOR`, `VSINTERSECTIONLTYPE` | 0, 7, 1 | Intersecting-edge display in X-ray/3D styles |
| `VSOBSCUREDCOLOR/EDGES/LTYPE`, `VSOCCLUDEDCOLOR/EDGES/LTYPE` | BYENTITY, 1, 1 | Hidden-edge display for `shaded with Edges` |
| `VSHALOGAP`, `VSHIDEPRECISION`, `VSISOONTOP` | 0, 0, 0 | Halo gap, hide precision, isolines on top |
| `VSMONOCOLOR` | RGB:255,255,255 | Mono colour for `shades of Gray` |
| `VSACURVATURELOW/HIGH/TYPE` | −1.0 / 1.0 / 0 | Curvature analysis range and type |
| `VSADRAFTANGLELOW/HIGH`, `VSAZEBRACOLOR1/2`, `VSAZEBRADIRECTION/SIZE/TYPE` | −3 / 3, RGB 255,255,255 / RGB 0,0,0, 90 / 45 / 1 | Draft-angle range; zebra colours, direction, size, type |

Console example (verified prompt; `E` = `shaded with Edges`, `G` = `shades of Gray`, `X` = `X-ray`, `SK` = `Sketchy`; `VSCURRENT` is a command, not a sysvar):
```
Command: VSCURRENT
Enter an option [.../Shaded/shaded with Edges/shades of Gray/SKetchy/X-ray/Other] <2dwireframe>: E
Command: FACETRES
New value for FACETRES <0.5000>: 5
Command: REGEN
```

---

## 3. Materials

| Command | Alias | Purpose |
|---|---|---|
| `MATBROWSEROPEN` | `MAT`, `RMAT` | Opens/closes the **Materials Browser** palette (document materials, library tree, search) |
| `MATEDITOROPEN` | — | Opens/closes the **Materials Editor** (appearance, colour, glossiness, reflectivity, transparency, cutouts, self-illumination, bump, maps) |
| `MATLIB` | — | Materials Library manager (open/load libraries) |
| `MATERIALS` | — | Legacy materials library/browser entry point |
| `MATERIALATTACH` | — | Attach materials **by layer** (dialog: drag material onto layer) |
| `MATERIALASSIGN` | — | Assign `CMATERIAL` to selected objects |
| `MATERIALMAP` | `SETUV` | Copy mapping (box/planar/cylindrical/spherical) from a source object/face to targets |
| `CMATERIAL` | sysvar (ByLayer) | Current material for new/assigned objects |
| `VSMATERIALMODE` | sysvar 0 | 0 materials off, 1 materials on, 2 textures on |

**Workflow (GUI):**
1. `MATBROWSEROPEN` → expand **Autodesk Library** (or My Materials Library) → pick a category (Wood, Brick, Glass, Metal, Siding, Roofing, Wall Paint, Sitework …) → click a material to add it to **Document Materials**.
2. Prefer **attach by layer** (`MATERIALATTACH`, ribbon: Attach By Layer): drag materials onto layers (`A-WALL-EXTR`, `A-DOOR`, `A-FLOOR` …). Layer-level assignment stays manageable; per-object/face via `MATERIALASSIGN` or the Properties palette.
3. Fine-tune in `MATEDITOROPEN` (pencil icon on the document material): **Appearance** (colour, Glossiness, Highlights metallic/non-metallic, Reflectivity, Transparency, Cutouts, Self Illumination, Bump), **Maps** (Diffuse, Bump, Opacity, Reflection, Cutout), **Texture Editor** on the image map (Brightness, Invert, Offset/Rotation/Scale/**Sample Size** = tile size, e.g. 710 mm for weathered shakes, real-world vs UV mapping).
4. Switch the viewport to `Realistic` (or `shaded with Edges` + `VSMATERIALMODE 1`) to see materials live.
5. Use `MATERIALMAP` (`SETUV`) to copy mapping from one object/face to others when tiles stretch on one part.

- Material definitions live **in the drawing** (Document Materials) and reference library assets; a drawing sent to another PC without the Autodesk Material Library renders with default `Global` material.
- `Global` is the default material on every layer. `CMATERIAL` defaults to `ByLayer`.
- Libraries: Autodesk Library + My Materials Library by default; `MATLIB` manages them; `MATERIALS` is the legacy route.
- **No material command works in `accoreconsole`** — the document's materials still render if present, but attachment/editing needs the GUI.

---

## 4. Lights

| Command | Alias | Light type |
|---|---|---|
| `POINTLIGHT` | `FREEPOINT` | **Point**: radiates in all directions from one location |
| `SPOTLIGHT` | — | **Spot**: cone from a point — hotspot angle, falloff angle, target |
| `DISTANTLIGHT` | — | **Distant**: parallel rays — one "to" vector; sun-like |
| `WEBLIGHT` | — | **Web**: photometric light with an IES distribution file (manufacturer data) |
| `LIGHT` | — | Legacy light dialog (`Enter light type` etc.); superseded by the four commands |
| `LIGHTLIST` | — | Shows/hides the **Lights in Model** palette |
| `LIGHTGLYPHDISPLAY` | command + sysvar 1 | Shows/hides light glyphs in the viewport (console=1) |
| `LIGHTSINBLOCKS` | sysvar 1 | Lights inside blocks participate |

- **Lighting units — `LIGHTINGUNITS`** (default **2** in acadiso.dwt):
  - `0` = no lighting units, standard/generic lighting (legacy intensity).
  - `1` = American lighting units (foot-candles/foot-lamberts).
  - `2` = International SI units (lux, candela, candela/m²) with photometric lighting.
  - Sky/sun background options require a **non-generic** setting (1 or 2) per the manual.
- **`DEFAULTLIGHTING`** (1): when on and no user lights exist, AutoCAD adds default lights to illuminate the scene. **`DEFAULTLIGHTINGTYPE`** (1): default light type used (0 = distant, 1 = point — set before rendering interiors vs exteriors).
- **Creating a light:** place it (command line: `Specify location:`), then name/tune it. The classic command-line option prompt (documented in Mastering AutoCAD 2010; later releases moved most tuning to the Properties palette) was `Enter an option to change [Name/Intensity/Status/.../Color/eXit] <eXit>:`. Give every light a descriptive name.
- **Light properties (Properties palette / LIGHTLIST double-click):**
  - General: Name, Type, On/Off, **Shadows** (Off / Soft / Sharp / Soft mapped), **Intensity factor**, **Filter color**, Plot glyph.
  - Photometric: **Lamp intensity** (cd / lm), **Lamp color** (temperature in K or RGB filter), resulting intensity, resulting colour.
  - Geometry: Position X/Y/Z, Target X/Y/Z (and the light glyph).
- **Technique:** start with sun + sky for exteriors; for interiors add point lights at ceiling height or spot/web lights for fixtures. Turn `DEFAULTLIGHTING` off once you rely on your own lights so the default lights don't flatten the scene. `LIGHTLIST` shows every light and lets you switch them on/off for test renders.
- Shadows: enable `VSSHADOWS` 1 for viewport previews (needs graphics support); render shadows are set per light and in Render Presets/Advanced Render Settings (Mode Simple/Sorted/Segment; Shadow Map).
- Console: creation commands are absent; only the sysvars (`LIGHTINGUNITS`, `DEFAULTLIGHTING`, `DEFAULTLIGHTINGTYPE`, `LIGHTSINBLOCKS`) and `LIGHTGLYPHDISPLAY` are settable.

---

## 5. Sun, sky and geographic location

| Item | Type | Default / notes |
|---|---|---|
| `SUNSTATUS` | command + sysvar | 0; toggles sun lighting effects in the viewport |
| `SUNPROPERTIES` | command | **Sun Properties** palette: Status, Intensity factor, Color, Shadows; Sun disk appearance (scale 4.0, glow 1.0, intensity 1.0); Sun Angle Calculator (Date, Time, DST, Azimuth, Altitude, Source vector); Rendered Shadow Details (Type, Samples, Softness); Geographic Location |
| `SKYSTATUS` | command + sysvar | 0; turns the sky visual + sky lighting on/off in the viewport |
| `SUNSTUDY` | command | Opens the Sun Study dialog (lighting analysis); GUI-only, legacy |
| `GEOGRAPHICLOCATION` | command, aliases `GEO`, `NORTH`, `NORTHDIR` | Assign geographic location (Esri map service); sets latitude/longitude/time zone and north direction; place a location marker and pick the north direction |
| `LATITUDE` / `LONGITUDE` | sysvars | `37.7950` / `-122.3940` (acadiso.dwt defaults = San Francisco) |
| `TIMEZONE` / `NORTHDIRECTION` | sysvars | `-8000` / `0` |

- **There is no `SKYLIGHT` and no `BACKGROUND` command in the 2026 command set** (checked against `data/commands.tsv`), and no `GEOLOCATION` command — use `SKYSTATUS`, the **Render Environment & Exposure** palette (`RENDEREXPOSURE` / `RENDERENVIRONMENT`, alias `FOG`) and `GEOGRAPHICLOCATION` (plus the Online Map ribbon).
- **Background options** (palette → Background): a solid colour, another solid colour, a gradient (two colours + rotation), an image, or **Sun & Sky** (sky properties: intensity factor, status = Sky Background / Sky Background & Illumination). `Sun & Sky` needs `LIGHTINGUNITS` 1 or 2; "Sky Background & Illumination" contributes light to the scene and requires Final Gather not Off in the render settings.
- Workflow for a sun study: `GEOGRAPHICLOCATION` (set lat/long or pick on map; set north) → `SUNSTATUS` 1 (`SUNSTATUS`/Sun Status button) → `SUNPROPERTIES`: set date/time (e.g. 6/19, 3:00 PM), intensity factor, shadows softness → `SKYSTATUS` 1 for sky lighting → render.
- Console: `SUNSTATUS`, `SKYSTATUS`, `LATITUDE`, `LONGITUDE`, `TIMEZONE`, `NORTHDIRECTION` are settable with `setvar`; the palette commands are not.

---

## 6. Cameras, perspective and named views

| Command / sysvar | Notes |
|---|---|
| `CAMERA` (alias `CAM`) | Creates a **camera object** in model space: a location, a target, a lens length/FOV, name and clipping. Selecting it opens Camera Preview and grips (location, target, lens length). Double-clicking a camera makes its view current |
| `CAMERADISPLAY` | Sysvar/command: 0 hidden, 1 shown. `CAMERAHEIGHT` 0.0: default height of new cameras |
| `CAMERA` prompt chain (classic, Mastering AutoCAD 2010) | `Current camera settings:  Height=0'-0"  Lens Length=50.0000 mm` → `Specify camera location:` → `Specify target location:` → `Enter an option [?/Name/Location/Height/Target/LEns/Clipping/View/eXit] <eXit>:` |
| Camera properties | Name, position (X,Y,Z), target (X,Y,Z), lens length (mm, default `LENSLENGTH` 50), field of view (deg), roll, clipping on/off + near/far, display clipping |
| `PERSPECTIVE` | Sysvar 0/1 — switches the current viewport to perspective. `LENSLENGTH` 50.0 mm; `VIEWDIR`, `TARGET`, `VIEWCTR`, `VIEWSIZE`, `VIEWTWIST`, `BACKZ`, `FRONTZ`, `PERSPECTIVECLIP` (5.0) are read-only view state |
| `-VIEW` / `VIEW` / `NEWVIEW` | Named views. `-VIEW` console syntax: `Enter an option [?/Delete/Orthographic/Restore/Save/sEttings/Window]: S` → name; `R` restores. Named views store view direction, target, lens length, UCS and visual style (camera views appear as custom model views) |
| `PLAN`, `VPOINT`, `-VPOINT`, `3DORBIT` | Set the view without a camera object |

- Cameras **are** named views: name them descriptively (`Cam Southeast`); `-VIEW R <name>` restores a camera view without selecting the object. `CAMERA` is GUI-only; `-VIEW`, `PERSPECTIVE`, `LENSLENGTH` work in the console.
- Perspective shot: place the camera at eye level (or set `-VPOINT`), `PERSPECTIVE 1`, adjust `LENSLENGTH` (35 mm wide, 50 mm normal, 85+ mm telephoto), `ZOOM` to frame, `-VIEW S name`.
- `3DWALK`/`3DFLY` use `WALKFLYSETTINGS` (step size, speed, FPS); the result is a viewport view, not a camera object, until saved as a view.

---

## 7. Rendering

| Command | Alias | Purpose |
|---|---|---|
| `RENDER` | `RR` | Renders the current viewport (photorealistic/realistic shaded image) into the **Render window** |
| `RENDERWIN` | — | Brings up the most recent render in the Render window |
| `RENDERWINDOW` | `RENDSCR`, `RW` | Opens the Render window without rendering |
| `RENDERCROP` | `RC` | Renders only a rectangular crop area inside the viewport (border, click inside) |
| `RENDERPRESETS`, `RPREF` | `RFILEOPT`, `RP` | Render Preset Manager palette (create/edit/apply presets) |
| `RENDEREXPOSURE` / `RENDERENVIRONMENT` | — / `FOG` | **Render Environment & Exposure** palette: background, brightness/contrast/exposure, environment/fog |
| `RENDERONLINE` | — | Uploads the drawing and renders its 3D views with Autodesk Online Rendering Service |
| `SHOWRENDERGALLERY` | — | Opens the online render gallery in a browser |

**Render presets and output (GUI):**
- Preset list in the Render panel: `Draft`, `Low`, `Medium`, `High`, `Presentation` (`RENDERPRESETS` to edit: image size, quality samples, shadows, ray tracing, indirect illumination/Global Illumination/Final Gather, materials, fog).
- **Output size**: Render panel → Render Output Size → fixed sizes or "Specify Image Size" (e.g. 2000×1600 for a 10×8 in print at 200 dpi).
- **Render to a file**: Render panel → Render Output File (browse, choose type: TIF, PNG, JPG, BMP, TGA, …; options dialog for bit depth/compression/DPI). The next render writes the file and it appears with a disk icon in the Render window's history pane; otherwise the image exists only in the Render window until saved (Save from the Render window).
- The Render window keeps a history of session renders (right-click → Remove From The List) and shows Render Statistics (time, triangle count, light count, material count).
- **Render sysvars**: `RENDERLEVEL 5` (render quality level), `RENDERTIME 1` (render time limit), `RENDERTARGET 0`, `RENDERLIGHTCALC 1`, `RENDERUSERLIGHTS 1`, `SHADEDGE 3`, `SHADEDIF 70`.
- `RENDER`, `RPREF`, `LIGHT`, `SHADEMODE` carry status `CHANGED` in the 2026 catalogue (history notes, not removal). Legacy vars: `SHADEDGE` (0–3), `SHADEDIF` (diffuse/ambient 0–100).
- **`RENDER` is not available in `accoreconsole`**. To produce an image headlessly: plot the viewport with `-PLOT` using a raster-capable path (PDF/PNG plotter) and a shaded visual style, or run the GUI for a true render.

**Background for renders** = Render Environment & Exposure palette (`RENDEREXPOSURE`/`RENDERENVIRONMENT`): solid colour, gradient, image, or Sun & Sky (needs non-generic `LIGHTINGUNITS`; illumination needs Final Gather active — see §5). Background is also a view property in View Manager (older releases: "Background Override").

**Render checklist:**
1. Save the drawing.
2. Set the view: camera or `-VPOINT`, `PERSPECTIVE`, `LENSLENGTH`, frame with `ZOOM`.
3. Visual style: `Realistic` (or `shaded with Edges`).
4. `LIGHTINGUNITS` 1/2; `DEFAULTLIGHTING` as needed; add lights; `SUNSTATUS`/`SKYSTATUS` 1 for outdoor daylight; choose sun date/time in `SUNPROPERTIES`.
5. Assign materials (`MATERIALS`/`MATBROWSEROPEN`, `MATERIALATTACH` by layer).
6. Render Presets: pick/tune a preset; set output size; set Render Output File if the image must be saved.
7. `RENDER`; inspect the Render window; adjust exposure/background with `RENDEREXPOSURE`; repeat.

---

## 8. Animation

| Command | Purpose |
|---|---|
| `ANIPATH` | Saves an animation file of a camera moving and/or panning through the model. Choose the **Camera** path (point, line, arc, circle, polyline, spline) and **Target** path (none / point / path), pick the camera/target objects, set frames, duration/FPS, output format (WMV/AVI…), then Preview/Play and Save |
| `3DWALK`, `3DFLY` | Interactive walk/fly navigation; `WALKFLYSETTINGS` configures walking/flying speed, step size, FPS, and "frames per second" display |
| `NAVSMOTION` (alias `MOTION`) | ShowMotion: store and play camera "shots" (animated named views). GUI only |

- Typical `ANIPATH` recipe: draw a camera path (draw a circle/arc/polyline/spline around the building), optionally a target path; `ANIPATH` → Select Camera Path → pick path → Select Target → pick target path (or None) → Animation settings: frames (30–300), duration, FPS (15–30), resolution, format → Save.
- Walk-through clips: `3DWALK` with `WALKFLYSETTINGS` step/speed tuned; `3DWALK`/`3DFLY` are interactive and absent from the core console; `WALKFLYSETTINGS` and `NAVSWHEEL` are console-listed but still need a live pointer.

---

## 9. Navigation palettes, ViewCube and ShowMotion

| Item | Notes |
|---|---|
| `NAVVCUBE` (alias `CUBE`) | Toggles the ViewCube display; `NAVVCUBEDISPLAY` (3), `NAVVCUBEOPACITY` (50), `NAVVCUBELOCATION` (0), `NAVVCUBEORIENT` (1), `NAVVCUBESIZE` (4), `DISPLAYVIEWCUBEIN2D`/`DISPLAYVIEWCUBEIN3D` (ON) |
| `NAVSWHEEL` (alias `WHEEL`) | SteeringWheels: Zoom, Orbit, Pan, Rewind, Center, Walk/Look (full wheel for 3D users) |
| `NAVBAR`, `NAVBARDISPLAY` (1) | NavBar visibility |
| `NAVSMOTION` (alias `MOTION`) | ShowMotion panel for animated shots built from named views |
| `VIEWBACK`, `VIEWFORWARD` | Rewind view history (undo/redo of view changes) |
| `ORBITAUTOTARGET` 1, `WORLDVIEW` 1 | Orbit pivots on a model point; orbit/VPOINT input in WCS |
| `3DORBIT`, `3DFORBIT`, `3DCORBIT`, `3DPAN`, `3DZOOM`, `3DSWIVEL`, `3DDISTANCE`, `3DCLIP` | Orbit family; right-click menu switches modes mid-orbit |
| `-VIEW` / `VIEW` / `NEWVIEW` | Save and restore named views (the only scriptable way to store a presentation view) |
| `PERSPECTIVE`, `LENSLENGTH` | Perspective on/off, lens length |

- ViewCube: click faces for Top/Front/Right/…, corners for isometric views, edges for half-views; drag the compass ring for 90° steps; right-click for Home view, Previous view, and "Set Home View". `NAVVCUBE`, `NAVSWHEEL`, `NAVBAR` are console-listed but are display/tool toggles.
- Headless: only `-VIEW` (save/restore), `-VPOINT`, `PLAN`, `ZOOM`, `PERSPECTIVE`, `LENSLENGTH` give repeatable views.

---

## 10. Publishing rendered and shaded output

| Route | What you get | Notes |
|---|---|---|
| Render window → Save / Render Output File | Raster image (TIF/PNG/JPG/BMP/TGA) at preset size | True renderer; GUI only |
| `-PLOT` / `PLOT` / `EXPORTPDF` | PDF/DWF/plot from the current viewport or layout; shaded views depend on the **Shade plot** setting | `-PLOT`, `EXPORTPDF`, `PUBLISH` exist in the core console |
| `PUBLISH` | Batch sheets (DWF/DWFx/PDF/plotter) from page setups | `AUTOPUBLISH` for automatic publishing |
| `3DDWF`, `EXPORTDWF` (`EDWF`), `EXPORTDWFX` | 3D DWF/DWFx with orbitable geometry (`3DDWFPREC` 0–6) | `3DDWF` console=1 |
| `PNGOUT`, `JPGOUT`, `BMPOUT`, `WMFOUT` | Raster/WMF export of selected objects | GUI only; not the renderer |
| Render → clipboard / external image editor | Screen grabs | Last resort; use Render Output File |

**Plotting a shaded 3D viewport** — in the Plot/Page Setup dialog under *Shade plot* pick the mode: `As displayed` (uses the viewport's visual style), `Wireframe`, `Hidden`, `Rendered`, `Shaded`, `Shaded with edges`, `Shades of gray`, `Sketchy`, `X-ray`, or `Rendering` (rendered with lights/materials; much slower). For a PDF of a 3D view: set the viewport to the visual style you want, use a PDF PC3 (e.g. `DWG To PDF.pc3`), and keep the **Shade plot** = `As displayed` (default).

**Verified `-PLOT` chain (WF2, acadiso.dwt, layout "Layout1")** — reuse verbatim:
```
-PLOT Y Layout1 "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y
```
Field order: detailed config · layout · PC3 · paper size · units (M) · orientation (L) · upside-down (N) · plot area (L = Layout) · scale · offset · plot styles Y · CTB · lineweights Y · transparency N · scale lineweights N · paper-space-first N · hide paper space N · file · save page setup Y · proceed Y.
- For colour 3D output do **not** use `monochrome.ctb`; use `acad.ctb`, `none`, or a colour CTB; for shaded plots the CTB has little effect on rendered pixels.
- For a headless shaded PDF: set `VSCURRENT` to `shaded with Edges` (or `E`/`Realistic`), `-VPOINT`, `ZOOM E`, then the `-PLOT` chain with an appropriate PC3 and paper size; check the page setup's shade-plot default is `As displayed`.
- `EXPORTPDF` is the modern command-line/console alternative (console=1); `PUBLISH` (console=1) batch-publishes layouts with their page setups.

---

## 11. Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `RENDER`/`CAMERA`/`MATERIALS` "unknown command" in console | GUI-only (`console=0`) | run full AutoCAD; console-side use VSCURRENT + `-PLOT`/`EXPORTPDF` |
| Materials invisible in viewport | visual style not showing materials or `VSMATERIALMODE` 0 | `VSCURRENT Realistic` or `VSMATERIALMODE 1`/`2` |
| Viewport shading flat / faceted | `FACETRES` low, `VSLIGHTINGQUALITY` 0 | `FACETRES 5`, `VSLIGHTINGQUALITY 2`, `REGEN` |
| Linetypes/lineweights missing | the 3D `Wireframe` style ignores them; `2dwireframe` honours them | use `VSCURRENT 2dwireframe` for drafting views |
| Render is black | no lights and `DEFAULTLIGHTING` 0; or `LIGHTINGUNITS` 0 with photometric intensities | add lights or turn `DEFAULTLIGHTING` 1; use `LIGHTINGUNITS` 2 |
| Sky background unavailable | `LIGHTINGUNITS` 0 (generic) | set `LIGHTINGUNITS` 2 |
| Sky background lights nothing | Final Gather Off in render settings | set Final Gather Auto/On |
| Sun does nothing | `SUNSTATUS` 0 or date/time/night at the chosen location | `SUNSTATUS 1`, set date/time in `SUNPROPERTIES`, check `LATITUDE`/`LONGITUDE`/`TIMEZONE` |
| Render very slow | GI/Final Gather + high samples + large size + materials | Draft/Low preset, smaller size, turn off GI for previews |
| Render image lost after closing | Render window only keeps session history; image not saved | set Render Output File before rendering or Save from Render window |
| Shaded plot comes out wireframe | Shade plot setting = Wireframe/Hidden or wrong viewport active | set Shade plot `As displayed` in Page Setup |
| `SKYLIGHT`/`BACKGROUND` unknown | not 2026 commands | `SKYSTATUS`; `RENDERENVIRONMENT`/`RENDEREXPOSURE` palette |

---

## 12. Minimal GUI session for a presentation render

1. Open the 3D model; `SAVEAS` a copy.
2. `MATBROWSEROPEN` → load materials → `MATERIALATTACH` by layer → tweak tiles in `MATEDITOROPEN`.
3. `GEOGRAPHICLOCATION` → `SUNSTATUS 1` → `SUNPROPERTIES` date/time/intensity/shadows; `SKYSTATUS 1`.
4. Add interior/fill lights (`POINTLIGHT`/`SPOTLIGHT`/`WEBLIGHT`), name them, set intensities and colours; `DEFAULTLIGHTING 0`.
5. `CAMERA` or `-VPOINT` + `PERSPECTIVE 1` + `LENSLENGTH`; name the view; `VSCURRENT Realistic`.
6. `RENDERPRESETS`: tweak/create a preset (quality, size, shadows, GI); Render Output File if saving.
7. `RENDER` → review in Render window → adjust (`RENDEREXPOSURE`, light intensities, materials, sun time) → re-render → save image.
8. Animation: draw camera/target paths → `ANIPATH` → frames/FPS/format → save. Layout sheet: camera view in a layout viewport, Shade plot `As displayed`, plot/`PUBLISH` to PDF/DWF.

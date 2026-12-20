# Xrefs, Underlays and External Attachments (AutoCAD 2026)

External references (DWG xrefs), edit-in-place, bind, eTransmit, raster images, PDF/DWF/DGN underlays, PDF/DGN import, frame settings and point-cloud basics — with verified command-line chains from the AutoCAD 2026 core console.

## 1. Xref concepts

- An **xref** is a block reference (`INSERT` entity) whose block definition is loaded from an external DWG instead of being stored in the drawing. After `-XREF Attach` its `entget` is an ordinary insert: `(0 . INSERT) (2 . wf1) (10 0.0 0.0 0.0) (41 . 1.0) (43 . 1.0) (50 . 0.0) (70 . 0)` (verified).
- **Attach vs Overlay** (`XREFTYPE` 0 = attach default, 1 = overlay): an **attached** xref brings its own nested xrefs with it; an **overlay** hides the xrefs nested inside it when it is itself referenced by another drawing. Rule of thumb: *attach* the building model, *overlay* drawing sheets/title blocks to avoid circular references.
- The host stores path, insertion, scale, rotation, layer overrides and clip boundary. **Not xrefs:** raster images, PDF/DWF/DGN **underlays** (read-only references, no block definition), point clouds, and imported geometry (`PDFIMPORT`/`DGNIMPORT` creates real AutoCAD objects).

| Command | What it does | Notes |
|---|---|---|
| `XREF` (XR) | Xref palette: attach/list/manage references | Hyphen form `-XREF`; `CLASSICXREF` is the classic dialog (both core console = 1) |
| `-XREF` (XR) | Command-line xref management | `[?/Bind/Detach/Path/pathType/Unload/Reload/Overlay/Attach/Show] <Attach>` (verified prompt) |
| `XATTACH` (XA) | Attach a DWG as xref | Its command-line equivalent is `-XREF Attach` (catalogue: hyphen variant "Use -XREF A") |
| `EXTERNALREFERENCES` (ER) | Toggle the External References palette | GUI |
| `ATTACH` | Generic attach (DWG, image, PDF, DWF, DGN — whichever you pick) | GUI dialog |
| `XOPEN` | Open the xref/block source in its own window | See §6 |
| `XCLIP` (XC) | Clip an xref or block reference | See §5 |
| `XCLIPFRAME` | Frame visibility of clipping boundaries | 0/1/2, default 2 |
| `BIND` / `-XBIND` (XB) / `-XREF Bind` | Convert xref-dependent symbols into host symbols | See §7 |
| `REFEDIT` / `REFSET` / `REFCLOSE` | Edit a reference in place | See §8 |
| `ETRANSMIT` / `ERECEIVE` | Package/unpack drawing + dependencies | See §9 |
| `BLOCKTOXREF` | Convert an existing block (and all its inserts) to an xref | GUI |
| `NCOPY` / `BTRIM` / `BEXTEND` | Copy / trim / extend nested objects inside xrefs and blocks | GUI |
| `XLIST` | List xref/block properties of nested objects | GUI |
| `RECOVERALL` | Recover a drawing and its xrefs | GUI |
| `REDIR` | Redefine paths in xrefs, images, shapes, fonts | GUI |

## 2. Attaching an xref

### Verified `-XREF` prompt and attach chain (AutoCAD 2026 core console)

`probe/p12.lsp`, `p13.lsp`, `p15.lsp` attached `out/wf1.dwg` (contains layers `A-WALL`, `A-DOOR`, `A-DIMS`, `A-HATCH`, `A-TEXT`, `A-FURN` and a block) headlessly:

```
Command: -XREF
Enter an option [?/Bind/Detach/Path/pathType/Unload/Reload/Overlay/Attach/Show] <Attach>: _Attach
Enter name of file to attach: C:/ProgramData/hermes/autocad/out/wf1.dwg
Attach Xref "wf1": C:\ProgramData\hermes\autocad\out\wf1.dwg
"wf1" loaded.

Specify insertion point or [Scale/X/Y/Z/Rotate/PScale/PX/PY/PZ/PRotate]: 0,0
Enter X scale factor, specify opposite corner, or [Corner/XYZ] <1>: 1
Enter Y scale factor <use X scale factor>: 1
Specify rotation angle <0>: 0
```

Token form for scripts:

```
-XREF A "C:/path/source.dwg" 0,0 1 1 0
```

- Insertion point, X scale, Y scale and rotation mirror `-INSERT`. Non-uniform scaling of xrefs is allowed (`Scale X/Y/Z`); `Uniform` is not asked in this chain.
- The xref block name is the file name without extension (`wf1`); a duplicate block name produces `** Error: "wf1" is already a standard block in the current drawing. *Invalid*` (verified) — see §7.
- `XATTACH` (dialog) offers the same plus browse button, "Reference Type" (Attach/Overlay), scale, rotation and "Show Details".
- Paths may be full, relative or UNC; forward slashes (`C:/.../source.dwg`) work in `-XREF Attach` and LISP (verified). "Make Relative" in the palette needs the host drawing saved first.

### Listing xrefs (verified)

```
Command: -XREF
Enter an option [?/Bind/Detach/Path/pathType/Unload/Reload/Overlay/Attach/Show] <Attach>: ?
Enter xref name(s) to list <*>: *

Xref name                         Xref Type    Path
----------------------            ---------    ----------

"wf1"                             Attach       C:\ProgramData\hermes\autocad\out\wf1.dwg

Total Xref(s): 1
```

On an empty drawing the same query prints the header with no rows and `Total Xref(s): 0`. The palette shows the same information plus status (Loaded/Unloaded/Unresolved) and Found At.

## 3. Paths, unload/reload and unresolved xrefs

`-XREF` options work on one or more xref names (wildcards accepted):

| Option | Use | Verified behaviour |
|---|---|---|
| `Attach` / `Overlay` | Attach a DWG (as xref / as overlay) | Attach chain above |
| `Detach` | Remove the xref and its dependent symbols | — |
| `Path` | Re-point an xref to a new DWG path | — |
| `pathType` | Change how the stored path is resolved (relative/absolute) | — |
| `Unload` | Unload the xref (geometry hidden, reference kept) | `Xref "wf1": ...` / `"wf1" is unloaded.` |
| `Reload` | Reload the xref from disk | `Reload Xref "wf1": ...` / `"wf1" has not changed.` / `"wf1" has been restored.` |
| `Bind` | Bind the xref (see §7) | Prompt `Enter xref name(s) to bind:` |
| `?` | List xrefs and their paths | Table above |

- **Relative paths**: keep project folders portable — save the host DWG once, then set the reference's path to relative (palette: Saved Path edit / Make Relative; or `-XREF Path` with a relative path). Search order for unresolved names includes the host folder, the folders in `Options → Files → Project Files Search Path` for the current `PROJECTNAME`, and the support/library paths.
- **Unresolved xrefs**: when the DWG is missing or moved, the palette lists the reference as unresolved and no geometry appears. Fix by editing its path, reloading, or `REDIR` for a batch of files; `XREFNOTIFY` (0 none, 1 tray icon, 2 tray icon + alert dialog, default 2) controls alerts; `XREFCTL 1` writes `.xlg` log files next to the host drawing for tracing what was loaded.
- **Performance**: `DEMANDLOAD 3` (0 off, 1 on when source changed, 2 always), `XLOADCTL 2` (2 = open a copy, 1 = direct, 0 = off), `XLOADPATH` (temp copy folder); `RECOVERALL` repairs a drawing and its xrefs.
- **Gotchas**: renaming the source DWG breaks the path; two files with the same base name collide (the xref block name is the file name); circular/self references are refused. The palette refreshes on demand when files change on disk; in scripts `-XREF Reload *` refreshes everything.

## 4. Xref layers and their behaviour

Attaching `wf1.dwg` created xref-dependent layers named `xref|layer` (verified):

```
layers after attach: 0  wf1|A-WALL  wf1|A-DOOR  wf1|A-DIMS  wf1|A-HATCH  wf1|A-TEXT  wf1|A-FURN  Defpoints
block table after attach: wf1  *D|REF2 … *D|REF5  wf1|SYM
```

- Dependencies follow `<xrefname>|<symbolname>` (2026 syntax; older drawings used `XREF$0$LAYER`) for layers, blocks, dimstyles, text styles and linetypes. Xref layer **0** merges with host layer `0` (it takes host 0's colour/linetype/plot properties). Dependent layers cannot be purged, renamed or deleted while attached.

| Sysvar | Default | Effect |
|---|---|---|
| `VISRETAIN` | 1 | 1 = layer property overrides (on/off, freeze, colour, linetype, lineweight, plot style) made on xref layers in the host are **saved with the host** and survive reload; 0 = reload discards them and re-applies the source drawing's settings |
| `VISRETAINMODE` | 0 | Works with `VISRETAIN`: controls which overrides are retained on reload |
| `XREFLAYER` | "." (verified) | Layer for newly attached xrefs: `.` = use current layer (`CLAYER`); a layer name puts every new xref on that layer |
| `XREFOVERRIDE` | 0 | 1 = ignore host overrides for xref layers and draw them with their source-drawing properties (plot the xref "as published") |
| `XDWGFADECTL` | 50 | Fade level for xrefs while edit-in-place (`REFEDIT`); 0 disables fading |
| `XREFTYPE` | 0 | Default reference type for new xrefs: 0 attach, 1 overlay |
| `XREFNOTIFY` | 2 | Notification for updated/missing xrefs |
| `XREFCTL` | 0 | 1 = write `.xlg` xref log |
| `HIDEXREFSCALES` | 1 | Hide xref scales not used in the drawing from the scale list |

- **Gotcha:** `VISRETAIN 0` plus a reload silently resets colour/linetype tweaks made to xref layers (e.g. greyed background levels). Keep `VISRETAIN 1`, or set `XREFOVERRIDE 1` to make the xref draw exactly as its source.
- `XDWGFADECTL` fading is display-only — faded xrefs plot normally. A source layer's colour propagates on Reload when the host has not overridden that property.

## 5. Clipping xrefs and blocks — `XCLIP`

- `XCLIP` (alias `XC`): select the xref/block reference → `Enter clipping option [ON/OFF/Clipdepth/Delete/generate Polyline/New boundary] <New boundary>`. Press Enter to accept `New boundary`, then pick the boundary (rectangular corners; or choose `Polygonal`/`Select Polyline`/`Inverted` inside the boundary prompt). `Delete` removes the boundary; `ON`/`OFF` toggles clipping; `Clipdepth` sets front/back clipping distances for 3D references; `generate Polyline` creates a boundary polyline you can edit and reuse.
- `CLIP` is the newer generic command covering blocks, xrefs and viewports; `CLIPIT` (Express Tools: Extended Clip) adds arc/circle/polyline boundaries to `XCLIP`. A clipped reference shows only inside the boundary; grips on the frame let you edit the boundary.
- `XCLIPFRAME` (verified default 2): 0 = clipping boundary hidden, 1 = visible but not plotted, 2 = visible and plotted. When `FRAME` is 0/1/2 it overrides this sysvar (see §15).
- Gotchas: a clip boundary that is off-screen or inverted hides everything — check `XCLIP` → `ON`, delete/redraw the boundary; the clip boundary belongs to the host drawing and moves with the reference.

## 6. `XOPEN` — open the source drawing

`XOPEN` opens the external reference (or block) in a separate window in full AutoCAD. For an xref, the **source DWG** is opened so edits are written back to the referenced file when you save it. On returning to the host drawing, reload the xref (`-XREF Reload <name>` or the palette's Reload) to see the changes. `XOPEN` is scriptable (`YES`) but not present in the core console (`console=0`); in headless work open the source with `OPEN`/`-OPEN`-style access, edit, save, then reload in the host. `REFEDIT` (§8) differs: it saves changes back into the xref automatically on `REFCLOSE Save`.

## 7. Binding xrefs — `BIND`, `-XREF Bind`, `-XBIND`

**Binding** converts xref-dependent symbols (block definition, layers, dimstyles, text styles, linetypes) into ordinary host symbols, so the drawing no longer needs the xref. Two styles, selected by `BINDTYPE` or the `BIND` dialog:

| Bind style | `BINDTYPE` | Symbol naming | Result |
|---|---|---|---|
| **Bind** | 0 | `<xref>$0$<symbol>` | Collision-proof: unique names guaranteed. Verified: layers became `wf1$0$A-WALL`, `wf1$0$A-DOOR`, `wf1$0$A-DIMS`, `wf1$0$A-HATCH`, `wf1$0$A-TEXT`, `wf1$0$A-FURN` |
| **Insert** | 1 | `<symbol>` (prefix stripped) | Merges with existing same-named host symbols. Verified: layers became `A-WALL`, `A-DIMS`, `A-HATCH`, `A-TEXT`, `A-FURN` (a previously xbound layer kept `wf1$0$A-DOOR`) |

- Whole-xref bind from the command line: `(setvar "BINDTYPE" 0)` then `-XREF Bind wf1` (verified). The xref insert becomes an ordinary block reference; the drawing no longer reloads from the source file.
- `BIND` (dialog) lists xrefs with checkboxes for "Bind" vs "Insert" and a list of symbols to bind.
- `-XBIND` (alias `-XB`, also scriptable in core console) binds selected dependent symbols only. Verified prompts and result:

```
Command: -XBIND
Enter symbol type to bind [Block/Dimstyle/LAyer/LType/Style]: LA
Enter dependent Layer name(s): wf1|A-DOOR

1 Layer(s) bound.
layers after xbind: 0  wf1|A-WALL  wf1$0$A-DOOR  wf1|A-DIMS  wf1|A-HATCH  wf1|A-TEXT  wf1|A-FURN  Defpoints
```

- Symbol types: `B`/`Block`, `DI`/`Dimstyle`, `LA`/`LAyer`, `LT`/`LType`, `S`/`Style`; names use the `<xref>|<symbol>` form (wildcards accepted).
- **When to bind**: delivering a self-contained drawing, archiving, or flattening a reference you no longer want to update. Do **not** bind on a live project — the host stops tracking the source.
- **Gotchas (verified)**: after binding, re-attaching the same file fails with `** Error: "wf1" is already a standard block in the current drawing. *Invalid*` because the bound block still carries the name `wf1`; rename/purge the block (or start from a fresh drawing) before re-attaching. Binding does not resolve already-unresolved xrefs — reload/fix paths first. `BIND` is GUI-only (`console=0`); use `-XREF Bind` or `-XBIND` in scripts.

## 8. Edit in place — `REFEDIT`, `REFSET`, `REFCLOSE`

`REFEDIT` edits an xref or block definition directly in the host drawing (the reference is faded per `XDWGFADECTL`, other objects are locked).

- Workflow: `REFEDIT` → select the reference → *Reference Edit* dialog (identify reference; settings such as unique layer/name suffixing, lock non-working-set objects, prompt to save) → OK → the **working set** is the object(s) you can modify → edit with normal commands → `REFCLOSE` → **Save** reference changes or **Discard**.
- `REFSET` adds objects from the host drawing to the working set, or removes objects from it (`REFSET` → `Add`/`Remove` → select). Only objects in the working set can be edited; objects outside are faded and locked.
- `REFCLOSE` → `Save reference changes` writes edits into the xref source DWG (or block definition) and reloads the reference; `Discard` abandons them. Save/discard options are mirrored in the Refedit toolbar.
- Limits and gotchas: nested references are edited one level at a time; in-place editing is slow on large xrefs and conflicts with simultaneous edits (use `XOPEN` or edit the source file, then reload). Not all objects can be edited in place (proxy/3rd-party objects, some dimension/constraint setups); layers locked in the source, read-only source files, and network permission issues block saving.
- Command-line automation: the AutoCAD 2026 catalogue has **no `-REFEDIT`**; `REFEDIT` is dialog-driven (`sc=NO`), `REFSET`/`REFCLOSE` are marked scriptable but none of the three exists in the core console (`console=0`). For headless/batch edits open the xref file itself (`OPEN`), edit with LISP/script, save, then `-XREF Reload` in every host.

## 9. eTransmit — packaging drawings with xrefs

`ETRANSMIT` (File → eTransmit) builds a transmittal set: a ZIP (or folder) containing the drawing plus everything it references.

- Included by default: xrefs (recursively), raster images, PDF/DWF/DGN underlays, fonts, plot style tables (CTB/STB), plotter configurations (PC3/PMP), line-type/shape files, and the transmittal report (`report.txt`-style list of files and status). Optional: data links/Excel, sheet-set `.dst` files, unreferenced symbols, and the "bind xrefs" option that binds external references in the copied drawings (leaving the originals untouched).
- **Transmittal setups** (Add/Modify): package type (ZIP/folder), file format version (e.g. 2018 DWG, DXF, older releases), "Keep file paths" vs "Use organized folder structure" (copies into subfolders `Drawings/`, `Images/`, etc.), xref path options (make relative / bind), purge drawings, include fonts, password, FTP/email delivery.
- `ERECEIVE` unpacks a transmittal package on the receiving machine. `eTransmit` is GUI-only (`sc=NO`, `console=0`); in scripts use PowerShell/Python `zipfile` to bundle the DWG plus every path listed by `-XREF ?` / the External References palette, or use the Sheet Set Manager's *Archive* (which calls eTransmit for the sheets).
- Gotcha: eTransmit copies referenced files at the time it runs; if xrefs are already unresolved it cannot find them — fix paths first. Fonts shared system-wide (TTF) are not redistributed by default (licensing), so the recipient may see font substitution.

## 10. Raster images

| Command | What it does | Notes |
|---|---|---|
| `IMAGEATTACH` (IAT) | Attach a raster image (dialog) | `sc=NO`, `console=0` |
| `-IMAGE` (IM) | Command-line image management | Verified prompt: `Enter image option [?/Detach/Path/Reload/Unload/Attach/Show] <Attach>` |
| `IMAGEADJUST` (IAD) | Brightness, contrast, fade of an image (dialog) | `sc=NO` |
| `ADJUST` | Fade/contrast/brightness/monochrome for an image or underlay | GUI |
| `IMAGECLIP` (ICL) | Clip an image to a new boundary | `sc=YES`, `console=0`; `New boundary`/`Delete` |
| `IMAGEQUALITY` | High / Draft display quality | Draft speeds up display |
| `IMAGEFRAME` | Image frame visibility | 0 hidden, 1 visible not plotted (default 1), 2 visible and plotted |
| `TRANSPARENCY` | Background transparency for alpha PNG/TIFF | `ON`/`OFF`; `CETRANSPARENCY` holds the current setting |
| `IMAGEEDIT` | Launch an external image editor | GUI |
| `IMAGEASYNCWAIT` | Wait for background image loading | Script sync helper |

- `-IMAGE` chain: `Attach` asks for the image file name, insertion point, scale and rotation (same shape as `-XREF Attach`); `Detach`, `Path`, `Reload`, `Unload`, `Show`, `?` mirror the xref options. `-IMAGE ?` without images answers `No images in current drawing.` (verified in core console). Common formats: BMP, JPG/JPEG, PNG, TIF/TIFF, GIF. A Raster Image entity stores path, insertion point, pixel size and scale; keep paths relative and ship images with the DWG.
- **Transparency**: `TRANSPARENCY ON` makes alpha PNG/TIFF backgrounds see-through; `PLOTTRANSPARENCYOVERRIDE` (default 1) controls whether plot transparency is honoured. `RTDISPLAY 1` shows the full raster during real-time zoom/pan (0 = bounding box only, faster); `RASTERPERCENT 20`, `RASTERDPI 300`, `RASTERTHRESHOLD 20` tune raster plotting; `IMAGEASYNC 1` loads images in the background; `IMAGEHLT 0` highlights only the frame.
- **Gotchas**: `IMAGEFRAME 0` (or `FRAME 0`) makes an attached image look missing; moving the DWG without images gives "Image not found" (fix with `-IMAGE Path`); the frame itself plots when `IMAGEFRAME`=2.

## 11. PDF underlays and `PDFIMPORT`

| Command / sysvar | What it does | Notes |
|---|---|---|
| `PDFATTACH` | Attach a PDF page as an underlay (dialog) | `sc=NO`, `console=0`; prompt for file and page number |
| `-PDFATTACH` | Command-line form (not in the 2026 catalogue, not in console) | Expect the `-IMAGE`-style chain: file, page, insertion point, scale, rotation |
| `PDFLAYERS` | Turn optional-content (PDF layer) groups on/off | Underlay layers are read-only; display toggle only |
| `PDFCLIP` | Clip a PDF underlay to a boundary | `Polygonal/Rectangular/Delete` style boundary options |
| `PDFOSNAP` | Snap to vector geometry inside PDF underlays | Default 1; only for vector PDFs, not scans |
| `PDFSHX` | Treat SHX text in PDF underlays as searchable/selectable text | Default 1 (0 = off) |
| `PDFFRAME` | PDF underlay frame visibility | Default 1 (0 hidden / 1 visible not plotted / 2 plotted) |
| `PDFIMPORT` | Convert PDF geometry into AutoCAD objects (DWG entities) | `console=0`, GUI dialog |
| `PDFSHXTEXT` | Choose the SHX fonts compared when recognizing SHX text | Dialog |
| `IMPORT` (IMP) | Import PDF/DGN and other formats into the current drawing | `console=1`, `FILEDIA=0`; PDF branch runs PDFIMPORT |

- **Underlay vs import**: `PDFATTACH` only references the page (never editable); `PDFIMPORT` / `IMPORT` converts it to editable lines, polylines, hatches, TEXT/MTEXT and raster images.
- `PDFIMPORT` options (dialog and `PDFIMPORT*` sysvars): PDF, page, and what to import — vector geometry, TrueType text (as MTEXT), SHX text (to text when recognition finds a matching font, otherwise geometry) and raster images (written to `PDFIMPORTIMAGEPATH`, default `PDF Images`). `PDFIMPORTLAYERS 0`, `PDFIMPORTMODE 6`, `PDFIMPORTFILTER 8` control layer creation/filtering; `PDFSHXTEXT` sets the SHX font list used for recognition.
- **Typical "PDF to DWG" recipe**: `PDFIMPORT` (or `IMPORT` → PDF) → file → page → enable vector geometry + TrueType text (+ SHX text) → insert → verify scale against a known dimension (PDF user units are 1/72 in) → clean layers/linetypes, `AUDIT`. For multi-sheet sets import one page at a time, or attach underlays and clip.
- **Gotchas**: scanned PDFs contain only a raster image — the result is an attached image, not linework; PDFs from other CAD packages often break polylines into thousands of short segments and convert hatches into many lines; SHX text is initially line geometry unless recognition (PDFSHX/PDFSHXTEXT) succeeds; `PDFOSNAP` cannot snap to scanned or raster content; `PDFFRAME 0` hides underlay frames.

## 12. DWF/DWFx underlays

- `DWFATTACH` inserts a DWF or DWFx page as a read-only underlay (filedia dialog; page selection). `DWFCLIP` clips it, `DWFLAYERS` ("Edit Layers") toggles the DWF's own layers, `DWFOSNAP` (default 1) enables snapping to DWF geometry, `DWFFRAME` (default 2) controls its frame. `ADJUST` sets fade/contrast/brightness/monochrome for the underlay so it can sit behind your linework.
- DWF underlays cannot be edited or converted to AutoCAD objects; they are for reference and plotting. DWFx is the XPS-based variant. Use `-PLOT`/`EXPORTDWF`/`EXPORTDWFX`/`PUBLISH` to produce DWF/DWFx (see the plotting reference).
- `ULAYERS` and `UOSNAP` are the generic underlay layer-control / object-snap-on-toggle commands covering DWF, DGN and PDF underlays (`UOSNAP` default 1, `console=1`).

## 13. DGN underlays and import

- `DGNATTACH` attaches a MicroStation DGN file as an underlay; `DGNLAYERS` toggles its layers, `DGNCLIP` clips it, `DGNOSNAP` (default 1) snaps to its geometry, `DGNFRAME` (default 0 = hidden frame) controls the frame.
- `DGNIMPORT` converts a DGN file into AutoCAD objects instead of referencing it: `DGNIMPORTMODE 0`, `DGNIMPORTUNITCONVERSION 0` (unit mapping), `DGNIMPORTMAX 10000000` (element cap). `IMPORT` offers the same DGN branch.
- The AutoCAD 2026 command catalogue has **no `DGNEXPORT`**; to hand geometry to MicroStation use `EXPORT` (choose the DGN format in the dialog) or publish DWF/DWFx for viewing. 

## 14. Point clouds (brief)

- `POINTCLOUDATTACH` (PCATTACH) attaches scan/project files (RCP/RCS-style point cloud files) — insertion point, rotation, unit choice; the cloud is a reference object, not editable geometry.
- Display/management: `POINTCLOUDDENSITY 15` (percent of points shown), `POINTCLOUDRTDENSITY 5` (density during zoom/pan/orbit), `POINTCLOUDPOINTSIZE 2`, `POINTCLOUDPOINTMAX 10000000`, `POINTCLOUDLOD 10`, `POINTCLOUDBOUNDARY 1`, `POINTCLOUDCLIPFRAME 2`, `POINTCLOUDVISRETAIN 1`; `POINTCLOUDCROP`/`POINTCLOUDUNCROP`/`POINTCLOUDCROPSTATE` for crop regions; `POINTCLOUDSTYLIZE`/`POINTCLOUDCOLORMAP` for colour by intensity/elevation; `POINTCLOUDMANAGER` for scan visibility.
- Extraction tools: `PCEXTRACTCENTERLINE`, `PCEXTRACTCORNER`, `PCEXTRACTEDGE`, `PCEXTRACTSECTION`; point-cloud snaps `PNOD`, `PNEA`, `PEDG`, `PINT`, `PPED`, `PPER`.

## 15. Frame settings and generic underlay controls

`FRAME` (default **3**) governs all reference frames at once:

| `FRAME` | Meaning |
|---|---|
| 0 | No frames shown (harder to select references; `FRAMESELECTION 1` still lets you pick hidden frames) |
| 1 | Frames shown on screen, **not plotted** |
| 2 | Frames shown and **plotted** |
| 3 | **Individual settings apply** — each frame type follows its own sysvar (factory default) |

| Per-type sysvar | Default | Applies to |
|---|---|---|
| `XCLIPFRAME` | 2 | Xref/block clipping boundaries |
| `IMAGEFRAME` | 1 | Raster images |
| `PDFFRAME` | 1 | PDF underlays |
| `DWFFRAME` | 2 | DWF/DWFx underlays |
| `DGNFRAME` | 0 | DGN underlays |
| `POINTCLOUDCLIPFRAME` | 2 | Point-cloud crop boundary |

- `TFRAMES` (Express) toggles image/wipeout frames; `FRAMESELECTION 1` allows selecting a reference by its frame; `UOSNAP` toggles snapping for all underlays; `ULAYERS` edits underlay layers; `ADJUST` tunes fade for image/DWF/PDF underlays.
- **Gotcha:** setting `FRAME` to 0/1/2 overrides every per-type sysvar; set `FRAME 3` when you want `XCLIPFRAME`/`PDFFRAME`/`IMAGEFRAME` to matter again. Frame settings are saved in the drawing and affect plotting.

## 16. Gotchas and troubleshooting

| Symptom | Cause / fix |
|---|---|
| Xref not visible | Unloaded (`-XREF Reload <name>`), unresolved (fix path via `-XREF Path` or palette), layer Off/VP-frozen, or all geometry clipped (`XCLIP` → `ON`/`Delete`) |
| Xref layers lose colour tweaks after reload | `VISRETAIN 0`; set `VISRETAIN 1`. With `XREFOVERRIDE 1` local overrides are ignored on purpose |
| `-XREF Attach` fails after bind | Bound block still uses the file's base name → `** Error: "wf1" is already a standard block`; rename/purge the block or use a fresh drawing |
| Bind renames layers unexpectedly | `BINDTYPE 0` produces `xref$0$NAME`; set `BINDTYPE 1` (Insert) to strip the prefix and merge with same-named host layers |
| Edit-in-place disabled / objects locked | Not in the working set (`REFSET Add`), xref is read-only or on a locked layer, nested references must be edited level by level |
| Image/PDF underlay invisible | Frame hidden (`IMAGEFRAME`/`PDFFRAME` 0 or `FRAME 0`) makes an attached reference hard to find; `PDFOSNAP` cannot snap to scans |
| PDF import has no text | SHX text came in as line geometry (recognition failed) or the PDF is a scan (raster only); try `PDFSHXTEXT` font list or OCR externally |
| Xref plot ignores local layer colours | `XREFOVERRIDE 1` or xref layer colour overridden to ByLayer; check the palette/properties |
| Relative xref paths break after moving folders | Keep the same relative layout, use eTransmit, or re-point with `-XREF Path` |


## 17. Quick recipes

**Verified headless attach / list / unload / reload / bind sequence (core console):**

```
-XREF _Attach "C:/ProgramData/hermes/autocad/out/wf1.dwg" 0,0 1 1 0
-XREF ? *
-XREF _Unload wf1
-XREF _Reload wf1
(setvar "BINDTYPE" 0)
-XREF _Bind wf1
```

**Attach several drawings, then freeze one xref layer in the host:** `-XREF A <path1> 0,0 1 1 0`, `-XREF A <path2> 100,0 1 1 0`, `-LAYER F "xref2|A-DIMS" ""` (with `VISRETAIN 1` the freeze persists after reload).

**Self-contained deliverable:** `-XBIND` the needed symbols (or `-XREF Bind` all xrefs with the wanted `BINDTYPE`) → `ETRANSMIT` with "bind xrefs" if the recipient needs editable references → check `Total Xref(s): 0` after binding.

**PDF underlay, then tracing:** `PDFATTACH` (page) → `PDFCLIP` boundary → `PDFOSNAP 1` (+ `PDFSHX` for searchable text) → draw over it; use `PDFIMPORT` when real geometry is needed.

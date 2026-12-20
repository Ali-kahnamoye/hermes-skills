# AutoCAD Glossary (English)

Plain-English definitions of the names and concepts behind AutoCAD 2026's commands, system variables, objects and files — the vocabulary needed to read the command tables, prompt sequences and DXF dumps in the rest of this skill. Terms are grouped by theme; the term in each row is the one to type, look up in `data/commands.tsv` / `data/sysvars.tsv`, or expect to see in the interface.

## 1. Workspace and interface

| Term | Definition |
|---|---|
| AutoCAD | Autodesk's general-purpose 2D/3D CAD application (first release December 1982; this build is AutoCAD 2026, `ACADVER` 25.1). Draws in `.dwg` files. |
| Ribbon | The tabbed command strip across the top of the window (Home, Insert, Annotate, ...). Panels on each tab hold buttons that run commands. |
| Quick Access Toolbar | Small row of frequently used buttons (New, Open, Save, Undo, ...) next to the application menu; customisable. |
| Command line | Text area at the bottom (docked or floating) where you type commands, options and values. Press `Ctrl+9` to toggle. Everything scriptable is driven from here. |
| Model space | The unbounded 3D drawing area where geometry is created at real-world size (1 unit = 1 mm or 1 inch, depending on units). Active when `TILEMODE`=1. |
| Paper space | The sheet-like space of a layout (1 unit = 1 paper mm/inch) used for title blocks, notes and viewports. Active when `TILEMODE`=0. |
| Layout | A named paper-space sheet (tab next to Model). A drawing can have many layouts; each has its own page setup, viewports and paper-space geometry. |
| Model tab | Tab that switches to model space (`TILEMODE` 1). |
| Workspace | A saved arrangement of interface elements (ribbon tabs, palettes, toolbars) — e.g. Drafting & Annotation, 3D Modeling. Restored with `WSCURRENT`. |
| Palette | A floating/docked panel such as Properties, Layers, Tool Palettes, Sheet Set Manager, DesignCenter. |
| Rollover tooltip | Hover popup that shows an object's quick properties and command help. |
| ViewCube | Clickable cube in the top-right corner for switching to standard views and orbiting. `NAVVCUBE` toggles it. |
| Crosshairs | The cursor in the drawing area; its centre is the pick point. `CURSORSIZE` sets its size. |
| Pick box | The small square at the crosshair centre that must touch an object to select it (`PICKBOX`). |
| Grips | Small blue squares shown on a selected object; dragging one edits the object (move, stretch, rotate, ...). |
| Dynamic input | Tooltip-style fields next to the cursor that accept coordinates, lengths, angles and option keywords. `DYNMODE`. |
| Clean Screen | Maximises drawing area by hiding palettes and ribbon (`CLEANSCREENON` / `CLEANSCREENOFF`). |
| Transparent command | A command prefixed with an apostrophe (e.g. `'ZOOM`, `'OSNAP`) that runs while another command is waiting for input. |
| Alias | A short keyboard name for a command, stored in `acad.pgp` (e.g. `L` → `LINE`, `TR` → `TRIM`). 412 ship with AutoCAD 2026. |
| System variable | A named setting (e.g. `OSMODE`, `LTSCALE`, `DIMSCALE`) read or set by typing its name at `Command:`, in a script, or with `(getvar)`/`(setvar)` in AutoLISP. 1038 in the core 2026 console. |

## 2. Coordinates, units and drawing aids

| Term | Definition |
|---|---|
| WCS (World Coordinate System) | The fixed global coordinate system: X to the right, Y up, Z toward the viewer. Never changes. |
| UCS (User Coordinate System) | A movable coordinate system defined by an origin and X/Y axes (`UCS` command). Drawing, ortho and snaps operate relative to it. |
| Absolute coordinates | A point given as X,Y (or X,Y,Z) measured from the UCS origin, e.g. `100,60`. |
| Relative coordinates | A point offset from the previous point, written with `@`, e.g. `@50,0`. |
| Polar coordinates | Distance + angle, e.g. `50<30` (50 units at 30°); relative form `@50<30`. |
| Direct distance entry | Moving the cursor in a direction and typing a distance; the point is placed along the cursor direction. |
| Units | The format and precision in which coordinates, distances and angles are displayed (`UNITS`, `LUNITS`, `LUPREC`, `AUNITS`, `AUPREC`). They do not scale the drawing. |
| Insertion scale / INSUNITS | The drawing's intended unit for scaling inserted blocks/xrefs (`INSUNITS`: 4 = mm, 1 = inches). `MEASUREMENT` 1 = metric, 0 = imperial. |
| Limits | The drawing's rectangular boundary (`LIMITS`); used for grid display and `ZOOM ALL`. Not a hard boundary. |
| Grid | Non-plotting dot/line pattern in the drawing area (`GRIDMODE`, `GRIDUNIT`). |
| Snap | Cursor jump to fixed increments (`SNAPMODE`, `SNAPUNIT`). |
| Ortho mode | Constrains new segments to horizontal/vertical relative to the UCS (`ORTHOMODE`, F8). |
| Polar tracking | Shows and constrains to angles at a set increment (`POLARANG`, F10). |
| Object snap (OSNAP) | Snapping to exact points on objects: Endpoint, Midpoint, Centre, Intersection, Perpendicular, Tangent, Quadrant, Node, Insertion, Nearest, etc. (`OSMODE`, or type `OS`/`-OSNAP`). |
| Running object snap | OSNAP modes that stay active for every pick until switched off. |
| Object snap tracking | Alignment paths drawn from snap points so a point can be located by combining snaps (`OTRACK`, F11). |
| Aperture | Size of the OSNAP target box in pixels (`APERTURE`). |
| Point style | The shape used to display `POINT` objects (`PDMODE` = shape code 0–4, 32–36, 64–68, 96–100; `PDSIZE` = size). |
| PDMODE | System variable selecting the point glyph: 0 = dot, 1 = none, 2 = cross, 3 = X, 4 = vertical tick; add 32 for a circle around it, 64 for a square, 128 for a circle+square. |
| PDSIZE | System variable setting the display size of `POINT` objects (negative = percentage of viewport height). |
| Elevation | Current Z value for new objects (`ELEVATION`); geometry is drawn at that height in the XY plane. |
| Thickness | Extrusion thickness given to new objects (`THICKNESS`); a 2D object with thickness displays as an extruded surface. |
| Extents | The smallest rectangle enclosing all objects; `ZOOM E` fits it on screen. |
| Zoom | Change the view magnification (`ZOOM`; options Extents, Window, Previous, Scale, Object). |
| Pan | Move the view without changing magnification (`PAN`, or `-PAN` for point-to-point). |
| REGEN | Regenerate the display from the drawing database (`REGEN`, `REGENALL`). Needed after some variable changes. |
| Selection set | The group of objects selected for a command; referenced in LISP as a selection set and in later commands with `P` (Previous). |
| Window selection | Selecting only objects entirely inside the dragged rectangle (left-to-right drag). |
| Crossing selection | Selecting objects inside or touching the rectangle (right-to-left drag). |
| Window Polygon / Crossing Polygon | Irregular selection area (WP = only inside, CP = inside or touching). |
| Fence | A selecting line; every object it crosses is selected. |
| Lasso selection | Freehand selection loop (window or crossing behaviour depending on drag direction). |
| Quick Select | Dialog that builds a filtered selection set by object type and property values (`QSELECT`). |
| Filter | Named list of property conditions used to create selection sets (`FILTER`). |
| Selection cycling | When clicks land on overlapping objects, cycle through candidates (`SELECTIONCYCLING`, `Ctrl+W`). |
| Isolate / Hide objects | Temporarily hide everything except the selected objects (`ISOLATEOBJECTS`) or hide selected ones (`HIDEOBJECTS`); `UNISOLATEOBJECTS` restores. |

## 3. Objects and geometry

| Term | Definition |
|---|---|
| Entity / object | One item in the drawing database (line, circle, block reference, ...). Has DXF group codes describing its data. |
| LINE | Straight segment between two points. |
| XLINE (construction line) | Infinite line through a point in a direction; used as construction geometry. |
| RAY | Half-infinite line starting at a point and passing through another. |
| PLINE (polyline) | Single object made of connected line and arc segments; can be closed, have width, and carry bulge data for arcs. |
| 3D polyline | Polyline whose vertices have independent X, Y and Z; segments are straight only. |
| SPLINE | Smooth curve through or near fit points, or defined by control points (NURBS). |
| ARC | Section of a circle defined by three points, centre+start+end, or start+centre+angle. |
| CIRCLE | Circle defined by centre+radius, diameter, two points, or three points. |
| ELLIPSE | Ellipse defined by axis endpoints and the other half-axis distance. |
| DONUT | Filled ring made of two concentric polylines with width. |
| RECTANG | Rectangle built as a closed polyline; options for chamfer, fillet, width, elevation, thickness. |
| POLYGON | Regular polygon (3–1024 sides) inscribed in or circumscribed about a circle, or based on an edge. |
| POINT | Marker object, displayed according to `PDMODE`/`PDSIZE`. |
| REGION | 2D closed area with no interior detail; can be booleans, extruded, revolved, measured. |
| BOUNDARY | Command that creates a closed polyline/region from the enclosed area around a pick point. |
| HATCH | Object that fills an enclosed area with a pattern, solid fill or gradient; can be associative to its boundary. |
| Associative hatch | Hatch that updates when its boundary objects are edited; set by `HPASSOC` (1 = associative). |
| Gradient | Colour-blend fill created by `GRADIENT` or the Hatch command. |
| WIPEOUT | Object that masks the area behind it with the drawing background; created by `WIPEOUT` or `TEXTMASK`. |
| TEXT | Single-line text object with its own style, height, rotation and justification. |
| MTEXT | Multiline text object with internal formatting, word wrapping, columns, background mask and an optional width. |
| Attribute definition (ATTDEF) | The template for an attribute inside a block definition: tag, prompt, default value, mode flags. |
| Attribute (ATTRIB) | A text value attached to a block insert, created from an `ATTDEF`; each insert has its own value. |
| Block reference (INSERT) | An instance of a block definition placed at a position, scale and rotation. |
| MLINE (multiline) | Series of parallel lines created at once (`MLINE`, style from `MLSTYLE`). |
| SOLID | Filled 2D quadrilateral/triangle (legacy; HATCH SOLID is more flexible). |
| 3DFACE | Flat three- or four-sided surface between 3D points. |
| Mesh | Subdivision-surface object (vertices, faces, edges) for organic modelling; smooth with `MESHSMOOTH`, convert to solid with `CONVTOSOLID`. |
| 3D solid | True solid model (ACIS) with volume and mass properties; created by primitives, extrude, revolve, loft, sweep, booleans. |
| Surface | NURBS or procedural surface object with no volume (planar, lofted, extruded, revolved, swept, patched, blended); created by the `SURF...` commands and conversions. |
| Group | Named set of objects that are selected and moved together (`GROUP`, `-GROUP`, `UNGROUP`). |
| OLE object | Embedded/linked Windows object (spreadsheet, picture, Word document) placed in the drawing. |
| Raster image | Bitmap reference attached to the drawing (TIFF, PNG, JPG, ...) via `IMAGEATTACH`. |
| Underlay | Lightweight reference to a PDF, DWF/DWFx or DGN file, shown but not exploded into geometry. |
| Hyperlink | URL or file link attached to an object (`HYPERLINK`, `HYPERLINKBASE`). |

## 4. Layers, linetypes and properties

| Term | Definition |
|---|---|
| Layer | Named container of objects with shared colour, linetype, lineweight, plot style, visibility and lock state. Every object is on exactly one layer. |
| Layer 0 | The default layer. Objects in a block definition drawn on layer 0 take on the properties of the layer where the block is inserted. |
| Current layer | The layer new objects are created on (`CLAYER`). Change it with the Layers palette or `-LAYER S name`. |
| ByLayer | Property value meaning "use the layer's setting". |
| ByBlock | Property value meaning "use the setting of the block reference this object belongs to". |
| Colour index (ACI) | The 255 standard AutoCAD colours (1 = red, 2 = yellow, 3 = green, 4 = cyan, 5 = blue, 6 = magenta, 7 = white/black). |
| True colour | 24-bit RGB colour, optionally with a colour book name. |
| Linetype | Named dash/dot/gap pattern (CONTINUOUS, HIDDEN, CENTER, ...) loaded from `.lin` files (`LINETYPE`, `-LINETYPE`). |
| Complex linetype | Linetype that embeds text or shapes in the pattern (e.g. `FENCELINE1`, `GAS_LINE`). |
| Linetype scale | Per-object scale factor `CELTSCALE` and global `LTSCALE`; effective dash length = definition × both scales (and `PSLTSCALE` in layouts). |
| Lineweight | Display/plot width in 1/100 mm (e.g. 0.25 mm); `LWDEFAULT`, `LWDISPLAY`, `CELWEIGHT`. |
| Transparency | Object/layer opacity (0–90%); `TRANSPARENCYDISPLAY` turns display on. |
| Properties palette | Panel listing every property of the selection with editable values. |
| MATCHPROP | Copies properties (layer, colour, linetype, ...) from one object to others. |
| Layer state | A saved snapshot of all layers' on/off, freeze, lock, colour, linetype and lineweight settings (`LAYERSTATE`). |
| Layer filter | A saved rule (e.g. name contains `WALL`) used to group layers in the Layers palette. |
| Freeze / Thaw | Hiding a layer completely (not computed, regenerated or plotted) / restoring it. `-LAYER F` / `T`. |
| Off / On | Hiding a layer's objects without removing them from regeneration/plotting calculation. `-LAYER OFF` / `ON`. |
| Lock / Unlock | Locking prevents editing of objects on a layer but keeps them visible (and faded by `LAYLOCKFADECTL`). |
| VP Freeze | Freezing a layer only inside specific layout viewports (`VPLAYER`, `LAYVPI`). |
| Defpoints | Layer that holds dimension definition points; it never plots. |
| Object properties | Colour, layer, linetype, linetype scale, lineweight, transparency, thickness, elevation and plot style held on each object (the General group in the Properties palette). |
| BYLAYER vs explicit | An explicit property overrides the layer's setting; `-LAYER`-driven drafting keeps everything ByLayer for predictable plotting. |

## 5. Blocks, attributes, xrefs and references

| Term | Definition |
|---|---|
| Block definition | Named, stored collection of objects in the drawing's block table (`BLOCK`, `-BLOCK`); not displayed until inserted. |
| Block reference | One insert of a definition (`INSERT`, `-INSERT`), with position, X/Y/Z scale and rotation. |
| Base point | The origin of a block definition; the point placed at the insertion point. |
| Insertion point | The point where a block/xref is placed. |
| Block editor | Separate editing environment for a block definition (`BEDIT`, `BCLOSE`); saving updates all inserts. |
| Dynamic block | Block with parameters and actions so its shape can change per insert (stretch, flip, visibility, lookup, array, rotate). |
| Parameter / Action | The rule (e.g. linear distance) and the behaviour attached to it (e.g. stretch) in a dynamic block definition. |
| Visibility state | Named set of objects shown/hidden in a dynamic block; switched per insert or through a lookup. |
| Attribute tag | Unique identifier of an attribute inside a block (e.g. `ROOM_NO`); the tag is what `ATTOUT`/`ATTIN`, `GATTE` and data extraction use. |
| Attribute mode flags | Invisible, Constant, Verify, Preset — set when the `ATTDEF` is created (`AFLAGS`: 1, 2, 4, 8). |
| ATTREQ / ATTDIA | `ATTREQ` 1 prompts for attribute values on insert; `ATTDIA` 1 uses a dialog. Set both for unattended scripts. |
| BURST | Express command: explodes a block but leaves attribute values as plain text. |
| EXPLODE | Breaks a compound object into components; attributes revert to `ATTDEF`s, so values are lost. |
| External reference (xref) | A block-like reference to an external DWG file, reloaded when the file changes (`XREF`, `-XREF`). |
| Attach / Detach | Create / remove an xref. `-XREF A` attaches; `-XREF D` detaches. |
| Reload / Unload | Re-read the external file / keep the xref in the drawing but unload its geometry. |
| Bind / Xbind | Permanently merge an xref's named symbols (layers, blocks, styles) into the drawing (`XBIND`, `-XBIND`); `XREF` Bind converts xrefs to local blocks. |
| Overlay vs Attach | Overlay xrefs are not carried forward when the host drawing is itself xref'd; Attach xrefs are. |
| Nested xref | An xref referenced by another xref/block. |
| Clip / clipping boundary | Limit the visible part of an xref, block or image (`XCLIP`; `CLIPIT` for curved boundaries). |
| Proxy object | Placeholder shown when a drawing contains custom objects whose application is not installed. |
| WBLOCK | Writes a block definition or selection to a new DWG file (`-WBLOCK`). |
| Raster image / IMAGEATTACH | Image reference; `IMAGEFRAME` controls frame visibility/plotting. |
| PDF underlay | Reference to a PDF page (`PDFATTACH`); supports snap and text/graphics selection (`PDFOSNAP`, `PDFSHX`). |
| DGN / DWF underlay | References to DGN or DWF/DWFx files (`DGNATTACH`, `DWFATTACH`). |

## 6. Text, dimensions and annotation

| Term | Definition |
|---|---|
| Text style | Named combination of font (SHX or TTF), height, width factor, oblique angle, and (for SHX) big-font (`STYLE`, `-STYLE`). |
| Justification | Alignment of text relative to its insertion point: left, centre, right, middle, MC, TL, BR, etc. (`TJUST` for existing text). |
| Annotation | Any explanatory object: text, dimensions, leaders, tables, revision clouds. |
| Annotation scale | The scale associated with annotative objects and the current viewport/model (`CANNOSCALE`); annotative objects display/plot at the correct size automatically. |
| Annotative object | Object with one or more annotation scales; its effective size scales with the viewport scale. Represented by `ANNOALLVISIBLE`, `ANNOAUTOSCALE`. |
| DIMENSION | A dimension object (linear, aligned, angular, radius, diameter, ordinate, arc, jogged). |
| Dimension style (DIMSTYLE) | Named collection of dimension variables (text height, arrow size, extension offsets, scale, precision, ...). |
| DIMSCALE | Overall dimension scale factor for non-annotative dimensions (multiplies arrow, text, offsets). |
| DIMASSOC | Associativity: 0 = exploded, 1 = non-associative, 2 = associative dimension objects that update with geometry. |
| Associative dimension | Dimension linked to the object it measures; changes to the geometry update the value. |
| Trans-spatial dimension | Associative dimension whose definition points are in a different space (paper dimension on a model viewport, or vice versa). |
| Override | A per-dimension change to text, arrows, etc. that does not alter the dimension style; text override replaces the measured value. |
| Extension line | Dimension line that extends from the measured point to the dimension line (`DIMEXO`, `DIMEXE`). |
| Dimension line | Line carrying the arrows and the value (`DIMDLI`, `DIMDLE`). |
| Leader | Line with an arrowhead connecting a note to an object (`LEADER`, `QLEADER`). |
| Multileader | Leader object with a style, multiple leader lines, landing and text/block content (`MLEADER`, `MLEADERSTYLE`). |
| Tolerance | Permitted deviation shown with a dimension: symmetric, deviation, limits, or basic (`DIMTOL`, `DIMLIM`). |
| Geometric tolerance | Feature control frame specifying form/orientation/position tolerance with symbols, value and datums (`TOLERANCE`). |
| Datum | Reference feature identified by a letter in a datum triangle/box (used in geometric tolerances). |
| Feature control frame | Boxed geometric tolerance: symbol | value | datum letters. |
| Table | Grid object of rows/columns/cells (`TABLE`, `TABLESTYLE`); cells can hold text, blocks, fields. |
| Field | Dynamic text placeholder that updates (date, sheet number, object property, ...). |
| Revision cloud | Closed polyline of arcs marking a changed area (`REVCLOUD`; `REVCLOUDPROPERTIES`). |
| Scale list | The set of scales offered for annotation (`SCALELISTEDIT`); add custom scales here. |
| Annotation monitor | Status-bar indicator that flags annotations that have lost their associative object; `ANNOMONITOR`. |
| Text mask | Background mask behind text; `TEXTMASK` uses a grouped wipeout, `MTEXT` has a built-in background mask property. |

## 7. Layouts, viewports and plotting

| Term | Definition |
|---|---|
| Floating viewport | Rectangular (or polygonal) window object on a layout that displays model space at a chosen scale (`MVIEW`). |
| Viewport scale | Model-to-paper ratio stored on each viewport (e.g. `1:50` = `0.02xp`). |
| Viewport lock | Property that keeps a viewport's scale fixed while you zoom/pan inside it (Display Locked = Yes). |
| Paper-space / model-space toggle | `PSPACE` (to paper) and `MSPACE` (into a viewport) during `TILEMODE`=0 editing. |
| Tiled viewports | Split viewports in model space (`-VPORTS`, `VPORTS`); they do not print. |
| Named view | Saved view (direction, target, zoom) restored with `-VIEW R name`. |
| Page setup | Per-layout plot settings: plotter, paper size, plot area, scale, offset, plot style table, orientation (`PAGESETUP`, `-PAGESETUP`). |
| Plotter / PC3 | Output device configuration stored in a `.pc3` file (e.g. `DWG To PDF.pc3`). |
| Plot style table | `.ctb` (colour-dependent) or `.stb` (named) file mapping colours to lineweights/screening; e.g. `monochrome.ctb`. |
| Plot area | Portion plotted: Layout/Extents/Limits/View/Window. |
| Plot scale | Paper-unit-to-drawing-unit ratio (e.g. 1:100 or a custom mm-per-unit value). |
| Plot offset | Shift of the plotted area on the paper (X, Y in mm; centre option). |
| PLOT / -PLOT | Plot command; `-PLOT` asks every option on the command line and was verified end-to-end in the headless console for PDF output. |
| PUBLISH | Writes a sheet set or drawing list to DWF/DWFx/PDF/plotter in one batch (`PUBLISH`, `-PUBLISH`). |
| Background plot | Plotting handled by a background process so the session stays responsive (`BACKGROUNDPLOT`). |
| Sheet | A drawing/layout chosen for publishing; a sheet set organises sheets. |
| Sheet set | Managed collection of sheets with shared fields, title block info and publishing (`SHEETSET`); stored as `.dst`. |
| Title block | Border block with project/drawing/sheet information, usually with attributes or fields; inserted in paper space. |
| DWF / DWFx | Autodesk's compact plot format for viewing/markup (DWFx is XPS-based). |
| DWG To PDF | The built-in PDF plotter configuration used for verified PDF output. |
| Markup | Annotations on a published DWF/PDF/trace; `MARKUPIMPORT` turns recognised markups into CAD objects. |

## 8. 3D modelling and visualisation

| Term | Definition |
|---|---|
| Z axis | The third coordinate; 0 in 2D drafting. `ELEVATION` sets the Z for new objects. |
| EXTRUDE | Create a solid/surface by extruding a closed profile along the Z axis or a path. |
| REVOLVE | Create a solid/surface by revolving a profile about an axis. |
| LOFT | Create a solid/surface through several cross-sections (with optional guide curves). |
| SWEEP | Create a solid/surface by sweeping a profile along a path. |
| Boolean operation | `UNION` (add), `SUBTRACT` (cut), `INTERSECT` (common volume) on solids/regions; `INTERFERE` checks collisions. |
| SLICE | Cut a solid with a plane and keep one or both halves. |
| SECTION | Create a region from the intersection of a solid with a plane; `SECTIONPLANE` for live sections. |
| Section plane | Movable object that slices the display of 3D objects to show a cut view (`SECTIONPLANE`, `LIVESECTION`). |
| Visual style | Display mode for 3D views: Wireframe, Hidden, Shades of Grey, Realistic, Conceptual, X-ray, ... plus edges/lighting settings (`VSCURRENT`, `VISUALSTYLES`). |
| Orbit | Rotate the 3D view around a pivot (`3DORBIT`, `3DFORBIT`, `3DCORBIT`). |
| Perspective view | View with foreshortening; set with `PERSPECTIVE`/`DVIEW`. |
| Camera | Named view with location, target, lens length; `CAMERA`. |
| Material | Surface appearance (colour, reflection, bump, opacity) applied to objects (`MATERIALS`, `MATERIALASSIGN`). |
| Light | Point, spot, web or distant light object (`LIGHT`, `LIGHTLIST`). |
| Sun / sky | Sun properties and sky background for rendering (`SUNPROPERTIES`, `SKYSTATUS`). |
| Render | Produce a shaded image from the model (`RENDER`); `RENDERWIN` shows the output. |
| Point cloud | Dense set of scanned points (`POINTCLOUDATTACH`); display controlled by `POINTCLOUDDENSITY`. |
| Mass properties | Volume, surface area, centroid, moments (`MASSPROP`). |
| Gizmo | 3D drag handles shown by `3DMOVE`, `3DROTATE`, `3DSCALE`, `MOVE` in 3D views. |
| FLATTEN | Express command that projects 3D geometry to 2D (drops Z). |

## 9. Automation, customisation and data exchange

| Term | Definition |
|---|---|
| AutoLISP | AutoCAD's built-in Lisp dialect; functions typed at `Command:` or loaded from `.lsp`/`.fas`/`.vlx` files; access to commands (`command`, `vl-cmdf`), entities (`entget`, `entmod`, `ssget`) and system variables (`getvar`, `setvar`). |
| Visual LISP | IDE and extended LISP environment (`VLIDE`, `VLISP`); compiles `.lsp` to `.fas`. |
| DCL | Dialog Control Language, used to define the dialog boxes in `.dcl` files (many Express tools ship `.dcl`). |
| DIESEL | String-expression language used in menu macros and `RTEXT`/field-style text. |
| Script | Plain text file (`.scr`) of command-line input executed with `SCRIPT`; no loops or conditions. |
| Action Recorder | Records command-line actions into an action macro (`.actm`) replayed with `ACTUSERINPLAY`/`ACTRECORD`. |
| Command macro | String in a CUIx menu item: `^C^C` cancels twice, then commands and options (e.g. `^C^Cburst`). |
| CUIx | XML-based customisation file (`.cuix`) holding menus, ribbon, toolbars, shortcuts, workspaces; `acad.cuix` is main, `acetmain.cuix` is the Express partial. |
| Partial CUIx | Customisation file loaded on top of the main CUIx (e.g. Express Tools). |
| acad.pgp | Text file of command aliases and external (shell) commands, edited by hand or with `ALIASEDIT`. |
| acad.lin / acadiso.lin | Linetype definition files (45 imperial / 59 ISO definitions in 2026). |
| acad.pat / acadiso.pat | Hatch pattern definition files (72 imperial / 83 ISO patterns in 2026). |
| Template (DWT) | Drawing template with pre-set layers, styles, dimstyles, layouts and units, used by `NEW` (`acadiso.dwt`, `acad.dwt`, ...). |
| Accoreconsole | `accoreconsole.exe`, the headless AutoCAD core engine console: runs scripts/LISP without a GUI; supports a subset of commands. |
| ObjectARX | C++ SDK for native AutoCAD extensions (`.arx`, `.crx`, `.dbx`); Express tools use it. |
| .NET API | Managed API for plugins (`.dll`, `NETLOAD`). |
| ActiveX / COM | Automation interface (`vlax-*`, `VLA-*`); used from LISP, VBA, external programs. |
| VBA | Visual Basic for Applications automation; removed from AutoCAD in 2015 (needs a separate download). |
| Data extraction | Wizard/command that pulls object/block/attribute data into a table or file (`DATAEXTRACTION`). |
| Data link | Live link between a table and an external Excel/CSV file (`DATALINK`). |
| ETRANSMIT | Bundles a drawing with its xrefs, fonts, plot styles and images into a transmittal package. |
| PURGE | Removes unused layers, blocks, styles, linetypes, etc. (`-PURGE`); `AUDIT` repairs; `RECOVER` opens damaged files. |
| OVERKILL | Deletes duplicate/overlapping geometry and combines collinear lines. |
| Express Tools | AutoLISP/ARX productivity add-on shipped with full AutoCAD (66 catalogue commands, see `24-express-tools.md`). |

## 10. Files, formats and drawing management

| Term | Definition |
|---|---|
| DWG | Native AutoCAD drawing format (binary); drawing version stored in the file header. |
| DXF | Drawing Exchange Format, ASCII (or binary) representation of the drawing database; used for data exchange. |
| DWT | Drawing template file (see §9). |
| BAK | Backup copy of the previous save (same name, `.bak`). |
| SV$ | Autosave file written at intervals (`SAVETIME`); renamed to `.dwg` after a crash. |
| DST | Sheet Set data file. |
| CTB / STB | Colour-dependent / named plot style tables (see §7). |
| PC3 | Plotter configuration file (see §7). |
| Activity Insights | Palette listing who opened/edited the drawing and when (cloud-backed; `ACTIVITYINSIGHTSOPEN`). |
| Trace | Collaborative overlay on a drawing for review notes and markups (`TRACEPALETTEOPEN`, `COPYFROMTRACE`). |
| Smart Block | 2024+ AI-assisted block creation/placement (`BCONVERT`, `BDETECT`, `BSEARCH`, `PLACEBLOCK`). |
| Autodesk Assistant | Built-in AI help/command palette (`ASSISTANTOPEN`). |
| Educational version flag | Bit stamped into DWG files saved by student licences; plots from other versions may show an educational watermark. |

# Commands grouped by ribbon panel / menu area

The same 996 commands as the alphabetical reference, grouped by where AutoCAD 2026 puts them in the UI (ribbon panel name for ribbon commands, `Menu: …` for classic pull-down only commands, `Express Tools` for acetmain.cuix).  Flags: S scriptable (YES) · H hyphen variant needed · N interactive only · C runs in core console · E Express.

## Draw (23)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-BOUNDARY` |  | Creates a region or polyline from enclosed areas (command line) |  |
| `3DPOLY` | 3P | Creates a 3D polyline | C |
| `ARC` | A | Creates an arc (3-point, center/start/end, start/center/end, start/end/angle, radius, chord, length, Continue) | S C |
| `BOUNDARY` | BO BPOLY | Creates a region or a polyline from an enclosed area | H C |
| `CIRCLE` | C | Creates a circle (center + radius/diameter, 3P, 2P, TTR, DOR) | S C |
| `DIVIDE` | DIV | Creates evenly spaced point objects or blocks along the length or perimeter of an object | S C |
| `DONUT` | DO DOUGHNUT | Creates a filled circle or a wide ring | S C |
| `ELLIPSE` | EL | Creates an ellipse or elliptical arc (axis endpoints, Center, Rotation, Arc, included angle) | S C |
| `GRADIENT` | GD | Fills an enclosed area or selected objects with a gradient fill | C |
| `HATCH` | BH H | Fills an enclosed area or selected objects with a hatch pattern or fill | H C |
| `HELIX` |  | Creates a 2D spiral or 3D spring | S C |
| `LINE` | L | Creates straight line segments | S C |
| `MEASURE` | ME | Creates point objects or blocks at measured intervals along the length or perimeter of an object | S C |
| `PLINE` | PL | Creates a 2D polyline | S C |
| `POINT` | PO | Creates multiple point objects | S C |
| `POLYGON` | POL | Creates an equilateral closed polyline | S C |
| `RAY` |  | Creates a line that starts at a point and continues to infinity | S C |
| `RECTANG` | REC RECTANGLE | Creates a rectangular polyline | S |
| `REGION` | REG | Converts an object that encloses an area into a region object | S C |
| `REVCLOUD` |  | Creates a revision cloud drawing a freeform polyline. | S |
| `SPLINE` | SPL | Creates a smooth curve that passes through or near specified points | S C |
| `WIPEOUT` |  | Creates a wipeout object |  |
| `XLINE` | XL | Creates a line of infinite length | S C |

## Modify (39)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-HATCHEDIT` |  | Edits an existing hatch object (command line) |  |
| `3DMOVE` | 3M | In a 3D view, displays the 3D Move gizmo to aid in moving 3D objects a specified distance in a specified direction | C |
| `3DROTATE` | 3R | In a 3D view, displays the 3D Rotate gizmo to aid in revolving 3D objects around a base point | C |
| `3DSCALE` | 3S | In a 3D view, displays the 3D Scale gizmo to aid in scaling 3D objects | C |
| `ALIGN` | AL | Aligns objects with other objects in 2D and 3D | S |
| `ARRAYCLASSIC` |  | Creates non-associative rectangular/polar arrays through the classic dialog |  |
| `ARRAYEDIT` |  | Maintains current item spacing when the path is edited, or when the number of items is edited through grips or the Properties palette. |  |
| `ARRAYPATH` |  | Evenly distributes object copies along a path or a portion of a path. |  |
| `ARRAYPOLAR` |  | Evenly distributes object copies in a circular pattern around a center point or axis of rotation. |  |
| `ARRAYRECT` |  | Distributes object copies into any combination of rows, columns, and levels. |  |
| `BLEND` |  | Creates a tangent or smooth spline between the endpoints of two open curves | C |
| `BREAK` | BR | Breaks the selected object between two points | S C |
| `BREAKATPOINT` |  | Breaks the selected object at a single point |  |
| `CHAMFER` | CHA | Bevels the edges of objects | S C |
| `CHSPACE` |  | Moves objects between model space and paper space |  |
| `COPY` | CO CP | Copies objects a specified distance in a specified direction | S C |
| `DRAWORDER` | DR | Forces selected objects to be displayed in front of specified reference objects | S |
| `ERASE` | DELETE E | Removes objects from a drawing | S C |
| `EXPLODE` | X | Breaks a compound object into its component objects | S C |
| `EXTEND` | EX | Extends objects to meet the edges of other objects | S C |
| `FILLET` | F | Rounds and fillets the edges of objects | S C |
| `HATCHEDIT` | HE | Modifies an existing hatch object | N C |
| `HATCHTOBACK` | HB | Forces all hatches to be displayed behind all other objects |  |
| `JOIN` | J | Joins similar objects to form a single, unbroken object | S C |
| `LENGTHEN` | LEN | Changes the length of objects and the included angle of arcs | S C |
| `MIRROR` | MI | Creates a mirrored copy of selected objects | S C |
| `MOVE` | M | Displaces objects a specified distance in a specified direction | S C |
| `NCOPY` |  | Copies objects nested inside blocks and external references |  |
| `OFFSET` | O | Creates concentric circles, parallel lines, and parallel curves | S C |
| `OVERKILL` |  | Cleans up overlapping geometry by removing duplicated and/or unneeded objects |  |
| `PEDIT` | PE | Fits pairs of arcs through and between the vertices of a polyline | S C |
| `REVERSE` |  | Reverses the direction of line, polyline, spline and helix objects | C |
| `ROTATE` | RO | Rotates objects around a base point | S C |
| `SCALE` | SC | Enlarges or reduces selected objects, keeping the proportions of the object the same after scaling | S C |
| `SETBYLAYER` |  | Changes the property overrides of selected objects to ByLayer | S |
| `SPLINEDIT` | SPE | Edits a spline or spline-fit polyline | S C |
| `STRETCH` | S | Stretches objects crossed by a selection window or polygon | S C |
| `TEXTTOFRONT` |  | Force All Annotation objects to be displayed in the front of all other objects. |  |
| `TRIM` | TR | Trims objects to meet the edges of other objects | S C |

## Annotation (20)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DIM` |  | Creates multiple types of dimensions within a single command session. | S C |
| `DIMALIGNED` | DAL DIMALI | Creates an aligned linear dimension | S C |
| `DIMANGULAR` | DAN DIMANG | Creates an angular dimension | S C |
| `DIMARC` | DAR | Creates an arc length dimension | C |
| `DIMDIAMETER` | DDI DIMDIA | Creates a diameter dimension for a circle or an arc | S C |
| `DIMJOGGED` | DJO JOG | Creates jogged dimensions for circles and arcs | C |
| `DIMLINEAR` | DIMHORIZONTAL DIMLIN DIMROTATED DIMVERTICAL DLI | Creates a linear dimension | S C |
| `DIMORDINATE` | DIMORD DOR | Creates ordinate dimensions | S C |
| `DIMRADIUS` | DIMRAD DRA | Creates a radius dimension for a circle or an arc | S C |
| `DIMSTYLE` | D DDIM DIMSTY DST | Creates and modifies dimension styles | H C |
| `MLEADER` | MLD | Creates a multileader object | S C |
| `MLEADERALIGN` | MLA | Aligns and spaces selected multileader objects | C |
| `MLEADERCOLLECT` | MLC | Organizes selected multileaders that contain blocks into rows or columns, and displays the result with a single leader line | C |
| `MLEADEREDIT` | MLE | Removes a leader line from an existing multileader object | C |
| `MLEADERSTYLE` | MLS | Creates and modifies multileader styles | N |
| `MTEXT` | MT T | Creates a multiline text object | H |
| `STYLE` | DDSTYLE ST | Creates, modifies, or specifies text styles | H C |
| `TABLE` | TB | Creates an empty table object |  |
| `TABLESTYLE` | TS | Creates, modifies, or specifies table styles |  |
| `TEXT` | DT DTEXT | Displays text on screen as it is entered | S C |

## Annotate - Text (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-TEXT` |  | Creates single-line text via command-line prompts |  |
| `JUSTIFYTEXT` |  | Changes the justification point of selected text objects without changing their locations |  |
| `SCALETEXT` |  | Enlarges or reduces selected text objects without changing their locations |  |
| `SPELL` | SP | Checks for spelling errors in all or part of a drawing | N |
| `TEXTALIGN` | TA | Aligns and spaces selected text objects | S |

## Annotate - Dimensions (14)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-DIM` |  | Adds dimensions via command-line prompts |  |
| `DIMBASELINE` | DBA DIMBASE | Continues a linear, angular, or ordinate dimension from the baseline of the previous or selected dimension | S C |
| `DIMBREAK` |  | Breaks or restores dimension and extension lines where they cross other objects | C |
| `DIMCONTINUE` | DCO DIMCONT | Creates a dimension that starts from an extension line of a previously created dimension | S C |
| `DIMEDIT` | DED DIMED | Makes the extension lines of linear dimensions oblique | S C |
| `DIMINSPECT` |  | Adds or removes inspection information for a selected dimension | C |
| `DIMJOGLINE` | DJL | Adds or removes a jog line on a linear or aligned dimension | C |
| `DIMOVERRIDE` | DIMOVER DOV | Controls overrides of system variables used in selected dimensions | S C |
| `DIMREASSOCIATE` | DRE | Associates or reassociates selected dimensions to objects or points on objects | C |
| `DIMREGEN` |  | Regenerates associative dimension geometry |  |
| `DIMSPACE` |  | Adjusts the spacing between linear dimensions or angular dimensions | C |
| `DIMTEDIT` | DIMTED | Moves and rotates dimension text and relocates the dimension line | S C |
| `QDIM` |  | Quickly creates a series of dimensions from selected objects | S C |
| `TOLERANCE` | TOL | Creates geometric tolerances contained in a feature control frame | N C |

## Annotate - Tables (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-TABLE` |  | Creates a table object via command-line prompts |  |
| `DATAEXTRACTION` | DX | Extracts drawing data and merges data from an external source to a data extraction table or external file | N |
| `DATALINK` | DL | Displays the Data Link Manager |  |
| `DATALINKUPDATE` | DLU | Updates linked data from an external data file to a table in the current drawing |  |

## Annotate - Centerlines (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CENTERLINE` | CL | Creates centerline geometry of a specified linetype in association with selected lines and polylines. |  |
| `CENTERMARK` | CM | Creates an associative, cross-shaped mark at the center of a selected circle, arc, or polygonal arc. |  |

## Annotate - Annotation Scaling (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-SCALELISTEDIT` |  | Edits the annotation scale list (command line) |  |
| `ANNORESET` |  | Resets the locations of all alternate scale representations of the selected annotative objects |  |
| `OBJECTSCALE` |  | Adds the current annotation scale to the selected annotative objects |  |
| `SCALELISTEDIT` |  | Controls the list of scales available for layout viewports, page layouts, and plotting |  |

## Layers (17)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `COPYTOLAYER` |  | Copies one or more objects to another layer |  |
| `LAYCUR` |  | Changes the layer property of selected objects to the current layer |  |
| `LAYDEL` |  | Deletes all objects on a layer and purges the layer |  |
| `LAYERP` |  | Undoes the last change or set of changes made to layer settings |  |
| `LAYFRZ` |  | Freezes the layer of selected objects |  |
| `LAYISO` |  | Hides or locks all layers except those of the selected objects |  |
| `LAYLCK` |  | Locks the layer of a selected object |  |
| `LAYMCH` |  | Changes the layer of a selected object to match the destination layer |  |
| `LAYMCUR` |  | Sets the current layer to that of a selected object |  |
| `LAYMRG` |  | Merges selected layers into a target layer, removing the previous layers from the drawing |  |
| `LAYOFF` |  | Turns off the layer of a selected object |  |
| `LAYON` |  | Turns on all layers in the drawing |  |
| `LAYTHW` |  | Thaws all layers in the drawing |  |
| `LAYULK` |  | Unlocks the layer of a selected object |  |
| `LAYUNISO` |  | Restores all layers that were hidden or locked with the LAYISO command |  |
| `LAYVPI` |  | Freezes selected layers in all layout viewports except the current viewport |  |
| `LAYWALK` |  | Displays objects on selected layers and hides objects on all other layers |  |

## Block (10)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ATTDEF` | ATT DDATTDEF | Creates an attribute definition for storing data in a block | H C |
| `ATTSYNC` |  | Updates block references with new and changed attributes from a specified block definition |  |
| `BASE` |  | Sets the insertion base point for the current drawing | S C |
| `BATTMAN` |  | Manages the attributes for a selected block definition |  |
| `BDETECT` | DETECT | Identifies objects in the drawing that can be converted into blocks. | N |
| `BEDIT` | BE | Opens the block definition in the Block Editor | N |
| `BLOCK` | ACADBLOCKDIALOG B BMAKE BMOD | Creates a block definition from selected objects | H C |
| `BREPLACE` |  | Replaces an existing block with a specified block. | H |
| `BSEARCH` | BCONVERT | Identifies matching instances of an object to convert to blocks. | H |
| `EATTEDIT` |  | Edits attributes in a block reference |  |

## Properties (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `LIST` | LI LS SHOWMAT | Displays property data for selected objects | S C |
| `MATCHPROP` | MA PAINTER | Applies the properties of a selected object to other objects | S |
| `PROPERTIES` | CH DDCHPROP DDMODIFY MO PR PROPS | Controls properties of existing objects | N |

## Groups (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CLASSICGROUP` |  | Displays group dialog to manage named groups | C |
| `GROUP` | G | Creates a group of objects | H C |
| `GROUPEDIT` |  | Adds or removes objects from a group | C |
| `UNGROUP` |  | Explodes or ungroups a group | C |

## Utilities (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AI_SELALL` |  | Selects all objects in either model space or the current layout, except those objects on frozen or on locked layers |  |
| `ID` |  | Displays the UCS coordinate values of a specified location | S C |
| `MEASUREGEOM` | MEA | Displays measurements of the geometry near the cursor in a 2D plan view | S C |
| `PTYPE` | DDPTYPE | Specifies the display style and size of point objects |  |
| `QSELECT` |  | Creates a selection set based on filtering criteria | N |

## Clipboard (9)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `COPYBASE` |  | Copies selected objects to the Clipboard along with a specified base point | S C |
| `COPYCLIP` |  | Copies selected objects to the Clipboard | S C |
| `CUTBASE` |  | Copies selected objects to the Clipboard along with a specified base point and removes them from the drawing | C |
| `CUTCLIP` |  | Copies selected objects to the Clipboard and removes them from the drawing | S C |
| `PASTEASHYPERLINK` |  | Creates a hyperlink to a file, and associates it with a selected object |  |
| `PASTEBLOCK` |  | Pastes objects from the Clipboard into the current drawing as a block | S C |
| `PASTECLIP` |  | Pastes objects from the Clipboard into the current drawing | S C |
| `PASTEORIG` |  | Pastes objects from the Clipboard into the current drawing using the original coordinates | S C |
| `PASTESPEC` | PA | Pastes objects from the Clipboard into the current drawing and controls the format of the data | N |

## Insert - Block Definition (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `WBLOCK` | ACADWBLOCKDIALOG W | Saves selected objects or converts a block to a specified drawing file | H C |

## Insert - Reference (8)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-IMAGE` |  | Manages image attachments (command line) |  |
| `ADJUST` |  | Adjust the fade, contrast, brightness and monochrome settings of an image or underlay (DWF, DWFx, PDF, or DGN) |  |
| `ATTACH` |  | Inserts references to external files such as other drawings, raster images, and underlays. |  |
| `BIND` |  | Binds xref names/definitions into the current drawing |  |
| `CLIP` |  | Clip a block, externally referenced file, or viewport to a specified boundary |  |
| `EXTERNALREFERENCES` | ER | Opens or closes the External References palette | N |
| `REFEDIT` |  | Edits a block or an external reference directly within the current drawing | N |
| `ULAYERS` |  | Controls the display of layers in an underlay |  |

## Insert - Import (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DGNIMPORT` |  | Imports data from a DGN file into the current drawing as AutoCAD objects. |  |
| `IMPORT` | IMP | Imports files of different formats such as PDF and DGN into the current drawing. | C |
| `PDFIMPORT` |  | Imports data from a page of a PDF file into the current drawing as AutoCAD objects. |  |
| `PDFSHXTEXT` |  | Specifies the SHX fonts to compare against when converting imported PDF text geometry to text |  |
| `TXT2MTXT` |  | Combines multiple text objects into a single multiline text object |  |

## Insert - Data (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `FIELD` |  | Inserts a string of text that can be updated automatically as the field value changes |  |
| `HYPERLINK` |  | Attaches a hyperlink to an object or modifies an existing hyperlink | N |
| `INSERTOBJ` | IO | Inserts a linked or embedded object | N |
| `UPDATEFIELD` |  | Manually updates the fields in selected objects to the current value |  |

## Output - Plot (6)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PAGESETUP` |  | Controls the page layout, plotting device, paper size, and other settings for each new layout | H C |
| `PLOT` | DWFOUT PRINT | Prints a drawing to a plotter, printer, or file | H C |
| `PLOTTERMANAGER` |  | Displays the Plotter Manager, where you can add or edit a plotter configuration | N |
| `PREVIEW` | PRE | Displays the drawing as it will be plotted | S C |
| `PUBLISH` |  | Publishes drawings to an electronic sheet set (DWF, DWFx, or PDF files) or to a  plotter | H C |
| `VIEWPLOTDETAILS` |  | Displays information about plot and publish jobs completed in the current session |  |

## Output - Export to DWF/PDF 2D (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `EXPORTSETTINGS` |  | Opens the drawing in a preview window | C |
| `Q_EXPORTSETTINGS` |  | Displays the Export to DWF Palette |  |

## Output - Export to DWF/PDF 3D (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DDWF` |  | Launches 3D DWF Publish Interface | C |

## Output - 3D Print (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DPRINT` | 3DP 3DPLOT RAPIDPROTOTYPE | Sends solid objects and watertight meshes to Autodesk Print Studio (available only for 64-bit systems). |  |
| `3DPRINTSERVICE` |  | Sends solid objects and watertight meshes to a 3D print service |  |

## Modeling (16)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BOX` |  | Creates a 3D solid box | S C |
| `CONE` |  | Creates a 3D solid cone | S C |
| `CYLINDER` | CYL | Creates a 3D solid cylinder | S C |
| `EXTRUDE` | EXT | Creates a 3D solid or surface by extruding a 2D or 3D curve | S C |
| `LOFT` |  | Creates a 3D solid or surface in the space between several cross sections | S C |
| `POLYSOLID` | PSOLID | Creates a 3D wall-like polysolid | C |
| `PRESSPULL` |  | Presses or pulls bounded areas | C |
| `PYRAMID` | PYR | Creates a 3D solid pyramid | C |
| `REVOLVE` | REV | Creates a 3D solid or surface by sweeping a 2D or 3D curve around an axis | S C |
| `SOLDRAW` |  | Generates profiles and sections in layout viewports created with SOLVIEW | S |
| `SOLPROF` |  | Creates 2D profile images of 3D solids for display in a layout viewport | S |
| `SOLVIEW` |  | Creates orthographic views, layers, and layout viewports automatically for 3D solids | S |
| `SPHERE` |  | Creates a 3D solid sphere | S C |
| `SWEEP` |  | Creates a 3D solid or surface by sweeping a 2D or 3D curve along a path | S C |
| `TORUS` | TOR | Creates a donut-shaped 3D solid | S C |
| `WEDGE` | WE | Creates a 3D solid wedge | S C |

## Solid Editing (11)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CONVTOSOLID` |  | Converts meshes and objects with thickness to faceted 3D solids | C |
| `CONVTOSURFACE` |  | Converts meshes and objects with thickness to faceted surfaces | C |
| `IMPRINT` |  | Imprints 2D geometry on a 3D solid, creating additional edges on planar faces | C |
| `INTERFERE` | INF | Extract edges from a temporary 3D solid from the interferences between two sets of selected 3D solids | N |
| `INTERSECT` | IN | Creates a 3D solid or 2D region from selected overlapping solids or regions | S C |
| `SLICE` | SL | Creates new 3D solids and surfaces by slicing, or dividing, existing objects | S C |
| `SOLIDEDIT` |  | Separates a 3D solid object with several non-continuous volumes into independent 3D solids | S C |
| `SUBTRACT` | SU | Combines selected 3D solids or 2D regions by subtraction | S C |
| `THICKEN` |  | Converts a surface into a 3D solid with a specified thickness | C |
| `UNION` | UNI | Combines selected 3D solids or 2D regions by addition | S C |
| `XEDGES` |  | Creates wireframe geometry from the edges of a 3D solid, surface, mesh, region, or subobject | C |

## Mesh (7)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CONVTOMESH` |  | Converts 3D objects to mesh objects |  |
| `MESHOPTIONS` |  | Display the Mesh Tessellation Options dialog box |  |
| `MESHREFINE` | REFINE | Multiplies the number of faces in selected mesh objects or mesh faces |  |
| `MESHSMOOTH` | CONVTOMESH SMOOTH | Converts 3D object to mesh object |  |
| `MESHSMOOTHLESS` | LESS | Decreases the level of smoothness for  mesh objects by one level |  |
| `MESHSMOOTHMORE` | MORE | Increases the level smoothness for mesh objects by one level |  |
| `SMOOTHMESHCONVERT` |  | Converts mesh objects to smooth or faceted mesh forms |  |

## Surface (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CURVATURE` |  | Applies curvature analysis to a surface |  |
| `SURFACEANALYSIS` |  | Displays surface analysis options (zebra, curvature, draft) |  |
| `SURFREBUILD` |  | Rebuilds a NURBS surface to simplify its control vertices |  |
| `ZEBRA` |  | Applies zebra stripe analysis to a surface |  |

## Section (6)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `FLATSHOT` | FSHOT | Creates a 2D representation of all 3D objects based on the current view | N |
| `LIVESECTION` |  | Toggles the live section state on or off for the section object |  |
| `SECTIONPLANE` | SPLANE | Creates a section object by specifying points or clicking on a solid face or point cloud segment. | S |
| `SECTIONPLANEJOG` | JOGSECTION | Adds a jog to the section object |  |
| `SECTIONPLANESETTINGS` |  | Set display options for the selected section plane. |  |
| `SECTIONPLANETOBLOCK` | GENERATESECTION | Opens the Generate Section/Elevation dialog box |  |

## Render - Render (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `RENDEREXPOSURE` |  | Launches the Render Environment and Exposure palette where lighting and background, dark/bright and cool/warm tones  are applied to the scene. |  |
| `RENDERONLINE` |  | Uploads the current drawing and renders its 3D views with Autodesk Online Rendering Service. |  |
| `RENDERWINDOW` | RENDSCR RW | Displays the Render window without starting a rendering operation |  |
| `RPREF` | RPR | Displays or hides the Render Preset Manager palette for access to the rendering settings | N |
| `SHOWRENDERGALLERY` |  | Opens your online gallery of completed and in-progress renderings in a browser. |  |

## Render - Materials (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MATEDITOROPEN` |  | Opens and closes Materials Editor |  |
| `MATERIALATTACH` |  | Associates materials with layers |  |
| `MATERIALMAP` | SETUV | Applies the mapping from the original object or face to the selected objects |  |

## Render - Lights (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DISTANTLIGHT` |  | Creates a distant light |  |
| `LIGHTLIST` |  | Turns on and off the Lights in Model palette that lists all lights in the model |  |
| `POINTLIGHT` | FREEPOINT | Creates a point light that radiates light in all directions from its location |  |
| `SPOTLIGHT` |  | Creates a spotlight that emits a directional cone of light |  |
| `WEBLIGHT` |  | Web light |  |

## Parametric - Geometric (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AUTOCONSTRAIN` |  | Applies multiple geometric constraints to the selected objects |  |
| `CONSTRAINTBAR` | CBAR | Displays or hides geometric constraints for selected objects |  |
| `CONSTRAINTSETTINGS` | CSETTINGS | Opens the Constraint Settings dialog to the Geometric tab. |  |
| `GEOMCONSTRAINT` | GCON | Constrains two lines or polyline segments to maintain equal lengths, or arcs and circles to maintain equal radius values |  |

## Parametric - Dimensional (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DCDISPLAY` |  | Displays or hides dynamic dimensional constraints for selected objects |  |
| `DCLINEAR` |  | Constrains the horizontal or vertical distance between points |  |
| `DIMCONSTRAINT` | DCON | Constrains the angle between line or polyline segments, the angle swept out by an arc or a polyline arc segment, or the angle between three points … |  |

## Parametric - Manage (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DELCONSTRAINT` | DELCON | Removes all constraints from the selected objects |  |

## View - Navigate 2D (7)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DCORBIT` |  | Rotates the view in 3D space with continuous motion | C |
| `3DFORBIT` |  | Rotates the view in 3D space without constraining roll | C |
| `3DORBIT` | 3DO ORBIT | Rotates the view in 3D space, but constrained to horizontal and vertical orbit only | C |
| `PAN` | P | Moves the view by the specified distance | S C |
| `VIEWBACK` |  | Backward view navigation | C |
| `VIEWFORWARD` |  | Forward view navigation | C |
| `ZOOM` | Z | Zooms to display one or more selected objects as large as possible and in the center of the view | S C |

## View - Navigate 3D (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `NAVSWHEEL` | WHEEL | Provides access to the general navigation tools Zoom, Orbit, Pan, and Rewind, and specialized navigation tools Center, Up/Down, Walk, and Look with… | C |

## View - Viewports (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AI_TILEDVP` |  | Tiled Viewports, Four:  Equal |  |

## View - Coordinates (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `UCS` |  | Sets the current user coordinate system to the world coordinate system | S C |
| `UCSICON` |  | Displays the UCS icon at the origin of the user coordinate system | S C |
| `UCSMAN` | DDUCS DDUCSP UC | Manages defined user coordinate systems | N C |

## View - Visual Styles (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `HIDE` | HI | Regenerates a 3D model with hidden lines suppressed | S C |
| `VISUALSTYLES` | VSM | Shows or hides the visual styles manager |  |

## Manage - Customization (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AI_EDITCUSTFILE` |  | Opens the Program Parameters (PGP) text file that defines command abbreviations |  |
| `CUI` |  | Manages customized user interface elements in the product |  |
| `CUIEXPORT` |  | Exports customized settings from the main CUI file to an enterprise or partial CUI file |  |
| `CUIIMPORT` |  | Imports customized settings from an enterprise or partial CUI file to the main CUI file |  |
| `CUSTOMIZE` |  | Customizes tool palettes and tool palette groups |  |

## Manage - Cleanup (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AUDIT` |  | Evaluates the integrity of a drawing and corrects some errors | S C |
| `PURGE` | PU | Removes unused named items, such as block definitions and layers, from the drawing | H |

## Manage - CAD Standards (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CHECKSTANDARDS` | CHK | Checks the current drawing for standards violations | N |
| `LAYTRANS` |  | Translates the layers in the current drawing to specified layer standards |  |
| `STANDARDS` | STA | Manages the association of standards files with drawings |  |

## Manage - Applications (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `APPLOAD` | AP | Loads and unloads applications and defines which applications to load at startup | N |
| `SCRIPT` | SCR | Executes a sequence of commands from a script file | C |
| `VLISP` |  | Displays the Visual LISP interactive development environment | N |

## Express Tools (64)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ACET-LOAD-EXPRESSTOOLS` |  | Displays Help for the AutoCAD Express Tools |  |
| `ALIASEDIT` |  | Launches an editor for aliases stored in the acad.pgp file |  |
| `ALIGNSPACE` |  | Aligns model space objects in different viewports with each other or with objects in paper space |  |
| `ARCTEXT` |  | Creates text following a selected arc |  |
| `ATTIN` |  | Inserts attribute information into the drawing |  |
| `ATTOUT` |  | Extracts attribute information from the drawing |  |
| `BEXTEND` |  | Extends to objects nested in blocks and external references |  |
| `BLOCKREPLACE` |  | Replaces all inserts of one block with inserts of another |  |
| `BLOCKTOXREF` |  | Converts a specified block and all of its inserts to an xref |  |
| `BREAKLINE` |  | Creates polylines and inserts break-line symbol |  |
| `BTRIM` |  | Trims to objects nested in blocks and external references |  |
| `BURST` |  | Explodes block and converts attributes to text |  |
| `CDORDER` |  | Arranges draw order of objects based on color |  |
| `CHURLS` |  | Modifies URL addresses |  |
| `CLIPIT` |  | Adds arc, circle, and polyline capability to XCLIP |  |
| `CLOSEALL` |  | Closes all open drawings | C |
| `COPYM` |  | Copies objects multiple times with options to repeat, divide, measure, and array |  |
| `DIMEX` |  | Saves dimension styles to a file |  |
| `DIMIM` |  | Imports dimension styles saved to a file using DIMEX |  |
| `DIMREASSOC` |  | Re-associates dimensions |  |
| `EDITTIME` |  | Tracks total active editing time in drawing |  |
| `EXOFFSET` |  | Enhances OFFSET |  |
| `EXPLAN` |  | Enhances PLAN |  |
| `FLATTEN` |  | Converts 3D geometry to 2D |  |
| `FS` |  | Selects objects that touch a specified object |  |
| `GETSEL` |  | Selects specific types of objects |  |
| `IMAGEEDIT` |  | Launches an image editor application for editing a selected image |  |
| `LAYOUTMERGE` |  | Merges the objects from other layouts into one layout and saves corresponding views |  |
| `MKLTYPE` |  | Creates a linetype based on selected objects |  |
| `MKSHAPE` |  | Creates a shape based on selected objects |  |
| `MOCORO` |  | Moves, copies, rotates, and scales objects |  |
| `MOVEBAK` |  | Moves saved AutoCAD backup files to a directory |  |
| `MSTRETCH` |  | Stretches objects with multiple selection windows |  |
| `PLT2DWG` |  | Imports HP-GL files into the current drawing session |  |
| `PROPULATE` |  | Updates, lists, and clears drawing property information |  |
| `QLATTACH` |  | Associates a leader to an annotation object |  |
| `QLATTACHSET` |  | Associates selected leaders with a likely annotation |  |
| `QLDETACHSET` |  | Disassociates selected leaders from an annotation |  |
| `QQUIT` |  | Closes all drawings and exits |  |
| `REDIR` |  | Redefines the paths in external references, images, shapes, and fonts |  |
| `REPURLS` |  | Replaces URL addresses with others |  |
| `REVERT` |  | Closes the current drawing and re-opens the original version |  |
| `RTEXT` |  | Inserts or edits a remote text object |  |
| `RTUCS` |  | Changes the UCS in real time |  |
| `SAVEALL` |  | Saves all open drawings |  |
| `SHOWURLS` |  | Shows the location of embedded URL addresses |  |
| `SHP2BLK` |  | Converts from a shape definition to a block definition |  |
| `SUPERHATCH` |  | Uses images, blocks, external references, or wipeouts as hatch patterns |  |
| `SYSVDLG` |  | Launches an editor for system variables |  |
| `TCASE` |  | Changes the case of selected text |  |
| `TCIRCLE` |  | Surrounds text or multiline text with circles, slots, or rectangles |  |
| `TCOUNT` |  | Adds sequential numbering to text objects |  |
| `TEXTFIT` |  | Fits text between specified points |  |
| `TEXTMASK` |  | Places a mask behind selected text |  |
| `TEXTUNMASK` |  | Removes a mask from behind selected text |  |
| `TFRAMES` |  | Toggles frames for images and wipeouts |  |
| `TJUST` |  | Justifies text created with MTEXT and ATTDEF |  |
| `TORIENT` |  | Rotates text, multiline text, and block attribute objects to new orientation |  |
| `TXTEXP` |  | Explodes text into polylines |  |
| `VPSCALE` |  | Lists the scale of a selected viewport |  |
| `VPSYNC` |  | Synchronizes one or more viewports with a master viewport |  |
| `XDATA` |  | Attaches extended object data (xdata) to an object |  |
| `XDLIST` |  | Lists the extended object data (xdata) attached to an object |  |
| `XLIST` |  | Displays properties of objects nested in blocks and external references |  |

## Command-line / other (349)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-ARRAY` | -AR | Command-line array (replaces dialog added in 2012) | S C |
| `-ATTEDIT` | -ATE ATTE | Edits attributes from the command line | S C |
| `-BCONVERT` |  | Command-line version of BCONVERT | S |
| `-BLOCK` | -B | Creates a block definition from the command line | S C |
| `-BREPLACE` |  | Command-line block replacement | S |
| `-BSEARCH` | -BCONVERT | Converts selected entities into blocks from the command line | S |
| `-COLOR` |  | Sets the current color from the command line | S C |
| `-DIMSTYLE` |  | Dimension style management from the command line | S C |
| `-FIND` |  | Finds and replaces text across a drawing from the command line, no dialog | S |
| `-GROUP` | -G | Creates or edits groups from the command line | S C |
| `-HATCH` | -H | Applies hatching from the command line | S C |
| `-INSERT` | -I | Inserts a block without any dialog | S C |
| `-LAYER` | -LA | Full layer management from the command line | S C |
| `-LINETYPE` | -LT -LTYPE | Loads and sets linetypes from the command line | S C |
| `-LWEIGHT` |  | Sets lineweight from the command line | S C |
| `-MTEXT` | -T | Creates multiline text from the command line | S |
| `-OSNAP` | -OS | Sets object snap modes from the command line | S C |
| `-PAGESETUP` |  | Manages page setups from the command line | S C |
| `-PLOT` |  | Plots or exports to PDF without the Plot dialog | S C |
| `-PURGE` | -PU | Purges all unused items without any dialog or confirmation | S |
| `-RENAME` | -REN | Renames any named object from the command line | S C |
| `-STYLE` |  | Creates or modifies text styles from the command line | S C |
| `-UNITS` | -UN | Configures drawing units from the command line | S |
| `-VIEW` | -V | Saves and restores named views from the command line | S C |
| `-VPORTS` |  | Creates viewport configurations from the command line | S C |
| `-WBLOCK` | -W | Writes a block to a file from the command line | S C |
| `-XBIND` | -XB | Binds xref symbols from the command line | S C |
| `-XREF` | -XR | Full xref management from the command line | S C |
| `3DCLIP` |  | Starts 3DORBIT and opens the Adjust Clipping Planes window | C |
| `3DCONFIG` |  | Sets options that affect 3D display performance |  |
| `3DMESH` |  | Creates a free-form polygon mesh | C |
| `3DORBITTRANSPARENT` |  | Transparent Orbit | C |
| `3DPAN` |  | Starts the 3DORBIT command and enables you to drag the view horizontally and vertically | C |
| `3DSWIVELTRANSPARENT` |  | Transparent Swivel | C |
| `3DWALKTRANSPARENT` |  | Transparent Walk |  |
| `3DZOOM` |  | Starts the 3DORBIT command and allows you to zoom in and out on the view | C |
| `ACAD_COLORDLG` |  | ColorDlg |  |
| `ACCESS_SUBCTR` |  | Connects to the Subscription Center and provides self-paced, interactive lessons to subscription customers | C |
| `ACISOUT` |  | Exports solid objects to an ACIS file | C |
| `ACTIVITYINSIGHTSCLOSE` | AICLOSE DWGHISTORYCLOSE | Closes the Activity Insights panel | S |
| `ACTIVITYINSIGHTSOPEN` | AIOPEN DWGHISTORY | Open the Activity Insights palette. | N |
| `ACTIVITYINSIGHTSSTARTPAGEOPEN` |  | Open the Activity Insights palette on the StartPage. |  |
| `ADCCLOSE` |  | Closes Design Center | S |
| `ADCNAVIGATE` |  | Directs DesignCenter to a specified path | S |
| `ADD` |  | Add |  |
| `AIDIMFLIPARROW` |  | Flips the dimension arrow to the adjacent side of an extension line | C |
| `AIOBJECTSCALEADD` |  | Adds an annotation scale to the selected annotative objects |  |
| `AI_ROOTMENUS` |  | AutoCAD |  |
| `AI_TILEDVP_CHK` |  | Layout |  |
| `ALL` |  | Selects all objects on thawed layers |  |
| `APERTURE` |  | Controls size of the object snap target box | S C |
| `AREA` | AA | Calculates area and perimeter of objects or areas | S C |
| `ARX` |  | Loads, unloads, and provides information about ObjectARX applications | S C |
| `ASSISTANTOPEN` | ASOPEN | Open the Autodesk Assistant palette. |  |
| `ATTEDIT` | ATE DDATTE | Changes attribute information | H C |
| `ATTEXT` | DDATTEXT | Extracts attribute data, informational text associated with a block, into a file | H C |
| `ATTIPEDIT` | ATI | ATTIPEDIT |  |
| `ATTREDEF` |  | Redefines a block and updates associated attributes | S |
| `AUDITCTL` |  | Auditct: | C |
| `AUTOPUBLISH` |  | Publishes drawings to DWF, DWFx, or PDF files automatically to a specified location | C |
| `AUTOSNAP` |  | Toggle Polar Mode | C |
| `BACTION` | AC | Action |  |
| `BC` |  | Bot Cent |  |
| `BCONVERT` |  | Converts selected objects into a block definition | H |
| `BHATCH` |  | Fills an enclosed area or selected objects with a hatch pattern or fill | H C |
| `BL` |  | Bot Left |  |
| `BLOCKSPALETTECLOSE` |  | Closes the Blocks palette | S |
| `BMPOUT` |  | Saves selected objects to a file in device-independent bitmap format |  |
| `BR` |  | Bot Rght |  |
| `BVHIDE` |  | Makes objects invisible for the current visibility state or all visibility states |  |
| `BVMODE` |  | Controls how objects that are made invisible for the current visibility state are displayed in the Block Editor | C |
| `BVSHOW` |  | Makes objects visible for the current visibility state or all visibility states |  |
| `BVSTATE` | BVS | Creates, sets, or deletes a visibility state in a dynamic block |  |
| `CA` |  | Camera |  |
| `CAL` |  | Evaluates mathematical and geometric expressions | S |
| `CE` |  | Center |  |
| `CENTER` |  | TABLET4_center | C |
| `CENTERDISASSOCIATE` |  | Removes associativity of center marks or centerlines from objects they define. |  |
| `CENTERREASSOCIATE` |  | Associates or reassociates a center mark or centerline object to selected objects. |  |
| `CENTERRESET` |  | Resets the centerlines to the current value specified in the CENTEREXE system variable. |  |
| `CFG` |  | Config |  |
| `CHANGE` | -CH | Controls properties of existing objects | S C |
| `CHPROP` |  | Controls properties of existing objects | S C |
| `CIRCLERAD` |  | CopyRad: | C |
| `CL` |  | Clip |  |
| `CLASSICINSERT` | DDINSERT | Inserts a block or a drawing into the current drawing | N |
| `CLASSICLAYER` |  | Opens the legacy Layer Properties Manager |  |
| `CLASSICXREF` |  | Manages referenced drawing files in the current drawing | C |
| `CLOSEALLOTHER` |  | Close All Other | C |
| `COMMANDLINEHIDE` |  | Hides the Command Line window |  |
| `COMMANDMACROS` |  | Open the Command Macros palette. |  |
| `COMPARECLOSE` |  | Closes the DWG Compare session | S |
| `COMPAREEXPORT` |  | Exports DWG Compare results to a new drawing | N |
| `COMPAREIMPORT` |  | Imports a drawing for DWG Compare | N |
| `COMPARETOGGLEREFERENCE` |  | Toggles the display of the reference drawing in DWG Compare | S |
| `CONFIG` |  | Config |  |
| `CONSTRAINTINFER` |  | Toggles Infer Constraints | C |
| `CONVERT` |  | Optimizes 2D polylines and hatches from Release 13 or earlier | S C |
| `COORDS` |  | Toggle Coords | C |
| `COPYFROMTRACE` |  | Copies objects from a Trace into the current drawing | S |
| `COPYHIST` |  | Copies command line history to the Clipboard | S C |
| `COUNTLIST` |  | Count palette |  |
| `CP` |  | Cpolygon |  |
| `CUILOAD` |  | Cuiload |  |
| `CUIUNLOAD` |  | Unloads a CUIx file |  |
| `DARRAY` |  | 3Darray |  |
| `DBLIST` |  | Lists database information for each object in the drawing | S C |
| `DDEDIT` |  | Edits text and attribute definitions | N |
| `DDPTYPE` |  | Specifies the display mode and size of point objects | N |
| `DDVPOINT` |  | Sets the 3D viewing direction | N |
| `DE` |  | Delta |  |
| `DEFAULTLIGHTING` |  | Turns on and off default lighting in place of other lighting | C |
| `DELAY` |  | Provides a timed pause within a script | S C |
| `DELETE` |  | Delete |  |
| `DETECT` |  | Smart Block detection, Tech Preview in 2025, renamed BDETECT in 2026 | N |
| `DETECTCLOSE` |  | Closes the Smart Block detection panel | S |
| `DETECTCONVERT` |  | Converts detected Smart Block candidates | S |
| `DETECTPALETTE` |  | Opens the Detection palette. |  |
| `DFACE` |  | 3Dface |  |
| `DIMDISASSOCIATE` | DDA | Removes associativity from selected dimensions | C |
| `DIST` | DI | Measures the distance and angle between two points | S C |
| `DMESH` |  | 3Dmesh: |  |
| `DORBIT` |  | 3dorbit |  |
| `DPOLY` |  | 3Dpoly |  |
| `DRAGMODE` |  | Controls how AutoCAD displays dragged objects | S C |
| `DSIN` |  | 3DSin |  |
| `DTEXT` |  | Dtext | C |
| `DVIEW` | DV | Toggles the front clipping plane on or off in the 3D Orbit Adjust Clipping Planes window | S C |
| `DXFOUT` |  | Saves a copy of the current drawing under a new file name | C |
| `DY` |  | Dynamic |  |
| `DYNMODE` |  | Holding down the assigned Temporary Override shortcut will temporarily suppress Dynamic Input (i.e. DYNMODE=0).  For example, if the DYNMODE sysvar… | C |
| `EDITPRIMARY` |  | Edits the primary block definition |  |
| `ELEV` |  | Sets elevation and extrusion thickness of new objects | S C |
| `ENDPOINT` |  | TABLET4_endpoint |  |
| `ERECEIVE` |  | Receives eTransmit packages | N |
| `EXPORTDWF` | EDWF | Export to DWF | C |
| `EXPORTDWFX` | EDWFX | Export to DWFx | C |
| `EXPORTPDF` | EPDF | Export to PDF | C |
| `EXPRESSTOOLS` |  | Activates Express Tools if currently unavailable | S |
| `EXTENSION` |  | TABLET4_extension |  |
| `FILL` |  | Controls the filling of objects such as hatches, 2D solids, and wide polylines | S C |
| `FILTER` | FI | Creates a list of requirements that an object must meet to be included in a selection set | N |
| `FINDINCLUDE` |  | Includes objects in the Find/Replace scope | S |
| `FINDMATCH` |  | Finds objects matching the current Find criteria | S |
| `FIRST` |  | Sel, 1st |  |
| `FIT` |  | Fit |  |
| `FRAME` |  | Determines the display status of all frames including Image frames, XClip frames and Underlay frames | C |
| `GEOMAP` |  | Selects the map type |  |
| `GEOMAPIMAGE` |  | Creates an image object from the background map based on the extents of the current viewport |  |
| `GEOMARKPOSITION` |  | Places a position marker in the current drawing. |  |
| `GOTOSTART` |  | CTRL+HOME |  |
| `GRID` |  | Displays a dot grid in the current viewport | S C |
| `GRIP` |  | TABLET4$M=$(if,$(eq,$(substr,$(getvar,cmdnames),1,4),GRIP),_copy,^C^C_copy) |  |
| `GRIP_` |  | Grips Menu |  |
| `GROUPDISPLAYMODE` |  | Turns group bounding box on and off | C |
| `HYPERLINKBACK` |  | Navigates to the previous hyperlinked document |  |
| `HYPERLINKFWD` |  | Navigates to the next hyperlinked document |  |
| `HYPERLINKOPTIONS` |  | Controls visibility of the hyperlink cursor and tooltips | N |
| `HYPERLINKSTOP` |  | Cancels the current navigation selection |  |
| `IMAGE` | IM | Inserts images in many formats into an AutoCAD drawing file | H |
| `IMAGEASYNCWAIT` |  | Waits for background raster image loading to complete before proceeding | S |
| `ISOPLANE` |  | Specifies the current isometric plane | S C |
| `Identifies the markups in your drawing and converts them to AutoCAD objects like text, leaders, and revision clouds.` |  | Collaborate - Traces |  |
| `LA` |  | Layers |  |
| `LAYERCLOSE` |  | Closes the Layer Properties Manager |  |
| `LAYERSTATESAVE` |  | Save a new layerstate |  |
| `LAYLOCKFADECTL` |  | Controls whether objects on locked layers are faded | C |
| `LEADER` | LEAD | Creates a line connecting annotation to a feature | S C |
| `LIGHT` |  | Manages lights and lighting effects | N |
| `LIGHTINGUNITS` |  | Turns on international lighting units (SI) and photometric lighting | C |
| `LOAD` |  | Makes shapes available for use by the SHAPE command | N C |
| `LOGFILEOFF` |  | Closes the log file opened by LOGFILEON | S C |
| `LOGFILEON` |  | Writes the text window contents to a file | S C |
| `LT` |  | Ltypes |  |
| `LTSCALE` | LTS | Sets the linetype scale factor | S C |
| `MARKUPIMPORT` |  | Import markup into a trace |  |
| `MATCHCELL` |  | Applies the properties of a selected table cell to other table cells |  |
| `MATERIALASSIGN` |  | Uses the current material defined in the CMATERIAL system variable |  |
| `MC` |  | Mid Cent |  |
| `MENU` |  | Loads a menu file | H |
| `MENULOAD` |  | Load acad menu files | S |
| `MENUUNLOAD` |  | Unload acad menu files | S |
| `MI` |  | Mirror |  |
| `MIDPOINT` |  | TABLET4_midpoint |  |
| `MINSERT` |  | Inserts multiple instances of a block in a rectangular array | S C |
| `MIRRTEXT` |  | Mirrtex: | C |
| `ML` |  | Mid Left |  |
| `MO` |  | Move |  |
| `MODEL` |  | Switches from a named (paper space) layout to the Model layout | S C |
| `MR` |  | Mid Rght |  |
| `MSLIDE` |  | Creates a slide file of the current model viewport or the current layout |  |
| `MSPACE` | MS | Switches from paper space to a model space viewport | S C |
| `MULTIPLE` |  | Repeats the next command until canceled | S C |
| `MVIEW` | MV | Creates floating viewports and turns on existing floating viewports | S C |
| `MVSETUP` |  | Sets up the specifications of a drawing | S |
| `NEAREST` |  | TABLET4_nearest |  |
| `NETLOAD` |  | Loads a .NET application |  |
| `NODE` |  | TABLET4_node |  |
| `NONE` |  | TABLET4_none |  |
| `OFF` |  | Off |  |
| `OLEOPEN` |  | Open OLE object in its associated application |  |
| `OLESCALE` |  | Displays the OLE Properties dialog box | N |
| `ON` |  | On |  |
| `ONLINEAUTOCAD360` |  | Launches AutoCAD web in your default browser. |  |
| `ONLINEDESIGNSHARE` |  | Upload design views to a secure cloud location for viewing and sharing from your browser. |  |
| `OOPS` |  | Restores erased objects | S C |
| `ORTHO` |  | Constrains cursor movement | S C |
| `ORTHOMODE` |  | Disable All Snapping and Tracking | C |
| `OSMODE` |  | Object Snap Enforcement | C |
| `P0` |  | Snap Menu |  |
| `PA` |  | Pan |  |
| `PARALLEL` |  | TABLET4_parallel |  |
| `PARAMETERS` | PAR | Opens or closes the Parameters Manager |  |
| `PARTIALOPEN` |  | Loads geometry from a selected view or layer into a drawing | N |
| `PDMODE` |  | Pdmode: | C |
| `PDSIZE` |  | Pdsize: | C |
| `PELLIPSE` |  | Pellips: | C |
| `PERPEND` |  | TABLET4_perpend |  |
| `PFACE` |  | Creates a 3D polyface mesh vertex by vertex | S C |
| `PICKSTYLE` |  | Turns group selection on and off | C |
| `PLACEBLOCK` |  | Places a Smart Block detected from drawing context | S |
| `PLACEMENTSWITCH` |  | Command7 | C |
| `PLOTSTAMP` | DDPLOTSTAMP | Places a plot stamp on a specified corner of each drawing and logs it to a file |  |
| `PMANALYZESTART` |  | Starts Predictive Move analysis | S |
| `PMANALYZESTOP` |  | Stops Predictive Move analysis | S |
| `PNGOUT` |  | Export as a png file |  |
| `PO` |  | Points |  |
| `POINTCLOUDATTACH` | PCATTACH | Attaches point cloud scan and project files to a drawing. |  |
| `POINTCLOUDAUTOUPDATE` |  | Point Cloud Auto Update | C |
| `POINTCLOUDDENSITY` |  | Sets the density of points that can be displayed for all point clouds in the drawing, based on a percentage of the current limit. | C |
| `POINTCLOUDMANAGERCLOSE` |  | Opens or closes the Point Cloud Manager to control the visibility of scans and regions. |  |
| `POINTCLOUDRTDENSITY` |  | Sets the density of points that are displayed during real-time zooming, panning, or orbiting. | C |
| `PROPERTIESCLOSE` | PRCLOSE | Closes the Properties palette | S |
| `PSDRAG` |  | Controls the appearance of a PostScript image as it is dragged with PSIN | S |
| `PSETUPIN` |  | Imports a user-defined page setup into a new drawing layout | N C |
| `PSFILL` |  | Fills a 2D polyline outline with a PostScript pattern | S |
| `PSIN` |  | Imports a PostScript file |  |
| `PSOUT` |  | Creates an encapsulated PostScript file | C |
| `PSPACE` | PS | In a layout, switches from model space in a viewport to paper space | S C |
| `PUSHTODOCSOPEN` | P2D | Open the Push to Autodesk Docs palette. |  |
| `QCCLOSE` |  | Closes the QuickCalc calculator |  |
| `QLEADER` | LE | Creates a leader and annotation: | S C |
| `QNEW` |  | Creates a blank drawing file | C |
| `QTEXT` |  | Controls the display and plotting of text and attribute objects | S C |
| `QUADRANT` |  | TABLET4_quadrant |  |
| `QUICKCUI` | QCUI | Manages customized user interface elements in the product |  |
| `QVDRAWING` | QVD | Launches quick view drawings |  |
| `QVDRAWINGCLOSE` | QVDC | Close quick view drawings |  |
| `QVLAYOUT` | QVL | Launches quick view layouts |  |
| `QVLAYOUTCLOSE` | QVLC | Close quick view layouts |  |
| `RE` |  | REdispla |  |
| `REDEFINE` |  | Restores AutoCAD internal commands overridden by UNDEFINE | S C |
| `REDO` |  | Reverses the effects of the previous UNDO or U command | S C |
| `REDRAW` | R | Refreshes the display in the current viewport | S C |
| `REGENAUTO` |  | Controls automatic regeneration of a drawing | S C |
| `REINIT` |  | Reinitializes the digitizer, port, and program parameters file | N |
| `RENDER` | RR | Creates a photorealistic or realistically shaded image | N |
| `RENDERCROP` | RC | Renders a specified rectangular area, called a crop window, within a viewport |  |
| `RENDERENVIRONMENT` | FOG | Launches the Render Environment and Exposure palette where lighting and background, dark/bright and cool/warm tones  are applied to the scene. |  |
| `RENDERPRESETS` | RFILEOPT RP | Displays or hides the Render Preset Manager palette for access to the rendering settings |  |
| `RESUME` |  | Continues an interrupted script | S C |
| `RIBBONCLOSE` |  | Closes the ribbon window | S |
| `RO` |  | Rotate |  |
| `ROTATE3D` |  | Moves objects about a three-dimensional axis | S |
| `RSCRIPT` |  | Creates a script that repeats continuously | S C |
| `R_EXTRUDE` |  | Extrude: |  |
| `R_REVOLVE` |  | Revolve: |  |
| `R_SPLINE` |  | Spline: |  |
| `SAVE` | SAVEURL | Saves the current drawing | S C |
| `SC` |  | Scale |  |
| `SECTION` | SEC | Uses the intersection of a plane and solids to create a region | S C |
| `SELECT` |  | Places selected objects in the Previous selection set | S C |
| `SELECTIONCYCLING` |  | Toggles Selection Cycling | C |
| `SH` |  | Shapes | C |
| `SHADE` |  | TABLET2^C^C_shade | C |
| `SHADEDIF` |  | Shadedif | C |
| `SHADEMODE` | SHA SHADE | Set viewport to Gouraud shaded, edges on | S C |
| `SHADOWDRAG` |  | Shadow Drag |  |
| `SHAPE` |  | Inserts a shape | S C |
| `SHAREDVIEWS` |  | Open the Shared Views palette. |  |
| `SHAREVIEW` |  | Upload design views to a secure cloud location for viewing and sharing from your browser. |  |
| `SHELL` |  | Accesses operating system commands | S C |
| `SI` |  | Single |  |
| `SKYSTATUS` |  | Turns off a visual representation and the lighting effects of the sky in the current viewport | C |
| `SMOOTHMESHCREASELEV` |  | Sets the default crease level |  |
| `SNAP` | SN | Restricts cursor movement to specified intervals | S C |
| `SNAPMODE` |  | Toggle Snap Mode | C |
| `SOLID` | SO | Creates solid-filled triangles and quadrilaterals | S C |
| `SOLIDHIST` |  | Toggles solid history | C |
| `SPLFRAME` |  | Splframe | C |
| `SPLINETYPE` |  | Cubic Fit Pline | C |
| `ST` |  | Stretch |  |
| `STLOUT` |  | Stores a solid in an ASCII or binary file | C |
| `SUNSTATUS` |  | Turns on and off the lighting effects of the sun in the current viewport | C |
| `SURFACEASSOCIATIVITY` |  | Turns associativity on when creating new surfaces | C |
| `SURFACEAUTOTRIM` |  | Sets whether surfaces are automatically trimmed when you project geometry | C |
| `SURFACEMODELINGMODE` |  | Sets if you create a procedural surface or a NURBS surface | C |
| `SURFTAB1` |  | Surftb1: | C |
| `SURFTAB2` |  | Surftb2: | C |
| `SURFTYPE` |  | Bezier Fit Mesh | C |
| `SURFU` |  | Opens or closes the External References palette | C |
| `SURFV` |  | Set surface control variable: SURFV | C |
| `SYSVARMONITOR` |  | Starts SysvarMonitor command | C |
| `TA` |  | Target |  |
| `TABLEDIT` |  | Edits text in a table cell |  |
| `TANGENT` |  | TABLET4_tangent |  |
| `TANGENTS` |  | Tangents |  |
| `TASKBAR` |  | Controls whether multiple open drawings are displayed separately or grouped on the Windows taskbar |  |
| `TC` |  | Top Cent |  |
| `TILEMODE` | TI TM | TABLET2^C^C_tilemode 1 | C |
| `TL` |  | Top Left |  |
| `TOGGLEQPMODE` |  | Toggle QPMODE |  |
| `TOOLPALETTESCLOSE` |  | Closes the Tool Palettes window |  |
| `TR` |  | Top Rght |  |
| `TRACE` |  | Creates solid lines | S |
| `TRACEPALETTEOPEN` |  | Open the Autodesk Traces palette. |  |
| `TREESTAT` |  | Displays information about the drawing's current spatial index | S C |
| `TTR` |  | TTR |  |
| `TW` |  | Twist |  |
| `UCSDETECT` |  | Command1 | C |
| `UCSFOLLOW` |  | Follow: | C |
| `UNDEFINE` |  | Allows an application-defined command to override an internal command | S C |
| `UNDO` |  | Reverses the most recent action | S C |
| `UOSNAP` |  | Turn Object Snap for all Underlay objects ON/OFF. | C |
| `VIEWRES` |  | Sets the resolution for objects in the current viewport | S C |
| `VIEWSYMBOLSKETCH` |  | Edits the selected drawing view's sketch. |  |
| `VPLAYER` |  | Sets layer visibility within viewports | S C |
| `VSCURRENT` | VS | Sets the visual style in the current viewport | C |
| `VSEDGEJITTER` |  | Makes edges on 3D solids appear wavy, as though they were sketched with a pencil | C |
| `VSEDGEOVERHANG` |  | Makes edges on 3D solids extend beyond their intersection for a hand-drawn effect | C |
| `VSEDGES` |  | Displays curved 3D solids and surfaces using an evenly-spaced mesh | C |
| `VSFACECOLORMODE` |  | Displays all faces on 3D solids and surfaces using the layer color or applied color and material | C |
| `VSFACEOPACITY` |  | Toggles the x-ray effect on and off | C |
| `VSFACESTYLE` |  | Displays 3D solids and surfaces realistically, using the layer color or applied color, material, and shading | C |
| `VSLIDE` |  | Displays an image slide file in the current viewport |  |
| `VSLIGHTINGQUALITY` |  | Displays 3D solids and surfaces by computing color gradients between the vertexes on each face | C |
| `VSMATERIALMODE` |  | Turns on materials and turns off textures | C |
| `VSQUALITYLIGHTING` |  | Facet lighting |  |
| `VSSHADOWS` |  | Turns on the display of ground shadows only in a visual style | C |
| `VSSILHEDGES` |  | Controls the display of silhouette edges on 3D solids and surfaces | C |
| `WHOHAS` |  | Displays ownership information for opened drawing files | N |
| `WMFOPTS` |  | Sets options for WMFIN | N |
| `WMFOUT` |  | Saves objects to a Windows metafile |  |
| `WP` |  | Wpolygon |  |
| `WSCURRENT` |  | Sets the current workspace to My Workspace | C |
| `XDWGFADECTL` |  | Enables or disables the xref fading | C |
| `XPLODE` |  | Breaks a compound object into its component objects | S |
| `XREF` | XR | Controls external references to drawing files | H C |
| `ZX` |  | ZX |  |

## View (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-PAN` |  | Pans the view (command line) |  |
| `-VPOINT` |  | Sets the 3D viewing direction (command line) |  |
| `VPORTS` | VIEWPORTS | Returns the drawing to a single viewport view, using the view from the active viewport | H C |

## Share (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `SHARE` |  | Shares a link to the current version of the drawing including its external references. |  |

## Blocks (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-ATTDEF` |  | Creates an attribute definition using the command line |  |
| `-ATTEXT` |  | Extracts attribute data to a file (command line) |  |

## Export (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `JPGOUT` |  | Saves objects to a JPEG image file |  |

## Layout (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-LAYOUT` |  | Creates, renames, copies layouts (command line) |  |

## Render (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MATERIALS` |  | Opens the materials library/browser (legacy rendering) |  |
| `MATLIB` |  | Opens the materials library manager |  |
| `RENDERWIN` |  | Displays the most recent render in the Render window |  |
| `SUNSTUDY` |  | Opens the Sun Study dialog (lighting analysis) |  |

## 3D Views (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VIEWBASE` |  | Creates a base drawing view from a 3D model for documentation |  |

## Menu: All (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `LOCKUI` |  | Unlocks all toolbars and windows | C |

## Menu: UCS (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `R_UCS` |  | Face UCS |  |

## Menu: Draw (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MLINE` | ML | Creates multiple parallel lines | S C |

## Menu: Edit (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `COPYLINK` |  | Copies the current view to the Clipboard for linking to other OLE applications | S C |
| `FIND` |  | Finds, replaces, selects, or zooms to specified text | H |
| `MREDO` |  | Reverses the effects of the previous UNDO or U command | C |
| `OLELINKS` |  | Updates, changes, and cancels existing OLE links | N |

## Menu: File (17)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CLOSE` |  | Closes the current drawing | S C |
| `DWGCONVERT` |  | Converts drawing format version for selected drawing files |  |
| `DWGPROPS` |  | Sets and displays the file properties of the current drawing | N |
| `ETRANSMIT` |  | Creates a transmittal set of a drawing and related files | N |
| `EXPORT` | EXP | Saves the objects in a drawing to a different file format | C |
| `EXPORTLAYOUT` |  | Creates a visual representation of the current layout in the model space of a new drawing |  |
| `NEW` |  | Creates a new drawing file | N C |
| `NEWSHEETSET` |  | Creates a new sheet set |  |
| `OPEN` | DXFIN OPENURL | Opens an existing drawing file | N C |
| `OPENDWFMARKUP` |  | Loads a DWF file that contains markups |  |
| `OPENSHEETSET` |  | Opens a specified sheet set |  |
| `PARTIALOAD` |  | Loads additional geometry into a partially opened drawing | N C |
| `QSAVE` |  | Saves the current drawing | S C |
| `QUIT` | EXIT | Quit the application; prompts to save documents | S C |
| `SAVEAS` | DXFOUT | Saves a copy of the current drawing under a new file name | C |
| `SENDMAIL` |  | Sends the current drawing file as an email attachment or FAX |  |
| `STYLESMANAGER` |  | Opens a file folder, where you can add or edit a plot style table | N |

## Menu: Help (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ABOUT` |  | Displays information about this product | N C |
| `AI_DOWNLOAD_OFFLINEHELP` |  | Download Offline Help |  |
| `AI_SEND_FEEDBACK` |  | Submit feedback to us through Autodesk.com |  |
| `DESKTOPANALYTICS` |  | Displays the Desktop Analytics dialog |  |
| `HELP` |  | Opens the Help window | N C |

## Menu: Text (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `TEXTEDIT` | DDEDIT ED TEDIT | Edits text, dimension text, and attribute definitions | C |

## Menu: View (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `NAVSMOTION` | MOTION | Show ShowMotion |  |
| `REDRAWALL` | RA | Refreshes the display of all viewports | S C |
| `REGEN` | RE | Regenerates the entire drawing from the drawing database | S C |
| `REGENALL` | REA | Regenerates the drawing and refreshes all viewports | S C |
| `TOOLBAR` | TO | Displays, hides, and customizes toolbars | H |

## Collaborate (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DWGCOMPARE` |  | Compares two drawings and marks differences |  |

## Geolocation (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `GEOREPOSITION` |  | Repositions the geographic location marker |  |

## Menu: Image (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `IMAGEADJUST` | IAD | Controls the image display of the brightness, contrast, and fade values of images | N |
| `IMAGEFRAME` |  | Controls whether image frames are displayed or hidden from view | S C |
| `IMAGEQUALITY` |  | Controls the display quality of images | S |
| `TRANSPARENCY` |  | Controls whether background pixels in an image are transparent or opaque | S |

## Menu: Light (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `LIGHTGLYPHDISPLAY` |  | Turns on and off the display of light glyphs | C |

## Menu: Tools (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CLEANSCREENON` |  | Toggles clean screen mode on and off | C |
| `COMMANDLINE` | CLI | Displays or hides the Command Line window |  |
| `DSETTINGS` | DDRMODES DS SE | Sets grid and snap, polar tracking, and object snap modes | N |

## Menu: Camera (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DDISTANCE` |  | Starts the 3DORBIT command and makes objects appear closer or farther away | C |

## Menu: Format (11)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CETRANSPARENCY` |  | Sets the current transparency | C |
| `COLOR` | COL COLOUR DDCOLOR | Sets the color for new objects | H C |
| `LAYERSTATE` | LAS LMAN | Saves, restores, and manages named layer states |  |
| `LIMITS` |  | Sets and controls the limits of the grid display in the current Model or Layout tab | S C |
| `LINETYPE` | DDLTYPE LT LTYPE | Loads and sets linetypes | H C |
| `LWEIGHT` | LINEWEIGHT LW | Sets the current lineweight, lineweight display options, and lineweight units | H C |
| `MLSTYLE` |  | Manages styles for multiple parallel lines | N |
| `PLOTSTYLE` |  | Sets the current plot style for new objects, or the assigned plot style for selected objects | N C |
| `RENAME` | REN | Changes the names assigned to items such as layers and dimension styles | H C |
| `THICKNESS` | TH | Sets the current 3D thickness | C |
| `UNITS` | DDUNITS UN | Controls the displayed precision and format for coordinates and angles | H |

## Menu: Insert (10)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DSIN` |  | Imports an Autodesk 3ds MAX (3DS) file |  |
| `ACISIN` |  | Imports an ACIS (SAT) file and creates 3D solid, body, or region objects | C |
| `DGNATTACH` |  | Inserts a reference to a DGN file as an underlay |  |
| `DWFATTACH` |  | Inserts a reference to a DWF or DWFx file as an underlay |  |
| `DXBIN` |  | Imports an AutoCAD DXB (drawing interchange binary) file | C |
| `IMAGEATTACH` | IAT | Inserts a reference to an image file | N |
| `INSERT` | I INSERTURL | Inserts a block or a drawing into the current drawing | H C |
| `PDFATTACH` |  | Attaches a new PDF to the current drawing | N |
| `WMFIN` |  | Imports a Windows metafile |  |
| `XATTACH` | XA | Attaches an external reference to the current drawing | H |

## Menu: Meshes (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DFACE` | 3F | Creates a three-sided or four-sided surface in 3D space | C |

## Menu: Object (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MLEDIT` |  | Edits multiple parallel lines | N C |

## Menu: Spline (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `R_SPLINEDIT` |  | Add Control Vertex |  |

## Menu: Tablet (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `TABLET` |  | Calibrates, configures, and turns on and off an attached digitizing tablet | N C |

## Customization (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `-MENU` |  | Loads a menu (CUIx) file (command line) |  |
| `-TOOLBAR` |  | Shows, hides and positions toolbars (command line) |  |

## Menu: Display (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CAMERADISPLAY` |  | Shows or hides the camera objects in the drawing | C |
| `NAVBAR` |  | Set the visibility of NavBar | C |

## Menu: Inquiry (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MASSPROP` |  | Calculates the mass properties of regions or 3D solids | S C |
| `SETVAR` | SET | Lists or changes the values of system variables | S C |
| `STATUS` |  | Displays drawing statistics, modes, and extents | S C |
| `TIME` |  | Displays the date and time statistics of a drawing | S C |

## Menu: Isolate (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `HIDEOBJECTS` |  | Temporarily hides selected objects for the current drawing session. |  |
| `ISOLATEOBJECTS` | ISOLATE | Temporarily hides all objects except the selected objects for the current drawing session. | S |
| `UNISOLATEOBJECTS` | UNHIDE UNISOLATE | Unhides temporarily hidden objects. | S |

## Menu: Wizards (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ADDPLWIZ` |  | Adds and configures plotters |  |
| `R14PENWIZARD` |  | Creates a color-dependent plot style table |  |
| `STYSHWIZ` |  | Creates a plot style table |  |

## Menu: 3D Osnap (16)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DOSNAP` |  | Sets running 3D object snap modes | C |
| `PCL` |  | Snaps to intersection point of 3 planes |  |
| `PCOR` |  | Snaps nearest point on centerline of cylinder |  |
| `PEDG` |  | Snaps to nearest point on intersection line of two planes |  |
| `PINT` |  | Snaps to intersection point of section line vectors |  |
| `PNEA` |  | Snaps to the nearest point on planar segment of point cloud |  |
| `PNOD` |  | Snaps to closest point in point cloud |  |
| `PPED` |  | Snaps perpendicular to the intersection line of two planes |  |
| `PPER` |  | Snaps perpendicular to a planar segment of point cloud |  |
| `ZCEN` |  | Snaps to the center of a surface |  |
| `ZKNO` |  | Snaps to a point spline knot |  |
| `ZMID` |  | Snaps to the midpoint of an edge |  |
| `ZNEA` |  | Snaps to the nearest point on a surface |  |
| `ZNON` |  | Suppresses running 3D object snap for the current selection |  |
| `ZPER` |  | Snaps to a point perpendicular to an object |  |
| `ZVER` |  | Snaps to the closest vertex of an edge |  |

## Menu: Cropping (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `POINTCLOUDCROP` |  | Specifies a 3D cropping boundary for the point cloud. |  |
| `POINTCLOUDUNCROP` |  | Toggles between display of points outside the cropped area of a point cloud and points inside the cropped area. |  |

## Menu: Palettes (6)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ADCENTER` | ADC ADCENTER CONTENT DC DCENTER | Manages and inserts content such as blocks, xrefs, and hatch patterns | N |
| `BLOCKSPALETTE` |  | Opens or closes the Blocks palette | N |
| `MARKUP` | MSM | Displays information about loaded markup sets and their status |  |
| `RIBBON` |  | Shows or hides the ribbon | S |
| `SHEETSET` | SSM | Opens the Sheet Set Manager |  |
| `TOOLPALETTES` | TP | Opens and closes the Tool Palettes window | N |

## Menu: ViewCube (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `NAVVCUBE` | CUBE | Controls the visibility of the ViewCube | C |

## Web and Mobile (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `OPENFROMWEBMOBILE` |  | Open an existing drawing from AutoCAD Web and Mobile. |  |
| `SAVETOWEBMOBILE` |  | Save the current drawing to AutoCAD Web and Mobile. |  |

## 3D Tools - Mesh (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MESHCAP` |  | Creates a mesh face that connects open edges |  |
| `MESHEXTRUDE` |  | Extends a mesh face into 3D space |  |
| `MESHMERGE` |  | Merges adjacent faces into a single face |  |

## Layout - Layout (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `LAYOUT` |  | Inserts a new layout based on an existing layout template | H C |

## Menu: Dimension (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DIMCENTER` | DCE | Creates the center mark or the centerlines of circles and arcs | S C |

## Menu: Edit Menu (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ADDSELECTED` |  | Starts a draw command based on the object type of the selected object. |  |
| `AI_DESELECT` |  | Removes all objects from the selection set |  |
| `QUICKPROPERTIES` | QP | Toggles Quick Properties |  |
| `SELECTSIMILAR` |  | Selects all objects similar to the object(s) selected based on the Similar settings. | S |

## Menu: Plan View (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PLAN` |  | Displays the plan view of a previously saved user coordinate system | S C |

## Menu: Precision (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AIDIMPREC` |  | Change the dimension precision | C |

## Render - Camera (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CAMERA` | CAM | Creates a camera object in model space | S |

## View - Palettes (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `TEXTSCR` |  | Opens the text window | S C |

## 3D Basics - Edit (8)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CHAMFEREDGE` |  | Bevels the edges of solid objects | C |
| `FILLETEDGE` |  | Rounds and fillets the edges of solid objects | C |
| `MESHCREASE` | CREASE | Sharpens selected mesh faces, edges, or vertices |  |
| `MESHUNCREASE` | UNCREASE | Removes the crease from selected mesh faces, edges, or vertices |  |
| `SURFEXTEND` | EXTENDSRF | Lengthens a surface to meet another object | C |
| `SURFFILLET` | FILLETSRF | Creates a new, rounded surface in the space between existing surfaces | C |
| `SURFTRIM` |  | Trims portions of a surface where it meets another surface or type of geometry | C |
| `SURFUNTRIM` |  | Replaces surface areas removed by the SURFTRIM command | C |

## Image - Clipping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `IMAGECLIP` | ICL | Allows you to delete the old clipping boundary and create a new one | S |

## Menu: Parametric (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PARAMETERSCLOSE` |  | Opens or closes the Parameters Manager |  |

## Menu: Workspaces (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `WORKSPACELABEL` |  | Determines whether workspace label is displayed for the workspace switch in the status bar | C |
| `WSSAVE` |  | Saves the current workspace |  |
| `WSSETTINGS` |  | Displays the Workspace Settings dialog |  |

## Mesh - Edit Face (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MESHSPLIT` | SPLIT | Splits a mesh face into two faces |  |

## Surface - Curves (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `SKETCH` |  | Draws a freehand spline | S C |
| `SURFEXTRACTCURVE` |  | Creates an isoline curve from a surface, solid, or the face of a solid object in the U or V direction | C |

## View - Interface (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `OPTIONS` | OP PREFERENCES | Opens the Options dialog to the Display tab. | N |
| `SYSWINDOWS` |  | Arranges windows and icons in horizontal, non-overlapping tiles | S |

## Menu: Create View (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VIEWDETAIL` |  | Creates a detail view from an existing Drawing View. |  |
| `VIEWPROJ` |  | Creates a projected view from an existing Drawing View. |  |
| `VIEWSECTION` |  | Creates a section view from an existing Drawing View. |  |

## Menu: Stylization (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `POINTCLOUDSTYLIZE` |  | Sets color stylization for selected point cloud. |  |

## 3D Basics - Create (11)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `EDGE` |  | Changes the visibility of 3D face edges | S |
| `EDGESURF` |  | Creates a mesh between four contiguous edges or curves | S C |
| `MESH` |  | Creates a 3D mesh primitive cylinder |  |
| `PLANESURF` |  | Creates a planar surface | C |
| `RULESURF` |  | Creates a mesh that represents the surface between two lines or curves | S C |
| `SURFBLEND` | BLENDSRF | Creates a continuous blend surface between two existing surfaces | C |
| `SURFNETWORK` | NETWORKSRF | Creates a 3D surface in the space between several curves in the U and V directions | C |
| `SURFOFFSET` | OFFSETSRF | Creates a parallel surface a specified distance from the original surface | C |
| `SURFPATCH` | PATCH | Creates a new surface or cap to close an open edge of an existing surface | C |
| `SURFSCULPT` | CREATESOLID | Trims and unions surfaces that bound a region to create a watertight solid | C |
| `TABSURF` |  | Creates a mesh from a line or curve that is swept along a straight path | S C |

## 3D Basics - Modify (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DALIGN` | 3AL | Aligns objects with other objects in 2D and 3D |  |
| `3DARRAY` | 3A | Creates a 3D matrix of objects in a rectangular or polar arrangement |  |
| `ARRAY` | AR | Creates multiple copies of objects in a pattern | H C |
| `MIRROR3D` | 3DMIRROR | Creates a mirrored copy of selected objects across a mirroring plane | S |

## Layout - Viewports (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VPCLIP` |  | Clips layout viewport objects and reshapes the viewport border | S C |

## Menu: Command Menu (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `QUICKCALC` | QC | Displays or hides the QuickCalc calculator |  |

## Menu: Default Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `COUNT` |  | count selected objects |  |
| `SPACETRANS` |  | Converts distances or heights between model space and paper space |  |

## View - Named Views (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `NEWVIEW` | NVIEW | Saves a new named view from what's displayed in the current viewport, or by defining a rectangular window |  |
| `VIEW` | DDVIEW V | Manages Named Views.  Allows creating, deleting, renaming, and editing named views. | H |

## 3D Tools - Surfaces (5)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ANALYSISCURVATURE` | CURVATUREANALYSIS | Displays a color gradient onto surface parts so that you can evaluate the high and low areas of curvature |  |
| `ANALYSISDRAFT` |  | Displays a color gradient onto surfaces so that you evaluate if a model has adequate draft between a part and its mold |  |
| `ANALYSISOPTIONS` |  | Displays the Analysis Options dialog box |  |
| `ANALYSISZEBRA` | ZEBRA | Projects parallel lines onto a model to help you analyze surface continuity |  |
| `PROJECTGEOMETRY` |  | Projects a line or curve onto any type of surface from different angles | C |

## Geolocation - Tools (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `GEOMARKLATLONG` |  | Places a position marker for a location defined by latitude and longitude coordinates |  |
| `GEOMARKME` |  | Places a position marker corresponding to your current location |  |
| `GEOMARKPOINT` |  | Places a position marker at a specified point |  |

## Menu: Point Filters (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `XY` |  | Specifies a .XY point filter |  |
| `XZ` |  | Specifies a .XZ point filter |  |
| `YZ` |  | Specifies a .YZ point filter |  |

## Menu: Text position (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AIDIMTEXTMOVE` |  | Move dimension text alone | C |
| `AI_DIM_TEXTABOVE` |  | Move dimension text above dimension line |  |
| `AI_DIM_TEXTCENTER` |  | Moves dimension text to center position |  |
| `AI_DIM_TEXTHOME` |  | Move dimension text back to its default position |  |

## Render - Animations (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DFLY` |  | Changes the 3D view in a drawing interactively to create the appearance of flying around the model | C |
| `ANIPATH` |  | Saves an animation file of a camera moving or panning in a 3D model |  |
| `WALKFLYSETTINGS` |  | Controls the walk and fly navigation settings | C |

## Table Cells - Merge (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `EDITTABLECELL` |  | Merges all cells in a table |  |

## Block Editor - Close (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BCLOSE` | BC | Exit Block Editor and Return to Drawing |  |

## Manage - Performance (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PERFANALYZER` |  | Records and analyzes AutoCAD performance |  |

## Block Editor - Manage (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BCONSTRUCTION` |  | Converts objects to construction geometry |  |
| `BESETTINGS` |  | Manages Block Editor settings |  |

## Menu: Action Recorder (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ACTRECORD` | ARR | Creates an action macro | S |
| `ACTSTOP` | ARS | Stops the recording or playback of an action macro | S |

## Menu: Dimension Style (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AIDIMSTYLE` |  | Saves the properties of the selected dimension as a new dimension style | C |

## Associative Array Edit (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ARRAYCLOSE` |  | Discards changes made to an array's source objects and exits the array editing state. |  |

## Geolocation - Location (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `GEOGRAPHICLOCATION` | GEO NORTH NORTHDIR | Assigns geographic location using Esri maps from Esri online map service |  |
| `GEOREMOVE` |  | Removes all geographic location information from a drawing file |  |
| `GEOREORIENTMARKER` |  | Changes the location and north direction property of the geographic marker, which identifies the latitude and longitude coordinates |  |

## Render - Sun  Location (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `SUNPROPERTIES` |  | Displays the Sun Properties window |  |

## Section - Adjust Slice (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `SECTIONSPINNERS` |  | Sets the distance increment for section offset and slice thickness spinner controls in the ribbon |  |

## DGN Underlay - Clipping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DGNCLIP` |  | Clips the display of a selected DGN underlay to a specified boundary |  |

## DWF Underlay - Clipping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DWFCLIP` |  | Clips the display of a selected DWF or DWFx underlay to a specified boundary |  |

## Menu: Attribute Display (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ATTDISP` |  | Restores the original visibility settings for all attributes in a drawing | S C |

## Menu: DGN Underlay Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DGNLAYERS` |  | Controls the display of layers in a DGN underlay |  |
| `DGNOSNAP` |  | Enable snapping to objects in a DGN underlay | C |

## Menu: DWF Underlay Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `DWFLAYERS` |  | Controls the display of layers in a DWF underlay |  |
| `DWFOSNAP` |  | Enable snapping to objects in DWF underlay | C |

## Menu: Drawing Utilities (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BLOCKICON` |  | Generates preview images for blocks displayed in DesignCenter | S |
| `DRAWINGRECOVERY` | DRM | Displays a list of drawing files that can be recovered after a program or system failure |  |
| `RECOVER` |  | Repairs and then opens a damaged drawing file | N C |
| `RECOVERALL` |  | Repairs a damaged drawing file along with all attached xrefs |  |

## Menu: Grips Cursor Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `EXIT` |  | Cancels grip edit mode and returns to the command line | C |
| `REFERENCE` |  | Sets the reference point |  |

## Menu: Hatch Object Menu (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `HATCHGENERATEBOUNDARY` |  | Generate Boundary | C |
| `HATCHSETBOUNDARY` |  | Set Boundary | C |
| `HATCHSETORIGIN` |  | Set Origin | C |

## Menu: Mtext Object Menu (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MTEDIT` |  | Opens the Mulitline Text Editor for the selected mtext object |  |

## Menu: PDF Underlay Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PDFLAYERS` |  | Controls the display of layers in a PDF underlay |  |
| `PDFOSNAP` |  | PDFOSNAP command - allows users to toggle on/off the ability to OSNAP to PDF vector geometry.  A check mark is placed next to this item only if PDF… | C |

## PDF Underlay - Clipping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PDFCLIP` |  | PDFCLIP command - allows the user to specify a clipping boundary for their PDF underlay |  |

## 3D Basics - Layers  View (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `LAYER` | DDLMODES LA | Manages layers and layer properties | H C |

## 3D Tools - Solid Editing (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `OFFSETEDGE` |  | Offset Edge | C |

## Block Editor - Open/Save (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BSAVE` | BS | Save Block Definition |  |
| `BSAVEAS` |  | Saves a copy of the block definition under a new name |  |
| `BTESTBLOCK` |  | Opens a window to test the block |  |

## Menu: External Reference (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `XBIND` | XB | Binds dependent symbols of an xref to the current drawing | H C |
| `XCLIPFRAME` |  | Controls the visibility of the xref or block clipping boundaries | C |

## Collaborate - DWG Compare (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `COMPARE` |  | Allows you to highlight the differences between two revisions of the same drawing or different drawings |  |

## External Reference - Edit (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `XOPEN` |  | Opens the block or external reference in a separate window | S |

## Menu: Point Cloud Editing (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `POINTCLOUDMANAGER` |  | Opens or closes the Point Cloud Manager to control the visibility of scans and regions. |  |

## Mesh Modeling - Mesh Edit (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MESHCOLLAPSE` |  | Merges the vertices of selected mesh faces or edges |  |
| `MESHSPIN` |  | Spins the adjoining edge of two triangular mesh faces |  |

## Block Editor - Dimensional (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BCPARAMETER` | CPARAM | Constrains the length of a line, or the distance between two lines, a point on an object and a line, or two points on different objects |  |
| `BTABLE` |  | Creates a Block Properties table and grip |  |

## Menu: Additional Resources (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `AI_BROWSE` |  | Starts a web browser and displays user group information |  |
| `AI_CUSTOM_SAFE` |  | Starts a web browser and displays links to product-specific customization information |  |
| `AI_PRODUCT_SUPPORT_SAFE` |  | Starts a web browser and displays product support information |  |
| `AI_TRAINING_SAFE` |  | Starts a web browser and displays links related to training for this product |  |

## Menu: Viewport Object Menu (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VPMAX` |  | Maximizes the viewport |  |

## Mesh Modeling - Primitives (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MESHPRIMITIVEOPTIONS` |  | Display the Mesh Primitives Options dialog box |  |
| `REVSURF` |  | Creates a mesh by revolving a profile about an axis | S C |

## Surface - Control Vertices (7)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DEDITBAR` |  | Adds and edits control vertices on a NURBS surface or spline | C |
| `CONVTONURBS` |  | Converts a surface, solid, or mesh to a NURBS surface | C |
| `CVADD` | INSERTCONTROLPOINT | Adds control vertices to a NURBS surface or spline | C |
| `CVHIDE` | POINTOFF | Hides the control vertices for NURBS surfaces or splines | C |
| `CVREBUILD` | REBUILD | Allows you to rebuild the control vertices of a NURBS surface or spline | C |
| `CVREMOVE` | REMOVECONTROLPOINT | Removes control vertices from a NURBS surface or spline | C |
| `CVSHOW` | POINTON | Displays the control vertices of a NURBS surface or spline | C |

## Geolocation GeoMap - Update (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `GEOMAPIMAGEUPDATE` |  | Updates image with latest map imagery and optimizes resolution |  |

## Menu: Dimension Name Format (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CONSTRAINTNAMEFORMAT` |  | Display name and expression for dimensional constraints | C |

## Coordination Model - Display (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `3DSWIVEL` |  | Starts the 3DSWIVEL command and simulates the effect of turning the camera | C |
| `3DWALK` | 3DNAVIGATE 3DW | Changes the 3D view in a drawing interactively to create the appearance of walking through the model | C |

## External Reference - Clipping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `XCLIP` | XC | Clips the display of a selected xref or block reference to a specified boundary | S C |

## Menu: Maximized Viewport Menu (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VPMIN` |  | Minimizes the maximized viewport |  |

## Menu: Object Snap Cursor Menu (19)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `APPINT` |  | Snaps to the apparent intersection of two objects |  |
| `CEN` |  | Snaps to the center of an arc, circle, ellipse, or elliptical arc |  |
| `ENDP` |  | Snaps to the closest endpoint of an object |  |
| `EXT` |  | Snaps to the phantom extension of an arc or line |  |
| `FROM` |  | Locates a point offset from a reference point within a command |  |
| `GCE` |  | Snaps to the geometric center point of polyline, 2d polyline and 2d spline |  |
| `INS` |  | Snaps to the insertion point of objects such as text, blocks, or attributes |  |
| `INT` |  | Snaps to the intersection of two objects |  |
| `M2P` |  | Finds the mid between two points |  |
| `MID` |  | Snaps to the midpoint of an object |  |
| `NEA` |  | Snaps to the nearest point on an object |  |
| `NOD` |  | Snaps to a point object |  |
| `NON` |  | Suppresses running object snap for the current selection |  |
| `OSNAP` | DDOSNAP OS | Sets running object snap modes | H C |
| `PAR` |  | Snaps parallel to a specified line |  |
| `PER` |  | Snaps to a point perpendicular to an object |  |
| `QUA` |  | Snaps to a quadrant point of an arc, circle, ellipse, or elliptical arc |  |
| `TAN` |  | Snaps to the tangent of an arc, circle, ellipse, elliptical arc, or spline |  |
| `TT` |  | Creates a temporary point used by Osnaps |  |

## Menu: Show Annotative Objects (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `ANNOALLVISIBLE` |  | Show current scale only | C |

## Menu: Drawing View Object Menu (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VIEWEDIT` |  | Edits selected Drawing View |  |
| `VIEWUPDATE` |  | Updates selected Drawing Views that have become out of date because the source model has changed. |  |

## Point Cloud Extension - Extract (4)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `PCEXTRACTCENTERLINE` |  | Extracts a centerline from a cylindrical segment of a point cloud. |  |
| `PCEXTRACTCORNER` |  | Extracts a corner point from the intersection of 3 planar segments or a point cloud. |  |
| `PCEXTRACTEDGE` |  | Extracts a line from the intersection of 2 planar segments of a point cloud. |  |
| `PCEXTRACTSECTION` |  | Extracts 2D geometry from point cloud for the active section plane |  |

## Reference Edit - Edit Reference (2)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `REFCLOSE` |  | Discards REFEDIT working set changes | S |
| `REFSET` |  | Transfers objects from the host drawing to the REFEDIT working set | S |

## Block Editor - Action Parameters (3)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `BACTIONBAR` |  | Displays action bars for selected parameter objects |  |
| `BACTIONTOOL` |  | Adds a polar stretch action to the block definition |  |
| `BPARAMETER` | PARAM | Adds an alignment parameter to the block definition |  |

## Point Cloud Extension - Cropping (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `POINTCLOUDCROPSTATE` |  | Saves the current crop state to a name |  |

## Menu: Attribute Block Object Menu (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `RESETBLOCK` |  | Resets block references to match the original definition: |  |

## Point Cloud Extension - Visualization (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `POINTCLOUDCOLORMAP` |  | Customizes color schemes and sets ranges for intensity and elevation stylizations of a point cloud; sets colors for classification properties. |  |

## Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)Render (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `MATBROWSEROPEN` | MAT RMAT | Opens and closes Materials Browser |  |

## Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)3D Views (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `VPOINT` | DDVPOINT VP | Sets the three-dimensional viewing direction | S C |

## Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)Visual Styles (1)

| Command | Alias | Description | Flags |
|---|---|---|---|
| `CVPORT` |  | Turns on and off a preset level of transparency for 3D solids and surfaces | C |

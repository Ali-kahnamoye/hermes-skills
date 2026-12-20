# Command reference I–P (part 2/3)

Flags: **S** = script/command-line friendly (74mph rating YES) · **H** = needs hyphen variant for scripts
(e.g. -HATCH) · **N** = dialog/interactive only · **C** = exists in AutoCAD 2026 core console (accoreconsole,
verified via getcname) · **E** = Express Tools.  Categories are the AutoCAD 2026 ribbon panel / menu the command
lives in (from the installed CUIX).  Descriptions are Autodesk's own CUI help strings, completed with 74mph's
2026 command list.  Full data: `data/commands.tsv`.

## I

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-IMAGE` | — | Manages image attachments (command line) | Insert - Reference |  |
| `-INSERT` | -I | Inserts a block without any dialog | Uncategorized | S C |
| `ID` | — | Displays the UCS coordinate values of a specified location | Utilities | S C |
| `IMAGE` | IM | Inserts images in many formats into an AutoCAD drawing file | Uncategorized | H |
| `IMAGEADJUST` | IAD | Controls the image display of the brightness, contrast, and fade values of images | Menu: &Image | N |
| `IMAGEASYNCWAIT` | — | Waits for background raster image loading to complete before proceeding | Uncategorized | S |
| `IMAGEATTACH` | IAT | Inserts a reference to an image file | Menu: &Insert | N |
| `IMAGECLIP` | ICL | Allows you to delete the old clipping boundary and create a new one | Image - Clipping | S |
| `IMAGEEDIT` | — | Launches an image editor application for editing a selected image | Express Tools |  |
| `IMAGEFRAME` | — | Controls whether image frames are displayed or hidden from view | Menu: &Image | S C |
| `IMAGEQUALITY` | — | Controls the display quality of images | Menu: &Image | S |
| `IMPORT` | IMP | Imports files of different formats such as PDF and DGN into the current drawing. | Insert - Import | C |
| `IMPRINT` | — | Imprints 2D geometry on a 3D solid, creating additional edges on planar faces | Solid Editing | C |
| `INS` | — | Snaps to the insertion point of objects such as text, blocks, or attributes | Menu: &Object Snap Cursor Menu |  |
| `INSERT` | I INSERTURL | Inserts a block or a drawing into the current drawing | Menu: &Insert | H C |
| `INSERTOBJ` | IO | Inserts a linked or embedded object | Insert - Data | N |
| `INT` | — | Snaps to the intersection of two objects | Menu: &Object Snap Cursor Menu |  |
| `INTERFERE` | INF | Extract edges from a temporary 3D solid from the interferences between two sets of selected 3D solids | Solid Editing | N |
| `INTERSECT` | IN | Creates a 3D solid or 2D region from selected overlapping solids or regions | Solid Editing | S C |
| `ISOLATEOBJECTS` | ISOLATE | Temporarily hides all objects except the selected objects for the current drawing session. | Menu: &Isolate | S |
| `ISOPLANE` | — | Specifies the current isometric plane | Uncategorized | S C |
| `Identifies the markups in your drawing and converts them to AutoCAD objects like text, leaders, and revision clouds.` | — | Collaborate - Traces | — |  |

## J

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `JOIN` | J | Joins similar objects to form a single, unbroken object | Modify | S C |
| `JPGOUT` | — | Saves objects to a JPEG image file | Export |  |
| `JUSTIFYTEXT` | — | Changes the justification point of selected text objects without changing their locations | Annotate - Text |  |

## L

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-LAYER` | -LA | Full layer management from the command line | Uncategorized | S C |
| `-LAYOUT` | — | Creates, renames, copies layouts (command line) | Layout |  |
| `-LINETYPE` | -LT -LTYPE | Loads and sets linetypes from the command line | Uncategorized | S C |
| `-LWEIGHT` | — | Sets lineweight from the command line | Uncategorized | S C |
| `LA` | — | Layers | Uncategorized |  |
| `LAYCUR` | — | Changes the layer property of selected objects to the current layer | Layers |  |
| `LAYDEL` | — | Deletes all objects on a layer and purges the layer | Layers |  |
| `LAYER` | DDLMODES LA | Manages layers and layer properties | 3D Basics - Layers & View | H C |
| `LAYERCLOSE` | — | Closes the Layer Properties Manager | Uncategorized |  |
| `LAYERP` | — | Undoes the last change or set of changes made to layer settings | Layers |  |
| `LAYERSTATE` | LAS LMAN | Saves, restores, and manages named layer states | Menu: F&ormat |  |
| `LAYERSTATESAVE` | — | Save a new layerstate | Uncategorized |  |
| `LAYFRZ` | — | Freezes the layer of selected objects | Layers |  |
| `LAYISO` | — | Hides or locks all layers except those of the selected objects | Layers |  |
| `LAYLCK` | — | Locks the layer of a selected object | Layers |  |
| `LAYLOCKFADECTL` | — | Controls whether objects on locked layers are faded | Uncategorized | C |
| `LAYMCH` | — | Changes the layer of a selected object to match the destination layer | Layers |  |
| `LAYMCUR` | — | Sets the current layer to that of a selected object | Layers |  |
| `LAYMRG` | — | Merges selected layers into a target layer, removing the previous layers from the drawing | Layers |  |
| `LAYOFF` | — | Turns off the layer of a selected object | Layers |  |
| `LAYON` | — | Turns on all layers in the drawing | Layers |  |
| `LAYOUT` | — | Inserts a new layout based on an existing layout template | Layout - Layout | H C |
| `LAYOUTMERGE` | — | Merges the objects from other layouts into one layout and saves corresponding views | Express Tools |  |
| `LAYTHW` | — | Thaws all layers in the drawing | Layers |  |
| `LAYTRANS` | — | Translates the layers in the current drawing to specified layer standards | Manage - CAD Standards |  |
| `LAYULK` | — | Unlocks the layer of a selected object | Layers |  |
| `LAYUNISO` | — | Restores all layers that were hidden or locked with the LAYISO command | Layers |  |
| `LAYVPI` | — | Freezes selected layers in all layout viewports except the current viewport | Layers |  |
| `LAYWALK` | — | Displays objects on selected layers and hides objects on all other layers | Layers |  |
| `LEADER` | LEAD | Creates a line connecting annotation to a feature | Uncategorized | S C |
| `LENGTHEN` | LEN | Changes the length of objects and the included angle of arcs | Modify | S C |
| `LIGHT` | — | Manages lights and lighting effects | Uncategorized | N |
| `LIGHTGLYPHDISPLAY` | — | Turns on and off the display of light glyphs | Menu: &Light | C |
| `LIGHTINGUNITS` | — | Turns on international lighting units (SI) and photometric lighting | Uncategorized | C |
| `LIGHTLIST` | — | Turns on and off the Lights in Model palette that lists all lights in the model | Render - Lights |  |
| `LIMITS` | — | Sets and controls the limits of the grid display in the current Model or Layout tab | Menu: F&ormat | S C |
| `LINE` | L | Creates straight line segments | Draw | S C |
| `LINETYPE` | DDLTYPE LT LTYPE | Loads and sets linetypes | Menu: F&ormat | H C |
| `LIST` | LI LS SHOWMAT | Displays property data for selected objects | Properties | S C |
| `LIVESECTION` | — | Toggles the live section state on or off for the section object | Section |  |
| `LOAD` | — | Makes shapes available for use by the SHAPE command | Uncategorized | N C |
| `LOCKUI` | — | Unlocks all toolbars and windows | Menu: &All | C |
| `LOFT` | — | Creates a 3D solid or surface in the space between several cross sections | Modeling | S C |
| `LOGFILEOFF` | — | Closes the log file opened by LOGFILEON | Uncategorized | S C |
| `LOGFILEON` | — | Writes the text window contents to a file | Uncategorized | S C |
| `LT` | — | Ltypes | Uncategorized |  |
| `LTSCALE` | LTS | Sets the linetype scale factor | Uncategorized | S C |
| `LWEIGHT` | LINEWEIGHT LW | Sets the current lineweight, lineweight display options, and lineweight units | Menu: F&ormat | H C |

## M

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-MENU` | — | Loads a menu (CUIx) file (command line) | Customization |  |
| `-MTEXT` | -T | Creates multiline text from the command line | Uncategorized | S |
| `M2P` | — | Finds the mid between two points | Menu: &Object Snap Cursor Menu |  |
| `MARKUP` | MSM | Displays information about loaded markup sets and their status | Menu: Palettes |  |
| `MARKUPIMPORT` | — | Import markup into a trace | — |  |
| `MASSPROP` | — | Calculates the mass properties of regions or 3D solids | Menu: In&quiry | S C |
| `MATBROWSEROPEN` | MAT RMAT | Opens and closes Materials Browser | Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)R&ender |  |
| `MATCHCELL` | — | Applies the properties of a selected table cell to other table cells | Uncategorized |  |
| `MATCHPROP` | MA PAINTER | Applies the properties of a selected object to other objects | Properties | S |
| `MATEDITOROPEN` | — | Opens and closes Materials Editor | Render - Materials |  |
| `MATERIALASSIGN` | — | Uses the current material defined in the CMATERIAL system variable | Uncategorized |  |
| `MATERIALATTACH` | — | Associates materials with layers | Render - Materials |  |
| `MATERIALMAP` | SETUV | Applies the mapping from the original object or face to the selected objects | Render - Materials |  |
| `MATERIALS` | — | Opens the materials library/browser (legacy rendering) | Render |  |
| `MATLIB` | — | Opens the materials library manager | Render |  |
| `MC` | — | Mid Cent | Uncategorized |  |
| `MEASURE` | ME | Creates point objects or blocks at measured intervals along the length or perimeter of an object | Draw | S C |
| `MEASUREGEOM` | MEA | Displays measurements of the geometry near the cursor in a 2D plan view | Utilities | S C |
| `MENU` | — | Loads a menu file | Uncategorized | H |
| `MENULOAD` | — | Load acad menu files | Uncategorized | S |
| `MENUUNLOAD` | — | Unload acad menu files | Uncategorized | S |
| `MESH` | — | Creates a 3D mesh primitive cylinder | 3D Basics - Create |  |
| `MESHCAP` | — | Creates a mesh face that connects open edges | 3D Tools - Mesh |  |
| `MESHCOLLAPSE` | — | Merges the vertices of selected mesh faces or edges | Mesh Modeling - Mesh Edit |  |
| `MESHCREASE` | CREASE | Sharpens selected mesh faces, edges, or vertices | 3D Basics - Edit |  |
| `MESHEXTRUDE` | — | Extends a mesh face into 3D space | 3D Tools - Mesh |  |
| `MESHMERGE` | — | Merges adjacent faces into a single face | 3D Tools - Mesh |  |
| `MESHOPTIONS` | — | Display the Mesh Tessellation Options dialog box | Mesh |  |
| `MESHPRIMITIVEOPTIONS` | — | Display the Mesh Primitives Options dialog box | Mesh Modeling - Primitives |  |
| `MESHREFINE` | REFINE | Multiplies the number of faces in selected mesh objects or mesh faces | Mesh |  |
| `MESHSMOOTH` | CONVTOMESH SMOOTH | Converts 3D object to mesh object | Mesh |  |
| `MESHSMOOTHLESS` | LESS | Decreases the level of smoothness for  mesh objects by one level | Mesh |  |
| `MESHSMOOTHMORE` | MORE | Increases the level smoothness for mesh objects by one level | Mesh |  |
| `MESHSPIN` | — | Spins the adjoining edge of two triangular mesh faces | Mesh Modeling - Mesh Edit |  |
| `MESHSPLIT` | SPLIT | Splits a mesh face into two faces | Mesh - Edit Face |  |
| `MESHUNCREASE` | UNCREASE | Removes the crease from selected mesh faces, edges, or vertices | 3D Basics - Edit |  |
| `MI` | — | Mirror | Uncategorized |  |
| `MID` | — | Snaps to the midpoint of an object | Menu: &Object Snap Cursor Menu |  |
| `MIDPOINT` | — | TABLET4_midpoint | Uncategorized |  |
| `MINSERT` | — | Inserts multiple instances of a block in a rectangular array | Uncategorized | S C |
| `MIRROR` | MI | Creates a mirrored copy of selected objects | Modify | S C |
| `MIRROR3D` | 3DMIRROR | Creates a mirrored copy of selected objects across a mirroring plane | 3D Basics - Modify | S |
| `MIRRTEXT` | — | Mirrtex: | Uncategorized | C |
| `MKLTYPE` | — | Creates a linetype based on selected objects | Express Tools |  |
| `MKSHAPE` | — | Creates a shape based on selected objects | Express Tools |  |
| `ML` | — | Mid Left | Uncategorized |  |
| `MLEADER` | MLD | Creates a multileader object | Annotation | S C |
| `MLEADERALIGN` | MLA | Aligns and spaces selected multileader objects | Annotation | C |
| `MLEADERCOLLECT` | MLC | Organizes selected multileaders that contain blocks into rows or columns, and displays the result with a single leader line | Annotation | C |
| `MLEADEREDIT` | MLE | Removes a leader line from an existing multileader object | Annotation | C |
| `MLEADERSTYLE` | MLS | Creates and modifies multileader styles | Annotation | N |
| `MLEDIT` | — | Edits multiple parallel lines | Menu: &Object | N C |
| `MLINE` | ML | Creates multiple parallel lines | Menu: &Draw | S C |
| `MLSTYLE` | — | Manages styles for multiple parallel lines | Menu: F&ormat | N |
| `MO` | — | Move | Uncategorized |  |
| `MOCORO` | — | Moves, copies, rotates, and scales objects | Express Tools |  |
| `MODEL` | — | Switches from a named (paper space) layout to the Model layout | Uncategorized | S C |
| `MOVE` | M | Displaces objects a specified distance in a specified direction | Modify | S C |
| `MOVEBAK` | — | Moves saved AutoCAD backup files to a directory | Express Tools |  |
| `MR` | — | Mid Rght | Uncategorized |  |
| `MREDO` | — | Reverses the effects of the previous UNDO or U command | Menu: &Edit | C |
| `MSLIDE` | — | Creates a slide file of the current model viewport or the current layout | Uncategorized |  |
| `MSPACE` | MS | Switches from paper space to a model space viewport | Uncategorized | S C |
| `MSTRETCH` | — | Stretches objects with multiple selection windows | Express Tools |  |
| `MTEDIT` | — | Opens the Mulitline Text Editor for the selected mtext object | Menu: Mtext Object Menu |  |
| `MTEXT` | MT T | Creates a multiline text object | Annotation | H |
| `MULTIPLE` | — | Repeats the next command until canceled | Uncategorized | S C |
| `MVIEW` | MV | Creates floating viewports and turns on existing floating viewports | Uncategorized | S C |
| `MVSETUP` | — | Sets up the specifications of a drawing | Uncategorized | S |

## N

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `NAVBAR` | — | Set the visibility of NavBar | Menu: Disp&lay | C |
| `NAVSMOTION` | MOTION | Show ShowMotion | Menu: &View |  |
| `NAVSWHEEL` | WHEEL | Provides access to the general navigation tools Zoom, Orbit, Pan, and Rewind, and specialized navigation tools Center, Up/Down, Walk, and Look with the mouse cursor-si… | View - Navigate 3D | C |
| `NAVVCUBE` | CUBE | Controls the visibility of the ViewCube | Menu: &ViewCube | C |
| `NCOPY` | — | Copies objects nested inside blocks and external references | Modify |  |
| `NEA` | — | Snaps to the nearest point on an object | Menu: &Object Snap Cursor Menu |  |
| `NEAREST` | — | TABLET4_nearest | Uncategorized |  |
| `NETLOAD` | — | Loads a .NET application | Uncategorized |  |
| `NEW` | — | Creates a new drawing file | Menu: &File | N C |
| `NEWSHEETSET` | — | Creates a new sheet set | Menu: &File |  |
| `NEWVIEW` | NVIEW | Saves a new named view from what's displayed in the current viewport, or by defining a rectangular window | View - Named Views |  |
| `NOD` | — | Snaps to a point object | Menu: &Object Snap Cursor Menu |  |
| `NODE` | — | TABLET4_node | Uncategorized |  |
| `NON` | — | Suppresses running object snap for the current selection | Menu: &Object Snap Cursor Menu |  |
| `NONE` | — | TABLET4_none | Uncategorized |  |

## O

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-OSNAP` | -OS | Sets object snap modes from the command line | Uncategorized | S C |
| `OBJECTSCALE` | — | Adds the current annotation scale to the selected annotative objects | Annotate - Annotation Scaling |  |
| `OFF` | — | Off | Uncategorized |  |
| `OFFSET` | O | Creates concentric circles, parallel lines, and parallel curves | Modify | S C |
| `OFFSETEDGE` | — | Offset Edge | 3D Tools - Solid Editing | C |
| `OLELINKS` | — | Updates, changes, and cancels existing OLE links | Menu: &Edit | N |
| `OLEOPEN` | — | Open OLE object in its associated application | Uncategorized |  |
| `OLESCALE` | — | Displays the OLE Properties dialog box | Uncategorized | N |
| `ON` | — | On | Uncategorized |  |
| `ONLINEAUTOCAD360` | — | Launches AutoCAD web in your default browser. | Uncategorized |  |
| `ONLINEDESIGNSHARE` | — | Upload design views to a secure cloud location for viewing and sharing from your browser. | Uncategorized |  |
| `OOPS` | — | Restores erased objects | Uncategorized | S C |
| `OPEN` | DXFIN OPENURL | Opens an existing drawing file | Menu: &File | N C |
| `OPENDWFMARKUP` | — | Loads a DWF file that contains markups | Menu: &File |  |
| `OPENFROMWEBMOBILE` | — | Open an existing drawing from AutoCAD Web and Mobile. | Web and Mobile |  |
| `OPENSHEETSET` | — | Opens a specified sheet set | Menu: &File |  |
| `OPTIONS` | OP PREFERENCES | Opens the Options dialog to the Display tab. | View - Interface | N |
| `ORTHO` | — | Constrains cursor movement | Uncategorized | S C |
| `ORTHOMODE` | — | Disable All Snapping and Tracking | Uncategorized | C |
| `OSMODE` | — | Object Snap Enforcement | Uncategorized | C |
| `OSNAP` | DDOSNAP OS | Sets running object snap modes | Menu: &Object Snap Cursor Menu | H C |
| `OVERKILL` | — | Cleans up overlapping geometry by removing duplicated and/or unneeded objects | Modify |  |

## P

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-PAGESETUP` | — | Manages page setups from the command line | Uncategorized | S C |
| `-PAN` | — | Pans the view (command line) | View |  |
| `-PLOT` | — | Plots or exports to PDF without the Plot dialog | Uncategorized | S C |
| `-PURGE` | -PU | Purges all unused items without any dialog or confirmation | Uncategorized | S |
| `P0` | — | Snap Menu | Uncategorized |  |
| `PA` | — | Pan | Uncategorized |  |
| `PAGESETUP` | — | Controls the page layout, plotting device, paper size, and other settings for each new layout | Output - Plot | H C |
| `PAN` | P | Moves the view by the specified distance | View - Navigate 2D | S C |
| `PAR` | — | Snaps parallel to a specified line | Menu: &Object Snap Cursor Menu |  |
| `PARALLEL` | — | TABLET4_parallel | Uncategorized |  |
| `PARAMETERS` | PAR | Opens or closes the Parameters Manager | Uncategorized |  |
| `PARAMETERSCLOSE` | — | Opens or closes the Parameters Manager | Menu: &Parametric |  |
| `PARTIALOAD` | — | Loads additional geometry into a partially opened drawing | Menu: &File | N C |
| `PARTIALOPEN` | — | Loads geometry from a selected view or layer into a drawing | Uncategorized | N |
| `PASTEASHYPERLINK` | — | Creates a hyperlink to a file, and associates it with a selected object | Clipboard |  |
| `PASTEBLOCK` | — | Pastes objects from the Clipboard into the current drawing as a block | Clipboard | S C |
| `PASTECLIP` | — | Pastes objects from the Clipboard into the current drawing | Clipboard | S C |
| `PASTEORIG` | — | Pastes objects from the Clipboard into the current drawing using the original coordinates | Clipboard | S C |
| `PASTESPEC` | PA | Pastes objects from the Clipboard into the current drawing and controls the format of the data | Clipboard | N |
| `PCEXTRACTCENTERLINE` | — | Extracts a centerline from a cylindrical segment of a point cloud. | Point Cloud Extension - Extract |  |
| `PCEXTRACTCORNER` | — | Extracts a corner point from the intersection of 3 planar segments or a point cloud. | Point Cloud Extension - Extract |  |
| `PCEXTRACTEDGE` | — | Extracts a line from the intersection of 2 planar segments of a point cloud. | Point Cloud Extension - Extract |  |
| `PCEXTRACTSECTION` | — | Extracts 2D geometry from point cloud for the active section plane | Point Cloud Extension - Extract |  |
| `PCL` | — | Snaps to intersection point of 3 planes | Menu: &3D Osnap |  |
| `PCOR` | — | Snaps nearest point on centerline of cylinder | Menu: &3D Osnap |  |
| `PDFATTACH` | — | Attaches a new PDF to the current drawing | Menu: &Insert | N |
| `PDFCLIP` | — | PDFCLIP command - allows the user to specify a clipping boundary for their PDF underlay | PDF Underlay - Clipping |  |
| `PDFIMPORT` | — | Imports data from a page of a PDF file into the current drawing as AutoCAD objects. | Insert - Import |  |
| `PDFLAYERS` | — | Controls the display of layers in a PDF underlay | Menu: PDF Underlay Menu |  |
| `PDFOSNAP` | — | PDFOSNAP command - allows users to toggle on/off the ability to OSNAP to PDF vector geometry.  A check mark is placed next to this item only if PDFOSNAP is 1 | Menu: PDF Underlay Menu | C |
| `PDFSHXTEXT` | — | Specifies the SHX fonts to compare against when converting imported PDF text geometry to text | Insert - Import |  |
| `PDMODE` | — | Pdmode: | Uncategorized | C |
| `PDSIZE` | — | Pdsize: | Uncategorized | C |
| `PEDG` | — | Snaps to nearest point on intersection line of two planes | Menu: &3D Osnap |  |
| `PEDIT` | PE | Fits pairs of arcs through and between the vertices of a polyline | Modify | S C |
| `PELLIPSE` | — | Pellips: | Uncategorized | C |
| `PER` | — | Snaps to a point perpendicular to an object | Menu: &Object Snap Cursor Menu |  |
| `PERFANALYZER` | — | Records and analyzes AutoCAD performance | Manage - Performance |  |
| `PERPEND` | — | TABLET4_perpend | Uncategorized |  |
| `PFACE` | — | Creates a 3D polyface mesh vertex by vertex | Uncategorized | S C |
| `PICKSTYLE` | — | Turns group selection on and off | Uncategorized | C |
| `PINT` | — | Snaps to intersection point of section line vectors | Menu: &3D Osnap |  |
| `PLACEBLOCK` | — | Places a Smart Block detected from drawing context | Uncategorized | S |
| `PLACEMENTSWITCH` | — | Command7 | Uncategorized | C |
| `PLAN` | — | Displays the plan view of a previously saved user coordinate system | Menu: &Plan View | S C |
| `PLANESURF` | — | Creates a planar surface | 3D Basics - Create | C |
| `PLINE` | PL | Creates a 2D polyline | Draw | S C |
| `PLOT` | DWFOUT PRINT | Prints a drawing to a plotter, printer, or file | Output - Plot | H C |
| `PLOTSTAMP` | DDPLOTSTAMP | Places a plot stamp on a specified corner of each drawing and logs it to a file | Uncategorized |  |
| `PLOTSTYLE` | — | Sets the current plot style for new objects, or the assigned plot style for selected objects | Menu: F&ormat | N C |
| `PLOTTERMANAGER` | — | Displays the Plotter Manager, where you can add or edit a plotter configuration | Output - Plot | N |
| `PLT2DWG` | — | Imports HP-GL files into the current drawing session | Express Tools |  |
| `PMANALYZESTART` | — | Starts Predictive Move analysis | Uncategorized | S |
| `PMANALYZESTOP` | — | Stops Predictive Move analysis | Uncategorized | S |
| `PNEA` | — | Snaps to the nearest point on planar segment of point cloud | Menu: &3D Osnap |  |
| `PNGOUT` | — | Export as a png file | Uncategorized |  |
| `PNOD` | — | Snaps to closest point in point cloud | Menu: &3D Osnap |  |
| `PO` | — | Points | Uncategorized |  |
| `POINT` | PO | Creates multiple point objects | Draw | S C |
| `POINTCLOUDATTACH` | PCATTACH | Attaches point cloud scan and project files to a drawing. | Uncategorized |  |
| `POINTCLOUDAUTOUPDATE` | — | Point Cloud Auto Update | Uncategorized | C |
| `POINTCLOUDCOLORMAP` | — | Customizes color schemes and sets ranges for intensity and elevation stylizations of a point cloud; sets colors for classification properties. | Point Cloud Extension - Visualization |  |
| `POINTCLOUDCROP` | — | Specifies a 3D cropping boundary for the point cloud. | Menu: Cropping |  |
| `POINTCLOUDCROPSTATE` | — | Saves the current crop state to a name | Point Cloud Extension - Cropping |  |
| `POINTCLOUDDENSITY` | — | Sets the density of points that can be displayed for all point clouds in the drawing, based on a percentage of the current limit. | Uncategorized | C |
| `POINTCLOUDMANAGER` | — | Opens or closes the Point Cloud Manager to control the visibility of scans and regions. | Menu: Point Clo&ud Editing |  |
| `POINTCLOUDMANAGERCLOSE` | — | Opens or closes the Point Cloud Manager to control the visibility of scans and regions. | Uncategorized |  |
| `POINTCLOUDRTDENSITY` | — | Sets the density of points that are displayed during real-time zooming, panning, or orbiting. | Uncategorized | C |
| `POINTCLOUDSTYLIZE` | — | Sets color stylization for selected point cloud. | Menu: Stylization |  |
| `POINTCLOUDUNCROP` | — | Toggles between display of points outside the cropped area of a point cloud and points inside the cropped area. | Menu: Cropping |  |
| `POINTLIGHT` | FREEPOINT | Creates a point light that radiates light in all directions from its location | Render - Lights |  |
| `POLYGON` | POL | Creates an equilateral closed polyline | Draw | S C |
| `POLYSOLID` | PSOLID | Creates a 3D wall-like polysolid | Modeling | C |
| `PPED` | — | Snaps perpendicular to the intersection line of two planes | Menu: &3D Osnap |  |
| `PPER` | — | Snaps perpendicular to a planar segment of point cloud | Menu: &3D Osnap |  |
| `PRESSPULL` | — | Presses or pulls bounded areas | Modeling | C |
| `PREVIEW` | PRE | Displays the drawing as it will be plotted | Output - Plot | S C |
| `PROJECTGEOMETRY` | — | Projects a line or curve onto any type of surface from different angles | 3D Tools - Surfaces | C |
| `PROPERTIES` | CH DDCHPROP DDMODIFY MO PR PROPS | Controls properties of existing objects | Properties | N |
| `PROPERTIESCLOSE` | PRCLOSE | Closes the Properties palette | Uncategorized | S |
| `PROPULATE` | — | Updates, lists, and clears drawing property information | Express Tools |  |
| `PSDRAG` | — | Controls the appearance of a PostScript image as it is dragged with PSIN | Uncategorized | S |
| `PSETUPIN` | — | Imports a user-defined page setup into a new drawing layout | Uncategorized | N C |
| `PSFILL` | — | Fills a 2D polyline outline with a PostScript pattern | Uncategorized | S |
| `PSIN` | — | Imports a PostScript file | Uncategorized |  |
| `PSOUT` | — | Creates an encapsulated PostScript file | Uncategorized | C |
| `PSPACE` | PS | In a layout, switches from model space in a viewport to paper space | Uncategorized | S C |
| `PTYPE` | DDPTYPE | Specifies the display style and size of point objects | Utilities |  |
| `PUBLISH` | — | Publishes drawings to an electronic sheet set (DWF, DWFx, or PDF files) or to a  plotter | Output - Plot | H C |
| `PURGE` | PU | Removes unused named items, such as block definitions and layers, from the drawing | Manage - Cleanup | H |
| `PUSHTODOCSOPEN` | P2D | Open the Push to Autodesk Docs palette. | Uncategorized |  |
| `PYRAMID` | PYR | Creates a 3D solid pyramid | Modeling | C |

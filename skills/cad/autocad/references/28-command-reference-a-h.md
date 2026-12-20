# Command reference A–H (996-command catalogue, part 1/3)

Flags: **S** = script/command-line friendly (74mph rating YES) · **H** = needs hyphen variant for scripts
(e.g. -HATCH) · **N** = dialog/interactive only · **C** = exists in AutoCAD 2026 core console (accoreconsole,
verified via getcname) · **E** = Express Tools.  Categories are the AutoCAD 2026 ribbon panel / menu the command
lives in (from the installed CUIX).  Descriptions are Autodesk's own CUI help strings, completed with 74mph's
2026 command list.  Full data: `data/commands.tsv`.

## A

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-ARRAY` | -AR | Command-line array (replaces dialog added in 2012) | Uncategorized | S C |
| `-ATTDEF` | — | Creates an attribute definition using the command line | Blocks |  |
| `-ATTEDIT` | -ATE ATTE | Edits attributes from the command line | Uncategorized | S C |
| `-ATTEXT` | — | Extracts attribute data to a file (command line) | Blocks |  |
| `ABOUT` | — | Displays information about this product | Menu: &Help | N C |
| `ACAD_COLORDLG` | — | ColorDlg | Uncategorized |  |
| `ACCESS_SUBCTR` | — | Connects to the Subscription Center and provides self-paced, interactive lessons to subscription customers | Uncategorized | C |
| `ACET-LOAD-EXPRESSTOOLS` | — | Displays Help for the AutoCAD Express Tools | Express Tools |  |
| `ACISIN` | — | Imports an ACIS (SAT) file and creates 3D solid, body, or region objects | Menu: &Insert | C |
| `ACISOUT` | — | Exports solid objects to an ACIS file | Uncategorized | C |
| `ACTIVITYINSIGHTSCLOSE` | AICLOSE DWGHISTORYCLOSE | Closes the Activity Insights panel | Uncategorized | S |
| `ACTIVITYINSIGHTSOPEN` | AIOPEN DWGHISTORY | Open the Activity Insights palette. | Uncategorized | N |
| `ACTIVITYINSIGHTSSTARTPAGEOPEN` | — | Open the Activity Insights palette on the StartPage. | Uncategorized |  |
| `ACTRECORD` | ARR | Creates an action macro | Menu: Ac&tion Recorder | S |
| `ACTSTOP` | ARS | Stops the recording or playback of an action macro | Menu: Ac&tion Recorder | S |
| `ADCCLOSE` | — | Closes Design Center | Uncategorized | S |
| `ADCENTER` | ADC ADCENTER CONTENT DC DCENTER | Manages and inserts content such as blocks, xrefs, and hatch patterns | Menu: Palettes | N |
| `ADCNAVIGATE` | — | Directs DesignCenter to a specified path | Uncategorized | S |
| `ADD` | — | Add | Uncategorized |  |
| `ADDPLWIZ` | — | Adds and configures plotters | Menu: Wi&zards |  |
| `ADDSELECTED` | — | Starts a draw command based on the object type of the selected object. | Menu: Edit Menu |  |
| `ADJUST` | — | Adjust the fade, contrast, brightness and monochrome settings of an image or underlay (DWF, DWFx, PDF, or DGN) | Insert - Reference |  |
| `AIDIMFLIPARROW` | — | Flips the dimension arrow to the adjacent side of an extension line | Uncategorized | C |
| `AIDIMPREC` | — | Change the dimension precision | Menu: P&recision | C |
| `AIDIMSTYLE` | — | Saves the properties of the selected dimension as a new dimension style | Menu: &Dimension Style | C |
| `AIDIMTEXTMOVE` | — | Move dimension text alone | Menu: Te&xt position | C |
| `AIOBJECTSCALEADD` | — | Adds an annotation scale to the selected annotative objects | Uncategorized |  |
| `AI_BROWSE` | — | Starts a web browser and displays user group information | Menu: Additional &Resources |  |
| `AI_CUSTOM_SAFE` | — | Starts a web browser and displays links to product-specific customization information | Menu: Additional &Resources |  |
| `AI_DESELECT` | — | Removes all objects from the selection set | Menu: Edit Menu |  |
| `AI_DIM_TEXTABOVE` | — | Move dimension text above dimension line | Menu: Te&xt position |  |
| `AI_DIM_TEXTCENTER` | — | Moves dimension text to center position | Menu: Te&xt position |  |
| `AI_DIM_TEXTHOME` | — | Move dimension text back to its default position | Menu: Te&xt position |  |
| `AI_DOWNLOAD_OFFLINEHELP` | — | Download Offline Help | Menu: &Help |  |
| `AI_EDITCUSTFILE` | — | Opens the Program Parameters (PGP) text file that defines command abbreviations | Manage - Customization |  |
| `AI_PRODUCT_SUPPORT_SAFE` | — | Starts a web browser and displays product support information | Menu: Additional &Resources |  |
| `AI_ROOTMENUS` | — | AutoCAD | Uncategorized |  |
| `AI_SELALL` | — | Selects all objects in either model space or the current layout, except those objects on frozen or on locked layers | Utilities |  |
| `AI_SEND_FEEDBACK` | — | Submit feedback to us through Autodesk.com | Menu: &Help |  |
| `AI_TILEDVP` | — | Tiled Viewports, Four:  Equal | View - Viewports |  |
| `AI_TILEDVP_CHK` | — | Layout | Uncategorized |  |
| `AI_TRAINING_SAFE` | — | Starts a web browser and displays links related to training for this product | Menu: Additional &Resources |  |
| `ALIASEDIT` | — | Launches an editor for aliases stored in the acad.pgp file | Express Tools |  |
| `ALIGN` | AL | Aligns objects with other objects in 2D and 3D | Modify | S |
| `ALIGNSPACE` | — | Aligns model space objects in different viewports with each other or with objects in paper space | Express Tools |  |
| `ALL` | — | Selects all objects on thawed layers | Uncategorized |  |
| `ANALYSISCURVATURE` | CURVATUREANALYSIS | Displays a color gradient onto surface parts so that you can evaluate the high and low areas of curvature | 3D Tools - Surfaces |  |
| `ANALYSISDRAFT` | — | Displays a color gradient onto surfaces so that you evaluate if a model has adequate draft between a part and its mold | 3D Tools - Surfaces |  |
| `ANALYSISOPTIONS` | — | Displays the Analysis Options dialog box | 3D Tools - Surfaces |  |
| `ANALYSISZEBRA` | ZEBRA | Projects parallel lines onto a model to help you analyze surface continuity | 3D Tools - Surfaces |  |
| `ANIPATH` | — | Saves an animation file of a camera moving or panning in a 3D model | Render - Animations |  |
| `ANNOALLVISIBLE` | — | Show current scale only | Menu: Show Annotat&ive Objects | C |
| `ANNORESET` | — | Resets the locations of all alternate scale representations of the selected annotative objects | Annotate - Annotation Scaling |  |
| `APERTURE` | — | Controls size of the object snap target box | Uncategorized | S C |
| `APPINT` | — | Snaps to the apparent intersection of two objects | Menu: &Object Snap Cursor Menu |  |
| `APPLOAD` | AP | Loads and unloads applications and defines which applications to load at startup | Manage - Applications | N |
| `ARC` | A | Creates an arc (3-point, center/start/end, start/center/end, start/end/angle, radius, chord, length, Continue) | Draw | S C |
| `ARCTEXT` | — | Creates text following a selected arc | Express Tools |  |
| `AREA` | AA | Calculates area and perimeter of objects or areas | Uncategorized | S C |
| `ARRAY` | AR | Creates multiple copies of objects in a pattern | 3D Basics - Modify | H C |
| `ARRAYCLASSIC` | — | Creates non-associative rectangular/polar arrays through the classic dialog | Modify |  |
| `ARRAYCLOSE` | — | Discards changes made to an array's source objects and exits the array editing state. | Associative Array Edit |  |
| `ARRAYEDIT` | — | Maintains current item spacing when the path is edited, or when the number of items is edited through grips or the Properties palette. | Modify |  |
| `ARRAYPATH` | — | Evenly distributes object copies along a path or a portion of a path. | Modify |  |
| `ARRAYPOLAR` | — | Evenly distributes object copies in a circular pattern around a center point or axis of rotation. | Modify |  |
| `ARRAYRECT` | — | Distributes object copies into any combination of rows, columns, and levels. | Modify |  |
| `ARX` | — | Loads, unloads, and provides information about ObjectARX applications | Uncategorized | S C |
| `ASSISTANTOPEN` | ASOPEN | Open the Autodesk Assistant palette. | Uncategorized |  |
| `ATTACH` | — | Inserts references to external files such as other drawings, raster images, and underlays. | Insert - Reference |  |
| `ATTDEF` | ATT DDATTDEF | Creates an attribute definition for storing data in a block | Block | H C |
| `ATTDISP` | — | Restores the original visibility settings for all attributes in a drawing | Menu: &Attribute Display | S C |
| `ATTEDIT` | ATE DDATTE | Changes attribute information | Uncategorized | H C |
| `ATTEXT` | DDATTEXT | Extracts attribute data, informational text associated with a block, into a file | Uncategorized | H C |
| `ATTIN` | — | Inserts attribute information into the drawing | Express Tools |  |
| `ATTIPEDIT` | ATI | ATTIPEDIT | Uncategorized |  |
| `ATTOUT` | — | Extracts attribute information from the drawing | Express Tools |  |
| `ATTREDEF` | — | Redefines a block and updates associated attributes | Uncategorized | S |
| `ATTSYNC` | — | Updates block references with new and changed attributes from a specified block definition | Block |  |
| `AUDIT` | — | Evaluates the integrity of a drawing and corrects some errors | Manage - Cleanup | S C |
| `AUDITCTL` | — | Auditct: | Uncategorized | C |
| `AUTOCONSTRAIN` | — | Applies multiple geometric constraints to the selected objects | Parametric - Geometric |  |
| `AUTOPUBLISH` | — | Publishes drawings to DWF, DWFx, or PDF files automatically to a specified location | Uncategorized | C |
| `AUTOSNAP` | — | Toggle Polar Mode | Uncategorized | C |

## B

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-BCONVERT` | — | Command-line version of BCONVERT | Uncategorized | S |
| `-BLOCK` | -B | Creates a block definition from the command line | Uncategorized | S C |
| `-BOUNDARY` | — | Creates a region or polyline from enclosed areas (command line) | Draw |  |
| `-BREPLACE` | — | Command-line block replacement | Uncategorized | S |
| `-BSEARCH` | -BCONVERT | Converts selected entities into blocks from the command line | Uncategorized | S |
| `BACTION` | AC | Action | Uncategorized |  |
| `BACTIONBAR` | — | Displays action bars for selected parameter objects | Block Editor - Action Parameters |  |
| `BACTIONTOOL` | — | Adds a polar stretch action to the block definition | Block Editor - Action Parameters |  |
| `BASE` | — | Sets the insertion base point for the current drawing | Block | S C |
| `BATTMAN` | — | Manages the attributes for a selected block definition | Block |  |
| `BC` | — | Bot Cent | Uncategorized |  |
| `BCLOSE` | BC | Exit Block Editor and Return to Drawing | Block Editor - Close |  |
| `BCONSTRUCTION` | — | Converts objects to construction geometry | Block Editor - Manage |  |
| `BCONVERT` | — | Converts selected objects into a block definition | Uncategorized | H |
| `BCPARAMETER` | CPARAM | Constrains the length of a line, or the distance between two lines, a point on an object and a line, or two points on different objects | Block Editor - Dimensional |  |
| `BDETECT` | DETECT | Identifies objects in the drawing that can be converted into blocks. | Block | N |
| `BEDIT` | BE | Opens the block definition in the Block Editor | Block | N |
| `BESETTINGS` | — | Manages Block Editor settings | Block Editor - Manage |  |
| `BEXTEND` | — | Extends to objects nested in blocks and external references | Express Tools |  |
| `BHATCH` | — | Fills an enclosed area or selected objects with a hatch pattern or fill | Uncategorized | H C |
| `BIND` | — | Binds xref names/definitions into the current drawing | Insert - Reference |  |
| `BL` | — | Bot Left | Uncategorized |  |
| `BLEND` | — | Creates a tangent or smooth spline between the endpoints of two open curves | Modify | C |
| `BLOCK` | ACADBLOCKDIALOG B BMAKE BMOD | Creates a block definition from selected objects | Block | H C |
| `BLOCKICON` | — | Generates preview images for blocks displayed in DesignCenter | Menu: Drawing &Utilities | S |
| `BLOCKREPLACE` | — | Replaces all inserts of one block with inserts of another | Express Tools |  |
| `BLOCKSPALETTE` | — | Opens or closes the Blocks palette | Menu: Palettes | N |
| `BLOCKSPALETTECLOSE` | — | Closes the Blocks palette | Uncategorized | S |
| `BLOCKTOXREF` | — | Converts a specified block and all of its inserts to an xref | Express Tools |  |
| `BMPOUT` | — | Saves selected objects to a file in device-independent bitmap format | Uncategorized |  |
| `BOUNDARY` | BO BPOLY | Creates a region or a polyline from an enclosed area | Draw | H C |
| `BOX` | — | Creates a 3D solid box | Modeling | S C |
| `BPARAMETER` | PARAM | Adds an alignment parameter to the block definition | Block Editor - Action Parameters |  |
| `BR` | — | Bot Rght | Uncategorized |  |
| `BREAK` | BR | Breaks the selected object between two points | Modify | S C |
| `BREAKATPOINT` | — | Breaks the selected object at a single point | Modify |  |
| `BREAKLINE` | — | Creates polylines and inserts break-line symbol | Express Tools |  |
| `BREPLACE` | — | Replaces an existing block with a specified block. | Block | H |
| `BSAVE` | BS | Save Block Definition | Block Editor - Open/Save |  |
| `BSAVEAS` | — | Saves a copy of the block definition under a new name | Block Editor - Open/Save |  |
| `BSEARCH` | BCONVERT | Identifies matching instances of an object to convert to blocks. | Block | H |
| `BTABLE` | — | Creates a Block Properties table and grip | Block Editor - Dimensional |  |
| `BTESTBLOCK` | — | Opens a window to test the block | Block Editor - Open/Save |  |
| `BTRIM` | — | Trims to objects nested in blocks and external references | Express Tools |  |
| `BURST` | — | Explodes block and converts attributes to text | Express Tools |  |
| `BVHIDE` | — | Makes objects invisible for the current visibility state or all visibility states | Uncategorized |  |
| `BVMODE` | — | Controls how objects that are made invisible for the current visibility state are displayed in the Block Editor | Uncategorized | C |
| `BVSHOW` | — | Makes objects visible for the current visibility state or all visibility states | Uncategorized |  |
| `BVSTATE` | BVS | Creates, sets, or deletes a visibility state in a dynamic block | Uncategorized |  |

## C

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-COLOR` | — | Sets the current color from the command line | Uncategorized | S C |
| `CA` | — | Camera | Uncategorized |  |
| `CAL` | — | Evaluates mathematical and geometric expressions | Uncategorized | S |
| `CAMERA` | CAM | Creates a camera object in model space | Render - Camera | S |
| `CAMERADISPLAY` | — | Shows or hides the camera objects in the drawing | Menu: Disp&lay | C |
| `CDORDER` | — | Arranges draw order of objects based on color | Express Tools |  |
| `CE` | — | Center | Uncategorized |  |
| `CEN` | — | Snaps to the center of an arc, circle, ellipse, or elliptical arc | Menu: &Object Snap Cursor Menu |  |
| `CENTER` | — | TABLET4_center | Uncategorized | C |
| `CENTERDISASSOCIATE` | — | Removes associativity of center marks or centerlines from objects they define. | Uncategorized |  |
| `CENTERLINE` | CL | Creates centerline geometry of a specified linetype in association with selected lines and polylines. | Annotate - Centerlines |  |
| `CENTERMARK` | CM | Creates an associative, cross-shaped mark at the center of a selected circle, arc, or polygonal arc. | Annotate - Centerlines |  |
| `CENTERREASSOCIATE` | — | Associates or reassociates a center mark or centerline object to selected objects. | Uncategorized |  |
| `CENTERRESET` | — | Resets the centerlines to the current value specified in the CENTEREXE system variable. | Uncategorized |  |
| `CETRANSPARENCY` | — | Sets the current transparency | Menu: F&ormat | C |
| `CFG` | — | Config | Uncategorized |  |
| `CHAMFER` | CHA | Bevels the edges of objects | Modify | S C |
| `CHAMFEREDGE` | — | Bevels the edges of solid objects | 3D Basics - Edit | C |
| `CHANGE` | -CH | Controls properties of existing objects | Uncategorized | S C |
| `CHECKSTANDARDS` | CHK | Checks the current drawing for standards violations | Manage - CAD Standards | N |
| `CHPROP` | — | Controls properties of existing objects | Uncategorized | S C |
| `CHSPACE` | — | Moves objects between model space and paper space | Modify |  |
| `CHURLS` | — | Modifies URL addresses | Express Tools |  |
| `CIRCLE` | C | Creates a circle (center + radius/diameter, 3P, 2P, TTR, DOR) | Draw | S C |
| `CIRCLERAD` | — | CopyRad: | Uncategorized | C |
| `CL` | — | Clip | Uncategorized |  |
| `CLASSICGROUP` | — | Displays group dialog to manage named groups | Groups | C |
| `CLASSICINSERT` | DDINSERT | Inserts a block or a drawing into the current drawing | Uncategorized | N |
| `CLASSICLAYER` | — | Opens the legacy Layer Properties Manager | Uncategorized |  |
| `CLASSICXREF` | — | Manages referenced drawing files in the current drawing | Uncategorized | C |
| `CLEANSCREENON` | — | Toggles clean screen mode on and off | Menu: &Tools | C |
| `CLIP` | — | Clip a block, externally referenced file, or viewport to a specified boundary | Insert - Reference |  |
| `CLIPIT` | — | Adds arc, circle, and polyline capability to XCLIP | Express Tools |  |
| `CLOSE` | — | Closes the current drawing | Menu: &File | S C |
| `CLOSEALL` | — | Closes all open drawings | Express Tools | C |
| `CLOSEALLOTHER` | — | Close All Other | Uncategorized | C |
| `COLOR` | COL COLOUR DDCOLOR | Sets the color for new objects | Menu: F&ormat | H C |
| `COMMANDLINE` | CLI | Displays or hides the Command Line window | Menu: &Tools |  |
| `COMMANDLINEHIDE` | — | Hides the Command Line window | Uncategorized |  |
| `COMMANDMACROS` | — | Open the Command Macros palette. | Uncategorized |  |
| `COMPARE` | — | Allows you to highlight the differences between two revisions of the same drawing or different drawings | Collaborate - DWG Compare |  |
| `COMPARECLOSE` | — | Closes the DWG Compare session | Uncategorized | S |
| `COMPAREEXPORT` | — | Exports DWG Compare results to a new drawing | Uncategorized | N |
| `COMPAREIMPORT` | — | Imports a drawing for DWG Compare | Uncategorized | N |
| `COMPARETOGGLEREFERENCE` | — | Toggles the display of the reference drawing in DWG Compare | Uncategorized | S |
| `CONE` | — | Creates a 3D solid cone | Modeling | S C |
| `CONFIG` | — | Config | Uncategorized |  |
| `CONSTRAINTBAR` | CBAR | Displays or hides geometric constraints for selected objects | Parametric - Geometric |  |
| `CONSTRAINTINFER` | — | Toggles Infer Constraints | Uncategorized | C |
| `CONSTRAINTNAMEFORMAT` | — | Display name and expression for dimensional constraints | Menu: Dimension Name Format | C |
| `CONSTRAINTSETTINGS` | CSETTINGS | Opens the Constraint Settings dialog to the Geometric tab. | Parametric - Geometric |  |
| `CONVERT` | — | Optimizes 2D polylines and hatches from Release 13 or earlier | Uncategorized | S C |
| `CONVTOMESH` | — | Converts 3D objects to mesh objects | Mesh |  |
| `CONVTONURBS` | — | Converts a surface, solid, or mesh to a NURBS surface | Surface - Control Vertices | C |
| `CONVTOSOLID` | — | Converts meshes and objects with thickness to faceted 3D solids | Solid Editing | C |
| `CONVTOSURFACE` | — | Converts meshes and objects with thickness to faceted surfaces | Solid Editing | C |
| `COORDS` | — | Toggle Coords | Uncategorized | C |
| `COPY` | CO CP | Copies objects a specified distance in a specified direction | Modify | S C |
| `COPYBASE` | — | Copies selected objects to the Clipboard along with a specified base point | Clipboard | S C |
| `COPYCLIP` | — | Copies selected objects to the Clipboard | Clipboard | S C |
| `COPYFROMTRACE` | — | Copies objects from a Trace into the current drawing | Uncategorized | S |
| `COPYHIST` | — | Copies command line history to the Clipboard | Uncategorized | S C |
| `COPYLINK` | — | Copies the current view to the Clipboard for linking to other OLE applications | Menu: &Edit | S C |
| `COPYM` | — | Copies objects multiple times with options to repeat, divide, measure, and array | Express Tools |  |
| `COPYTOLAYER` | — | Copies one or more objects to another layer | Layers |  |
| `COUNT` | — | count selected objects | Menu: Default Menu |  |
| `COUNTLIST` | — | Count palette | Uncategorized |  |
| `CP` | — | Cpolygon | Uncategorized |  |
| `CUI` | — | Manages customized user interface elements in the product | Manage - Customization |  |
| `CUIEXPORT` | — | Exports customized settings from the main CUI file to an enterprise or partial CUI file | Manage - Customization |  |
| `CUIIMPORT` | — | Imports customized settings from an enterprise or partial CUI file to the main CUI file | Manage - Customization |  |
| `CUILOAD` | — | Cuiload | Uncategorized |  |
| `CUIUNLOAD` | — | Unloads a CUIx file | Uncategorized |  |
| `CURVATURE` | — | Applies curvature analysis to a surface | Surface |  |
| `CUSTOMIZE` | — | Customizes tool palettes and tool palette groups | Manage - Customization |  |
| `CUTBASE` | — | Copies selected objects to the Clipboard along with a specified base point and removes them from the drawing | Clipboard | C |
| `CUTCLIP` | — | Copies selected objects to the Clipboard and removes them from the drawing | Clipboard | S C |
| `CVADD` | INSERTCONTROLPOINT | Adds control vertices to a NURBS surface or spline | Surface - Control Vertices | C |
| `CVHIDE` | POINTOFF | Hides the control vertices for NURBS surfaces or splines | Surface - Control Vertices | C |
| `CVPORT` | — | Turns on and off a preset level of transparency for 3D solids and surfaces | Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)Visual &Styles | C |
| `CVREBUILD` | REBUILD | Allows you to rebuild the control vertices of a NURBS surface or spline | Surface - Control Vertices | C |
| `CVREMOVE` | REMOVECONTROLPOINT | Removes control vertices from a NURBS surface or spline | Surface - Control Vertices | C |
| `CVSHOW` | POINTON | Displays the control vertices of a NURBS surface or spline | Surface - Control Vertices | C |
| `CYLINDER` | CYL | Creates a 3D solid cylinder | Modeling | S C |

## D

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-DIM` | — | Adds dimensions via command-line prompts | Annotate - Dimensions |  |
| `-DIMSTYLE` | — | Dimension style management from the command line | Uncategorized | S C |
| `DARRAY` | — | 3Darray | Uncategorized |  |
| `DATAEXTRACTION` | DX | Extracts drawing data and merges data from an external source to a data extraction table or external file | Annotate - Tables | N |
| `DATALINK` | DL | Displays the Data Link Manager | Annotate - Tables |  |
| `DATALINKUPDATE` | DLU | Updates linked data from an external data file to a table in the current drawing | Annotate - Tables |  |
| `DBLIST` | — | Lists database information for each object in the drawing | Uncategorized | S C |
| `DCDISPLAY` | — | Displays or hides dynamic dimensional constraints for selected objects | Parametric - Dimensional |  |
| `DCLINEAR` | — | Constrains the horizontal or vertical distance between points | Parametric - Dimensional |  |
| `DDEDIT` | — | Edits text and attribute definitions | Uncategorized | N |
| `DDPTYPE` | — | Specifies the display mode and size of point objects | Uncategorized | N |
| `DDVPOINT` | — | Sets the 3D viewing direction | Uncategorized | N |
| `DE` | — | Delta | Uncategorized |  |
| `DEFAULTLIGHTING` | — | Turns on and off default lighting in place of other lighting | Uncategorized | C |
| `DELAY` | — | Provides a timed pause within a script | Uncategorized | S C |
| `DELCONSTRAINT` | DELCON | Removes all constraints from the selected objects | Parametric - Manage |  |
| `DELETE` | — | Delete | Uncategorized |  |
| `DESKTOPANALYTICS` | — | Displays the Desktop Analytics dialog | Menu: &Help |  |
| `DETECT` | — | Smart Block detection, Tech Preview in 2025, renamed BDETECT in 2026 | Uncategorized | N |
| `DETECTCLOSE` | — | Closes the Smart Block detection panel | Uncategorized | S |
| `DETECTCONVERT` | — | Converts detected Smart Block candidates | Uncategorized | S |
| `DETECTPALETTE` | — | Opens the Detection palette. | Uncategorized |  |
| `DFACE` | — | 3Dface | Uncategorized |  |
| `DGNATTACH` | — | Inserts a reference to a DGN file as an underlay | Menu: &Insert |  |
| `DGNCLIP` | — | Clips the display of a selected DGN underlay to a specified boundary | DGN Underlay - Clipping |  |
| `DGNIMPORT` | — | Imports data from a DGN file into the current drawing as AutoCAD objects. | Insert - Import |  |
| `DGNLAYERS` | — | Controls the display of layers in a DGN underlay | Menu: DGN Underlay Menu |  |
| `DGNOSNAP` | — | Enable snapping to objects in a DGN underlay | Menu: DGN Underlay Menu | C |
| `DIM` | — | Creates multiple types of dimensions within a single command session. | Annotation | S C |
| `DIMALIGNED` | DAL DIMALI | Creates an aligned linear dimension | Annotation | S C |
| `DIMANGULAR` | DAN DIMANG | Creates an angular dimension | Annotation | S C |
| `DIMARC` | DAR | Creates an arc length dimension | Annotation | C |
| `DIMBASELINE` | DBA DIMBASE | Continues a linear, angular, or ordinate dimension from the baseline of the previous or selected dimension | Annotate - Dimensions | S C |
| `DIMBREAK` | — | Breaks or restores dimension and extension lines where they cross other objects | Annotate - Dimensions | C |
| `DIMCENTER` | DCE | Creates the center mark or the centerlines of circles and arcs | Menu: Dime&nsion | S C |
| `DIMCONSTRAINT` | DCON | Constrains the angle between line or polyline segments, the angle swept out by an arc or a polyline arc segment, or the angle between three points on objects | Parametric - Dimensional |  |
| `DIMCONTINUE` | DCO DIMCONT | Creates a dimension that starts from an extension line of a previously created dimension | Annotate - Dimensions | S C |
| `DIMDIAMETER` | DDI DIMDIA | Creates a diameter dimension for a circle or an arc | Annotation | S C |
| `DIMDISASSOCIATE` | DDA | Removes associativity from selected dimensions | Uncategorized | C |
| `DIMEDIT` | DED DIMED | Makes the extension lines of linear dimensions oblique | Annotate - Dimensions | S C |
| `DIMEX` | — | Saves dimension styles to a file | Express Tools |  |
| `DIMIM` | — | Imports dimension styles saved to a file using DIMEX | Express Tools |  |
| `DIMINSPECT` | — | Adds or removes inspection information for a selected dimension | Annotate - Dimensions | C |
| `DIMJOGGED` | DJO JOG | Creates jogged dimensions for circles and arcs | Annotation | C |
| `DIMJOGLINE` | DJL | Adds or removes a jog line on a linear or aligned dimension | Annotate - Dimensions | C |
| `DIMLINEAR` | DIMHORIZONTAL DIMLIN DIMROTATED DIMVERTICAL DLI | Creates a linear dimension | Annotation | S C |
| `DIMORDINATE` | DIMORD DOR | Creates ordinate dimensions | Annotation | S C |
| `DIMOVERRIDE` | DIMOVER DOV | Controls overrides of system variables used in selected dimensions | Annotate - Dimensions | S C |
| `DIMRADIUS` | DIMRAD DRA | Creates a radius dimension for a circle or an arc | Annotation | S C |
| `DIMREASSOC` | — | Re-associates dimensions | Express Tools |  |
| `DIMREASSOCIATE` | DRE | Associates or reassociates selected dimensions to objects or points on objects | Annotate - Dimensions | C |
| `DIMREGEN` | — | Regenerates associative dimension geometry | Annotate - Dimensions |  |
| `DIMSPACE` | — | Adjusts the spacing between linear dimensions or angular dimensions | Annotate - Dimensions | C |
| `DIMSTYLE` | D DDIM DIMSTY DST | Creates and modifies dimension styles | Annotation | H C |
| `DIMTEDIT` | DIMTED | Moves and rotates dimension text and relocates the dimension line | Annotate - Dimensions | S C |
| `DIST` | DI | Measures the distance and angle between two points | Uncategorized | S C |
| `DISTANTLIGHT` | — | Creates a distant light | Render - Lights |  |
| `DIVIDE` | DIV | Creates evenly spaced point objects or blocks along the length or perimeter of an object | Draw | S C |
| `DMESH` | — | 3Dmesh: | Uncategorized |  |
| `DONUT` | DO DOUGHNUT | Creates a filled circle or a wide ring | Draw | S C |
| `DORBIT` | — | 3dorbit | Uncategorized |  |
| `DPOLY` | — | 3Dpoly | Uncategorized |  |
| `DRAGMODE` | — | Controls how AutoCAD displays dragged objects | Uncategorized | S C |
| `DRAWINGRECOVERY` | DRM | Displays a list of drawing files that can be recovered after a program or system failure | Menu: Drawing &Utilities |  |
| `DRAWORDER` | DR | Forces selected objects to be displayed in front of specified reference objects | Modify | S |
| `DSETTINGS` | DDRMODES DS SE | Sets grid and snap, polar tracking, and object snap modes | Menu: &Tools | N |
| `DSIN` | — | 3DSin | Uncategorized |  |
| `DTEXT` | — | Dtext | Uncategorized | C |
| `DVIEW` | DV | Toggles the front clipping plane on or off in the 3D Orbit Adjust Clipping Planes window | Uncategorized | S C |
| `DWFATTACH` | — | Inserts a reference to a DWF or DWFx file as an underlay | Menu: &Insert |  |
| `DWFCLIP` | — | Clips the display of a selected DWF or DWFx underlay to a specified boundary | DWF Underlay - Clipping |  |
| `DWFLAYERS` | — | Controls the display of layers in a DWF underlay | Menu: DWF Underlay Menu |  |
| `DWFOSNAP` | — | Enable snapping to objects in DWF underlay | Menu: DWF Underlay Menu | C |
| `DWGCOMPARE` | — | Compares two drawings and marks differences | Collaborate |  |
| `DWGCONVERT` | — | Converts drawing format version for selected drawing files | Menu: &File |  |
| `DWGPROPS` | — | Sets and displays the file properties of the current drawing | Menu: &File | N |
| `DXBIN` | — | Imports an AutoCAD DXB (drawing interchange binary) file | Menu: &Insert | C |
| `DXFOUT` | — | Saves a copy of the current drawing under a new file name | Uncategorized | C |
| `DY` | — | Dynamic | Uncategorized |  |
| `DYNMODE` | — | Holding down the assigned Temporary Override shortcut will temporarily suppress Dynamic Input (i.e. DYNMODE=0).  For example, if the DYNMODE sysvar is set to 1, then i… | Uncategorized | C |

## E

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `EATTEDIT` | — | Edits attributes in a block reference | Block |  |
| `EDGE` | — | Changes the visibility of 3D face edges | 3D Basics - Create | S |
| `EDGESURF` | — | Creates a mesh between four contiguous edges or curves | 3D Basics - Create | S C |
| `EDITPRIMARY` | — | Edits the primary block definition | Uncategorized |  |
| `EDITTABLECELL` | — | Merges all cells in a table | Table Cells - Merge |  |
| `EDITTIME` | — | Tracks total active editing time in drawing | Express Tools |  |
| `ELEV` | — | Sets elevation and extrusion thickness of new objects | Uncategorized | S C |
| `ELLIPSE` | EL | Creates an ellipse or elliptical arc (axis endpoints, Center, Rotation, Arc, included angle) | Draw | S C |
| `ENDP` | — | Snaps to the closest endpoint of an object | Menu: &Object Snap Cursor Menu |  |
| `ENDPOINT` | — | TABLET4_endpoint | Uncategorized |  |
| `ERASE` | DELETE E | Removes objects from a drawing | Modify | S C |
| `ERECEIVE` | — | Receives eTransmit packages | Uncategorized | N |
| `ETRANSMIT` | — | Creates a transmittal set of a drawing and related files | Menu: &File | N |
| `EXIT` | — | Cancels grip edit mode and returns to the command line | Menu: &Grips Cursor Menu | C |
| `EXOFFSET` | — | Enhances OFFSET | Express Tools |  |
| `EXPLAN` | — | Enhances PLAN | Express Tools |  |
| `EXPLODE` | X | Breaks a compound object into its component objects | Modify | S C |
| `EXPORT` | EXP | Saves the objects in a drawing to a different file format | Menu: &File | C |
| `EXPORTDWF` | EDWF | Export to DWF | Uncategorized | C |
| `EXPORTDWFX` | EDWFX | Export to DWFx | Uncategorized | C |
| `EXPORTLAYOUT` | — | Creates a visual representation of the current layout in the model space of a new drawing | Menu: &File |  |
| `EXPORTPDF` | EPDF | Export to PDF | Uncategorized | C |
| `EXPORTSETTINGS` | — | Opens the drawing in a preview window | Output - Export to DWF/PDF 2D | C |
| `EXPRESSTOOLS` | — | Activates Express Tools if currently unavailable | Uncategorized | S |
| `EXT` | — | Snaps to the phantom extension of an arc or line | Menu: &Object Snap Cursor Menu |  |
| `EXTEND` | EX | Extends objects to meet the edges of other objects | Modify | S C |
| `EXTENSION` | — | TABLET4_extension | Uncategorized |  |
| `EXTERNALREFERENCES` | ER | Opens or closes the External References palette | Insert - Reference | N |
| `EXTRUDE` | EXT | Creates a 3D solid or surface by extruding a 2D or 3D curve | Modeling | S C |

## F

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-FIND` | — | Finds and replaces text across a drawing from the command line, no dialog | Uncategorized | S |
| `FIELD` | — | Inserts a string of text that can be updated automatically as the field value changes | Insert - Data |  |
| `FILL` | — | Controls the filling of objects such as hatches, 2D solids, and wide polylines | Uncategorized | S C |
| `FILLET` | F | Rounds and fillets the edges of objects | Modify | S C |
| `FILLETEDGE` | — | Rounds and fillets the edges of solid objects | 3D Basics - Edit | C |
| `FILTER` | FI | Creates a list of requirements that an object must meet to be included in a selection set | Uncategorized | N |
| `FIND` | — | Finds, replaces, selects, or zooms to specified text | Menu: &Edit | H |
| `FINDINCLUDE` | — | Includes objects in the Find/Replace scope | Uncategorized | S |
| `FINDMATCH` | — | Finds objects matching the current Find criteria | Uncategorized | S |
| `FIRST` | — | Sel, 1st | Uncategorized |  |
| `FIT` | — | Fit | Uncategorized |  |
| `FLATSHOT` | FSHOT | Creates a 2D representation of all 3D objects based on the current view | Section | N |
| `FLATTEN` | — | Converts 3D geometry to 2D | Express Tools |  |
| `FRAME` | — | Determines the display status of all frames including Image frames, XClip frames and Underlay frames | Uncategorized | C |
| `FROM` | — | Locates a point offset from a reference point within a command | Menu: &Object Snap Cursor Menu |  |
| `FS` | — | Selects objects that touch a specified object | Express Tools |  |

## G

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-GROUP` | -G | Creates or edits groups from the command line | Uncategorized | S C |
| `GCE` | — | Snaps to the geometric center point of polyline, 2d polyline and 2d spline | Menu: &Object Snap Cursor Menu |  |
| `GEOGRAPHICLOCATION` | GEO NORTH NORTHDIR | Assigns geographic location using Esri maps from Esri online map service | Geolocation - Location |  |
| `GEOMAP` | — | Selects the map type | Uncategorized |  |
| `GEOMAPIMAGE` | — | Creates an image object from the background map based on the extents of the current viewport | Uncategorized |  |
| `GEOMAPIMAGEUPDATE` | — | Updates image with latest map imagery and optimizes resolution | Geolocation GeoMap - Update |  |
| `GEOMARKLATLONG` | — | Places a position marker for a location defined by latitude and longitude coordinates | Geolocation - Tools |  |
| `GEOMARKME` | — | Places a position marker corresponding to your current location | Geolocation - Tools |  |
| `GEOMARKPOINT` | — | Places a position marker at a specified point | Geolocation - Tools |  |
| `GEOMARKPOSITION` | — | Places a position marker in the current drawing. | Uncategorized |  |
| `GEOMCONSTRAINT` | GCON | Constrains two lines or polyline segments to maintain equal lengths, or arcs and circles to maintain equal radius values | Parametric - Geometric |  |
| `GEOREMOVE` | — | Removes all geographic location information from a drawing file | Geolocation - Location |  |
| `GEOREORIENTMARKER` | — | Changes the location and north direction property of the geographic marker, which identifies the latitude and longitude coordinates | Geolocation - Location |  |
| `GEOREPOSITION` | — | Repositions the geographic location marker | Geolocation |  |
| `GETSEL` | — | Selects specific types of objects | Express Tools |  |
| `GOTOSTART` | — | CTRL+HOME | Uncategorized |  |
| `GRADIENT` | GD | Fills an enclosed area or selected objects with a gradient fill | Draw | C |
| `GRID` | — | Displays a dot grid in the current viewport | Uncategorized | S C |
| `GRIP` | — | TABLET4$M=$(if,$(eq,$(substr,$(getvar,cmdnames),1,4),GRIP),_copy,^C^C_copy) | Uncategorized |  |
| `GRIP_` | — | Grips Menu | Uncategorized |  |
| `GROUP` | G | Creates a group of objects | Groups | H C |
| `GROUPDISPLAYMODE` | — | Turns group bounding box on and off | Uncategorized | C |
| `GROUPEDIT` | — | Adds or removes objects from a group | Groups | C |

## H

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-HATCH` | -H | Applies hatching from the command line | Uncategorized | S C |
| `-HATCHEDIT` | — | Edits an existing hatch object (command line) | Modify |  |
| `HATCH` | BH H | Fills an enclosed area or selected objects with a hatch pattern or fill | Draw | H C |
| `HATCHEDIT` | HE | Modifies an existing hatch object | Modify | N C |
| `HATCHGENERATEBOUNDARY` | — | Generate Boundary | Menu: Hatch Object Menu | C |
| `HATCHSETBOUNDARY` | — | Set Boundary | Menu: Hatch Object Menu | C |
| `HATCHSETORIGIN` | — | Set Origin | Menu: Hatch Object Menu | C |
| `HATCHTOBACK` | HB | Forces all hatches to be displayed behind all other objects | Modify |  |
| `HELIX` | — | Creates a 2D spiral or 3D spring | Draw | S C |
| `HELP` | — | Opens the Help window | Menu: &Help | N C |
| `HIDE` | HI | Regenerates a 3D model with hidden lines suppressed | View - Visual Styles | S C |
| `HIDEOBJECTS` | — | Temporarily hides selected objects for the current drawing session. | Menu: &Isolate |  |
| `HYPERLINK` | — | Attaches a hyperlink to an object or modifies an existing hyperlink | Insert - Data | N |
| `HYPERLINKBACK` | — | Navigates to the previous hyperlinked document | Uncategorized |  |
| `HYPERLINKFWD` | — | Navigates to the next hyperlinked document | Uncategorized |  |
| `HYPERLINKOPTIONS` | — | Controls visibility of the hyperlink cursor and tooltips | Uncategorized | N |
| `HYPERLINKSTOP` | — | Cancels the current navigation selection | Uncategorized |  |

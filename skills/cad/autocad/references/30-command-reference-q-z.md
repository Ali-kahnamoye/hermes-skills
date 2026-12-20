# Command reference Q–Z + digits/symbols (part 3/3)

Flags: **S** = script/command-line friendly (74mph rating YES) · **H** = needs hyphen variant for scripts
(e.g. -HATCH) · **N** = dialog/interactive only · **C** = exists in AutoCAD 2026 core console (accoreconsole,
verified via getcname) · **E** = Express Tools.  Categories are the AutoCAD 2026 ribbon panel / menu the command
lives in (from the installed CUIX).  Descriptions are Autodesk's own CUI help strings, completed with 74mph's
2026 command list.  Full data: `data/commands.tsv`.

## #

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `3DALIGN` | 3AL | Aligns objects with other objects in 2D and 3D | 3D Basics - Modify |  |
| `3DARRAY` | 3A | Creates a 3D matrix of objects in a rectangular or polar arrangement | 3D Basics - Modify |  |
| `3DCLIP` | — | Starts 3DORBIT and opens the Adjust Clipping Planes window | Uncategorized | C |
| `3DCONFIG` | — | Sets options that affect 3D display performance | Uncategorized |  |
| `3DCORBIT` | — | Rotates the view in 3D space with continuous motion | View - Navigate 2D | C |
| `3DDISTANCE` | — | Starts the 3DORBIT command and makes objects appear closer or farther away | Menu: &Camera | C |
| `3DDWF` | — | Launches 3D DWF Publish Interface | Output - Export to DWF/PDF 3D | C |
| `3DEDITBAR` | — | Adds and edits control vertices on a NURBS surface or spline | Surface - Control Vertices | C |
| `3DFACE` | 3F | Creates a three-sided or four-sided surface in 3D space | Menu: &Meshes | C |
| `3DFLY` | — | Changes the 3D view in a drawing interactively to create the appearance of flying around the model | Render - Animations | C |
| `3DFORBIT` | — | Rotates the view in 3D space without constraining roll | View - Navigate 2D | C |
| `3DMESH` | — | Creates a free-form polygon mesh | Uncategorized | C |
| `3DMOVE` | 3M | In a 3D view, displays the 3D Move gizmo to aid in moving 3D objects a specified distance in a specified direction | Modify | C |
| `3DORBIT` | 3DO ORBIT | Rotates the view in 3D space, but constrained to horizontal and vertical orbit only | View - Navigate 2D | C |
| `3DORBITTRANSPARENT` | — | Transparent Orbit | Uncategorized | C |
| `3DOSNAP` | — | Sets running 3D object snap modes | Menu: &3D Osnap | C |
| `3DPAN` | — | Starts the 3DORBIT command and enables you to drag the view horizontally and vertically | Uncategorized | C |
| `3DPOLY` | 3P | Creates a 3D polyline | Draw | C |
| `3DPRINT` | 3DP 3DPLOT RAPIDPROTOTYPE | Sends solid objects and watertight meshes to Autodesk Print Studio (available only for 64-bit systems). | Output - 3D Print |  |
| `3DPRINTSERVICE` | — | Sends solid objects and watertight meshes to a 3D print service | Output - 3D Print |  |
| `3DROTATE` | 3R | In a 3D view, displays the 3D Rotate gizmo to aid in revolving 3D objects around a base point | Modify | C |
| `3DSCALE` | 3S | In a 3D view, displays the 3D Scale gizmo to aid in scaling 3D objects | Modify | C |
| `3DSIN` | — | Imports an Autodesk 3ds MAX (3DS) file | Menu: &Insert |  |
| `3DSWIVEL` | — | Starts the 3DSWIVEL command and simulates the effect of turning the camera | Coordination Model - Display | C |
| `3DSWIVELTRANSPARENT` | — | Transparent Swivel | Uncategorized | C |
| `3DWALK` | 3DNAVIGATE 3DW | Changes the 3D view in a drawing interactively to create the appearance of walking through the model | Coordination Model - Display | C |
| `3DWALKTRANSPARENT` | — | Transparent Walk | Uncategorized |  |
| `3DZOOM` | — | Starts the 3DORBIT command and allows you to zoom in and out on the view | Uncategorized | C |

## Q

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `QCCLOSE` | — | Closes the QuickCalc calculator | Uncategorized |  |
| `QDIM` | — | Quickly creates a series of dimensions from selected objects | Annotate - Dimensions | S C |
| `QLATTACH` | — | Associates a leader to an annotation object | Express Tools |  |
| `QLATTACHSET` | — | Associates selected leaders with a likely annotation | Express Tools |  |
| `QLDETACHSET` | — | Disassociates selected leaders from an annotation | Express Tools |  |
| `QLEADER` | LE | Creates a leader and annotation: | Uncategorized | S C |
| `QNEW` | — | Creates a blank drawing file | Uncategorized | C |
| `QQUIT` | — | Closes all drawings and exits | Express Tools |  |
| `QSAVE` | — | Saves the current drawing | Menu: &File | S C |
| `QSELECT` | — | Creates a selection set based on filtering criteria | Utilities | N |
| `QTEXT` | — | Controls the display and plotting of text and attribute objects | Uncategorized | S C |
| `QUA` | — | Snaps to a quadrant point of an arc, circle, ellipse, or elliptical arc | Menu: &Object Snap Cursor Menu |  |
| `QUADRANT` | — | TABLET4_quadrant | Uncategorized |  |
| `QUICKCALC` | QC | Displays or hides the QuickCalc calculator | Menu: Command Menu |  |
| `QUICKCUI` | QCUI | Manages customized user interface elements in the product | Uncategorized |  |
| `QUICKPROPERTIES` | QP | Toggles Quick Properties | Menu: Edit Menu |  |
| `QUIT` | EXIT | Quit the application; prompts to save documents | Menu: &File | S C |
| `QVDRAWING` | QVD | Launches quick view drawings | Uncategorized |  |
| `QVDRAWINGCLOSE` | QVDC | Close quick view drawings | Uncategorized |  |
| `QVLAYOUT` | QVL | Launches quick view layouts | Uncategorized |  |
| `QVLAYOUTCLOSE` | QVLC | Close quick view layouts | Uncategorized |  |
| `Q_EXPORTSETTINGS` | — | Displays the Export to DWF Palette | Output - Export to DWF/PDF 2D |  |

## R

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-RENAME` | -REN | Renames any named object from the command line | Uncategorized | S C |
| `R14PENWIZARD` | — | Creates a color-dependent plot style table | Menu: Wi&zards |  |
| `RAY` | — | Creates a line that starts at a point and continues to infinity | Draw | S C |
| `RE` | — | REdispla | Uncategorized |  |
| `RECOVER` | — | Repairs and then opens a damaged drawing file | Menu: Drawing &Utilities | N C |
| `RECOVERALL` | — | Repairs a damaged drawing file along with all attached xrefs | Menu: Drawing &Utilities |  |
| `RECTANG` | REC RECTANGLE | Creates a rectangular polyline | Draw | S |
| `REDEFINE` | — | Restores AutoCAD internal commands overridden by UNDEFINE | Uncategorized | S C |
| `REDIR` | — | Redefines the paths in external references, images, shapes, and fonts | Express Tools |  |
| `REDO` | — | Reverses the effects of the previous UNDO or U command | Uncategorized | S C |
| `REDRAW` | R | Refreshes the display in the current viewport | Uncategorized | S C |
| `REDRAWALL` | RA | Refreshes the display of all viewports | Menu: &View | S C |
| `REFCLOSE` | — | Discards REFEDIT working set changes | Reference Edit - Edit Reference | S |
| `REFEDIT` | — | Edits a block or an external reference directly within the current drawing | Insert - Reference | N |
| `REFERENCE` | — | Sets the reference point | Menu: &Grips Cursor Menu |  |
| `REFSET` | — | Transfers objects from the host drawing to the REFEDIT working set | Reference Edit - Edit Reference | S |
| `REGEN` | RE | Regenerates the entire drawing from the drawing database | Menu: &View | S C |
| `REGENALL` | REA | Regenerates the drawing and refreshes all viewports | Menu: &View | S C |
| `REGENAUTO` | — | Controls automatic regeneration of a drawing | Uncategorized | S C |
| `REGION` | REG | Converts an object that encloses an area into a region object | Draw | S C |
| `REINIT` | — | Reinitializes the digitizer, port, and program parameters file | Uncategorized | N |
| `RENAME` | REN | Changes the names assigned to items such as layers and dimension styles | Menu: F&ormat | H C |
| `RENDER` | RR | Creates a photorealistic or realistically shaded image | Uncategorized | N |
| `RENDERCROP` | RC | Renders a specified rectangular area, called a crop window, within a viewport | Uncategorized |  |
| `RENDERENVIRONMENT` | FOG | Launches the Render Environment and Exposure palette where lighting and background, dark/bright and cool/warm tones  are applied to the scene. | Uncategorized |  |
| `RENDEREXPOSURE` | — | Launches the Render Environment and Exposure palette where lighting and background, dark/bright and cool/warm tones  are applied to the scene. | Render - Render |  |
| `RENDERONLINE` | — | Uploads the current drawing and renders its 3D views with Autodesk Online Rendering Service. | Render - Render |  |
| `RENDERPRESETS` | RFILEOPT RP | Displays or hides the Render Preset Manager palette for access to the rendering settings | Uncategorized |  |
| `RENDERWIN` | — | Displays the most recent render in the Render window | Render |  |
| `RENDERWINDOW` | RENDSCR RW | Displays the Render window without starting a rendering operation | Render - Render |  |
| `REPURLS` | — | Replaces URL addresses with others | Express Tools |  |
| `RESETBLOCK` | — | Resets block references to match the original definition: | Menu: Attribute Block Object Menu |  |
| `RESUME` | — | Continues an interrupted script | Uncategorized | S C |
| `REVCLOUD` | — | Creates a revision cloud drawing a freeform polyline. | Draw | S |
| `REVERSE` | — | Reverses the direction of line, polyline, spline and helix objects | Modify | C |
| `REVERT` | — | Closes the current drawing and re-opens the original version | Express Tools |  |
| `REVOLVE` | REV | Creates a 3D solid or surface by sweeping a 2D or 3D curve around an axis | Modeling | S C |
| `REVSURF` | — | Creates a mesh by revolving a profile about an axis | Mesh Modeling - Primitives | S C |
| `RIBBON` | — | Shows or hides the ribbon | Menu: Palettes | S |
| `RIBBONCLOSE` | — | Closes the ribbon window | Uncategorized | S |
| `RO` | — | Rotate | Uncategorized |  |
| `ROTATE` | RO | Rotates objects around a base point | Modify | S C |
| `ROTATE3D` | — | Moves objects about a three-dimensional axis | Uncategorized | S |
| `RPREF` | RPR | Displays or hides the Render Preset Manager palette for access to the rendering settings | Render - Render | N |
| `RSCRIPT` | — | Creates a script that repeats continuously | Uncategorized | S C |
| `RTEXT` | — | Inserts or edits a remote text object | Express Tools |  |
| `RTUCS` | — | Changes the UCS in real time | Express Tools |  |
| `RULESURF` | — | Creates a mesh that represents the surface between two lines or curves | 3D Basics - Create | S C |
| `R_EXTRUDE` | — | Extrude: | Uncategorized |  |
| `R_REVOLVE` | — | Revolve: | Uncategorized |  |
| `R_SPLINE` | — | Spline: | Uncategorized |  |
| `R_SPLINEDIT` | — | Add Control Vertex | Menu: &Spline |  |
| `R_UCS` | — | Face UCS | Menu: UCS |  |

## S

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-SCALELISTEDIT` | — | Edits the annotation scale list (command line) | Annotate - Annotation Scaling |  |
| `-STYLE` | — | Creates or modifies text styles from the command line | Uncategorized | S C |
| `SAVE` | SAVEURL | Saves the current drawing | Uncategorized | S C |
| `SAVEALL` | — | Saves all open drawings | Express Tools |  |
| `SAVEAS` | DXFOUT | Saves a copy of the current drawing under a new file name | Menu: &File | C |
| `SAVETOWEBMOBILE` | — | Save the current drawing to AutoCAD Web and Mobile. | Web and Mobile |  |
| `SC` | — | Scale | Uncategorized |  |
| `SCALE` | SC | Enlarges or reduces selected objects, keeping the proportions of the object the same after scaling | Modify | S C |
| `SCALELISTEDIT` | — | Controls the list of scales available for layout viewports, page layouts, and plotting | Annotate - Annotation Scaling |  |
| `SCALETEXT` | — | Enlarges or reduces selected text objects without changing their locations | Annotate - Text |  |
| `SCRIPT` | SCR | Executes a sequence of commands from a script file | Manage - Applications | C |
| `SECTION` | SEC | Uses the intersection of a plane and solids to create a region | Uncategorized | S C |
| `SECTIONPLANE` | SPLANE | Creates a section object by specifying points or clicking on a solid face or point cloud segment. | Section | S |
| `SECTIONPLANEJOG` | JOGSECTION | Adds a jog to the section object | Section |  |
| `SECTIONPLANESETTINGS` | — | Set display options for the selected section plane. | Section |  |
| `SECTIONPLANETOBLOCK` | GENERATESECTION | Opens the Generate Section/Elevation dialog box | Section |  |
| `SECTIONSPINNERS` | — | Sets the distance increment for section offset and slice thickness spinner controls in the ribbon | Section - Adjust Slice |  |
| `SELECT` | — | Places selected objects in the Previous selection set | Uncategorized | S C |
| `SELECTIONCYCLING` | — | Toggles Selection Cycling | Uncategorized | C |
| `SELECTSIMILAR` | — | Selects all objects similar to the object(s) selected based on the Similar settings. | Menu: Edit Menu | S |
| `SENDMAIL` | — | Sends the current drawing file as an email attachment or FAX | Menu: &File |  |
| `SETBYLAYER` | — | Changes the property overrides of selected objects to ByLayer | Modify | S |
| `SETVAR` | SET | Lists or changes the values of system variables | Menu: In&quiry | S C |
| `SH` | — | Shapes | Uncategorized | C |
| `SHADE` | — | TABLET2^C^C_shade | Uncategorized | C |
| `SHADEDIF` | — | Shadedif | Uncategorized | C |
| `SHADEMODE` | SHA SHADE | Set viewport to Gouraud shaded, edges on | Uncategorized | S C |
| `SHADOWDRAG` | — | Shadow Drag | Uncategorized |  |
| `SHAPE` | — | Inserts a shape | Uncategorized | S C |
| `SHARE` | — | Shares a link to the current version of the drawing including its external references. | Share |  |
| `SHAREDVIEWS` | — | Open the Shared Views palette. | Uncategorized |  |
| `SHAREVIEW` | — | Upload design views to a secure cloud location for viewing and sharing from your browser. | Uncategorized |  |
| `SHEETSET` | SSM | Opens the Sheet Set Manager | Menu: Palettes |  |
| `SHELL` | — | Accesses operating system commands | Uncategorized | S C |
| `SHOWRENDERGALLERY` | — | Opens your online gallery of completed and in-progress renderings in a browser. | Render - Render |  |
| `SHOWURLS` | — | Shows the location of embedded URL addresses | Express Tools |  |
| `SHP2BLK` | — | Converts from a shape definition to a block definition | Express Tools |  |
| `SI` | — | Single | Uncategorized |  |
| `SKETCH` | — | Draws a freehand spline | Surface - Curves | S C |
| `SKYSTATUS` | — | Turns off a visual representation and the lighting effects of the sky in the current viewport | Uncategorized | C |
| `SLICE` | SL | Creates new 3D solids and surfaces by slicing, or dividing, existing objects | Solid Editing | S C |
| `SMOOTHMESHCONVERT` | — | Converts mesh objects to smooth or faceted mesh forms | Mesh |  |
| `SMOOTHMESHCREASELEV` | — | Sets the default crease level | Uncategorized |  |
| `SNAP` | SN | Restricts cursor movement to specified intervals | Uncategorized | S C |
| `SNAPMODE` | — | Toggle Snap Mode | Uncategorized | C |
| `SOLDRAW` | — | Generates profiles and sections in layout viewports created with SOLVIEW | Modeling | S |
| `SOLID` | SO | Creates solid-filled triangles and quadrilaterals | Uncategorized | S C |
| `SOLIDEDIT` | — | Separates a 3D solid object with several non-continuous volumes into independent 3D solids | Solid Editing | S C |
| `SOLIDHIST` | — | Toggles solid history | Uncategorized | C |
| `SOLPROF` | — | Creates 2D profile images of 3D solids for display in a layout viewport | Modeling | S |
| `SOLVIEW` | — | Creates orthographic views, layers, and layout viewports automatically for 3D solids | Modeling | S |
| `SPACETRANS` | — | Converts distances or heights between model space and paper space | Menu: Default Menu |  |
| `SPELL` | SP | Checks for spelling errors in all or part of a drawing | Annotate - Text | N |
| `SPHERE` | — | Creates a 3D solid sphere | Modeling | S C |
| `SPLFRAME` | — | Splframe | Uncategorized | C |
| `SPLINE` | SPL | Creates a smooth curve that passes through or near specified points | Draw | S C |
| `SPLINEDIT` | SPE | Edits a spline or spline-fit polyline | Modify | S C |
| `SPLINETYPE` | — | Cubic Fit Pline | Uncategorized | C |
| `SPOTLIGHT` | — | Creates a spotlight that emits a directional cone of light | Render - Lights |  |
| `ST` | — | Stretch | Uncategorized |  |
| `STANDARDS` | STA | Manages the association of standards files with drawings | Manage - CAD Standards |  |
| `STATUS` | — | Displays drawing statistics, modes, and extents | Menu: In&quiry | S C |
| `STLOUT` | — | Stores a solid in an ASCII or binary file | Uncategorized | C |
| `STRETCH` | S | Stretches objects crossed by a selection window or polygon | Modify | S C |
| `STYLE` | DDSTYLE ST | Creates, modifies, or specifies text styles | Annotation | H C |
| `STYLESMANAGER` | — | Opens a file folder, where you can add or edit a plot style table | Menu: &File | N |
| `STYSHWIZ` | — | Creates a plot style table | Menu: Wi&zards |  |
| `SUBTRACT` | SU | Combines selected 3D solids or 2D regions by subtraction | Solid Editing | S C |
| `SUNPROPERTIES` | — | Displays the Sun Properties window | Render - Sun & Location |  |
| `SUNSTATUS` | — | Turns on and off the lighting effects of the sun in the current viewport | Uncategorized | C |
| `SUNSTUDY` | — | Opens the Sun Study dialog (lighting analysis) | Render |  |
| `SUPERHATCH` | — | Uses images, blocks, external references, or wipeouts as hatch patterns | Express Tools |  |
| `SURFACEANALYSIS` | — | Displays surface analysis options (zebra, curvature, draft) | Surface |  |
| `SURFACEASSOCIATIVITY` | — | Turns associativity on when creating new surfaces | Uncategorized | C |
| `SURFACEAUTOTRIM` | — | Sets whether surfaces are automatically trimmed when you project geometry | Uncategorized | C |
| `SURFACEMODELINGMODE` | — | Sets if you create a procedural surface or a NURBS surface | Uncategorized | C |
| `SURFBLEND` | BLENDSRF | Creates a continuous blend surface between two existing surfaces | 3D Basics - Create | C |
| `SURFEXTEND` | EXTENDSRF | Lengthens a surface to meet another object | 3D Basics - Edit | C |
| `SURFEXTRACTCURVE` | — | Creates an isoline curve from a surface, solid, or the face of a solid object in the U or V direction | Surface - Curves | C |
| `SURFFILLET` | FILLETSRF | Creates a new, rounded surface in the space between existing surfaces | 3D Basics - Edit | C |
| `SURFNETWORK` | NETWORKSRF | Creates a 3D surface in the space between several curves in the U and V directions | 3D Basics - Create | C |
| `SURFOFFSET` | OFFSETSRF | Creates a parallel surface a specified distance from the original surface | 3D Basics - Create | C |
| `SURFPATCH` | PATCH | Creates a new surface or cap to close an open edge of an existing surface | 3D Basics - Create | C |
| `SURFREBUILD` | — | Rebuilds a NURBS surface to simplify its control vertices | Surface |  |
| `SURFSCULPT` | CREATESOLID | Trims and unions surfaces that bound a region to create a watertight solid | 3D Basics - Create | C |
| `SURFTAB1` | — | Surftb1: | Uncategorized | C |
| `SURFTAB2` | — | Surftb2: | Uncategorized | C |
| `SURFTRIM` | — | Trims portions of a surface where it meets another surface or type of geometry | 3D Basics - Edit | C |
| `SURFTYPE` | — | Bezier Fit Mesh | Uncategorized | C |
| `SURFU` | — | Opens or closes the External References palette | Uncategorized | C |
| `SURFUNTRIM` | — | Replaces surface areas removed by the SURFTRIM command | 3D Basics - Edit | C |
| `SURFV` | — | Set surface control variable: SURFV | Uncategorized | C |
| `SWEEP` | — | Creates a 3D solid or surface by sweeping a 2D or 3D curve along a path | Modeling | S C |
| `SYSVARMONITOR` | — | Starts SysvarMonitor command | Uncategorized | C |
| `SYSVDLG` | — | Launches an editor for system variables | Express Tools |  |
| `SYSWINDOWS` | — | Arranges windows and icons in horizontal, non-overlapping tiles | View - Interface | S |

## T

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-TABLE` | — | Creates a table object via command-line prompts | Annotate - Tables |  |
| `-TEXT` | — | Creates single-line text via command-line prompts | Annotate - Text |  |
| `-TOOLBAR` | — | Shows, hides and positions toolbars (command line) | Customization |  |
| `TA` | — | Target | Uncategorized |  |
| `TABLE` | TB | Creates an empty table object | Annotation |  |
| `TABLEDIT` | — | Edits text in a table cell | Uncategorized |  |
| `TABLESTYLE` | TS | Creates, modifies, or specifies table styles | Annotation |  |
| `TABLET` | — | Calibrates, configures, and turns on and off an attached digitizing tablet | Menu: Ta&blet | N C |
| `TABSURF` | — | Creates a mesh from a line or curve that is swept along a straight path | 3D Basics - Create | S C |
| `TAN` | — | Snaps to the tangent of an arc, circle, ellipse, elliptical arc, or spline | Menu: &Object Snap Cursor Menu |  |
| `TANGENT` | — | TABLET4_tangent | Uncategorized |  |
| `TANGENTS` | — | Tangents | Uncategorized |  |
| `TASKBAR` | — | Controls whether multiple open drawings are displayed separately or grouped on the Windows taskbar | Uncategorized |  |
| `TC` | — | Top Cent | Uncategorized |  |
| `TCASE` | — | Changes the case of selected text | Express Tools |  |
| `TCIRCLE` | — | Surrounds text or multiline text with circles, slots, or rectangles | Express Tools |  |
| `TCOUNT` | — | Adds sequential numbering to text objects | Express Tools |  |
| `TEXT` | DT DTEXT | Displays text on screen as it is entered | Annotation | S C |
| `TEXTALIGN` | TA | Aligns and spaces selected text objects | Annotate - Text | S |
| `TEXTEDIT` | DDEDIT ED TEDIT | Edits text, dimension text, and attribute definitions | Menu: &Text | C |
| `TEXTFIT` | — | Fits text between specified points | Express Tools |  |
| `TEXTMASK` | — | Places a mask behind selected text | Express Tools |  |
| `TEXTSCR` | — | Opens the text window | View - Palettes | S C |
| `TEXTTOFRONT` | — | Force All Annotation objects to be displayed in the front of all other objects. | Modify |  |
| `TEXTUNMASK` | — | Removes a mask from behind selected text | Express Tools |  |
| `TFRAMES` | — | Toggles frames for images and wipeouts | Express Tools |  |
| `THICKEN` | — | Converts a surface into a 3D solid with a specified thickness | Solid Editing | C |
| `THICKNESS` | TH | Sets the current 3D thickness | Menu: F&ormat | C |
| `TILEMODE` | TI TM | TABLET2^C^C_tilemode 1 | Uncategorized | C |
| `TIME` | — | Displays the date and time statistics of a drawing | Menu: In&quiry | S C |
| `TJUST` | — | Justifies text created with MTEXT and ATTDEF | Express Tools |  |
| `TL` | — | Top Left | Uncategorized |  |
| `TOGGLEQPMODE` | — | Toggle QPMODE | Uncategorized |  |
| `TOLERANCE` | TOL | Creates geometric tolerances contained in a feature control frame | Annotate - Dimensions | N C |
| `TOOLBAR` | TO | Displays, hides, and customizes toolbars | Menu: &View | H |
| `TOOLPALETTES` | TP | Opens and closes the Tool Palettes window | Menu: Palettes | N |
| `TOOLPALETTESCLOSE` | — | Closes the Tool Palettes window | Uncategorized |  |
| `TORIENT` | — | Rotates text, multiline text, and block attribute objects to new orientation | Express Tools |  |
| `TORUS` | TOR | Creates a donut-shaped 3D solid | Modeling | S C |
| `TR` | — | Top Rght | Uncategorized |  |
| `TRACE` | — | Creates solid lines | Uncategorized | S |
| `TRACEPALETTEOPEN` | — | Open the Autodesk Traces palette. | Uncategorized |  |
| `TRANSPARENCY` | — | Controls whether background pixels in an image are transparent or opaque | Menu: &Image | S |
| `TREESTAT` | — | Displays information about the drawing's current spatial index | Uncategorized | S C |
| `TRIM` | TR | Trims objects to meet the edges of other objects | Modify | S C |
| `TT` | — | Creates a temporary point used by Osnaps | Menu: &Object Snap Cursor Menu |  |
| `TTR` | — | TTR | Uncategorized |  |
| `TW` | — | Twist | Uncategorized |  |
| `TXT2MTXT` | — | Combines multiple text objects into a single multiline text object | Insert - Import |  |
| `TXTEXP` | — | Explodes text into polylines | Express Tools |  |

## U

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-UNITS` | -UN | Configures drawing units from the command line | Uncategorized | S |
| `UCS` | — | Sets the current user coordinate system to the world coordinate system | View - Coordinates | S C |
| `UCSDETECT` | — | Command1 | Uncategorized | C |
| `UCSFOLLOW` | — | Follow: | Uncategorized | C |
| `UCSICON` | — | Displays the UCS icon at the origin of the user coordinate system | View - Coordinates | S C |
| `UCSMAN` | DDUCS DDUCSP UC | Manages defined user coordinate systems | View - Coordinates | N C |
| `ULAYERS` | — | Controls the display of layers in an underlay | Insert - Reference |  |
| `UNDEFINE` | — | Allows an application-defined command to override an internal command | Uncategorized | S C |
| `UNDO` | — | Reverses the most recent action | Uncategorized | S C |
| `UNGROUP` | — | Explodes or ungroups a group | Groups | C |
| `UNION` | UNI | Combines selected 3D solids or 2D regions by addition | Solid Editing | S C |
| `UNISOLATEOBJECTS` | UNHIDE UNISOLATE | Unhides temporarily hidden objects. | Menu: &Isolate | S |
| `UNITS` | DDUNITS UN | Controls the displayed precision and format for coordinates and angles | Menu: F&ormat | H |
| `UOSNAP` | — | Turn Object Snap for all Underlay objects ON/OFF. | Uncategorized | C |
| `UPDATEFIELD` | — | Manually updates the fields in selected objects to the current value | Insert - Data |  |

## V

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-VIEW` | -V | Saves and restores named views from the command line | Uncategorized | S C |
| `-VPOINT` | — | Sets the 3D viewing direction (command line) | View |  |
| `-VPORTS` | — | Creates viewport configurations from the command line | Uncategorized | S C |
| `VIEW` | DDVIEW V | Manages Named Views.  Allows creating, deleting, renaming, and editing named views. | View - Named Views | H |
| `VIEWBACK` | — | Backward view navigation | View - Navigate 2D | C |
| `VIEWBASE` | — | Creates a base drawing view from a 3D model for documentation | 3D Views |  |
| `VIEWDETAIL` | — | Creates a detail view from an existing Drawing View. | Menu: Create View |  |
| `VIEWEDIT` | — | Edits selected Drawing View | Menu: Drawing View Object Menu |  |
| `VIEWFORWARD` | — | Forward view navigation | View - Navigate 2D | C |
| `VIEWPLOTDETAILS` | — | Displays information about plot and publish jobs completed in the current session | Output - Plot |  |
| `VIEWPROJ` | — | Creates a projected view from an existing Drawing View. | Menu: Create View |  |
| `VIEWRES` | — | Sets the resolution for objects in the current viewport | Uncategorized | S C |
| `VIEWSECTION` | — | Creates a section view from an existing Drawing View. | Menu: Create View |  |
| `VIEWSYMBOLSKETCH` | — | Edits the selected drawing view's sketch. | Uncategorized |  |
| `VIEWUPDATE` | — | Updates selected Drawing Views that have become out of date because the source model has changed. | Menu: Drawing View Object Menu |  |
| `VISUALSTYLES` | VSM | Shows or hides the visual styles manager | View - Visual Styles |  |
| `VLISP` | — | Displays the Visual LISP interactive development environment | Manage - Applications | N |
| `VPCLIP` | — | Clips layout viewport objects and reshapes the viewport border | Layout - Viewports | S C |
| `VPLAYER` | — | Sets layer visibility within viewports | Uncategorized | S C |
| `VPMAX` | — | Maximizes the viewport | Menu: Viewport Object Menu |  |
| `VPMIN` | — | Minimizes the maximized viewport | Menu: Maximized Viewport Menu |  |
| `VPOINT` | DDVPOINT VP | Sets the three-dimensional viewing direction | Menu: $(if,$(and,$(eq,$(getvar,tilemode),0),$(eq,$(getvar,cvport),1)),~,)&3D Views | S C |
| `VPORTS` | VIEWPORTS | Returns the drawing to a single viewport view, using the view from the active viewport | View | H C |
| `VPSCALE` | — | Lists the scale of a selected viewport | Express Tools |  |
| `VPSYNC` | — | Synchronizes one or more viewports with a master viewport | Express Tools |  |
| `VSCURRENT` | VS | Sets the visual style in the current viewport | Uncategorized | C |
| `VSEDGEJITTER` | — | Makes edges on 3D solids appear wavy, as though they were sketched with a pencil | Uncategorized | C |
| `VSEDGEOVERHANG` | — | Makes edges on 3D solids extend beyond their intersection for a hand-drawn effect | Uncategorized | C |
| `VSEDGES` | — | Displays curved 3D solids and surfaces using an evenly-spaced mesh | Uncategorized | C |
| `VSFACECOLORMODE` | — | Displays all faces on 3D solids and surfaces using the layer color or applied color and material | Uncategorized | C |
| `VSFACEOPACITY` | — | Toggles the x-ray effect on and off | Uncategorized | C |
| `VSFACESTYLE` | — | Displays 3D solids and surfaces realistically, using the layer color or applied color, material, and shading | Uncategorized | C |
| `VSLIDE` | — | Displays an image slide file in the current viewport | Uncategorized |  |
| `VSLIGHTINGQUALITY` | — | Displays 3D solids and surfaces by computing color gradients between the vertexes on each face | Uncategorized | C |
| `VSMATERIALMODE` | — | Turns on materials and turns off textures | Uncategorized | C |
| `VSQUALITYLIGHTING` | — | Facet lighting | Uncategorized |  |
| `VSSHADOWS` | — | Turns on the display of ground shadows only in a visual style | Uncategorized | C |
| `VSSILHEDGES` | — | Controls the display of silhouette edges on 3D solids and surfaces | Uncategorized | C |

## W

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-WBLOCK` | -W | Writes a block to a file from the command line | Uncategorized | S C |
| `WALKFLYSETTINGS` | — | Controls the walk and fly navigation settings | Render - Animations | C |
| `WBLOCK` | ACADWBLOCKDIALOG W | Saves selected objects or converts a block to a specified drawing file | Insert - Block Definition | H C |
| `WEBLIGHT` | — | Web light | Render - Lights |  |
| `WEDGE` | WE | Creates a 3D solid wedge | Modeling | S C |
| `WHOHAS` | — | Displays ownership information for opened drawing files | Uncategorized | N |
| `WIPEOUT` | — | Creates a wipeout object | Draw |  |
| `WMFIN` | — | Imports a Windows metafile | Menu: &Insert |  |
| `WMFOPTS` | — | Sets options for WMFIN | Uncategorized | N |
| `WMFOUT` | — | Saves objects to a Windows metafile | Uncategorized |  |
| `WORKSPACELABEL` | — | Determines whether workspace label is displayed for the workspace switch in the status bar | Menu: W&orkspaces | C |
| `WP` | — | Wpolygon | Uncategorized |  |
| `WSCURRENT` | — | Sets the current workspace to My Workspace | Uncategorized | C |
| `WSSAVE` | — | Saves the current workspace | Menu: W&orkspaces |  |
| `WSSETTINGS` | — | Displays the Workspace Settings dialog | Menu: W&orkspaces |  |

## X

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `-XBIND` | -XB | Binds xref symbols from the command line | Uncategorized | S C |
| `-XREF` | -XR | Full xref management from the command line | Uncategorized | S C |
| `XATTACH` | XA | Attaches an external reference to the current drawing | Menu: &Insert | H |
| `XBIND` | XB | Binds dependent symbols of an xref to the current drawing | Menu: &External Reference | H C |
| `XCLIP` | XC | Clips the display of a selected xref or block reference to a specified boundary | External Reference - Clipping | S C |
| `XCLIPFRAME` | — | Controls the visibility of the xref or block clipping boundaries | Menu: &External Reference | C |
| `XDATA` | — | Attaches extended object data (xdata) to an object | Express Tools |  |
| `XDLIST` | — | Lists the extended object data (xdata) attached to an object | Express Tools |  |
| `XDWGFADECTL` | — | Enables or disables the xref fading | Uncategorized | C |
| `XEDGES` | — | Creates wireframe geometry from the edges of a 3D solid, surface, mesh, region, or subobject | Solid Editing | C |
| `XLINE` | XL | Creates a line of infinite length | Draw | S C |
| `XLIST` | — | Displays properties of objects nested in blocks and external references | Express Tools |  |
| `XOPEN` | — | Opens the block or external reference in a separate window | External Reference - Edit | S |
| `XPLODE` | — | Breaks a compound object into its component objects | Uncategorized | S |
| `XREF` | XR | Controls external references to drawing files | Uncategorized | H C |
| `XY` | — | Specifies a .XY point filter | Menu: Poin&t Filters |  |
| `XZ` | — | Specifies a .XZ point filter | Menu: Poin&t Filters |  |

## Y

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `YZ` | — | Specifies a .YZ point filter | Menu: Poin&t Filters |  |

## Z

| Command | Alias | What it does | Cat | Flags |
|---|---|---|---|---|
| `ZCEN` | — | Snaps to the center of a surface | Menu: &3D Osnap |  |
| `ZEBRA` | — | Applies zebra stripe analysis to a surface | Surface |  |
| `ZKNO` | — | Snaps to a point spline knot | Menu: &3D Osnap |  |
| `ZMID` | — | Snaps to the midpoint of an edge | Menu: &3D Osnap |  |
| `ZNEA` | — | Snaps to the nearest point on a surface | Menu: &3D Osnap |  |
| `ZNON` | — | Suppresses running 3D object snap for the current selection | Menu: &3D Osnap |  |
| `ZOOM` | Z | Zooms to display one or more selected objects as large as possible and in the center of the view | View - Navigate 2D | S C |
| `ZPER` | — | Snaps to a point perpendicular to an object | Menu: &3D Osnap |  |
| `ZVER` | — | Snaps to the closest vertex of an edge | Menu: &3D Osnap |  |
| `ZX` | — | ZX | Uncategorized |  |


## Appendix — removed / obsolete commands (present in the CUIX but marked REMOVED in the 2026 list)

| Command | What it did | Note |
|---|---|---|
| `AMECONVERT` | Converts AME solid models to AutoCAD solid objects | AME solid modeling discontinued |
| `BACKGROUND` | Sets up the background for a scene | Now controlled via RENDERENVIRONMENT / Visual Styles |
| `BLIPMODE` | Controls the display of marker blips | Blips feature permanently removed |
| `BROWSER` | Launches the default Web browser defined in your system's registry |  |
| `COMPILE` | Compiles shape files and PostScript font files | Shape/SHX compilation is now handled differently |
| `DBCCLOSE` | Closes the dbConnect Manager | Database connectivity removed from AutoCAD |
| `DBCONNECT` | Provides an AutoCAD interface to external database tables | Database connectivity removed from AutoCAD |
| `DSVIEWER` | Opens the Aerial View window | Aerial View feature discontinued |
| `FOG` | Provides visual cues for the apparent distance of objects | Replaced by Render Environment atmosphere effects |
| `GRAPHSCR` | Switches from the text window to the drawing area | Text/graphics window split removed in modern interface |
| `LAYOUTWIZARD` | Creates a new Layout tab and specifies page and plot settings | Use LAYOUT or PAGESETUP instead |
| `LSEDIT` | Edits a landscape object | Landscape Objects feature discontinued |
| `LSLIB` | Maintains libraries of landscape objects | Landscape Objects feature discontinued |
| `LSNEW` | Adds landscape items such as trees and bushes to drawings | Landscape Objects feature discontinued |
| `MATLIB` | Imports and exports materials to and from a library of materials | Replaced by the MATERIALS command and Materials Browser |
| `PCINWIZARD` | Displays a wizard to import PCP and PC2 configuration file plot settings into the Model tab or current layout | Old pen configuration wizard; replaced by PC3 plotter files |
| `RENDSCR` | Redisplays the last rendering created with the RENDER command | Replaced by the Render Window |
| `REPLAY` | Displays a BMP, TGA, or TIFF image | Use image attach tools instead |
| `RMAT` | Manages rendering materials | Replaced by the MATERIALS command and Materials Browser |
| `SAVEIMG` | Saves a rendered image to a file | Use SAVESHOT or screenshot tools instead |
| `SCENE` | Manages scenes in model space | Render Scenes concept removed; use Visual Styles and Render presets |
| `SETUV` | Maps materials onto objects | Material mapping is now done via the Materials Browser |
| `SHOWMAT` | Lists the material type and attachment method for a selected object |  |
| `STATS` | Displays rendering statistics |  |
| `VBAIDE` | Displays the Visual Basic Editor | VBA support removed from AutoCAD 2015. VBA requires a separate install and is discontinued. |
| `VBALOAD` | Loads a global VBA project into the current work session | See VBAIDE note |
| `VBAMAN` | Manages VBA project operations using a dialog box | See VBAIDE note |
| `VBARUN` | Runs a VBA macro | See VBAIDE note |
| `VBASTMT` | Executes a VBA statement on the AutoCAD command line | See VBAIDE note |
| `VBAUNLOAD` | Unloads a global VBA project | See VBAIDE note |

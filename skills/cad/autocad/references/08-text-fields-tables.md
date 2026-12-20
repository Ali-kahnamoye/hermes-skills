# Text, Fields, and Tables — AutoCAD 2026 Command Reference

Everything for annotating a drawing with text: TEXT/-TEXT (justification), MTEXT/-MTEXT and the
complete MTEXT formatting language, special %% symbols, STYLE/-STYLE (SHX vs TrueType, annotative),
text utilities (SCALETEXT, JUSTIFYTEXT, TXT2MTXT, SPELL, FIND), fields and field codes, and tables
(TABLE/-TABLE, TABLESTYLE, TABLEDIT) with Excel data links. Multileader text objects are covered in
`09-dimensions-leaders.md`.

## 1. Command map and headless availability

"Console" = present in `accoreconsole.exe` (AutoCAD 2026 core engine; `(getcname)` probe + direct
runs, 2026-12-18). The core console has no dialogs: dialog commands no-op or are unknown, so use the
`-` variant.

| Command | Alias | What it does | Console |
|---|---|---|---|
| `TEXT` / `-TEXT` | `DT`, `DTEXT` | Single-line text, one entity per line entered | yes (verified) |
| `MTEXT` | `MT`, `T` | Multiline text; opens the in-place editor | no (editor) |
| `-MTEXT` | `-T` | Multiline text from the command line | works (verified; `getcname` says absent — hyphen variants resolve at dispatch) |
| `STYLE` / `-STYLE` | `ST`, `DDSTYLE` | Text style dialog / command-line style creation | yes (verified; dialog form no-ops) |
| `TEXTEDIT` | `ED`, `DDEDIT`, `TEDIT` | Edit text, dimension text, attdefs | yes |
| `FIELD` | — | Field dialog | no — `Unknown command "FIELD"` (verified) |
| `UPDATEFIELD` | — | Re-evaluate selected fields | no |
| `TABLE` / `-TABLE` | `TB` | Empty table dialog / command-line table | `-TABLE` works (verified) |
| `TABLESTYLE` | `TS` | Table Style dialog | no |
| `TABLEDIT`, `MATCHCELL`, `EDITTABLECELL` | — | Edit cell text / copy cell format / merge all cells | no |
| `DATALINK`, `DATALINKUPDATE` | `DL`, `DLU` | Excel/CSV link manager; refresh links | no |
| `DATAEXTRACTION` | `DX` | Wizard: object data → table/XLSX/CSV | no |
| `SCALETEXT`, `JUSTIFYTEXT`, `TXT2MTXT`, `TEXTALIGN` | `TA` | Scale text / change justification / text→mtext / align text | no |
| `TEXTFIT`, `TEXTMASK`, `TEXTUNMASK` | — | Express Tools fit / mask / unmask | no |
| `ARCTEXT`, `RTEXT`, `TCOUNT` | — | Express Tools arc text / remote text / numbering | no |
| `SPELL` | `SP` | Spell-check dialog | no |
| `FIND` / `-FIND` | — | Find/Replace. `-FIND` is **new in 2026** | `-FIND`: `Unknown command` in core console (verified) |
| `QTEXT`, `ANNOALLVISIBLE` | — | Quick text toggle; show all annotation scales | yes |
| `TEXTTOFRONT` | — | Send annotation objects to the front of draw order | no |
| `OBJECTSCALE`, `ANNORESET` | — | Add annotative scales; reset scale positions | no |

`MTEXT`, `TABLE`, `TABLESTYLE`, `TABLEDIT`, `FIELD`, `SPELL`, `SCALETEXT`, `JUSTIFYTEXT`,
`TXT2MTXT`, `TEXTMASK`, `TEXTFIT`, `TEXTALIGN`, `DATALINK`, `DATAEXTRACTION`, `UPDATEFIELD`,
`OBJECTSCALE` are absent from the core console. Do not trust `getcname` for hyphen variants: it
returns `nil` for `-MTEXT` and `-TABLE` although both run.

## 2. TEXT and -TEXT (single-line text)

`TEXT` (`DT`, `DTEXT`) and `-TEXT` behave the same on the command line: each entered line becomes a
TEXT entity. Text is taken literally (do not quote it). Verified prompt sequence:

```
Command: -TEXT
Current text style:  "Standard"  Text height:  2.5000  Annotative:  No  Justify:  Left
Specify start point of text or [Justify/Style]: _J
Enter an option [Left/Center/Right/Align/Middle/Fit/TL/TC/TR/ML/MC/MR/BL/BC/BR]: _MC
Specify middle point of text: 200,200
Specify height <2.5000>: 50
Specify rotation angle of text <0>: 0
Enter text: MC JUSTIFIED
```

- After `_J` comes the 15-option list; `_S` at the first prompt switches style. Plain `Left` puts
  the insertion point in DXF 10 (DXF 11 = 0,0,0); every other justification stores the picked point
  in DXF 11 (alignment point) and recomputes DXF 10 — verified for `C`, `R`, `MC`, `Fit`.
- `Align` fits between two points with computed height; `Fit` fits between two points at a given
  height (the height prompt comes after the two points).

### Justification options and stored DXF values

| Option | Meaning | Extra prompts | DXF 72 | DXF 73 |
|---|---|---|---|---|
| `L` (default) | Left, baseline at insertion point | — | 0 | 0 |
| `C` | Centered horizontally, baseline | — | 1 | 0 |
| `R` | Right-aligned, baseline | — | 2 | 0 |
| `A` (Align) | Fit between two points, height computed | second point | 3 | 0 |
| `M` (Middle) | Centered horizontally and vertically | — | 4 | 0 |
| `F` (Fit) | Fit between two points at a given height | second point, height | 5 | 0 |
| `TL` / `TC` / `TR` | Top left / top center / top right | — | 0 / 1 / 2 | 3 |
| `ML` / `MC` / `MR` | Middle left / center / right | — | 0 / 1 / 2 | 2 |
| `BL` / `BC` / `BR` | Bottom left / bottom center / right | — | 0 / 1 / 2 | 1 |

DXF 72/73 verified by `entget` for plain (0/0), `C` (1/0), `R` (2/0), `MC` (1/2), `F` (5/0, DXF 11 =
second point). The other rows follow the same coding (72 = left/center/right, 73 = baseline/bottom/
middle/top).

### Special symbols

| Typed | Displays as | Notes |
|---|---|---|
| `%%d` | ° | `45%%d` → 45° |
| `%%p` | ± | `%%p0.1` → ±0.1 |
| `%%c` | Ø | `%%c25` → Ø25 |
| `%%u` | underline toggle | `%%uUNDER%%u`; second one turns it off |
| `%%o` | overline toggle | same toggling rule |
| `%%%` | literal `%` | |
| `\U+XXXX` | Unicode code point | resolved at input; see below |

Verified: `-TEXT ... "45%%d %%p0.1 %%c25 %%uUNDER%%u"` stores the string **verbatim** in DXF 1 —
AutoCAD renders the symbols at display/plot time, codes stay in the database. `\U+XXXX` differs:
`45\U+00B0` arrived in DXF 1 as `45°` (escape resolved on input) while `\U+2205` (∅, outside the
drawing code page ANSI_1252) stayed literal. Use `%%` codes for the three drafting symbols, `\U+XXXX`
in MTEXT for anything outside the code page, and never put a bare `%` in text.

Gotchas: `TEXTEVAL` must stay 0 in scripts; text on a locked layer silently fails; a style with a
fixed height skips the height prompt; single-line TEXT holds roughly 255 characters — use MTEXT
beyond that.

## 3. MTEXT and -MTEXT (multiline text)

`MTEXT` opens the in-place editor in full AutoCAD (Enter starts a new paragraph; close it by clicking
outside or the Close Text Editor button). In scripts use `-MTEXT` (verified in the core console):

```
Command: -MTEXT
Current text style:  "Standard"  Text height:  2.5  Annotative:  No
Specify first corner: 0,0
Specify opposite corner or [Height/Justify/Line spacing/Rotation/Style/Width/Columns]: _J
Enter justification [TL/TC/TR/ML/MC/MR/BL/BC/BR] <TL>: _MC
Specify opposite corner or [Height/Justify/Line spacing/Rotation/Style/Width/Columns]: 300,100
MText: JUSTIFY MC
MText:
```

- Plain 2-point entry sets DXF 41 (width) from the second corner, DXF 40 from the style, attachment
  DXF 71 = 1 (top left). `MText:` repeats until an empty line; lines are stored with `\P`.
- `_J` + one of the nine points sets DXF 71: TL=1, TC=2, TR=3, ML=4, **MC=5**, MR=6, BL=7, BC=8,
  BR=9 (verified TL, MC, BR). Non-top attachments recompute DXF 10 to the chosen point (MC of a
  0,400–300,500 box gave 10 = 150,450).
- `_H 25` sets height: DXF 40 = 25, and the next `-MTEXT` reports "Text height: 25" (it updates
  `TEXTSIZE`). `_R 15` stores DXF 50 in radians (15° → 0.261799).
- `_W 120` fixes width (DXF 41 = 120) and switches to **single-point entry** — no second corner,
  straight to `MText:`. Put `_H`, `_J`, `_R`, `_S` *before* `_W`; an option sent after `_W` is
  swallowed as text (verified: the stored string became `_H\P25\P…`).
- `_C` (Columns) sub-flow, verified prompts:

```
Specify opposite corner or [Height/Justify/Line spacing/Rotation/Style/Width/Columns]: _C
Enter column type [Dynamic/Static/No columns] <Dynamic>: _S
Specify total width: <200>: 200
Specify number of columns: <2>: 2
Specify gutter width: <12.5>: 10
Specify column height: <25>: 50
MText: COLUMN TEXT
MText:
```

  Static columns set DXF 46 = 50.0 (column height; 0.0 for ordinary MTEXT — verified). Dynamic
  columns flow text automatically; `_N` returns to No columns. Columns are an object property (no
  text code exists); in the editor use right-click → Columns or the Properties palette.

### MTEXT entity DXF codes (from `out/entity_dxf_dump.txt`)

| Code | Meaning | Sample |
|---|---|---|
| 1 | Text content incl. formatting codes | `"SAMPLE MTEXT LINE1\\PLINE2"` |
| 10 | Insertion point | `(0.0 160.0 0.0)` |
| 40 / 41 | Nominal text height / reference width | `5.0` / `100.0` |
| 46 | Column height (0 = none) | `0.0` |
| 50 | Rotation, radians | `0.0` |
| 71 | Attachment point 1–9 | `1` |
| 72 | Drawing direction (5 = by style) | `5` |
| 73 / 44 | Line spacing style / factor | `1` / `1.0` |
| 42 / 43 | Computed actual width / height | `73.7074` / `13.4391` |
| 7 | Text style | `"Standard"` |

## 4. MTEXT formatting codes (reference)

Codes are stored verbatim in DXF 1 — verified: the probe produced the raw string
`{\fArial|b1|i0;MTEXT} \Lunder\l \C1;red\Psecond line \S1/2; \H2.5x;BIG`; the shipped dump has
`{\fArial|b1|i0;MTEXT} with \Lunderline\l and \H2.5x;big\~and ° symbol`. Braces `{ }` group overrides
so they apply only inside; nesting works.

| Code | Effect |
|---|---|
| `\P` | End paragraph, start a new line |
| `\~` | Nonbreaking space |
| `\\` | Literal backslash |
| `\{` / `\}` | Literal braces |
| `\L` … `\l` | Underline on / off |
| `\O` … `\o` | Overline on / off |
| `\K` … `\k` | Strikethrough on / off |
| `\H<value>;` | Text height, absolute drawing units (`\H25;`) |
| `\H<value>x;` | Text height as a multiple of current height (`\H2.5x;` = 2.5×) |
| `\C<n>;` | ACI color (1=red, 2=yellow, 3=green … 256=ByLayer) |
| `\c<0xRRGGBB>;` | True color, hex (`\c0x00FF00;`) |
| `\T<value>;` | Tracking (letter spacing) in thousandths of a character width |
| `\Q<angle>;` | Oblique (slant) angle in degrees |
| `\W<value>;` | Width factor (`\W0.8;` condenses) |
| `\A<n>;` | Vertical alignment: 0 = baseline, 1 = bottom, 2 = middle, 3 = top |
| `\f<family>\|b<0/1>\|i<0/1>\|c<charset>\|p<pitch>;` | TrueType font; `\fArial\|b1\|i0\|c0\|p34;` — trailing fields optional |
| `\F<file>;` | SHX font file (`\Fromans.shx;`) |
| `\S<top><sep><bottom>;` | Stacked text: `/` horizontal bar, `#` diagonal slash, `^` tolerance (no bar) |
| `\p<...>;` | Paragraph formatting, comma-separated alignment/indent/spacing/tab parameters |
| `\U+XXXX` | Unicode code point (`\U+00B0` °, `\U+2205` ∅, `\U+00B1` ±) |
| `{ … }` | Group: confines overrides to the enclosed text |

Stacked text (`\S…;`, the `1/2` form verified in the probe):

| Code | Renders |
|---|---|
| `\S1/2;` | 1 over 2, horizontal bar (½) |
| `\S1#2;` | 1 over 2, diagonal slash (1⁄2) |
| `\S+0.05^-0.02;` | Stacked tolerance, no bar (+0.05 over −0.02) |
| `{\S1/2; mm}` | Stack limited to the group |

`\p` is rarely hand-written: apply paragraph alignment/indents/spacing/tabs with the MTEXT editor's
Paragraph panel and AutoCAD writes the `\p…;` token; copy it into scripts if needed. Prefer relative
`\H0.7x;` over absolute `\H10;` so a run still follows the MTEXT height. Gotchas: a missing closing
`;` or unbalanced `{` corrupts the rest of the string (raw codes appear); never paste real newlines
into DXF 1 — `\P` is the separator; the stack style is chosen by the separator alone.

## 5. STYLE and -STYLE (text styles)

A style (STYLE table record) holds font, fixed height, width factor, oblique angle, backwards /
upside-down flags, optional SHX bigfont and the annotative flag. `STYLE` opens the dialog (no-op in
the core console); `-STYLE` is verified:

```
Command: -STYLE
Enter name of text style or [?] <Standard>: NOTES-TTF
New style.
Specify font name or font filename (for SHX) <txt>: arial.ttf
Specify height of text or [Annotative] <0.0000>: 0
Specify width factor <1.0000>: 1
Specify obliquing angle <0>: 0
Display text backwards? [Yes/No] <No>: _N
Display text upside-down? [Yes/No] <No>: _N
"NOTES-TTF" is now the current text style.
```

Annotative style: answer `_A` at the height prompt → `Create annotative text style [Yes/No] <Yes>:
_Y` → `Match text orientation to layout? [Yes/No] <No>:` → then the height prompt again, then width,
oblique, backwards, upside-down as above (all verified; result `ANNOT-1` current).

`-STYLE` **never asks for a big font**. Bigfonts (`bigfont.shx`, `extfont.shx`, `chineset.shx`,
`gbcbig.shx`, `gbenor.shx` …) need the STYLE dialog ("Use Big Font" + Big Font file) or DXF group 4
on the STYLE record. Verified STYLE table values:

| Style | 40 fixed height | 41 width | 50 oblique | 3 font | 4 bigfont | 42 last height |
|---|---|---|---|---|---|---|
| `Standard` (acadiso.dwt) | 0.0 | 1.0 | 0.0 | `arial.ttf` | `""` | 2.5 |
| `Annotative` (acadiso.dwt) | 0.0 | 1.0 | 0.0 | `arial.ttf` | `""` | 2.5 |
| `NOTES-TTF` (created) | 0.0 | 1.0 | 0.0 | `arial.ttf` | `""` | 2.5 |
| `ROMANS` (created) | 0.0 | 1.0 | 0.0 | `romans.shx` | `""` | 2.5 |

Notice acadiso.dwt's **Standard is TrueType Arial**, not txt.shx — create an SHX style for the
classic plotter look (`romans.shx`, `simplex.shx`, `isocp.shx`, `txt.shx`; all 79 files in
`data/fonts.txt` here are SHX, TrueType faces come from Windows).

### SHX vs TrueType

| Aspect | SHX (shape file) | TrueType (`.ttf`) |
|---|---|---|
| Look | Single-stroke drafting font, scales cleanly | Filled outlines, word-processor look |
| Source | Support/font path (`data/fonts.txt`) | Installed Windows fonts (`arial.ttf` …) |
| Big font | Supported (DXF 4) for CJK text | Not applicable |
| Rendering | Always stroke lines | `TEXTFILL` 1 = filled, `TEXTQLTY` 0–100 tessellation |
| In MTEXT | `\F<file>.shx;` | `\fFamily\|b1\|i1;` bold/italic |
| Missing | `FONTALT` (default `simplex.shx`) substitution | Windows substitution, FONTMAP remap |

Dialog values to remember: **Height 0** = ask each time (non-zero height is imposed on all TEXT using
the style); **Width Factor** 0.75–0.9 squeezes long notes; **Oblique** 15° gives the ISO italic look.
`TEXTSTYLE` is the current style name (`SETVAR TEXTSTYLE ROMANS` switches without `-STYLE`).

## 6. Annotative text workflow

Annotative text is stored once and displayed at a paper height: the height scales with the
annotation scale of the viewport (or `CANNOSCALE` in model space). Use **either** annotative scaling
**or** scaled fixed heights/`DIMSCALE` per drawing — mixing both gives random text sizes.

1. `-STYLE ANNOT arial.ttf _A _Y _N 2.5 1 0 _N _N` (verified flow above) — everything using this
   style is annotative; the 2.5 is the **paper** height in mm.
2. `CANNOSCALE "1:100"` sets the current annotation scale (must exist in the scale list;
   `-SCALELISTEDIT` edits the list, `CANNOSCALEVALUE` reads the ratio; acadiso default `"1:1"`).
3. `OBJECTSCALE` adds/deletes scales on selected objects (each scale gets its own position, moved
   with the scale grips); `ANNORESET` resets them. Both dialog command, absent from the core console.
4. `ANNOALLVISIBLE` 1 (template default) shows all scale representations, 0 only the current one.
5. In a paper-space viewport the viewport scale drives the annotation scale; a text that vanishes
   there simply lacks that scale.

`MSLTSCALE` 1 and `PSLTSCALE` 1 make linetypes follow the annotation scale (both 1 in acadiso.dwt).

## 7. Text utility commands

| Command | Use / prompt notes |
|---|---|
| `TEXTEDIT` (`ED`) | Select TEXT/MTEXT/DIMENSION/ATTDEF and edit its string in place; works in the core console. |
| `SCALETEXT` | "Enter a base point option for scaling [Existing/Left/Center/Middle/Right/TL/TC/TR/ML/MC/MR/BL/BC/BR] <Existing>:" then "Specify new height or [Copy/Reference] <current>:" — changes height, keeps the point fixed. |
| `JUSTIFYTEXT` | "Enter a justification option [Left/Align/Fit/Center/Middle/Right/TL/TC/TR/ML/MC/MR/BL/BC/BR] <Left>:" — changes justification without moving glyphs (TEXT `_J` moves them). |
| `TXT2MTXT` | Combine selected TEXT objects into one MTEXT (position-sorted; Settings for line breaks). |
| `TEXTALIGN` (`TA`) | Align and space many text objects (2018+). |
| `TEXTFIT` | Express: stretch text between two picked points (changes width factor). |
| `TEXTMASK` / `TEXTUNMASK` | Wipeout-style mask behind text / remove it (offset, RECTANGULAR/POLYGONAL). |
| `TCOUNT`, `ARCTEXT`, `RTEXT` | Express: sequential numbering; text on an arc; remote DIESEL text. |
| `SPELL` (`SP`) | Spell-check dialog over selected objects; not in the core console. |
| `FIND` / `-FIND` | Dialog through 2025; AutoCAD 2026 adds `-FIND` (command-line find/replace). In this install's core console `-FIND` → `Unknown command` (verified): use it in full AutoCAD or LISP. `FINDINCLUDE`/`FINDMATCH` control scope. |
| `QTEXT` / `QTEXTMODE` | Quick text: rectangles instead of glyphs for fast zoom/plot preview. |
| `TEXTTOFRONT` | Send all annotation objects to the front of draw order (hatch covering notes). |
| `REGEN` / `REGENALL` | Redraws; also refreshes regen-updated fields. |

## 8. Fields (FIELD, `%<…>%` codes)

A field is a live expression stored in text: DXF 1 holds the **evaluated result** and the object
carries an **ACAD_FIELD extension dictionary**. Verified: sending `%<\AcVar Date \f "yyyy-MM-dd">%`
through `-MTEXT` produced an MTEXT with DXF 1 = `"2026-12-18"` and extension dictionary
`ACAD_FIELD → TEXT →` field object. `FIELD` is dialog-only (`Unknown command` in the core console);
typing the expression into `-MTEXT`, `-TEXT`, an attribute value or a table cell is the script route.

Anatomy of `%<\AcVar Date \f "yyyy-MM-dd">%`:

- `%<` … `>%` — field delimiters; a field may sit inside other text (`Area = %<\AcExpr 3*4>% mm`).
- `\AcVar` — expression class: `\AcVar` (document variable), `\AcExpr` (formula), `\AcObjProp`
  (object property), `\AcHyperlink`, `\AcSheetSet` …
- `\f "…"` — optional format: date pattern (`"yyyy-MM-dd"`, `"M/d/yyyy"`, `"dd MMMM yyyy"`),
  numeric unit/precision codes (`"%lu2%pr2"` = square drawing units, 2 decimals), case (`%tc1`
  upper case).
- Spaces and quotes count; a stray quote makes the field evaluate to `####`.

Verified evaluations (core console, 2026-12-18, acadiso.dwt):

| Expression sent | Stored result (DXF 1) |
|---|---|
| `%<\AcVar Date \f "yyyy-MM-dd">%` | `2026-12-18` |
| `%<\AcVar SaveDate \f "yyyy-MM-dd">%` | `2025-02-14` (template's save stamp) |
| `%<\AcVar PlotDate \f "yyyy-MM-dd">%` | `----` (not plotted yet) |
| `%<\AcVar Filename \f "%tc1">%` | `E:\AUTOCAD 2026\…\TEMPLATE\ACADISO.DWT` |
| `%<\AcVar Filename \f "%fn">%` | `E:\AutoCAD 2026\…\Template\acadiso.dwt` |
| `%<\AcVar Title>%` / `%<\AcVar Author>%` | `----` (property empty) |
| `%<\AcExpr 2+2>%` | `4` |
| `%<\AcExpr 3*4 \f "%lu2">%` | `12.0000` |
| `%<\AcVar \DWGNAME>%` (bad syntax) | `####` |

Field names by category: **Date & Time** — Date, SaveDate, PlotDate; **Document** — Filename,
FileSize, Author, Title, Subject, Comments, Keywords, HyperlinkBase, LastSavedBy, custom
properties; **Objects** — object property (area, length, radius …) as
`\AcObjProp Object(%<\_ObjId …>%).Area \f "%lu2%pr2">%`, named objects; **Linked** — hyperlink;
**Other** — DIESEL, system variable; **Formula** — `\AcExpr`.

Updating: `UPDATEFIELD` forces selected fields; `FIELDEVAL` (default 31 = Open 1 + Save 2 + Plot 4 +
eTransmit 8 + Regen 16) selects which events refresh fields (0 = manual only); `FIELDDISPLAY` 1
shows gray shading; `REGEN` fires regen fields.

Gotchas: `####` = invalid/unevaluable field (syntax, missing property); `----` = valid but empty
(Title/Author) or event not yet happened (PlotDate); dates depend on locale; objects copied between
drawings re-evaluate (Filename changes); an `entmod` that overwrites DXF 1 without touching the field
dictionary leaves stale text — re-insert the expression.

## 9. Tables (TABLE, -TABLE, TABLESTYLE, TABLEDIT)

A table is one `ACAD_TABLE` entity (verified: `-TABLE 3 2 0,600` → `ACAD_TABLE`, handle 2CC) owning
an anonymous block for display plus a table style. Styles live in the `ACAD_TABLESTYLE` dictionary
(verified: only `Standard` in acadiso.dwt).

`TABLE` (`TB`) is the dialog; `-TABLE` is the command-line form and **does** run in the core
console. Verified prompts:

```
Command: -TABLE
Current table style: Standard  Cell width: 63.5  Cell height: 1 line(s)
Enter number of columns or [Auto/from Style/data Link] <3>: 3
Enter number of rows or [Auto] <2>: 2
Specify insertion point or [Style/Width/Height]: 0,0
```

- `Auto` sizes columns/rows from the style; `Style` picks another table style; `Width`/`Height`
  override cell size at the insertion prompt.
- `data Link` (`_L`) attaches an existing data link; with none in the drawing it answers `No data
  links exist in the current drawing. To create a data link use the DATALINK command.` (verified).
- `-TABLE` builds **empty cells only** — there is no cell-text prompt. Fill cells in full AutoCAD
  with `TABLEDIT` (click cell, type, Tab moves on, Esc ends) or from LISP with ActiveX:
  `(vla-SetText (vlax-ename->vla-object tbl) row col "text")` / `vla-GetText` (0-based row/col).
  `TABLEDIT`, `MATCHCELL` (copy cell format) and `EDITTABLECELL` (merge all) are not in the console.
- There is **no `TABLECONTENT` command** in the 2026 catalogue: cell content is edited through
  `TABLEDIT`, the Table Cell contextual ribbon (insert block/field/formula, alignment, merge) and
  the Properties palette.
- `TABLESTYLE` (`TS`) is dialog-only: table direction, Title/Header/Data cell classes with text
  style and height, alignment, cell margins, fill/border color and lineweight. Headless, keep
  `Standard` or create styles with ActiveX from full AutoCAD.

### Fields and formulas in cells

Cells accept plain text, MTEXT-formatted strings, **fields** (type
`%<\AcVar Date \f "yyyy-MM-dd">%` literally — evaluated on commit via the ACAD_FIELD mechanism) and
**formulas** starting with `=` in Excel-like syntax (`=SUM(A1:A3)`, `=AVERAGE(B2:B6)`); references
follow inserted rows/columns. Use a field (`\AcExpr … \f "%lu2%pr2"`) when you need unit/precision
formatting.

### Excel / CSV data links

- `DATALINK` (`DL`) opens the Data Link Manager: **Create a new Excel Data Link** → pick
  `.xls/.xlsx/.csv` → "Link to entire sheet", a named range, or a cell range. The link object is
  stored in the drawing; the table references it.
- `DATALINKUPDATE` (`DLU`) refreshes linked tables from the file (and can export table edits back).
  Both are dialog commands, absent from the core console: rebuild cell text with `vla-SetText` or
  recreate the table in headless jobs.
- Linked tables are snapshots until updated; hand-edited cells break the link for those cells; a
  network path that is offline breaks the update silently.
- `DATAEXTRACTION` (`DX`, dialog) builds a table/CSV/XLSX from object data (block attributes, layer,
  length, area …) saved as a `.dxe`; modern replacement for `ATTEXT`.

Table gotchas: table display is generated in an anonymous block `*T…` (do not edit it); the `-TABLE`
insertion point is the **top-left** corner, so a table at `0,0` grows into negative Y; tables are
annotation objects (table style/annotation scale, not text height, decides apparent size); very
large tables slow REGEN/PLOT — extract to CSV plus an MTEXT note instead; width comes from the style
(63.5 mm here — verified) unless `Width` is given.

## 10. End-to-end verified snippets

```lisp
;; styles (plain SHX + annotative TrueType)
(vl-cmdf "_.-STYLE" "ROMANS" "romans.shx" "0" "1" "0" "_N" "_N")
(vl-cmdf "_.-STYLE" "ANNOT-1" "arial.ttf" "_A" "_Y" "_N" "2.5" "1" "0" "_N" "_N")

;; single-line text, justified and plain
(vl-cmdf "_.-TEXT" "_J" "_MC" "200,200" "50" "0" "MC JUSTIFIED")
(vl-cmdf "_.-TEXT" "300,300" "50" "0" "PLAIN TEXT")

;; multiline: justify; height then width; formatting codes
(vl-cmdf "_.-MTEXT" "0,400" "_J" "_MC" "300,500" "JUSTIFY MC" "")
(vl-cmdf "_.-MTEXT" "0,200" "_H" "25" "_W" "120" "HEIGHT THEN WIDTH" "")
(vl-cmdf "_.-MTEXT" "0,500" "500,700"
         "{\\fArial|b1|i0;MTEXT} \\Lunder\\l \\C1;red\\Psecond line \\S1/2; \\H2.5x;BIG" "")

;; table 3x2 at 0,600 then fill a cell (ActiveX, full AutoCAD)
(vl-cmdf "_.-TABLE" "3" "2" "0,600")
;; (vla-SetText (vlax-ename->vla-object (entlast)) 0 0 "HEADER")
```

(Everything above except the commented ActiveX line ran in the AutoCAD 2026 core console during
this build.)

## 11. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| Text tiny or invisible | Style height 0 with tiny `TEXTSIZE`, or annotative text whose scale is not on the object. Check `TEXTSIZE`, style height, `CANNOSCALE`, `OBJECTSCALE`. |
| `-MTEXT` string contains `_H\P25\P…` | An option was sent after `_W`; width switches to single-point entry. Order: H/J/R/S first, W last. |
| `%%d` shown literally | String stored verbatim but not parsed (wrong object type / field text). Check DXF 1. |
| `\U+2205` shows as text | Character outside code page ANSI_1252; use MTEXT + a Unicode TTF, or `%%c`. |
| Field shows `####` | Syntax error or unevaluable field. Re-insert from the FIELD dialog and copy the exact code. |
| Field shows `----` | Valid but empty (Title/Author) or event not yet happened (PlotDate/SaveDate). |
| `-FIND` → `Unknown command` | Not in the 2026 core console; use full AutoCAD or LISP string replacement over `(ssget "_X" '((0 . "TEXT,MTEXT")))`. |
| `FIELD`/`TABLE`/`TABLESTYLE` unknown | Dialog commands; use `%<…>%` directly or `-TABLE`. |
| Table empty after `-TABLE` | It only builds the grid; fill with `TABLEDIT` or `vla-SetText`. |
| Big font missing in `-STYLE` | No bigfont prompt; use the STYLE dialog or DXF 4 on the STYLE record. |
| SHX text looks bold/filled | A TrueType style is active (acadiso.dwt Standard = arial.ttf); create an SHX style. |

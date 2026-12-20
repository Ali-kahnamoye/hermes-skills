# AutoLISP Reference

AutoLISP for AutoCAD 2026: syntax, variables, lists, strings, geometry, entity and selection-set access, xdata, error handling, loading and tested idioms — the base layer under scripts, VLA and DCL.

## 0. How AutoLISP runs on this install

- AutoCAD 2026, R25.1 (`(getvar "ACADVER")` → `"25.1"`), English; `LISPSYS` default `1`. Load code with `(load "C:/path/mytool.lsp")` (extension optional; forward slashes — backslash escapes) or from a `.scr` line. `APPLOAD` is the GUI loader/Startup Suite (`scriptable = NO`); `VLIDE` opens the Visual LISP IDE (GUI only).
- `(defun c:MYCMD (...) ...)` defines a command: type `MYCMD` at the prompt or in a script; from LISP call `(c:MYCMD)`. Plain `(defun helper ...)` functions are called `(helper ...)` and are invisible at the prompt. `(autoload "TOOLS" '("GRID" "TAG"))` loads `TOOLS.lsp` from the support path on first use of `GRID`/`TAG`.
- **Verified in the AutoCAD 2026 core console (accoreconsole.exe):** `(load ...)`, `c:` commands, `entmake`, `entmod`, `ssget "_X"`, `vl-cmdf`, `vl-catch-all-apply`, file I/O and every example in §17. There is no point-pick input there (`getpoint`, `entsel`, `nentsel`, `getstring` are unusable) — compute values or take enames/selection sets instead. Drawing-level ActiveX (`vla-*`, `vlax-ename->vla-object`) is unavailable there — see `18-vla-and-dcl.md`; use `entmake`/`entmod`/`vl-cmdf` here.

## 1. Syntax essentials

Prefix notation: every form is a list, the first element is the function, the rest are arguments, and the last form's value is returned.

```lisp
(setq a 10 b 2.5 c "hello")     ; three assignments, returns "hello"
(+ a 5)                         ; 15
(setq pts (list '(0 0) '(10 0) '(10 5)))
(mapcar 'car pts)               ; (0 10 10)
```

| Rule | Detail |
|---|---|
| Comments | `;` to end of line; `;\| ... \|;` block comment (write the bars as `\|` inside tables); `;;` conventional header. |
| Symbols | Case-insensitive; names may include `* $ _ - + < > = / .`; `*name*` is the usual global naming. |
| Strings | Double quotes; escapes `\" \\ \n \t \nnn` (octal); strings are immutable — build new ones with `strcat`/`substr`. |
| Quote / pair | `'x` = `(quote x)`; `'(1 2 3)` protects a list; `'(0 . "LINE")` is a dotted pair, read with `(cdr (assoc 0 ent))`. |
| T / nil | `T` true, `nil` false **and** the empty list. |
| Sequencing | `(progn e1 e2)`, `(if c a b)`, `(cond (t1 r1) (T r0))`, `(while c e...)`, `(repeat n e...)`; only `setq`/`defun`/`quote` skip evaluation. |
| Undefined symbol | Evaluates to `nil`; calling it gives `; error: no function definition: FOO`. |

## 2. Data types

| Type | Example | Notes |
|---|---|---|
| `INT` / `REAL` | `42` / `2.5` | 32-bit int; double. |
| `STR` | `"WALL"` | |
| `SYM` | `'WALL`, `T` | `(type nil)` → `nil`, `(type T)` → `SYM`. |
| `LIST` | `'(1 2)`, `'((0 . "LINE") (8 . "0"))` | DXF lists, point lists `(x y z)`. |
| `ENAME` | `(entlast)` | Entity name; invalid once the entity is deleted. |
| `PICKSET` | `(ssget "_X")` | Selection set, or `nil`. |
| `FILE`, `SUBR` | `(open "x.csv" "w")`, `car` | open file (close with `close`); built-in function — `(type command)` → `SUBR` (verified). |
| `VLA-OBJECT`, `VARIANT`, `SAFEARRAY`, error object | `(vlax-3d-point 1 2 3)`, `(vl-catch-all-apply '/ '(1 0))` | ActiveX wrappers (file 18); the error object prints `#<%catch-all-apply-error%>`. |

## 3. Variables and scoping

```lisp
(setq x 10)                       ; global (no declaration)
(setq *scale* 50.0)               ; global by convention, visible everywhere
(defun c:DEMO (/ a b local)       ; after the slash: local variables
  (setq a 1 b 2 local "tmp"))     ; a, b, local vanish when DEMO returns
```

- **Dynamic scoping**: a function sees its caller's variables; a local in a `defun` shadows a same-named global while it runs, and an *undeclared* temporary silently overwrites a global. Declare every temporary after `/` (including helper `defun`s and `*error*` handlers).
- Arguments before `/` are positional; `(/ )` with empty locals is allowed. `(setq a 1 b 2)` returns the last value. `vl-symbol-value` reads a symbol named at runtime; `boundp` tests it.
- Sysvars: `(getvar "CLAYER")`, `(setvar "CLAYER" "0")` (returns the value; fails on read-only `ACADVER`, `DWGNAME`, `DWGPREFIX`, `CMDACTIVE`). User slots: `USERS1`–`USERS5` (strings), `USERR1`–`USERR5` (reals), `USERI1`–`USERI5` (ints).

```lisp
(setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "DYNMODE" 0)   ; standard automation prelude
(setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "ATTDIA" 0)
(getvar "DWGNAME")                                              ; "acadiso.dwt" right after start
```

## 4. Defining functions and commands

| Form | Purpose |
|---|---|
| `(defun c:NAME (args / locals) body)` | Command; call at the prompt as `NAME` or from LISP as `(c:NAME)`. |
| `(defun name (args / locals) body)` | Ordinary function, called `(name ...)`. |
| `(defun-q name (args / locals) body)` | Body stored as a list — needed for reactors and advised functions; `defun-q-list-ref`, `defun-q-list-set`. |
| `(lambda (args) body)` | Anonymous: `(mapcar '(lambda (x) (* x x)) '(2 3 4))` → `(4 9 16)`. |

```lisp
(defun c:HELLO (/ name)
  (setq name (getstring T "\nYour name: "))   ; T = spaces allowed
  (princ (strcat "\nHello " name))
  (princ))                                    ; silent exit

(defun square (x) (* x x))                    ; (square 5) → 25
```

End commands with `(princ)`; redefining a `c:` function replaces it for the session; nested `defun`s are global unless declared in the locals list.

## 5. Lists, dotted pairs and iteration

Verified console results follow `→`.

| Function | Meaning | Example → result |
|---|---|---|
| `car` `cdr` | head / tail | `(car '(1 2 3))` → `1`; `(cdr '(1 2 3))` → `(2 3)` |
| `cadr` `caddr` `cadddr` `cdar` `cddr` | compositions | `(cadr '(1 2 3))` → `2` |
| `nth` / `length` | 0-based index / count | `(nth 2 '(1 2 3 4 5))` → `3`; `(length '(1 2 3 4 5))` → `5` |
| `cons` | prepend / dotted pair | `(cons 0 '(1 2))` → `(0 1 2)`; `(cons 8 "WALL")` → `(8 . "WALL")` |
| `list` / `append` | build / concatenate | `(append '(1 2) '(3 4))` → `(1 2 3 4)` |
| `reverse` / `last` | reverse / final element | `(reverse '(1 2 3))` → `(3 2 1)` |
| `assoc` | dotted-pair lookup | `(cdr (assoc 'b '((a . 1) (b . 2))))` → `2` |
| `subst` | replace all equal old items | `(subst '(b . 9) '(b . 2) '((a . 1) (b . 2)))` → `((A . 1) (B . 9))` |
| `member` | tail from item | `(member 3 '(1 2 3 4))` → `(3 4)` |
| `mapcar` | map over one or more lists | `(mapcar '1+ '(1 2 3))` → `(2 3 4)`; `(mapcar '+ '(1 2) '(10 20))` → `(11 22)` |
| `apply` / `foreach` | call with list / iterate | `(apply '+ '(1 2 3 4))` → `10` |
| `vl-sort` | sort by comparator (**may drop duplicates**; `vl-sort-i` keeps them and returns indices) | `(vl-sort '(3 1 2 5 4) '<)` → `(1 2 3 4 5)`; `(vl-sort '(5 3 9 1) '>)` → `(9 5 3 1)` |
| `vl-remove-if` / `vl-remove-if-not` | filter | `(vl-remove-if 'minusp '(-1 2 -3 4))` → `(2 4)`; `(vl-remove-if-not 'numberp '(1 "a" 2))` → `(1 2)` |
| `vl-position` | 0-based index or nil | `(vl-position 3 '(1 2 3 4))` → `2` |
| `vl-list->string` / `vl-string->list` | char codes ↔ string | `(vl-list->string '(65 66 67))` → `"ABC"` |

Also `vl-every`/`vl-some` (predicates over lists), `vl-string->list`/`vl-list->string`, `acad_strlsort`. Traversal: `(foreach item lst ...)`, `(mapcar '(lambda (p) (polar p 0 10)) pts)`, indexed `(repeat (length lst) ... (nth i lst) ...)`. Build entity lists with `(list '(0 . "LINE") (cons 10 p1) (cons 11 p2))` or quoted literals.

## 6. Predicates, comparison and math

| Function | True / result |
|---|---|
| `= /= < <= > >=` | numeric compare (`(= 2 2.0)` → `T`); strings compare with `=`/`/=` (case-sensitive) |
| `eq` / `equal` | same object / equal value: `(equal '(1.0 2.0) '(1.0 2.0) 1e-6)` → `T` (3rd arg = fuzz) |
| `null` / `not` / `atom` / `listp` | is `nil` / not a list / is a list |
| `numberp` `stringp` `zerop` `minusp` `plusp` | type / sign |
| `boundp` | symbol has a value |
| `wcmatch` | **case-sensitive** wildcards: `(wcmatch "A-WALL" "A-*")` → `T`; `(wcmatch "Line" "LINE")` → `nil` (verified); `*` `?` `#` `[a-c]` `~`, comma = OR |
| `and` / `or` | short-circuit logic |
| `+ - * /` | `/` is integer division for ints: `(/ 7 2)` → `3`, `(/ 7 2.0)` → `3.5` (verified) |
| `1+` `1-` `abs` `fix` `float` | `(fix 3.7)` → `3`; `(float 3)` → `3.0` |
| `rem` `gcd` `min` `max` `sqrt` `expt` `exp` `log` | `(rem 10 3)` → `1`; `(gcd 12 18)` → `6`; `(sqrt 16)` → `4.0`; `(expt 2 10)` → `1024` |
| `sin` `cos` `atan` | radians; `(atan y x)` uses both signs |
| `logand` `logior` `logxor` `~` `lsh` | ints: `(logand 12 10)` → `8`, `(logior 12 10)` → `14`, `(~ 5)` → `-6` (verified) |
| `cvunit` | `(cvunit 1 "inch" "mm")` → `25.4` (verified) |

Angles are radians (`(* 45 (/ pi 180))`). `rtos`/`distof` respect `LUNITS`/`LUPREC` unless given mode and precision: `(rtos 12.3456 2 3)` → `"12.346"`.

## 7. Geometry and user-input functions

| Function | Returns |
|---|---|
| `(distance p1 p2)` | `(distance '(0 0) '(3 4))` → `5.0` |
| `(angle p1 p2)` | radians CCW from +X: `(angle '(0 0) '(0 5))` → `1.5708` |
| `(polar pt ang dist)` | `(polar '(0 0) (/ pi 2) 10)` → `(6.12e-16 10.0)` |
| `(inters p1 p2 p3 p4 [onseg])` | intersection or `nil` if parallel; 5th non-nil arg = on-segment only. `(inters '(0 0) '(10 10) '(0 10) '(10 0))` → `(5.0 5.0)`; `(inters '(0 0) '(1 1) '(5 0) '(5 5))` → `nil` |
| `(trans pt from to [disp])` | `0` WCS, `1` UCS, `2` DCS: `(trans '(1 0 0) 0 1)` → `(1.0 0.0 0.0)` in the default UCS |
| `(osnap pt "mode")` | snapped point (`"_end,_mid"`) or `nil` |
| `(textbox elist)` | text box `((xmin ymin z) (xmax ymax z))` relative to insertion point |

Entity points in `entget` are WCS lists (10, 11, 210 = extrusion); do math in WCS. Interactive input is GUI-only: `(getpoint [pt] [prompt])`, `(getcorner pt [prompt])`, `(getdist ...)`, `(getreal [prompt])`, `(getint [prompt])`, `(getstring [T] [prompt])` (`T` = spaces allowed), `(getkword [prompt])` after `(initget "Yes No")`, `(entsel [prompt])` / `(nentsel [prompt])` → `(ename point)`, `(grread)`.

## 8. Strings, numbers and conversions

| Function | Example → result (verified unless noted) |
|---|---|
| `(strcat s1 s2 ...)` | `(strcat "A" "-" "B")` → `"A-B"` |
| `(strcase s [T])` | `(strcase "Abc" T)` → `"ABC"`; `nil` → `"abc"` |
| `(substr s start len)` | 1-based: `(substr "abcdef" 2 3)` → `"bcd"` |
| `(strlen s)` | `(strlen "abc")` → `3` |
| `(vl-string-search pat s [start])` | 0-based or nil: `(vl-string-search "cd" "abcdef")` → `2`; case-sensitive |
| `(vl-string-subst new pat s [start])` | `(vl-string-subst "X" "cd" "abcdef")` → `"abXef"` |
| `(vl-string-translate from to s)` | `(vl-string-translate "abc" "xyz" "abcabc")` → `"xyzxyz"` |
| `(vl-string-trim chars s)` | `(vl-string-trim " \t" "  hi  ")` → `"hi"`; also `vl-string-left-trim`, `-right-trim` |
| `(vl-string->list s)` / `(vl-list->string l)` | `(vl-string->list "AB")` → `(65 66)` |
| `(ascii c)` / `(chr n)` | `(ascii "A")` → `65`; `(chr 65)` → `"A"` |
| `(itoa n)` / `(atoi s)` / `(atof s)` | `(itoa 42)` → `"42"`; `(atoi "42")` → `42`; `(atof "3.5")` → `3.5` |
| `(rtos n mode prec)` | `(rtos 12.3456 2 3)` → `"12.346"` (mode 2 decimal) |
| `(angtos ang mode prec)` / `(angtof s [mode])` | `(angtos (/ pi 2) 0 2)` → `"90"`; `(angtof "90" 0)` → `1.5708` |
| `(distof s [mode])` | `(distof "12.5" 2)` → `12.5` |
| `(read s)` | parses LISP data: `(read "(1 2 3)")` → `(1 2 3)` |
| `(vl-prin1-to-string v)` / `(vl-princ-to-string v)` | value → string (prin1 quotes strings) |
| `(vl-filename-base p)` `(vl-filename-directory p)` `(vl-filename-extension p)` | `"wf1"`, `"C:/x/y"`, `".dwg"` for `"C:/x/y/wf1.dwg"` (verified) |

`itoa` accepts integers only; use `rtos` for reals. `strcat` needs strings — cast with `vl-princ-to-string` or guard with `(if s ...)`.

## 9. Entities: entget / entmake / entmod / entdel

| Function | Purpose |
|---|---|
| `(entget ename [applist])` | DXF association list; `applist` (`'("MYAPP")`) includes xdata; deleted entity → `nil`. |
| `(entmake elist)` / `(entmakex elist)` | Create from DXF list; returns the list (or `nil`) / the new `ENAME` (verified). Code 8 chooses the layer (omitted = current). |
| `(entmod elist)` | Apply a modified `entget` list; pass the whole list with the change substituted. |
| `(entdel ename)` | Delete (call again before commit to undelete). |
| `(entnext [ename])` / `(entlast)` | Next entity (`(entnext)` = first; walks sub-entities) / last main entity created. |
| `(entupd ename)` | Regenerate a modified polyline/block/attribute. |
| `(handent "2CC")` | Entity name from handle string. |
| `(tblsearch "LAYER" "A-WALL")` / `(tblnext "LAYER" T)` | Table record or `nil` / walk a table. Tables: `LAYER LTYPE STYLE DIMSTYLE BLOCK UCS VIEW VPORT APPID MLINESTYLE LAYOUT`. |

Verified `entget` dumps for LINE, LWPOLYLINE, CIRCLE, ARC, ELLIPSE, SPLINE, TEXT, MTEXT, HATCH, INSERT+ATTRIB, DIMENSION, 3DSOLID, table records and dictionaries are in `out/entity_dxf_dump.txt`. Core codes: `0` type, `5` handle, `-1` ename, `330` owner, `8` layer, `6` linetype, `62` colour (256 = ByLayer), `370` lineweight, `10`/`11` points, `40` height/radius, `41`/`42` scale/width/**bulge**, `43` constant width, `50`/`51` angles (degrees for TEXT/INSERT, radians for ARC), `1` text, `2` name, `7` style, `70` flags (bit 1 = closed), `90` vertex count, `38` elevation, `210` extrusion, `100` subclass marker (required when hand-building LWPOLYLINE/LAYER/STYLE lists), `67`/`410` paper flag/layout, `-3` xdata.

Behaviours that matter:

- `entmod` keeps entity identity: start from `(entget e)` and `subst` the changed pair (`subst` replaces **all** equal items — target a unique pair such as `(assoc 11 d)`). Handle (`5`) and owner (`330`) cannot change. After editing polyline vertices or a block, call `(entupd ename)`.
- Layers created with `entmake` (verified): `'((0 . "LAYER") (100 . "AcDbSymbolTableRecord") (100 . "AcDbLayerTableRecord") (2 . "GRID") (70 . 0) (62 . 3) (6 . "Continuous"))`. Linetypes need a dash spec — use `-LINETYPE`/`-LAYER` via `vl-cmdf` instead.
- `-BLOCK` erases the source objects; `OOPS` restores them (verified). `entmake` returns `nil` if a required code is missing or the layer/style/linetype/block does not exist yet — create tables first.

## 10. Selection sets

```lisp
(ssget "_X" '((0 . "LINE") (8 . "A-WALL")))            ; all LINEs on layer A-WALL
(ssget "_X" '((0 . "LINE,ARC,CIRCLE")))                ; comma = OR inside one code
(ssget "_X" '((-4 . "<OR") (0 . "LINE") (0 . "CIRCLE") (-4 . "OR>")))   ; explicit OR
(ssget "_X" '((-4 . "<AND") (0 . "LINE") (8 . "0") (-4 . "AND>")))      ; explicit AND
(ssget "_X" '((0 . "CIRCLE") (-4 . ">") (40 . 5.0)))    ; relational test on the next group
(ssget "_X" '((0 . "~TEXT,MTEXT")))                     ; ~ = not
```

| Mode | Meaning |
|---|---|
| `"X"` | entire database, all layouts — the only reliable mode in scripts/console |
| `"A"` | all objects in the current space (verified) |
| `"L"` / `"P"` / `"I"` | last object created / previous set / implied pickfirst set |
| `"W"` / `"C"` | window / crossing with two corners: `(ssget "_W" '(0 0) '(100 100) '((0 . "LINE")))` |

- Pairs are ANDed. String codes take `,` (OR), `~` (negation), wildcards `* ? #`; `-4` operators nest: `<OR … OR>`, `<AND … AND>`, `<NOT … NOT>`, `<XOR … XOR>`; relational operators `"<" "<=" ">" ">=" "!=" "=="` apply to the group after them.
- **`ssget` returns `nil` when nothing matches**; `(sslength nil)` throws `bad argument type: lselsetp nil` (verified). Always `(if (setq ss (ssget ...)) ...)`.
- `sslength`, `ssname` (0-based), `ssadd`, `ssdel`, `ssmemb` (ename or nil), `ssgetfirst`/`sssetfirst` (grips; `(ssgetfirst)` returns `nil` in the core console — verified; `(sssetfirst nil nil)` clears). `ssdel` shifts indices — collect enames first or iterate from the end.
- `ssget "_X"` returns main entities only: WF1 had 28 entities via `entnext` (including `ATTRIB`/`SEQEND`) but 24 via `(ssget "_X")`.

## 11. XDATA, dictionaries, symbol tables

```lisp
(regapp "ACME_TAG")                                    ; register the application name
(entmod (append (entget e) '((-3 ("ACME_TAG" (1000 . "tag-001") (1070 . 7))))))
(cdr (assoc -3 (entget e '("ACME_TAG"))))              ; (("ACME_TAG" (1000 . "tag-001") (1070 . 7)))
```

XDATA codes: `1000` string · `1001` app name · `1002` `"{"`/`"}"` nesting · `1003` layer · `1004` binary chunk · `1010` point · `1011`–`1013` vector · `1040` real · `1041` distance · `1042` scale · `1070` 16-bit int · `1071` 32-bit int. Only registered app names are kept; remove by re-sending the `-3` list without that app.

Dictionaries: `(namedobjdict)` → root ename; `(dictsearch dict key)` → entry DXF list (`-1` = ename); `(dictadd dict key ename)` adds; `(dictnext dict [ename])` walks. Verified: `dictsearch` of `"ACAD_GROUP"` returns a `DICTIONARY`; `dictadd` of a new dictionary built with `entmakex` succeeds.

## 12. Error handling

```lisp
(defun c:SAFE (/ olderr)
  (setq olderr *error*)
  (defun *error* (msg)
    (if (and msg (not (wcmatch (strcase msg) "*BREAK*,*CANCEL*,*EXIT*")))
      (princ (strcat "\nError: " msg)))
    (if *log* (progn (close *log*) (setq *log* nil)))   ; release resources
    (setq *error* olderr) (princ))
  ...)
```

| Tool | Use |
|---|---|
| `*error*` | Called with the error string on an unhandled error; restore the previous handler and clean up (files, undo marks) inside it. |
| `(vl-catch-all-apply 'fn arglist)` | Catch errors: returns the value or an error object — `(vl-catch-all-apply '/ '(1 0))`; wrap any expression with `(vl-catch-all-apply '(lambda () ...) nil)`. |
| `vl-catch-all-error-p` / `vl-catch-all-error-message` | Test the object / get `"divide by zero"` (verified). |
| `(vl-exit-with-error msg)` | Raise an error from inside a protected call. |
| `exit` / `quit` | Abort the running LISP function. |
| `ERRNO` | Last I/O error code. |

`vl-catch-all-apply` does not trap every failure mode of `command`/`vl-cmdf`; use `vl-cmdf`'s `T`/`nil` return as the outer guard — that is how the workflow scripts log `=> OK / FAIL`.

## 13. Loading and startup

| Mechanism | Behaviour |
|---|---|
| `(load "C:/tools/mytool.lsp")` / `(load "mytool")` | Load now (full path, or name searched in current folder then support path); prints the last value. |
| `(autoload "TOOLS" '("GRID" "TAG"))` | Registers stubs; loads on first use. |
| `(vl-load-com)` | Initialises ActiveX (`vla-`, `vlax-`, `vlr-`); call at the top of any file that uses them. |
| `acad.lsp` / `acaddoc.lsp` | Once per session (every drawing when `ACADLSPASDOC` = 1) / every drawing opened. `.mnl` files load with the menu/CUIx. |
| `S::STARTUP` | `(defun S::STARTUP () ...)` in acad.lsp/acaddoc.lsp runs after the drawing is initialised. |
| `APPLOAD` / Startup Suite | GUI dialog (`scriptable = NO`). |
| `SECURELOAD`, `TRUSTEDPATHS` | With `SECURELOAD` = 1, loading from untrusted paths prompts; the probe harness sets `(setvar "SECURELOAD" 0)` first (default in the probe env: 0). |
| `(vl-list-loaded-vlx)` | Lists loaded VLX files; `nil` in a fresh console (verified). |

## 14. command vs command-s vs vl-cmdf

| Call | Behaviour |
|---|---|
| `(command "_.LINE" "0,0" "10,0" "")` | Classic runner; arguments evaluated one at a time; supports `pause` for live input; returns the last result (usually `nil`). Works in console (verified). |
| `(command-s "_.LINE" "0,0" "10,0" "")` | Synchronous variant: evaluates all arguments first; for reactors and state-dependent calls; no `pause`. Works in console (verified). |
| `(vl-cmdf "_.LINE" "0,0" "10,0" "")` | Used by all verified workflow scripts. Evaluates arguments up front and returns **T if the command completed, nil if it failed/cancelled** — the basis of the `_t label result` logger. No `pause`. |

Rules: prefix names with `_.` (`"_.LINE"`, `"_.-LAYER"`) and keywords with `_` (`"_M"`, `"_S"`, `"_C"`, `"_LW"`); finish commands with the right number of `""`; pass selection sets or enames directly to "Select objects" prompts (verified with `SUBTRACT`, `LOFT`, `EXTRUDE`, `REVOLVE`, `SLICE`, `MASSPROP`); switch off snaps/dynamic input/dialogs first; `SAVEAS` wants the format first: `(vl-cmdf "_.SAVEAS" "2018" "C:/path/out.dwg")`; `-HATCH` is `"P" pattern scale angle "S" selection "" ""`.

## 15. Files, environment, blackboard

| Function | Notes |
|---|---|
| `(open path mode)` / `(close f)` / `(read-line f)` / `(write-line s f)` | modes `"r"` `"w"` `"a"`; line I/O (`read-char`/`write-char` for chars). |
| `(findfile path)` | resolved path or `nil` — **there is no `vl-file-exists-p`** (verified: `no function definition`). |
| `(vl-file-size path)` / `(vl-file-systime path)` | bytes or `nil` / time list. |
| `(vl-file-copy src dst [append])` | copies; returns bytes copied (`5305` in the probe) or `nil`. |
| `(vl-file-rename old new)` / `(vl-file-delete path)` | `T`/`nil` (verified). |
| `(vl-file-directory-p path)` / `(vl-directory-files dir pattern [mode])` | directory test / list (`mode` 1 = files, `-1` = directories). `(vl-mkdir path)` creates one. |
| `(getenv "USERPROFILE")` | environment variable. |
| `(vl-bb-set 'KEY value)` / `(vl-bb-ref 'KEY)` | application-level blackboard shared across documents (verified: 123 round-trip); `(vl-propagate 'var)` copies a variable to every open document. |

Log idiom used by the verified workflows:

```lisp
(setq log (open "C:/work/run.log" "w"))
(defun _l (s) (write-line s log))
(defun _t (label res) (_l (strcat label " => " (if res "OK" "FAIL"))))
(_t "layer A-WALL" (vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" ""))
(close log)
```

## 16. vlax-* and reactors (pointer to file 18)

`vlax-*` is generic ActiveX access, `vla-*` the generated property/method wrappers, `vlr-*` reactors. Verified `SUBR`s in the core console: `vlax-tmatrix`, `vlax-3d-point`, `vlax-make-safearray`, `vlax-safearray-fill`, `vlax-safearray->list`, `vlax-variant-value`, `vlr-command-reactor`, `vlr-editor-reactor`, `vlr-reactors`. Drawing-level ActiveX is not available in accoreconsole (file 18).

```lisp
(defun my-cmd-cb (reactor cmdname)
  (if (= (strcase cmdname) "LINE") (princ "\n[reactor] LINE started")))
(setq *cmd-r* (vlr-command-reactor nil '((:vlr-commandWillStart . my-cmd-cb))))
(vlr-remove *cmd-r*)                       ; stop it
```

Keep callbacks tiny; never start an interactive command inside a command reactor — set a flag or use `command-s`.

## 17. Ten verified examples

All ten ran in the AutoCAD 2026 core console (`probe/ex17_examples.lsp`); verified outputs are listed after the examples.

**1. Draw with `entmake` (lines + closed lightweight polyline).**
```lisp
(defun c:EX1 (/ e)
  (entmake '((0 . "LINE") (8 . "0") (10 0.0 0.0 0.0) (11 100.0 0.0 0.0)))
  (entmake '((0 . "LINE") (8 . "0") (10 100.0 0.0 0.0) (11 100.0 60.0 0.0)))
  (entmake '((0 . "LWPOLYLINE") (100 . "AcDbEntity") (100 . "AcDbPolyline")
             (90 . 4) (70 . 1) (43 . 0.0)
             (10 10.0 10.0) (10 90.0 10.0) (10 90.0 50.0) (10 10.0 50.0)))
  (princ))
```

**2. Create layers and set the current one.**
```lisp
(defun c:EX2 ()
  (vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" "_LW" "0.50" "A-WALL" "")
  (vl-cmdf "_.-LAYER" "_M" "A-TEXT" "_C" "2" "A-TEXT" "")
  (vl-cmdf "_.-LAYER" "_S" "A-WALL" "")
  (princ))
```

**3. Single-line text and its measured width.**
```lisp
(defun c:EX3 (/ box)
  (entmake (list '(0 . "TEXT") '(8 . "A-TEXT") (cons 10 (list 10.0 80.0 0.0))
                 (cons 40 5.0) '(7 . "Standard") (cons 1 "PLAN 1:50")))
  (setq box (textbox (entget (entlast))))
  (princ (strcat "\nText width = " (rtos (- (car (cadr box)) (car (car box))) 2 2)))
  (princ))
```

**4. Define a block and insert it twice (no attributes).**
```lisp
(defun c:EX4 (/ ss)
  (setq ss (ssadd))
  (entmake '((0 . "CIRCLE") (10 0.0 0.0 0.0) (40 . 1.0)))
  (ssadd (entlast) ss)
  (entmake '((0 . "LINE") (10 -1.5 0.0 0.0) (11 1.5 0.0 0.0)))
  (ssadd (entlast) ss)
  (vl-cmdf "_.-BLOCK" "TAG" "0,0" ss "")
  (vl-cmdf "_.-INSERT" "TAG" "20,20" "1" "1" "0")
  (vl-cmdf "_.-INSERT" "TAG" "50,20" "2" "2" "0")
  (princ))
```

**5. Walk the database with `entnext`.**
```lisp
(defun c:EX5 (/ e d n lines total)
  (setq e (entnext) n 0 lines 0 total 0.0)
  (while e
    (setq d (entget e) n (1+ n))
    (if (= "LINE" (cdr (assoc 0 d)))
      (setq lines (1+ lines) total (+ total (distance (cdr (assoc 10 d)) (cdr (assoc 11 d))))))
    (setq e (entnext e)))
  (princ (strcat "\nentities=" (itoa n) " lines=" (itoa lines) " total len=" (rtos total 2 2)))
  (princ))
```

**6. Filtered selection set (type + layer).**
```lisp
(defun c:EX6 (/ ss i d total)
  (if (setq ss (ssget "_X" '((0 . "LINE") (8 . "0"))))
    (progn
      (setq i 0 total 0.0)
      (repeat (sslength ss)
        (setq d (entget (ssname ss i))
              total (+ total (distance (cdr (assoc 10 d)) (cdr (assoc 11 d))))
              i (1+ i)))
      (princ (strcat "\n" (itoa i) " lines on layer 0, total " (rtos total 2 2))))
    (princ "\nNo lines found."))
  (princ))
```

**7. Export data to a CSV file.**
```lisp
(defun c:EX7 (/ ss f i d p q)
  (setq f (open "C:/ProgramData/hermes/autocad/probe/lines.csv" "w"))
  (write-line "handle,layer,x1,y1,x2,y2" f)
  (if (setq ss (ssget "_X" '((0 . "LINE"))))
    (progn
      (setq i 0)
      (repeat (sslength ss)
        (setq d (entget (ssname ss i)) p (cdr (assoc 10 d)) q (cdr (assoc 11 d)))
        (write-line (strcat (cdr (assoc 5 d)) "," (cdr (assoc 8 d)) ","
                            (rtos (car p) 2 3) "," (rtos (cadr p) 2 3) ","
                            (rtos (car q) 2 3) "," (rtos (cadr q) 2 3)) f)
        (setq i (1+ i)))))
  (close f)
  (princ))
```

**8. Grid of circles: layer record + nested `while` loops.**
```lisp
(defun c:EX8 (/ row col x y)
  (entmake '((0 . "LAYER") (100 . "AcDbSymbolTableRecord") (100 . "AcDbLayerTableRecord")
             (2 . "GRID") (70 . 0) (62 . 3) (6 . "Continuous")))
  (setq row 0)
  (while (< row 4)
    (setq col 0)
    (while (< col 5)
      (setq x (+ 50 (* col 50))
            y (+ 50 (* row 50)))
      (entmake (list '(0 . "CIRCLE") '(8 . "GRID") (cons 10 (list x y 0.0)) '(40 . 10.0)))
      (setq col (1+ col)))
    (setq row (1+ row)))
  (princ (strcat "\ncircles on GRID: "
                 (itoa (sslength (ssget "_X" '((0 . "CIRCLE") (8 . "GRID")))))))
  (princ))
```

**9. Modify entities in bulk with `entmod` (every TEXT on A-TEXT up 5).**
```lisp
(defun c:EX9 (/ ss i e d p)
  (if (setq ss (ssget "_X" '((0 . "TEXT") (8 . "A-TEXT"))))
    (progn
      (setq i 0)
      (repeat (sslength ss)
        (setq e (ssname ss i)
              d (entget e)
              p (cdr (assoc 10 d)))
        (entmod (subst (cons 10 (mapcar '+ p '(0.0 5.0 0.0))) (assoc 10 d) d))
        (setq i (1+ i)))))
  (princ))
```

**10. Attach and read back xdata.**
```lisp
(defun c:EX10 (/ e)
  (regapp "ACME_TAG")
  (setq e (entlast))
  (entmod (append (entget e) '((-3 ("ACME_TAG" (1000 . "tag-001") (1070 . 7))))))
  (princ (strcat "\nxdata: "
                 (vl-prin1-to-string (cdr (assoc -3 (entget e '("ACME_TAG")))))))
  (princ))
```

Verified outputs of that run: EX1 → 3 entities; EX2 → A-WALL created, CLAYER = A-WALL; EX3 → `Text width = 32.91`; EX4 → block TAG defined, last entity INSERT; EX5 → `entities=6 lines=2 total len=160`; EX6 → `2 lines on layer 0, total 160`; EX7 → 63-byte CSV with both lines; EX8 → `circles on GRID: 20`; EX9 → text insertion point `(10.0 80.0 0.0)` → `(10.0 85.0 0.0)`; EX10 → xdata `(("ACME_TAG" (1000 . "tag-001") (1070 . 7)))`.

One more verified idiom — text find/replace without `-FIND` (which accoreconsole lacks):

```lisp
;; c:REPLACE: works in accoreconsole
(defun c:REPLACE (old new / ss i e d s)
  (if (setq ss (ssget "_X" '((0 . "TEXT,MTEXT"))))
    (progn
      (setq i 0)
      (repeat (sslength ss)
        (setq e (ssname ss i) d (entget e) s (cdr (assoc 1 d)))
        (if (vl-string-search old s)
          (entmod (subst (cons 1 (vl-string-subst new old s)) (assoc 1 d) d)))
        (setq i (1+ i)))))
  (princ))
;; verified: "LIVING ROOM 24 m2" → "LIVING ROOM 26 m2" with (c:REPLACE "24" "26")
```

## 18. Gotchas and troubleshooting

| Symptom / error | Cause and fix |
|---|---|
| `no function definition: EX1` | You defined `c:EX1` (a command): call `(c:EX1)` from LISP, or `EX1` at the prompt (hit in the probe run). |
| `bad argument type: lselsetp nil` | A `ssget` returned `nil` and went into `sslength`/`ssname`. Guard with `(if (setq ss ...))`. |
| `entmake` → `nil` / `entmod` → `nil` / `bad DXF group` | Required code or table missing / list not from `entget` or `-1`/`330`/`5` altered / wrong group-code type or missing `100` subclass marker. |
| `no function definition: VL-FILE-EXISTS-P` | It does not exist; use `findfile`. |
| `(/ 7 2)` → `3` | Integer division; use `(/ 7 2.0)`. |
| `vl-sort` dropped duplicates | By design; use `vl-sort-i` or `(vl-sort lst '<=)`. |
| `vl-cmdf` returns `nil`, nothing drawn | Wrong prompt sequence (missing `""`), command absent from accoreconsole, or a dialog swallowed input (set `FILEDIA`/`CMDDIA`/`ATTDIA` 0). `wcmatch` is case-sensitive — `strcase` both sides. |
| Prompt echoes a value after a `c:` function; a "local" keeps its value between runs | End with `(princ)`; declare the variable after `/` (otherwise it is global). |
| `VLA-OBJECT nil` from ActiveX calls in console | Drawing-level ActiveX unavailable there — file 18. |

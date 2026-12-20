# Automation — Scripts, Macros, Action Recorder and Batch Processing

How to automate AutoCAD 2026 without touching a mouse: `.scr` scripts, script+LISP hybrids, command-line switches, `accoreconsole.exe` batch runs, Action Recorder, CUI macros and DIESEL, tool palettes, and the command-line notes for `-PLOT`, `-PUBLISH`, `-FIND` and friends.

## 0. The automation ladder

| Tool | File / trigger | Logic | Core console (headless) | Best for |
|---|---|---|---|---|
| Script | `.scr` via `SCRIPT` / `/s` | none — literal keystrokes | **yes** (verified) | fixed command sequences, plotting, housekeeping |
| Script + AutoLISP | `.scr` lines starting with `(` | full AutoLISP | **yes** (verified) | robust jobs: checks, logs, loops — the recommended batch form |
| AutoLISP only | `.lsp`, `c:` command | full | **yes** (verified) | everything programmable; file 17 |
| Action macro | `.actm`, Action Recorder | recorded keystrokes + input stops | **no** (commands absent, verified) | GUI users recording repetitive clicks |
| CUI macro | CUI editor: macros, buttons, menus, shortcuts | DIESEL `$M=` + `^C^C` | GUI only | one-click command toggles |
| Tool palette tool | `TOOLPALETTES` | command string or object | **no** (absent, verified) | reusable command/block/property tools |
| Batch run | one `accoreconsole.exe` process per drawing | script/LISP per drawing | — | hundreds of drawings, CI-like runs |
| Batch publish | `-PUBLISH` with a sheet list (`.dsd`) | none | **yes** (present, verified) | multi-sheet PDF/DWF sets |

## 1. Script files (`.scr`) — the rules

A script is a plain-text file of command-line keystrokes, one prompt answer per line, saved with the `.scr` extension (ASCII/ANSI, no BOM).

| Rule | Detail |
|---|---|
| Space, blank line, newline = Enter | Tokens on a line are submitted as separate Enters (`-LAYER M WALL C 7 WALL` = typing `-LAYER`, `M`, `WALL`, …); an empty line sends one Enter to end a repeating prompt; every line ends with an Enter, so a trailing space is an *extra* Enter. |
| Comments | A line starting with `;` is ignored (verified). |
| Keywords / commands | Option letters only, prefixed `_` (`_M`, `_S`); use the command-line form with `_.`: `_.-LAYER` not `LAYER`, `_.-INSERT` not `INSERT`, `_.-PLOT` not `PLOT`, `_.-HATCH` not `HATCH`. |
| Coordinates | `x,y`; `@dx,dy` relative; `@dist<angle` polar; `#x,y` absolute. Set `OSMODE 0` and `DYNMODE 0` first. |
| Paths | Forward slashes; quote names with spaces (`"C:/My Drawings/a.dwg"`) — unquoted spaces act as Enters. |
| End of file | Final newline; batch scripts end with `QUIT` + `Y` (or `QSAVE`/`CLOSE`). |
| No logic | No loops/conditionals/variables — switch to LISP (§3) when a script needs "if" or "repeat". |

Verified script run (core console, `out/scr_syntax.out`):

```
; comment line inside script
OSMODE 0
LINE 0,0 100,0

CIRCLE 50,25 10
-LAYER M A C 1 A

DELAY 100
QUIT
Y
```

The comment was skipped; the blank line ended `LINE` at "Specify next point or [Undo]:"; the `-LAYER` line was consumed token by token (`M` → name `A` → `C` → colour `1` → `A`) and the blank line closed `-LAYER`; `DELAY 100` waited. Result: 2 entities, layer `A` created.

**Dialogs off — system variables that make or break scripts:**

| Sysvar | Set to | Why |
|---|---|---|
| `FILEDIA` | `0` | File dialogs off: `SCRIPT`, `OPEN`, `SAVEAS`, `DXFOUT`, `EXPORT`, `WBLOCK` take names at the prompt. GUI default 1 (the core-console probe env already reads 0). |
| `CMDDIA` / `ATTDIA` | `0` | Plot/Hatch dialogs off (mandatory for `-PLOT`); attribute values at the prompt during `-INSERT` with `ATTREQ 1`. |
| `EXPERT` / `BACKGROUNDPLOT` / `SECURELOAD` / `CMDECHO` | `1`–`5` / `0` / `0` / `0` | Fewer "already exists?" confirmations / plot finishes before the next line / `(load …)` reads LISP from the work folder without a security prompt / command echoes off. |

Put them at the top of every script **as LISP lines** (state-independent): `(setvar "SECURELOAD" 0)` `(setvar "FILEDIA" 0)` `(setvar "CMDDIA" 0)` `(setvar "ATTDIA" 0)` `(setvar "CMDECHO" 0)`.

## 2. Running and nesting scripts

| Action | How |
|---|---|
| Run a script | `SCRIPT` (alias `SCR`); with `FILEDIA` 0 the prompt is `Enter script file name <E:\AutoCAD 2026\UserDataCache\en-us\Template\acadiso.scr>:` (verified). GUI: Manage tab → Applications → Run Script, or drag the `.scr` onto the drawing. |
| Run a script from the command line / another script | `SCRIPTCALL` then the filename (verified in the core console: `_SCRIPTCALL`). |
| SCRIPT inside a running SCRIPT | Worked in the core console (verified): the inner script executed and the outer one resumed. Prefer `SCRIPTCALL` for nesting. |
| Pacing | `DELAY <ms>` — a timed pause; works in scripts and in the console (verified: `DELAY 100`). GUI only in effect, harmless headless. |
| Cancel mid-script | A stray `^C` in the text (or Esc in the GUI) aborts the rest of the script. |
| Failure behaviour | A wrong line does **not** stop a script; the next line answers the wrong prompt and errors cascade. The transcript is the only diagnostic — run new scripts in `accoreconsole` first. |

## 3. Script + AutoLISP: the robust pattern

Any script line that starts with `(` is evaluated as AutoLISP. This turns a fragile keystroke list into a program: set variables, load a library, call one command with arguments, exit.

```
(setvar "SECURELOAD" 0)
(setvar "FILEDIA" 0)
(setvar "CMDDIA" 0)
(setvar "ATTDIA" 0)
(load "C:/tools/job.lsp")
(c:JOB "C:/work/out/sheet.pdf")
QUIT
Y
```

- Keep each LISP expression on **one** line in a `.scr` — a script line is read and evaluated as a unit.
- The LISP function returns; the script continues to `QUIT`/`Y` which discards nothing if the job already saved (`SAVEAS`/`QSAVE`), or use `CLOSE` after a save.
- `(c:JOB "arg")` lets the generated script carry per-drawing data (paths, IDs) without touching the LISP file.
- Prefer `vl-cmdf` inside the job: it returns `T`/`nil`, which the logging helper turns into `OK`/`FAIL` (file 17 §14).
- The probe harness (`runconsole.py`) is exactly this pattern: it writes `(setvar "SECURELOAD" 0)` + optional `(load …)` + the lines + `QUIT`/`Y` into a `.scr` and passes it with `/s`.

## 4. Three verified workflow scripts

All three ran end-to-end in `accoreconsole.exe` (`out/wf1.log`–`wf3.log`, sources `probe/wf1.lsp`–`wf3.lsp`); each step is a `vl-cmdf` call wrapped in a `_t label result` logger — 43 `OK`, 0 `FAIL` in WF1.

| Script | Template | What it proves | Result |
|---|---|---|---|
| **WF1** — 2D drawing from scratch | `acadiso.dwt` (mm, INSUNITS 4) | `-LINETYPE` load → 7 `-LAYER` make/colour/ltype/lweight calls → `RECTANG`+`OFFSET` → `LINE` `ARC` `CIRCLE` `PLINE` `ELLIPSE` `POLYGON` `SPLINE` `DONUT` `XLINE` `POINT` → `-TEXT`/`-MTEXT` → `-HATCH` (P ANSI31 40 0 S \<ent\>) → `-DIMSTYLE` save `ARCH-MM` + `DIMLINEAR`/`DIMCONTINUE`/`DIMALIGNED` → `REVCLOUD` → `-ATTDEF`/`-BLOCK`/`-INSERT` with attribute → `SAVEAS 2018` | DWG 39,569 bytes; 28 entities via `entnext` (24 via `ssget "_X"` — `ATTRIB`/`SEQEND` are sub-entities); `DWGNAME=wf1.dwg` |
| **WF2** — layout + plot | opens `wf1.dwg` | `TILEMODE 0` → `-LAYOUT _R Layout1 SHEET-A4` → `MVIEW 15,25 282,195` → `MSPACE` → `ZOOM 1/50XP` → `PSPACE` (vp DXF 41=170, 45=8500 → scale 50) → border/title `-TEXT` → `-PLOT` to `DWG To PDF.pc3` + `monochrome.ctb` → `SAVEAS` | PDF 96,931 bytes + wf2.dwg |
| **WF3** — 3D solids | `acadiso3D.dwt` | `BOX` + `CYLINDER` + `SUBTRACT`; closed `PLINE` + `EXTRUDE`; two `CIRCLE`s at `ELEVATION` 0 / 800 + `LOFT`; `LINE` + `CIRCLE` + `SWEEP`; closed profile + `REVOLVE`; `SLICE _XY`; `-VPOINT 1,-1,1`; `ZOOM E`; `MASSPROP`; `SAVEAS` | 5 solids, 6 entities total |

**Reusable job template** (distilled from `wf1.lsp`; every step logs, the command returns `T`/`nil`):

```lisp
(defun _wf_log (s) (write-line s *wf*))
(defun _wf_t (label res) (_wf_log (strcat label " => " (if res "OK" "FAIL"))) res)

(defun c:JOB (/ *wf* ss)
  (setq *wf* (open "C:/work/out/job.log" "w"))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "DYNMODE" 0)
  (setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "ATTDIA" 0) (setvar "ATTREQ" 1)
  (_wf_t "layer" (vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" "_LW" "0.50" "A-WALL" ""))
  (_wf_t "set layer" (vl-cmdf "_.-LAYER" "_S" "A-WALL" ""))
  (_wf_t "rect" (vl-cmdf "_.RECTANG" "0,0" "8000,6000"))
  (_wf_t "text" (vl-cmdf "_.-TEXT" "1000,2600" "250" "0" "LIVING ROOM 24 m2"))
  (_wf_t "saveas" (vl-cmdf "_.SAVEAS" "2018" "C:/work/out/job.dwg"))
  (_wf_log (strcat "entities=" (if (ssget "_X") (itoa (sslength (ssget "_X"))) "0")))
  (close *wf*)
  (princ "\nJOB done\n") (princ))
```

## 5. Command-line switches

### 5.1 `acad.exe` (full GUI)

`acad.exe` takes a drawing name plus startup switches. Switch names found as strings in `acad.exe` on this install: `nologo`, `ld`, `safemode`, `print`, `automation`, `embedding`, `noxref`, `product`, `language`, `pl`, `previous`. The classic single-letter switches `/b`, `/s`, `/t`, `/p` are documented AutoCAD switches but were **not exercised** here (no GUI instance was launched in the probes).

| Switch | Effect (documented startup-switch behaviour) |
|---|---|
| `acad.exe "C:/work/a.dwg"` | Open that drawing. |
| `/t template.dwt` | New drawing from the template. |
| `/s script.scr` / `/b script.scr` | Run the script at startup (batch form; end the script with `QUIT`/`CLOSE` so the process exits). |
| `/nologo` / `/safemode` | Skip the splash / start without customizations. |
| `/ld <file>` | Load a customization (CUIx) at startup. |
| `/p <profile>` | Named user profile. |
| `/product ACAD` `/language "en-US"` | Product + UI language, as passed by the Start-menu shortcut. |
| `/pl`, `/print`, `/automation`, `/embedding`, `/noxref`, `/previous` | Specialised (plot/print, COM automation, OLE embedding, skip xref resolution, reopen previous). |

Shortcut target: `"E:\AutoCAD 2026\acad.exe" /product ACAD /language "en-US" /nologo`. For unattended work use `accoreconsole.exe` instead.

### 5.2 `accoreconsole.exe` (headless)

```
AcCoreConsole.exe [/i <input dwg>] /s <script> [/product <product>] [/l <language>]
                  [/isolate <userid> <userDataFolder>] [/readonly] [/p[rofile] <profile>]
                  [/loadmodule <module>] [/supportfilesmap <supportfilesmap file path>]
Example: AcCoreConsole.exe /i 8th_floor.dwg /s test.scr /l en-US
```

`/i` takes the input drawing **or a `.dwt` template** (what this host's harness passes: `acadiso.dwt` → clean metric drawing); `/s` the script run after loading; `/l en-US` the prompt language; optional `/product`, `/isolate <userid> <folder>`, `/p <profile>`, `/readonly`, `/loadmodule`.

Command line used for every verified workflow here:

```
"E:/AutoCAD 2026/accoreconsole.exe" /i "E:/AutoCAD 2026/UserDataCache/en-us/Template/acadiso.dwt" /s "C:/ProgramData/hermes/autocad/out/wf1.scr" /l en-US
```

## 6. accoreconsole.exe on this host

- Engine **W.60.0.0** at `E:/AutoCAD 2026/accoreconsole.exe`; templates `E:/AutoCAD 2026/UserDataCache/en-us/Template/acadiso.dwt` (metric) and `acad.dwt` (imperial).
- **Verified working headless:** entities/tables via `vl-cmdf`/`entmake`, layers, linetypes, dims, blocks+attributes, layouts/viewports/`-PLOT` → PDF, 3D solids, `SAVEAS`, `ssget "_X"`, `DXFOUT`, `AUDIT`, `QSAVE`, `DELAY`, `OOPS`, `UNDO`, `LOGFILEON`, file I/O, LISP logging.
- **Present headless** (`(getcname …)` probe): `SCRIPT`, `SCRIPTCALL`, `-PLOT`, `PUBLISH`/`-PUBLISH`, `SAVEAS`, `QSAVE`, `DXFOUT`, `EXPORTPDF`, `WBLOCK`/`-WBLOCK`, `AUDIT`, `DELAY`, `OOPS`, `UNDO`, `LOGFILEON`, `TEXTSCR`, `AUTOPUBLISH`, `SHELL`.
- **Absent headless** (`getcname` → `nil`): point-pick input, `PURGE`/`-PURGE`, `-FIND`/`FIND`, `-BSEARCH`/`-BCONVERT`/`-BREPLACE`, `ACTRECORD`/`ACTSTOP`, `TOOLPALETTES`, `CUSTOMIZE`, `CUI`, `-MENU`/`MENULOAD`, `VLISP`, `ETRANSMIT`, `SHEETSET`, and LISP `STARTAPP` (`(type startapp)` → `nil`). Some GUI commands report present but cannot finish without a pick — check `data/commands.tsv` column `console`.
- **Output is UTF-16LE:** stdout redirected to a file (`.out`) is UTF-16LE. `cmd.exe` `> log.txt` therefore writes UTF-16LE; decode with `decode("utf-16le", errors="replace")` or `iconv -f UTF-16LE -t UTF-8` before grepping.
- **Exit code is 0 even when commands failed** (e.g. `no function definition: EX1`) — judge success from the transcript or the LISP log, not `ERRORLEVEL`.
- **Startup alert:** a locked template prints `AutoCAD Alert … is currently in use or is read-only. … >>>Responding: Yes.` and continues — harmless.
- **Hang risk:** re-prompting commands (e.g. `-PUBLISH` with a missing sheet list) block forever; wrap runs in a timeout + `taskkill /F /T /PID <pid>`.
- **No picks:** select with `ssget "_X"` filters or enames; 3D commands want 2D points with `ELEVATION` for Z (WF3).

The harness (`runconsole.py`) is one paragraph: write `name.scr` = `(setvar "SECURELOAD" 0)` + optional `(load …)` + lines + `QUIT` + `Y`; run `[EXE, "/i", template, "/s", scr, "/l", "en-US"]` with stdout to `name.out`; wait with timeout, `taskkill /F /T /PID` on expiry; decode `name.out` as UTF-16LE into `name.out.txt`.

## 7. Batch processing patterns

**A. One process per drawing, driven from Python** (the pattern behind `runconsole.py`; add a worker pool to parallelise):

```python
import subprocess, pathlib
EXE  = r"E:/AutoCAD 2026/accoreconsole.exe"
WORK = pathlib.Path("C:/work")

def run_one(dwg, scr, timeout=300):
    out = WORK / "logs" / (dwg.stem + ".out")
    with open(out, "wb") as fo:
        p = subprocess.Popen([EXE, "/i", str(dwg), "/s", str(scr), "/l", "en-US"],
                             stdout=fo, stderr=subprocess.STDOUT)
        try:
            p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)])
    txt = out.read_bytes().decode("utf-16le", errors="replace")
    return ("JOB_OK" in txt), txt          # sentinel printed by the LISP job

for dwg in sorted((WORK / "drawings").glob("*.dwg")):
    ok, txt = run_one(dwg, WORK / "scripts" / (dwg.stem + ".scr"))
    print(("OK  " if ok else "FAIL"), dwg.name)
```

Per-drawing script, generated from a template (one path per drawing):

```
(setvar "SECURELOAD" 0)
(setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "ATTDIA" 0)
(load "C:/tools/batchjob.lsp")
(c:BATCHONE "C:/work/pdf/PLAN-001.pdf")
(princ "\nJOB_OK\n")
QUIT
Y
```

**B. `cmd.exe` batch loop**

```bat
@echo off
set "CONSOLE=E:\AutoCAD 2026\accoreconsole.exe"
set "SCR=C:\work\scripts\batch.scr"
if not exist "C:\work\logs" mkdir "C:\work\logs"
for %%F in ("C:\work\drawings\*.dwg") do (
  "%CONSOLE%" /i "%%~fF" /s "%SCR%" /l en-US > "C:\work\logs\%%~nF.out" 2>&1
)
```

**C. PowerShell loop with a real timeout**

```powershell
$exe = "E:\AutoCAD 2026\accoreconsole.exe"
Get-ChildItem C:\work\drawings\*.dwg | ForEach-Object {
  $log = "C:\work\logs\$($_.BaseName).out"
  $p = Start-Process -FilePath $exe -NoNewWindow -PassThru -RedirectStandardOutput $log `
       -ArgumentList '/i', $_.FullName, '/s', 'C:\work\scripts\batch.scr', '/l', 'en-US'
  if (-not $p.WaitForExit(300000)) { $p.Kill() }
}
```

**D. One job function, many drawings.** `c:BATCHONE` runs inside each process with the drawing already loaded:

```lisp
(defun c:BATCHONE (pdf / *wf* logpath dwg)
  (setq dwg (getvar "DWGNAME")
        logpath (strcat "C:/work/logs/" (vl-filename-base dwg) ".log")
        *wf* (open logpath "w"))
  (defun _l (s) (write-line s *wf*))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0)
  (if (vl-cmdf "_.AUDIT" "_Y") (_l "audit OK") (_l "audit FAIL"))
  (if (vl-cmdf "_.-PLOT" "_Y" "Layout1" "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)"
               "_M" "_L" "_N" "_L" "1:1" "0,0" "_Y" "monochrome.ctb" "_Y" "_N" "_N" "_N" pdf "_Y" "_Y")
    (_l (strcat "plot OK " pdf)) (_l "plot FAIL"))
  (close *wf*)
  (princ "\nBATCHONE done\n") (princ))
```

Batch checklist: one process per drawing (isolation); always a timeout; judge success from logs/sentinels, never the exit code; validate inputs first (template, sheet list `.dsd`, output folders); pass per-drawing data via the generated script, keep the `.lsp` stable; keep the `*.out` transcripts.

## 8. Action Recorder

Records what you do in the GUI into an **action macro** (`.actm`) that can be played back later.

| Item | Detail |
|---|---|
| Start / stop | `ACTRECORD` (alias `ARR`), `ACTSTOP` (alias `ARS`); also the Record/Stop buttons on the Action Recorder panel. Recording shows a red dot and an **Action Tree** of every action. |
| Saving | Stopping opens the Action Macro dialog: name, description, and playback options (restore view, prompt for user input, close on finish). Files are `.actm` in `%APPDATA%\Autodesk\AutoCAD 2026\R25.1\enu\Support\Actions\` (the folder exists on this host and is empty — no macros recorded). |
| Playback | Action Recorder panel → choose the macro → Play; or the Command Macros palette (`COMMANDMACROS`, 2026). Speed/playback controls are on the panel. |
| Making it reusable | Right-click an action in the Action Tree → **Request User Input** so a pick/point is asked at playback instead of replaying the recorded absolute coordinates; "Insert User Message" adds a prompt. |
| Limits | GUI only — `ACTRECORD`/`ACTSTOP` are absent from accoreconsole (verified). Not every action is recordable (dialog commands, LISP, some picks); coordinates are absolute unless you add user-input stops; `.actm` is not a text format. Anything needing logic, loops, logging or headless runs → LISP (file 17) or script+LISP (§3). |

## 9. CUI command macros and DIESEL

Macros live in the CUI editor (`CUI`): command macros, ribbon/toolbar buttons, pull-down/shortcut menus, keyboard shortcuts, double-click actions. They are stored in the `.cuix`; transfer with `CUIEXPORT` / `CUIIMPORT` / `CUILOAD` / `CUIUNLOAD` (GUI only, absent from the console).

| Element | Meaning |
|---|---|
| `^C^C` | Cancel twice (clears any active command). Every CUI macro starts with it, or `'` for transparent parts. |
| `^B` `^O` `^G` `^E` | Built-in toggles: Snap, Ortho, Grid, Isoplane. |
| `\` | Pause for user input (may be repeated). |
| `;` | Enter inside a macro (ends the current prompt). |
| `_` / `$M=` | Language-independent names (`_LINE`, `_M`) / followed by a DIESEL expression whose result is inserted into the macro. `$P0=` label tricks and `^P` (MENUECHO) are legacy extras. |

Macros from the 2026 `acad.cuix` command list (`data/menu_macros.json`; `^B` `^O` `^G` are Snap/Ortho/Grid):

```
Cancel                ^C^C
Toggle Coords         '_.coords $M=$(if,$(and,$(getvar,coords),2),0,$(+,$(getvar,coords),1))
Toggle Isoplane       ^E
Layer Properties      $M=$(if,$(and,$(>,$(getvar,LayerManagerState),0)),^C^C'_LayerClose,^C^C'_Layer)
Clean Screen          $M=$(if,$(and,$(getvar,CleanScreenState),1),^C^C_CleanScreenOFF,^C^C_CleanScreenON)
Viewports, 1 Viewport ^C^C$M=$(if,$(eq,$(getvar,tilemode),1),^C^C_-vports _si,^C^C_-vports)
```

**DIESEL** is the tiny expression language inside `$M=` (no variables, no loops; reads sysvars, computes text).

| DIESEL | Meaning |
|---|---|
| `$(getvar,name)` / `$(getenv,name)` | system variable (`dwgname`, `clayer`, `cmdnames`, …) / environment variable |
| `$(if,test,then,else)` | conditional (only one branch evaluates); `$(and,…)` `$(or,…)` logic |
| `$(=,a,b)` `$(!=,a,b)` `$(<,a,b)` `$(>,a,b)` | numeric comparison → 1/0 |
| `$(+,a,b)` `$(-,a,b)` `$(*,a,b)` `$(/,a,b)` `$(fix,n)` `$(float,n)` `$(abs,n)` | arithmetic |
| `$(substr,s,start,len)` `$(strlen,s)` `$(rtos,n,mode,prec)` `$(angtos,…)` `$(cvunit,v,from,to)` | string and number conversion |

Examples: `$M=$(/,25,2)` → `12.5`; `$M=$(getvar,dwgname)` → drawing name; the Toggle Coords macro reads `coords`, tests bit 2 with `$(and,…)` and emits `0` or `coords+1`. Outside macros, `MODEMACRO` puts a DIESEL string on the status bar (`'MODEMACRO` works mid-command); DIESEL also drives field expressions.

When you need variables, loops or logs, write a `c:` AutoLISP command and let the macro be just `^C^C(c:MYCMD)`.

## 10. Tool palettes

| Item | Detail |
|---|---|
| Show/hide | `TOOLPALETTES` (alias `TP`), `TOOLPALETTESCLOSE`; `CUSTOMIZE` opens Customize Tool Palettes. All GUI-only (verified: absent from accoreconsole). |
| Storage | Per-user catalog `%APPDATA%\Autodesk\AutoCAD 2026\R25.1\enu\Support\ToolPalette\AcTpCatalog.atc` (exists on this host) plus per-palette files; a shared network catalog folder can be set in Options. |
| Making tools | Drag drawing objects onto a palette; or palette right-click → Create Tool / paste; or drag commands/blocks from the CUI/DesignCenter; every tool has Properties (Command string, layer, scale, block name…). |
| Command tools | The **Command string** uses the same macro syntax: `^C^C` prefix, keywords with `_`, `;` as Enter, `$M=` DIESEL allowed — e.g. `^C^C_.-layer;_M;A-WALL;_C;7;A-WALL;;`. |
| Other tool types | Block insert tools (preset scale/rotation/layer), property tools (apply colour/layer/linetype to picked objects), hatch tools (pattern+scale), command tools, .NET/image tools. Share via right-click Export/Import (`.xtp`) or a network palette folder. |
| Headless | Not available in accoreconsole; express the same work as `-LAYER`/`-INSERT`/`-HATCH` commands. |

## 11. Shell and STARTAPP from LISP

`startapp` launches an external Windows program from AutoLISP (GUI AutoCAD):

```lisp
(startapp "notepad.exe" "C:/work/out/job.log")          ; open a log
(startapp "explorer.exe" "C:/work/out")                 ; open a folder
(startapp "E:/AutoCAD 2026/accoreconsole.exe"           ; launch a headless run
          "/i C:/work/a.dwg /s C:/work/a.scr /l en-US")
```

- First argument: executable; second: command-line string (single string).
- **Verified: `startapp` is not defined in accoreconsole** (`(type startapp)` → `nil`). The `SHELL` command does exist there (`(getcname "SHELL")` → `"_SHELL"`), but to run external tools in a headless pipeline use the Python/`cmd`/PowerShell wrappers of §7 instead.
- Environment strings: `(getenv "USERPROFILE")`, `(getenv "TEMP")`, `(getenv "COMSPEC")`.
- Security: anything launched from LISP runs with the user's rights; `SECURELOAD`/`TRUSTEDPATHS` govern loading the LISP itself.

## 12. Command-line notes: `-PLOT`, `-PUBLISH`, `-FIND`, `-BSEARCH`, `-BCONVERT`, …

| Command | In accoreconsole? (verified) | Notes |
|---|---|---|
| `-PLOT` | yes (`_-PLOT`) | Full prompt chain — below. All settings are prompts, not dialogs (`CMDDIA 0`). |
| `-PUBLISH` / `PUBLISH` | yes | Needs a sheet list (`.dsd`). Prompt `Enter name of sheet list <>:`; **a missing file re-prompts forever** — the batch hangs (verified; the probe timed out). Check the DSD exists first; create it from the Publish dialog (GUI) or generate it. |
| `-FIND` (new in 2026) | **no** (`getcname` → nil) | 2026 adds command-line text find/replace for scripts, but only in the GUI build. Headless fallback: LISP `entmod` on TEXT/MTEXT strings (file 17 §17, `c:REPLACE`, verified). |
| `-BSEARCH` / `-BCONVERT` / `-BREPLACE` | **no** | Smart-block search/convert/replace command-line variants exist in `commands.tsv` (`HYPHEN`, 2025–2026) but not in the core console; use them in GUI scripts, or headless `-INSERT`/`-WBLOCK`/LISP `entmod`. |
| `-WBLOCK`, `DXFOUT`, `EXPORTPDF`, `EXPORT` | yes | `FILEDIA 0`; `-WBLOCK` takes name and path at the prompt. |
| `AUDIT`, `QSAVE`, `SAVEAS`, `CLOSE`, `QUIT` | yes | `AUDIT` asks `Fix any errors detected? [Yes/No]` → `_Y`. `SAVEAS` asks the format first: `(vl-cmdf "_.SAVEAS" "2018" "C:/…/out.dwg")`. `QUIT` asks `Really want to discard all changes? <N>` → `Y`. |
| `PURGE`, `-PURGE`, `ETRANSMIT`, `SHEETSET`, `VLISP`, `CUI`, `TOOLPALETTES` | no | GUI-only. `SCRIPT`, `SCRIPTCALL`, `DELAY`, `OOPS`, `UNDO`, `LOGFILEON`: yes (§2, §13, §14). |

Verified `-PLOT` chain (layout `SHEET-A4`, A4, monochrome, PDF) — answers in prompt order:

```
-PLOT → Y detailed configuration? → SHEET-A4 layout → "DWG To PDF.pc3" device
→ "ISO A4 (210.00 x 297.00 MM)" paper → M mm → L landscape → N upside down?
→ L plot area=Layout → 1:1 → 0,0 offset → Y plot styles → monochrome.ctb
→ Y lineweights → N scale lineweights → N paper space first → N hide paperspace
→ <file.pdf> write to file → Y save page setup → Y proceed

one line: Y SHEET-A4 "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y
```

Other verified prompt sequences:

```
-ATTDEF  → ("" defaults) tag "NUM" prompt "Number:" default "A1" at "0,130" height 50 rot 0   ; leading "" accepts <done>
-BLOCK   → name, base point, selection set, ""                                               ; erases source objects; OOPS restores
-INSERT  → name, point, X, Y, rotation [, attribute value]                                   ; ATTDIA 0, ATTREQ 1
-LAYER   → _M name _C color name _L ltype name _LW weight name ""                            ; set: _S name ""
-LINETYPE→ _L CENTER,DASHED,HIDDEN "" ""
-HATCH   → _P ANSI31 40 0 _S <selection> "" ""
```

## 13. UNDO marks, U, OOPS

- `UNDO` prompt in 2026 (verified in the core console): `Current settings: Auto = On, Control = All, Combine = Yes, Layer = Yes` then `Enter the number of operations to undo or [Auto/Control/BEgin/End/Mark/Back] <1>:`.
- **`UNDO BE` … `UNDO E`** (`BEgin`/`End`) wraps the operations between them into one undo group: a single `U`/`UNDO 1` treats the block as one step and refuses to stop inside it (`Start of Group encountered. Must enter UNDO END to go back further.` — seen in the probe).
- **`UNDO M`** drops a mark; **`UNDO B`** (`Back`) undoes everything after the mark and removes the mark: verified in a script — two `LINE`s after `UNDO M` were both removed by `UNDO B` (4 entities → 2).
- `U` = undo one step; `REDO`/`MREDO` redo.
- **`OOPS`** restores the objects removed by the last `ERASE` or block definition: verified — `ERASE` (2 → 1 entities) then `OOPS` (→ 2); `-BLOCK` consumed a circle (3 → 2) and `OOPS` brought it back as the last entity.
- From LISP: `(vl-cmdf "_.UNDO" "_BE")` … `(vl-cmdf "_.UNDO" "_E")` and `(vl-cmdf "_.UNDO" "_M")` / `"_B"` all returned `T` in the probe; the ActiveX equivalents are `(vla-startundomark doc)` / `(vla-endundomark doc)` (GUI only, file 18).
- **Console caveat (measured):** in accoreconsole, undo marks did not roll back entities created by LISP `(command …)` calls, and `U` stopped at the group start; `UNDO M`/`UNDO B` as plain script lines worked, and `OOPS` worked in both styles. Use script-line `UNDO`/`OOPS` headless, or snapshot the DWG instead of relying on undo.

## 14. Logging

| Channel | How |
|---|---|
| Transcript | Every prompt goes to stdout → capture to `.out` (UTF-16LE, §6). `LOGFILEON`/`LOGFILEOFF` toggle the drawing log; `LOGFILEPATH` sets its folder, `LOGFILEMODE` 1 enables it (all verified present in the console). |
| LISP log file | `open`/`write-line`/`close` around the run; one line per step with `OK`/`FAIL`; `_t` returns `T`/`nil` so `(if (_t "layer" (vl-cmdf …)) …)` branches on failure. |
| Sentinel + timing | `(princ "\nJOB_OK\n")` at the end of a successful job (wrapper greps for it); `(rtos (getvar "CDATE") 2 6)` is a sortable timestamp. |

```lisp
(setq log (open "C:/work/out/job.log" "w"))
(defun _l (s) (write-line s log))
(defun _t (label res) (_l (strcat label " => " (if res "OK" "FAIL"))) res)
(_l (strcat "start " (rtos (getvar "CDATE") 2 6) " " (getvar "DWGNAME")))
(_t "layer A-WALL" (vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" ""))
(_l (strcat "end entities=" (itoa (if (ssget "_X") (sslength (ssget "_X")) 0))))
(close log)
```

Do not rely on the console exit code (§6) and do not rely on a failed script line stopping the run — log per step and check the log.

## 15. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| Script opens a file dialog and stalls | `FILEDIA` is 1. Put `(setvar "FILEDIA" 0)` at the top. |
| `-PLOT` stops at "Detailed plot configuration?" or errors out | `CMDDIA` is 1, or the chain is missing an answer. Use the verified sequence in §12 with `CMDDIA 0`. |
| `-INSERT` with attributes stops asking for values in a dialog | `ATTDIA` 1. Set `ATTDIA 0` and `ATTREQ 1`; append the attribute value after the rotation. |
| Commands run one prompt behind / garbage error messages | A line answered the wrong prompt. Run the script in accoreconsole and read the transcript; count the `""`/blank lines each command needs. |
| Spaces in a filename split the command; script file ignored | Quote the filename or drop spaces; save the script as ANSI/ASCII without BOM. |
| `-PUBLISH` hangs the batch | Sheet list `.dsd` not found — it re-prompts forever (verified). Check the file exists; wrap runs in a timeout. |
| `-FIND`/`-BSEARCH`/`-BCONVERT` "Unknown command" headless | Not in accoreconsole (verified). Use GUI AutoCAD, or the LISP `c:REPLACE` pattern for text. |
| Batch says success but nothing changed | Exit code is always 0; a failed `vl-cmdf` returns `nil`. Check per-step `OK/FAIL` logs or sentinel lines. |
| `startapp` "no function definition" | It is not available in accoreconsole (verified); launch external tools from the wrapper script instead. |
| `; error: no function definition: EX1`, later lines fail | LISP error leaves the prompt intact but the job stops early; check `(load …)` returned the command name (`C:JOB`). Plot/AUDIT output missing: use absolute forward-slash paths and `BACKGROUNDPLOT 0`. |
| Action Recorder/`ACTRECORD` unknown | GUI-only; absent from accoreconsole (verified). Record in the GUI, play back in the GUI. |

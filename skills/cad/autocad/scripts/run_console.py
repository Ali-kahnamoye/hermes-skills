#!/usr/bin/env python
"""run_console.py — run a script or AutoLISP file headlessly in AutoCAD's core console (accoreconsole.exe).

Works on the machine where AutoCAD 2026 is installed at E:/AutoCAD 2026 (edit EXE otherwise).
The transcript is printed (UTF-16LE decoded). A `.scr` is auto-built around your LISP file:
  (setvar "SECURELOAD" 0) -> (load "file.lsp") -> run the command name -> QUIT Y

Usage:
  python run_console.py --lsp examples/wf1_floorplan.lsp --cmd WF1
  python run_console.py --lsp examples/wf1_floorplan.lsp --cmd WF1 --template acadiso3D.dwt
  python run_console.py --lsp x.lsp --cmd WF1 --template opening.dwg
  python run_console.py --scr myscript.scr
  python run_console.py --scr myscript.scr --template C:/path/base.dwg --timeout 240

Options:
  --template  path or shorthand: acadiso | acadiso3D | acad | acad3D | <any .dwt/.dwg path>
              (default: acadiso.dwt = metric mm template)
  --timeout   seconds before the console is killed (default 180)
  --quiet     only print problems + status
"""
import argparse, os, subprocess, sys, tempfile, time

EXE_DEFAULT = r"E:/AutoCAD 2026/accoreconsole.exe"
TMPL_DIR = r"E:/AutoCAD 2026/UserDataCache/en-us/Template"

PROBLEM_MARKS = ("unknown command", "error:", "invalid point", "invalid selection", "requires a ",
                 "expects a ", "cancelled", "bad argument type", "too many arguments", "not found")


def decode(raw: bytes) -> str:
    try:
        t = raw.decode("utf-16le")
        if "\x00" in t[:50]:
            raise UnicodeError
        return t.replace("\r", "")
    except Exception:
        try:
            return raw.decode("utf-8", errors="replace").replace("\r", "")
        except Exception:
            return raw.decode("latin-1", errors="replace")


def resolve_template(t: str) -> str:
    if not t:
        return os.path.join(TMPL_DIR, "acadiso.dwt").replace("\\", "/")
    named = {"acadiso": "acadiso.dwt", "acadiso3d": "acadiso3D.dwt", "acad": "acad.dwt", "acad3d": "acad3D.dwt"}
    if t.lower() in named:
        return os.path.join(TMPL_DIR, named[t.lower()]).replace("\\", "/")
    return t.replace("\\", "/")


def run(scr_lines, template=None, timeout=180, exe=EXE_DEFAULT):
    tmp = tempfile.mkdtemp(prefix="acadrun_")
    scr = os.path.join(tmp, "run.scr")
    out = os.path.join(tmp, "run.out")
    with open(scr, "w", encoding="ascii", errors="replace", newline="\n") as f:
        f.write("\n".join(scr_lines + ["QUIT", "Y"]) + "\n")
    args = [exe, "/i", resolve_template(template), "/s", scr.replace("\\", "/"), "/l", "en-US"]
    with open(out, "wb") as fo:
        p = subprocess.Popen(args, stdout=fo, stderr=subprocess.STDOUT)
        timed_out = False
        try:
            p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
            p.wait(timeout=20)
    txt = decode(open(out, "rb").read())
    if timed_out:
        txt += "\n[run_console: TIMEOUT — the console kept waiting for input]"
    return txt, timed_out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lsp")
    ap.add_argument("--cmd", default="")
    ap.add_argument("--scr")
    ap.add_argument("--template", default="")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--exe", default=EXE_DEFAULT)
    a = ap.parse_args()

    if a.lsp:
        lines = ['(setvar "SECURELOAD" 0)', '(load "%s")' % os.path.abspath(a.lsp).replace("\\", "/")]
        if a.cmd:
            lines.append(a.cmd)
    elif a.scr:
        lines = open(a.scr, encoding="ascii", errors="replace").read().splitlines()
        # drop trailing QUIT/Y if present (run adds its own)
        while lines and lines[-1].strip() in ("QUIT", "Y"):
            lines.pop()
    else:
        ap.error("give --lsp or --scr")

    txt, timed_out = run(lines, template=a.template or None, timeout=a.timeout, exe=a.exe)
    low = txt.lower()
    probs = [l.strip() for l in txt.split("\n") if any(m in l.lower() for m in PROBLEM_MARKS)]
    if not a.quiet:
        print(txt[-6000:] if len(txt) > 6000 else txt)
    print("\n== problems: %d ==" % len(probs))
    for l in probs[:20]:
        print("  ", l)
    return 1 if (timed_out or probs) else 0


if __name__ == "__main__":
    sys.exit(main())

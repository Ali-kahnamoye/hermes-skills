#!/usr/bin/env python3
"""acad_anatomy.py — measure the anatomy of AutoCAD DWG files headlessly (accoreconsole.exe + anatomy_dump.lsp).

One accoreconsole process per DWG (sequential, with timeout), one JSON per DWG written immediately,
plus an append-only progress file so re-runs skip completed files.

Usage:
  python3 acad_anatomy.py --out anatomy/files "E:/AutoCAD 2026/Sample/**/*.dwg"
  python3 acad_anatomy.py --out anatomy/files            # default discovery: AutoCAD samples + AutoCADPortfolio (+ Desktop DXFs)
  python3 acad_anatomy.py --out anatomy/files --force a.dwg b.dwg
  python3 acad_anatomy.py --out anatomy/files --retry-errors
  python3 acad_anatomy.py --out anatomy/files --limit 5 --dry-run

Each output JSON:
  {slug, file, name, group, subgroup, relpath, size_bytes, status:'ok'|'error', error, seconds,
   font_substitutions:[...], measured:{...}}

The DWG is copied into an ASCII-only work dir before opening (source dirs are never written to) and is
never saved. LISP output is KEY<TAB>VALUE lines; this script parses them into JSON.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

EXE_DEFAULT = "E:/AutoCAD 2026/accoreconsole.exe"
SAMPLE_ROOT = "E:/AutoCAD 2026/Sample"
SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
WORK_DEFAULT = "E:/auto cad ai/_work/anatomy_work"

RESEARCH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTFOLIO_ROOT = os.path.join(RESEARCH, "raw", "AutoCADPortfolio").replace("\\", "/")
DESKTOP_GLOBS = [
    "C:/Users/<user>/Desktop/*.dwg",
    "C:/Users/<user>/Desktop/*.dxf",
]

RE_FONT_SUB = re.compile(r"Substituting\s+\[([^\]]+)\]\s+for\s+\[([^\]]+)\]", re.I)
RE_UNESC = re.compile(r"\\\\|\\u([0-9A-Fa-f]+);")


# --------------------------------------------------------------------------- helpers
def fwd(p):
    return p.replace("\\", "/")


def unescape(s):
    if "\\" not in s:
        return s
    return RE_UNESC.sub(lambda m: "\\" if m.group(0) == "\\\\" else chr(int(m.group(1), 16)), s)


def decode_console(raw: bytes) -> str:
    try:
        t = raw.decode("utf-16le")
        if "\x00" in t[:80]:
            raise UnicodeError
        return t.replace("\r", "")
    except Exception:
        try:
            return raw.decode("utf-8", errors="replace").replace("\r", "")
        except Exception:
            return raw.decode("latin-1", errors="replace").replace("\r", "")


def classify(path: str):
    """Return (group, subgroup, relpath)."""
    p = fwd(path)
    low = p.lower()
    if low.startswith(fwd(SAMPLE_ROOT).lower() + "/"):
        rel = p[len(SAMPLE_ROOT) + 1:]
        sub = os.path.dirname(rel) or "."
        return "autodesk_sample", sub, rel
    if low.startswith(fwd(PORTFOLIO_ROOT).lower() + "/"):
        rel = p[len(PORTFOLIO_ROOT) + 1:]
        if "/30 2d dwg/" in "/" + rel.lower():
            return "portfolio_2d", "Data files/2D/30 2D DWG", rel
        if "/20 3d dwg/" in "/" + rel.lower():
            return "portfolio_3d", "Data files/3D/20 3D DWG", rel
        if "/projects/" in "/" + rel.lower():
            return "portfolio_projects", os.path.dirname(rel), rel
        return "portfolio_other", os.path.dirname(rel), rel
    if "/desktop/" in low:
        return "desktop_dxf", "Desktop", os.path.basename(p)
    return "other", os.path.dirname(p), os.path.basename(p)


def make_slug(path: str):
    group, sub, rel = classify(path)
    base = os.path.splitext(rel)[0]
    clean = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip("_")
    clean = re.sub(r"_+", "_", clean)[:70]
    h = hashlib.md5(fwd(path).lower().encode("utf-8")).hexdigest()[:6]
    return f"{group}__{clean}__{h}"


def default_sources():
    out = []
    for root in (SAMPLE_ROOT, PORTFOLIO_ROOT):
        for dp, dn, fn in os.walk(root):
            for f in fn:
                if f.lower().endswith(".dwg"):
                    out.append(fwd(os.path.join(dp, f)))
    for pat in DESKTOP_GLOBS:
        out.extend(fwd(x) for x in glob.glob(pat))
    return sorted(out)


def expand_paths(args):
    out = []
    for a in args:
        a = fwd(os.path.abspath(a))
        if os.path.isdir(a):
            for dp, dn, fn in os.walk(a):
                for f in fn:
                    if f.lower().endswith((".dwg", ".dxf")):
                        out.append(fwd(os.path.join(dp, f)))
        elif any(ch in a for ch in "*?["):
            out.extend(fwd(x) for x in glob.glob(a, recursive=True))
        else:
            out.append(a)
    # dedupe preserving order
    seen, res = set(), []
    for p in out:
        k = p.lower()
        if k not in seen:
            seen.add(k)
            res.append(p)
    return res


# --------------------------------------------------------------------------- parse LISP output
def to_num(s):
    try:
        return int(s)
    except Exception:
        try:
            return float(s)
        except Exception:
            return s


def parse_dump(txt: str):
    """Parse KEY<TAB>... lines into the structured `measured` dict."""
    hdr = {}
    ents, entlayer, ent3d = {}, {}, {}
    layers, styles, dimstyles, blocks, xrefs, layouts, texts = [], [], [], [], [], [], []
    btexts, attrs = [], []
    ext = extraw = solidvol = None
    texttotal = 0
    dumpver = None
    errors = []
    ended = False
    for line in txt.split("\n"):
        if not line.strip():
            continue
        f = [unescape(x) for x in line.split("\t")]
        k = f[0]
        try:
            if k == "VERSION":
                dumpver = to_num(f[1])
            elif k == "END":
                ended = True
            elif k == "ERROR":
                errors.append(" | ".join(f[1:]))
            elif k == "HEADER" and len(f) >= 3:
                hdr[f[1]] = f[2]
            elif k == "EXT" and len(f) >= 8:
                ext = {"min": [float(x) for x in f[1:4]], "max": [float(x) for x in f[4:7]], "space": f[7]}
            elif k == "EXTRAW" and len(f) >= 7:
                extraw = {"min": [float(x) for x in f[1:4]], "max": [float(x) for x in f[4:7]]}
            elif k == "ENT":
                ents[f[1]] = int(f[2])
            elif k == "ENTLAYER":
                entlayer[f[1]] = int(f[2])
            elif k == "ENT3D":
                ent3d[f[1]] = int(f[2])
            elif k == "LAYOUT" and len(f) >= 4:
                layouts.append({"name": f[1], "entities": int(f[2]), "viewports": int(f[3])})
            elif k == "LAYER":
                layers.append({
                    "name": f[1],
                    "color": to_num(f[2]) if len(f) > 2 and f[2] != "" else None,
                    "linetype": f[3] if len(f) > 3 and f[3] != "" else None,
                    "lineweight": to_num(f[4]) if len(f) > 4 and f[4] != "" else None,
                    "flags": to_num(f[5]) if len(f) > 5 and f[5] != "" else None,
                    "truecolor": to_num(f[6]) if len(f) > 6 and f[6] != "" else None,
                    "plot": to_num(f[7]) if len(f) > 7 and f[7] != "" else None,
                })
            elif k == "STYLE":
                styles.append({
                    "name": f[1],
                    "font": f[2] if len(f) > 2 and f[2] != "" else None,
                    "bigfont": f[3] if len(f) > 3 and f[3] != "" else None,
                    "height": to_num(f[4]) if len(f) > 4 and f[4] != "" else None,
                    "width": to_num(f[5]) if len(f) > 5 and f[5] != "" else None,
                    "oblique": to_num(f[6]) if len(f) > 6 and f[6] != "" else None,
                    "flags": to_num(f[7]) if len(f) > 7 and f[7] != "" else None,
                })
            elif k == "DIMSTYLE":
                dimstyles.append({
                    "name": f[1],
                    "dimscale": to_num(f[2]) if len(f) > 2 and f[2] != "" else None,
                    "dimasz": to_num(f[3]) if len(f) > 3 and f[3] != "" else None,
                    "dimtxt": to_num(f[4]) if len(f) > 4 and f[4] != "" else None,
                    "dimdec": to_num(f[5]) if len(f) > 5 and f[5] != "" else None,
                    "flags": to_num(f[6]) if len(f) > 6 and f[6] != "" else None,
                })
            elif k == "BLOCK" and len(f) >= 7:
                blocks.append({
                    "name": f[1],
                    "flags": to_num(f[2]),
                    "entity_count": to_num(f[3]) if f[3] != "" else None,
                    "inserts": int(f[4]) if f[4] != "" else 0,
                    "xref_type": f[5] or None,
                    "path": f[6] or None,
                })
            elif k == "XREF" and len(f) >= 4:
                xrefs.append({"name": f[1], "flags": to_num(f[2]), "path": f[3] or None})
            elif k == "MASSPROP" and len(f) >= 3:
                solidvol = {"sum": None, "count": int(f[1]), "massprop": f[2] == "ok", "source": "MASSPROP", "mass": None}
            elif k == "TEXT" and len(f) >= 3:
                texts.append({"type": f[1], "text": f[2]})
            elif k == "BTEXT" and len(f) >= 4:
                btexts.append({"block": f[1], "type": f[2], "text": f[3]})
            elif k == "ATTR" and len(f) >= 4:
                attrs.append({"tag": f[1], "value": f[3]})
            elif k == "TEXTTOTAL":
                texttotal = int(f[1])
        except Exception as e:  # keep going on malformed lines
            errors.append(f"parse:{line[:60]}:{e}")
    for k in ("INSUNITS", "LUNITS", "LUPREC", "AUNITS", "MEASUREMENT", "TILEMODE", "ANNOALLVISIBLE",
              "VISRETAIN", "XLOADCTL", "PSLTSCALE", "MSLTSCALE", "OSMODE", "PDMODE", "FILLMODE", "CELWEIGHT",
              "LTSCALE"):
        if k in hdr:
            v = to_num(hdr[k])
            if not isinstance(v, str):
                hdr[k] = v
    for k in ("DIMSCALE",):
        if k in hdr:
            hdr[k] = to_num(hdr[k])
    m = {
        "dump_version": dumpver,
        "dwgname": hdr.get("DWGNAME"),
        "dwgprefix": hdr.get("DWGPREFIX"),
        "header": hdr,
        "extents": ext,
        "extents_raw": extraw,
        "entity_hist": dict(sorted(ents.items(), key=lambda kv: -kv[1])),
        "entity_total": sum(ents.values()),
        "entities_by_space": {l["name"]: l["entities"] for l in layouts},
        "entities_by_layer": dict(sorted(entlayer.items(), key=lambda kv: -kv[1])),
        "entity_3d": ent3d,
        "solid_volume": solidvol,
        "layers": layers,
        "textstyles": styles,
        "dimstyles": dimstyles,
        "blocks": blocks,
        "xrefs": xrefs,
        "layouts": layouts,
        "texts": texts,
        "block_texts": btexts,
        "attributes": attrs,
        "text_total": texttotal,
    }
    return m, errors, ended


# --------------------------------------------------------------------------- run one DWG
def run_one(dwg, out_dir, work_dir, lsp_src, exe, timeout, progress_fp):
    slug = make_slug(dwg)
    out_json = os.path.join(out_dir, slug + ".json")
    t0 = time.time()
    rec = {
        "slug": slug,
        "file": fwd(dwg),
        "name": os.path.basename(dwg),
        "group": None,
        "subgroup": None,
        "relpath": None,
        "size_bytes": None,
        "dwg_magic": None,
        "measured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": "error",
        "error": None,
        "seconds": None,
        "font_substitutions": [],
        "measured": None,
    }
    try:
        group, sub, rel = classify(dwg)
        rec.update(group=group, subgroup=sub, relpath=rel, size_bytes=os.path.getsize(dwg))
        try:
            with open(dwg, "rb") as fh:
                mag = fh.read(6)
            rec["dwg_magic"] = mag.decode("ascii", errors="replace") if mag[:2] == b"AC" else None
        except Exception:
            rec["dwg_magic"] = None
    except Exception as e:
        rec["error"] = f"stat failed: {e}"
        json.dump(rec, open(out_json, "w", encoding="utf-8"), indent=1)
        return rec, out_json

    os.makedirs(work_dir, exist_ok=True)
    dwg_copy = os.path.join(work_dir, "in.dwg")
    scr = os.path.join(work_dir, "run.scr")
    out_txt = os.path.join(work_dir, "out.txt")
    lsp_copy = os.path.join(work_dir, "anatomy_dump.lsp")
    out_log = os.path.join(work_dir, "console.out")
    mass_mpr = os.path.join(work_dir, "mass.mpr")
    for f in (dwg_copy, out_txt, out_log, mass_mpr):
        try:
            os.remove(f)
        except OSError:
            pass
    try:
        shutil.copyfile(lsp_src, lsp_copy)
        shutil.copyfile(dwg, dwg_copy)
    except Exception as e:
        rec["error"] = f"copy failed: {e}"
        rec["seconds"] = round(time.time() - t0, 2)
        json.dump(rec, open(out_json, "w", encoding="utf-8"), indent=1)
        return rec, out_json

    w = fwd(work_dir)
    lines = [
        '(setvar "SECURELOAD" 0)',
        '(setq *an-out* "%s/out.txt")' % w,
        '(setq *an-mass* "%s/mass.mpr")' % w,
        '(load "%s/anatomy_dump.lsp")' % w,
        "ANATOMY",
    ]
    with open(scr, "w", encoding="ascii", errors="replace", newline="\n") as f:
        f.write("\n".join(lines + ["QUIT", "Y"]) + "\n")

    args = [exe, "/i", fwd(dwg_copy), "/s", fwd(scr), "/l", "en-US"]
    timed_out = False
    try:
        with open(out_log, "wb") as fo:
            p = subprocess.Popen(args, stdout=fo, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
            try:
                p.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
                try:
                    p.wait(timeout=20)
                except Exception:
                    pass
    except Exception as e:
        rec["error"] = f"launch failed: {e}"
        rec["seconds"] = round(time.time() - t0, 2)
        json.dump(rec, open(out_json, "w", encoding="utf-8"), indent=1)
        return rec, out_json

    raw = open(out_log, "rb").read() if os.path.exists(out_log) else b""
    transcript = decode_console(raw)
    subs = []
    for m in RE_FONT_SUB.finditer(transcript):
        pair = f"{m.group(1)} -> {m.group(2)}"
        if pair not in subs:
            subs.append(pair)
    rec["font_substitutions"] = subs[:40]

    if os.path.exists(out_txt):
        dtxt = open(out_txt, "r", encoding="utf-8", errors="replace").read()
        measured, perrors, ended = parse_dump(dtxt)
        # MASSPROP .mpr -> summed volume of model-space 3DSOLIDs
        if measured.get("solid_volume") and os.path.exists(mass_mpr):
            try:
                mtxt = open(mass_mpr, "r", encoding="latin-1", errors="replace").read()
                mv = re.search(r"Volume:\s*([-+0-9.eE]+)", mtxt)
                mm = re.search(r"Mass:\s*([-+0-9.eE]+)", mtxt)
                if mv:
                    measured["solid_volume"]["sum"] = float(mv.group(1))
                    measured["solid_volume"]["mass"] = float(mm.group(1)) if mm else None
                    measured["solid_volume"]["source"] = "MASSPROP"
                else:
                    measured["solid_volume"]["error"] = "no Volume line in mpr"
            except Exception as e:
                measured["solid_volume"]["error"] = str(e)
        rec["measured"] = measured
        if ended and not perrors:
            rec["status"] = "ok"
            rec["error"] = None
        else:
            rec["status"] = "error"
            rec["error"] = ("LISP errors: " + "; ".join(perrors[:5])) if perrors else "dump incomplete (no END marker)"
    else:
        tail = " ".join(transcript.strip().splitlines()[-6:])[-400:]
        rec["error"] = ("timeout after %ss" % timeout) if timed_out else ("no dump written; console tail: " + tail)

    rec["seconds"] = round(time.time() - t0, 2)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, ensure_ascii=False)

    # cleanup per-dwg temp files (keep console.out only for errors)
    for f in (dwg_copy, scr, out_txt, mass_mpr):
        try:
            os.remove(f)
        except OSError:
            pass
    if rec["status"] == "ok":
        try:
            os.remove(out_log)
        except OSError:
            pass

    if progress_fp:
        progress_fp.write(f"{slug}\t{rec['status']}\t{rec['seconds']}\t{rec['file']}\t{rec['error'] or ''}\n")
        progress_fp.flush()
    return rec, out_json


# --------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description="Measure anatomy of DWG files with AutoCAD accoreconsole.")
    ap.add_argument("paths", nargs="*", help="DWG/DXF files, directories or globs (default: sample+portfolio discovery)")
    ap.add_argument("--out", default=os.path.join(RESEARCH, "anatomy", "files"), help="output dir for per-DWG JSON")
    ap.add_argument("--work", default=WORK_DEFAULT, help="ASCII-only scratch dir for temp copies")
    ap.add_argument("--exe", default=EXE_DEFAULT)
    ap.add_argument("--lsp", default=os.path.join(SCRIPTS_DIR, "anatomy_dump.lsp"))
    ap.add_argument("--progress", default=None, help="progress file (default: <out>/../progress.txt)")
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true", help="re-measure files that already have a JSON")
    ap.add_argument("--retry-errors", action="store_true", help="re-measure files whose existing JSON has status=error")
    ap.add_argument("--require-key", default=None, help="re-measure files whose existing JSON measured lacks this key")
    ap.add_argument("--max-seconds", type=int, default=0, help="stop starting new files after this many seconds")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    out_dir = os.path.abspath(a.out)
    os.makedirs(out_dir, exist_ok=True)
    progress_path = a.progress or os.path.join(os.path.dirname(out_dir), "progress.txt")
    os.makedirs(os.path.dirname(progress_path), exist_ok=True)

    paths = expand_paths(a.paths) if a.paths else default_sources()
    if not paths:
        print("no input files found")
        return 2

    todo, skipped = [], 0
    for p in paths:
        if not os.path.exists(p):
            print("missing:", p)
            continue
        slug = make_slug(p)
        jp = os.path.join(out_dir, slug + ".json")
        if os.path.exists(jp) and not a.force:
            if a.require_key:
                try:
                    old = json.load(open(jp, encoding="utf-8"))
                    if (old.get("measured") or {}).get(a.require_key) is None:
                        todo.append(p)
                        continue
                except Exception:
                    todo.append(p)
                    continue
            if a.retry_errors:
                try:
                    old = json.load(open(jp, encoding="utf-8"))
                    if old.get("status") == "ok":
                        skipped += 1
                        continue
                except Exception:
                    pass
            else:
                skipped += 1
                continue
        todo.append(p)
    if a.limit:
        todo = todo[: a.limit]

    print(f"inputs={len(paths)} skipped(existing)={skipped} to_run={len(todo)} out={out_dir}")
    if a.dry_run:
        for p in todo[:50]:
            print("  ", make_slug(p), "<-", p)
        return 0

    # per-process work dir so two concurrent runs of this script never share temp files
    run_work = os.path.join(a.work, "p%d" % os.getpid())
    progress_fp = open(progress_path, "a", encoding="utf-8")
    n_ok = n_err = 0
    t_start = time.time()
    for i, p in enumerate(todo, 1):
        if a.max_seconds and (time.time() - t_start) > a.max_seconds:
            print(f"stopping early (max-seconds={a.max_seconds}); {len(todo) - i + 1} files left")
            break
        rec, jp = run_one(p, out_dir, run_work, a.lsp, a.exe, a.timeout, progress_fp)
        if rec["status"] == "ok":
            n_ok += 1
        else:
            n_err += 1
        m = rec.get("measured") or {}
        extra = f"ents={m.get('entity_total')} layers={len(m.get('layers') or [])} err={rec['error']}" if rec["status"] != "ok" or m else f"err={rec['error']}"
        print(f"[{i}/{len(todo)}] {rec['status']:5s} {rec['seconds']:5.1f}s {rec['slug']}  {extra}", flush=True)
    progress_fp.close()
    print(f"done in {time.time() - t_start:.0f}s: ok={n_ok} error={n_err} (skipped {skipped})")
    try:
        shutil.rmtree(run_work, ignore_errors=True)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

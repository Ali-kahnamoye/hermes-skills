#!/usr/bin/env python
"""acad_lookup.py — offline search over the AutoCAD skill data files.

Usage:
  python acad_lookup.py LINE              # search commands, sysvars, aliases, patterns, linetypes
  python acad_lookup.py --cmd HATCH       # commands only (exact or substring, case-insensitive)
  python acad_lookup.py --sysvar DIMSCALE # system variables only
  python acad_lookup.py --alias L         # command aliases only
  python acad_lookup.py --cat Draw        # commands whose category contains "Draw"
  python acad_lookup.py --sections        # section headings of the data files
  python acad_lookup.py --json TERM       # machine-readable output

Data lives in ../data relative to this script (commands.tsv, sysvars.tsv, aliases.tsv,
synonyms.tsv, hatch_patterns.tsv, linetypes.tsv).
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))


def load_tsv(name):
    p = os.path.join(DATA, name)
    with open(p, encoding="utf-8", errors="replace", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    mode = None
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    for flag in ("--cmd", "--sysvar", "--alias", "--cat", "--pattern", "--ltype"):
        if argv and argv[0] == flag:
            mode = flag[2:]
            argv = argv[1:]
            break
    if argv and argv[0] == "--sections":
        print("commands.tsv :", ", ".join(load_tsv("commands.tsv")[0].keys()))
        print("sysvars.tsv  :", ", ".join(load_tsv("sysvars.tsv")[0].keys()))
        return 0
    if not argv:
        print("nothing to search; see --help")
        return 1
    term = " ".join(argv).strip().lower()
    out = {"commands": [], "sysvars": [], "aliases": [], "patterns": [], "linetypes": []}

    if mode in (None, "cmd"):
        for r in load_tsv("commands.tsv"):
            hay = " ".join(str(r.get(k) or "") for k in ("command","name","description","aliases")).lower()
            if (r["command"].lower() == term) or (term in hay):
                out["commands"].append(r)
    if mode in (None, "sysvar"):
        for r in load_tsv("sysvars.tsv"):
            hay = " ".join(str(r.get(k) or "") for k in ("name","description")).lower()
            if r["name"].lower() == term or term in hay:
                out["sysvars"].append(r)
    if mode in (None, "alias"):
        for r in load_tsv("aliases.tsv"):
            if str(r.get("alias") or "").lower() == term or term in str(r.get("command") or "").lower():
                out["aliases"].append(r)
        for r in load_tsv("synonyms.tsv"):
            if str(r.get("synonym") or "").lower() == term:
                out["aliases"].append({"alias": r["synonym"] + " (synonym)", "command": r["command"]})
    if mode in (None, "pattern"):
        for r in load_tsv("hatch_patterns.tsv"):
            if str(r.get("pattern") or "").lower() == term or term in str(r.get("description") or "").lower():
                out["patterns"].append(r)
    if mode in (None, "ltype"):
        for r in load_tsv("linetypes.tsv"):
            if str(r.get("linetype") or "").lower() == term or term in str(r.get("description") or "").lower():
                out["linetypes"].append(r)

    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0

    if out["commands"]:
        print("== COMMANDS (%d) ==" % len(out["commands"]))
        for r in out["commands"][:40]:
            flags = []
            if r.get("aliases"):
                flags.append("alias: " + r["aliases"])
            if r.get("scriptable"):
                flags.append("script:" + r["scriptable"])
            if r.get("console") == "1":
                flags.append("console-ok")
            if r.get("express") == "True":
                flags.append("express")
            print(f"  {str(r.get('command') or ''):<22} {str(r.get('name') or '')[:38]:<38} {str(r.get('description') or '')[:110]}")
            if flags:
                print(f"  {'':<22} [{'; '.join(flags)}]  cat: {r.get('category') or ''}")
            if r.get("notes"):
                print(f"  {'':<22} note: {str(r.get('notes') or '')[:150]}")
    if out["sysvars"]:
        print("== SYSVARS (%d) ==" % len(out["sysvars"]))
        for r in out["sysvars"][:40]:
            ro = " (read-only)" if r.get("readonly") == "RO" else ""
            print(f"  {str(r.get('name') or ''):<22} default={str(r.get('default') or '')[:24]:<24}{ro} {str(r.get('description') or '')[:110]}")
            if r.get("notes"):
                print(f"  {'':<22} note: {str(r.get('notes') or '')[:150]}")
    if out["aliases"]:
        print("== ALIASES (%d) ==" % len(out["aliases"]))
        for r in out["aliases"][:40]:
            print(f"  {str(r.get('alias') or ''):<10} -> {str(r.get('command') or '')}")
    if out["patterns"]:
        print("== HATCH PATTERNS (%d) ==" % len(out["patterns"]))
        for r in out["patterns"][:30]:
            print(f"  {str(r.get('pattern') or ''):<20} {str(r.get('description') or '')[:90]}")
    if out["linetypes"]:
        print("== LINETYPES (%d) ==" % len(out["linetypes"]))
        for r in out["linetypes"][:30]:
            print(f"  {str(r.get('linetype') or ''):<20} {str(r.get('description') or '')[:90]}  [{str(r.get('pattern') or '')[:60]}]")
    if not any(out.values()):
        print("no match for:", term)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

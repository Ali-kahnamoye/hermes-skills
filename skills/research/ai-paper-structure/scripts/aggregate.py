"""Aggregate layout measurements -> distribution tables, corpus CSV, and a summary JSON."""
import json, glob, os, csv, statistics
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))

def load():
    rows = []
    for f in glob.glob(os.path.join(BASE, "results", "*.json")):
        r = json.load(open(f, encoding="utf-8"))
        if "error" not in r:
            rows.append(r)
    return rows

def dist(counter):
    tot = sum(counter.values()) or 1
    return [(k, v, round(100*v/tot)) for k, v in counter.most_common(10)]

def main():
    rows = load()
    n = len(rows)
    tpl = json.load(open(os.path.join(BASE, "templates.json"))) if os.path.exists(os.path.join(BASE, "templates.json")) else {}
    man = {"{}.pdf".format(m["slug"]): m for m in json.load(open(os.path.join(BASE, "manifest.json")))}

    out = {"n": n}
    print(f"=== N = {n} ===\n")

    def q(key, label):
        vals = sorted(r[key] for r in rows if isinstance(r.get(key), (int, float)))
        if not vals:
            return None
        med = statistics.median(vals)
        out[key] = {"median": med, "q1": vals[len(vals)//4], "q3": vals[3*len(vals)//4],
                    "min": vals[0], "max": vals[-1]}
        print(f"{label}: median {med}  IQR {vals[len(vals)//4]}-{vals[3*len(vals)//4]}  range {vals[0]}-{vals[-1]}")
        return med

    print("PAGE / TYPE FRAME")
    print("  format:", dist(Counter(r["page_format"] for r in rows)))
    print("  columns:", dist(Counter(r["columns"] for r in rows)))
    print("  body font:", dist(Counter(r["body_font"] for r in rows)))
    q("body_font_size", "  body font size (pt)")
    q("text_width_in", "  text width (in)")
    q("margin_left_in", "  left margin (in)")
    q("chars_per_line", "  chars per line")
    q("lines_per_page", "  lines per page")
    q("pages", "  page count")
    print("  template:", dist(Counter(tpl.get(r["file"], "?") for r in rows)))

    print("\nFRONT MATTER")
    ab = [r for r in rows if r.get("abstract", {}).get("present")]
    print(f"  abstract detected on p1: {len(ab)}/{n} ({round(100*len(ab)/n)}%)")
    print("  abstract width frac:", dist(Counter(round(a["abstract"].get("width_frac", 0), 1) for a in ab)))
    print("  abstract words median:", statistics.median([a["abstract"].get("words", 0) for a in ab]) if ab else 0)
    q("abstract_words_temp", "") if False else None
    print("  keywords section:", round(100*sum(1 for r in rows if r.get("has_keywords"))/n), "%")
    print("  table of contents:", round(100*sum(1 for r in rows if r.get("has_toc"))/n), "%")
    print("  title centered:", round(100*sum(1 for r in rows if r.get("abstract", {}).get("title_centered"))/n), "%")

    print("\nFLOATS")
    q("n_figures", "  figures per paper")
    q("n_tables", "  tables per paper")
    q("figures_per_page", "  figures per page")
    fa, ta, fcs, tcs, fsp, tsp = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    for r in rows:
        fa.update(r.get("figure_anchor", {})); ta.update(r.get("table_anchor", {}))
        fcs.update(r.get("figure_caption_side", {})); tcs.update(r.get("table_caption_side", {}))
        fsp.update(r.get("figure_span", {})); tsp.update(r.get("table_span", {}))
    print("  figure anchor:", dist(fa))
    print("  table anchor:", dist(ta))
    print("  figure graphic-vs-caption:", dist(fcs))
    print("  table graphic-vs-caption:", dist(tcs))
    print("  figure width:", dist(fsp))
    print("  table width:", dist(tsp))

    print("\nSKELETON")
    pres = Counter()
    for r in rows:
        for s in r.get("section_sequence") or []:
            pres[s] += 1
    for s, c in pres.most_common():
        print(f"  {s:<16} {c:>3}  {round(100*c/n):>3}%")
    out["section_presence_pct"] = {s: round(100*c/n) for s, c in pres.most_common()}
    print("  numbered headings (median frac):", statistics.median([r.get("numbered_heading_frac", 0) for r in rows]))
    seqs = Counter(tuple(r.get("section_sequence") or ()) for r in rows)
    print("  modal sequences:")
    for s, c in seqs.most_common(6):
        print(f"    {c:>3}x {round(100*c/n):>3}%  {' > '.join(s) if s else '(none)'}")

    print("\nPAGE BUDGET (body share, median across papers with that section)")
    for sec in ["abstract", "introduction", "related_work", "method", "experiments",
                "results", "analysis", "conclusion", "limitations"]:
        vals = [r["body_share"][sec] for r in rows if r.get("body_share") and sec in r["body_share"]]
        if vals:
            out.setdefault("body_share", {})[sec] = round(statistics.median(vals), 3)
            print(f"  {sec:<14} {round(100*statistics.median(vals)):>3}%  (n={len(vals)})")

    print("\nEND MATTER")
    q("main_body_pages", "  pages before references")
    q("n_references", "  references")
    rf = sorted(r["ref_start_frac"] for r in rows if r.get("ref_start_frac") is not None)
    if rf:
        print(f"  references start at {round(100*statistics.median(rf))}% of the document "
              f"(IQR {round(100*rf[len(rf)//4])}-{round(100*rf[3*len(rf)//4])}%)")
        out["ref_start_frac_median"] = round(statistics.median(rf), 3)
    print("  page number position:", dist(Counter(r["page_number_pos"] for r in rows)))
    for k in ("has_related_work", "has_limitations", "has_ethics", "has_appendix", "has_analysis_sec", "has_reproducibility"):
        print(f"  {k}: {round(100*sum(1 for r in rows if r.get(k))/n)}%")

    print("\nCROSS-TAB columns")
    for col in (1, 2):
        sub = [r for r in rows if r["columns"] == col]
        if sub:
            print(f"  {col}-col n={len(sub)}: pages {statistics.median([r['pages'] for r in sub])}, "
                  f"figs {statistics.median([r['n_figures'] for r in sub])}, "
                  f"tabs {statistics.median([r['n_tables'] for r in sub])}, "
                  f"chars/line {statistics.median([r['chars_per_line'] for r in sub])}, "
                  f"text width {statistics.median([r.get('text_width_in', 0) for r in sub])}in")

    # ---------- corpus CSV
    rows.sort(key=lambda r: -(man.get(r["file"], {}).get("cited_by_count") or 0))
    with open(os.path.join(BASE, "corpus.csv"), "w", newline="", encoding="utf-8") as fh:
        wtr = csv.writer(fh)
        wtr.writerow(["cited_by","template","pages","columns","text_width_in","body_font_size","n_figures","n_tables",
                      "figure_anchor_mode","n_references","ref_start_frac","has_related_work","has_limitations",
                      "section_sequence","title"])
        for r in rows:
            m = man.get(r["file"], {})
            fa_ = r.get("figure_anchor", {})
            wtr.writerow([m.get("cited_by_count"), tpl.get(r["file"], ""), r["pages"], r["columns"],
                          r.get("text_width_in"), r["body_font_size"], r["n_figures"], r["n_tables"],
                          max(fa_, key=fa_.get) if fa_ else "", r.get("n_references"), r.get("ref_start_frac"),
                          r.get("has_related_work"), r.get("has_limitations"),
                          " > ".join(r.get("section_sequence") or []), m.get("title", r["file"])])
    print("\nwrote corpus.csv, aggregate.json")
    json.dump(out, open(os.path.join(BASE, "aggregate.json"), "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()

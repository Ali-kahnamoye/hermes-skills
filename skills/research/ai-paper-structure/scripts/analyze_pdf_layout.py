"""
Measure the layout & writing structure of a research paper PDF (v3).
Content is ignored: geometry, floats, headings, section order and page budget only.

Usage: python analyze_pdf_layout.py <file.pdf> ...   -> one JSON object per line
"""
import json, os, re, sys, statistics
from collections import Counter

import pymupdf as fitz

FIG_RE = re.compile(r"^\s*(fig(?:ure)?\.?\s*(\d+)[\.\:]\s*)", re.I)
TAB_RE = re.compile(r"^\s*(table\s*(\d+)[\.\:]\s*)", re.I)
NUM_HEAD_RE = re.compile(r"^\s*(\d{1,2}(?:\.\d{1,2}){0,3})\.?\s+\S")

CANON = [
    ("abstract", ["abstract", "summary"]),
    ("introduction", ["introduction", "motivation"]),
    ("related_work", ["relatedwork", "relatedresearch", "priorwork", "previouswork",
                      "background", "literaturereview", "relatedstudies"]),
    ("method", ["method", "methodology", "approach", "proposed", "ourmodel", "formulation",
                "framework", "architecture", "design", "model", "preliminaries"]),
    ("experiments", ["experiment", "experimental", "evaluation", "empirical", "setup",
                     "benchmark", "implementation"]),
    ("results", ["result", "findings"]),
    ("analysis", ["analysis", "ablation", "discussion", "casestudy", "erroranalysis"]),
    ("conclusion", ["conclusion", "concluding"]),
    ("limitations", ["limitation"]),
    ("ethics", ["ethic", "broaderimpact", "societalimpact", "responsible"]),
    ("reproducibility", ["reproducib", "checklist", "artifact"]),
    ("acknowledg", ["acknowledg"]),
    ("references", ["references", "bibliography"]),
    ("appendix", ["appendix", "appendices", "supplementary", "supplemental"]),
]

def compact(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def canon(text):
    c = re.sub(r"^[0-9]+", "", compact(text))
    for name, keys in CANON:
        for k in keys:
            if c.startswith(k):
                return name
    # "A APPENDIX", "B PROOF" style leading letters
    if len(c) > 5 and c[0].isalpha():
        rest = c[1:]
        if any(rest.startswith(k) for _, keys in CANON for k in keys):
            for name, keys in CANON:
                for k in keys:
                    if rest.startswith(k):
                        return name
    return None

def median(xs, d=0.0):
    return statistics.median(xs) if xs else d

def body_font(doc):
    sizes, fonts = Counter(), Counter()
    for pno in range(min(doc.page_count, 12)):
        for b in doc[pno].get_text("dict")["blocks"]:
            if b.get("type") != 0:
                continue
            for l in b["lines"]:
                if not is_horizontal(l):
                    continue
                for s in l["spans"]:
                    if len(s["text"].strip()) >= 2:
                        sizes[round(s["size"], 1)] += len(s["text"].strip())
                        fonts[s["font"].split("+")[-1]] += len(s["text"].strip())
    return (sizes.most_common(1)[0][0] if sizes else 10.0,
            fonts.most_common(1)[0][0] if fonts else "")

def is_horizontal(line):
    d = line.get("dir", (1, 0))
    return abs(d[0] - 1) < 0.01 and abs(d[1]) < 0.01

def page_columns(page):
    W = page.rect.width
    blocks = [b for b in page.get_text("blocks") if b[6] == 0 and len(b[4].strip()) > 40]
    if len(blocks) < 6:
        return 1, W
    left = [b for b in blocks if (b[0] + b[2]) / 2 < W * 0.47]
    right = [b for b in blocks if (b[0] + b[2]) / 2 > W * 0.53]
    frac = (len(left) + len(right)) / len(blocks)
    if len(left) >= 0.25 * len(blocks) and len(right) >= 0.25 * len(blocks) and frac > 0.85:
        return 2, median([b[2]-b[0] for b in blocks if (b[2]-b[0]) < W*0.52], W/2)
    return 1, median([b[2]-b[0] for b in blocks], W)

def line_stats(doc, pages):
    cl, lp = [], []
    for pno in pages:
        page = doc[pno]; nl = 0
        for b in page.get_text("dict")["blocks"]:
            if b.get("type") != 0:
                continue
            for l in b["lines"]:
                if not is_horizontal(l):
                    continue
                t = "".join(s["text"] for s in l["spans"]).strip()
                if len(t) > 25:
                    cl.append(len(t)); nl += 1
        if nl:
            lp.append(nl)
    return median(cl), median(lp)

def analyze(path):
    doc = fitz.open(path)
    n = doc.page_count
    rel = {"file": os.path.basename(path), "pages": n}
    sz = [(p.rect.width, p.rect.height) for p in doc]
    w, h = median([s[0] for s in sz]), median([s[1] for s in sz])
    rel.update(page_w=round(w, 1), page_h=round(h, 1),
               page_format=("A4" if abs(w-595) < 12 and abs(h-842) < 14 else
                            "Letter" if abs(w-612) < 12 and abs(h-792) < 14 else "other"))
    bsize, bfont = body_font(doc)
    rel["body_font_size"], rel["body_font"] = bsize, bfont

    # ---------- columns & text area
    votes, area = Counter(), []
    for pno in range(min(n, 10)):
        c, _ = page_columns(doc[pno]); votes[c] += 1
        blocks = [b for b in doc[pno].get_text("blocks") if b[6] == 0 and len(b[4].strip()) > 40]
        if blocks:
            area.append((min(b[0] for b in blocks), min(b[1] for b in blocks),
                         max(b[2] for b in blocks), max(b[3] for b in blocks)))
    rel["columns"] = votes.most_common(1)[0][0]
    if area:
        x0 = median([t[0] for t in area]); x1 = median([t[2] for t in area])
        y0 = median([t[1] for t in area]); y1 = median([t[3] for t in area])
        rel.update(text_width_pt=round(x1-x0, 1), text_width_in=round((x1-x0)/72, 2),
                   margin_left_in=round(x0/72, 2), margin_right_in=round((w-x1)/72, 2),
                   margin_top_in=round(y0/72, 2), margin_bottom_in=round((h-y1)/72, 2))
    cpl, lpp = line_stats(doc, [p for p in range(2, min(n, 10))])
    rel["chars_per_line"], rel["lines_per_page"] = cpl, lpp

    # ---------- captions + headings
    figs, tabs, heads = [], [], []
    for pno in range(n):
        page = doc[pno]; ph, pw = page.rect.height, page.rect.width
        for b in page.get_text("dict")["blocks"]:
            if b.get("type") != 0:
                continue
            lines = [l for l in b["lines"] if is_horizontal(l)]
            if not lines:
                continue
            txt = " ".join(s["text"] for l in lines for s in l["spans"]).strip()
            if not txt:
                continue
            bx = b["bbox"]; yf = bx[1] / ph
            mx = max(round(s["size"], 1) for l in lines for s in l["spans"])
            m = FIG_RE.match(txt)
            if m:
                figs.append({"p": pno, "y": round(yf, 3), "w_frac": round((bx[2]-bx[0])/pw, 3),
                             "num": int(m.group(2)), "x": round((bx[0]+bx[2])/2/pw, 2),
                             "y0": bx[1], "y1": bx[3]})
                continue
            m = TAB_RE.match(txt)
            if m:
                tabs.append({"p": pno, "y": round(yf, 3), "w_frac": round((bx[2]-bx[0])/pw, 3),
                             "num": int(m.group(2)), "x": round((bx[0]+bx[2])/2/pw, 2),
                             "y0": bx[1], "y1": bx[3]})
                continue
            head_like = len(txt) < 100 and mx >= bsize*1.10 and not txt.rstrip().endswith(".")
            numbered = bool(NUM_HEAD_RE.match(txt)) and mx >= bsize*0.98 and len(txt) < 100
            if head_like or numbered:
                heads.append({"p": pno, "y": round(yf, 3), "t": txt[:80], "size": mx,
                              "canon": canon(txt),
                              "top_level": bool(re.match(r"^\s*\d{1,2}[\.\s]", txt)) or mx >= bsize*1.18})

    rel["n_figures"] = len({f["num"] for f in figs})
    rel["n_tables"] = len({t["num"] for t in tabs})

    # ---------- float anchoring + caption side (caption below graphic for figures)
    def anchor(items):
        out = Counter()
        for it in items:
            page = doc[it["p"]]; ph, pw = page.rect.height, page.rect.width
            cy = it["y"] * ph
            above = below = 0
            for b in page.get_text("blocks"):
                if b[6] != 0 or len(b[4].strip()) < 40: continue
                if abs((b[0]+b[2])/2 - it["x"]*pw) > pw*0.30: continue
                if b[3] < cy - 2: above += 1
                elif b[1] > cy + 8: below += 1
            out["top_of_column" if above == 0 else ("bottom_of_column" if below == 0 else "inline")] += 1
        return out

    def caption_side(items):
        """is the graphic above or below its caption?"""
        out = Counter()
        for it in items:
            page = doc[it["p"]]
            objects = []
            try:
                for im in page.get_image_info():
                    objects.append(fitz.Rect(im["bbox"]))
                for dr in page.get_drawings()[:400]:
                    objects.append(dr["rect"])
            except Exception:
                pass
            best, side = None, "none"
            for rc in objects:
                if rc.width < 40 or rc.height < 20:
                    continue
                if abs((rc.x0+rc.x1)/2 - it["x"]*page.rect.width) > page.rect.width*0.30:
                    continue
                if rc.y1 <= it["y0"] + 4:
                    d, s = it["y0"] - rc.y1, "above"
                elif rc.y0 >= it["y1"] - 4:
                    d, s = rc.y0 - it["y1"], "below"
                else:
                    continue
                if best is None or d < best:
                    best, side = d, s
            out[side] += 1
        return out

    rel["figure_anchor"] = dict(anchor(figs))
    rel["table_anchor"] = dict(anchor(tabs))
    rel["figure_caption_side"] = dict(caption_side(figs))
    rel["table_caption_side"] = dict(caption_side(tabs))
    rel["figure_span"] = dict(Counter("full_width" if f["w_frac"] > 0.62 else "column" for f in figs))
    rel["table_span"] = dict(Counter("full_width" if t["w_frac"] > 0.62 else "column" for t in tabs))

    # ---------- section timeline (top-level headings only) + page budget
    top = [hd for hd in heads if hd["canon"] and hd["size"] >= bsize*1.10]
    if len(top) < 3:
        top = [hd for hd in heads if hd["canon"]]
    ded, seq = [], []
    for hd in top:
        if seq and seq[-1] == hd["canon"]:
            continue
        seq.append(hd["canon"]); ded.append(hd)
    rel["section_sequence"] = seq
    spans = {}
    for i, hd in enumerate(ded):
        nxt = ded[i+1] if i+1 < len(ded) else {"p": n, "y": 0.0}
        span = (nxt["p"] - hd["p"]) + (nxt["y"] - hd["y"])
        spans[hd["canon"]] = spans.get(hd["canon"], 0.0) + max(0.0, span)
    total = sum(spans.values()) or 1
    rel["section_share"] = {k: round(v/total, 3) for k, v in spans.items()}
    body_spans = {k: v for k, v in spans.items()
                  if k not in ("references", "appendix", "acknowledg", "reproducibility")}
    btotal = sum(body_spans.values()) or 1
    rel["body_share"] = {k: round(v/btotal, 3) for k, v in body_spans.items()}
    pres = set(seq)
    rel.update(has_related_work="related_work" in pres, has_limitations="limitations" in pres,
               has_ethics="ethics" in pres, has_appendix="appendix" in pres,
               has_analysis_sec="analysis" in pres, has_reproducibility="reproducibility" in pres,
               n_headings=len(heads),
               numbered_heading_frac=round(sum(1 for h in heads if NUM_HEAD_RE.match(h["t"]))/max(1, len(heads)), 2))

    # ---------- title + abstract geometry on page 1
    info = {"present": False}
    try:
        p1 = doc[0]; W, H = p1.rect.width, p1.rect.height
        blocks = [b for b in p1.get_text("blocks") if b[6] == 0]
        ai = None
        for i, b in enumerate(blocks):
            c = compact(b[4].strip()[:20])
            if c.startswith("abstract") or c.startswith("summary"):
                ai = i; break
        if ai is not None:
            # abstract paragraph = biggest block after the heading
            cand = [b for b in blocks[ai+1:ai+5] if len(b[4]) > 200]
            para = max(cand, key=lambda b: len(b[4])) if cand else blocks[ai]
            info.update(present=True,
                        x_frac=round(para[0]/W, 2), y_frac=round(para[1]/H, 2),
                        width_frac=round((para[2]-para[0])/W, 2),
                        words=len(para[4].split()))
        spans_ = []
        for b in p1.get_text("dict")["blocks"]:
            if b.get("type") != 0: continue
            for l in b["lines"]:
                if not is_horizontal(l): continue
                for s in l["spans"]:
                    if s["text"].strip() and s["bbox"][0] > W*0.08 and len(s["text"].strip()) > 3:
                        spans_.append((round(s["size"], 1), s["bbox"]))
        if spans_:
            big = max(s[0] for s in spans_)
            tops = [s for s in spans_ if abs(s[0]-big) < 0.6]
            x0 = min(s[1][0] for s in tops); x1 = max(s[1][2] for s in tops)
            info.update(title_size=big, title_centered=abs((x0+x1)/2 - W/2) < W*0.05,
                        title_size_ratio=round(big/bsize, 2))
    except Exception:
        pass
    rel["abstract"] = info
    first = "\n".join(doc[i].get_text() for i in range(min(3, n)))
    rel["has_toc"] = bool(re.search(r"^\s*(table of contents|contents)\s*$", first, re.I | re.M))
    rel["has_keywords"] = bool(re.search(r"(^|\n)\s*(keywords|index terms|key words)\b", first, re.I))

    # ---------- references / appendix
    ref_page, ref_title = None, None
    for pno in range(n):
        for b in doc[pno].get_text("blocks"):
            if b[6] != 0: continue
            t = b[4].strip()
            if len(t) < 30 and compact(t[:24]).startswith(("references", "bibliography")):
                ref_page, ref_title = pno, t; break
        if ref_page is not None: break
    rel["ref_page_index"] = ref_page
    rel["ref_start_frac"] = round(ref_page/n, 2) if ref_page is not None else None
    rel["ref_title"] = ref_title
    if ref_page is not None:
        rt = "\n".join(doc[i].get_text() for i in range(ref_page, min(n, ref_page+6)))
        rel["n_references"] = len(re.findall(r"\[(\d{1,3})\]", rt)) or len(re.findall(r"\b(19|20)\d{2}\b", rt))
    rel["main_body_pages"] = ref_page if ref_page is not None else n

    # ---------- page numbers
    pos = Counter()
    for pno in range(min(n, 12)):
        page = doc[pno]; ph, pw = page.rect.height, page.rect.width
        for b in page.get_text("blocks"):
            if b[6] != 0: continue
            t = b[4].strip()
            if re.fullmatch(r"\d{1,4}", t):
                cx = (b[0]+b[2])/2/pw
                band = "bottom" if b[1] > ph*0.88 else ("top" if b[3] < ph*0.12 else None)
                if band:
                    pos[band + "_" + ("left" if cx < 0.35 else "center" if cx < 0.65 else "right")] += 1
    rel["page_number_pos"] = pos.most_common(1)[0][0] if pos else "none"

    chars = sum(len(doc[i].get_text()) for i in range(n))
    rel["chars_per_page"] = int(chars/max(1, n))
    rel["figures_per_page"] = round(rel["n_figures"]/max(1, n), 2)
    rel["tables_per_page"] = round(rel["n_tables"]/max(1, n), 2)
    doc.close()
    return rel

if __name__ == "__main__":
    for p in sys.argv[1:]:
        try:
            print(json.dumps(analyze(p), ensure_ascii=False))
        except Exception as e:
            print(json.dumps({"file": os.path.basename(p), "error": str(e)[:200]}))

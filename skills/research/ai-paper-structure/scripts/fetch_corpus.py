"""Build download list of the top-cited 2026 AI papers and fetch their PDFs."""
import json, os, re, sys, time, hashlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.dirname(os.path.abspath(__file__))
PDFDIR = os.path.join(BASE, "pdfs")
os.makedirs(PDFDIR, exist_ok=True)

HOST_RANK = [
    "arxiv.org", "proceedings.iclr.cc", "openreview.net", "aclanthology.org",
    "proceedings.mlr.press", "openaccess.thecvf.com", "ojs.aaai.org",
    "www.nature.com", "pmc.ncbi.nlm.nih.gov", "direct.mit.edu", "www.mdpi.com",
    "link.springer.com", "dl.acm.org", "raw.githubusercontent.com",
]

def rank(url):
    h = urllib.parse.urlparse(url).hostname or ""
    for i, d in enumerate(HOST_RANK):
        if h == d or h.endswith("." + d):
            return i
    return 99

def arxiv_pdf(url):
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", url or "")
    return f"https://arxiv.org/pdf/{m.group(1)}" if m else None

def candidates(w):
    urls = []
    for loc in (w.get("locations") or []):
        if loc.get("pdf_url"):
            urls.append(loc["pdf_url"])
    if (w.get("best_oa_location") or {}).get("pdf_url"):
        urls.append(w["best_oa_location"]["pdf_url"])
    for u in list(urls):
        a = arxiv_pdf(u)
        if a:
            urls.append(a)
    # dedupe, rank
    urls = list(dict.fromkeys(urls))
    return sorted(urls, key=rank)

def slug(w):
    t = re.sub(r"[^A-Za-z0-9]+", "-", (w.get("title") or "")[:70]).strip("-").lower()
    return f'{w["cited_by_count"]:05d}-{t}'[:90]

def head_ok(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (research corpus)"})
        with urllib.request.urlopen(req, timeout=25) as r:
            ct = (r.headers.get("Content-Type") or "").lower()
            cl = r.headers.get("Content-Length")
            return ("pdf" in ct), ct, cl
    except Exception:
        return None, "", None

def fetch(url, dest):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research corpus)"})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        if len(data) < 20000 or not data.startswith(b"%PDF"):
            return False, f"not pdf ({len(data)}b)"
        open(dest, "wb").write(data)
        return True, len(data)
    except Exception as e:
        return False, str(e)[:90]

def main():
    pool = json.load(open(os.path.join(BASE, "pool_raw.json")))
    pool.sort(key=lambda w: -w["cited_by_count"])
    manifest, seen_titles = [], set()
    for w in pool:
        t = (w.get("title") or "").strip().lower()
        if not t or t in seen_titles:
            continue
        seen_titles.add(t)
        urls = candidates(w)
        if not urls:
            continue
        manifest.append({"id": w["id"], "doi": w.get("doi"), "title": w.get("title"),
                         "cited_by_count": w["cited_by_count"], "type": w.get("type"),
                         "venue": (w.get("primary_topic") or {}).get("display_name"),
                         "slug": slug(w), "urls": urls[:3]})
    manifest = manifest[:140]
    json.dump(manifest, open(os.path.join(BASE, "manifest.json"), "w"), ensure_ascii=False, indent=1)
    print(f"manifest: {len(manifest)} candidates", flush=True)

    results = []
    def work(m):
        dest = os.path.join(PDFDIR, m["slug"] + ".pdf")
        if os.path.exists(dest) and os.path.getsize(dest) > 20000:
            return {**m, "pdf": dest, "bytes": os.path.getsize(dest), "src": "cached", "ok": True}
        for u in m["urls"]:
            ok, info = fetch(u, dest)
            if ok:
                return {**m, "pdf": dest, "bytes": info, "src": u, "ok": True}
        return {**m, "pdf": None, "src": None, "ok": False}

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(work, m): m for m in manifest}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:
                results.append({**futs[f], "ok": False, "err": str(e)})
            if i % 10 == 0:
                print(f"  {i}/{len(manifest)} done, ok={sum(1 for r in results if r.get('ok'))}", flush=True)

    json.dump(results, open(os.path.join(BASE, "download_results.json"), "w"), ensure_ascii=False, indent=1)
    ok = [r for r in results if r.get("ok")]
    print(f"\nDOWNLOADED {len(ok)}/{len(results)}")
    for r in results:
        if not r.get("ok"):
            print("  FAIL", r["slug"][:70])

if __name__ == "__main__":
    main()

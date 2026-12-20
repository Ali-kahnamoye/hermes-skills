# How the corpus was built and measured

Goal: learn the *dominant form* of AI papers that were heavily used/reprinted in 2026 — not to
summarize their content. The unit of analysis is the PDF's geometry and structure.

## 1. Discovery

Google Scholar returned **HTTP 403 "unusual traffic"** for this machine's IP from both a cloud
browser and the user's own browser profile (verified 2026-12-13), so discovery used **OpenAlex**,
which exposes the same cited-by signal with a documented API and stable pagination.

Query (reproducible):

```
https://api.openalex.org/works?filter=publication_year:2026,primary_topic.subfield.id:1702,open_access.is_oa:true&sort=cited_by_count:desc&per-page=200&page=1..2&mailto=...
```

- `primary_topic.subfield.id:1702` = Artificial Intelligence (OpenAlex subfield).
- `publication_year:2026` = publication/issue year in OpenAlex (the year of record).
- `open_access.is_oa:true` = a legally downloadable PDF exists.
- Sorted by `cited_by_count` descending, first 400 results collected (the pool).

## 2. PDF acquisition

For each work, every `locations[].pdf_url` was tried in host-preference order
(arXiv → OpenReview/ICLR proceedings → ACL Anthology → PMLR → CVF → AAAI → Nature → PMC → MDPI → Springer → ACM),
with `arxiv.org/abs/…` rewritten to `arxiv.org/pdf/…`. A file was accepted only if it starts with
`%PDF` and is > 20 KB. Result: **138 / 140 candidates downloaded** (2 failures: a paywalled survey
and a paper whose only copy was on a blocked host).

Corpus profile: median 302 citations, range 187–9,218, 31 papers ≥ 500 citations.
Templates detected from page-1 text: arXiv preprint 82%, ICLR 8%, ICML 5%, Nature-family 2%,
COLM 1%, NeurIPS 1%.

## 3. Measurement

`scripts/analyze_pdf_layout.py` (PyMuPDF) computes, per PDF:

| Group | Features |
|---|---|
| Page | page size/format, page count, text area, margins, chars/line, lines/page |
| Type | body font family and size (mode weighted by characters, first 12 pages) |
| Columns | two-half clustering of text blocks on the first 10 pages |
| Front matter | abstract heading + paragraph geometry and length, title centring, keywords, TOC |
| Floats | figure/table counts, caption y-position and width, whether the caption is above/below the graphic, whether the float sits at top/bottom of its column |
| Skeleton | top-level heading sequence mapped to 14 canonical sections, per-section page share |
| End matter | reference heading page, reference count, appendix, page-number position |

All numbers in `measurements.md` are computed from `results/*.json`; `corpus.csv` is the per-paper
table.

## 4. Known limits (read before quoting a number)

- **Heading detection** relies on font size / numbering heuristics. Papers whose section titles are
  set in running text (no size bump) are under-detected, which is why "Method 55%" is a *lower
  bound* — some of those papers call the section `Approach`, `Preliminaries`, or `Formulation`,
  which are matched, but a few use prose-style run-in headings that are not.
- **Abstract detection** succeeds on 81% of page-1 layouts; the remaining 19% merge the heading
  into the paragraph or use a two-column box that the block extractor splits. The 176-word median
  comes from the 112 detected abstracts and is stable across venues.
- **Table caption side** is only measurable when the table body is extractable as numeric blocks
  (80% of tables); the rest are text-only or image tables.
- **Section page-shares** are computed from heading positions, so a section that starts mid-page
  counts fractionally. Treat them as ±3 points, not exact.
- 2026 in OpenAlex = year of record, so a few entries are older preprints issued in a 2026 venue
  issue. That is consistent with the question asked ("republished and heavily used in 2026").

## 5. Re-running

```bash
bash scripts/pipeline.sh            # full refresh (needs network + pymupdf)
```

or step by step, inside a working directory:

```bash
python scripts/fetch_corpus.py      # OpenAlex pool + PDFs + manifest.json
python scripts/analyze_pdf_layout.py pdfs/*.pdf > raw.jsonl
python scripts/aggregate.py         # distribution tables + corpus.csv
```

To compare a single new paper against the norms:

```bash
python scripts/analyze_pdf_layout.py path/to/paper.pdf
```

and read `columns`, `text_width_in`, `section_sequence`, `body_share`, `figure_anchor`,
`figure_caption_side`, `n_figures`, `n_tables`, `n_references`, `ref_start_frac` against
`SKILL.md` sections 1–7.

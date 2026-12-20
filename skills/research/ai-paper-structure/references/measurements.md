# Measurement tables — 138 top-cited 2026 AI papers

Every row is computed from the PDFs with `scripts/analyze_pdf_layout.py`.
IQR = interquartile range (25th–75th percentile). "median" is the value a paper
should default to.

## Page geometry

| Metric | Median | IQR | Range |
|---|---|---|---|
| Page count | **30** | 20–47 | 9–220 |
| Pages before references (body) | **11** | 9–20 | 1–156 |
| Text width, 1-col (in) | **5.53** | 5.53–6.53 | 5.03–7.20 |
| Left margin, 1-col (in) | **1.26** | 0.97–1.49 | 0.63–1.68 |
| Chars per line, 1-col | **94** | 90–98 | 48–115 |
| Chars per line, 2-col | **57** | 48–58 | 46–58 |
| Text width, 2-col (full, in) | **6.78** | 6.57–7.14 | 6.33–7.17 |
| Lines per page, 1-col | **40** | 34–46 | 25–83 |
| Chars per page | **3354** | 2924–3885 | 2143–6307 |
| Body font size (pt) | **10.0** | 10.0–10.1 | 9.0–12.0 |

| Categorical | Distribution |
|---|---|
| Columns | 1 83%, 2 17% |
| Page size | Letter 71%, A4 25%, other 4% |
| Body font family | NimbusRomNo9L-Regu 59%, URWPalladioL-Roma 12%, LMRoman10-Regular 8%, LinLibertineT 7%, XCharter-Roman 5%, SFRM1000 3% |
| Template (detected) | arXiv-preprint 82%, ICLR 8%, ICML 5%, Nature-family 2%, COLM 1%, NeurIPS 1% |
| Page-number position | bottom_center 70%, none 16%, bottom_right 7%, top_right 4%, top_left 1%, top_center 1% |
| Running header on p2+ | 48% of papers |

## Front matter

| Metric | Median | IQR | Range |
|---|---|---|---|
| Abstract length (words) | **176** | 149–207 | 1–475 |
| Abstract y-position on p1 (fraction of height) | **0.35** | 0.29–0.47 | 0.19–0.79 |
| Abstract width (fraction of page) | **0.53** | 0.41–0.65 | 0.06–0.83 |

| Categorical | Distribution |
|---|---|
| Abstract heading detected on p1 | 81% of papers |
| Title centred | 82% |
| Keywords / index terms line | 12% |
| Table of contents | 4% |

## Floats

| Metric | Median | IQR | Range |
|---|---|---|---|
| Figures per paper | **7** | 3–14 | 0–94 |
| Tables per paper | **5** | 1–9 | 0–49 |
| Figures per page | **0.25** | 0.11–0.43 | 0.00–1.11 |
| Figure caption length (words) | **22** | 13–32 | 2–56 |
| Table caption length (words) | **18** | 12–28 | 4–52 |
| Display equations | **4** | 0–11 | 0–64 |
| Heading depth (max numbering level) | **2** | 2–3 | 0–4 |

| Categorical | Distribution |
|---|---|
| Figure placement | inline 66%, top_of_column 18%, bottom_of_column 16% |
| Table placement | inline 77%, top_of_column 17%, bottom_of_column 6% |
| Figure width | full_width 64%, column 36% |
| Table width | full_width 59%, column 41% |
| Figure caption below the graphic | 94% (1401/1489 captions) |
| Table caption above the table body | 80% (625 measurable) |

## Structure

| Section | Present in |
|---|---|
| introduction | 92% |
| references | 81% |
| conclusion | 80% |
| related_work | 65% |
| experiments | 63% |
| abstract | 62% |
| method | 52% |
| analysis | 45% |
| acknowledg | 33% |
| appendix | 26% |
| limitations | 21% |
| results | 14% |
| ethics | 14% |
| reproducibility | 7% |

| Metric | Median | IQR | Range |
|---|---|---|---|
| Top-level sections | **7** | 5–9 | 0–13 |
| Share of headings that are numbered | **0.69** | 0.56–0.85 | 0.00–1.00 |
| References | **73** | 48–93 | 17–235 |
| References start (fraction of doc) | **0.47** | 0.32–0.69 | 0.02–0.97 |

- Related work section: **65%**
- Analysis/ablation section: **45%**
- Limitations section: **21%**
- Ethics/broader impact: **14%**
- Appendix: **26%**
- Reproducibility statement: **7%**
- Reference style: **author-year 60%**, numbered `[1]` 40% (ICLR/ICML/COLM 100% author-year; NeurIPS 100% numbered)

### Page budget inside the body (median share of body pages)

| Section | Share | n |
|---|---|---|
| abstract | **3%** | 85 |
| introduction | **13%** | 127 |
| related_work | **8%** | 90 |
| method | **26%** | 72 |
| experiments | **33%** | 87 |
| results | **22%** | 20 |
| analysis | **11%** | 62 |
| limitations | **4%** | 29 |
| conclusion | **2%** | 110 |

### Section order (conditional probabilities)

| Pair | A before B | papers with both |
|---|---|---|
| introduction → related_work | 99% | 86 |
| introduction → method | 96% | 68 |
| related_work → method | 59% | 49 |
| method → experiments | 86% | 51 |
| experiments → analysis | 87% | 38 |
| analysis → conclusion | 75% | 48 |
| experiments → conclusion | 90% | 79 |
| conclusion → references | 100% | 92 |
| abstract → introduction | 99% | 83 |
| limitations → conclusion | 28% | 25 |

## Corpus citation profile

- papers: 138; median citations 302; ≥500: 31; ≥1000: 7; max 9218

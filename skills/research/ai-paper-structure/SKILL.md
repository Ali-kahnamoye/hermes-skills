---
name: ai-paper-structure
description: "Use when writing an AI paper: measured 2026 layout norms."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [paper-writing, layout, typography, latex, figures, tables, references, ai-research]
    evidence: 138 top-cited 2026 AI papers, PyMuPDF geometric measurement
    related_skills: [scientific-writing, venue-templates, arxiv-paper-writer, paper-lookup]
---

# AI paper structure — what the most-used 2026 papers actually look like

This skill is about **form, not content**: page geometry, section order, where figures/tables go,
where the reference list starts, what front matter exists. Every number below was measured with
PyMuPDF on the PDFs themselves, not guessed from style guides.

**Corpus** (see `references/method.md`): 138 papers published/republished in 2026 in the
Artificial Intelligence subfield, ranked by citations in OpenAlex (median 302 citations, max 9,218,
31 papers ≥ 500). 82% are arXiv preprints, 8% ICLR, 5% ICML, 2% Nature-family. Full per-paper
table: `references/corpus.csv`.

> Google Scholar blocked this machine's IP (HTTP 403 "unusual traffic" on both the cloud browser and
the local profile), so citations and the corpus came from OpenAlex — the same cited-by signal,
machine-readable and reproducible. Say that out loud if the user asked specifically for Scholar.

Use it when drafting/restructuring an AI/ML paper, when a section order or figure placement feels
wrong, or when a venue template must be matched to what the field actually does.

## When to Use

- Starting a new AI/ML paper and deciding layout, section order, or page budget.
- Reviewing a draft whose shape feels off (intro too long, floats stranded at page tops, no appendix
  because the body is bloated).
- Advising a student on "how a paper should look" in 2026 AI venues.
- Checking one PDF against field norms: run `scripts/analyze_pdf_layout.py paper.pdf` and compare
  the JSON with sections 1–7 of this skill.

Do **not** use it for content advice (related-work coverage, experiment design, claims) — the
corpus was measured for form only.

## 1. The dominant page (measured)

| Property | Dominant value | Share / spread |
|---|---|---|
| Columns | **single column** | 83% (115/138); two-column 17% |
| Page size | **US Letter** (612×792 pt) | 71% Letter, 25% A4 |
| Body font | **serif, Times-like**, 10 pt | 97% serif; 10 pt in 83%, 11 pt in 14% |
| Text width (1-col) | **5.5 in** | 48% at 5.4–5.7 in, 31% at 6.2–6.7 in |
| Margins (1-col) | **1.5 in left/right** | 44% at 1.5 in, 24% at 1.0 in, 22% at 0.75 in |
| Line length | **~94 characters** | IQR 90–98 (two-column ≈ 57) |
| Lines per page | **~40** | IQR 34–46 |
| Density | ~3,350 chars / ~560 words per page | |
| Length | **~30 pages total, ~11 pages before the references** | total median 30 (IQR 20–47); body IQR 9–20 |

Interpretation: the modal top-cited AI paper is **not** a CVPR/ACL two-column page. It is a
roomy single-column preprint — the ICLR/NeurIPS/arXiv layout — at 10 pt with 5.5 in of text and
very generous margins. Two-column appears mostly in CVPR/ACL/ACM submissions and older surveys.

## 2. The dominant skeleton

Median **7 top-level sections** (mode 8). Headings are **numbered** (69% of headings carry a
number) and stop at **depth 2** (e.g. `3.1`); depth 3 exists but is rare.

| # | Section | Present in | Comes after | Typical share of body pages |
|---|---|---|---|---|
| — | Title + authors + affiliation | 100% | — | 0.3 page |
| — | Abstract (unnumbered) | 81% (detected on page 1) | title | 3% (~176 words) |
| 1 | Introduction | 92% | abstract (99%) | 13% |
| 2 | Related work | 65% | intro when placed early (99% of those) | 8% |
| 3 | Method / Approach | 52% under a method-like label | intro (96%) | **26%** |
| 4 | Experiments / Evaluation | 63% | method (86%) | **33%** |
| 5 | Analysis / Ablation / Discussion | 45% | experiments (87%) | 11% |
| 6 | Conclusion | 80% | analysis (75%), experiments (90%) | 2% |
| — | Limitations | 21% | **after** conclusion in 72% of papers that have it | 4% |
| — | References | 100% | conclusion (100%) | starts at 47% of the document |
| — | Appendix | 26% | after references | — |

Ordering probabilities (conditional on both sections existing) — use these as the default and only
deviate with a reason:

- abstract → introduction **99%** · introduction → related work **99%** · conclusion → references **100%**
- method → experiments **86%** · experiments → analysis **87%** · experiments → conclusion **90%**
- **related work → method only 59%**: a large minority (41%) move Related Work *after* the method
  or near the end (short related-work section, or a related-work appendix). Either is accepted.
- limitations before conclusion only 28% — the field puts limitations **after** the conclusion.

**Page budget** (the part most drafts get wrong): Experiments is the biggest section (33% of body
pages), Method second (26%), Introduction 13%, Analysis 11%, Related Work 8%, Conclusion 2%.
A draft where the introduction or related work is the longest section does not look like a 2026
top-cited paper. (Shares are per-section medians over papers that *have* the section, so a paper
that titles its experiments section "Results" contributes to the 22% results bucket instead —
they are not a strict partition.)

## 3. Front matter

- **Title**: 82% are centred, one to two lines, no more than ~15 words.
- **Authors**: one line, superscript numbers/letters for affiliations, emails usually in a footnote
  on page 1 (preprints) or omitted (double-blind).
- **Abstract**: median **176 words** (IQR 149–207). Starts at **35% of page height**, i.e. below the
  title block. In single column it spans the full text width; in two-column it is set to **one column
  (40% of page width)**. One paragraph, no citations in most cases, no subsections inside it.
- **Keywords**: only **12%** of papers have a keywords/index-terms line — do not add one unless the
  venue demands it.
- **Table of contents**: **4%**. The field does not use a TOC. If a document has a TOC it reads as a
  thesis/technical report, not a paper.
- Running header (short title or venue line, 8–9 pt) on pages 2+: **48%**.
- Page numbers: **bottom-centre in 70%**, absent in 16%.

## 4. Text body

The paragraph is the unit; there are no bullet lists in the body except contributions/limitations.
Measured: median **4 display equations** (IQR 0–11) — most AI papers are almost equation-free even
when they are about models. Section headings are sentence-case or Title Case, never ALL CAPS with
letter-spacing inside the body.

Practical rules that follow from the corpus:

1. One idea per paragraph, 4–8 sentences; no paragraph longer than ~12 lines.
2. Put every table/figure **near its first mention** — 66% of figures and 77% of tables are placed
   inline in the text flow, not floated to the top of a page.
3. Forward-reference figures from the text (`Figure 3`, `Table 2`) — measured median 20 figure
   mentions and 11 table mentions per paper, i.e. every float is referenced ~2–3 times.

## 5. Figures

| Property | Dominant | Share |
|---|---|---|
| Count | **7 per paper** | IQR 3–14; 0.25 per page |
| Width | **full text width** | 64% full-width, 36% single-column (2-col papers) |
| Caption position | **below the graphic** | 94% of 1,489 captions |
| Vertical placement | **inline, in the flow** | inline 66%, top of column 18%, bottom 16% |
| Caption length | **~22 words** (IQR 13–32) | 1–3 sentences, starts with `Figure N:` |

So: a figure goes where the reader needs it, spans the full measure when it is a plot or a system
diagram, and carries a caption under it that states *what is shown* and *what to notice*.

## 6. Tables

| Property | Dominant | Share |
|---|---|---|
| Count | **5 per paper** | IQR 1–9 |
| Width | **full text width** | 59% full-width, 41% column-width |
| Caption position | **above the table body** | 80% of measurable tables |
| Vertical placement | **inline** | inline 77%, top of column 17%, bottom 6% |
| Caption length | **~18 words** (IQR 12–28) | state metric + dataset + what bold means |

Rule of thumb from the corpus: main results go in a **full-width** table; ablations go in a
column-width table next to the analysis text; every table states its metric and the meaning of
bold/underline in the caption.

## 7. Lists, references, end matter

- **No TOC** (96% absent), no index, no list of figures.
- **References**: median **73 entries** (IQR 48–93). The list **starts at 47% of the document**
  (IQR 32–69%) — i.e. the reference list and appendix occupy the *second half* of the PDF.
  **Citation style: author-year is the majority (60%), numbered `[1]` is 40%.**
  ICLR / ICML / COLM preprints are 100% author-year (`Lu et al., 2026` via natbib); NeurIPS and
  IEEE/CVPR/ACM styles are numbered; arXiv preprints split 54/46. Choose the style of the venue you
  will submit to, and do not mix.
  The heading is a bare `References` (65% sentence case, 31% all caps; never `Bibliography` in CS).
- **Appendix**: 26% of papers, always after the references, titled `Appendix` / `A …`, holding
  proofs, extra results, prompts, and dataset cards.
- **Acknowledgments / funding**: 33%, a short unnumbered paragraph just before the references.
- **Limitations**: 21%, an unnumbered `Limitations` section after the conclusion (before references).
- **Ethics / broader impact**: 14%. **Reproducibility statement**: 7%.
- Total documents are long because of appendices: median 30 pages, but the *body* is ~11 pages
  before the references start.

## 8. The map of a dominant 11-page body

| Pages | Content |
|---|---|
| 1 | Title, authors, abstract (~176 words), start of Introduction — often the first figure already |
| 1–2 | Introduction: problem, gap, contributions as 3–4 bullets |
| 2–3 | Related work (or defer to §6/appendix) |
| 3–5 | Method: formulation, one architecture diagram as Figure 1/2, ~4 display equations |
| 5–8 | Experiments: setup table, main results table (full width), 2–4 plots |
| 8–9 | Analysis / ablations |
| 9 | Conclusion (2–4 sentences) + Limitations (optional) + Acknowledgments (optional) |
| 9–11 | References (73 entries, ~2–3 pages) |
| 11+ | Appendix: proofs, extra results, prompts |

## 9. Pre-submission checklist (layout only)

- [ ] Single column, 10 pt serif, ~5.5 in text width, 1.5 in side margins (unless the venue template says otherwise — the template wins).
- [ ] Abstract 150–210 words, one paragraph, no citations, full width on page 1.
- [ ] No table of contents, no keywords line (unless required).
- [ ] 7±3 top-level sections, numbered, depth ≤ 2, order per §2.
- [ ] Experiments is the longest section; conclusion ≤ 5 sentences.
- [ ] Every figure: caption below, ~20 words, referenced from the text.
- [ ] Every table: caption above, ~18 words, states metric and bold meaning.
- [ ] 5–9 figures and 3–6 tables for a 10-page body; floats inline near first mention.
- [ ] Related work short (≤ 1 page) or moved after the method.
- [ ] References 50–100 entries, numbered, starting around the middle of the PDF.
- [ ] Limitations after the conclusion; appendix after the references.

## 10. Anti-patterns (absent from the top-cited corpus)

- A table of contents, list of figures, or index in a paper PDF.
- A two-column layout for a single-model LLM paper (two-column is for CV/CL venue templates).
- Introduction or Related Work longer than the method or experiments.
- Figures floated to the top of a page far from their first mention.
- Captions that describe the plot instead of the finding.
- Keywords lists, abstracts longer than 250 words, abstracts containing citations.

## 11. خلاصه فارسی

- مقاله‌های پراستناد ۲۰۲۶ هوش مصنوعی **یک‌ستونه**اند: کاغذ Letter، فونت سریف ۱۰، عرض متن ۵.۵ اینچ، حاشیه ۱.۵ اینچ، ~۹۴ کاراکتر در خط، ~۴۰ خط در صفحه.
- بدنه ≈ ۱۱ صفحه تا شروع منابع، کل فایل ≈ ۳۰ صفحه (بقیه اپندیکس).
- اسکلت غالب: چکیده (~۱۷۶ کلمه) ← مقدمه ← کارهای مرتبط ← روش ← آزمایش ← تحلیل ← نتیجه ← محدودیت‌ها ← منابع ← اپندیکس. ۷ سکشن سطح‌اول، شماره‌دار، حداکثر دو سطح.
- سهم صفحات: آزمایش ۳۳٪، روش ۲۶٪، مقدمه ۱۳٪، تحلیل ۱۱٪، کارهای مرتبط ۸٪، نتیجه ۲٪ — مقدمه و کارهای مرتبط نباید بلندترین بخش باشند.
- شکل‌ها: ~۷ عدد، تمام‌عرض، **زیرنویس زیر شکل** (~۲۲ کلمه)، داخل متن و نزدیک اولین ارجاع (۶۶٪ inline).
- جدول‌ها: ~۵ عدد، تمام‌عرض، **عنوان بالای جدول** (~۱۸ کلمه)، داخل متن (۷۷٪).
- فهرست مطالب ندارد (۴٪)؛ کلیدواژه ندارد (۱۲٪)؛ منابع شماره‌دار ~۷۳ مورد که از نیمه سند شروع می‌شود (۴۷٪).
- برای گزارش فارسی همین هندسه را با قالب دانشگاهی جایگزین کن؛ اما ترتیب بخش‌ها و سهم صفحات را نگه دار.

## 12. Files

| File | Content |
|---|---|
| `references/measurements.md` | every distribution table, per-feature, with IQRs |
| `references/corpus.csv` | the 138 papers: citations, template, pages, columns, floats, refs, section sequence |
| `references/method.md` | how the corpus was selected and how to re-run / extend it |
| `templates/dominant-paper.tex` | skeleton that matches the measured modal layout (article class, standard packages) |
| `scripts/analyze_pdf_layout.py` | the measurement script (works on any paper PDF) |
| `scripts/pipeline.sh` | corpus → PDFs → measurements → aggregates, end to end |
| `assets/anatomy.html` | the visual map of the dominant page |

To measure a *new* paper against these norms: `python scripts/analyze_pdf_layout.py paper.pdf`
and compare with sections 1–7. To refresh the corpus later, run `scripts/pipeline.sh` (needs network).

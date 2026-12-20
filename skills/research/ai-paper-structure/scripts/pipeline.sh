#!/usr/bin/env bash
# Corpus -> PDFs -> measurements -> aggregates, for the ai-paper-structure skill.
# Needs: python 3.10+, pymupdf (pip install pymupdf), network access.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"
echo "working dir: $WORK"
cp "$HERE/fetch_corpus.py" "$HERE/analyze_pdf_layout.py" "$HERE/aggregate.py" "$WORK/"
cd "$WORK"

python fetch_corpus.py                       # pool_raw.json, manifest.json, pdfs/, download_results.json
mkdir -p results
for f in pdfs/*.pdf; do
  python analyze_pdf_layout.py "$f" > "results/$(basename "${f%.pdf}").json" || true
done
python aggregate.py                          # aggregate.json, corpus.csv

echo
echo "done. copy results/, corpus.csv and aggregate.json into the skill's references/ if you want to refresh them."

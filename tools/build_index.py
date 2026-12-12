#!/usr/bin/env python3
"""Build README.md + index.json for the hermes-skills archive repo.

Usage: python3 tools/build_index.py <repo-root>
"""
import datetime
import json
import os
import re
import sys
from collections import defaultdict, OrderedDict

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
SKILLS = os.path.join(ROOT, "skills")


def human(n):
    if n >= 1048576:
        return f"{n / 1048576:.1f} MB"
    if n >= 1024:
        return f"{n / 1024:.0f} KB"
    return f"{n} B"


def parse_frontmatter(text):
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n", text, re.S)
    if not m:
        return {}, []
    block = m.group(1)
    data, tags = {}, []
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        km = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not km:
            i += 1
            continue
        key, val = km.group(1), km.group(2).strip()
        if val in ("|", ">", "|-", ">-", "|+", ">+"):
            folded = val.startswith(">")
            body = []
            i += 1
            while i < len(lines) and (lines[i].strip() == "" or lines[i].startswith((" ", "\t"))):
                body.append(lines[i].strip())
                i += 1
            while body and not body[-1]:
                body.pop()
            text_val = " ".join(x for x in body if x) if folded else "\n".join(body).strip("\n")
            data[key] = re.sub(r"\s+", " ", text_val).strip()
            continue
        data[key] = val.strip().strip("'\"")
        i += 1
    tm = re.search(r"^\s*tags:\s*\[([^\]]*)\]", block, re.M)
    if tm:
        tags = [t.strip().strip("'\"") for t in tm.group(1).split(",") if t.strip()]
    return data, tags


def category_blurb(cat_dir):
    """One-line description from the category's DESCRIPTION.md, if any."""
    for fname in ("DESCRIPTION.md", "README.md"):
        path = os.path.join(cat_dir, fname)
        if not os.path.isfile(path):
            continue
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                text = f.read(4000)
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if meta.get("description"):
            return meta["description"]
        body = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.S).strip()
        first = body.split("\n\n")[0].replace("\n", " ").strip()
        if first:
            return first
    return ""


skills = []
for dirpath, dirnames, filenames in os.walk(SKILLS):
    dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
    if "SKILL.md" not in filenames:
        continue
    rel = os.path.relpath(dirpath, SKILLS).replace("\\", "/")
    try:
        with open(os.path.join(dirpath, "SKILL.md"), "r", encoding="utf-8", errors="replace") as f:
            head = f.read(12000)
    except OSError:
        head = ""
    meta, tags = parse_frontmatter(head)
    parts = rel.split("/")
    category = parts[0] if len(parts) > 1 else "uncategorized"
    name = meta.get("name") or parts[-1]
    nfiles = nbytes = 0
    subdirs = set()
    for dp, dn, fn in os.walk(dirpath):
        dn[:] = [d for d in dn if d != "__pycache__"]
        for f in fn:
            nfiles += 1
            try:
                nbytes += os.path.getsize(os.path.join(dp, f))
            except OSError:
                pass
        subdirs.update(dn)
    skills.append(
        OrderedDict(
            name=name,
            description=meta.get("description", ""),
            category=category,
            path=f"skills/{rel}",
            skill_md=f"skills/{rel}/SKILL.md",
            version=meta.get("version", ""),
            author=meta.get("author", ""),
            license=meta.get("license", ""),
            tags=tags,
            files=nfiles,
            bytes=nbytes,
            dirs=sorted(subdirs),
        )
    )

skills.sort(key=lambda s: (s["category"].lower(), s["name"].lower()))
by_cat = defaultdict(list)
for s in skills:
    by_cat[s["category"]].append(s)

total_files = sum(s["files"] for s in skills)
total_bytes = sum(s["bytes"] for s in skills)
today = datetime.date.today().isoformat()
blurbs = {c: category_blurb(os.path.join(SKILLS, c)) for c in by_cat}


def short(desc, limit=150):
    if not desc:
        return "—"
    desc = desc.replace("|", "\\|")
    if len(desc) <= limit:
        return desc
    return desc[:limit].rsplit(" ", 1)[0] + "…"


L = []
A = L.append
A("# Hermes Skills — آرشیو مهارت‌های Hermes")
A("")
A(
    f"**{len(skills)} مهارت · {len(by_cat)} دسته · {total_files:,} فایل · {human(total_bytes)}** "
    "— اسنپ‌شات کاملِ پوشهٔ `skills/` یک پروفایل Hermes Agent: متن هر مهارت به‌صورت Markdown "
    "به‌همراه رفرنس‌ها، اسکریپت‌ها، قالب‌ها و دارایی‌های همان مهارت — همان چیزی که Hermes برای اجرای "
    "مهارت می‌خواند، نه فقط یک خلاصه."
)
A("")
A("> Hermes Agent ([مستندات](https://hermes-agent.nousresearch.com/docs)) مهارت‌ها را از پوشهٔ")
A("> `~/AppData/Local/hermes/skills/` می‌خواند؛ هر مهارت یک پوشه با `SKILL.md` است.")
A("> این مخزن نسخهٔ پشتیبان و قابل‌مرورِ همان پوشه است و می‌شود دوباره نصبش کرد.")
A("")
A("## نصب دوباره")
A("")
A("```powershell")
A("# Windows / PowerShell — همه")
A("pwsh -File ./install.ps1")
A("# فقط چند مهارت")
A("pwsh -File ./install.ps1 -Name github,ecc-engineering,persian-seminar-deck")
A("```")
A("")
A("```bash")
A("# Linux / macOS / Git Bash")
A("./install.sh                    # همه")
A("./install.sh github caveman     # فقط این‌ها")
A("```")
A("")
A("مقصد پیش‌فرض `~/AppData/Local/hermes/skills` (ویندوز) یا `~/.hermes/skills` است و با")
A("متغیر محیطی `HERMES_SKILLS` عوض می‌شود. نصب دستی هم ساده است: پوشهٔ مهارت را داخل")
A("`skills/` بگذارید — نام پوشه = نام مهارت و `SKILL.md` در ریشهٔ آن.")
A("")
A("## ساختار")
A("")
A("```")
A("skills/<category>/<skill-name>/")
A("├── SKILL.md        # تعریف مهارت: frontmatter (name/description/tags) + دستورالعمل")
A("├── references/     # مرجع‌های تفصیلی که SKILL.md به آن‌ها ارجاع می‌دهد")
A("├── scripts/        # اسکریپت‌های اجرایی مهارت")
A("├── templates/      # قالب‌های آماده")
A("└── assets/         # تصویر، فونت، دادهٔ نمونه")
A("```")
A("")
A("`index.json` فهرست ماشین‌خوان است: نام، توضیح کامل، دسته، مسیر، نسخه، نویسنده، تگ‌ها، تعداد")
A("فایل و حجم برای هر مهارت. `README.md` هم از همان داده ساخته می‌شود:")
A("")
A("```bash")
A("pwsh -File ./tools/sync.ps1      # کپی از پروفایل فعلی + بازسازی README و index.json")
A("./tools/sync.sh                 # همان کار در bash")
A("```")
A("")
A("## دسته‌ها")
A("")
A("| دسته | مهارت | حجم |")
A("|---|---:|---:|")
for cat in sorted(by_cat, key=lambda c: (-len(by_cat[c]), c)):
    A(f"| [`{cat}`](skills/{cat}/) | {len(by_cat[cat])} | {human(sum(i['bytes'] for i in by_cat[cat]))} |")
A("")
A("## فهرست مهارت‌ها")
A("")
for cat in sorted(by_cat):
    A(f"### {cat} — {len(by_cat[cat])} skills")
    if blurbs.get(cat):
        A("")
        A(f"_{blurbs[cat]}_")
    A("")
    A("| Skill | What it covers | Size |")
    A("|---|---|---:|")
    for s in by_cat[cat]:
        A(f"| [`{s['name']}`]({s['path']}/) | {short(s['description'])} | {human(s['bytes'])} |")
    A("")
A("---")
A("")
A("## منابع و لایسنس")
A("")
A("بخشی از مهارت‌ها نوشتهٔ همین پروفایل است و بخشی از پروژه‌های متن‌باز یا کاتالوگ مهارت‌های")
A("Hermes گرفته شده — Ruflo (ruvnet)، مجموعهٔ ECC، مهارت‌های Anthropic/Claude، و مهارت‌های جامعه.")
A("هر مهارت نویسنده و لایسنس خودش را در frontmatter همان `SKILL.md` نگه داشته؛ این مخزن فقط")
A("پشتیبان/توزیع است و لایسنس هیچ فایلی را تغییر نمی‌دهد. جزئیات در [`NOTICE.md`](NOTICE.md).")
A("")
A(f"_آخرین همگام‌سازی: {today}_")
A("")

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L))

with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(
        {
            "generated": today,
            "skill_count": len(skills),
            "total_files": total_files,
            "total_bytes": total_bytes,
            "categories": {c: len(v) for c, v in sorted(by_cat.items())},
            "skills": skills,
        },
        f,
        ensure_ascii=False,
        indent=2,
    )

print(f"skills={len(skills)} categories={len(by_cat)} files={total_files} bytes={total_bytes}")
missing = [s["name"] for s in skills if not s["description"]]
print("missing description:", missing)

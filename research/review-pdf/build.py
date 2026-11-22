#!/usr/bin/env python3
"""Build the designed review PDF of the saudi-context skill (skill content only, no research).

Usage: python3 research/review-pdf/build.py OUT.pdf
Needs pandoc, chromium, pdfinfo and pdftotext. Fonts (IBM Plex, OFL) are downloaded into
research/review-pdf/fonts/ on first run (git-ignored).

Two passes: the first render finds each chapter's page number, the second prints the
contents page with those numbers.
"""
import os, re, subprocess, sys, datetime, html, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "skills", "saudi-context"))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "saudi-context-review.pdf")
WORK = os.path.join(HERE, "build")
os.makedirs(WORK, exist_ok=True)

FONT_BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = ["ibmplexsans/IBMPlexSans[wdth,wght].ttf", "ibmplexsans/IBMPlexSans-Italic[wdth,wght].ttf",
         "ibmplexsansarabic/IBMPlexSansArabic-Regular.ttf", "ibmplexsansarabic/IBMPlexSansArabic-Medium.ttf",
         "ibmplexsansarabic/IBMPlexSansArabic-SemiBold.ttf", "ibmplexsansarabic/IBMPlexSansArabic-Bold.ttf",
         "ibmplexmono/IBMPlexMono-Regular.ttf", "ibmplexmono/IBMPlexMono-Medium.ttf",
         "ibmplexserif/IBMPlexSerif-SemiBold.ttf", "ibmplexserif/IBMPlexSerif-Regular.ttf"]
os.makedirs(os.path.join(HERE, "fonts"), exist_ok=True)
for f in FONTS:
    dest = os.path.join(HERE, "fonts", os.path.basename(f))
    if not os.path.exists(dest):
        url = FONT_BASE + f.replace("[", "%5B").replace("]", "%5D")
        urllib.request.urlretrieve(url, dest)

def ls(d):
    return sorted(f"{d}/{f}" for f in os.listdir(os.path.join(REPO, d)) if f.endswith(".md"))

def present(paths):
    return [p for p in paths if os.path.exists(os.path.join(REPO, p))]

GROUPS = [
    ("Country and daily life", "History, government, regions, everyday life, public services and religion in practice.",
     present(["references/core/country-primer.md", "references/core/everyday-life.md",
              "references/core/government-services.md", "references/core/government-directory.md",
              "references/core/islam-in-practice.md", "references/core/calendar-time.md"])),
    ("Language and content", "Register, terminology, tone, copy, transcreation, Arabic quality, poetry, religious text and production.",
     present(["references/language/dialects.md", "references/language/glossary.md",
              "references/language/communication-defaults.md", "references/language/copywriting.md",
              "references/language/transcreation.md", "references/language/arabic-slop.md",
              "references/language/poetry.md", "references/language/religious-text.md",
              "references/business/content-production.md", "references/language/speech-technology.md"])),
    ("Business and markets", "Marketing, apps, sales, operations, practice, Vision 2030, culture, ownership and documents.",
     present(["references/business/marketing.md", "references/business/consumer-apps.md",
              "references/business/sales-ecommerce.md", "references/business/operations.md",
              "references/business/best-practices.md", "references/business/vision-2030.md",
              "references/business/business-culture.md", "references/business/cultural-differences.md",
              "references/business/company-ownership.md", "references/business/official-documents.md",
              "references/business/events.md", "references/business/product-research.md",
              "references/business/energy-utilities.md"])),
    ("Sectors", "Sector rules that sit on top of the general references.", ls("references/sectors")),
    ("Law and compliance", "The legal system, tax and e-invoicing, data protection and sources.",
     present(["references/compliance/legal-system.md", "references/compliance/tax-einvoicing.md",
              "references/compliance/data-protection.md", "references/core/sources.md"])),
    ("Software", "Launching products, developer resources, Arabic UI, search, forms, fields and tools.",
     present(["references/localization/digital-product-launch.md", "references/localization/developer-resources.md",
              "references/localization/arabic-ui.md", "references/localization/search-and-discovery.md",
              "references/localization/forms-and-fields.md", "references/localization/license-plates.md",
              "references/localization/cloud-and-ai-providers.md"])
     + ls("references/localization/fields") + present(["references/core/tools.md", "scripts/README.md"])),
    ("Worked examples", "Complete deliverables to adapt, not copy.", ls("references/examples")),
]

for area in ("core", "language", "business", "sectors", "compliance", "localization"):
    directory = f"references/citations/{area}"
    files = ls(directory)
    if area == "localization":
        files += ls(f"{directory}/fields")
    GROUPS.append((f"Sources: {area}", "Evidence for the corresponding topic guides.", files))

listed = [f for _, _, fs in GROUPS for f in fs]
all_refs = sorted(os.path.relpath(os.path.join(d, f), REPO)
                  for d, _, fs in os.walk(os.path.join(REPO, "references")) for f in fs if f.endswith(".md"))
missing = sorted(set(all_refs) - set(listed))
if missing:
    sys.exit(f"not in reading order: {missing}")

def anchor(path):
    return "f-" + re.sub(r"[^a-z0-9]+", "-", path.lower().removesuffix(".md")).strip("-")

def title_of(path):
    for l in open(os.path.join(REPO, path), encoding="utf-8"):
        if l.startswith("# "):
            return l[2:].strip()
    return path

def rewrite_links(text, path):
    base = os.path.dirname(path)
    def repl(m):
        label, target = m.group(1), m.group(2)
        if "://" in target or target.startswith(("#", "mailto:")):
            return m.group(0)
        resolved = os.path.normpath(os.path.join(base, target.split("#")[0]))
        if resolved in listed or resolved == "SKILL.md":
            if label.strip("`").endswith(".md") or "/" in label:
                label = title_of(resolved)
            return f"[{label}](#{anchor(resolved)})"
        return label
    return re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", repl, text)

LABELS = {"verify": "verify", "unverified": "unverified", "secondary-only": "secondary",
          "inferred": "inferred", "de facto": "defacto", "product default": "product",
          "not publicly documented": "undoc"}
MARK = {}

def chip(word):
    return f'<span class="lbl lbl-{LABELS[word.lower()]}">{html.escape(word.lower())}</span>'

def style_labels(text):
    out = []
    for seg in re.split(r"(```.*?```|`[^`\n]*`)", text, flags=re.S):
        if seg.startswith("`"):
            out.append(seg); continue
        # Match the source text once so generated label markup stays intact.
        seg = re.sub(
            r"\*\*(verify|unverified|secondary-only|inferred|de facto|product default|not publicly documented)\*\*"
            r"|(?<![\w-])(secondary-only|unverified)(?![\w-])"
            r"|(?:(?<=[(;,] )|(?<=\())(inferred|de facto|verify)(?=[);,])",
            lambda m: chip(m[m.lastindex]),
            seg,
            flags=re.I,
        )
        seg = re.sub(r"«[^«»\n]*[؀-ۿ][^«»\n]*»", lambda m: f'<bdi dir="rtl" lang="ar">{m.group(0)}</bdi>', seg)
        seg = seg.replace("[verify]", '<span class="lbl lbl-verify">verify</span>')
        out.append(seg)
    return "".join(out)

SECTION_CLASS = {"Defaults": "sec-defaults", "Decision guide": "sec-decision", "Core knowledge": "sec-core",
                 "Check before delivering": "sec-check", "Sources": "sec-sources", "References": "sec-core",
                 "Before delivering": "sec-check"}

def load(path, part, num):
    text = open(os.path.join(REPO, path), encoding="utf-8").read()
    if path == "SKILL.md":
        text = text[re.match(r"---\n(.*?)\n---\n", text, re.S).end():]
        text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
    text = style_labels(rewrite_links(text, path))
    out, in_sources, seen_h1 = [], False, False
    for l in text.split("\n"):
        if l.startswith("# ") and not seen_h1:
            seen_h1 = True
            out.append(f'<header class="chapter" id="{anchor(path)}">'
                       f'<p class="kicker"><span class="num">{num}</span><span class="partname">{html.escape(part)}</span></p>'
                       f'<h1 class="chaptitle">{html.escape(l[2:].strip())}</h1>'
                       f'<p class="path">{html.escape(path)}<span class="pgmark">@@{MARK[anchor(path)]}@@</span></p>'
                       f'</header>\n')
            continue
        m = re.match(r"^## (.+?)\s*$", l)
        if m:
            name = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            cls = SECTION_CLASS.get(name, "")
            if name == "Sources" and not in_sources:
                out.append('\n<div class="sources">\n'); in_sources = True
            out.append(f"## {m.group(1)}" + (f" {{.{cls}}}" if cls else ""))
            continue
        out.append(l)
    if in_sources:
        out.append("\n</div>\n")
    return "\n".join(out)

commit = subprocess.run(["git", "-C", REPO, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
skill = open(os.path.join(REPO, "SKILL.md"), encoding="utf-8").read()
m_u = re.search(r"Last (?:updated|reviewed) (\d{4}-\d{2}-\d{2})", skill)
updated = m_u.group(1) if m_u else "n/a"
today = datetime.date.today().strftime("%-d %B %Y")
nfiles = len(all_refs)
for i, f in enumerate(["SKILL.md"] + listed):
    MARK[anchor(f)] = f"{i:03d}"
RMARK = {v: k for k, v in MARK.items()}

def render(pages):
    pg = lambda a: str(pages.get(a, "")) if pages else ""
    legend = "".join(f"<tr><td>{chip(k)}</td><td>{v}</td></tr>" for k, v in [
        ("verify", "Regulated or changing. Check the official source before relying on it. On Arabic lines it means a native reader should confirm the wording."),
        ("unverified", "No reliable source found yet."),
        ("secondary-only", "Supported only by news, vendors or law-firm summaries."),
        ("inferred", "Derived here from a source, not stated by it."),
        ("de facto", "Common practice without an official text."),
        ("product default", "A pattern taken from a shipped Saudi product."),
        ("not publicly documented", "No public format or rule exists; accept free text.")])
    parts = [f"""<section class="cover"><div class="band"></div><div class="cover-body">
<p class="eyebrow">Agent skill · Review copy</p>
<h1 class="title">Saudi Context</h1>
<p class="ar-title" lang="ar" dir="rtl">السياق السعودي</p>
<p class="lede">Defaults, rules and checks that AI agents follow when they write, sell, build or advise for Saudi Arabia.</p>
<dl class="meta"><dt>Version</dt><dd>Commit {commit} · content last reviewed {updated}</dd>
<dt>Printed</dt><dd>{today}</dd>
<dt>Scope</dt><dd>The router and {nfiles} reference files, plus the scripts guide. Research and changelog excluded.</dd></dl>
</div><div class="cover-foot">Not legal, tax, investment or religious advice. Regulated figures are marked for verification.</div></section>

<section class="howto"><h2 class="pageh">How to read and review</h2><div class="cols"><div>
<h3>How the skill works</h3>
<p>Agents load <b>SKILL.md</b> first. Its routing table, grouped by area, sends each task to the references it needs, so a Ramadan campaign reads marketing, content production, copywriting and the calendar, while a sign-up form reads forms, Arabic UI and data protection.</p>
<p>Topic guides generally have five parts: <span class="secname">Defaults</span>, <span class="secname">Decision guide</span>, <span class="secname">Core knowledge</span>, <span class="secname">Check before delivering</span> and <span class="secname">Sources</span>.</p>
<h3>What we'd like from you</h3>
<ul><li>Facts that are wrong, missing or out of date.</li><li>Arabic that reads as translated, non-Saudi or unnatural.</li><li>Rules that conflict across chapters.</li><li>Advice a Saudi practitioner would disagree with.</li></ul>
<p>Please cite the chapter number and the line.</p></div>
<div><h3>Claim labels</h3><table class="legend">{legend}</table></div></div></section>
"""]
    toc = ['<nav class="toc"><h2 class="pageh">Contents</h2>',
           f'<div class="toc-start"><a href="#{anchor("SKILL.md")}"><span class="tnum">00</span>'
           f'<span class="ttl">The router: SKILL.md</span><span class="tpg">{pg(anchor("SKILL.md"))}</span></a></div>']
    for gi, (group, blurb, files) in enumerate(GROUPS, 1):
        toc.append(f'<div class="toc-group"><p class="toc-part"><span>{gi:02d}</span> {html.escape(group)}</p>')
        for fi, f in enumerate(files, 1):
            toc.append(f'<a href="#{anchor(f)}"><span class="tnum">{gi}.{fi}</span>'
                       f'<span class="ttl">{html.escape(title_of(f))}</span><span class="tpg">{pg(anchor(f))}</span></a>')
        toc.append('</div>')
    toc.append('</nav>')
    parts.append("\n".join(toc))
    parts.append("\n\n" + load("SKILL.md", "Start here", "00"))
    for gi, (group, blurb, files) in enumerate(GROUPS, 1):
        items = "".join(f'<li><span>{gi}.{fi}</span>{html.escape(title_of(f))}</li>' for fi, f in enumerate(files, 1))
        parts.append(f'\n\n<section class="part"><p class="partnum">{gi:02d}</p><h2 class="parttitle">{html.escape(group)}</h2>'
                     f'<p class="partblurb">{html.escape(blurb)}</p><ol class="partlist">{items}</ol></section>\n\n')
        for fi, f in enumerate(files, 1):
            parts.append("\n\n" + load(f, group, f"{gi}.{fi}"))
    return "\n".join(parts)

def to_pdf(md_text, out_pdf):
    src = os.path.join(WORK, "skill.md")
    open(src, "w", encoding="utf-8").write(md_text)
    page = os.path.join(WORK, "skill.html")
    subprocess.run(["pandoc", src, "-f",
                    "markdown+pipe_tables+raw_html+task_lists+lists_without_preceding_blankline-implicit_figures-tex_math_dollars-smart",
                    "-t", "html5", "-s", "--metadata", "title=Saudi Context · review copy", "--metadata", "lang=en",
                    "--css", os.path.join(HERE, "style.css"), "-o", page], check=True)
    subprocess.run(["chromium", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", f"--print-to-pdf={out_pdf}", "file://" + page],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

tmp = os.path.join(WORK, "pass1.pdf")
to_pdf(render(None), tmp)
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", tmp], capture_output=True, text=True).stdout).group(1))
pages = {}
for p in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), tmp, "-"], capture_output=True, text=True).stdout
    t = re.sub(r"[‎‏‪-‮⁦-⁩]", "", t)
    for k in re.findall(r"@@[\s@]*(\d{3})", t):
        pages.setdefault(RMARK[k], p)
final = re.sub(r"@@\d{3}@@", "", render(pages))
to_pdf(final, OUT)
print("wrote", OUT, "chapters located:", len(pages), "of", len(listed) + 1)

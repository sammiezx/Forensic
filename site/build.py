#!/usr/bin/env python3
"""
Static site generator for the M.Sc. Forensic Science Semester-I study course.

Zero dependencies — pure standard library, so CI needs no pip install.
Converts the markdown content tree into a browsable site in `_site/`.

Usage:
    python3 site/build.py            # build into _site/
    python3 site/build.py --serve    # build, then serve on http://localhost:8000
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(__file__).resolve().parent
OUT = ROOT / "_site"

SITE_TITLE = "M.Sc. Forensic Science"
SITE_SUBTITLE = "Semester I · NFSU"


# --------------------------------------------------------------------------- #
#  Markdown → HTML  (a small, deliberate subset: exactly what this repo uses)
# --------------------------------------------------------------------------- #

ENTITY = re.compile(r"&(?![a-zA-Z][a-zA-Z0-9]*;|#[0-9]+;|#x[0-9a-fA-F]+;)")


def esc(text: str) -> str:
    """Escape HTML while preserving existing entities such as &middot;."""
    text = ENTITY.sub("&amp;", text)
    return text.replace("<", "&lt;").replace(">", "&gt;")


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_]+", "-", text).strip("-") or "section"


def rewrite_link(url: str) -> str:
    """Point markdown links at their generated HTML counterparts."""
    if re.match(r"^(https?:|mailto:|#)", url):
        return url
    base, _, frag = url.partition("#")
    if base.endswith("README.md"):
        base = base[: -len("README.md")] + "index.html"
    elif base.endswith(".md"):
        base = base[:-3] + ".html"
    return base + (("#" + frag) if frag else "")


CODE_SPAN = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
ESCAPED = re.compile(r"\\([*_`|\\])")
BOLD_ITALIC = re.compile(r"\*\*\*(?=\S)(.+?)(?<=\S)\*\*\*")
BOLD = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*")
ITALIC_STAR = re.compile(r"(?<![\*\w])\*(?=\S)([^*]+?)(?<=\S)\*(?![\*\w])")
ITALIC_US = re.compile(r"(?<![\w`_])_(?=\S)([^_]+?)(?<=\S)_(?![\w_])")


def inline(text: str) -> str:
    """Inline markdown. Code spans are protected before anything else runs."""
    spans: list[str] = []

    def stash(m: re.Match) -> str:
        spans.append(esc(m.group(1)))
        return f"\x00CODE{len(spans) - 1}\x00"

    text = CODE_SPAN.sub(stash, text)

    # Backslash-escaped punctuation is literal — hide it from the emphasis passes.
    escapes: list[str] = []

    def hide(m: re.Match) -> str:
        escapes.append(m.group(1))
        return f"\x02ESC{len(escapes) - 1}\x02"

    text = ESCAPED.sub(hide, text)
    text = esc(text)
    text = LINK.sub(
        lambda m: f'<a href="{rewrite_link(m.group(2))}">{m.group(1)}</a>', text
    )
    text = BOLD_ITALIC.sub(r"<strong><em>\1</em></strong>", text)
    text = BOLD.sub(r"<strong>\1</strong>", text)
    text = ITALIC_STAR.sub(r"<em>\1</em>", text)
    text = ITALIC_US.sub(r"<em>\1</em>", text)
    for i, ch in enumerate(escapes):
        text = text.replace(f"\x02ESC{i}\x02", esc(ch))
    for i, span in enumerate(spans):
        text = text.replace(f"\x00CODE{i}\x00", f"<code>{span}</code>")
    return text


TASK = re.compile(r"^\[([ xX~])\]\s*")


def split_row(line: str) -> list[str]:
    """Split a table row on unescaped pipes; `\\|` is a literal pipe in a cell."""
    cells = line.strip().strip("|").replace("\\|", "\x01").split("|")
    return [c.strip().replace("\x01", "|") for c in cells]


class Renderer:
    """Block-level markdown renderer. Tracks headings and checkbox count."""

    def __init__(self) -> None:
        self.headings: list[tuple[int, str, str]] = []
        self.tasks = 0
        self.plain: list[str] = []

    # -- helpers ----------------------------------------------------------- #

    def checkbox(self, state: str) -> str:
        idx = self.tasks
        self.tasks += 1
        checked = " checked" if state.lower() == "x" else ""
        partial = ' data-partial="1"' if state == "~" else ""
        return (
            f'<input type="checkbox" class="task" data-task="{idx}"{checked}{partial}>'
        )

    def cell(self, text: str) -> str:
        """Table cell — bare [ ] / [x] become live checkboxes."""
        stripped = text.strip()
        if stripped in ("[ ]", "[x]", "[X]", "[~]"):
            return self.checkbox(stripped[1])
        return inline(stripped)

    # -- main loop ---------------------------------------------------------- #

    def render(self, md: str) -> str:
        lines = md.replace("\r\n", "\n").split("\n")
        out: list[str] = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            stripped = line.strip()

            # blank
            if not stripped:
                i += 1
                continue

            # html comment block
            if stripped.startswith("<!--"):
                while i < n and "-->" not in lines[i]:
                    i += 1
                i += 1
                continue

            # fenced code
            if stripped.startswith("```"):
                lang = stripped[3:].strip()
                i += 1
                buf: list[str] = []
                while i < n and not lines[i].strip().startswith("```"):
                    buf.append(lines[i])
                    i += 1
                i += 1
                cls = f' class="lang-{lang}"' if lang else ""
                out.append(
                    f"<pre><code{cls}>" + esc("\n".join(buf)) + "</code></pre>"
                )
                continue

            # horizontal rule
            if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", stripped):
                out.append("<hr>")
                i += 1
                continue

            # heading
            m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
            if m:
                level = len(m.group(1))
                raw = m.group(2).strip()
                text = inline(raw)
                anchor = slugify(raw)
                self.headings.append((level, re.sub(r"<[^>]+>", "", text), anchor))
                self.plain.append(re.sub(r"<[^>]+>", "", text))
                out.append(
                    f'<h{level} id="{anchor}">{text}'
                    f'<a class="anchor" href="#{anchor}" aria-label="Link to this section">#</a>'
                    f"</h{level}>"
                )
                i += 1
                continue

            # table
            if stripped.startswith("|") and i + 1 < n and re.fullmatch(
                r"\|[\s:|-]+\|", lines[i + 1].strip()
            ):
                header = split_row(stripped)
                i += 2
                rows: list[list[str]] = []
                while i < n and lines[i].strip().startswith("|"):
                    rows.append(split_row(lines[i].strip()))
                    i += 1
                head = "".join(f"<th>{self.cell(c)}</th>" for c in header)
                body = "".join(
                    "<tr>" + "".join(f"<td>{self.cell(c)}</td>" for c in r) + "</tr>"
                    for r in rows
                )
                self.plain.extend(re.sub(r"<[^>]+>", " ", c) for c in header)
                for r in rows:
                    self.plain.extend(re.sub(r"<[^>]+>", " ", c) for c in r)
                out.append(
                    f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead>'
                    f"<tbody>{body}</tbody></table></div>"
                )
                continue

            # blockquote — source line breaks are meaningful here
            if stripped.startswith(">"):
                buf = []
                while i < n and lines[i].strip().startswith(">"):
                    buf.append(lines[i].strip().lstrip(">").strip())
                    i += 1
                self.plain.append(" ".join(buf))
                out.append(
                    "<blockquote><p>"
                    + "<br>".join(inline(b) for b in buf if b)
                    + "</p></blockquote>"
                )
                continue

            # list (ordered or unordered, one level of nesting)
            if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
                block, i = self.list_block(lines, i)
                out.append(block)
                continue

            # paragraph
            buf = []
            while i < n and lines[i].strip() and not re.match(
                r"^\s*(#{1,6}\s|[-*+]\s|\d+\.\s|\||>|```|---)", lines[i]
            ):
                buf.append(lines[i].strip())
                i += 1
            if buf:
                text = " ".join(buf)
                self.plain.append(text)
                out.append("<p>" + inline(text) + "</p>")
            else:
                i += 1

        return "\n".join(out)

    def list_block(self, lines: list[str], i: int) -> tuple[str, int]:
        n = len(lines)
        base_indent = len(lines[i]) - len(lines[i].lstrip())
        ordered = bool(re.match(r"^\s*\d+\.\s", lines[i]))
        items: list[str] = []
        has_tasks = False

        while i < n:
            line = lines[i]
            if not line.strip():
                # a blank line ends the list unless the next line continues it
                if i + 1 < n and re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i + 1]):
                    i += 1
                    continue
                break
            m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
            if not m:
                break
            indent = len(m.group(1))
            if indent < base_indent:
                break
            content = m.group(3)

            if indent > base_indent:
                nested, i = self.list_block(lines, i)
                if items:
                    items[-1] += nested
                continue

            task = TASK.match(content)
            if task:
                has_tasks = True
                content = TASK.sub("", content)
                body = self.checkbox(task.group(1)) + "<span>" + inline(content) + "</span>"
            else:
                body = inline(content)
            self.plain.append(content)
            items.append(f"<li>{body}")
            i += 1

        tag = "ol" if ordered else "ul"
        cls = ' class="task-list"' if has_tasks else ""
        html = f"<{tag}{cls}>" + "".join(item + "</li>" for item in items) + f"</{tag}>"
        return html, i


# --------------------------------------------------------------------------- #
#  Content discovery
# --------------------------------------------------------------------------- #


def natkey(name: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]


def out_path(rel: Path) -> str:
    parts = list(rel.parts)
    if parts[-1] == "README.md":
        parts[-1] = "index.html"
    else:
        parts[-1] = parts[-1][:-3] + ".html"
    return "/".join(parts)


def title_of(md: str, fallback: str) -> str:
    for line in md.split("\n"):
        m = re.match(r"^#\s+(.*)$", line.strip())
        if m:
            return re.sub(r"<[^>]+>", "", inline(m.group(1))).replace("&middot;", "·")
    return fallback


UNIT_LABEL = {"notes": "Notes", "flashcards": "Flashcards", "questions": "Questions"}


def discover() -> list[dict]:
    """Ordered list of pages: overview → plan → syllabus → courses → resources."""
    pages: list[dict] = []

    def add(rel: str, section: str, group: str | None = None, label: str | None = None):
        src = ROOT / rel
        if not src.exists():
            return
        pages.append(
            {
                "src": src,
                "rel": rel,
                "url": out_path(Path(rel)),
                "section": section,
                "group": group,
                "label": label,
            }
        )

    add("README.md", "Overview", label="Home")
    add("plan/study-plan.md", "Plan", label="16-Week Study Plan")
    add("plan/progress.md", "Plan", label="Progress Tracker")
    add("syllabus/sem1-syllabus.md", "Syllabus", label="Semester I Syllabus")

    # Theory papers (SI-*) come before the laboratory courses (LC*).
    def course_key(p: Path):
        return (0 if p.name.startswith("SI") else 1, natkey(p.name))

    for course in sorted((ROOT / "courses").iterdir(), key=course_key):
        if not course.is_dir():
            continue
        code = course.name.split("_")[0]
        add(f"courses/{course.name}/README.md", "Courses", code, "Overview")

        for unit in sorted(course.glob("unit-*"), key=lambda p: natkey(p.name)):
            num = unit.name.split("-")[1]
            for kind in ("notes", "flashcards", "questions"):
                add(
                    f"courses/{course.name}/{unit.name}/{kind}.md",
                    "Courses",
                    code,
                    f"Unit {num} · {UNIT_LABEL[kind]}",
                )

        exp_dir = course / "experiments"
        if exp_dir.is_dir():
            for exp in sorted(exp_dir.glob("*.md"), key=lambda p: natkey(p.name)):
                pset, _, num = exp.stem.partition("-")
                add(
                    f"courses/{course.name}/experiments/{exp.name}",
                    "Courses",
                    code,
                    f"{pset.upper()} · Experiment {int(num)}",
                )

    add("revision/cheat-sheets.md", "Revision", label="Cheat Sheets")
    add("revision/mock-papers.md", "Revision", label="Mock Papers")
    add("resources/reference-books.md", "Resources", label="Reference Books")
    return pages


# --------------------------------------------------------------------------- #
#  Navigation + templating
# --------------------------------------------------------------------------- #

COURSE_NAMES = {
    "SI-1": "Intro, Psychology, Law & Statistics",
    "SI-2": "Instrumental Techniques",
    "SI-3": "Crime Scene & Evidences",
    "SI-4": "Fingerprints & Questioned Documents",
    "SI-5": "Forensic Biology & Anthropology",
    "LC1": "Laboratory Course I",
    "LC2": "Laboratory Course II",
}


def build_nav(pages: list[dict], current: str, rel_root: str) -> str:
    parts: list[str] = ['<nav class="nav">']
    section = None
    group = None
    open_group = False

    for page in pages:
        if page["section"] != section:
            if open_group:
                parts.append("</div></details>")
                open_group = False
                group = None
            if section is not None:
                parts.append("</div>")
            section = page["section"]
            parts.append(f'<div class="nav-section"><h3>{esc(section)}</h3>')

        if page["group"] != group:
            if open_group:
                parts.append("</div></details>")
                open_group = False
            group = page["group"]
            if group:
                in_group = [p for p in pages if p["group"] == group]
                is_open = any(p["url"] == current for p in in_group)
                name = COURSE_NAMES.get(group, group)
                parts.append(
                    f'<details class="nav-group"{" open" if is_open else ""}>'
                    f"<summary><span class='code'>{esc(group)}</span>"
                    f"<span class='name'>{esc(name)}</span></summary><div>"
                )
                open_group = True

        cls = ' class="active"' if page["url"] == current else ""
        label = page["label"] or page["title"]
        parts.append(f'<a href="{rel_root}{page["url"]}"{cls}>{esc(label)}</a>')

    if open_group:
        parts.append("</div></details>")
    if section is not None:
        parts.append("</div>")
    parts.append("</nav>")
    return "".join(parts)


PAGE = """<!doctype html>
<html lang="en" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{rel_root}assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>&#128301;</text></svg>">
<script>
  // Set the theme before first paint so there is no flash.
  (function () {{
    var t = localStorage.getItem('fs-theme');
    if (t) document.documentElement.setAttribute('data-theme', t);
  }})();
</script>
</head>
<body data-page="{url}" data-root="{rel_root}">
<a class="skip" href="#main">Skip to content</a>

<header class="topbar">
  <button class="icon-btn" id="menu-btn" aria-label="Toggle navigation" aria-expanded="false">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
  </button>
  <a class="brand" href="{rel_root}index.html">
    <span class="brand-mark">FS</span>
    <span class="brand-text"><strong>{site_title}</strong><small>{site_subtitle}</small></span>
  </a>
  <div class="search-wrap">
    <svg class="search-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
    <input type="search" id="search" placeholder="Search the course…  (press /)" autocomplete="off" aria-label="Search">
    <div id="results" class="results" hidden></div>
  </div>
  <button class="icon-btn" id="theme-btn" aria-label="Toggle dark mode">
    <svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>
    <svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>
  </button>
</header>

<div class="shell">
  <aside class="sidebar" id="sidebar">{nav}</aside>
  <div class="sidebar-scrim" id="scrim"></div>
  <main id="main">
    {progress}
    <article class="prose">
{content}
    </article>
    <nav class="pager">{pager}</nav>
    <footer class="foot">
      <p>Built from the official NFSU M.Sc. Forensic Science syllabus (w.e.f. 2023-24).
      Checkbox progress is saved in this browser.</p>
    </footer>
  </main>
  <aside class="toc-rail">{toc}</aside>
</div>

<script src="{rel_root}assets/app.js"></script>
</body>
</html>
"""


def build_toc(headings: list[tuple[int, str, str]]) -> str:
    items = [h for h in headings if h[0] == 2]
    if len(items) < 2:
        return ""
    links = "".join(
        f'<a href="#{anchor}">{esc(text)}</a>' for _, text, anchor in items
    )
    return f'<div class="toc"><h4>On this page</h4>{links}</div>'


def build_pager(pages: list[dict], idx: int, rel_root: str) -> str:
    out = []
    if idx > 0:
        prev = pages[idx - 1]
        out.append(
            f'<a class="pager-link prev" href="{rel_root}{prev["url"]}">'
            f'<span>Previous</span><strong>{esc(prev["label"] or prev["title"])}</strong></a>'
        )
    if idx < len(pages) - 1:
        nxt = pages[idx + 1]
        out.append(
            f'<a class="pager-link next" href="{rel_root}{nxt["url"]}">'
            f'<span>Next</span><strong>{esc(nxt["label"] or nxt["title"])}</strong></a>'
        )
    return "".join(out)


def progress_bar(tasks: int) -> str:
    if not tasks:
        return ""
    return (
        '<section class="page-progress" data-total="%d">'
        '<div class="pp-head"><span class="pp-label">Coverage</span>'
        '<span class="pp-count"><output id="pp-done">0</output> of %d complete</span></div>'
        '<div class="meter"><div class="meter-fill" style="width:0%%"></div></div>'
        "</section>" % (tasks, tasks)
    )


HERO = """
<section class="hero">
  <p class="eyebrow">National Forensic Sciences University · School of Forensic Science</p>
  <h1>M.Sc. Forensic Science<br><span>Semester I Study Course</span></h1>
  <p class="lede">Notes, flashcards, practice questions and lab write-ups for all seven
  Semester-I subjects — built straight from the official syllabus.</p>
  <div class="stats">
    <div class="stat"><span class="stat-value">7</span><span class="stat-label">Subjects</span></div>
    <div class="stat"><span class="stat-value">25</span><span class="stat-label">Credits</span></div>
    <div class="stat"><span class="stat-value">20</span><span class="stat-label">Theory units</span></div>
    <div class="stat"><span class="stat-value">42</span><span class="stat-label">Experiments</span></div>
    <div class="stat"><span class="stat-value">1300</span><span class="stat-label">Total marks</span></div>
  </div>
  <section class="overall" hidden id="overall">
    <div class="pp-head"><span class="pp-label">Your overall progress</span>
      <span class="pp-count"><output id="ov-done">0</output> of <output id="ov-total">0</output> items</span></div>
    <div class="meter"><div class="meter-fill" id="ov-fill" style="width:0%"></div></div>
  </section>
  <div class="cta-row">
    <a class="btn primary" href="plan/study-plan.html">Start with the 16-week plan</a>
    <a class="btn" href="syllabus/sem1-syllabus.html">Read the syllabus</a>
  </div>
</section>
"""


def course_cards(pages: list[dict]) -> str:
    cards = []
    for code, name in COURSE_NAMES.items():
        page = next((p for p in pages if p["group"] == code and p["label"] == "Overview"), None)
        if not page:
            continue
        kids = [p for p in pages if p["group"] == code]
        units = len({p["label"].split("·")[0].strip() for p in kids if p["label"].startswith("Unit")})
        exps = len([p for p in kids if "Experiment" in (p["label"] or "")])
        meta = f"{units} units" if units else f"{exps} experiments"
        cards.append(
            f'<a class="card" href="{page["url"]}">'
            f'<span class="card-code">{esc(code)}</span>'
            f'<span class="card-name">{esc(name)}</span>'
            f'<span class="card-meta">{meta}</span></a>'
        )
    return '<section class="cards">' + "".join(cards) + "</section>"


# --------------------------------------------------------------------------- #
#  Build
# --------------------------------------------------------------------------- #


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    pages = discover()

    # Pass 1 — render markdown, collect titles and metadata.
    for page in pages:
        md = page["src"].read_text(encoding="utf-8")
        renderer = Renderer()
        page["html"] = renderer.render(md)
        page["title"] = title_of(md, page["src"].stem)
        page["headings"] = renderer.headings
        page["tasks"] = renderer.tasks
        page["text"] = re.sub(r"\s+", " ", " ".join(renderer.plain))[:2500]
        if not page["label"]:
            page["label"] = page["title"]

    # Pass 2 — wrap in the template and write out.
    for idx, page in enumerate(pages):
        depth = page["url"].count("/")
        rel_root = "../" * depth
        content = page["html"]
        if page["url"] == "index.html":
            # The hero already states the title — drop the README's own <h1>.
            content = re.sub(r"<h1 id=.*?</h1>", "", content, count=1, flags=re.S)
            content = HERO + course_cards(pages) + content

        dest = OUT / page["url"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(
            PAGE.format(
                title=page["title"],
                head_title=(
                    page["title"]
                    if SITE_TITLE.lower() in page["title"].lower()
                    else f'{page["title"]} · {SITE_TITLE}'
                ),
                site_title=SITE_TITLE,
                site_subtitle=SITE_SUBTITLE,
                description=esc(page["text"][:160]),
                rel_root=rel_root,
                url=page["url"],
                nav=build_nav(pages, page["url"], rel_root),
                content=content,
                toc=build_toc(page["headings"]),
                pager=build_pager(pages, idx, rel_root),
                progress=progress_bar(page["tasks"]),
            ),
            encoding="utf-8",
        )

    # Search index + task manifest.
    assets_out = OUT / "assets"
    shutil.copytree(SITE / "assets", assets_out)
    (assets_out / "search.json").write_text(
        json.dumps(
            [
                {
                    "u": p["url"],
                    "t": p["title"],
                    "l": p["label"],
                    "g": p["group"] or p["section"],
                    "n": p["tasks"],
                    "x": p["text"],
                }
                for p in pages
            ],
            separators=(",", ":"),
        ),
        encoding="utf-8",
    )

    # Ship the source PDF alongside the site.
    pdf = next(ROOT.glob("*.pdf"), None)
    if pdf:
        shutil.copy(pdf, OUT / "syllabus" / "full-syllabus.pdf")

    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    total_tasks = sum(p["tasks"] for p in pages)
    print(f"Built {len(pages)} pages, {total_tasks} tracked items → {OUT}")


def main() -> None:
    build()
    if "--serve" in sys.argv:
        import http.server
        import socketserver

        handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(  # noqa: E731
            *a, directory=str(OUT), **kw
        )
        with socketserver.TCPServer(("", 8000), handler) as httpd:
            print("Serving on http://localhost:8000  (Ctrl-C to stop)")
            httpd.serve_forever()


if __name__ == "__main__":
    main()

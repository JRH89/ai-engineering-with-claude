"""Render the four course plan Markdown files into a browser preview page."""

import os
import re
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown


RENDER_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = RENDER_DIR.parent
COURSES = [
    ("courses/01-harness-engineering/01-harness-engineering.md", "Course 1: Harness Engineering"),
    ("courses/02-mcp-in-action/02-mcp-in-action.md", "Course 2: MCP in Action"),
    ("courses/03-agent-evaluation-and-observability/03-agent-evaluation-and-observability.md", "Course 3: Evaluation and Observability"),
    ("courses/04-bounded-autonomy-and-guardrails/04-bounded-autonomy-and-guardrails.md", "Course 4: Bounded Autonomy and Guardrails"),
]


def rewrite_relative_links(article_html: str, source_path: Path) -> str:
    """Make plan-relative links resolve from the generated preview page."""

    def rewrite(match: re.Match[str]) -> str:
        raw_href = match.group(1)
        parsed = urlsplit(unescape(raw_href))
        if parsed.scheme or parsed.netloc or parsed.path.startswith("/") or not parsed.path:
            return match.group(0)

        target = (source_path.parent / unquote(parsed.path)).resolve()
        relative = os.path.relpath(target, RENDER_DIR).replace(os.sep, "/")
        if parsed.path.endswith("/") and not relative.endswith("/"):
            relative += "/"
        href = quote(relative, safe="/.-_~")
        if parsed.query:
            href += "?" + parsed.query
        if parsed.fragment:
            href += "#" + parsed.fragment
        return f'href="{escape(href, quote=True)}"'

    return re.sub(r'href="([^"]*)"', rewrite, article_html)


def render_course(filename: str, label: str, index: int) -> str:
    """Convert one plan and wrap it in an anchored article section."""
    plan_path = WORKSPACE_ROOT / filename
    source = plan_path.read_text(encoding="utf-8")
    converter = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    article_html = rewrite_relative_links(converter.convert(source), plan_path)
    source_link = os.path.relpath(plan_path, RENDER_DIR).replace(os.sep, "/")
    source_link = quote(source_link, safe="/.-_~")
    return (
        f'<article class="course" id="course-{index}" aria-label="{escape(label)}">'
        f"{article_html}"
        f'<p class="source-link"><a href="{escape(source_link, quote=True)}">View the Markdown source</a></p>'
        "</article>"
    )


def main() -> None:
    """Write a responsive reader beside its local theme assets and Markdown plans."""
    navigation = "\n".join(
        f'<a href="#course-{index}">{escape(label)}</a>'
        for index, (_, label) in enumerate(COURSES, start=1)
    )
    content = "\n".join(
        render_course(filename, label, index)
        for index, (filename, label) in enumerate(COURSES, start=1)
    )
    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>AI Engineering with Claude · Course Plans</title>
  <style>
    :root {{ color-scheme: light; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #20242b; background: #f5f6f8; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; }}
    .layout {{ display: grid; grid-template-columns: 250px minmax(0, 1fr); min-height: 100vh; }}
    nav {{ position: sticky; top: 0; align-self: start; height: 100vh; padding: 28px 18px; border-right: 1px solid #dfe3e8; background: #fff; }}
    nav .brand {{ margin: 0 0 8px; font-size: 18px; line-height: 1.3; }}
    nav .hint {{ margin: 0 0 24px; color: #667085; font-size: 13px; line-height: 1.5; }}
    nav a {{ display: block; padding: 10px 12px; border-radius: 8px; color: #344054; font-size: 14px; line-height: 1.4; text-decoration: none; }}
    nav a:hover, nav a:focus {{ color: #175cd3; background: #eff8ff; outline: none; }}
    main {{ width: min(960px, 100%); margin: 0 auto; padding: 32px clamp(18px, 4vw, 52px) 72px; }}
    .page-title {{ margin: 0 0 8px; font-size: clamp(28px, 4vw, 38px); letter-spacing: -.03em; }}
    .page-intro {{ margin: 0 0 30px; color: #667085; line-height: 1.6; }}
    article {{ margin: 0 0 30px; padding: clamp(22px, 4vw, 42px); border: 1px solid #e4e7ec; border-radius: 14px; background: #fff; box-shadow: 0 2px 5px #1018280a; scroll-margin-top: 18px; }}
    article h1 {{ margin: 0 0 16px; font-size: clamp(25px, 3.2vw, 34px); letter-spacing: -.025em; }}
    article h2 {{ margin: 32px 0 14px; padding-bottom: 8px; border-bottom: 1px solid #eaecf0; font-size: 22px; }}
    article h3 {{ margin: 27px 0 10px; font-size: 18px; line-height: 1.4; scroll-margin-top: 18px; }}
    p, li {{ font-size: 15px; line-height: 1.7; }}
    p {{ margin: 10px 0; }}
    ul, ol {{ padding-left: 24px; }}
    li + li {{ margin-top: 4px; }}
    a {{ color: #175cd3; text-underline-offset: 3px; }}
    a:hover {{ color: #1849a9; }}
    code {{ padding: 2px 5px; border-radius: 5px; background: #f2f4f7; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: .9em; }}
    .source-link {{ margin-top: 36px; padding-top: 16px; border-top: 1px solid #eaecf0; font-size: 13px; }}
    .theme-toggle {{ margin: 12px 0 20px; }}
    @media (max-width: 760px) {{ .layout {{ display: block; }} nav {{ position: static; height: auto; padding: 16px; border-right: 0; border-bottom: 1px solid #dfe3e8; }} nav .hint {{ margin-bottom: 12px; }} nav a {{ display: inline-block; margin: 2px; }} main {{ padding-top: 22px; }} }}
    @media print {{ :root {{ background: #fff; }} .layout {{ display: block; }} nav, .page-intro, .source-link {{ display: none; }} main {{ width: auto; padding: 0; }} article {{ border: 0; box-shadow: none; break-before: page; }} article:first-of-type {{ break-before: auto; }} }}
  </style>
  <link rel="stylesheet" href="theme.css?v=1">
  <script src="theme.js?v=1" defer></script>
</head>
<body>
  <div class="layout">
    <nav aria-label="Course plans">
      <p class="brand"><strong>AI Engineering<br>with Claude</strong></p>
      <p class="hint">Syllabus order - 38 hours total</p>
      <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button>
      {navigation}
    </nav>
    <main>
      <h1 class="page-title">Course plans</h1>
      <p class="page-intro">Use the menu to jump between courses. Each plan follows the syllabus sequence and links to its course materials and exercises. This page works locally and does not need a web server.</p>
      {content}
    </main>
  </div>
</body>
</html>
"""
    (RENDER_DIR / "preview.html").write_text(page, encoding="utf-8")
    print(f"Rendered {len(COURSES)} course plans to {RENDER_DIR / 'preview.html'}")


if __name__ == "__main__":
    main()

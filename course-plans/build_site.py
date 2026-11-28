"""Build a static multi-page course website suitable for GitHub Pages."""

from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
from html import unescape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from course_data import (  # noqa: E402
    WORKSPACE_ROOT,
    CourseInfo,
    LessonInfo,
    extract_lesson_materials,
    load_courses,
)

ASSET_VERSION = "2"
_SHORT_PILL_LABELS = {
    1: "1. Harness",
    2: "2. MCP",
    3: "3. Eval & Obs",
    4: "4. Guardrails",
}


def _render_md(text: str) -> str:
    return markdown.markdown(
        text,
        extensions=["extra", "sane_lists", "toc"],
        output_format="html5",
    )


def _rewrite_links_for_github(
    html_content: str,
    source_path: Path,
    *,
    workspace_root: Path,
    repo_url: str,
    branch: str,
) -> str:
    """Rewrite relative Markdown links to GitHub tree/blob/raw URLs."""
    root_resolved = workspace_root.resolve()
    repo_base = repo_url.rstrip("/")

    def rewrite(match: re.Match[str]) -> str:
        raw_href = match.group(1)
        parsed = urlsplit(unescape(raw_href))
        if parsed.scheme or parsed.netloc or parsed.path.startswith("/") or not parsed.path:
            return match.group(0)

        target = (source_path.parent / unquote(parsed.path)).resolve()
        try:
            rel = target.relative_to(root_resolved).as_posix()
        except ValueError:
            return match.group(0)

        encoded_rel = quote(rel, safe="/.-_~")
        if target.is_dir() or parsed.path.endswith("/"):
            kind = "tree"
        elif target.suffix.lower() == ".zip":
            kind = "raw"
        else:
            kind = "blob"

        href = f"{repo_base}/{kind}/{quote(branch, safe='/')}/{encoded_rel}"
        if parsed.query:
            href += "?" + parsed.query
        if parsed.fragment:
            href += "#" + parsed.fragment
        return f'href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer"'

    return re.sub(r'href="([^"]*)"', rewrite, html_content)


def _render_inline_md(
    text: str,
    source_path: Path,
    *,
    workspace_root: Path,
    repo_url: str,
    branch: str,
) -> str:
    rendered = _render_md(text).strip()
    if rendered.startswith("<p>") and rendered.endswith("</p>") and rendered.count("<p>") == 1:
        rendered = rendered[3:-4]
    return _rewrite_links_for_github(
        rendered,
        source_path,
        workspace_root=workspace_root,
        repo_url=repo_url,
        branch=branch,
    )


class StaticSiteBuilder:
    """Generate the complete multi-page course UI as static HTML."""

    def __init__(
        self,
        *,
        workspace_root: Path,
        output_dir: Path,
        base_url: str,
        repo_url: str,
        branch: str,
    ) -> None:
        self.workspace_root = workspace_root.resolve()
        self.output_dir = output_dir.resolve()
        self.base_url = base_url.rstrip("/")
        self.repo_url = repo_url.rstrip("/")
        self.branch = branch
        self.courses = load_courses(self.workspace_root)

    def _site_href(self, path: str) -> str:
        if not path.startswith("/"):
            path = "/" + path
        return f"{self.base_url}{path}"

    def _course_href(self, course: CourseInfo) -> str:
        return self._site_href(f"/course/{course.slug}/")

    def _lesson_href(self, lesson: LessonInfo) -> str:
        return self._site_href(f"/course/{lesson.course_slug}/lesson/{lesson.number}/")

    def _github_blob_href(self, rel_path: str) -> str:
        return f"{self.repo_url}/blob/{quote(self.branch, safe='/')}/{quote(rel_path, safe='/.-_~')}"

    def _wrap_page(self, title: str, body_html: str) -> str:
        css_href = html.escape(self._site_href(f"/assets/theme.css?v={ASSET_VERSION}"), quote=True)
        js_href = html.escape(self._site_href(f"/assets/theme.js?v={ASSET_VERSION}"), quote=True)
        return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>{html.escape(title, quote=True)}</title>
  <link rel="stylesheet" href="{css_href}">
  <script src="{js_href}" defer></script>
</head>
<body>
{body_html}
</body>
</html>
"""

    def _render_topbar(self, *, active_slug: str | None = None, active_home: bool = False) -> str:
        home_cls = "brand-home is-active" if active_home else "brand-home"
        course_links = []
        for course in self.courses:
            label = _SHORT_PILL_LABELS.get(course.index, f"Course {course.index}")
            cls = "nav-pill is-active" if active_slug == course.slug else "nav-pill"
            course_links.append(
                f'<a class="{cls}" href="{html.escape(self._course_href(course), quote=True)}" '
                f'title="{html.escape(course.title, quote=True)}">{html.escape(label)}</a>'
            )
        return (
            '<header class="topbar" role="banner">'
            '<div class="topbar-left">'
            f'<a class="{home_cls}" href="{html.escape(self._site_href("/"), quote=True)}">All Courses</a>'
            '</div>'
            f'<nav class="topbar-courses" aria-label="Courses">{"".join(course_links)}</nav>'
            '<div class="topbar-right">'
            f'<a class="nav-pill" href="{html.escape(self.repo_url, quote=True)}" target="_blank" rel="noopener noreferrer">GitHub Repo</a>'
            '<button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button>'
            '</div>'
            '</header>'
        )

    def _render_sidebar(self, course: CourseInfo, *, active_lesson_num: int | None = None) -> str:
        overview_cls = "is-active" if active_lesson_num is None else ""
        overview_aria = ' aria-current="page"' if active_lesson_num is None else ""
        lesson_items = []
        for lesson in course.lessons:
            is_active = active_lesson_num == lesson.number
            cls = ' class="is-active"' if is_active else ""
            aria = ' aria-current="page"' if is_active else ""
            lesson_items.append(
                f'<li><a{cls}{aria} href="{html.escape(self._lesson_href(lesson), quote=True)}">'
                f'<span class="lesson-num-badge">L{lesson.number}</span>'
                f'<span>{html.escape(lesson.title)}</span>'
                '</a></li>'
            )

        materials_gh = self._github_blob_href(course.materials_rel)
        plan_gh = self._github_blob_href(course.plan_rel)
        return (
            '<aside class="sidebar" aria-label="Course navigation">'
            f'<a class="sidebar-back" href="{html.escape(self._site_href("/"), quote=True)}">&larr; All Courses</a>'
            f'<p class="sidebar-course-title">{html.escape(course.short_title)}</p>'
            f'<p class="sidebar-course-meta">{len(course.lessons)} lessons &middot; {html.escape(course.hours)}</p>'
            '<ul class="sidebar-nav">'
            f'<li><a class="{overview_cls}"{overview_aria} href="{html.escape(self._course_href(course), quote=True)}">'
            '<span class="lesson-num-badge">&#9776;</span><span>Course Overview</span></a></li>'
            '</ul>'
            '<p class="sidebar-section-label">Lessons</p>'
            f'<ul class="sidebar-nav">{"".join(lesson_items)}</ul>'
            '<p class="sidebar-section-label">Course Files on GitHub</p>'
            '<ul class="sidebar-nav">'
            f'<li><a href="{html.escape(materials_gh, quote=True)}" target="_blank" rel="noopener noreferrer">'
            '<span class="lesson-num-badge">MD</span><span>Full Course Materials</span></a></li>'
            f'<li><a href="{html.escape(plan_gh, quote=True)}" target="_blank" rel="noopener noreferrer">'
            '<span class="lesson-num-badge">MD</span><span>Course Plan Source</span></a></li>'
            '</ul>'
            '</aside>'
        )

    def _render_lesson_pager(self, course: CourseInfo, lesson_idx: int, *, include_shortcuts: bool) -> str:
        prev_attr = " data-prev-lesson" if include_shortcuts else ""
        next_attr = " data-next-lesson" if include_shortcuts else ""

        if lesson_idx > 0:
            prev_lesson = course.lessons[lesson_idx - 1]
            left = (
                f'<a class="pager-link" href="{html.escape(self._lesson_href(prev_lesson), quote=True)}"{prev_attr}>'
                '<span class="pager-label">&larr; Previous Lesson</span>'
                f'<span class="pager-title">Lesson {prev_lesson.number}: {html.escape(prev_lesson.title)}</span></a>'
            )
        else:
            left = (
                f'<a class="pager-link" href="{html.escape(self._course_href(course), quote=True)}"{prev_attr}>'
                '<span class="pager-label">&larr; Course Overview</span>'
                f'<span class="pager-title">{html.escape(course.short_title)}</span></a>'
            )

        if lesson_idx + 1 < len(course.lessons):
            next_lesson = course.lessons[lesson_idx + 1]
            right = (
                f'<a class="pager-link is-next" href="{html.escape(self._lesson_href(next_lesson), quote=True)}"{next_attr}>'
                '<span class="pager-label">Next Lesson &rarr;</span>'
                f'<span class="pager-title">Lesson {next_lesson.number}: {html.escape(next_lesson.title)}</span></a>'
            )
        elif course.index < len(self.courses):
            next_course = self.courses[course.index]
            right = (
                f'<a class="pager-link is-next" href="{html.escape(self._course_href(next_course), quote=True)}"{next_attr}>'
                '<span class="pager-label">Next Course &rarr;</span>'
                f'<span class="pager-title">{html.escape(next_course.short_title)}</span></a>'
            )
        else:
            right = (
                f'<a class="pager-link is-next" href="{html.escape(self._site_href("/"), quote=True)}"{next_attr}>'
                '<span class="pager-label">All Done &rarr;</span>'
                '<span class="pager-title">Back to All Courses</span></a>'
            )

        return f'<nav class="lesson-pager" aria-label="Lesson navigation">{left}{right}</nav>'

    def _write(self, rel_path: str, content: str) -> None:
        target = self.output_dir / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def build_home(self) -> None:
        total_lessons = sum(len(c.lessons) for c in self.courses)
        cards = []
        for course in self.courses:
            first_lesson = course.lessons[0] if course.lessons else None
            first_href = self._lesson_href(first_lesson) if first_lesson else self._course_href(course)
            start_label = f"Start Lesson {first_lesson.number}" if first_lesson else "Start Course"
            lesson_links = "".join(
                f'<li><a href="{html.escape(self._lesson_href(lesson), quote=True)}">'
                f'Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</a></li>'
                for lesson in course.lessons
            )
            cards.append(
                '<section class="course-card">'
                f'<div class="course-card-meta"><span>Course {course.index} of {len(self.courses)}</span>'
                f'<span>{len(course.lessons)} lessons &middot; {html.escape(course.hours)}</span></div>'
                f'<h2><a href="{html.escape(self._course_href(course), quote=True)}">{html.escape(course.title)}</a></h2>'
                f'<p class="course-card-summary">{html.escape(course.summary)}</p>'
                '<div class="course-card-actions">'
                f'<a class="btn btn-primary" href="{html.escape(first_href, quote=True)}">{start_label} &rarr;</a>'
                f'<a class="btn" href="{html.escape(self._course_href(course), quote=True)}">Course Overview</a>'
                '</div>'
                '<details class="course-card-lessons">'
                f'<summary>Jump directly to a lesson ({len(course.lessons)})</summary>'
                f'<ol>{lesson_links}</ol>'
                '</details>'
                '</section>'
            )

        body = (
            self._render_topbar(active_home=True)
            + '<main class="home-main">'
            '<section class="hero">'
            '<h1>AI Engineering with Claude</h1>'
            f'<p>4 courses &middot; {total_lessons} lessons &middot; 38 hours total. '
            'Pick a course below to step through lessons in order with integrated materials, video archives, and exercise code.</p>'
            '<div class="hero-actions">'
            f'<a class="btn" href="{html.escape(self.repo_url, quote=True)}" target="_blank" rel="noopener noreferrer">Open GitHub Repository</a>'
            '</div>'
            '</section>'
            f'<div class="course-grid">{"".join(cards)}</div>'
            '</main>'
        )
        self._write("index.html", self._wrap_page("AI Engineering with Claude — All Courses", body))

    def build_course(self, course: CourseInfo) -> None:
        intro_html = _rewrite_links_for_github(
            _render_md(course.intro_markdown),
            course.plan_path,
            workspace_root=self.workspace_root,
            repo_url=self.repo_url,
            branch=self.branch,
        )
        wrap_up_html = (
            _rewrite_links_for_github(
                _render_md(course.wrap_up_markdown),
                course.plan_path,
                workspace_root=self.workspace_root,
                repo_url=self.repo_url,
                branch=self.branch,
            )
            if course.wrap_up_markdown
            else ""
        )

        rows = []
        for lesson in course.lessons:
            focus = lesson.fields.get("Focus", "")
            badges = []
            if "Video" in lesson.fields:
                badges.append('<span class="badge">Video</span>')
            if "Code" in lesson.fields and "no separate local coding exercise" not in lesson.fields["Code"].lower():
                badges.append('<span class="badge">Code</span>')
            rows.append(
                f'<a class="lesson-row" href="{html.escape(self._lesson_href(lesson), quote=True)}">'
                '<div>'
                f'<div class="lesson-row-title">Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</div>'
                f'<div class="lesson-row-focus">{html.escape(focus)}</div>'
                '</div>'
                f'<div class="lesson-row-badges">{"".join(badges)}</div>'
                '</a>'
            )

        prev_course = self.courses[course.index - 2] if course.index > 1 else None
        next_course = self.courses[course.index] if course.index < len(self.courses) else None
        first_lesson = course.lessons[0] if course.lessons else None

        pager_left = (
            f'<a class="pager-link" href="{html.escape(self._course_href(prev_course), quote=True)}" data-prev-lesson>'
            '<span class="pager-label">&larr; Previous Course</span>'
            f'<span class="pager-title">{html.escape(prev_course.short_title)}</span></a>'
            if prev_course
            else f'<a class="pager-link" href="{html.escape(self._site_href("/"), quote=True)}">'
            '<span class="pager-label">&larr; Main Menu</span>'
            '<span class="pager-title">All Courses</span></a>'
        )
        pager_right = (
            f'<a class="pager-link is-next" href="{html.escape(self._lesson_href(first_lesson), quote=True)}" data-next-lesson>'
            '<span class="pager-label">Start Course &rarr;</span>'
            f'<span class="pager-title">Lesson {first_lesson.number}: {html.escape(first_lesson.title)}</span></a>'
            if first_lesson
            else ""
        )
        next_course_footer = (
            f'<p style="margin-top:24px;"><a class="btn" href="{html.escape(self._course_href(next_course), quote=True)}">'
            f'Next Course: {html.escape(next_course.short_title)} &rarr;</a></p>'
            if next_course
            else ""
        )

        body = (
            self._render_topbar(active_slug=course.slug)
            + '<div class="workspace-layout">'
            + self._render_sidebar(course, active_lesson_num=None)
            + '<main class="content-column">'
            f'<div class="breadcrumb"><a href="{html.escape(self._site_href("/"), quote=True)}">All Courses</a> <span>/</span> '
            f'<span>{html.escape(course.short_title)}</span></div>'
            '<article class="doc-card">'
            f'<h1>{html.escape(course.title)}</h1>'
            f'{intro_html}'
            f'<div class="lesson-pager">{pager_left}{pager_right}</div>'
            f'<h2>Lessons ({len(course.lessons)})</h2>'
            f'<div class="lesson-index">{"".join(rows)}</div>'
            f'{wrap_up_html}'
            f'{next_course_footer}'
            '</article>'
            '</main></div>'
        )
        self._write(f"course/{course.slug}/index.html", self._wrap_page(f"{course.short_title} — Course Overview", body))

    def build_lesson(self, course: CourseInfo, lesson_idx: int) -> None:
        lesson = course.lessons[lesson_idx]
        plan_items = []
        for key in ("Focus", "Do", "Code", "Video", "Finish when"):
            if key in lesson.fields:
                rendered_val = _render_inline_md(
                    lesson.fields[key],
                    course.plan_path,
                    workspace_root=self.workspace_root,
                    repo_url=self.repo_url,
                    branch=self.branch,
                )
                plan_items.append(f'<li><strong>{html.escape(key)}:</strong> {rendered_val}</li>')

        materials_md = extract_lesson_materials(course.materials_path, lesson.materials_lesson_number)
        materials_gh = self._github_blob_href(course.materials_rel)
        if materials_md:
            materials_html = _rewrite_links_for_github(
                _render_md(materials_md),
                course.materials_path,
                workspace_root=self.workspace_root,
                repo_url=self.repo_url,
                branch=self.branch,
            )
        else:
            materials_html = (
                '<p>Lesson materials section was not found automatically. '
                f'<a href="{html.escape(materials_gh, quote=True)}" target="_blank" rel="noopener noreferrer">'
                'Open the full course materials on GitHub</a>.</p>'
            )

        top_pager = self._render_lesson_pager(course, lesson_idx, include_shortcuts=True)
        bottom_pager = self._render_lesson_pager(course, lesson_idx, include_shortcuts=False)

        body = (
            self._render_topbar(active_slug=course.slug)
            + '<div class="workspace-layout">'
            + self._render_sidebar(course, active_lesson_num=lesson.number)
            + '<main class="content-column">'
            '<div class="breadcrumb">'
            f'<a href="{html.escape(self._site_href("/"), quote=True)}">All Courses</a> <span>/</span> '
            f'<a href="{html.escape(self._course_href(course), quote=True)}">{html.escape(course.short_title)}</a> <span>/</span> '
            f'<span>Lesson {lesson.number} of {len(course.lessons)}</span>'
            '</div>'
            f'{top_pager}'
            '<article class="doc-card">'
            f'<h1>Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</h1>'
            '<section class="lesson-plan-card">'
            '<h2>Lesson Guide &amp; Resources</h2>'
            f'<ul class="lesson-plan-list">{"".join(plan_items)}</ul>'
            f'<p style="margin:12px 0 0; font-size:13px; color:var(--muted);">'
            f'<a href="{html.escape(materials_gh, quote=True)}" target="_blank" rel="noopener noreferrer">Open full course materials on GitHub</a></p>'
            '</section>'
            f'<section class="lesson-materials">{materials_html}</section>'
            '</article>'
            f'{bottom_pager}'
            '</main></div>'
        )
        self._write(
            f"course/{course.slug}/lesson/{lesson.number}/index.html",
            self._wrap_page(f"Lesson {lesson.number}: {lesson.title} — {course.short_title}", body),
        )

    def build_all(self) -> None:
        if self.output_dir.exists():
            shutil.rmtree(self.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        assets_dir = self.output_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SCRIPT_DIR / "theme.css", assets_dir / "theme.css")
        shutil.copy2(SCRIPT_DIR / "theme.js", assets_dir / "theme.js")
        self._write(".nojekyll", "")

        self.build_home()
        for course in self.courses:
            self.build_course(course)
            for idx in range(len(course.lessons)):
                self.build_lesson(course, idx)

        total_lessons = sum(len(c.lessons) for c in self.courses)
        print(f"Built static site in {self.output_dir} ({len(self.courses)} courses, {total_lessons} lessons)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=WORKSPACE_ROOT / "_site", help="Output directory")
    parser.add_argument("--base-url", default="", help="Base URL prefix, e.g. /ai-engineering-with-claude")
    parser.add_argument(
        "--repo-url",
        default="https://github.com/JRH89/ai-engineering-with-claude",
        help="GitHub repository URL for code and video links",
    )
    parser.add_argument("--branch", default="web-ui", help="Git branch name for GitHub file links")
    args = parser.parse_args()

    builder = StaticSiteBuilder(
        workspace_root=WORKSPACE_ROOT,
        output_dir=args.output,
        base_url=args.base_url,
        repo_url=args.repo_url,
        branch=args.branch,
    )
    builder.build_all()


if __name__ == "__main__":
    main()

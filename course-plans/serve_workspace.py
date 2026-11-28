"""Serve the course workspace with course/lesson navigation and rendered Markdown."""

from __future__ import annotations

import argparse
import html
import io
import os
import re
import secrets
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlsplit

import markdown

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from course_data import (  # noqa: E402
    WORKSPACE_ROOT,
    CourseInfo,
    LessonInfo,
    extract_lesson_materials,
    find_course_by_slug,
    find_course_for_path,
    load_courses,
    rewrite_links_to_root,
)

ASSET_VERSION = "2"
_COURSE_ROUTE_RE = re.compile(r"^/course/([A-Za-z0-9_-]+)/?$")
_LESSON_ROUTE_RE = re.compile(r"^/course/([A-Za-z0-9_-]+)/lesson/(\d+)/?$")
_SHORT_PILL_LABELS = {
    1: "1. Harness",
    2: "2. MCP",
    3: "3. Eval & Obs",
    4: "4. Guardrails",
}


def _render_md(text: str) -> str:
    """Render Markdown to HTML5 with tables, fenced code, and heading anchors."""
    return markdown.markdown(
        text,
        extensions=["extra", "sane_lists", "toc"],
        output_format="html5",
    )


def _render_inline_md(text: str, source_path: Path, workspace_root: Path) -> str:
    """Render a short Markdown snippet and rewrite relative links to workspace-root URLs."""
    rendered = _render_md(text).strip()
    if rendered.startswith("<p>") and rendered.endswith("</p>") and rendered.count("<p>") == 1:
        rendered = rendered[3:-4]
    return rewrite_links_to_root(rendered, source_path, workspace_root)


class WorkspaceHandler(SimpleHTTPRequestHandler):
    """Serve interactive course/lesson views, rendered Markdown, and static workspace files."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".md": "text/markdown; charset=utf-8",
    }

    def _workspace_root(self) -> Path:
        return Path(self.directory).resolve()

    def _courses(self) -> list[CourseInfo]:
        return load_courses(self._workspace_root())

    def _requested_path(self) -> Path:
        """Resolve the request using the same safe URL normalization as the base handler."""
        return Path(super().translate_path(self.path)).resolve()

    def _is_safe_path(self, path: Path) -> bool:
        """Keep requests inside the workspace and hide Git data and real env files."""
        root = self._workspace_root()
        try:
            relative = path.relative_to(root)
        except ValueError:
            return False

        if ".git" in relative.parts:
            return False

        name = path.name.lower()
        safe_env_templates = {".env.example", ".env.sample", ".env.template"}
        if name == ".env" or (name.startswith(".env.") and name not in safe_env_templates):
            return False

        if name.endswith((".pem", ".key", ".p12", ".pfx")) or name in {
            "id_rsa",
            "id_ed25519",
        }:
            return False

        return True

    def _send_html(self, title: str, body_html: str, *, head_only: bool) -> None:
        nonce = secrets.token_urlsafe(18)
        escaped_title = html.escape(title, quote=True)
        page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>{escaped_title}</title>
  <link rel="stylesheet" href="/course-plans/theme.css?v={ASSET_VERSION}">
  <script nonce="{nonce}" src="/course-plans/theme.js?v={ASSET_VERSION}" defer></script>
</head>
<body>
{body_html}
</body>
</html>
""".encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            f"default-src 'self'; img-src 'self' data: https:; style-src 'self' 'unsafe-inline'; "
            f"script-src 'nonce-{nonce}'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
        )
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        if not head_only:
            self.wfile.write(page)

    def _render_topbar(
        self,
        courses: list[CourseInfo],
        *,
        active_slug: str | None = None,
        active_page: str | None = None,
    ) -> str:
        home_cls = "brand-home is-active" if active_page == "home" else "brand-home"
        files_cls = "nav-pill is-active" if active_page == "files" else "nav-pill"
        course_links = []
        for course in courses:
            label = _SHORT_PILL_LABELS.get(course.index, f"Course {course.index}")
            cls = "nav-pill is-active" if active_slug == course.slug else "nav-pill"
            course_links.append(
                f'<a class="{cls}" href="{html.escape(course.url, quote=True)}" '
                f'title="{html.escape(course.title, quote=True)}">{html.escape(label)}</a>'
            )
        return (
            '<header class="topbar" role="banner">'
            '<div class="topbar-left">'
            f'<a class="{home_cls}" href="/">All Courses</a>'
            '</div>'
            f'<nav class="topbar-courses" aria-label="Courses">{"".join(course_links)}</nav>'
            '<div class="topbar-right">'
            f'<a class="{files_cls}" href="/files/">Workspace files</a>'
            '<button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button>'
            '</div>'
            '</header>'
        )

    def _render_course_sidebar(
        self,
        course: CourseInfo,
        *,
        active_lesson_num: int | None = None,
    ) -> str:
        overview_cls = "is-active" if active_lesson_num is None else ""
        overview_aria = ' aria-current="page"' if active_lesson_num is None else ""
        lesson_items = []
        for lesson in course.lessons:
            is_active = active_lesson_num == lesson.number
            cls = ' class="is-active"' if is_active else ""
            aria = ' aria-current="page"' if is_active else ""
            lesson_items.append(
                f'<li><a{cls}{aria} href="{html.escape(lesson.url, quote=True)}">'
                f'<span class="lesson-num-badge">L{lesson.number}</span>'
                f'<span>{html.escape(lesson.title)}</span>'
                '</a></li>'
            )

        plan_href = "/" + quote(course.plan_rel, safe="/.-_~")
        return (
            '<aside class="sidebar" aria-label="Course navigation">'
            '<a class="sidebar-back" href="/">&larr; All Courses</a>'
            f'<p class="sidebar-course-title">{html.escape(course.short_title)}</p>'
            f'<p class="sidebar-course-meta">{len(course.lessons)} lessons &middot; {html.escape(course.hours)}</p>'
            '<ul class="sidebar-nav">'
            f'<li><a class="{overview_cls}"{overview_aria} href="{html.escape(course.url, quote=True)}">'
            '<span class="lesson-num-badge">&#9776;</span><span>Course Overview</span></a></li>'
            '</ul>'
            '<p class="sidebar-section-label">Lessons</p>'
            f'<ul class="sidebar-nav">{"".join(lesson_items)}</ul>'
            '<p class="sidebar-section-label">Course Files</p>'
            '<ul class="sidebar-nav">'
            f'<li><a href="{html.escape(course.materials_url, quote=True)}">'
            '<span class="lesson-num-badge">MD</span><span>Full Course Materials</span></a></li>'
            f'<li><a href="{html.escape(plan_href, quote=True)}">'
            '<span class="lesson-num-badge">MD</span><span>Course Plan Source</span></a></li>'
            '</ul>'
            '</aside>'
        )

    def _send_home(self, *, head_only: bool) -> None:
        root = self._workspace_root()
        courses = self._courses()
        cards = []
        total_lessons = sum(len(c.lessons) for c in courses)
        for course in courses:
            first_lesson = course.lessons[0] if course.lessons else None
            first_lesson_url = first_lesson.url if first_lesson else course.url
            start_label = f"Start Lesson {first_lesson.number}" if first_lesson else "Start Course"
            lesson_links = "".join(
                f'<li><a href="{html.escape(lesson.url, quote=True)}">'
                f'Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</a></li>'
                for lesson in course.lessons
            )
            cards.append(
                '<section class="course-card">'
                f'<div class="course-card-meta"><span>Course {course.index} of {len(courses)}</span>'
                f'<span>{len(course.lessons)} lessons &middot; {html.escape(course.hours)}</span></div>'
                f'<h2><a href="{html.escape(course.url, quote=True)}">{html.escape(course.title)}</a></h2>'
                f'<p class="course-card-summary">{html.escape(course.summary)}</p>'
                '<div class="course-card-actions">'
                f'<a class="btn btn-primary" href="{html.escape(first_lesson_url, quote=True)}">{start_label} &rarr;</a>'
                f'<a class="btn" href="{html.escape(course.url, quote=True)}">Course Overview</a>'
                '</div>'
                '<details class="course-card-lessons">'
                f'<summary>Jump directly to a lesson ({len(course.lessons)})</summary>'
                f'<ol>{lesson_links}</ol>'
                '</details>'
                '</section>'
            )

        extra_actions = [
            '<a class="btn" href="/course-plans/preview.html">All-in-One Static Preview</a>',
            '<a class="btn" href="/files/">Browse Workspace Files</a>',
        ]
        if (root / "courses" / "Syllabus.pdf").is_file():
            extra_actions.insert(0, '<a class="btn" href="/courses/Syllabus.pdf">Open Syllabus PDF</a>')

        body = (
            self._render_topbar(courses, active_page="home")
            + '<main class="home-main">'
            '<section class="hero">'
            '<h1>AI Engineering with Claude</h1>'
            f'<p>4 courses &middot; {total_lessons} lessons &middot; 38 hours total. '
            'Pick a course below to step through lessons in order with integrated materials, videos, and local code.</p>'
            f'<div class="hero-actions">{"".join(extra_actions)}</div>'
            '</section>'
            f'<div class="course-grid">{"".join(cards)}</div>'
            '</main>'
        )
        self._send_html("AI Engineering with Claude — All Courses", body, head_only=head_only)

    def _send_course_overview(self, slug: str, *, head_only: bool) -> None:
        root = self._workspace_root()
        courses = self._courses()
        course = find_course_by_slug(courses, slug)
        if course is None:
            self.send_error(404, "Course not found")
            return

        intro_html = rewrite_links_to_root(_render_md(course.intro_markdown), course.plan_path, root)
        wrap_up_html = (
            rewrite_links_to_root(_render_md(course.wrap_up_markdown), course.plan_path, root)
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
                f'<a class="lesson-row" href="{html.escape(lesson.url, quote=True)}">'
                '<div>'
                f'<div class="lesson-row-title">Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</div>'
                f'<div class="lesson-row-focus">{html.escape(focus)}</div>'
                '</div>'
                f'<div class="lesson-row-badges">{"".join(badges)}</div>'
                '</a>'
            )

        next_course = courses[course.index] if course.index < len(courses) else None
        prev_course = courses[course.index - 2] if course.index > 1 else None
        first_lesson = course.lessons[0] if course.lessons else None

        pager_left = (
            f'<a class="pager-link" href="{html.escape(prev_course.url, quote=True)}" data-prev-lesson>'
            f'<span class="pager-label">&larr; Previous Course</span>'
            f'<span class="pager-title">{html.escape(prev_course.short_title)}</span></a>'
            if prev_course
            else '<a class="pager-link" href="/"><span class="pager-label">&larr; Main Menu</span>'
            '<span class="pager-title">All Courses</span></a>'
        )
        pager_right = (
            f'<a class="pager-link is-next" href="{html.escape(first_lesson.url, quote=True)}" data-next-lesson>'
            '<span class="pager-label">Start Course &rarr;</span>'
            f'<span class="pager-title">Lesson {first_lesson.number}: {html.escape(first_lesson.title)}</span></a>'
            if first_lesson
            else ""
        )

        next_course_footer = (
            f'<p style="margin-top:24px;"><a class="btn" href="{html.escape(next_course.url, quote=True)}">'
            f'Next Course: {html.escape(next_course.short_title)} &rarr;</a></p>'
            if next_course
            else ""
        )

        body = (
            self._render_topbar(courses, active_slug=course.slug)
            + '<div class="workspace-layout">'
            + self._render_course_sidebar(course, active_lesson_num=None)
            + '<main class="content-column">'
            '<div class="breadcrumb"><a href="/">All Courses</a> <span>/</span> '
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
        self._send_html(f"{course.short_title} — Course Overview", body, head_only=head_only)

    def _render_lesson_pager(
        self,
        courses: list[CourseInfo],
        course: CourseInfo,
        lesson_idx: int,
        *,
        include_shortcuts: bool,
    ) -> str:
        prev_attr = " data-prev-lesson" if include_shortcuts else ""
        next_attr = " data-next-lesson" if include_shortcuts else ""

        if lesson_idx > 0:
            prev_lesson = course.lessons[lesson_idx - 1]
            left = (
                f'<a class="pager-link" href="{html.escape(prev_lesson.url, quote=True)}"{prev_attr}>'
                '<span class="pager-label">&larr; Previous Lesson</span>'
                f'<span class="pager-title">Lesson {prev_lesson.number}: {html.escape(prev_lesson.title)}</span></a>'
            )
        else:
            left = (
                f'<a class="pager-link" href="{html.escape(course.url, quote=True)}"{prev_attr}>'
                '<span class="pager-label">&larr; Course Overview</span>'
                f'<span class="pager-title">{html.escape(course.short_title)}</span></a>'
            )

        if lesson_idx + 1 < len(course.lessons):
            next_lesson = course.lessons[lesson_idx + 1]
            right = (
                f'<a class="pager-link is-next" href="{html.escape(next_lesson.url, quote=True)}"{next_attr}>'
                '<span class="pager-label">Next Lesson &rarr;</span>'
                f'<span class="pager-title">Lesson {next_lesson.number}: {html.escape(next_lesson.title)}</span></a>'
            )
        elif course.index < len(courses):
            next_course = courses[course.index]
            right = (
                f'<a class="pager-link is-next" href="{html.escape(next_course.url, quote=True)}"{next_attr}>'
                '<span class="pager-label">Next Course &rarr;</span>'
                f'<span class="pager-title">{html.escape(next_course.short_title)}</span></a>'
            )
        else:
            right = (
                f'<a class="pager-link is-next" href="/"{next_attr}>'
                '<span class="pager-label">All Done &rarr;</span>'
                '<span class="pager-title">Back to All Courses</span></a>'
            )

        return f'<nav class="lesson-pager" aria-label="Lesson navigation">{left}{right}</nav>'

    def _send_lesson_view(self, slug: str, lesson_num: int, *, head_only: bool) -> None:
        root = self._workspace_root()
        courses = self._courses()
        course = find_course_by_slug(courses, slug)
        if course is None:
            self.send_error(404, "Course not found")
            return

        lesson_idx: int | None = None
        lesson: LessonInfo | None = None
        for idx, item in enumerate(course.lessons):
            if item.number == lesson_num:
                lesson_idx = idx
                lesson = item
                break
        if lesson is None or lesson_idx is None:
            self.send_error(404, "Lesson not found")
            return

        plan_items = []
        for key in ("Focus", "Do", "Code", "Video", "Finish when"):
            if key in lesson.fields:
                rendered_val = _render_inline_md(lesson.fields[key], course.plan_path, root)
                plan_items.append(f'<li><strong>{html.escape(key)}:</strong> {rendered_val}</li>')

        materials_md = extract_lesson_materials(course.materials_path, lesson.materials_lesson_number)
        if materials_md:
            materials_html = rewrite_links_to_root(_render_md(materials_md), course.materials_path, root)
        else:
            materials_html = (
                '<p>Lesson materials section was not found automatically. '
                f'<a href="{html.escape(course.materials_url, quote=True)}">Open the full course materials document</a>.</p>'
            )

        top_pager = self._render_lesson_pager(courses, course, lesson_idx, include_shortcuts=True)
        bottom_pager = self._render_lesson_pager(courses, course, lesson_idx, include_shortcuts=False)

        body = (
            self._render_topbar(courses, active_slug=course.slug)
            + '<div class="workspace-layout">'
            + self._render_course_sidebar(course, active_lesson_num=lesson.number)
            + '<main class="content-column">'
            '<div class="breadcrumb">'
            '<a href="/">All Courses</a> <span>/</span> '
            f'<a href="{html.escape(course.url, quote=True)}">{html.escape(course.short_title)}</a> <span>/</span> '
            f'<span>Lesson {lesson.number} of {len(course.lessons)}</span>'
            '</div>'
            f'{top_pager}'
            '<article class="doc-card">'
            f'<h1>Lesson {lesson.number} &mdash; {html.escape(lesson.title)}</h1>'
            '<section class="lesson-plan-card">'
            '<h2>Lesson Guide &amp; Resources</h2>'
            f'<ul class="lesson-plan-list">{"".join(plan_items)}</ul>'
            f'<p style="margin:12px 0 0; font-size:13px; color:var(--muted);">'
            f'<a href="{html.escape(course.materials_url, quote=True)}">Open full course materials</a></p>'
            '</section>'
            f'<section class="lesson-materials">{materials_html}</section>'
            '</article>'
            f'{bottom_pager}'
            '</main></div>'
        )
        self._send_html(
            f"Lesson {lesson.number}: {lesson.title} — {course.short_title}",
            body,
            head_only=head_only,
        )

    def _route_request(self, *, head_only: bool) -> bool:
        """Handle custom course UI routes. Returns True if the request was handled."""
        parsed = urlsplit(self.path)
        req_path = unquote(parsed.path)

        if req_path in ("", "/"):
            self._send_home(head_only=head_only)
            return True

        if req_path in ("/files", "/files/"):
            self._send_directory_page(self._workspace_root(), display_path="/", head_only=head_only)
            return True

        course_match = _COURSE_ROUTE_RE.match(req_path)
        if course_match:
            self._send_course_overview(course_match.group(1), head_only=head_only)
            return True

        lesson_match = _LESSON_ROUTE_RE.match(req_path)
        if lesson_match:
            self._send_lesson_view(lesson_match.group(1), int(lesson_match.group(2)), head_only=head_only)
            return True

        return False

    def do_GET(self) -> None:
        """Serve interactive course views, rendered Markdown, or static files."""
        if self._route_request(head_only=False):
            return

        path = self._requested_path()
        if not self._is_safe_path(path):
            self.send_error(404, "File not found")
            return

        query = parse_qs(urlsplit(self.path).query)
        is_raw_source = query.get("raw") == ["1"]
        if path.is_dir():
            if not urlsplit(self.path).path.endswith("/"):
                self.send_response(301)
                self.send_header("Location", urlsplit(self.path).path + "/")
                self.end_headers()
                return
            self._send_directory_page(path, display_path=urlsplit(self.path).path, head_only=False)
            return

        if path.suffix.lower() == ".md" and not is_raw_source:
            self._send_markdown(path, head_only=False)
            return

        super().do_GET()

    def do_HEAD(self) -> None:
        """Return headers without response body for HEAD requests."""
        if self._route_request(head_only=True):
            return

        path = self._requested_path()
        if not self._is_safe_path(path):
            self.send_error(404, "File not found")
            return

        query = parse_qs(urlsplit(self.path).query)
        is_raw_source = query.get("raw") == ["1"]
        if path.is_dir():
            self._send_directory_page(path, display_path=urlsplit(self.path).path, head_only=True)
            return

        if path.suffix.lower() == ".md" and not is_raw_source:
            self._send_markdown(path, head_only=True)
            return

        super().do_HEAD()

    def _send_markdown(self, path: Path, *, head_only: bool) -> None:
        """Convert one local Markdown file into a readable page with persistent course navigation."""
        try:
            source = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            self.send_error(404, "File not found")
            return

        root = self._workspace_root()
        courses = self._courses()
        owner_course = find_course_for_path(courses, path, root)
        rendered = rewrite_links_to_root(_render_md(source), path, root)
        source_href = html.escape(urlsplit(self.path).path + "?raw=1", quote=True)

        toolbar_left = []
        if owner_course is not None:
            toolbar_left.append(
                f'<a class="btn" href="{html.escape(owner_course.url, quote=True)}">'
                f'&larr; {html.escape(owner_course.short_title)}</a>'
            )
        parent_rel = path.parent.relative_to(root).as_posix()
        parent_href = "/files/" if parent_rel == "." else "/" + quote(parent_rel, safe="/.-_~") + "/"
        toolbar_left.append(f'<a href="{html.escape(parent_href, quote=True)}">Open parent folder</a>')

        body = (
            self._render_topbar(courses, active_slug=owner_course.slug if owner_course else None)
            + '<main class="content-column">'
            '<article class="doc-card">'
            '<div class="doc-toolbar">'
            f'<div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">{"".join(toolbar_left)}</div>'
            f'<a href="{source_href}">View Markdown source</a>'
            '</div>'
            f'{rendered}'
            '</article>'
            '</main>'
        )
        self._send_html(f"{path.name} — Course Workspace", body, head_only=head_only)

    def _send_directory_page(self, directory: Path, *, display_path: str, head_only: bool) -> None:
        """Show a clean directory listing with persistent top navigation and README shortcut."""
        try:
            names = sorted(os.listdir(directory), key=str.casefold)
        except OSError:
            self.send_error(404, "Directory listing unavailable")
            return

        root = self._workspace_root()
        courses = self._courses()
        owner_course = find_course_for_path(courses, directory, root)
        rel_dir = directory.relative_to(root).as_posix()
        url_prefix = "/" if rel_dir == "." else "/" + quote(rel_dir, safe="/.-_~") + "/"

        readme_href: str | None = None
        links = []
        if rel_dir != ".":
            parent_rel = directory.parent.relative_to(root).as_posix()
            parent_href = "/files/" if parent_rel == "." else "/" + quote(parent_rel, safe="/.-_~") + "/"
            links.append(f'<li><a href="{html.escape(parent_href, quote=True)}">&larr; Parent folder (..)</a></li>')

        for name in names:
            item = (directory / name).resolve()
            if not self._is_safe_path(item):
                continue
            label = name + ("/" if item.is_dir() else "")
            href = url_prefix + quote(name, safe="") + ("/" if item.is_dir() else "")
            if name.lower() == "readme.md" and item.is_file():
                readme_href = href
            links.append(f'<li><a href="{html.escape(href, quote=True)}">{html.escape(label)}</a></li>')

        actions = []
        if owner_course is not None:
            actions.append(
                f'<a class="btn" href="{html.escape(owner_course.url, quote=True)}">'
                f'&larr; {html.escape(owner_course.short_title)}</a>'
            )
        if readme_href is not None:
            actions.append(f'<a class="btn btn-primary" href="{html.escape(readme_href, quote=True)}">Open README.md</a>')

        body = (
            self._render_topbar(
                courses,
                active_slug=owner_course.slug if owner_course else None,
                active_page="files" if rel_dir == "." else None,
            )
            + '<main class="content-column">'
            '<article class="doc-card">'
            '<div class="doc-toolbar">'
            f'<div><strong>Folder:</strong> <code>{html.escape(display_path)}</code></div>'
            f'<div style="display:flex; gap:8px; flex-wrap:wrap;">{"".join(actions)}</div>'
            '</div>'
            f'<ul class="file-list">{"".join(links)}</ul>'
            '</article>'
            '</main>'
        )
        self._send_html(f"Files: {display_path}", body, head_only=head_only)

    def list_directory(self, path: str) -> io.BytesIO:
        """Fallback directory listing delegating to _send_directory_page."""
        self._send_directory_page(Path(path).resolve(), display_path=urlsplit(self.path).path, head_only=False)
        return io.BytesIO()


def main() -> None:
    """Start the local course UI and rendered Markdown server."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", help="Interface to bind (default: localhost only)")
    parser.add_argument("--port", type=int, default=8765, help="Port to serve on")
    parser.add_argument("--directory", type=Path, default=WORKSPACE_ROOT, help="Workspace directory to serve")
    args = parser.parse_args()

    directory = args.directory.resolve(strict=True)
    handler = partial(WorkspaceHandler, directory=str(directory))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving {directory} at http://{args.host}:{args.port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopping workspace server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

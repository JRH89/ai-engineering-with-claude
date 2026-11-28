"""Render the four course plan Markdown files into a static browser preview page."""

from __future__ import annotations

import os
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

import markdown

RENDER_DIR = Path(__file__).resolve().parent
if str(RENDER_DIR) not in sys.path:
    sys.path.insert(0, str(RENDER_DIR))

from course_data import (  # noqa: E402
    WORKSPACE_ROOT,
    CourseInfo,
    load_courses,
    rewrite_links_relative_to,
)

ASSET_VERSION = "2"


def _md_to_html(text: str, source_path: Path) -> str:
    converted = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    return rewrite_links_relative_to(converted, source_path, RENDER_DIR)


def _render_sidebar(courses: list[CourseInfo]) -> str:
    groups = []
    for course in courses:
        lesson_items = "\n".join(
            f'<li><a href="#{escape(lesson.anchor_id)}">L{lesson.number}: {escape(lesson.title)}</a></li>'
            for lesson in course.lessons
        )
        open_attr = " open" if course.index == 1 else ""
        groups.append(
            f'<details class="preview-course-group"{open_attr}>'
            f'<summary><a href="#course-{course.index}">{escape(course.short_title)}</a></summary>'
            f"<ul>{lesson_items}</ul>"
            "</details>"
        )
    return "\n".join(groups)


def _render_course_article(courses: list[CourseInfo], course: CourseInfo) -> str:
    intro_html = _md_to_html(course.intro_markdown, course.plan_path)
    wrap_up_html = _md_to_html(course.wrap_up_markdown, course.plan_path) if course.wrap_up_markdown else ""

    lesson_blocks = []
    for idx, lesson in enumerate(course.lessons):
        if idx > 0:
            prev_link = f'<a href="#{escape(course.lessons[idx - 1].anchor_id)}">&larr; Lesson {course.lessons[idx - 1].number}</a>'
        else:
            prev_link = f'<a href="#course-{course.index}">&larr; Course {course.index} top</a>'

        if idx + 1 < len(course.lessons):
            next_link = f'<a href="#{escape(course.lessons[idx + 1].anchor_id)}">Lesson {course.lessons[idx + 1].number} &rarr;</a>'
        elif course.index < len(courses):
            next_link = f'<a href="#course-{course.index + 1}">Course {course.index + 1} &rarr;</a>'
        else:
            next_link = '<a href="#all-courses">All Courses &uarr;</a>'

        body_html = _md_to_html(lesson.body_markdown, course.plan_path)
        lesson_blocks.append(
            f'<section id="{escape(lesson.anchor_id)}">'
            f'<h3>Lesson {lesson.number} &mdash; {escape(lesson.title)}</h3>'
            f'<div class="preview-lesson-nav">{prev_link}'
            '<a href="#all-courses">All Courses</a>'
            f"{next_link}</div>"
            f"{body_html}"
            "</section>"
        )

    source_link = os.path.relpath(course.plan_path, RENDER_DIR).replace(os.sep, "/")
    source_link = quote(source_link, safe="/.-_~")
    return (
        f'<article class="course" id="course-{course.index}" aria-label="{escape(course.short_title)}">'
        f"<h1>{escape(course.title)}</h1>"
        f"{intro_html}"
        "<h2>Lessons</h2>"
        f'{"".join(lesson_blocks)}'
        f"{wrap_up_html}"
        f'<p class="source-link"><a href="{escape(source_link, quote=True)}">View the Markdown source</a></p>'
        "</article>"
    )


def main() -> None:
    """Write a responsive static reader beside its local theme assets and Markdown plans."""
    courses = load_courses(WORKSPACE_ROOT)
    sidebar_groups = _render_sidebar(courses)
    course_cards = "\n".join(
        f'<a class="btn" href="#course-{c.index}">{escape(c.short_title)} ({len(c.lessons)} lessons)</a>'
        for c in courses
    )
    content = "\n".join(_render_course_article(courses, course) for course in courses)

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>AI Engineering with Claude · Course Plans</title>
  <link rel="stylesheet" href="theme.css?v={ASSET_VERSION}">
  <script src="theme.js?v={ASSET_VERSION}" defer></script>
</head>
<body>
  <div class="layout">
    <nav aria-label="Course plans">
      <p class="brand"><strong>AI Engineering<br>with Claude</strong></p>
      <p class="hint">Syllabus order &middot; 38 hours total</p>
      <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px;">
        <a class="sidebar-back" style="margin:0;" href="#all-courses">All Courses</a>
        <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">Dark mode</button>
      </div>
      {sidebar_groups}
    </nav>
    <main>
      <section id="all-courses" class="hero">
        <h1>All Courses</h1>
        <p>Jump to any course or expand a course in the sidebar to go straight to a lesson. For the full interactive lesson-by-lesson reader with embedded materials, start <code>course-plans/serve_workspace.py</code>.</p>
        <div class="hero-actions">{course_cards}</div>
      </section>
      {content}
    </main>
  </div>
</body>
</html>
"""
    (RENDER_DIR / "preview.html").write_text(page, encoding="utf-8")
    print(f"Rendered {len(courses)} course plans to {RENDER_DIR / 'preview.html'}")


if __name__ == "__main__":
    main()

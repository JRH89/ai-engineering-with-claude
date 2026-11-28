"""Shared course and lesson metadata loader for the local course workspace UI."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit


WORKSPACE_ROOT = Path(__file__).resolve().parent.parent

COURSE_SPECS = (
    {
        "index": 1,
        "slug": "01-harness-engineering",
        "short_title": "Course 1: Harness Engineering",
        "plan_rel": "courses/01-harness-engineering/01-harness-engineering.md",
        "materials_rel": "courses/01-harness-engineering/materials/Harness_Engineering_Complete_Materials.md",
        "hours": "12 hours",
    },
    {
        "index": 2,
        "slug": "02-mcp-in-action",
        "short_title": "Course 2: MCP in Action",
        "plan_rel": "courses/02-mcp-in-action/02-mcp-in-action.md",
        "materials_rel": "courses/02-mcp-in-action/materials/MCP_In_Action_Complete_Materials.md",
        "hours": "11 hours",
    },
    {
        "index": 3,
        "slug": "03-agent-evaluation-and-observability",
        "short_title": "Course 3: Evaluation & Observability",
        "plan_rel": "courses/03-agent-evaluation-and-observability/03-agent-evaluation-and-observability.md",
        "materials_rel": "courses/03-agent-evaluation-and-observability/materials/Agent_Evaluation_and_Observability_Complete_Materials.md",
        "hours": "7 hours",
    },
    {
        "index": 4,
        "slug": "04-bounded-autonomy-and-guardrails",
        "short_title": "Course 4: Bounded Autonomy & Guardrails",
        "plan_rel": "courses/04-bounded-autonomy-and-guardrails/04-bounded-autonomy-and-guardrails.md",
        "materials_rel": "courses/04-bounded-autonomy-and-guardrails/materials/Bounded_Autonomy_and_Guardrails_Complete_Materials.md",
        "hours": "8 hours",
    },
)

_LESSON_HEADING_RE = re.compile(r"^###\s+Lesson\s+(\d+)\s+[—-]\s+(.+?)\s*$")
_MATERIALS_LESSON_RE = re.compile(r"LESSON\s+(\d+)")
_MATERIALS_SECTION_RE = re.compile(r"^##\s+LESSON\s+(\d+)\s*:\s*(.*)$")
_MATERIALS_END_RE = re.compile(r"^##\s+VIDEO\s+TRANSCRIPTS\b")
_BULLET_RE = re.compile(r"^-\s+\*\*([^*]+?):\*\*\s*(.*)$")


@dataclass(frozen=True)
class LessonInfo:
    """Metadata and Markdown content for one lesson inside a course."""

    course_slug: str
    number: int
    title: str
    materials_lesson_number: int
    body_markdown: str
    fields: dict[str, str] = field(default_factory=dict)

    @property
    def url(self) -> str:
        return f"/course/{self.course_slug}/lesson/{self.number}"

    @property
    def anchor_id(self) -> str:
        return f"{self.course_slug}-lesson-{self.number}"


@dataclass(frozen=True)
class CourseInfo:
    """Parsed structure of one course plan and its linked materials."""

    index: int
    slug: str
    short_title: str
    title: str
    hours: str
    plan_rel: str
    materials_rel: str
    intro_markdown: str
    summary: str
    wrap_up_markdown: str
    lessons: tuple[LessonInfo, ...]

    @property
    def url(self) -> str:
        return f"/course/{self.slug}/"

    @property
    def plan_path(self) -> Path:
        return WORKSPACE_ROOT / self.plan_rel

    @property
    def materials_path(self) -> Path:
        return WORKSPACE_ROOT / self.materials_rel

    @property
    def materials_url(self) -> str:
        return "/" + quote(self.materials_rel, safe="/.-_~")

    def lesson_by_number(self, number: int) -> LessonInfo | None:
        for lesson in self.lessons:
            if lesson.number == number:
                return lesson
        return None


def _parse_lesson_fields(body_markdown: str) -> dict[str, str]:
    """Extract standard '- **Field:** value' bullets from a lesson plan section."""
    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in body_markdown.splitlines():
        match = _BULLET_RE.match(line.strip())
        if match:
            current_key = match.group(1).strip()
            fields[current_key] = match.group(2).strip()
        elif current_key and line.strip():
            fields[current_key] = f"{fields[current_key]} {line.strip()}"
    return fields


def _extract_summary(intro_markdown: str) -> str:
    """Pick the first descriptive paragraph from the course plan intro."""
    paragraphs = [p.strip() for p in re.split(r"\r?\n\s*\r?\n", intro_markdown) if p.strip()]
    for paragraph in paragraphs:
        if paragraph.startswith("#") or paragraph.startswith("**"):
            continue
        return re.sub(r"\s+", " ", paragraph)
    return ""


def parse_course(spec: dict[str, object], workspace_root: Path = WORKSPACE_ROOT) -> CourseInfo:
    """Parse one course plan Markdown file into structured course and lesson objects."""
    plan_path = workspace_root / str(spec["plan_rel"])
    raw = plan_path.read_text(encoding="utf-8-sig")
    lines = raw.splitlines()

    title = str(spec["short_title"])
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
            break

    lessons_start = len(lines)
    wrap_up_start = len(lines)
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped == "## Lessons" and lessons_start == len(lines):
            lessons_start = idx
        elif stripped == "## Course wrap-up":
            wrap_up_start = idx

    intro_lines = lines[1:lessons_start] if lines and lines[0].startswith("# ") else lines[:lessons_start]
    intro_markdown = "\n".join(intro_lines).strip()
    wrap_up_markdown = "\n".join(lines[wrap_up_start:]).strip() if wrap_up_start < len(lines) else ""

    lesson_lines = lines[lessons_start:wrap_up_start]
    lessons: list[LessonInfo] = []
    current_num: int | None = None
    current_title: str = ""
    current_body: list[str] = []

    def flush_lesson() -> None:
        if current_num is None:
            return
        body = "\n".join(current_body).strip()
        fields = _parse_lesson_fields(body)
        materials_match = _MATERIALS_LESSON_RE.search(fields.get("Materials", ""))
        materials_num = int(materials_match.group(1)) if materials_match else current_num
        lessons.append(
            LessonInfo(
                course_slug=str(spec["slug"]),
                number=current_num,
                title=current_title,
                materials_lesson_number=materials_num,
                body_markdown=body,
                fields=fields,
            )
        )

    for line in lesson_lines:
        match = _LESSON_HEADING_RE.match(line.strip())
        if match:
            flush_lesson()
            current_num = int(match.group(1))
            current_title = match.group(2).strip()
            current_body = []
        elif current_num is not None:
            current_body.append(line)
    flush_lesson()

    return CourseInfo(
        index=int(spec["index"]),
        slug=str(spec["slug"]),
        short_title=str(spec["short_title"]),
        title=title,
        hours=str(spec["hours"]),
        plan_rel=str(spec["plan_rel"]),
        materials_rel=str(spec["materials_rel"]),
        intro_markdown=intro_markdown,
        summary=_extract_summary(intro_markdown),
        wrap_up_markdown=wrap_up_markdown,
        lessons=tuple(lessons),
    )


def load_courses(workspace_root: Path = WORKSPACE_ROOT) -> list[CourseInfo]:
    """Load all courses in syllabus order."""
    return [parse_course(spec, workspace_root) for spec in COURSE_SPECS]


def find_course_by_slug(courses: list[CourseInfo], slug: str) -> CourseInfo | None:
    """Look up a course by its folder slug."""
    for course in courses:
        if course.slug == slug:
            return course
    return None


def find_course_for_path(courses: list[CourseInfo], path: Path, workspace_root: Path = WORKSPACE_ROOT) -> CourseInfo | None:
    """Return the course that owns a given file or directory inside courses/."""
    try:
        rel = path.resolve().relative_to(workspace_root.resolve())
    except ValueError:
        return None
    if len(rel.parts) >= 2 and rel.parts[0] == "courses":
        return find_course_by_slug(courses, rel.parts[1])
    return None


def extract_lesson_materials(materials_path: Path, materials_lesson_number: int) -> str | None:
    """Extract the '## LESSON N: ...' section from a course's Complete_Materials.md."""
    try:
        lines = materials_path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    except OSError:
        return None

    start_idx: int | None = None
    end_idx = len(lines)
    for idx, line in enumerate(lines):
        section_match = _MATERIALS_SECTION_RE.match(line)
        if section_match:
            found_num = int(section_match.group(1))
            if found_num == materials_lesson_number and start_idx is None:
                start_idx = idx
            elif start_idx is not None:
                end_idx = idx
                break
        elif start_idx is not None and _MATERIALS_END_RE.match(line):
            end_idx = idx
            break

    if start_idx is None:
        return None
    # Drop the leading '## LESSON N: ...' heading since the page header already displays it.
    return "\n".join(lines[start_idx + 1 : end_idx]).strip()


def rewrite_links_to_root(html_content: str, source_path: Path, workspace_root: Path = WORKSPACE_ROOT) -> str:
    """Rewrite relative href links from a Markdown file into root-relative server URLs."""
    root_resolved = workspace_root.resolve()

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

        if (parsed.path.endswith("/") or target.is_dir()) and not rel.endswith("/"):
            rel += "/"
        href = "/" + quote(rel, safe="/.-_~")
        if parsed.query:
            href += "?" + parsed.query
        if parsed.fragment:
            href += "#" + parsed.fragment
        return f'href="{escape(href, quote=True)}"'

    return re.sub(r'href="([^"]*)"', rewrite, html_content)


def rewrite_links_relative_to(html_content: str, source_path: Path, target_dir: Path) -> str:
    """Rewrite relative href links from a Markdown file so they resolve from target_dir."""

    def rewrite(match: re.Match[str]) -> str:
        raw_href = match.group(1)
        parsed = urlsplit(unescape(raw_href))
        if parsed.scheme or parsed.netloc or parsed.path.startswith("/") or not parsed.path:
            return match.group(0)

        target = (source_path.parent / unquote(parsed.path)).resolve()
        relative = os.path.relpath(target, target_dir).replace(os.sep, "/")
        if parsed.path.endswith("/") and not relative.endswith("/"):
            relative += "/"
        href = quote(relative, safe="/.-_~")
        if parsed.query:
            href += "?" + parsed.query
        if parsed.fragment:
            href += "#" + parsed.fragment
        return f'href="{escape(href, quote=True)}"'

    return re.sub(r'href="([^"]*)"', rewrite, html_content)

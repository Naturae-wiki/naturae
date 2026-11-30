"""Open task issues for outline pages that are ready to be written.

This module holds the data types and pure functions: reading the outline and
content, the hidden issue marker, readiness and the issue text.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

WITHDRAWN = "<!-- naturae-outline-withdrawn -->"
MARKER_RE = re.compile(r"<!-- naturae-outline id=(\S+) -->")
SITE = "https://naturae.wiki"


@dataclass(frozen=True)
class OutlinePage:
    id: str
    title: str
    summary: str
    prerequisites: tuple[str, ...]
    area: str
    area_title: str
    section_title: str


@dataclass(frozen=True)
class TaskIssue:
    number: int
    title: str
    body: str
    open: bool
    labels: tuple[str, ...]
    state_reason: str | None  # "completed" | "not_planned" | None


def load_outline(root: Path) -> list[OutlinePage]:
    pages = []
    for f in sorted((root / "outline").glob("*.yml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        area = data.get("area") or f.stem
        area_title = data.get("title") or area
        for sec in data.get("sections") or []:
            for p in sec.get("pages") or []:
                pages.append(OutlinePage(
                    id=p["id"], title=p["title"], summary=p.get("summary", ""),
                    prerequisites=tuple(p.get("prerequisites") or ()),
                    area=area, area_title=area_title, section_title=sec.get("title", "")))
    return pages


def written_ids(root: Path) -> set[str]:
    base = root / "content"
    return {str(p.relative_to(base).with_suffix("")) for p in base.rglob("*.md") if p.name != "README.md"}


def released_areas(root: Path) -> set[str]:
    f = root / ".github" / "released-areas.yml"
    if not f.exists():
        return set()
    return set(yaml.safe_load(f.read_text(encoding="utf-8")) or [])


def marker(page_id: str) -> str:
    return f"<!-- naturae-outline id={page_id} -->"


def parse_marker(body: str) -> str | None:
    m = MARKER_RE.search(body or "")
    return m.group(1) if m else None


def is_withdrawn(issue: TaskIssue) -> bool:
    return WITHDRAWN in (issue.body or "")


def dependents(pages: list[OutlinePage]) -> dict[str, list[OutlinePage]]:
    out: dict[str, list[OutlinePage]] = {}
    for p in pages:
        for pre in p.prerequisites:
            out.setdefault(pre, []).append(p)
    return out


def render_issue(page: OutlinePage, by_id: dict[str, OutlinePage],
                 deps: dict[str, list[OutlinePage]]) -> tuple[str, str]:
    def name(pid: str) -> str:
        return by_id[pid].title if pid in by_id else pid

    if page.prerequisites:
        pre = "Prerequisites (written): " + ", ".join(
            f"[{name(q)}]({SITE}/{q}) (`{q}`)" for q in page.prerequisites)
    else:
        pre = "Prerequisites: none"
    lines = [
        marker(page.id),
        "### Kind",
        "New page",
        "",
        "### Pages involved",
        page.id,
        "",
        "### Instructions",
        f"Write the page **{page.title}** (section *{page.section_title}*, area *{page.area_title}*).",
        "",
        f"Summary from the outline: {page.summary}",
        "",
        "Write for a reader who knows the prerequisites below and nothing beyond them; link to them,",
        "do not re-explain them.",
        pre,
    ]
    later = deps.get(page.id, [])
    if later:
        lines.append("Pages that will build on this one: " + ", ".join(d.title for d in later)
                     + " (so the page sets up what they need).")
    prereq_list = "[" + ", ".join(page.prerequisites) + "]"
    lines += [
        "",
        "Follow `conventions.md`. Check facts against the open sources in `docs/SOURCES.md` and list",
        "only those actually used in `references`. Add a figure (script + SVG in",
        "`figures/<same path>/`) where it helps.",
        "",
        "### Done when",
        f"- `content/{page.id}.md` exists with this `id`,",
        f"  `status: ai-draft`, `generated_by`, and `prerequisites` equal to {prereq_list}",
        "  (a prerequisite may be dropped if it is not really needed; none added that is not on `main`);",
        "- its `title` and `summary` match the outline (small wording fixes are fine);",
        "- `validate.py` passes.",
        "",
    ]
    return f"[task] Write: {page.title}", "\n".join(lines)


def ready_pages(pages: list[OutlinePage], written: set[str], released: set[str],
                issues: list[TaskIssue]) -> list[OutlinePage]:
    blocked = set()
    for i in issues:
        pid = parse_marker(i.body)
        if pid and (i.open or not is_withdrawn(i)):
            blocked.add(pid)
    by_area: dict[str, list[OutlinePage]] = {}
    for p in pages:
        if (p.area in released and p.id not in written and p.id not in blocked
                and all(q in written for q in p.prerequisites)):
            by_area.setdefault(p.area, []).append(p)
    queues = [by_area[a] for a in sorted(by_area)]
    out = []
    for rank in range(max(map(len, queues), default=0)):
        out += [q[rank] for q in queues if rank < len(q)]
    return out

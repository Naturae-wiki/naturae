"""Open task issues for outline pages that are ready to be written.

This module holds the data types and pure functions (reading the outline and
content, the hidden issue marker, readiness, the issue text), the sync and cap
rules, a small GitHub client and the command line entry point.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path

import yaml

WITHDRAWN = "<!-- naturae-outline-withdrawn -->"
MARKER_RE = re.compile(r"<!-- naturae-outline id=(\S+) -->")
SITE = "https://naturae.wiki"
CLAIMED = "claimed"
OUTLINE_LABEL = "outline-page"
MAX_WRITES = 100
MAX_CREATE = 50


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
    data = yaml.safe_load(f.read_text(encoding="utf-8"))
    if data is None:
        return set()
    if not isinstance(data, list) or not all(isinstance(a, str) for a in data):
        raise ValueError(f"{f}: must be a list of area names (strings), got {data!r}")
    return set(data)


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


@dataclass(frozen=True)
class Create:
    title: str
    body: str


@dataclass(frozen=True)
class Edit:
    number: int
    title: str
    body: str


@dataclass(frozen=True)
class Close:
    number: int
    reason: str  # "completed" | "not_planned"
    comment: str
    withdraw: bool


def _same(a: str, b: str) -> bool:
    return (a or "").replace("\r\n", "\n").strip() == b.strip()


def plan_sync(pages: list[OutlinePage], written: set[str],
              issues: list[TaskIssue]) -> list[Edit | Close]:
    by_id = {p.id: p for p in pages}
    deps = dependents(pages)
    actions: list[Edit | Close] = []
    for i in issues:
        if not i.open or CLAIMED in i.labels:
            continue
        pid = parse_marker(i.body)
        if pid is None:
            continue
        page = by_id.get(pid)
        if page is None:
            actions.append(Close(i.number, "not_planned",
                                 "This page was removed from the outline.", True))
        elif pid in written:
            actions.append(Close(i.number, "completed", "This page now exists on main.", False))
        elif any(q not in written for q in page.prerequisites):
            actions.append(Close(i.number, "not_planned",
                                 "A prerequisite is not written yet; this task will come back when it is.",
                                 True))
        else:
            title, body = render_issue(page, by_id, deps)
            if i.title != title or not _same(i.body, body):
                actions.append(Edit(i.number, title, body))
    return actions


def plan_release(ready: list[OutlinePage], issues: list[TaskIssue],
                 by_id: dict[str, OutlinePage], deps: dict[str, list[OutlinePage]],
                 max_available: int, max_open: int, max_create: int) -> list[Create]:
    available = sum(1 for i in issues if i.open and CLAIMED not in i.labels)
    open_count = sum(1 for i in issues if i.open)
    n = max(0, min(max_available - available, max_open - open_count, max_create))
    return [Create(*render_issue(p, by_id, deps)) for p in ready[:n]]


def _after_sync(issues: list[TaskIssue], sync: list[Edit | Close]) -> list[TaskIssue]:
    closes = {a.number: a for a in sync if isinstance(a, Close)}
    out = []
    for i in issues:
        c = closes.get(i.number)
        if c is None:
            out.append(i)
            continue
        body = i.body + "\n" + WITHDRAWN if c.withdraw else i.body
        out.append(replace(i, open=False, body=body, state_reason=c.reason))
    return out


def plan_run(root: Path, issues: list[TaskIssue], max_available: int,
             max_open: int) -> list[Create | Edit | Close]:
    pages = load_outline(root)
    written = written_ids(root)
    sync = plan_sync(pages, written, issues)
    after = _after_sync(issues, sync)
    by_id = {p.id: p for p in pages}
    ready = ready_pages(pages, written, released_areas(root), after)
    creates = plan_release(ready, after, by_id, dependents(pages),
                           max_available, max_open, MAX_CREATE)
    out: list[Create | Edit | Close] = []
    writes = 0
    for a in sync + creates:
        cost = 2 if isinstance(a, Close) else 1  # a Close is a comment plus a PATCH
        if writes + cost > MAX_WRITES:
            break
        out.append(a)
        writes += cost
    return out


class GitHubError(Exception):
    def __init__(self, method: str, url: str, status: int, body: str):
        super().__init__(f"{method} {url} -> {status}: {body}")


class GitHubIssues:
    def __init__(self, repo: str, token: str, api: str = "https://api.github.com"):
        self.repo = repo
        self.token = token
        self.api = api.rstrip("/")

    def _request(self, method: str, url: str, payload: dict | None = None):
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers={
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "naturae-release-tasks",
            "Content-Type": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read()
                return (json.loads(body) if body else None), resp.headers.get("Link", "")
        except urllib.error.HTTPError as e:
            raise GitHubError(method, url, e.code, e.read().decode("utf-8", "replace")) from e
        except urllib.error.URLError as e:
            raise GitHubError(method, url, 0, f"request failed: {e.reason}") from e
        except OSError as e:  # socket timeouts and resets while reading the response
            raise GitHubError(method, url, 0, f"request failed: {e!r}") from e

    @staticmethod
    def _next(link: str) -> str | None:
        for part in link.split(","):
            m = re.match(r'\s*<([^>]+)>\s*;\s*rel="next"', part)
            if m:
                return m.group(1)
        return None

    def outline_issues(self) -> list[TaskIssue]:
        url: str | None = (f"{self.api}/repos/{self.repo}/issues"
                           f"?labels={OUTLINE_LABEL}&state=all&per_page=100")
        out = []
        while url:
            items, link = self._request("GET", url)
            for it in items:
                if "pull_request" in it:
                    continue
                out.append(TaskIssue(
                    number=it["number"], title=it["title"], body=it.get("body") or "",
                    open=it["state"] == "open",
                    labels=tuple(l["name"] for l in it.get("labels", [])),
                    state_reason=it.get("state_reason")))
            url = self._next(link)
        return out

    def create(self, title: str, body: str) -> int:
        data, _ = self._request("POST", f"{self.api}/repos/{self.repo}/issues", {
            "title": title, "body": body, "labels": ["task", OUTLINE_LABEL]})
        names = {l.get("name") for l in data.get("labels") or []}
        if OUTLINE_LABEL not in names:
            raise GitHubError("POST", f"{self.api}/repos/{self.repo}/issues", 200,
                              f"issue #{data['number']} was created without the "
                              f"'{OUTLINE_LABEL}' label; check the token's permissions")
        return data["number"]

    def edit(self, number: int, title: str, body: str) -> None:
        self._request("PATCH", f"{self.api}/repos/{self.repo}/issues/{number}",
                      {"title": title, "body": body})

    def close(self, number: int, reason: str, comment: str, body: str | None,
              pause: float = 0.0) -> None:
        base = f"{self.api}/repos/{self.repo}/issues/{number}"
        self._request("POST", f"{base}/comments", {"body": comment})
        if pause:
            time.sleep(pause)
        payload: dict = {"state": "closed", "state_reason": reason}
        if body is not None:
            payload["body"] = body + "\n" + WITHDRAWN
        self._request("PATCH", base, payload)


def apply(actions: list[Create | Edit | Close], client, dry_run: bool, pause: float = 1.0,
          bodies: dict[int, str] | None = None) -> None:
    bodies = bodies or {}
    for n, a in enumerate(actions):
        if isinstance(a, Create):
            print(f"create: {a.title}")
        elif isinstance(a, Edit):
            print(f"edit #{a.number}: {a.title}")
        else:
            print(f"close #{a.number} ({a.reason}{', withdrawn' if a.withdraw else ''}): {a.comment}")
        if dry_run:
            continue
        if n and pause:
            time.sleep(pause)
        if isinstance(a, Create):
            client.create(a.title, a.body)
        elif isinstance(a, Edit):
            client.edit(a.number, a.title, a.body)
        else:
            client.close(a.number, a.reason, a.comment,
                         bodies.get(a.number, "") if a.withdraw else None, pause=pause)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args(argv)
    dry = args.dry_run or os.environ.get("DRY_RUN", "").lower() == "true"
    client = GitHubIssues(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"],
                          os.environ.get("GITHUB_API_URL", "https://api.github.com"))
    try:
        for name in sorted(released_areas(args.root) - {p.area for p in load_outline(args.root)}):
            print(f"warning: released area '{name}' is not an area of the outline", file=sys.stderr)
        issues = client.outline_issues()
        actions = plan_run(args.root, issues, int(os.environ.get("MAX_AVAILABLE", "50")),
                           int(os.environ.get("MAX_OPEN", "200")))
        if not actions:
            print("nothing to do")
        apply(actions, client, dry, bodies={i.number: i.body for i in issues})
    except GitHubError as e:
        print(f"GitHub API error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Check the outline files in outline/*.yml.

The outline lists every page Naturae plans to have, before it is written.
Checks: id format and nesting, unique ids, title and summary lengths,
prerequisites that exist (in the outline or in content/), no cycles.
Warns about pages in different areas that share the same final slug
(likely duplicates).

Usage: python scripts/check_outline.py [outline/area.yml ...]
With no arguments every outline file is checked.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*(/[a-z0-9]+(-[a-z0-9]+)*)*$")

errors: list[str] = []
warnings: list[str] = []


def load_all():
    pages = {}  # id -> (file, page dict)
    for f in sorted((ROOT / "outline").glob("*.yml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        area = data.get("area")
        if f.stem != area:
            errors.append(f"{f.name}: area '{area}' does not match the file name")
        for sec in data.get("sections") or []:
            sid = sec.get("id", "")
            if not ID_RE.match(sid) or sid.split("/")[0] != area or sid.count("/") != 1:
                errors.append(f"{f.name}: bad section id '{sid}'")
            if not sec.get("title"):
                errors.append(f"{f.name}: section '{sid}' has no title")
            for p in sec.get("pages") or []:
                pid = p.get("id", "")
                if not ID_RE.match(pid) or not pid.startswith(sid + "/") or pid.count("/") != 2:
                    errors.append(f"{f.name}: bad page id '{pid}' (must be {sid}/<slug>)")
                if pid in pages:
                    errors.append(f"{f.name}: duplicate id '{pid}' (also in {pages[pid][0]})")
                pages[pid] = (f.name, p)
                if not (1 <= len(p.get("title", "")) <= 120):
                    errors.append(f"{f.name}: '{pid}' title missing or longer than 120")
                if not (1 <= len(p.get("summary", "")) <= 300):
                    errors.append(f"{f.name}: '{pid}' summary missing or longer than 300")
                extra = set(p) - {"id", "title", "summary", "prerequisites", "from"}
                if extra:
                    errors.append(f"{f.name}: '{pid}' has unknown keys {sorted(extra)}")
    return pages


def content_ids():
    base = ROOT / "content"
    return {str(p.relative_to(base).with_suffix("")) for p in base.rglob("*.md") if p.name != "README.md"}


def main(args):
    pages = load_all()
    known = set(pages) | content_ids()
    only = {Path(a).name for a in args}
    graph = {}
    for pid, (fname, p) in pages.items():
        pre = p.get("prerequisites") or []
        graph[pid] = pre
        for q in pre:
            if q == pid:
                errors.append(f"{fname}: '{pid}' is its own prerequisite")
            elif q not in known:
                errors.append(f"{fname}: '{pid}' has unknown prerequisite '{q}'")

    color = defaultdict(int)

    def visit(n, stack):
        color[n] = 1
        stack.append(n)
        for m in graph.get(n, []):
            if color[m] == 1:
                errors.append("prerequisite cycle: " + " -> ".join(stack[stack.index(m):] + [m]))
            elif color[m] == 0 and m in graph:
                visit(m, stack)
        stack.pop()
        color[n] = 2

    sys.setrecursionlimit(10000)
    for n in graph:
        if color[n] == 0:
            visit(n, [])

    by_slug = defaultdict(list)
    for pid in pages:
        by_slug[pid.rsplit("/", 1)[1]].append(pid)
    for slug, ids in by_slug.items():
        if len({i.split("/")[0] for i in ids}) > 1:
            warnings.append(f"same slug '{slug}' in several areas: {', '.join(ids)}")

    if only:
        keep = lambda m: any(m.startswith(o + ":") or o in m for o in only)
        shown_e = [e for e in errors if keep(e)]
        shown_w = [w for w in warnings if any(pages[i][0] in only for i in re.findall(r"[a-z0-9/-]+/[a-z0-9-]+/[a-z0-9-]+", w) if i in pages)]
    else:
        shown_e, shown_w = errors, warnings
    for w in shown_w:
        print("warning:", w)
    for e in shown_e:
        print("error:", e)
    print(f"\n{len(pages)} pages in outline, {len(shown_e)} errors, {len(shown_w)} warnings")
    return 1 if shown_e else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

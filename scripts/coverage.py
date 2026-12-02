"""Check the coverage lists in outline/coverage/*.yml.

A coverage list maps every concept of an external topic list (PhySH, MSC2020)
to the pages that cover it, marks it out of scope with a reason, or leaves it
missing. See outline/coverage/README.md for the file format.

Usage: python scripts/coverage.py [--root DIR]
Exit 1 if any file has errors; with no coverage files, exit 0.
"""
import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from release_tasks import load_outline, written_ids  # noqa: E402

LISTS = ("physh", "msc2020")


@dataclass
class Report:
    list: str
    mapped: int = 0
    out_of_scope: int = 0
    missing: list[str] = field(default_factory=list)
    by_area: dict[str, tuple[int, int, int]] = field(default_factory=dict)  # concepts, pages mapped, pages written
    errors: list[str] = field(default_factory=list)


def check_file(path: Path, known_ids: set[str], written: set[str]) -> Report:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    lst = data.get("list")
    r = Report(list=str(lst))
    name = path.name
    if lst not in LISTS:
        r.errors.append(f"{name}: list must be one of {', '.join(LISTS)}, got '{lst}'")
    valid = known_ids | written
    seen: set[str] = set()
    area_concepts: dict[str, int] = {}
    area_pages: dict[str, set[str]] = {}
    for c in data.get("concepts") or []:
        key = str(c.get("key", ""))
        if not key:
            r.errors.append(f"{name}: a concept has no key")
        elif key in seen:
            r.errors.append(f"{name}: duplicate key '{key}'")
        seen.add(key)
        if lst == "msc2020" and "label" in c:
            r.errors.append(f"{name}: '{key}' has a label (MSC wording must not enter the repo)")
        has_pages, has_oos = "pages" in c, "out_of_scope" in c
        if has_pages and has_oos:
            r.errors.append(f"{name}: '{key}' has both pages and out_of_scope")
            continue
        if has_oos:
            if not str(c.get("out_of_scope") or "").strip():
                r.errors.append(f"{name}: '{key}' out_of_scope needs a reason")
            r.out_of_scope += 1
        elif has_pages:
            pages = c.get("pages") or []
            if not pages:
                r.errors.append(f"{name}: '{key}' has empty pages")
                continue
            r.mapped += 1
            for pid in pages:
                if pid not in valid:
                    r.errors.append(f"{name}: '{key}' maps to unknown page '{pid}'")
            for area in {pid.split("/")[0] for pid in pages}:
                area_concepts[area] = area_concepts.get(area, 0) + 1
            for pid in pages:
                area_pages.setdefault(pid.split("/")[0], set()).add(pid)
        else:
            r.missing.append(key)
    r.by_area = {a: (area_concepts[a], len(p), len(p & written)) for a, p in sorted(area_pages.items())}
    return r


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    root = ap.parse_args(argv).root
    files = sorted((root / "outline" / "coverage").glob("*.yml"))
    if not files:
        print("no coverage lists yet")
        return 0
    known = {p.id for p in load_outline(root)}
    written = written_ids(root)
    failed = False
    for f in files:
        r = check_file(f, known, written)
        total = r.mapped + r.out_of_scope + len(r.missing)
        print(f"{f.name}: {total} concepts, {r.mapped} mapped, {r.out_of_scope} out of scope, "
              f"{len(r.missing)} missing")
        for area, (n, mapped, done) in r.by_area.items():
            print(f"  {area}: {n} concepts, {mapped} pages mapped, {done} written")
        if r.missing:
            print("  missing: " + ", ".join(r.missing))
        for e in r.errors:
            print(f"ERROR {e}")
        failed |= bool(r.errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

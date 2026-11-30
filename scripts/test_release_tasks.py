import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_tasks as rt  # noqa: E402


def page(pid, title, pre=()):
    return {"id": pid, "title": title, "summary": f"About {title}.", "prerequisites": list(pre)}


def write_outline(root, area, area_title, sections):
    d = root / "outline"
    d.mkdir(exist_ok=True)
    (d / f"{area}.yml").write_text(
        yaml.safe_dump({"area": area, "title": area_title, "sections": sections}), encoding="utf-8")


def write_content(root, pid):
    f = root / "content" / f"{pid}.md"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("---\n---\n", encoding="utf-8")


def release(root, *areas):
    f = root / ".github" / "released-areas.yml"
    f.parent.mkdir(exist_ok=True)
    f.write_text(yaml.safe_dump(list(areas)), encoding="utf-8")


def issue(pid, open=True, reason=None, extra=""):
    return rt.TaskIssue(1, "t", rt.marker(pid) + "\n" + extra, open, ("outline-page",), reason)


def P(pid, area="a", pre=(), title=None):
    return rt.OutlinePage(pid, title or pid, "s", tuple(pre), area, area.upper(), "Sec")


def test_load_outline_keeps_order_and_titles(tmp_path):
    write_outline(tmp_path, "b", "Bee", [{"id": "b/s", "title": "Bs", "pages": [page("b/s/x", "X")]}])
    write_outline(tmp_path, "a", "Ay", [{"id": "a/s", "title": "As", "pages": [
        page("a/s/two", "Two"), page("a/s/one", "One", ["a/s/two"])]}])
    pages = rt.load_outline(tmp_path)
    assert [p.id for p in pages] == ["a/s/two", "a/s/one", "b/s/x"]
    assert pages[1].prerequisites == ("a/s/two",)
    assert (pages[0].area, pages[0].area_title, pages[0].section_title) == ("a", "Ay", "As")
    assert pages[2].summary == "About X."


def test_written_ids_ignores_readme(tmp_path):
    write_content(tmp_path, "a/s/one")
    (tmp_path / "content" / "README.md").write_text("x")
    (tmp_path / "content" / "a" / "README.md").write_text("x")
    assert rt.written_ids(tmp_path) == {"a/s/one"}


def test_released_areas_missing_file_is_empty(tmp_path):
    assert rt.released_areas(tmp_path) == set()
    release(tmp_path, "a", "b")
    assert rt.released_areas(tmp_path) == {"a", "b"}


def test_marker_round_trip():
    assert rt.parse_marker(rt.marker("a/s/p") + "\nbody") == "a/s/p"
    assert rt.parse_marker("no marker") is None


def test_ready_requires_released_area():
    pages = [P("a/s/x")]
    assert rt.ready_pages(pages, set(), set(), []) == []
    assert rt.ready_pages(pages, set(), {"a"}, []) == pages


def test_ready_requires_all_prerequisites_written():
    pages = [P("a/s/x", pre=["a/s/p", "a/s/q"])]
    assert rt.ready_pages(pages, {"a/s/p"}, {"a"}, []) == []
    assert rt.ready_pages(pages, {"a/s/p", "a/s/q"}, {"a"}, []) == pages


def test_ready_skips_written_page():
    assert rt.ready_pages([P("a/s/x")], {"a/s/x"}, {"a"}, []) == []


def test_ready_skips_page_with_open_issue():
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [issue("a/s/x")]) == []


def test_ready_skips_page_with_closed_completed_issue():
    closed = issue("a/s/x", open=False, reason="completed")
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [closed]) == []


def test_ready_allows_page_whose_issue_was_withdrawn():
    withdrawn = issue("a/s/x", open=False, reason="not_planned", extra="<!-- naturae-outline-withdrawn -->")
    assert rt.is_withdrawn(withdrawn)
    assert not rt.is_withdrawn(issue("a/s/x"))
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [withdrawn]) == [P("a/s/x")]


def test_ready_round_robin_across_areas():
    pages = [P("a/s/a1"), P("a/s/a2"), P("a/s/a3"), P("b/s/b1", area="b")]
    got = rt.ready_pages(pages, set(), {"a", "b"}, [])
    assert [p.id for p in got] == ["a/s/a1", "b/s/b1", "a/s/a2", "a/s/a3"]


def test_render_issue_title_marker_and_sections():
    pre = P("a/s/pre", title="Wave functions")
    me = P("a/s/born", pre=["a/s/pre"], title="Born approximation")
    nxt = P("a/s/next", pre=["a/s/born"], title="Partial waves")
    pages = [pre, me, nxt]
    by_id = {p.id: p for p in pages}
    title, body = rt.render_issue(me, by_id, rt.dependents(pages))
    assert title == "[task] Write: Born approximation"
    assert body.startswith("<!-- naturae-outline id=a/s/born -->\n")
    for heading in ("### Kind", "### Pages involved", "### Instructions", "### Done when"):
        assert heading in body
    assert "content/a/s/born.md" in body
    assert "Wave functions" in body and "https://naturae.wiki/a/s/pre" in body
    assert "Partial waves" in body
    assert "do not re-explain them" in body
    assert rt.parse_marker(body) == "a/s/born"


def test_render_issue_without_prerequisites_or_dependents():
    me = P("a/s/x", title="X")
    _, body = rt.render_issue(me, {"a/s/x": me}, rt.dependents([me]))
    assert "Prerequisites: none" in body

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage as cov  # noqa: E402

KNOWN = {"mechanics/newton/laws", "mechanics/newton/energy", "optics/rays/lenses"}
WRITTEN = {"mechanics/newton/laws"}


def write(tmp_path, data, name="physh.yml"):
    f = tmp_path / name
    f.write_text(yaml.safe_dump(data), encoding="utf-8")
    return f


def doc(concepts, lst="physh"):
    return {"list": lst, "scope": "test scope", "concepts": concepts}


def test_counts_mapped_out_and_missing(tmp_path):
    f = write(tmp_path, doc([
        {"key": "A", "label": "a", "pages": ["mechanics/newton/laws"]},
        {"key": "B", "out_of_scope": "History is outside the wiki's scope."},
        {"key": "C", "label": "c"},
    ]))
    r = cov.check_file(f, KNOWN, WRITTEN)
    assert (r.list, r.mapped, r.out_of_scope, r.missing) == ("physh", 1, 1, ["C"])
    assert r.errors == []


def test_unknown_page_id_is_an_error(tmp_path):
    f = write(tmp_path, doc([{"key": "A", "label": "a", "pages": ["mechanics/newton/nope"]}]))
    r = cov.check_file(f, KNOWN, WRITTEN)
    assert any("mechanics/newton/nope" in e for e in r.errors)


def test_page_written_but_not_in_outline_is_accepted(tmp_path):
    f = write(tmp_path, doc([{"key": "A", "label": "a", "pages": ["extra/sec/page"]}]))
    r = cov.check_file(f, KNOWN, WRITTEN | {"extra/sec/page"})
    assert r.errors == []


def test_msc_label_is_an_error(tmp_path):
    f = write(tmp_path, doc([{"key": "35J", "label": "x", "pages": ["mechanics/newton/laws"]}], "msc2020"),
              "msc2020.yml")
    r = cov.check_file(f, KNOWN, WRITTEN)
    assert any("label" in e for e in r.errors)


def test_both_pages_and_out_of_scope_is_an_error(tmp_path):
    f = write(tmp_path, doc([{"key": "A", "label": "a", "pages": ["mechanics/newton/laws"],
                              "out_of_scope": "why"}]))
    assert any("both" in e for e in cov.check_file(f, KNOWN, WRITTEN).errors)


def test_empty_pages_duplicate_key_and_bad_list_are_errors(tmp_path):
    f = write(tmp_path, doc([{"key": "A", "pages": []}, {"key": "A", "out_of_scope": "x"}], "other"))
    errors = cov.check_file(f, KNOWN, WRITTEN).errors
    assert any("empty" in e for e in errors)
    assert any("duplicate" in e for e in errors)
    assert any("list" in e for e in errors)


def test_by_area_counts_written_pages(tmp_path):
    f = write(tmp_path, doc([
        {"key": "A", "label": "a", "pages": ["mechanics/newton/laws", "mechanics/newton/energy"]},
        {"key": "B", "label": "b", "pages": ["mechanics/newton/laws", "optics/rays/lenses"]},
    ]))
    r = cov.check_file(f, KNOWN, WRITTEN)
    assert r.by_area == {"mechanics": (2, 2, 1), "optics": (1, 1, 0)}


def test_no_files_is_fine(tmp_path, capsys):
    assert cov.main(["--root", str(tmp_path)]) == 0
    assert "no coverage lists yet" in capsys.readouterr().out


def test_empty_out_of_scope_is_an_error(tmp_path):
    for value in ("", None):
        f = write(tmp_path, doc([{"key": "A", "out_of_scope": value}]))
        r = cov.check_file(f, KNOWN, WRITTEN)
        assert any("out_of_scope needs a reason" in e for e in r.errors)

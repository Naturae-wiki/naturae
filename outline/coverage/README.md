# Coverage lists

A coverage list maps every concept of an external topic list to the wiki pages
that cover it. `python scripts/coverage.py` checks the lists and reports what is
mapped, out of scope, or still missing. Only `physh.yml` and `msc2020.yml` are
accepted. This folder is not an outline: `check_outline.py` and the website read
only the top-level `outline/*.yml`.

```yaml
list: physh            # or msc2020
scope: >-
  Which depth and which parts are in scope, and why the rest is not.
concepts:
  - key: "<PhySH concept id or MSC code such as 35J>"
    label: "…"          # PhySH only; forbidden in msc2020.yml
    pages: [area/section/slug, …]
  - key: 01A
    out_of_scope: History is outside the wiki's scope.
  - key: 35R            # neither: missing
```

A concept is one of three things: mapped (`pages`, a non-empty list), out of
scope (`out_of_scope`, with the reason), or missing (neither). Never both.
Every page id must be in the outline or already written in `content/`.

## Errors

Duplicate `key`; both `pages` and `out_of_scope`; empty `pages`; a page id that
is neither in the outline nor in `content/`; any `label` in `msc2020.yml`;
`list` other than `physh` or `msc2020`.

## MSC2020 licence rule

MSC2020 is published under CC BY-NC-SA, which this repository cannot take. No
MSC wording (titles, descriptions, section names) may enter the repo. Use the
code alone as `key`, and write `scope` and `out_of_scope` reasons in our own
words. That is why `label` is an error in `msc2020.yml`.

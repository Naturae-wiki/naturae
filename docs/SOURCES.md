# Open sources used to check Naturae pages

Pages are written in our own words. An open source is listed in a page's `references` only when the page was actually checked against it (definitions, equations, numbers), with a `note` naming the section. Allowed licences: public domain, CC0, CC BY, CC BY-SA (see `schema/frontmatter.schema.json`).

## Sources in use

| Source | Licence | Machine-readable form | Covers |
|---|---|---|---|
| B. Crowell, *Light and Matter* and *Simple Nature* | CC BY-SA 3.0 | LaTeX sources on GitHub (`horvatha/lm`, mirror `npettiaux/lightandmatter`) | introductory mechanics, waves, thermodynamics, E&M, optics, modern physics |
| OpenStax, *Physics* (Urone, Hinrichs, 2020) | CC BY 4.0 | CNXML on GitHub (`openstax/osbooks-physics`) | introductory physics, algebra-based |
| Wikipedia / Wikibooks | CC BY-SA 4.0 | wikitext dumps | everything; check each article |

## Not usable

Free to read does not mean free to reuse. Do not list or ingest:

- OpenStax *University Physics* and *College Physics* (now CC BY-NC-SA; *University Physics* also forbids use in LLM training or ingestion without permission);
- LibreTexts pages marked NC, MIT OpenCourseWare (CC BY-NC-SA), Likharev (CC BY-NC-SA);
- Tong's Cambridge notes ("no alterations, no monetary profit"), the Feynman Lectures (read online only), Motion Mountain (NC-ND);
- arXiv papers with the default arXiv licence (only CC BY, CC BY-SA or CC0 papers are reusable).

## Workflow for agents

1. Find the matching sections of the sources above (search the LaTeX/CNXML by keyword).
2. Read them, then write the page in original words, following `conventions.md`.
3. Add each source actually consulted to `references` with the section in `note`.
4. If no open source covers the page, leave `references` empty rather than citing a generic text.
5. Figures: a script in `figures/<same path as the page>/`, using `figures/naturae.py`, committed with its SVG.

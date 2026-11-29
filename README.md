# Naturae

**Physics, one concept at a time.** Open, reviewed content powering [naturae.wiki](https://naturae.wiki).

Each page explains a single concept, declares its prerequisites and shows its review status. First drafts may be written by AI agents, but no page is marked `reviewed` until a person has read it.

## Structure

```
content/          the pages: one Markdown file per concept (id = path)
figures/          scripts that generate the figures (SVG)
schema/           JSON schema of the frontmatter
scripts/          validation (validate.py), indexing for the RAG API (embed.py)
katex-macros.json LaTeX macros shared by validation and the site
redirects.yml     old id → new id for pages that moved (the site answers with a 301)
conventions.md    notation, units, writing rules
.github/          CODEOWNERS, reviewers, templates, workflows, ruleset
docs/             GitHub and AWS setup for maintainers
```

The site's code lives in a separate, private repository: it reads this repo, builds the pages and publishes them.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: report mistakes with an issue, or fix them with "Edit on GitHub" from the page on the site. Every change goes through a pull request and a human review.

```bash
pip install -r requirements.txt && npm ci
python scripts/validate.py
```

## RAG API

Pages are indexed by section and served through an API for RAG systems, with a `status=reviewed` filter to use reviewed content only. *(Coming soon.)*

## Licenses

- **Content** (`content/`, `figures/`, `conventions.md`): [CC BY-SA 4.0](LICENSE-CONTENT). Reuse it with credit to Naturae, and share alike.
- **Code** (`scripts/`, `schema/`, workflows): [MIT](LICENSE).

Naturae is a non-profit project.

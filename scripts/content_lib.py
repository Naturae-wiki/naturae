"""Funzioni condivise per leggere le pagine di Naturae (usate da validate.py ed embed.py)."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SKIP_NAMES = {"README.md"}


class _NoDatesLoader(yaml.SafeLoader):
    """SafeLoader che lascia le date come stringhe (2026-12-01 resta "2026-12-01")."""


_NoDatesLoader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}

_FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.S)


def parse_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    """Restituisce (frontmatter, corpo, errore)."""
    m = _FM_RE.match(text)
    if not m:
        return None, text, "frontmatter mancante: il file deve iniziare con '---'"
    try:
        data = yaml.load(m.group(1), Loader=_NoDatesLoader)
    except yaml.YAMLError as exc:
        return None, m.group(2), f"YAML non valido nel frontmatter: {exc}"
    if not isinstance(data, dict):
        return None, m.group(2), "il frontmatter deve essere una mappa chiave: valore"
    return data, m.group(2), None


@dataclass
class Page:
    path: Path
    expected_id: str
    meta: dict | None
    body: str
    error: str | None = None

    @property
    def id(self) -> str:
        return (self.meta or {}).get("id", self.expected_id)


def page_id_for(path: Path) -> str:
    return path.relative_to(CONTENT).with_suffix("").as_posix()


def iter_page_paths() -> list[Path]:
    return sorted(p for p in CONTENT.rglob("*.md") if p.name not in SKIP_NAMES)


def load_page(path: Path) -> Page:
    text = path.read_text(encoding="utf-8")
    meta, body, err = parse_frontmatter(text)
    return Page(path=path, expected_id=page_id_for(path), meta=meta, body=body, error=err)


def load_pages() -> list[Page]:
    return [load_page(p) for p in iter_page_paths()]


# --- Markdown: parti da ignorare (codice) ------------------------------------

_FENCE_RE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.S | re.M)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def strip_code(md: str) -> str:
    """Sostituisce blocchi e inline code con spazi (preserva i numeri di riga)."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    md = _FENCE_RE.sub(blank, md)
    return _INLINE_CODE_RE.sub(blank, md)


# --- Formule -----------------------------------------------------------------

_DISPLAY_RE = re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", re.S)
_INLINE_RE = re.compile(r"(?<![\\$])\$(?!\s)([^$\n]+?)(?<![\s\\])\$(?!\d)")


def extract_math(md: str) -> list[tuple[str, bool, int]]:
    """Restituisce (formula, display, riga) per ogni formula $...$ o $$...$$."""
    md = strip_code(md)
    out: list[tuple[str, bool, int]] = []

    def line_of(pos: int) -> int:
        return md.count("\n", 0, pos) + 1

    for m in _DISPLAY_RE.finditer(md):
        out.append((m.group(1).strip(), True, line_of(m.start())))
    rest = _DISPLAY_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), md)
    for m in _INLINE_RE.finditer(rest):
        out.append((m.group(1), False, line_of(m.start())))
    return out


# --- Link --------------------------------------------------------------------

_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def extract_links(md: str) -> list[tuple[str, int]]:
    md = strip_code(md)
    return [(m.group(1), md.count("\n", 0, m.start()) + 1) for m in _LINK_RE.finditer(md)]


# --- Chunking per RAG --------------------------------------------------------


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "sezione"


@dataclass
class Chunk:
    key: str
    page_id: str
    heading: str
    text: str
    meta: dict = field(default_factory=dict)


def chunk_page(page: Page) -> list[Chunk]:
    """Un chunk per sezione H2 (più l'introduzione). Chiave stabile: <id>#<slug-sezione>."""
    meta = page.meta or {}
    title = meta.get("title", page.id)
    sections: list[tuple[str, list[str]]] = [("", [])]
    in_fence = False
    for line in page.body.splitlines():
        if line.startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            sections.append((line[3:].strip(), []))
        else:
            sections[-1][1].append(line)

    chunks: list[Chunk] = []
    seen: dict[str, int] = {}
    for heading, lines in sections:
        body = "\n".join(lines).strip()
        if not body:
            continue
        slug = slugify(heading) if heading else "intro"
        seen[slug] = seen.get(slug, 0) + 1
        if seen[slug] > 1:
            slug = f"{slug}-{seen[slug]}"
        header = f"# {title}" + (f"\n## {heading}" if heading else "")
        chunks.append(Chunk(key=f"{page.id}#{slug}", page_id=page.id, heading=heading or title,
                            text=f"{header}\n\n{body}", meta=meta))
    return chunks

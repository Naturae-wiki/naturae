#!/usr/bin/env python3
"""Validatore dei contenuti di Naturae.

Controlli sempre attivi:
  1. frontmatter presente e conforme a schema/frontmatter.schema.json
  2. `id` uguale al percorso del file dentro content/
  3. prerequisiti esistenti, nessun auto-riferimento, nessun ciclo
  4. link relativi verso file esistenti
  5. ogni formula compila con KaTeX (salta con --no-katex o se Node manca)

Controlli di PR (attivi quando è impostata BASE_SHA, come fa il workflow):
  6. le PR degli agenti (branch ai/* o autore *[bot]) devono avere la label ai-generated
  7. `reviews` è append-only
  8. solo un revisore umano (elencato in .github/reviewers.yml sul branch base) può
     aggiungere voci a `reviews`, e solo a proprio nome
  9. una pagina toccata da una PR può restare/diventare `reviewed` solo se la stessa
     PR aggiunge una revisione dell'autore; altrimenti va riportata a `in-review`
 10. le pagine nuove create da un agente devono essere `ai-draft` con `generated_by`

Uso locale:  python scripts/validate.py [--no-katex]
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_lib import (  # noqa: E402
    CONTENT,
    ROOT,
    SKIP_NAMES,
    Page,
    extract_links,
    extract_math,
    load_pages,
    parse_frontmatter,
)

AI_LABEL = "ai-generated"
errors: list[tuple[str, int | None, str]] = []
warnings: list[tuple[str, int | None, str]] = []


def rel(path: Path | str) -> str:
    p = Path(path)
    return p.relative_to(ROOT).as_posix() if p.is_absolute() else p.as_posix()


def err(path, msg: str, line: int | None = None) -> None:
    errors.append((rel(path), line, msg))


def warn(path, msg: str, line: int | None = None) -> None:
    warnings.append((rel(path), line, msg))


# --- 1-2. schema e id --------------------------------------------------------


def check_schema(pages: list[Page]) -> None:
    schema = json.loads((ROOT / "schema" / "frontmatter.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    for page in pages:
        if page.error:
            err(page.path, page.error, 1)
            continue
        for e in sorted(validator.iter_errors(page.meta), key=lambda e: list(e.path)):
            where = ".".join(str(p) for p in e.path) or "frontmatter"
            err(page.path, f"{where}: {e.message}", 1)
        if page.meta.get("id") != page.expected_id:
            err(page.path, f"id '{page.meta.get('id')}' diverso dal percorso: atteso '{page.expected_id}'", 1)


# --- 3. grafo dei prerequisiti -----------------------------------------------


def check_graph(pages: list[Page]) -> None:
    by_id = {p.expected_id: p for p in pages if p.meta}
    graph: dict[str, list[str]] = {}
    for pid, page in by_id.items():
        prereqs = page.meta.get("prerequisites") or []
        if not isinstance(prereqs, list):
            continue
        graph[pid] = []
        for pre in prereqs:
            if pre == pid:
                err(page.path, "la pagina è prerequisito di se stessa", 1)
            elif pre not in by_id:
                err(page.path, f"prerequisito inesistente: '{pre}'", 1)
            else:
                graph[pid].append(pre)

    WHITE, GREY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}
    stack: list[str] = []

    def visit(n: str) -> None:
        color[n] = GREY
        stack.append(n)
        for m in graph.get(n, []):
            if color.get(m) == GREY:
                cycle = stack[stack.index(m):] + [m]
                err(by_id[n].path, "ciclo nei prerequisiti: " + " → ".join(cycle), 1)
            elif color.get(m) == WHITE:
                visit(m)
        stack.pop()
        color[n] = BLACK

    for n in graph:
        if color[n] == WHITE:
            visit(n)


# --- 4. link -----------------------------------------------------------------


def check_links(pages: list[Page]) -> None:
    for page in pages:
        if page.error:
            continue
        offset = page.path.read_text(encoding="utf-8").count("\n") - page.body.count("\n")
        for target, line in extract_links(page.body):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            if path_part.startswith("/"):
                resolved = ROOT / path_part.lstrip("/")
            else:
                resolved = (page.path.parent / path_part).resolve()
            if not resolved.exists():
                err(page.path, f"link rotto: {target}", line + offset)


# --- 5. KaTeX ----------------------------------------------------------------


def check_katex(pages: list[Page]) -> None:
    node = shutil.which("node")
    if not node or not (ROOT / "node_modules" / "katex").exists():
        msg = "controllo KaTeX saltato: servono Node e `npm ci`"
        if os.environ.get("CI"):
            err("scripts/validate.py", msg)
        else:
            warn("scripts/validate.py", msg)
        return
    items = []
    for page in pages:
        if page.error:
            continue
        offset = page.path.read_text(encoding="utf-8").count("\n") - page.body.count("\n")
        for expr, display, line in extract_math(page.body):
            items.append({"file": rel(page.path), "line": line + offset, "expr": expr, "display": display})
    if not items:
        return
    res = subprocess.run(
        [node, str(ROOT / "scripts" / "katex-check.mjs")],
        input=json.dumps(items), capture_output=True, text=True, cwd=ROOT,
    )
    if res.returncode != 0:
        err("scripts/katex-check.mjs", f"errore nell'esecuzione: {res.stderr.strip()}")
        return
    for e in json.loads(res.stdout or "[]"):
        err(e["file"], e["message"], e["line"])


# --- 6-10. regole di PR ------------------------------------------------------


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def file_at(rev: str, path: str) -> str | None:
    try:
        return git("show", f"{rev}:{path}")
    except subprocess.CalledProcessError:
        return None


def check_pr(base: str) -> None:
    author = os.environ.get("PR_AUTHOR", "")
    head_ref = os.environ.get("PR_HEAD_REF", "")
    labels = set(json.loads(os.environ.get("PR_LABELS") or "[]"))

    reviewers_src = file_at(base, ".github/reviewers.yml") or ""
    reviewers = set((yaml.safe_load(reviewers_src) or {}).get("reviewers") or [])

    agent_pr = author.endswith("[bot]") or head_ref.startswith("ai/")
    if agent_pr and AI_LABEL not in labels:
        err(".github", f"PR di un agente (autore '{author}', branch '{head_ref}') senza la label '{AI_LABEL}'")
    is_ai = agent_pr or AI_LABEL in labels
    is_reviewer = author in reviewers and not is_ai

    # Confronta il base con l'albero di lavoro: in CI è il merge della PR, in locale
    # include anche le modifiche non ancora committate.
    diff = git("diff", "--name-status", "-M", base, "--", "content/").splitlines()
    diff += [f"A\t{p}" for p in git("ls-files", "--others", "--exclude-standard", "content/").splitlines()]
    for row in diff:
        parts = row.split("\t")
        code, paths = parts[0], parts[1:]
        new_path = paths[-1]
        old_path = paths[0]
        if not new_path.endswith(".md") or Path(new_path).name in SKIP_NAMES:
            continue
        if code.startswith("D"):
            old_meta, _, _ = parse_frontmatter(file_at(base, old_path) or "")
            if old_meta and old_meta.get("status") == "reviewed":
                warn(old_path, "elimina una pagina revisionata: serve l'ok esplicito di un revisore")
            continue

        new_meta, _, e = parse_frontmatter((ROOT / new_path).read_text(encoding="utf-8"))
        if e or not new_meta:
            continue  # già segnalato dal controllo di schema
        old_src = None if code.startswith("A") else file_at(base, old_path)
        old_meta = parse_frontmatter(old_src)[0] if old_src else None

        old_reviews = (old_meta or {}).get("reviews") or []
        new_reviews = new_meta.get("reviews") or []
        if new_reviews[: len(old_reviews)] != old_reviews:
            err(new_path, "le revisioni esistenti in `reviews` non si modificano né si cancellano (append-only)", 1)
            continue
        added = new_reviews[len(old_reviews):]

        if added:
            if not is_reviewer:
                who = "una PR di un agente" if is_ai else f"'{author}', che non è in .github/reviewers.yml"
                err(new_path, f"nuove voci in `reviews` aggiunte da {who}", 1)
            elif any(r.get("by") != author for r in added):
                err(new_path, f"le nuove revisioni devono essere a nome dell'autore della PR ('{author}')", 1)

        if new_meta.get("status") == "reviewed":
            if not (is_reviewer and added and all(r.get("by") == author for r in added)):
                prev = (old_meta or {}).get("status")
                if prev == "reviewed":
                    err(new_path, "pagina revisionata modificata senza nuova revisione: imposta `status: in-review`", 1)
                else:
                    err(new_path, "solo un revisore può portare una pagina a `reviewed`, aggiungendo la propria voce in `reviews`", 1)

        if is_ai and code.startswith("A"):
            if new_meta.get("status") != "ai-draft" or not new_meta.get("generated_by"):
                err(new_path, "le pagine nuove scritte da un agente devono avere `status: ai-draft` e `generated_by`", 1)


# --- main --------------------------------------------------------------------


def report() -> int:
    gh = bool(os.environ.get("GITHUB_ACTIONS"))
    for kind, items in (("warning", warnings), ("error", errors)):
        for file, line, msg in items:
            if gh:
                loc = f"file={file}" + (f",line={line}" if line else "")
                print(f"::{kind} {loc}::{msg}")
            else:
                print(f"{kind.upper():7} {file}{f':{line}' if line else ''}  {msg}")
    print(f"\n{len(errors)} errori, {len(warnings)} avvisi")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-katex", action="store_true", help="salta la compilazione delle formule")
    args = ap.parse_args()

    if not CONTENT.exists():
        print("cartella content/ assente")
        return 1
    pages = load_pages()
    check_schema(pages)
    check_graph(pages)
    check_links(pages)
    if not args.no_katex:
        check_katex(pages)
    base = os.environ.get("BASE_SHA")
    if base:
        check_pr(base)
    print(f"{len(pages)} pagine controllate")
    return report()


if __name__ == "__main__":
    sys.exit(main())

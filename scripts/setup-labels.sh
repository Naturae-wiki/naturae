#!/usr/bin/env bash
# Crea (o aggiorna) le label del repo. Richiede la GitHub CLI autenticata: gh auth login
set -euo pipefail
REPO="${1:-Naturae-wiki/naturae}"

label() { gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force; }

label "ai-generated"     "8250df" "Contenuto scritto da un agente AI: va revisionato"
label "needs-review"     "fbca04" "In attesa di revisione umana"
label "errata"           "d73a4a" "Errore di fisica, formula o refuso"
label "nuova-pagina"     "0e8a16" "Proposta o stesura di una pagina nuova"
label "notazione"        "1d76db" "Riguarda conventions.md o la notazione"
label "figure"           "c5def5" "Figure e script in figures/"
label "infrastruttura"   "5319e7" "Schema, script, workflow"
label "good first issue" "7057ff" "Adatta a chi contribuisce per la prima volta"

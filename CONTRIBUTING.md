# Contribuire a Naturae

Grazie per voler migliorare Naturae. Chiunque può proporre modifiche: nessuna modifica entra nel sito senza la revisione di una persona del team dei revisori.

## Modi per contribuire

1. **Segnalare un errore**, senza usare git: apri una issue con il modulo [Segnala un errore](https://github.com/Naturae-wiki/naturae/issues/new/choose).
2. **Correggere direttamente**: su ogni pagina del sito c'è "Modifica su GitHub". GitHub crea una copia (fork) e ti guida fino alla pull request, tutto dal browser.
3. **Scrivere una pagina nuova**: proponila prima con il modulo [Proponi una pagina](https://github.com/Naturae-wiki/naturae/issues/new/choose), così evitiamo doppioni.
4. **Revisionare le bozze**: le pagine `ai-draft` e `in-review` hanno bisogno di occhi esperti. Se vuoi entrare nel team dei revisori, scrivilo in Discussions.

Per domande e idee usa [Discussions](https://github.com/Naturae-wiki/naturae/discussions).

## Com'è fatta una pagina

Ogni concetto è un file Markdown in `content/`, con un frontmatter in testa:

```yaml
---
id: meccanica/cinematica/velocita          # = percorso del file, senza .md
title: Velocità
summary: Una o due frasi.
prerequisites: [meccanica/cinematica/posizione-e-spostamento]
tags: [cinematica]
status: ai-draft                           # ai-draft | in-review | reviewed
generated_by: claude-opus-5-5              # solo se scritta da un'AI
reviews: []                                # registro delle revisioni umane
---
```

Segui [conventions.md](conventions.md) per notazione, unità e formule.

## Gli stati di una pagina

| Stato | Significato | Chi lo imposta |
|---|---|---|
| `ai-draft` | Scritta da un agente AI, non ancora letta da una persona | l'agente |
| `in-review` | Scritta o modificata da una persona, oppure bozza in revisione | chiunque |
| `reviewed` | Controllata da un revisore umano | solo un revisore |

Sul sito le pagine non `reviewed` mostrano un avviso, e l'API RAG permette di filtrarle (`?status=reviewed`).

Regole controllate in automatico dalla CI:

- Se modifichi una pagina `reviewed` e **non** sei un revisore, devi riportarla a `status: in-review`. Anche una correzione giusta va riletta.
- `reviews` è un registro: le voci esistenti non si cambiano né si cancellano.
- Un revisore approva una pagina aggiungendo **la propria** voce e impostando `reviewed`:
  ```yaml
  status: reviewed
  reviews:
    - by: tuo-username
      date: 2026-12-01
      note: controllate dimostrazione e casi limite
  ```
- I revisori sono elencati in [.github/reviewers.yml](.github/reviewers.yml).

## Contenuti scritti da AI

Naturae usa agenti AI per scrivere le prime bozze, con regole precise:

- lavorano solo tramite pull request, su branch `ai/*`, con la label `ai-generated`;
- le loro pagine nascono come `ai-draft` con `generated_by`;
- **non possono mai** segnare una pagina come `reviewed` né aggiungere voci a `reviews`;
- una bozza diventa `reviewed` solo con una PR separata di un revisore, dopo la lettura.

## Controllare in locale

```bash
pip install -r requirements.txt
npm ci
python scripts/validate.py
```

Controlla schema del frontmatter, `id`, prerequisiti (esistenza e cicli), link e compilazione delle formule.

## Il percorso di una pull request

1. Apri la PR. Il template ti chiede una breve checklist.
2. Al primo contributo un maintainer approva l'avvio dei controlli automatici: è una protezione di GitHub per i repo pubblici.
3. Parte `validate`. Se qualcosa è rosso, il messaggio indica file e riga.
4. Un revisore legge, commenta e approva. Se aggiungi commit dopo l'approvazione, serve una nuova approvazione.
5. Merge (squash): il sito si aggiorna da solo in pochi minuti.

## Licenza dei contributi

Aprendo una pull request accetti che il tuo contributo sia rilasciato con le licenze del progetto: **CC BY-SA 4.0** per i contenuti (`content/`, `figures/`, `conventions.md`) e **MIT** per il codice (`scripts/`, `schema/`, workflow). Contribuisci solo testo e figure di cui hai i diritti: niente copie da libri o siti.

## Comportamento

Vedi il [codice di condotta](CODE_OF_CONDUCT.md).

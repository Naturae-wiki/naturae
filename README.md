# Naturae

**La fisica, un concetto alla volta.** Contenuti aperti e revisionati che alimentano [naturae.wiki](https://naturae.wiki).

Ogni pagina spiega un solo concetto, dichiara i suoi prerequisiti e ha uno stato di revisione visibile. Le prime bozze possono essere scritte da agenti AI, ma nessuna pagina è segnata come `reviewed` senza la lettura di una persona.

## Struttura

```
content/          le pagine: un file Markdown per concetto (id = percorso)
figures/          script che generano le figure (SVG)
schema/           schema JSON del frontmatter
scripts/          validazione (validate.py), indicizzazione per l'API RAG (embed.py)
katex-macros.json macro LaTeX condivise tra validazione e sito
conventions.md    notazione, unità, regole di scrittura
.github/          CODEOWNERS, revisori, template, workflow, ruleset
docs/             configurazione di GitHub e AWS per i maintainer
```

Il codice del sito è in un repository separato e privato: legge questo repo, genera le pagine e le pubblica.

## Contribuire

Leggi [CONTRIBUTING.md](CONTRIBUTING.md). In breve: segnala errori con una issue, oppure correggi con "Modifica su GitHub" dalla pagina del sito. Ogni modifica passa da una pull request e dalla revisione di una persona.

```bash
pip install -r requirements.txt && npm ci
python scripts/validate.py
```

## API per RAG

Le pagine sono indicizzate per sezione e offerte tramite un'API per sistemi RAG, con il filtro `status=reviewed` per usare solo contenuti revisionati. *(In arrivo.)*

## Licenze

- **Contenuti** (`content/`, `figures/`, `conventions.md`): [CC BY-SA 4.0](LICENSE-CONTENT). Puoi riusarli citando Naturae e condividendo allo stesso modo.
- **Codice** (`scripts/`, `schema/`, workflow): [MIT](LICENSE).

Naturae è un progetto senza scopo di lucro.

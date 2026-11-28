# Convenzioni di Naturae

Regole di scrittura e notazione valide per tutte le pagine. Se una pagina ha bisogno di qualcosa che qui non c'è, apri una issue con la label `notazione` prima di inventare un simbolo nuovo.

## Pagine

- **Una pagina = un concetto.** Se una pagina supera le 4–5 sezioni, probabilmente sono due concetti.
- **`id` = percorso** del file dentro `content/`, senza `.md`, in minuscolo con trattini: `meccanica/cinematica/velocita`. Non si cambia dopo la pubblicazione: altri link, il grafo e l'API RAG dipendono da esso.
- **Prerequisiti minimi:** solo le pagine *davvero* necessarie per capire questa, non tutto ciò che è collegato.
- Sezioni con titoli `##`. Ogni sezione deve reggersi da sola: diventa un chunk per l'API RAG.
- Link interni con percorsi relativi al file `.md`, ad esempio `[velocità](velocita.md)`, così funzionano anche su GitHub.
- Lingua: italiano. Termini inglesi solo quando sono standard (es. *spin*), in corsivo alla prima occorrenza.

## Formule (KaTeX)

- Inline `$...$`, display `$$...$$` su righe proprie.
- Il simbolo del dollaro letterale si scrive `\$`.
- Macro disponibili (definite in `katex-macros.json`, condivise da validazione e sito):

| Macro | Risultato | Uso |
|---|---|---|
| `\dd` | $\mathrm{d}$ | differenziale: `\frac{\dd x}{\dd t}` |
| `\uI`, `\uJ`, `\uK` | $\hat\imath, \hat\jmath, \hat k$ | versori degli assi cartesiani |
| `\vers{u}` | $\hat u$ | versore generico |
| `\unit{m/s}` | $\,\mathrm{m/s}$ | unità di misura dopo un numero |

## Notazione

- Vettori: `\vec r`, modulo `|\vec r|` o `r` quando non è ambiguo.
- Derivate temporali: `\dot x`, `\ddot x` oppure `\frac{\dd x}{\dd t}`.
- Variazioni finite: `\Delta`.
- Grandezze: $t$ tempo, $\vec r$ posizione, $\vec v$ velocità, $\vec a$ accelerazione, $m$ massa, $\vec F$ forza, $\vec p$ quantità di moto, $E$ energia, $T$ temperatura assoluta.
- Dimensioni tra parentesi quadre: $[L]$, $[M]$, $[T]$, $[\Theta]$.

## Unità

- Sistema Internazionale. Unità in tondo (`\mathrm{}` o `\unit{}`), separate dal numero da uno spazio sottile.
- Separatore decimale: **virgola**, scritta `{,}` in KaTeX per evitare lo spazio dopo: `9{,}81\unit{m/s^2}`.

## Rigore e verifiche

- Ogni risultato importante deve avere un **controllo dimensionale** e, quando possibile, un **caso limite** (es. $\theta \to 0$, $m \to \infty$).
- Nelle dimostrazioni nessun passaggio "si vede facilmente": se un passaggio non è ovvio, va scritto.
- Esempi numerici con unità esplicite e numeri verificabili.

## Figure

- Generate da codice in `figures/` (vedi `figures/README.md`), mai disegnate a mano o scaricate dal web.
- SVG leggeri, testo in KaTeX o nel font del sito, nessun colore come unica fonte di informazione.

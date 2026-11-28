# Figure

Ogni figura è generata da codice, così chiunque può correggerla con una PR.

- Lo script sta nella stessa sottocartella della pagina che lo usa, ad esempio `figures/meccanica/cinematica/traiettoria-spostamento.py`.
- Produce un SVG con lo stesso nome accanto a sé (`traiettoria-spostamento.svg`). Lo SVG va committato insieme allo script.
- Python + matplotlib per grafici e diagrammi statici, oppure SVG scritto a mano se è più semplice.
- Le figure interattive o animate non stanno qui: sono componenti leggeri del sito.
- Niente immagini prese dal web: devono essere originali, sotto CC BY-SA 4.0 come il resto dei contenuti.

In una pagina la figura si richiama con un percorso relativo:

```markdown
![Traiettoria e spostamento](../../../figures/meccanica/cinematica/traiettoria-spostamento.svg)
```

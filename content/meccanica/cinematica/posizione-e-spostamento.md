---
id: meccanica/cinematica/posizione-e-spostamento
title: Posizione e spostamento
summary: Come si descrive dove si trova un punto materiale e di quanto si sposta, distinguendo lo spostamento dalla distanza percorsa.
prerequisites: []
tags: [cinematica, vettori]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Per descrivere il moto di un **punto materiale** serve prima un **sistema di riferimento**: un'origine $O$, tre assi cartesiani ortogonali e un orologio.

## Vettore posizione

La posizione del punto all'istante $t$ è il vettore che va dall'origine al punto:

$$
\vec r(t) = x(t)\,\uI + y(t)\,\uJ + z(t)\,\uK
$$

dove $x(t)$, $y(t)$, $z(t)$ sono le coordinate e $\uI$, $\uJ$, $\uK$ i versori degli assi. Al variare di $t$, la punta di $\vec r$ descrive una curva detta **traiettoria**.

Nel Sistema Internazionale la posizione si misura in metri: $[\vec r] = [L]$.

## Spostamento

Lo spostamento tra gli istanti $t_1$ e $t_2$ è la differenza tra le due posizioni:

$$
\Delta \vec r = \vec r(t_2) - \vec r(t_1)
$$

Lo spostamento dipende solo dai punti iniziale e finale, non dal percorso seguito né dalla scelta dell'origine: spostando $O$ di un vettore costante $\vec a$, entrambe le posizioni cambiano di $\vec a$ e la differenza resta la stessa.

## Spostamento e distanza percorsa

La **distanza percorsa** $s$ è la lunghezza dell'arco di traiettoria tra $t_1$ e $t_2$. In generale

$$
|\Delta \vec r| \le s
$$

con l'uguaglianza solo se il punto si muove lungo una retta senza invertire il verso.

**Esempio.** Un atleta fa un giro completo di una pista lunga $400\unit{m}$: la distanza percorsa è $s = 400\unit{m}$, ma lo spostamento è nullo perché torna al punto di partenza, $\Delta \vec r = \vec 0$.

---
id: meccanica/cinematica/velocita
title: Velocità
summary: Velocità media e istantanea come rapporto tra spostamento e tempo e come derivata della posizione; velocità scalare.
prerequisites: [meccanica/cinematica/posizione-e-spostamento]
tags: [cinematica, vettori, derivate]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

La velocità misura quanto rapidamente cambia la [posizione](posizione-e-spostamento.md) di un punto materiale.

## Velocità media

Tra gli istanti $t_1$ e $t_2 = t_1 + \Delta t$ la velocità media è il rapporto tra lo spostamento e l'intervallo di tempo:

$$
\vec v_m = \frac{\Delta \vec r}{\Delta t} = \frac{\vec r(t_2) - \vec r(t_1)}{t_2 - t_1}
$$

Ha la stessa direzione e lo stesso verso dello spostamento. Le sue dimensioni sono $[L][T]^{-1}$ e nel SI si misura in $\mathrm{m/s}$.

## Velocità istantanea

Facendo tendere a zero l'intervallo si ottiene la velocità istantanea, cioè la derivata della posizione rispetto al tempo:

$$
\vec v(t) = \lim_{\Delta t \to 0} \frac{\Delta \vec r}{\Delta t} = \frac{\dd \vec r}{\dd t} = \dot x\,\uI + \dot y\,\uJ + \dot z\,\uK
$$

Per $\Delta t \to 0$ il vettore $\Delta \vec r$ diventa una corda sempre più piccola della traiettoria e si allinea alla tangente: **la velocità istantanea è sempre tangente alla traiettoria**.

## Velocità scalare

Il modulo della velocità istantanea coincide con la rapidità con cui cresce la distanza percorsa $s$ lungo la traiettoria:

$$
v = |\vec v| = \frac{\dd s}{\dd t}
$$

Per intervalli finiti invece la velocità scalare media $s/\Delta t$ può essere maggiore di $|\vec v_m|$, perché $|\Delta \vec r| \le s$.

**Esempio.** Un punto si muove lungo l'asse $x$ con legge oraria $x(t) = 3\unit{m/s^2}\cdot t^2$. La velocità istantanea è $v_x(t) = 6\unit{m/s^2}\cdot t$, quindi a $t = 2\unit{s}$ vale $12\unit{m/s}$. La velocità media tra $0$ e $2\unit{s}$ è invece $\Delta x/\Delta t = 12\unit{m}/2\unit{s} = 6\unit{m/s}$.

---
id: mechanics/newtonian-dynamics/work-and-energy
title: Work and energy
summary: Work as the line integral of force, the work-energy theorem, kinetic and potential energy, conservative forces and conservation of mechanical energy.
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, energy, work]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Energy methods replace the vector equation $\vec F = m\vec a$ with a scalar relation that often solves a problem without ever finding the time dependence of the motion.

## Work and kinetic energy

When a particle moves along a path from $A$ to $B$ under a force $\vec F$, the **work** done by the force is the line integral

$$
W = \int_A^B \vec F\cdot \dd\vec r
$$

where $\dd\vec r$ is the displacement element along the path. Work is a scalar with the unit joule, $1\unit{J} = 1\unit{N\,m}$, dimensions $[M][L]^2[T]^{-2}$. Using $\vec F = m\,\dd\vec v/\dd t$ and $\dd\vec r = \vec v\,\dd t$, the integrand becomes $m\vec v\cdot\dd\vec v = \dd(\tfrac12 m v^2)$, so the total work of all forces equals the change of **kinetic energy** $K = \tfrac12 m v^2$:

$$
W_\text{net} = K_B - K_A
$$

This is the **work-energy theorem**. The power $P = \dd W/\dd t = \vec F\cdot\vec v$ is the rate at which work is done, in watts.

## Potential energy and conservative forces

A force is **conservative** if the work it does between two points is independent of the path, equivalently the work around any closed loop is zero. Then there is a scalar function $U(\vec r)$, the **potential energy**, with

$$
W_{A\to B} = U(A) - U(B), \qquad \vec F = -\nabla U
$$

where $\nabla U$ is the [gradient](../../mathematical-methods/vector-and-tensor-calculus/gradient.md) of $U$. Examples: weight, $U = mgy$ with $y$ pointing up; the spring, $U = \tfrac12 kx^2$; the inverse-square force, $U = -k/r$ (for attraction with strength $k$). Friction and drag are not conservative: they take energy out of the mechanical form.

## Conservation of mechanical energy

If only conservative forces do work, $K_B - K_A = U_A - U_B$, so the **mechanical energy** is constant:

$$
E = K + U = \tfrac12 m v^2 + U(\vec r) = \text{const}
$$

If non-conservative forces also act, $\Delta E = W_\text{nc}$, the work they do; for friction $W_\text{nc} = -f_k\,s$ along a path of length $s$.

**Example 1.** A $2\unit{kg}$ stone is dropped from rest at $5\unit{m}$ height. Energy conservation: $mgh = \tfrac12 mv^2$, so $v = \sqrt{2gh} = \sqrt{2\cdot 9.81\cdot 5} \approx 9.90\unit{m/s}$, independent of the mass.

**Example 2.** A block of mass $0.5\unit{kg}$ slides on a rough floor ($\mu_k = 0.3$) after leaving a spring with $k = 200\unit{N/m}$ compressed by $0.1\unit{m}$. The spring releases $\tfrac12 kx^2 = 1.0\unit{J}$. Friction does $-\mu_k m g\,s = -1.4715\,s$ in joules, with $s$ in metres, so the block stops after $s = 1.0/1.4715 \approx 0.68\unit{m}$.

In one dimension, with $E$ fixed, $\tfrac12 m v^2 = E - U(x)$ determines the speed at each point, and the motion is confined to regions where $U(x) \le E$. This idea returns in the [effective potential](../gravitation-and-central-forces/effective-potential.md).

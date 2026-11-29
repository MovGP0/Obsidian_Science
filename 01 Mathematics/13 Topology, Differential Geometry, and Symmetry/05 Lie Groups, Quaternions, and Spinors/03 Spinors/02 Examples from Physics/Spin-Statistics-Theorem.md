---
title: "Spin–Statistics Theorem"
---

> [!TLDR]
> The spin–statistics theorem connects the spin of a particle with its exchange symmetry: particles with integer spin are bosons, and particles with half-integer spin are fermions.

## Statement

In relativistic quantum field theory, the **spin–statistics theorem** states:

- Particles with **integer spin** ($0, 1, 2, \ldots$) obey **Bose–Einstein statistics**. They are *bosons*.
- Particles with **half-integer spin** ($\frac12, \frac32, \ldots$) obey **Fermi–Dirac statistics**. They are *fermions*.

The theorem follows from Lorentz invariance, positive energy, and causality (measurements at spacelike separation do not affect each other). Pauli gave the general proof in 1940.

## Exchange rule

The statistics describe what happens to the multi-particle wave function $\signal{\psi}$ when two identical particles at the positions $\mechanical{x_i}$ and $\mechanical{x_j}$ are exchanged:

$$
\signal{\psi}(\ldots, \mechanical{x_j}, \ldots, \mechanical{x_i}, \ldots) = \pm\, \signal{\psi}(\ldots, \mechanical{x_i}, \ldots, \mechanical{x_j}, \ldots)
$$

- The sign $+$ (symmetric wave function) applies to bosons.
- The sign $-$ (antisymmetric wave function) applies to fermions.

Thus a fermionic multi-particle wave function changes its sign when two identical particles are exchanged. Here $\mechanical{x_i}$ includes the position and the spin state of particle $i$.

## Consequence: Pauli exclusion

If two identical fermions are in the same state, $\mechanical{x_i} = \mechanical{x_j}$, the exchange rule gives $\signal{\psi} = -\signal{\psi}$, so $\signal{\psi} = 0$. Thus two identical fermions cannot be in the same quantum state. This is the [[Pauli Exclusion Principle]]. Bosons have no such limit, and many bosons can be in the same state.

## Connection to the $2\pi$ sign of spinors

A rotation by $2\pi$ multiplies a spinor by $-1$, while a vector does not change (see [[Spinors]]). An exchange of two identical particles can be continuously deformed into a rotation of one particle by $2\pi$ relative to the other. This gives an intuitive picture: the factor $-1$ of a half-integer spin under a $2\pi$ rotation matches the sign $-1$ under exchange. This picture is not a proof. The full proof needs relativistic quantum field theory.

> [!seealso]
> [[Spinors in Physics]], [[Dirac Equation]]

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\signal{\psi}$ | — | Multi-particle wave function | The wave function of a system of identical particles; its unit depends on the number of particles. |
| $\mechanical{x_i}$ | — | Particle coordinates | The position (in $\unit{m}$) and the spin state of particle $i$. |

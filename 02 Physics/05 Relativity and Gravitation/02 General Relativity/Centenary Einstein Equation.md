---
title: "Centenary Einstein Equation"
---

> [!TLDR]
> The Centenary Einstein Equation is a nonstandard, Machian variant of Einstein's field equation. It adds an energy-momentum tensor of the whole universe to the local matter source; it is not part of standard general relativity.

The **Centenary Einstein Equation (CEE)** is a form of **Einstein's field equations** (EFEs) in general relativity, which describe how matter and energy in the universe determine the curvature of spacetime.

$$
R_{ik}-\frac{1}{2}g_{ik}R-\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\energy{T_{ik(U)}}=\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\energy{T_{ik}}
$$

> [!note]
> The CEE is not part of standard general relativity. It comes from a Machian framework, and this note does not give its author or year. Moved to the right-hand side, the term $\energy{T_{ik(U)}}$ only adds to the total source, so the equation has the form of the standard field equations with the source $\energy{T_{ik}}+\energy{T_{ik(U)}}$. In standard general relativity, a cosmological constant enters as a separate term $\Lambda g_{ik}$, not as part of an energy-momentum tensor of the universe.

For comparison, the standard field equation is

$$
R_{ik}-\frac{1}{2}g_{ik}R+\Lambda g_{ik}=\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\energy{T_{ik}},
$$

see [[General Relativity (MIT 8.962 self-study)#The Einstein field equation]]. The only formal difference is where the large-scale contribution of the universe enters: as a geometric term $\Lambda g_{ik}$ in standard general relativity, or as an extra source $\energy{T_{ik(U)}}$ in the CEE.

## Symbols

- $R_{ik}$ is the **Ricci curvature tensor**.
  It represents how the volume of a small ball of freely falling test particles in spacetime deviates from that in flat spacetime. In simpler terms, it contains the part of the local curvature that the presence of matter and energy causes directly.

- $g_{ik}$ is the metric tensor of spacetime.
  This tensor defines the geometry of spacetime and specifies distances and angles.

- $R$ is the Ricci scalar, a contraction of the Ricci tensor:

  $$
  R=g^{ik}R_{ik}
  $$

  It summarizes the overall curvature of spacetime at a given point.

- $\energy{T_{ik(U)}}$ is the energy-momentum tensor of the universe.
  In the Machian framework, it represents the energy density, momentum density, and stresses (pressures and shear) of all matter and energy in the universe. It plays the role of a "universal background energy".

- $\energy{T_{ik}}$ is the **energy-momentum tensor** of "ordinary" local matter and energy.
  This includes contributions from matter (such as dust or perfect fluids), electromagnetic fields, and other local energy-momentum distributions.

- $\mechanical{G}$ is the gravitational constant.
  It determines the strength of the gravitational interaction in the equations.

- $\mechanical{c}$ is the speed of light in vacuum.

- $\frac{8\pi\mechanical{G}}{\mechanical{c}^4}$ is the coupling constant that relates the curvature of spacetime to the energy and momentum of matter. Its value is approximately $2.08\times10^{-43}\,\unit{N^{-1}}$. This very small number shows why a large energy density is necessary for a noticeable curvature.

## Left-hand side of the equation

$$
G_{ik}=R_{ik}-\frac{1}{2}g_{ik}R
$$

This is the **Einstein tensor** $G_{ik}$. It is built from the Ricci tensor and the Ricci scalar, and it describes how spacetime curves in response to energy and momentum. Its covariant divergence is zero for every metric (contracted Bianchi identity), so the source on the right must also be conserved.

## Right-hand side of the equation

$$
\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\energy{T_{ik}}
$$

This term describes the contribution of ordinary matter and energy to the spacetime curvature.

## Additional term on the left

$$
-\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\energy{T_{ik(U)}}
$$

This term subtracts the "background energy-momentum tensor of the universe". With it, the framework separates the total energy-momentum tensor ($\energy{T_{ik(U)}}+\energy{T_{ik}}$) from the contribution of local matter and energy ($\energy{T_{ik}}$).

## Interpretation of the equation

Move the extra term to the right-hand side:

$$
R_{ik}-\frac{1}{2}g_{ik}R=\frac{8\pi\mechanical{G}}{\mechanical{c}^4}\left(\energy{T_{ik}}+\energy{T_{ik(U)}}\right)
$$

This states that the curvature of spacetime (left-hand side) depends on both the energy-momentum tensor of the universe ($\energy{T_{ik(U)}}$) and on local matter and energy ($\energy{T_{ik}}$). Because the Einstein tensor has zero divergence, the sum $\energy{T_{ik}}+\energy{T_{ik(U)}}$ must be conserved; the two parts need not be conserved separately.

## Empty space: $R_{ik}=0$

In regions of empty space, the local source is zero, $\energy{T_{ik}}=0$. The background term $\energy{T_{ik(U)}}$ is present everywhere, so it does not vanish there. Only if the background term is also neglected, for example on scales that are small compared with the universe, does the Ricci tensor $R_{ik}$ vanish. Then the equation simplifies to

$$
R_{ik}=0 .
$$

This is the vacuum condition. It does not make spacetime flat: Ricci-flat spacetimes can be strongly curved, for example outside the Schwarzschild and Kerr black holes (see [[Schwarzschild Metric]]). Spacetime is flat only when the full Riemann tensor vanishes. In vacuum, the Weyl tensor carries the remaining curvature, which includes the static field of a mass as well as gravitational waves.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $R_{ik}$ | $\unit{m^{-2}}$ | Ricci tensor | Trace of the curvature tensor; volume change of a small ball of test particles. |
| $R$ | $\unit{m^{-2}}$ | Ricci scalar | Trace of the Ricci tensor. |
| $G_{ik}$ | $\unit{m^{-2}}$ | Einstein tensor | Curvature combination with zero divergence. |
| $g_{ik},g^{ik}$ | $1$ | Metric tensor | Spacetime metric and its inverse. |
| $\Lambda$ | $\unit{m^{-2}}$ | Cosmological constant | Geometric term of the standard field equation. |
| $\energy{T_{ik}}$ | $\unit{J\,m^{-3}}$ | Energy-momentum tensor | Energy density, momentum density, and stresses of local matter and fields. |
| $\energy{T_{ik(U)}}$ | $\unit{J\,m^{-3}}$ | Energy-momentum tensor of the universe | Background source of the Machian framework. |
| $\mechanical{G}$ | $\unit{m^3\,kg^{-1}\,s^{-2}}$ | Gravitational constant | Strength of gravitation. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |

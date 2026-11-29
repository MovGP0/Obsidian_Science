---
title: "Relativistic formulation of angular momentum"
---

> [!TLDR]
> In special relativity, angular momentum and the center-of-energy motion are the six components of one antisymmetric tensor $\mechanical{M}^{\mu\nu}=\mechanical{x}^\mu\mechanical{P}^\nu-\mechanical{x}^\nu\mechanical{P}^\mu$. An isolated system conserves all six components.

In relativity, space and time are treated together. Because of that, energy and momentum combine into one four-vector, and angular momentum combines with a second, less familiar quantity into one tensor. This note builds that tensor, splits it into parts that you can recognize, and shows with two examples what its conservation means.

## 4-momentum

Instead of using only the three-dimensional momentum $\mechanical{\mathbf p}$, relativity uses the 4-momentum

$$
\mechanical{P}^\mu=\left(\frac{\energy{E}}{\mechanical{c}},\ \mechanical{\mathbf p}\right).
$$

This combines:

- the energy $\energy{E}$, and
- the ordinary momentum $\mechanical{\mathbf p}$.

So energy and momentum are parts of one spacetime object. The position of an event is the 4-vector $\mechanical{x}^\mu=(\mechanical{c}t,\ \mechanical{\mathbf r})$, so both $\mechanical{x}^\mu$ and $\mechanical{P}^\mu$ have the time component first.

## Angular momentum tensor

Classical angular momentum is "position times momentum", $\mechanical{\mathbf L}=\mechanical{\mathbf r}\times\mechanical{\mathbf p}$. The relativistic version uses the 4-vectors instead of the 3-vectors:

$$
\mechanical{M}^{\mu\nu}=\mechanical{x}^\mu\mechanical{P}^\nu-\mechanical{x}^\nu\mechanical{P}^\mu.
$$

The tensor is antisymmetric, $\mechanical{M}^{\nu\mu}=-\mechanical{M}^{\mu\nu}$. Thus its diagonal is zero, and it has $4\cdot3/2=6$ independent components. These six components contain two kinds of information:

- the purely spatial part ($\mu,\nu=1,2,3$) gives the usual angular momentum $\mechanical{\mathbf L}$ (3 components);
- the mixed time–space part ($\mu=0$ or $\nu=0$) gives a vector $\mechanical{\mathbf K}$ (3 components) that describes where the energy of the system is and how it moves.

The pair $(\mechanical{\mathbf L},\mechanical{\mathbf K})$ is similar to the pair $(\magnetic{\mathbf B},\electric{\mathbf E})$ in the electromagnetic field tensor. A Lorentz boost mixes $\mechanical{\mathbf L}$ and $\mechanical{\mathbf K}$, as it mixes the magnetic and electric fields.

## Splitting it into familiar parts

### Spatial part: ordinary angular momentum

The usual spatial angular momentum is

$$
\mechanical{L}^i=\epsilon^{ijk}\mechanical{x}^j\mechanical{p}^k.
$$

This is the familiar classical $\mechanical{\mathbf L}=\mechanical{\mathbf r}\times\mechanical{\mathbf p}$. It is the purely spatial part of the tensor:

$$
\mechanical{L}^i=\tfrac12\epsilon^{ijk}\mechanical{M}^{jk}.
$$

For example, $\mechanical{M}^{12}=\mechanical{x}\mechanical{p}^y-\mechanical{y}\mechanical{p}^x=\mechanical{L}^z$.

### Mixed part: the boost vector

The time–space components give

$$
\mechanical{K}^i=\mechanical{M}^{i0}=\mechanical{x}^i\frac{\energy{E}}{\mechanical{c}}-\mechanical{c}t\,\mechanical{p}^i.
$$

Both terms have the unit of angular momentum, $\unit{kg\,m^2\,s^{-1}}$. To see the meaning of $\mechanical{\mathbf K}$, write it for a system of particles $n$ with energies $\energy{E}_n$ and positions $\mechanical{\mathbf r}_n$:

$$
\mechanical{\mathbf K}=\frac{1}{\mechanical{c}}\sum_n\energy{E}_n\mechanical{\mathbf r}_n-\mechanical{c}t\,\mechanical{\mathbf P}
=\frac{\energy{E}_{\mathrm{tot}}}{\mechanical{c}}\left(\mechanical{\mathbf R}_E-\frac{\mechanical{c}^2\mechanical{\mathbf P}}{\energy{E}_{\mathrm{tot}}}\,t\right),
$$

where $\mechanical{\mathbf R}_E=\sum_n\energy{E}_n\mechanical{\mathbf r}_n/\energy{E}_{\mathrm{tot}}$ is the center of energy and $\mechanical{\mathbf P}$ is the total momentum. Thus $\mechanical{\mathbf K}$ is the energy-weighted position of the system, corrected for the drift that the total momentum causes. At low speeds, $\energy{E}_n\approx\mechanical{m}_n\mechanical{c}^2$ and $\mechanical{\mathbf R}_E$ becomes the classical center of mass.

The name "boost vector" comes from symmetry: $\mechanical{\mathbf K}$ is the conserved quantity that belongs to Lorentz-boost invariance, as $\mechanical{\mathbf L}$ belongs to rotation invariance.

For a first understanding, remember:

- $\mechanical{\mathbf L}$ describes ordinary rotation about the origin;
- $\mechanical{\mathbf K}$ describes where the energy is at $t=0$, and its conservation says that the center of energy moves with constant velocity $\mechanical{c}^2\mechanical{\mathbf P}/\energy{E}_{\mathrm{tot}}$.

## Main idea

> [!note]
> In relativity, linear momentum and angular momentum are more tightly connected than they appear in elementary classical mechanics. They are not completely separate concepts. They are parts of one spacetime structure, $\mechanical{M}^{\mu\nu}$.

## Example: a particle with an offset path

Consider a free particle that moves in the $x$-direction, but does not pass through the origin. At $t=0$ its momentum and position are

$$
\mechanical{\mathbf p}=(\mechanical{p},0,0),\qquad
\mechanical{\mathbf r}=(0,\mechanical{b},0).
$$

The particle moves straight ahead, but its path is offset by the distance $\mechanical{b}$ from the origin.

**Spatial part.** The angular momentum relative to the origin is

$$
\mechanical{\mathbf L}=\mechanical{\mathbf r}\times\mechanical{\mathbf p}=(0,\mechanical{b},0)\times(\mechanical{p},0,0)=(0,0,-\mechanical{b}\mechanical{p}).
$$

The particle has ordinary linear momentum and, at the same time, angular momentum relative to the origin.

**Mixed part.** At $t=0$ the second term of $\mechanical{K}^i$ is zero, so

$$
\mechanical{\mathbf K}(0)=\frac{\energy{E}}{\mechanical{c}}\mechanical{\mathbf r}=\left(0,\ \frac{\mechanical{b}\energy{E}}{\mechanical{c}},\ 0\right).
$$

**Conservation.** The particle moves with velocity $\mechanical{v}=\mechanical{c}^2\mechanical{p}/\energy{E}$, so at a later time $\mechanical{\mathbf r}(t)=(\mechanical{v}t,\mechanical{b},0)$. Then

$$
\mechanical{K}^x=\mechanical{v}t\,\frac{\energy{E}}{\mechanical{c}}-\mechanical{c}t\,\mechanical{p}
=t\left(\frac{\mechanical{c}^2\mechanical{p}}{\energy{E}}\frac{\energy{E}}{\mechanical{c}}-\mechanical{c}\mechanical{p}\right)=0,
\qquad
\mechanical{K}^y=\frac{\mechanical{b}\energy{E}}{\mechanical{c}},\qquad
\mechanical{K}^z=0.
$$

All components stay constant. The constant $\mechanical{K}^x=0$ says that the energy passed $\mechanical{x}=0$ at $t=0$, and the constant $\mechanical{K}^y$ says that the energy stays at $\mechanical{y}=\mechanical{b}$. Together, they state that the energy moves on a straight line with constant velocity. For one particle this is just Newton's first law; for a system it is the uniform motion of the center of energy.

## Conservation law

For a continuous system, write the energy-momentum tensor $T^{\mu\nu}$ (symmetric, and conserved: $\partial_\alpha T^{\nu\alpha}=0$). Define the angular-momentum current

$$
\mechanical{M}^{\mu\nu\alpha}=\mechanical{x}^\mu T^{\nu\alpha}-\mechanical{x}^\nu T^{\mu\alpha}.
$$

Its divergence is

$$
\partial_\alpha\mechanical{M}^{\mu\nu\alpha}
=\delta^\mu_\alpha T^{\nu\alpha}+\mechanical{x}^\mu\partial_\alpha T^{\nu\alpha}-\delta^\nu_\alpha T^{\mu\alpha}-\mechanical{x}^\nu\partial_\alpha T^{\mu\alpha}
=T^{\nu\mu}-T^{\mu\nu}=0.
$$

The two middle terms are zero because $T$ is conserved, and the remaining terms cancel because $T$ is symmetric. Integrate the time component over all space to get the total tensor

$$
\mechanical{M}^{\mu\nu}=\frac{1}{\mechanical{c}}\int\mechanical{M}^{\mu\nu0}\,\mathrm d^3x .
$$

For an isolated system the surface terms vanish, so $\mathrm d\mechanical{M}^{\mu\nu}/\mathrm dt=0$. This compact statement contains two familiar conservation laws:

- conservation of ordinary angular momentum ($\mechanical{\mathbf L}$ constant), and
- uniform motion of the center of energy ($\mechanical{\mathbf K}$ constant).

## What "conversion" means here

People sometimes say that angular momentum is "converted" into linear momentum, or the reverse. In relativity, it is better to say that the total $\mechanical{M}^{\mu\nu}$ is conserved, while it is redistributed between the parts of the system. The orbital angular momentum $\mechanical{\mathbf r}\times\mechanical{\mathbf p}$ of one particle is not a separate quantity; it changes when the momentum of that particle changes.

### Example: a two-particle collision

Particle 1 moves along the line $\mechanical{y}=\mechanical{b}$ with momentum $\mechanical{\mathbf p}_1=(\mechanical{p},0,0)$. At $t=0$ it hits particle 2, which is at rest at the point $\mechanical{\mathbf r}_c=(0,\mechanical{b},0)$. The collision is a contact interaction at one event, and after it the momenta are $\mechanical{\mathbf p}_1'$ and $\mechanical{\mathbf p}_2'$ with $\mechanical{\mathbf p}_1'+\mechanical{\mathbf p}_2'=\mechanical{\mathbf p}_1$.

- Before the collision, all angular momentum belongs to particle 1: $\mechanical{\mathbf L}=\mechanical{\mathbf r}_c\times\mechanical{\mathbf p}_1=(0,0,-\mechanical{b}\mechanical{p})$.
- Directly after the collision, both particles are at $\mechanical{\mathbf r}_c$, so $\mechanical{\mathbf L}'=\mechanical{\mathbf r}_c\times\mechanical{\mathbf p}_1'+\mechanical{\mathbf r}_c\times\mechanical{\mathbf p}_2'=\mechanical{\mathbf r}_c\times\mechanical{\mathbf p}_1=\mechanical{\mathbf L}$.

Each particle's own $\mechanical{\mathbf r}\times\mechanical{\mathbf p}$ changed, because its momentum changed, but the total did not. The same argument holds for $\mechanical{\mathbf K}$, because energy is also conserved at the event and both particles have the same position there. After the collision, both particles move freely, so their individual $\mechanical{M}^{\mu\nu}$ stay constant, as in the first example.

For forces that act at a distance, the field between the particles also carries energy and momentum. Then the conserved total $\mechanical{M}^{\mu\nu}$ must include the field contribution; only the sum of particles and field is constant.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{P}^\mu$ | $\unit{kg\,m\,s^{-1}}$ | 4-momentum | Energy divided by light speed, together with the momentum. |
| $\mechanical{\mathbf p},\mechanical{p}^i,\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Three-dimensional momentum of a particle and its components. |
| $\mechanical{\mathbf p}_1,\mechanical{\mathbf p}_1',\mechanical{\mathbf p}_2'$ | $\unit{kg\,m\,s^{-1}}$ | Particle momenta | Momenta of the two particles before and after the collision. |
| $\mechanical{\mathbf P}$ | $\unit{kg\,m\,s^{-1}}$ | Total momentum | Sum of the momenta of all particles. |
| $\energy{E},\energy{E}_n,\energy{E}_{\mathrm{tot}}$ | $\unit{J}$ | Energy | Total relativistic energy of a particle, of particle $n$, or of the system. |
| $\mechanical{x}^\mu$ | $\unit{m}$ | 4-position | Event position with the time component $\mechanical{c}t$. |
| $\mechanical{\mathbf r},\mechanical{\mathbf r}_n,\mechanical{x}^i,\mechanical{x},\mechanical{y}$ | $\unit{m}$ | Position | Spatial position of a particle and its components. |
| $\mechanical{\mathbf r}_c$ | $\unit{m}$ | Collision point | Position of the collision event. |
| $\mechanical{\mathbf R}_E$ | $\unit{m}$ | Center of energy | Energy-weighted mean position of the system. |
| $\mechanical{b}$ | $\unit{m}$ | Offset | Distance between the particle path and the origin. |
| $t$ | $\unit{s}$ | Time | Coordinate time of the inertial frame. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Velocity | Speed of the free particle. |
| $\mechanical{m}_n$ | $\unit{kg}$ | Mass | Rest mass of particle $n$. |
| $\mechanical{M}^{\mu\nu}$ | $\unit{kg\,m^2\,s^{-1}}$ | Angular momentum tensor | Antisymmetric tensor that contains $\mechanical{\mathbf L}$ and $\mechanical{\mathbf K}$. |
| $\mechanical{\mathbf L},\mechanical{L}^i,\mechanical{\mathbf L}'$ | $\unit{kg\,m^2\,s^{-1}}$ | Angular momentum | Ordinary orbital angular momentum relative to the origin. |
| $\mechanical{\mathbf K},\mechanical{K}^i$ | $\unit{kg\,m^2\,s^{-1}}$ | Boost vector | Mixed time–space part of the tensor; it fixes the center-of-energy motion. |
| $\mechanical{M}^{\mu\nu\alpha}$ | $\unit{kg\,s^{-2}}$ | Angular momentum current | Density and flux of the angular momentum tensor. |
| $T^{\mu\nu}$ | $\unit{J\,m^{-3}}$ | Energy-momentum tensor | Density and flux of energy and momentum. |
| $\electric{\mathbf E},\magnetic{\mathbf B}$ | $\unit{V\,m^{-1}}$, $\unit{T}$ | Electromagnetic fields | Electric and magnetic fields used only in the analogy. |

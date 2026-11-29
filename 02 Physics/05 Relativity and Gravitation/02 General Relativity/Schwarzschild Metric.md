---
title: "Schwarzschild metric"
---

> [!TLDR]
> The Schwarzschild metric is the unique vacuum spacetime outside a spherically symmetric, non-rotating mass. Its components depend only on $r_s/r$ with the Schwarzschild radius $r_s=2\mechanical{G}\mechanical{M}/\mechanical{c}^2$; they give gravitational time dilation and radial stretching of space.

The **Schwarzschild metric** describes the spacetime geometry outside a spherically symmetric, non-rotating mass. By [[5.1.1 Birkhoff's theorem|Birkhoff's theorem]], it is the only spherically symmetric solution of the vacuum field equations, so it applies outside every spherical star or planet, even one that pulsates radially. The black-hole case is treated in [[5.1 Schwarzschild black hole]].

## The line element

In the spacetime coordinates $(t,r,\theta,\phi)$ and in SI units, the Schwarzschild metric is

$$
\mathrm d\mechanical{s}^2=-\left(1-\frac{r_s}{r}\right)\mechanical{c}^2\,\mathrm dt^2+\left(1-\frac{r_s}{r}\right)^{-1}\mathrm dr^2+r^2\,\mathrm d\theta^2+r^2\sin^2\theta\,\mathrm d\phi^2,
\qquad
r_s=\frac{2\mechanical{G}\mechanical{M}}{\mechanical{c}^2}.
$$

Many books use units with $\mechanical{c}=1$; then $r_s=2\mechanical{G}\mechanical{M}$ and the factor in front of $\mathrm dt^2$ is $-(1-2\mechanical{G}\mechanical{M}/r)$. With $\mechanical{G}=\mechanical{c}=1$, the factor becomes $-(1-2\mechanical{M}/r)$.

This corresponds to the following $4\times4$ matrix of the metric tensor $g_{\mu\nu}$ in the coordinates $(\mechanical{c}t,r,\theta,\phi)$:

$$
g_{\mu\nu}=\begin{pmatrix}
-\left(1-\frac{r_s}{r}\right) & 0 & 0 & 0\\
0 & \left(1-\frac{r_s}{r}\right)^{-1} & 0 & 0\\
0 & 0 & r^2 & 0\\
0 & 0 & 0 & r^2\sin^2\theta
\end{pmatrix}.
$$

Far from the mass ($r\gg r_s$), all factors $1-r_s/r$ go to $1$, and the metric becomes the flat Minkowski metric in spherical coordinates.

## Symmetries

The metric components do not depend on $t$ or on $\phi$, and the angular part is the metric of a sphere. These are its symmetries:

- **Static.** Nothing depends on $t$, and there is no $\mathrm dt\,\mathrm dr$ cross term. Thus $\partial_t$ is a timelike [[Killing Vector]], and it gives a conserved energy for freely falling particles.
- **Spherical.** The angular part $r^2(\mathrm d\theta^2+\sin^2\theta\,\mathrm d\phi^2)$ is invariant under all rotations. The three rotation generators are Killing vectors; $\partial_\phi$ gives a conserved angular momentum.

## Meaning of the symbols

- $\mechanical{G}$ is the gravitational constant ($6.67430(15)\times10^{-11}\,\unit{m^3\,kg^{-1}\,s^{-2}}$).
- $\mechanical{M}$ is the mass of the central object.
- $\mechanical{c}$ is the speed of light ($299\,792\,458\,\unit{m\,s^{-1}}$).
- $t$ is the time coordinate. It is the time of a static observer far away from the mass.<br/>The component $-g_{tt}=1-r_s/r$ gives the gravitational time dilation: a static clock at $r$ shows the proper time $\mathrm d\tau=\sqrt{1-r_s/r}\,\mathrm dt$.
- $r$ is the areal (circumferential) radius. A sphere at $r$ has the area $4\pi r^2$. It is not the proper radial distance $\int\mathrm dr/\sqrt{1-r_s/r}$, which is larger than $\Delta r$.<br/>The component $g_{rr}=(1-r_s/r)^{-1}$ accounts for this radial stretching of space.
- $\theta$ and $\phi$ are the polar and azimuthal angles about the center of the object.<br/>The angular parts $g_{\theta\theta}=r^2$ and $g_{\phi\phi}=r^2\sin^2\theta$ give the geometry of the 2-sphere at radius $r$.

## How the components behave

```graph
bounds: [-0.5, 6.6, 6.6, -0.7]
height: 420
width: 600
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[1, -0.2], [1, 6.4]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 1], [6.3, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1, dash: 1}},
  {type: functiongraph, def: [f:1-1/x, 1, 6], att: {fixed: true, strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:1/(1-1/x), 1.2, 6], att: {fixed: true, strokeColor: '#a22836', strokeWidth: 3}},
  {type: text, def: [1.08, 6.2, 'r = rₛ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.45, 5.0, 'g_rr = (1 − rₛ/r)⁻¹'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#a22836'}},
  {type: text, def: [3.6, 0.45, '−g_tt = 1 − rₛ/r'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [6.55, 0.25, 'r/rₛ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 1** Metric components against $r/r_s$. The time factor $-g_{tt}=1-r_s/r$ (blue) goes to zero at $r=r_s$, and the radial factor $g_{rr}=(1-r_s/r)^{-1}$ (red) grows without limit there. Both approach the flat-space value $1$ (dotted) far from the mass.

At $r=r_s$, $g_{tt}\to0$ and $g_{rr}\to\infty$. This is a coordinate singularity, not a curvature singularity: curvature invariants such as the Kretschmann scalar $R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}=12r_s^2/r^6$ stay finite there, and other coordinates (for example Eddington–Finkelstein coordinates) are regular at $r_s$. The true curvature singularity is at $r=0$. For a star or a planet, $r_s$ lies deep inside the body, where the vacuum metric does not apply.

## Schwarzschild radius

The **Schwarzschild radius** is the areal radius

$$
r_s=\frac{2\mechanical{G}\mechanical{M}}{\mechanical{c}^2}
$$

in SI units. With $\mechanical{c}=1$, as in many books, it is $r_s=2\mechanical{G}\mechanical{M}$. If a mass is compressed inside its Schwarzschild radius, it forms a black hole, and $r=r_s$ is its event horizon.

### Worked numbers

- **Sun** ($\mechanical{M}=1.989\times10^{30}\,\unit{kg}$): $r_s=\dfrac{2\cdot6.674\times10^{-11}\cdot1.989\times10^{30}}{(2.998\times10^{8})^2}\,\unit{m}\approx2.95\,\unit{km}$. The solar radius is $6.96\times10^5\,\unit{km}$, so $r_s/r\approx4\times10^{-6}$ at the solar surface.
- **Earth** ($\mechanical{M}=5.972\times10^{24}\,\unit{kg}$): $r_s\approx8.87\,\unit{mm}$.
- **Clock rate on the Earth's surface** ($r=6.371\times10^6\,\unit{m}$): $r_s/r\approx1.39\times10^{-9}$, so

  $$
  \frac{\mathrm d\tau}{\mathrm dt}=\sqrt{1-\frac{r_s}{r}}\approx1-\frac{r_s}{2r}\approx1-7\times10^{-10}.
  $$

  A clock on the ground loses about $60\,\unit{\mu s}$ per day relative to a clock far away from the Earth. Satellite navigation systems must correct for effects of this size.

## Sources

- [The Geometry of a Black Hole](https://www.youtube.com/watch?v=q6RufF4a6LM)

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{s}$ | $\unit{m}$ | Spacetime interval | Invariant separation of two nearby events. |
| $t$ | $\unit{s}$ | Coordinate time | Time of a static observer far from the mass. |
| $\tau$ | $\unit{s}$ | Proper time | Time that a static clock at radius $r$ shows. |
| $r$ | $\unit{m}$ | Areal radius | Radius defined by the sphere area $4\pi r^2$. |
| $r_s$ | $\unit{m}$ | Schwarzschild radius | Radius $2\mechanical{G}\mechanical{M}/\mechanical{c}^2$; horizon of a black hole. |
| $\theta,\phi$ | $\unit{rad}$ | Angles | Polar and azimuthal angles about the center. |
| $g_{\mu\nu},g_{tt},g_{rr},g_{\theta\theta},g_{\phi\phi}$ | — | Metric components | Components of the metric tensor; units depend on the coordinate. |
| $R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}$ | $\unit{m^{-4}}$ | Kretschmann scalar | Curvature invariant that stays finite at $r_s$. |
| $\mechanical{M}$ | $\unit{kg}$ | Mass | Mass of the central object. |
| $\mechanical{G}$ | $\unit{m^3\,kg^{-1}\,s^{-2}}$ | Gravitational constant | Strength of gravitation. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |

---
title: "FLRW Metric and the Universal Clock of Cosmic Relativity"
---

> [!TLDR]
> The FLRW metric describes a homogeneous, isotropic, expanding universe. All comoving observers measure the same cosmic time $t$, which Cosmic Relativity uses as its universal clock.

## Why a special metric for the whole universe

On large scales, the universe looks the same at every place (homogeneity) and in every direction (isotropy). These two assumptions remove almost all freedom from the spacetime geometry. Only two things remain: one function of time that sets the size of space, and one constant that sets the shape of space.

The **Friedmann–Lemaître–Robertson–Walker (FLRW) metric** is the result. It is the basis of the modern theory of cosmology:

$$
ds^2=-\mechanical{c}^2dt^2+a^2(t)\left(\frac{1}{1-k\mechanical{r}^2}d\mechanical{r}^2+\mechanical{r}^2d\mechanical{\theta}^2+\mechanical{r}^2\sin^2\mechanical{\theta}\,d\mechanical{\phi}^2\right).
$$

The metric includes cosmic expansion through the scale factor $a(t)$, spatial curvature through $k$, and the passage of time through $t$. It is the framework for the evolution of the universe, including the Big Bang model and expansion that dark energy dominates.

## Meaning of each term

The left side, $ds^2$, is the [[Spacetime Interval]] between two nearby events.

The first term, $-\mechanical{c}^2dt^2$, is the contribution of time. Here $\mechanical{c}$ is the speed of light and $t$ is the **cosmic time**, the time coordinate of cosmology. The negative sign comes from the metric signature $(-,+,+,+)$ of general relativity.

The bracket is the spatial part. The coordinates $\mechanical{r}$, $\mechanical{\theta}$, and $\mechanical{\phi}$ are **comoving** coordinates. A galaxy that moves only with the cosmic flow keeps the same coordinate values for all time. The coordinates are labels on the galaxies, not distances that change.

The factor $a^2(t)$ multiplies the whole spatial part. The dimensionless **scale factor** $a(t)$ tells how large space is at time $t$. It is usually set to $a(t_0)=a_0=1$ at the present time $t_0$. When $a$ doubles, every distance between comoving galaxies doubles, but their coordinates stay the same.

The radial term $d\mechanical{r}^2/(1-k\mechanical{r}^2)$ contains the curvature constant $k$:

- $k=0$: flat universe (Euclidean geometry).
- $k>0$: closed universe (spherical geometry).
- $k<0$: open universe (hyperbolic geometry).

The angular terms $\mechanical{r}^2d\mechanical{\theta}^2+\mechanical{r}^2\sin^2\mechanical{\theta}\,d\mechanical{\phi}^2$ describe the surface of a sphere of coordinate radius $\mechanical{r}$, with polar angle $\mechanical{\theta}$ and azimuthal angle $\mechanical{\phi}$.

## Proper distance and the Hubble law

Take two comoving galaxies at the same time $t$ and at comoving separation $\mechanical{\chi}$ (for $k=0$ along a radial line, $\mechanical{\chi}=\mechanical{r}$). Their proper distance, measured with rulers at that instant, is

$$
\mechanical{D}(t)=a(t)\,\mechanical{\chi}.
$$

The comoving separation $\mechanical{\chi}$ does not change, so the distance grows only through $a(t)$:

$$
\dot{\mechanical{D}}=\dot a\,\mechanical{\chi}=\frac{\dot a}{a}\mechanical{D}=H\mechanical{D},\qquad H=\frac{\dot a}{a}.
$$

This is the Hubble law. Example: with $H_0\approx70\,\unit{km\,s^{-1}\,Mpc^{-1}}$, a galaxy at $\mechanical{D}=100\,\unit{Mpc}$ moves away at about $7000\,\unit{km/s}$. The galaxy does not move through space; space between the galaxies grows.

## How the scale factor grows

The Einstein field equations give the Friedmann equation for $a(t)$:

$$
H^2=\left(\frac{\dot a}{a}\right)^2=\frac{8\pi\mechanical{G}}{3}\mechanical{\rho}-\frac{k\mechanical{c}^2}{a^2}+\frac{\Lambda\mechanical{c}^2}{3}.
$$

Here $\mechanical{\rho}$ is the mass density (energy density divided by $\mechanical{c}^2$) and $\Lambda$ is the cosmological constant. For a flat universe with one dominant component, the solutions are simple:

- Radiation, $\mechanical{\rho}\propto a^{-4}$: $a\propto t^{1/2}$.
- Matter, $\mechanical{\rho}\propto a^{-3}$: $a\propto t^{2/3}$.
- Cosmological constant only (de Sitter): $a\propto e^{Ht}$ with constant $H$.

```graph
bounds: [-0.35, 5.3, 3.25, -0.75]
height: 460
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: ['f:sqrt(x)', 0, 2.5], att: {strokeColor: '#d97706', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:x**(2/3)', 0, 2.5], att: {strokeColor: '#2563eb', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:exp(x-1)', 0, 2.5], att: {strokeColor: '#16a34a', strokeWidth: 3, fixed: true}},
  {type: line, def: [[1, 0], [1, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#6b7280', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, 1], [1, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#6b7280', strokeWidth: 1.5, fixed: true}},
  {type: point, def: [1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: text, def: [1.05, 0.72, 'present: t = t₀, a = a₀'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.55, 1.42, 'radiation ∝ t^½'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, color: '#d97706'}},
  {type: text, def: [2.55, 2.0, 'matter ∝ t^⅔'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, color: '#2563eb'}},
  {type: text, def: [2.42, 4.75, 'de Sitter ∝ exp(H(t − t₀))'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false, color: '#16a34a'}},
  {type: text, def: [3.15, -0.45, 't / t₀'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.3, 5.05, 'a / a₀'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Scale factor $a/a_0$ against cosmic time $t/t_0$ for a flat universe dominated by radiation, by matter, or by a cosmological constant (de Sitter, drawn with $Ht_0=1$). All curves pass through the present point. Radiation and matter start from $a=0$ (a Big Bang); the de Sitter curve has no beginning at finite $t$ and grows exponentially.

## Cosmic time as a universal clock

A comoving observer has fixed coordinates, so $d\mechanical{r}=d\mechanical{\theta}=d\mechanical{\phi}=0$. The metric then gives $ds^2=-\mechanical{c}^2dt^2$. The proper time $\tau$ of the observer's own clock, with $ds^2=-\mechanical{c}^2d\tau^2$, is therefore

$$
d\tau=dt.
$$

Every comoving clock in every galaxy shows the same cosmic time $t$, independent of position. Homogeneity also lets each observer read $t$ locally from a physical quantity, for example the falling temperature of the cosmic microwave background. In this sense, $t$ is a universal clock.

An observer who moves relative to the comoving galaxies, with peculiar speed $\mechanical{v}_\mathrm{p}=a\,\dot{\mechanical{r}}$ (for $k=0$ and radial motion), measures less proper time:

$$
d\tau=dt\sqrt{1-\frac{\mechanical{v}_\mathrm{p}^2}{\mechanical{c}^2}}.
$$

Thus the comoving galaxies define a preferred rest state, and motion relative to them gives time dilation. Locally this is the same formula as in special relativity.

```manim
const { Dot, Circle, Line, Text, ValueTracker, FadeIn, linear } = manim;

// Comoving grid: labels fixed, proper separations scale with a(t); identical clocks tick in step.
const d0 = 1.25;                         // comoving spacing in scene units when a = 1
const aOf = (t) => Math.pow(t, 2 / 3);   // matter-dominated expansion with a(1) = 1
const tStart = 0.52, tEnd = 1.9;         // a grows from about 0.65 to about 1.53
const period = 0.35;                     // clock period in units of cosmic time
const y0 = 0.2;
const nodes = [];
for (let j = 1; j >= -1; j--) for (let i = -2; i <= 2; i++) nodes.push([i, j]);
const pos = (n, a) => [n[0] * d0 * a, n[1] * d0 * a + y0, 0];
const a0 = aOf(tStart);

const galaxies = nodes.map((n) => new Dot({ point: pos(n, a0), color: '#facc15', radius: 0.06 }));
const rings = nodes.map((n) => new Circle({ radius: 0.17, color: '#e5e7eb', strokeWidth: 2 }).moveTo(pos(n, a0)));
const labels = nodes.map((n) => new Text({ text: `(${n[0]},${n[1]})`.replace(/-/g, '−'), fontSize: 15, color: '#9ca3af' })
  .moveTo([pos(n, a0)[0], pos(n, a0)[1] - 0.33, 0]));

const head1 = new Text({ text: 'Comoving labels (i, j) stay fixed; proper distances grow with a(t)', fontSize: 22, color: '#ffffff' }).moveTo([0, 3.5, 0]);
const head2 = new Text({ text: 'Identical comoving clocks all show the same cosmic time t', fontSize: 22, color: '#38bdf8' }).moveTo([0, 3.0, 0]);
const rulerText = new Text({ text: 'pink: proper distance D = a(t)·Δχ', fontSize: 20, color: '#f472b6' }).moveTo([4.6, -2.7, 0]);
const barText = new Text({ text: 'a(t)', fontSize: 22, color: '#facc15' }).moveTo([-6.2, -3.3, 0]);
const tick = new Line({ start: [-3.5, -3.55, 0], end: [-3.5, -3.05, 0], color: '#9ca3af', strokeWidth: 2 });
const tickText = new Text({ text: 'a = 1 (today)', fontSize: 18, color: '#9ca3af' }).moveTo([-3.5, -2.8, 0]);

const tr = new ValueTracker(tStart);
let dyn = [];
const draw = () => {
  const t = tr.getValue(), a = aOf(t);
  const ang = Math.PI / 2 - 2 * Math.PI * (t - tStart) / period;
  if (dyn.length) scene.remove(...dyn);
  dyn = nodes.map((n) => {
    const p = pos(n, a);
    return new Line({ start: p, end: [p[0] + 0.14 * Math.cos(ang), p[1] + 0.14 * Math.sin(ang), 0], color: '#38bdf8', strokeWidth: 3 });
  });
  const p0 = pos([0, 1], a), p1 = pos([1, 1], a);
  dyn.push(new Line({ start: [p0[0], p0[1] + 0.32, 0], end: [p1[0], p1[1] + 0.32, 0], color: '#f472b6', strokeWidth: 4 }));
  dyn.push(new Line({ start: [-5.5, -3.3, 0], end: [-5.5 + 2 * a, -3.3, 0], color: '#facc15', strokeWidth: 8 }));
  scene.add(...dyn);
};
const update = () => {
  const a = aOf(tr.getValue());
  nodes.forEach((n, k) => {
    const p = pos(n, a);
    galaxies[k].moveTo(p);
    rings[k].moveTo(p);
    labels[k].moveTo([p[0], p[1] - 0.33, 0]);
  });
  draw();
};
galaxies[7].addUpdater(update);

await scene.play(...rings.map((r) => new FadeIn(r)), ...galaxies.map((g) => new FadeIn(g)), ...labels.map((l) => new FadeIn(l)));
draw();
await scene.play(new FadeIn(head1), new FadeIn(head2), new FadeIn(rulerText), new FadeIn(barText), new FadeIn(tick), new FadeIn(tickText));
await scene.play(tr.animateTo(tEnd, { duration: 10, rateFunc: linear }));
galaxies[7].clearUpdaters();
tr.setValue(tEnd);
update();
await scene.wait(1.5);
```

**Fig. 2** Comoving grid of galaxies in a matter-dominated universe, $a\propto t^{2/3}$. The coordinate labels $(i,j)$ stay fixed while the proper separations grow with $a(t)$. The clock rings keep their size because bound systems do not expand. All clock hands turn in step: every comoving clock shows the same cosmic time $t$.

## Special cases

**Flat universe ($k=0$):**

$$
ds^2=-\mechanical{c}^2dt^2+a^2(t)\left(d\mechanical{r}^2+\mechanical{r}^2d\mechanical{\theta}^2+\mechanical{r}^2\sin^2\mechanical{\theta}\,d\mechanical{\phi}^2\right)
$$

This is a spatially flat universe, which agrees with current observations.

**Static universe ($a(t)=1$ at all times):**

$$
ds^2=-\mechanical{c}^2dt^2+\frac{1}{1-k\mechanical{r}^2}d\mechanical{r}^2+\mechanical{r}^2d\mechanical{\theta}^2+\mechanical{r}^2\sin^2\mechanical{\theta}\,d\mechanical{\phi}^2
$$

This is a static (non-expanding) universe. It requires $\dot a=0$ at all times, not only $a=1$ at one instant. With nonzero matter density, the Friedmann equations allow this only with a cosmological constant $\Lambda$ and $k>0$ (the Einstein static universe). Thus it is not a general special case of the FLRW solutions.

**Small scales or short times:**

Locally (for example, near Earth), the metric reduces to the Minkowski metric of special relativity:

$$
ds^2=-\mechanical{c}^2dt^2+d\mechanical{x}^2+d\mechanical{y}^2+d\mechanical{z}^2
$$

## Relation to Cosmic Relativity

Cosmic Relativity identifies the FLRW cosmic time $t$ with a universal absolute time. The source makes three connected claims:

- The time coordinate of the FLRW metric is a globally synchronised clock, and the falling CMB temperature shows it everywhere ([[01.08 The Universal Clock of Cosmic Relativity]]).
- This global time gives a definite order to spatially separated events, so simultaneity is absolute. The author uses this order to argue for a local, causal account of quantum correlations ([[15.00 Relativity and Quantum Entanglement]]).
- The matter-filled universe, not an abstract space or an ether, is the physical reference for motion and time ([[16.03 Physical Absolute Space and Absolute Time]]).

Standard cosmology agrees with part of this. The comoving galaxies and the CMB rest frame do define a preferred state of motion, and cosmic time is the proper time of the comoving observers. Motion relative to this state gives the time dilation of the previous section.

Standard cosmology does not take two further steps. First, the preferred slicing comes from the state of the matter, not from the local laws: near any event, the laws keep their Lorentz invariance, and the Minkowski limit above applies. Second, cosmic time is exact only in the idealised homogeneous model. In the real, lumpy universe it is an approximate coordinate, and it does not by itself give an operational synchronisation of arbitrary separated clocks. A claim that cosmic time refutes special relativity must therefore give a local clock comparison whose result differs from the prediction of general relativity with matter.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $s$ | $\unit{m}$ | Spacetime interval | Interval between two nearby events in the FLRW line element. |
| $\mechanical{c}$ | $\unit{m/s}$ | Speed of light | Speed in the temporal part of the metric. |
| $t,t_0$ | $\unit{s}$ | Cosmic time | Time coordinate of comoving observers; $t_0$ is the present time. |
| $\tau$ | $\unit{s}$ | Proper time | Time that the observer's own clock shows. |
| $a,a_0$ | $1$ | Scale factor | Relative size of space at time $t$; $a_0=1$ today. |
| $k$ | $\unit{m^{-2}}$ | Curvature constant | Sign and size of the spatial curvature. |
| $\mechanical{r}$ | $\unit{m}$ | Comoving radial coordinate | Radial label that stays fixed for a comoving galaxy. |
| $\mechanical{\theta},\mechanical{\phi}$ | $\unit{rad}$ | Angular coordinates | Polar and azimuthal angles. |
| $\mechanical{\chi}$ | $\unit{m}$ | Comoving separation | Separation of two galaxies in comoving coordinates. |
| $\mechanical{D}$ | $\unit{m}$ | Proper distance | Distance between two galaxies at one cosmic time. |
| $H,H_0$ | $\unit{s^{-1}}$ | Hubble parameter | Expansion rate $\dot a/a$; $H_0$ is the present value. |
| $\mechanical{G}$ | $\unit{m^3\,kg^{-1}\,s^{-2}}$ | Gravitational constant | Coupling of mass density to expansion. |
| $\mechanical{\rho}$ | $\unit{kg/m^3}$ | Mass density | Energy density of the cosmic content divided by $\mechanical{c}^2$. |
| $\Lambda$ | $\unit{m^{-2}}$ | Cosmological constant | Constant term that gives de Sitter expansion. |
| $\mechanical{v}_\mathrm{p}$ | $\unit{m/s}$ | Peculiar speed | Speed relative to the local comoving galaxies. |
| $\mechanical{x},\mechanical{y},\mechanical{z}$ | $\unit{m}$ | Cartesian coordinates | Local spatial coordinates of the Minkowski limit. |

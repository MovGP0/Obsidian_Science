---
title: "Conservation of Linear Momentum"
---

> [!TLDR]
> The internal forces of a system cancel in pairs, so only external forces change the total linear momentum. If the net external force is zero, the total momentum stays constant.

Newton's second law relates the net force on a body to the rate of change of its momentum:

$$
\mechanical{\mathbf{F}} = \frac{d\mechanical{\mathbf{P}}}{dt}
$$

This note shows two ways to get the conservation law from this starting point: with Newton's laws (forces cancel in pairs) and with the Lagrangian (a coordinate that does not occur in the Lagrangian).

## Using Newton's laws

> [!note]
> Newton assumes instant forces (not limited by the *speed of light* $c$).

A force is defined as a change in momentum:

$$
\mechanical{F} = \frac{d}{dt}\mechanical{p}
$$

Consider $n$ particles. Let $\mechanical{\vec F}_{ij}$ be the force on particle $i$ by particle $j$ (an internal force), and let $\mechanical{\vec F}_i^{(e)}$ be the external force on particle $i$.

**Action–reaction**

Each action has an equal reaction. The force on particle $i$ by particle $j$ and the force on particle $j$ by particle $i$ have the same magnitude and opposite directions:

$$
\mechanical{\vec{F}}_{ij} = -\mechanical{\vec{F}}_{ji} \quad \forall i,j.
$$

In matrix notation, write $\mechanical{F}^{\alpha}$ for the $n\times n$ matrix with the entries $\mechanical{F}^{\alpha}_{ij}$, the $\alpha$-component ($\alpha = x, y, z$) of $\mechanical{\vec F}_{ij}$. Then

$$
\mechanical{F}^{\alpha} = -\left(\mechanical{F}^{\alpha}\right)^{T}.
$$

**No self-force**

A particle does not exert a force on itself:

$$
\mechanical{\vec{F}}_{ii} = 0
$$

This follows from the third law with $j = i$. Swapping the two indices of $\mechanical{\vec F}_{ii}$ gives the same force, so

$$
\mechanical{\vec{F}}_{{\color{brown} i}i} = -\mechanical{\vec{F}}_{i{\color{brown} i}}
$$

and a vector that is equal to its own negative is zero.

> [!note]
> For each component $\alpha$, the internal forces build a [[Symmetrization and Antisymmetrization|skew-symmetric matrix]]. The diagonal of a skew-symmetric matrix is zero, which is the "no self-force" rule.

**Sum of the internal forces**

If we sum all the internal forces (the changes of momenta that they cause) over all the particles, we get

$$
\sum_{i=1}^n \mechanical{\vec F}_{i}^{(\mathrm{int})} = \sum_{i=1}^n \sum_{j=1}^n \mechanical{\vec F}_{ij} = 0
$$

because the action–reaction pairs cancel each other. The sum of all entries of a skew-symmetric matrix is zero.

**Total momentum**

The total momentum is $\mechanical{\vec P} = \sum_i \mechanical{\vec p}_i$. Add Newton's second law for all particles:

$$
\frac{d\mechanical{\vec P}}{dt}
= \sum_{i=1}^n \frac{d\mechanical{\vec p}_i}{dt}
= \sum_{i=1}^n \mechanical{\vec F}_i^{(e)} + \sum_{i=1}^n \sum_{j=1}^n \mechanical{\vec F}_{ij}
= \sum_{i=1}^n \mechanical{\vec F}_i^{(e)}.
$$

Only the external forces change the total momentum. If the net external force is zero, then

$$
\mechanical{\vec P} = \sum_{i=1}^n \mechanical{m}_i \mechanical{\vec v}_i = \text{constant}.
$$

The law applies to each component separately. For example, if only vertical external forces act, $\mechanical{P}_x$ is conserved even when $\mechanical{P}_z$ changes. See also [[05.03 Total Momentum]].

## Using the Lagrangian

The [[Lagrange Equation|Lagrangian]] is

$$
\energy{L} = \energy{T} - \energy{V}.
$$

Assume that the potential energy does not change when the whole system moves along $x$. Then the coordinate $x$ does not occur in $\energy{L}$, and $x$ is a **cyclic coordinate**:

$$
\frac{\partial \energy{L}}{\partial x} = 0.
$$

The [[Euler-Lagrange equation]] for $x$ is

$$
\frac{d}{dt}\left(\frac{\partial \energy{L}}{\partial \dot x}\right) - \frac{\partial \energy{L}}{\partial x} = 0.
$$

With $\partial\energy{L}/\partial x = 0$, the first term must also be zero:

$$
\frac{d}{dt}\left(\frac{\partial \energy{L}}{\partial \dot x}\right) = 0
\quad\Rightarrow\quad
\mechanical{p}_x = \frac{\partial \energy{L}}{\partial \dot x} = \text{constant}.
$$

For particles with $\energy{T} = \sum_i \tfrac12 \mechanical{m}_i \dot x_i^2 + \dots$, the conjugate momentum of a common shift $x$ is $\mechanical{p}_x = \sum_i \mechanical{m}_i \dot x_i = \mechanical{P}_x$, the total momentum in $x$. Thus translation symmetry (the Lagrangian does not change under a shift) gives momentum conservation. This is a special case of [[Noethers Theorem]].

## Example: a one-dimensional collision

A cart with mass $\mechanical{m}_1 = \quantity{2}{kg}$ moves at $\mechanical{v}_1 = \quantity{3}{m\,s^{-1}}$ and hits a cart with mass $\mechanical{m}_2 = \quantity{1}{kg}$ at rest. The track is horizontal and friction is negligible, so the net external force along the track is zero. During the collision, the carts push on each other with equal and opposite forces.

**Perfectly inelastic collision.** The carts stick together and move with a common velocity $\mechanical{v}_f$. Momentum before equals momentum after:

$$
\mechanical{m}_1 \mechanical{v}_1 = (\mechanical{m}_1 + \mechanical{m}_2)\,\mechanical{v}_f
\quad\Rightarrow\quad
\mechanical{v}_f = \frac{2 \cdot 3}{2 + 1}\,\unit{m\,s^{-1}} = \quantity{2}{m\,s^{-1}}.
$$

The total momentum is $\quantity{6}{kg\,m\,s^{-1}}$ before and after. The kinetic energy falls from $\quantity{9}{J}$ to $\quantity{6}{J}$; the collision converts $\quantity{3}{J}$ to heat and deformation. Momentum is conserved, but kinetic energy is not.

**Elastic collision.** If the carts bounce without loss of kinetic energy, momentum and energy conservation together give

$$
\mechanical{v}_1' = \frac{\mechanical{m}_1 - \mechanical{m}_2}{\mechanical{m}_1 + \mechanical{m}_2}\,\mechanical{v}_1 = \quantity{1}{m\,s^{-1}},
\qquad
\mechanical{v}_2' = \frac{2\mechanical{m}_1}{\mechanical{m}_1 + \mechanical{m}_2}\,\mechanical{v}_1 = \quantity{4}{m\,s^{-1}}.
$$

The momenta change from $(6, 0)$ to $(2, 4)\,\unit{kg\,m\,s^{-1}}$, and the sum stays $\quantity{6}{kg\,m\,s^{-1}}$. See [[05.04 Elastic and Inelastic Collisions in One Dimension]] for the general derivation.

```manim
const { Line, Rectangle, Text, DecimalNumber, ValueTracker, FadeIn, Create, linear } = manim;

// Elastic collision: m1 = 2 kg at 3 m/s hits m2 = 1 kg at rest (1 scene unit = 1 m).
const m1 = 2, m2 = 1, u1 = 3;
const v1 = (m1 - m2) / (m1 + m2) * u1, v2 = 2 * m1 / (m1 + m2) * u1;
const w1 = 1.2, w2 = 0.9, x10 = -5.5, x20 = -0.5, yT = -2.2;
const tc = (x20 - w2 / 2 - (x10 + w1 / 2)) / u1;
const c1 = (t) => t < tc ? x10 + u1 * t : x10 + u1 * tc + v1 * (t - tc);
const c2 = (t) => t < tc ? x20 : x20 + v2 * (t - tc);
const p1 = (t) => m1 * (t < tc ? u1 : v1);
const p2 = (t) => m2 * (t < tc ? 0 : v2);
const T = tc + 1.3;

const track = new Line({ start: [-6.6, yT, 0], end: [6.6, yT, 0], color: '#aaaaaa', strokeWidth: 3 });
const cart1 = new Rectangle({ width: w1, height: 0.8, color: '#58c4dd', fillOpacity: 0.5 }).moveTo([x10, yT + 0.4, 0]);
const cart2 = new Rectangle({ width: w2, height: 0.6, color: '#fc6255', fillOpacity: 0.5 }).moveTo([x20, yT + 0.3, 0]);
const lab1 = new Text({ text: 'm₁ = 2 kg', fontSize: 22, color: '#58c4dd' });
const lab2 = new Text({ text: 'm₂ = 1 kg', fontSize: 22, color: '#fc6255' });

// Readout rows: label, number, bar (bar length 0.6 unit per kg·m/s).
const rows = [
  { name: 'p₁', f: p1, color: '#58c4dd', y: 3.0 },
  { name: 'p₂', f: p2, color: '#fc6255', y: 2.2 },
  { name: 'p₁ + p₂', f: (t) => p1(t) + p2(t), color: '#ffff00', y: 1.4 },
];
const x0 = -1.5, k = 0.6;
const tracker = new ValueTracker(0);
const extras = [];
for (const r of rows) {
  const name = new Text({ text: r.name, fontSize: 26, color: r.color }).moveTo([-5.2, r.y, 0]);
  const num = new DecimalNumber({ value: r.f(0), numDecimalPlaces: 1, fontSize: 30, color: r.color }).moveTo([-3.0, r.y, 0]);
  const bar = new Rectangle({ width: Math.max(k * r.f(0), 0.01), height: 0.35, color: r.color, fillOpacity: 0.6 })
    .moveTo([x0 + Math.max(k * r.f(0), 0.01) / 2, r.y, 0]);
  num.addUpdater((m) => { m.setValue(r.f(tracker.getValue())); });
  bar.addUpdater((m) => {
    const w = Math.max(k * r.f(tracker.getValue()), 0.01);
    m.become(new Rectangle({ width: w, height: 0.35, color: r.color, fillOpacity: 0.6 }).moveTo([x0 + w / 2, r.y, 0]));
  });
  extras.push(name, num, bar);
}
const unit = new Text({ text: 'momentum in kg·m/s', fontSize: 20, color: '#bbbbbb' }).moveTo([-3.6, 3.7, 0]);
const axis0 = new Line({ start: [x0, 0.9, 0], end: [x0, 3.4, 0], color: '#888888', strokeWidth: 2 });

cart1.addUpdater((m) => { m.moveTo([c1(tracker.getValue()), yT + 0.4, 0]); });
cart2.addUpdater((m) => { m.moveTo([c2(tracker.getValue()), yT + 0.3, 0]); });
lab1.addUpdater((m) => { m.moveTo([c1(tracker.getValue()), yT + 1.15, 0]); });
lab2.addUpdater((m) => { m.moveTo([c2(tracker.getValue()), yT + 0.95, 0]); });

await scene.play(new Create(track, { duration: 0.6 }));
await scene.play(new FadeIn(cart1), new FadeIn(cart2), new FadeIn(lab1), new FadeIn(lab2),
  new FadeIn(unit), new FadeIn(axis0), ...extras.map((e) => new FadeIn(e)));
await scene.wait(0.5);
await scene.play(tracker.animateTo(T, { duration: 8, rateFunc: linear }));
for (const e of [cart1, cart2, lab1, lab2, ...extras]) e.clearUpdaters();
const note = new Text({ text: 'p₁ and p₂ jump at the impact; the total stays 6 kg·m/s', fontSize: 24, color: '#ffff00' }).moveTo([0, 0.2, 0]);
await scene.play(new FadeIn(note));
await scene.wait(2);
```

**Fig. 1** Elastic collision of a $\quantity{2}{kg}$ cart at $\quantity{3}{m\,s^{-1}}$ with a $\quantity{1}{kg}$ cart at rest, in slow motion. The bars show the momenta $\mechanical{p}_1$, $\mechanical{p}_2$ and their sum. At the impact, $\mechanical{p}_1$ falls from 6 to $\quantity{2}{kg\,m\,s^{-1}}$ and $\mechanical{p}_2$ rises from 0 to $\quantity{4}{kg\,m\,s^{-1}}$; the total does not change.

> [!note]
> In Newtonian physics, there is one momentum conservation law for each direction of space and one energy conservation law for time:
> - 3 laws of linear momentum conservation, one for each direction of space (translation symmetry in space)
> - 1 law of energy conservation (translation symmetry in time)
>
> In *Relativity Theory*, energy and momentum become the four components of one energy–momentum four-vector, and the four laws become a single conservation law for this four-vector.

> [!note]
> In Newtonian mechanics, for every object in a system, we need both the position of an object $(x, y, z)$ and the velocities $(\dot{x}, \dot{y}, \dot{z})$ at time $t$ to describe a system fully.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\mathbf F},\mechanical{F}$ | $\unit{N}$ | Force | The net force on a body. |
| $\mechanical{\vec F}_{ij},\mechanical{F}^{\alpha}_{ij}$ | $\unit{N}$ | Internal force | The force on particle $i$ by particle $j$ and its $\alpha$-component. |
| $\mechanical{\vec F}_i^{(e)}$ | $\unit{N}$ | External force | The force on particle $i$ from outside the system. |
| $\mechanical{\vec F}_i^{(\mathrm{int})}$ | $\unit{N}$ | Net internal force | The sum of the internal forces on particle $i$. |
| $\mechanical{\mathbf P},\mechanical{\vec P},\mechanical{P}_x,\mechanical{P}_z$ | $\unit{kg\,m\,s^{-1}}$ | Total momentum | The sum of the momenta of all particles and its components. |
| $\mechanical{p},\mechanical{\vec p}_i,\mechanical{p}_1,\mechanical{p}_2$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | The momentum of one body or particle. |
| $\mechanical{p}_x$ | $\unit{kg\,m\,s^{-1}}$ | Conjugate momentum | The momentum conjugate to the cyclic coordinate $x$. |
| $\mechanical{m}_i,\mechanical{m}_1,\mechanical{m}_2$ | $\unit{kg}$ | Mass | The mass of a particle or cart. |
| $\mechanical{\vec v}_i,\mechanical{v}_1,\mechanical{v}_1',\mechanical{v}_2',\mechanical{v}_f$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of a particle or cart before or after the collision. |
| $x,y,z$ | $\unit{m}$ | Position coordinates | The Cartesian coordinates of a particle or of the whole system. |
| $\dot x,\dot y,\dot z$ | $\unit{m\,s^{-1}}$ | Velocity components | The time derivatives of the coordinates. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | The difference of kinetic and potential energy. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The energy of motion of the system. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | The energy of position of the system. |
| $c$ | $\unit{m\,s^{-1}}$ | Speed of light | The upper speed limit for signals in relativity. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

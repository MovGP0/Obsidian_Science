---
title: "Generalized coordinates and the Hamiltonian"
---

> [!TLDR]
> Project forces onto independent coordinates to get Lagrange’s equations, then use the Legendre transform to get the Hamiltonian and Hamilton’s equations. Examples are the spring, the elastic pendulum, cyclic coordinates, and the harmonic oscillator in phase space.

## Worked lecture material

These notes follow one path: start from Newton’s law in Cartesian coordinates, change to coordinates that fit the problem, derive Lagrange’s equations in general, and then change from velocities to momenta to obtain the Hamiltonian form.

##### Spring and general Cartesian motion

For the spring,

$$
\energy{L}(\mechanical{x},\mechanical{\dot x})
=\tfrac12\mechanical{m}\mechanical{\dot x}^2-\tfrac12\mechanical{k}\mechanical{x}^2.
$$

Its position derivative is $-\mechanical{k}\mechanical{x}$, its velocity derivative is $\mechanical{m}\mechanical{\dot x}$, and the time derivative of the latter is $\mechanical{m}\mechanical{\ddot x}$. Substitution gives $-\mechanical{k}\mechanical{x}-\mechanical{m}\mechanical{\ddot x}=0$. For an arbitrary position potential, the same calculation gives $\mechanical{m}\mechanical{\ddot x}=-\mathrm d\energy{U}/\mathrm d\mechanical{x}$.

In three Cartesian dimensions,

$$
\energy{L}
=\frac{\mechanical{m}}2
(\mechanical{\dot x}^2+\mechanical{\dot y}^2+\mechanical{\dot z}^2)
-\energy{U}(\mechanical{x},\mechanical{y},\mechanical{z}).
$$

Apply an Euler–Lagrange equation to each component.

$$
\mechanical{m}\mechanical{\ddot x}=-\frac{\partial\energy{U}}{\partial\mechanical{x}}=\mechanical{F}_x,
\qquad
\mechanical{m}\mechanical{\ddot y}=-\frac{\partial\energy{U}}{\partial\mechanical{y}}=\mechanical{F}_y,
\qquad
\mechanical{m}\mechanical{\ddot z}=-\frac{\partial\energy{U}}{\partial\mechanical{z}}=\mechanical{F}_z.
$$

In the Cartesian case, Lagrange’s equations are Newton’s second law. Their advantage shows only when we change to other coordinates. As a first step, write the position in polar form, $\mechanical{\vec r}=\mechanical{r}\hat r$. Its velocity is $\mechanical{\vec v}=\mechanical{\dot r}\hat r+\mechanical{r}\,\mathrm d\hat r/\mathrm dt$.

##### Polar basis derivatives

The tangential unit vector is the radial direction rotated by $\pi/2$.

$$
\hat\theta=\cos(\mechanical{\theta}+\pi/2)\hat x+\sin(\mechanical{\theta}+\pi/2)\hat y
=-\sin\mechanical{\theta}\,\hat x+\cos\mechanical{\theta}\,\hat y.
$$

Differentiating the unit vectors gives $\mathrm d\hat r/\mathrm dt=\dot{\mechanical{\theta}}\hat\theta$ and $\mathrm d\hat\theta/\mathrm dt=-\dot{\mechanical{\theta}}\hat r$. Thus $\mechanical{\vec v}=\mechanical{\dot r}\hat r+\mechanical{r}\dot{\mechanical{\theta}}\hat\theta$ and $\mechanical{v}^2=\mechanical{\dot r}^2+\mechanical{r}^2\dot{\mechanical{\theta}}^2$.

##### Elastic pendulum

Define $\mechanical{\theta}$ from the downward vertical. For a fixed length $\mechanical{\ell}$ there is one degree of freedom. With Cartesian horizontal and downward coordinates $\mechanical{x}=\mechanical{\ell}\sin\mechanical{\theta}$ and $\mechanical{y}=\mechanical{\ell}\cos\mechanical{\theta}$, differentiation gives $\mechanical{v}^2=\mechanical{\ell}^2\dot{\mechanical{\theta}}^2$.

The elastic pendulum replaces the rigid rod with a spring. It also has an independent radial displacement, so it has two degrees of freedom. In its equations, $\mechanical{x}$ denotes extension from the unstretched length $\mechanical{\ell}$, so $\mechanical{r}=\mechanical{\ell}+\mechanical{x}$. The polar result above gives the speed squared $\mechanical{\dot x}^2+(\mechanical{\ell}+\mechanical{x})^2\dot{\mechanical{\theta}}^2$. The energies are

$$
\begin{aligned}
\energy{T}&=\tfrac12\mechanical{m}
[\mechanical{\dot x}^2+(\mechanical{\ell}+\mechanical{x})^2\dot{\mechanical{\theta}}^2],\\
\energy{U}
&=-\mechanical{m}\mechanical{g}(\mechanical{\ell}+\mechanical{x})\cos\mechanical{\theta}
+\tfrac12\mechanical{k}\mechanical{x}^2.
\end{aligned}
$$

Using $\energy{L}=\energy{T}-\energy{U}$, the two Euler–Lagrange equations give

$$
\begin{aligned}
\mechanical{m}\mechanical{\ddot x}
&=\mechanical{m}(\mechanical{\ell}+\mechanical{x})\dot{\mechanical{\theta}}^2
+\mechanical{m}\mechanical{g}\cos\mechanical{\theta}-\mechanical{k}\mechanical{x},\\
\frac{\mathrm d}{\mathrm dt}
[\mechanical{m}(\mechanical{\ell}+\mechanical{x})^2\dot{\mechanical{\theta}}]
&=-\mechanical{m}\mechanical{g}(\mechanical{\ell}+\mechanical{x})\sin\mechanical{\theta}.
\end{aligned}
$$

Read the terms physically. The radial equation contains the centrifugal term $\mechanical{m}(\mechanical{\ell}+\mechanical{x})\dot{\mechanical{\theta}}^2$, the radial part of gravity, and the spring force. The angular equation says that the torque of gravity changes the angular momentum about the pivot. The two equations are coupled: the swing stretches the spring, and the stretch changes the swing.

```manim
const { Axes, Dot, Line, Text, TracedPath, Create, FadeIn, ValueTracker, linear } = manim;

// Elastic pendulum: l = 1 m, g = 9.81 m/s^2, k/m = 3g, so the radial frequency is twice the swing frequency.
const g = 9.81, l = 1.0, s = 3 * g, h = 0.005, T = 15;
const rhs = (y) => [y[2], y[3], (l + y[0]) * y[3] ** 2 + g * Math.cos(y[1]) - s * y[0], (-g * Math.sin(y[1]) - 2 * y[2] * y[3]) / (l + y[0])];
let y = [1 / 3 + 0.15, 0.1, 0, 0];
const samples = [y.slice()];
for (let i = 1; i <= T / h; i++) {
  const k1 = rhs(y);
  const k2 = rhs(y.map((v, j) => v + h / 2 * k1[j]));
  const k3 = rhs(y.map((v, j) => v + h / 2 * k2[j]));
  const k4 = rhs(y.map((v, j) => v + h * k3[j]));
  y = y.map((v, j) => v + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]));
  if (i % 4 === 0) samples.push(y.slice());
}
const state = (t) => samples[Math.min(samples.length - 1, Math.round(t / (4 * h)))];

// Left: the pendulum. Right: the point (theta, x) in configuration space.
const P = [-4.2, 2.6, 0], sc = 2.4;
const bobPos = (st) => [P[0] + sc * (l + st[0]) * Math.sin(st[1]), P[1] - sc * (l + st[0]) * Math.cos(st[1]), 0];
// Zigzag corner i (0..n) of the spring between the pivot and the bob.
const n = 12;
function corner(st, i) {
  const e = bobPos(st), dx = e[0] - P[0], dy = e[1] - P[1], len = Math.hypot(dx, dy);
  const side = (i === 0 || i === n) ? 0 : (i % 2 ? 0.12 : -0.12);
  return [P[0] + i / n * dx - side * dy / len, P[1] + i / n * dy + side * dx / len, 0];
}

const t = new ValueTracker(0);
const ceiling = new Line({ start: [P[0] - 0.8, P[1], 0], end: [P[0] + 0.8, P[1], 0], color: '#aaaaaa', strokeWidth: 4 });
const coils = [];
for (let i = 0; i < n; i++) {
  const seg = new Line({ start: corner(state(0), i), end: corner(state(0), i + 1), color: '#58c4dd', strokeWidth: 3 });
  seg.addUpdater((m) => {
    const st = state(t.getValue());
    m.become(new Line({ start: corner(st, i), end: corner(st, i + 1), color: '#58c4dd', strokeWidth: 3 }));
  });
  coils.push(seg);
}
scene.add(...coils);
const bob = new Dot({ point: bobPos(state(0)), radius: 0.16, color: '#ffcc00' });
bob.addUpdater((m) => { m.moveTo(bobPos(state(t.getValue()))); });

const axes = new Axes({ xRange: [-0.25, 0.25, 0.1], yRange: [-0.2, 0.2, 0.1], xLength: 6, yLength: 5, tips: false }).shift([2.6, -0.3, 0]);
const thLab = new Text({ text: 'θ (rad)', fontSize: 24 }).moveTo(axes.c2p(0.21, -0.03));
const xLab = new Text({ text: 'Δx (m)', fontSize: 24 }).moveTo(axes.c2p(0.0, 0.225));
const pt = new Dot({ point: axes.c2p(state(0)[1], state(0)[0] - 1 / 3), radius: 0.08, color: '#fc6255' });
pt.addUpdater((m) => { const st = state(t.getValue()); m.moveTo(axes.c2p(st[1], st[0] - 1 / 3)); });
const title = new Text({ text: 'radial bouncing ⇄ angular swinging', fontSize: 26 }).moveTo([2.6, 3.4, 0]);

scene.add(ceiling);
await scene.play(new FadeIn(bob), new Create(axes), new FadeIn(thLab), new FadeIn(xLab), new FadeIn(title));
scene.add(pt);
const trace = new TracedPath(pt, { strokeColor: '#fc6255', strokeWidth: 2, minDistanceToNewPoint: 0.01 });
scene.add(trace);
await scene.play(t.animateTo(T, { duration: T, rateFunc: linear }));
coils.forEach((c) => c.clearUpdaters());
bob.clearUpdaters();
pt.clearUpdaters();
trace.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** Elastic pendulum with $\mechanical{\ell}=\quantity{1}{m}$ and $\mechanical{k}/\mechanical{m}=3\mechanical{g}/\mechanical{\ell}$, so the radial frequency is twice the swing frequency. It starts with $\mechanical{x}=\quantity{0.48}{m}$ (the equilibrium extension is $\quantity{0.33}{m}$) and $\mechanical{\theta}=\quantity{0.1}{rad}$. The red point traces the configuration $(\mechanical{\theta},\Delta\mechanical{x})$, where $\Delta\mechanical{x}=\mechanical{x}-\mechanical{\ell}/3$ is the extension measured from equilibrium. Over about $\quantity{8}{s}$ the radial oscillation almost disappears and the swing grows, and then the energy flows back.

##### Generalized coordinates and kinetic energy

Let $q_1,\ldots,q_n$ be independent generalized coordinates for the degrees of freedom. When taking partial derivatives of the Lagrangian, treat the coordinates $q_j$ and generalized velocities $\dot q_j$ as independent arguments. For particles with $\mechanical{\vec r}_i=\mechanical{\vec r}_i(q_1,\ldots,q_n)$,

$$
\mechanical{\dot{\vec r}}_i
=\sum_j\frac{\partial\mechanical{\vec r}_i}{\partial q_j}\dot q_j,
\qquad
\frac{\partial\mechanical{\dot{\vec r}}_i}{\partial\dot q_k}
=\frac{\partial\mechanical{\vec r}_i}{\partial q_k}.
$$

The second identity is called “dot cancellation.” Differentiate the kinetic energy $\energy{T}=\tfrac12\sum_i\mechanical{m}_i(\mechanical{\dot{\vec r}}_i\cdot\mechanical{\dot{\vec r}}_i)$ with respect to $\dot q_k$.

$$
\frac{\partial\energy{T}}{\partial\dot q_k}
=\sum_i\mechanical{m}_i\mechanical{\dot{\vec r}}_i\cdot
\frac{\partial\mechanical{\dot{\vec r}}_i}{\partial\dot q_k}
=\sum_i\mechanical{\vec p}_i\cdot
\frac{\partial\mechanical{\vec r}_i}{\partial q_k}.
$$

Take the time derivative and apply the product rule.

$$
\frac{\mathrm d}{\mathrm dt}
\left(\frac{\partial\energy{T}}{\partial\dot q_k}\right)
=\sum_i\left[
\mechanical{\dot{\vec p}}_i\cdot\frac{\partial\mechanical{\vec r}_i}{\partial q_k}
+\mechanical{\vec p}_i\cdot
\frac{\mathrm d}{\mathrm dt}\left(\frac{\partial\mechanical{\vec r}_i}{\partial q_k}\right)
\right].
$$

Subtract the second sum. The result is $\sum_i\mechanical{\vec F}_i\cdot\partial\mechanical{\vec r}_i/\partial q_k$, the force combination associated with $q_k$.

##### Generalized force and Lagrange’s equation

The second sum in the product rule of [[#Generalized coordinates and kinetic energy|the section on generalized coordinates and kinetic energy]] is a derivative of $\energy{T}$. For the smooth coordinate transformation, differentiation gives

$$
\frac{\mathrm d}{\mathrm dt}\left(\frac{\partial\mechanical{\vec r}_i}{\partial q_k}\right)
=\frac{\partial\mechanical{\dot{\vec r}}_i}{\partial q_k},
\qquad
\frac{\partial\energy{T}}{\partial q_k}
=\sum_i\mechanical{\vec p}_i\cdot
\frac{\partial\mechanical{\dot{\vec r}}_i}{\partial q_k}.
$$

Writing the projected force as $Q_k$,

$$
\frac{\mathrm d}{\mathrm dt}
\left(\frac{\partial\energy{T}}{\partial\dot q_k}\right)
-\frac{\partial\energy{T}}{\partial q_k}
=Q_k=\sum_i\mechanical{\vec F}_i\cdot
\frac{\partial\mechanical{\vec r}_i}{\partial q_k}.
$$

For a force derived from a position potential $\energy{U}(q_1,\ldots,q_n)$, $Q_k=-\partial\energy{U}/\partial q_k$. Inserting $\energy{L}=\energy{T}-\energy{U}$ gives

$$
\frac{\mathrm d}{\mathrm dt}\left(\frac{\partial\energy{L}}{\partial\dot q_k}\right)
-\frac{\partial\energy{L}}{\partial q_k}=0.
$$

The same derivation, with time-dependent coordinates included, is in [[10.03 Derivation of Lagrange's Equations]].

##### Cyclic coordinates

A coordinate is ignorable, or cyclic, if $\partial\energy{L}/\partial q_k=0$. Then the corresponding generalized momentum $\partial\energy{L}/\partial\dot q_k$ is constant.

For motion in a uniform gravitational field with $\mechanical{z}$ increasing upward,

$$
\energy{L}
=\tfrac12\mechanical{m}(\mechanical{\dot x}^2+\mechanical{\dot y}^2+\mechanical{\dot z}^2)
-\mechanical{m}\mechanical{g}\mechanical{z}.
$$

The cyclic coordinates are $\mechanical{x}$ and $\mechanical{y}$. Their velocity derivatives of the Lagrangian are $\mechanical{m}\mechanical{\dot x}$ and $\mechanical{m}\mechanical{\dot y}$, respectively. Thus the horizontal momentum is conserved, as expected when gravity acts only vertically.

##### Cyclic coordinates in cylindrical motion

The purely kinetic cylindrical Lagrangian is

$$
\energy{L}
=\tfrac12\mechanical{m}(\mechanical{\dot r}^2
+\mechanical{r}^2\dot{\mechanical{\theta}}^2+\mechanical{\dot z}^2).
$$

Neither $\mechanical{\theta}$ nor $\mechanical{z}$ occurs explicitly. Their conjugate momenta $\partial\energy{L}/\partial\dot{\mechanical{\theta}}=\mechanical{m}\mechanical{r}^2\dot{\mechanical{\theta}}=\mechanical{L}_z$ and $\partial\energy{L}/\partial\mechanical{\dot z}=\mechanical{m}\mechanical{\dot z}$ are constants of the motion.

##### Kinetic energy as a quadratic form

For a time-independent coordinate transformation, substitute $\mechanical{\dot{\vec r}}_i=\sum_l(\partial\mechanical{\vec r}_i/\partial q_l)\dot q_l$ into the Cartesian kinetic energy. Then

$$
\energy{T}=\tfrac12\sum_{l,j}A_{lj}\dot q_l\dot q_j,
\qquad
A_{lj}=\sum_i\mechanical{m}_i
\frac{\partial\mechanical{\vec r}_i}{\partial q_l}\cdot
\frac{\partial\mechanical{\vec r}_i}{\partial q_j}.
$$

The dot product makes $A_{lj}=A_{jl}$. In an example with three degrees of freedom, differentiation with respect to $\dot q_2$ picks out the four off-diagonal terms involving $\dot q_2$ and the diagonal term proportional to $\dot q_2^2$.

$$
\begin{aligned}
\frac{\partial\energy{T}}{\partial\dot q_2}
&=\tfrac12[(A_{21}+A_{12})\dot q_1+2A_{22}\dot q_2
+(A_{32}+A_{23})\dot q_3]\\
&=A_{12}\dot q_1+A_{22}\dot q_2+A_{23}\dot q_3.
\end{aligned}
$$

In general only terms with $l=k$ or $j=k$ survive. The two contributions are equal by symmetry, giving $\partial\energy{T}/\partial\dot q_k=\sum_l A_{lk}\dot q_l$. Multiply by $\dot q_k$ and sum:

$$
\sum_k\dot q_k\frac{\partial\energy{T}}{\partial\dot q_k}=\sum_{k,l}A_{lk}\dot q_l\dot q_k=2\energy{T}.
$$

This is Euler’s theorem for a function that is homogeneous of degree two. It is used for the energy below.

##### Hamiltonian and conservation of energy

Define the canonically conjugate momentum $p_k=\partial\energy{L}/\partial\dot q_k$. For a velocity-independent potential and the quadratic kinetic energy above, $p_k=\sum_l A_{lk}\dot q_l$. The Hamiltonian is

$$
\energy{H}=\sum_k\dot q_kp_k-\energy{L}.
$$

**Energy theorem.** Differentiate $\energy{H}$ along the motion. Use the product rule on $\dot q_kp_k$ and the chain rule on $\energy{L}(q,\dot q,t)$:

$$
\frac{\mathrm d\energy{L}}{\mathrm dt}
=\sum_k\left(
\frac{\partial\energy{L}}{\partial q_k}\dot q_k+
\frac{\partial\energy{L}}{\partial\dot q_k}\ddot q_k
\right)
+\frac{\partial\energy{L}}{\partial t}.
$$

The terms $p_k\ddot q_k$ from the product rule cancel the terms in $\ddot q_k$ by the definition of $p_k$. What remains is

$$
\frac{\mathrm d\energy{H}}{\mathrm dt}
=\sum_k\dot q_k\left[
\frac{\mathrm d}{\mathrm dt}\left(\frac{\partial\energy{L}}{\partial\dot q_k}\right)
-\frac{\partial\energy{L}}{\partial q_k}
\right]
-\frac{\partial\energy{L}}{\partial t}
=-\frac{\partial\energy{L}}{\partial t}.
$$

The bracket vanishes by the Euler–Lagrange equations. Thus:

- The Hamiltonian is constant when the Lagrangian has no explicit time dependence.
- For $\energy{L}=\energy{T}-\energy{U}$ with velocity-independent $\energy{U}$ and homogeneous quadratic $\energy{T}$, the sum $\sum_k\dot q_kp_k$ is $2\energy{T}$. Then $\energy{H}=2\energy{T}-(\energy{T}-\energy{U})=\energy{T}+\energy{U}$, the total mechanical energy.

##### Hamilton’s equations

Now regard $\energy{H}$ as a function of $(q,p,t)$, not of $(q,\dot q,t)$. To obtain its partial derivatives, take the differential of the defining expression. The terms in $\mathrm d\dot q_k$ cancel because $p_k=\partial\energy{L}/\partial\dot q_k$, and the Euler–Lagrange equation gives $\partial\energy{L}/\partial q_k=\dot p_k$.

$$
\begin{aligned}
\mathrm d\energy{H}
&=\sum_k\left[
\dot q_k\,\mathrm dp_k+p_k\,\mathrm d\dot q_k
-\frac{\partial\energy{L}}{\partial q_k}\,\mathrm dq_k
-\frac{\partial\energy{L}}{\partial\dot q_k}\,\mathrm d\dot q_k
\right]-\frac{\partial\energy{L}}{\partial t}\,\mathrm dt\\
&=\sum_k(\dot q_k\,\mathrm dp_k-\dot p_k\,\mathrm dq_k)
-\frac{\partial\energy{L}}{\partial t}\,\mathrm dt.
\end{aligned}
$$

Comparing the coefficients of $\mathrm dp_k$ and $\mathrm dq_k$ with those of $\mathrm d\energy{H}(q,p,t)$ gives

$$
\frac{\partial\energy{H}}{\partial p_k}=\dot q_k,
\qquad
\frac{\partial\energy{H}}{\partial q_k}=-\dot p_k.
$$

These are $2n$ first-order equations instead of $n$ second-order equations. The coefficient of $\mathrm dt$ also gives $\partial\energy{H}/\partial t=-\partial\energy{L}/\partial t$, in agreement with the energy theorem.

##### One-dimensional free particle

For $\energy{L}=\tfrac12\mechanical{m}\mechanical{\dot x}^2$, the momentum is $\mechanical{p}_x=\mechanical{m}\mechanical{\dot x}$. Express the Hamiltonian in terms of momentum.

$$
\energy{H}
=\mechanical{p}_x\frac{\mechanical{p}_x}{\mechanical{m}}
-\frac{\mechanical{m}}2\left(\frac{\mechanical{p}_x}{\mechanical{m}}\right)^2
=\frac{\mechanical{p}_x^2}{2\mechanical{m}}.
$$

Hamilton’s equations give $\mechanical{\dot x}=\mechanical{p}_x/\mechanical{m}$ and $\mechanical{\dot p}_x=0$: the momentum is constant.

##### Harmonic oscillator in phase space

Add the spring potential. For $\energy{L}=\tfrac12\mechanical{m}\mechanical{\dot x}^2-\tfrac12\mechanical{k}\mechanical{x}^2$, the momentum is again $\mechanical{p}_x=\mechanical{m}\mechanical{\dot x}$, and the Hamiltonian is the total energy:

$$
\energy{H}(\mechanical{x},\mechanical{p}_x)=\frac{\mechanical{p}_x^2}{2\mechanical{m}}+\tfrac12\mechanical{k}\mechanical{x}^2.
$$

Hamilton’s equations are

$$
\mechanical{\dot x}=\frac{\partial\energy{H}}{\partial\mechanical{p}_x}=\frac{\mechanical{p}_x}{\mechanical{m}},
\qquad
\mechanical{\dot p}_x=-\frac{\partial\energy{H}}{\partial\mechanical{x}}=-\mechanical{k}\mechanical{x}.
$$

Differentiate the first equation and insert the second: $\mechanical{m}\mechanical{\ddot x}=\mechanical{\dot p}_x=-\mechanical{k}\mechanical{x}$. This is the same equation as from the Lagrangian at the start of these notes.

Because $\energy{H}$ is constant, each motion stays on one level curve $\energy{H}(\mechanical{x},\mechanical{p}_x)=\energy{E}$ in the phase plane. These curves are ellipses with semi-axes $\sqrt{2\energy{E}/\mechanical{k}}$ in $\mechanical{x}$ and $\sqrt{2\mechanical{m}\energy{E}}$ in $\mechanical{p}_x$. For $\mechanical{m}=\mechanical{k}=1$ they are circles. The state moves clockwise: for $\mechanical{p}_x>0$ the position increases, and for $\mechanical{x}>0$ the momentum decreases.

```graph
bounds: [-2.6, 2.6, 2.6, -2.6]
height: 520
width: 520
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: circle, def: [[0, 0], 1], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2.5}},
  {type: circle, def: [[0, 0], 1.4142], att: {fixed: true, strokeColor: '#16a34a', strokeWidth: 2.5}},
  {type: circle, def: [[0, 0], 2], att: {fixed: true, strokeColor: '#9333ea', strokeWidth: 2.5}},
  {type: line, def: [[-0.813, 0.601], [-0.601, 0.813]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: line, def: [[0.813, -0.601], [0.601, -0.813]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: line, def: [[-1.106, 0.894], [-0.894, 1.106]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#16a34a', strokeWidth: 3}},
  {type: line, def: [[1.106, -0.894], [0.894, -1.106]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#16a34a', strokeWidth: 3}},
  {type: line, def: [[-1.52, 1.308], [-1.308, 1.52]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9333ea', strokeWidth: 3}},
  {type: line, def: [[1.52, -1.308], [1.308, -1.52]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9333ea', strokeWidth: 3}},
  {type: text, def: [1.55, 2.45, 'E = 0.5'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [1.55, 2.2, 'E = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#16a34a'}},
  {type: text, def: [1.55, 1.95, 'E = 2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#9333ea'}},
  {type: text, def: [2.5, -0.2, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.12, 2.45, 'p'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 2** Phase-plane trajectories of the harmonic oscillator for $\mechanical{m}=\mechanical{k}=1$ (arbitrary units). Each closed curve is a level curve $\energy{H}(\mechanical{x},\mechanical{p}_x)=\energy{E}$ with $\energy{E}=0.5$, $1$, and $2$. The arrows show the flow $\mechanical{\dot x}=\mechanical{p}_x/\mechanical{m}$, $\mechanical{\dot p}_x=-\mechanical{k}\mechanical{x}$, which is clockwise.

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec r}$, $\mechanical{r}$, $\mechanical{\vec r}_i$ | $\unit{m}$ | Position vector and radial distance | The displacement of a particle from the origin and its magnitude. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Cartesian coordinates or extension | Position components. In the spring and elastic-pendulum examples, $\mechanical{x}$ is the spring extension. |
| $\mechanical{\vec v}$, $\mechanical{v}$, $\mechanical{\dot{\vec r}}_i$ | $\unit{m\,s^{-1}}$ | Velocity and speed | The rate of change of position and its magnitude. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Angle | The polar angle, or the pendulum angle from the downward vertical. |
| $\dot{\mechanical{\theta}}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The rate of change of the angle. |
| $\mechanical{F}_x$, $\mechanical{F}_y$, $\mechanical{F}_z$, $\mechanical{\vec F}_i$ | $\unit{N}$ | Force | The force components on a particle, or the force on particle $i$. |
| $\mechanical{m}$, $\mechanical{m}_i$ | $\unit{kg}$ | Mass | The mass of the body or of particle $i$. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Force magnitude per unit extension or compression. |
| $\mechanical{\ell}$ | $\unit{m}$ | Pendulum length | The rod length, or the unstretched spring length of the elastic pendulum. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The energy associated with motion. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | Energy defined from the work of a conservative force. |
| $\energy{E}$ | $\unit{J}$ | Total energy | The constant value of the Hamiltonian on a phase-plane trajectory. |
| $\mechanical{\vec p}_i$, $\mechanical{p}_x$ | $\unit{kg\,m\,s^{-1}}$ | Linear momentum | Mass times velocity of particle $i$, or its $x$ component. |
| $\mechanical{L}_z$ | $\unit{kg\,m^2\,s^{-1}}$ | Angular momentum | The axial angular momentum in cylindrical motion. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | Kinetic energy minus potential energy for the systems considered here. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Legendre transform of the Lagrangian with respect to the generalized velocities. |
| $q_k$ | — | Generalized coordinate | Independent coordinate for a degree of freedom. Its unit depends on the coordinate choice. |
| $\dot q_k$ | — | Generalized velocity | Time derivative of a generalized coordinate. Its unit depends on the coordinate choice. |
| $Q_k$ | — | Generalized force | Force projected onto a change of generalized coordinate. Its unit is energy divided by the coordinate unit. |
| $p_k$ | — | Canonically conjugate momentum | Lagrangian derivative with respect to a generalized velocity. Its unit depends on the coordinate choice. |
| $A_{lj}$ | — | Kinetic-energy matrix coefficient | Coefficient of the product of two generalized velocities. Its unit depends on their coordinate choices. |

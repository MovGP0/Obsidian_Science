---
title: "Conservative forces, work integrals, and potential"
---

> [!TLDR]
> The work of a force is a line integral, and for most forces it depends on the path. A force is conservative when its work is path independent; then $\mechanical{\vec F}=-\nabla\energy{U}$, its curl is zero, and mechanical energy is conserved.

## Worked lecture material

The main question of this note is simple: does the work of a force depend on the path between two points? The note first connects work with kinetic energy. Then it computes the work of one force along three paths, and the results are different. This leads to conservative forces, potential energy, the gradient, and the curl test. Review material from the same lectures (sums, vector identities, rockets, polar velocity) is in the [[#Appendix|appendix]].

##### Work–energy theorem

Write the kinetic energy as $\energy{T}=\tfrac12\mechanical{m}\mechanical{v}^2$. It is a scalar measured in joules. Use $\mechanical{v}^2=\mechanical{\vec v}\cdot\mechanical{\vec v}$ and differentiate.

$$
\begin{aligned}
\frac{\mathrm d\energy{T}}{\mathrm dt}
&=\tfrac12\mechanical{m}\left(
\mechanical{\vec v}\cdot\mechanical{\dot{\vec v}}+
\mechanical{\dot{\vec v}}\cdot\mechanical{\vec v}\right)\\
&=\mechanical{m}\mechanical{\dot{\vec v}}\cdot\mechanical{\vec v}
=\mechanical{\vec F}\cdot\mechanical{\vec v}.
\end{aligned}
$$

Multiply by $\mathrm dt$ and use $\mathrm d\mechanical{\vec r}=\mechanical{\vec v}\,\mathrm dt$. The dot product selects the component of force along the small displacement. Only this component changes the speed.

$$
\Delta\energy{T}
=\int_1^2\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
=\energy{W}.
$$

For one-dimensional motion, the chain rule gives $\mathrm d\mechanical{v}_x/\mathrm dt=(\mathrm d\mechanical{v}_x/\mathrm d\mechanical{x})\mechanical{v}_x$. Then

$$
\int_a^b\mechanical{F}_x\,\mathrm d\mechanical{x}
=\int_{\mechanical{v}_a}^{\mechanical{v}_b}\mechanical{m}\mechanical{v}_x\,\mathrm d\mechanical{v}_x
=\frac{\mechanical{m}}2(\mechanical{v}_b^2-\mechanical{v}_a^2).
$$

When only conservative forces do work, $\energy{W}=-\Delta\energy{U}$ as well as $\energy{W}=\Delta\energy{T}$. Hence $\Delta\energy{T}+\Delta\energy{U}=\Delta\energy{E}_{\mathrm T}=0$. The sections below define $\energy{U}$ and show when it exists.

##### Parameterizing the work integral

A curve in three dimensions from point 1 to point 2 can be parameterized by one independent variable. The work is a line integral along that open path. Taking the parameter to be time,

$$
\begin{aligned}
\energy{W}(1\to2)
&=\int_1^2\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
=\int_{t_1}^{t_2}\mechanical{\vec F}\cdot\mechanical{\vec v}\,\mathrm dt\\
&=\int_{t_1}^{t_2}\mechanical{m}\mechanical{\dot{\vec v}}\cdot\mechanical{\vec v}\,\mathrm dt
=\int_{t_1}^{t_2}\frac{\mathrm d}{\mathrm dt}
\left(\frac{\mechanical{m}}2\mechanical{\vec v}\cdot\mechanical{\vec v}\right)\mathrm dt\\
&=\frac{\mechanical{m}}2(\mechanical{v}_2^2-\mechanical{v}_1^2)
=\Delta\energy{T}.
\end{aligned}
$$

The step uses $\mathrm d(\mechanical{\vec v}\cdot\mechanical{\vec v})/\mathrm dt=2\mechanical{\dot{\vec v}}\cdot\mechanical{\vec v}$. In differential form, $\mathrm d\energy{T}=\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}$.

For several forces, the change in kinetic energy is the sum of their individual work integrals along the same path.

$$
\Delta\energy{T}
=\int_1^2\left(\sum_i\mechanical{\vec F}_i\right)
\cdot\mathrm d\mechanical{\vec r}
=\sum_i\int_1^2\mechanical{\vec F}_i\cdot\mathrm d\mechanical{\vec r}.
$$

##### Work along path a

Consider $\mechanical{\vec F}=(\mechanical{y},2\mechanical{x})$ in the units of the example. Three paths go from $(0,0)$ to $P=(1,1)$. Path $a$ goes horizontally to $Q=(1,0)$ and then vertically to $P$. Path $b$ is the diagonal. Path $c$ is the parabola $\mechanical{y}=\mechanical{x}^2$.

![[Kyle Kabasares - Classical Mechanics - Three paths in a force field.png|**Fig. 3** Path a follows the two edges through Q. Path b is diagonal and path c is curved.]]

On the first leg $\mechanical{y}=0$, so the force is vertical and does no work on a horizontal displacement. On the second leg $\mechanical{x}=1$ and $\mathrm d\mechanical{x}=0$.

$$
\begin{aligned}
\energy{W}_a
&=\int_a\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
=\int_a(\mechanical{y}\,\mathrm d\mechanical{x}
+2\mechanical{x}\,\mathrm d\mechanical{y})\\
&=\int_0^1 0\,\mathrm d\mechanical{x}
+\int_0^1 2\,\mathrm d\mechanical{y}
=2.
\end{aligned}
$$

##### Work along path b

Path $b$ is the diagonal from $(0,0)$ to $(1,1)$. Along this path $\theta=45^\circ$, $\mathrm d\mechanical{\vec r}=\hat r\,\mathrm d\mechanical{r}$, and the radial coordinate runs from $0$ to $\sqrt2$ in the units of the example.

$$
\begin{aligned}
\energy{W}_b
&=\int_0^{\sqrt2}(\mechanical{y}\hat x+2\mechanical{x}\hat y)
\cdot\hat r\,\mathrm d\mechanical{r}\\
&=\int_0^{\sqrt2}
(\mechanical{y}\cos\theta+2\mechanical{x}\sin\theta)\,\mathrm d\mechanical{r}.
\end{aligned}
$$

The diagonal gives $\mechanical{x}=\mechanical{y}=\mechanical{r}/\sqrt2$, so the integrand is $3\mechanical{r}/2$. Therefore $\energy{W}_b=\int_0^{\sqrt2}(3\mechanical{r}/2)\,\mathrm d\mechanical{r}=3/2$ in the units of the example.

##### Work along path c

On the parabola, use $\mechanical{x}$ as the parameter: $\mechanical{y}=\mechanical{x}^2$ and $\mathrm d\mechanical{y}=2\mechanical{x}\,\mathrm d\mechanical{x}$.

$$
\energy{W}_c=\int_0^1\left(\mechanical{x}^2+2\mechanical{x}\cdot2\mechanical{x}\right)\mathrm d\mechanical{x}
=\int_0^1 5\mechanical{x}^2\,\mathrm d\mechanical{x}=\frac53.
$$

##### The work depends on the path

The three paths have the same endpoints, but the work is $2$, $3/2$, and $5/3$. Thus the field $(\mechanical{y},2\mechanical{x})$ is **not conservative**. You cannot assign it a potential energy $\energy{U}(\mechanical{x},\mechanical{y})$, because the work from $(0,0)$ to $(1,1)$ has no single value.

The curl test below gives the same result without any path integral:

$$
\frac{\partial\mechanical{F}_y}{\partial\mechanical{x}}-\frac{\partial\mechanical{F}_x}{\partial\mechanical{y}}=2-1=1\ne0.
$$

The difference of two path integrals is the integral around the closed loop that they form. By Stokes's theorem, it equals the curl times the enclosed area. Paths $a$ and $b$ enclose a triangle of area $1/2$, and $\energy{W}_a-\energy{W}_b=1\cdot\tfrac12=\tfrac12$. Paths $a$ and $c$ enclose the area $1/3$ under the parabola, and $\energy{W}_a-\energy{W}_c=\tfrac13$.

```graph
bounds: [-0.12, 1.3, 1.62, -0.14]
height: 520
width: 700
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[0.087, 0.073], [0.113, 0.127]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.072, 0.282], [0.128, 0.318]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.066, 0.486], [0.134, 0.514]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.060, 0.689], [0.140, 0.711]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.055, 0.890], [0.145, 0.910]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.051, 1.091], [0.149, 1.109]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.294, 0.062], [0.306, 0.138]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.282, 0.264], [0.318, 0.336]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.273, 0.467], [0.327, 0.533]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.265, 0.670], [0.335, 0.730]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.259, 0.873], [0.341, 0.927]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.253, 1.075], [0.347, 1.125]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.495, 0.053], [0.505, 0.147]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.486, 0.254], [0.514, 0.346]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.478, 0.455], [0.522, 0.545]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.470, 0.657], [0.530, 0.743]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.463, 0.859], [0.537, 0.941]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.457, 1.061], [0.543, 1.139]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.696, 0.044], [0.704, 0.156]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.688, 0.244], [0.712, 0.356]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.680, 0.445], [0.720, 0.555]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.673, 0.646], [0.727, 0.754]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.666, 0.847], [0.734, 0.953]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.660, 1.049], [0.740, 1.151]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.896, 0.035], [0.904, 0.165]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.889, 0.235], [0.911, 0.365]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.882, 0.435], [0.918, 0.565]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.875, 0.636], [0.925, 0.764]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.869, 0.837], [0.931, 0.963]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0.862, 1.038], [0.938, 1.162]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.097, 0.026], [1.103, 0.174]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.090, 0.226], [1.110, 0.374]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.083, 0.426], [1.117, 0.574]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.077, 0.627], [1.123, 0.773]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.070, 0.827], [1.130, 0.973]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[1.064, 1.028], [1.136, 1.172]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [1, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[1, 0], [1, 1]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[0, 0], [1, 1]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: curve, def: ['f(t):t', 'f(t):t**2', 0, 1], att: {fixed: true, strokeColor: '#16a34a', strokeWidth: 3}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: point, def: [1, 1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: point, def: [1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: text, def: [1.03, 1.05, 'P (1, 1)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'bottom'}},
  {type: text, def: [1.03, -0.03, 'Q (1, 0)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [1.22, 0.62, 'a: W = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [1.22, 0.5, 'b: W = 3/2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [1.22, 0.38, 'c: W = 5/3'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#16a34a'}},
  {type: text, def: [1.25, -0.05, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.04, 1.25, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 4** The force field $\mechanical{\vec F}=(\mechanical{y},2\mechanical{x})$ (gray arrows; the length grows with the magnitude) and three paths from the origin to $P=(1,1)$. Path $a$ (red) goes through $Q=(1,0)$, path $b$ (blue) is the diagonal, and path $c$ (green) is the parabola $\mechanical{y}=\mechanical{x}^2$. The work is different on each path, so the force is not conservative.

The animation moves a particle along the three paths in turn. The white arrow is the force. The yellow arrow is its component along the direction of motion, which is the part that contributes to $\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}$. The counter adds up the work.

```manim
const { Axes, Dot, Line, Arrow, Text, ValueTracker, Create, FadeIn, linear } = manim;

// F = (y, 2x). Paths from (0,0) to (1,1); s runs from 0 to 1 on each path.
const axes = new Axes({ xRange: [0, 1.2, 0.5], yRange: [0, 1.2, 0.5], xLength: 5.6, yLength: 5.6,
  axisConfig: { includeNumbers: false } }).shift([-2.6, 0, 0]);
const P = (x, y) => axes.c2p(x, y);
const paths = [
  { name: 'a', color: '#fc6255', pos: (s) => (s < 0.5 ? [2 * s, 0] : [1, 2 * s - 1]), tan: (s) => (s < 0.5 ? [1, 0] : [0, 1]),
    work: (s) => (s < 0.5 ? 0 : 2 * (2 * s - 1)) },
  { name: 'b', color: '#58c4dd', pos: (s) => [s, s], tan: (s) => [Math.SQRT1_2, Math.SQRT1_2], work: (s) => 1.5 * s * s },
  { name: 'c', color: '#83c167', pos: (s) => [s, s * s], tan: (s) => { const n = Math.hypot(1, 2 * s); return [1 / n, 2 * s / n]; },
    work: (s) => 5 * s ** 3 / 3 },
];

const field = [];
for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) {
  const x = 0.12 + 0.24 * i, y = 0.12 + 0.24 * j, fx = y, fy = 2 * x, m = Math.hypot(fx, fy), L = 0.05 + 0.04 * m;
  field.push(new Arrow({ start: P(x - fx / m * L / 2, y - fy / m * L / 2), end: P(x + fx / m * L / 2, y + fy / m * L / 2), color: '#555555', buff: 0, strokeWidth: 2 }));
}
const labs = [
  new Text({ text: 'F = (y, 2x)', fontSize: 26 }).moveTo([3.4, 2.9, 0]),
  new Text({ text: 'x', fontSize: 24 }).moveTo(P(1.2, 0)).shift([0.3, 0, 0]),
  new Text({ text: 'y', fontSize: 24 }).moveTo(P(0, 1.2)).shift([0, 0.3, 0]),
];
scene.add(axes, ...field, ...labs);

const kF = 0.8;   // scene length per force unit
const tr = new ValueTracker(0);
for (let k = 0; k < 3; k++) {
  const path = paths[k];
  const segs = [];
  const N = 40;
  for (let i = 0; i < N; i++) {
    const p0 = path.pos(i / N), p1 = path.pos((i + 1) / N);
    segs.push(new Line({ start: P(p0[0], p0[1]), end: P(p1[0], p1[1]), color: path.color, strokeWidth: 4 }));
  }
  await scene.play(...segs.map((g) => new Create(g, { duration: 0.8 })));
  tr.setValue(0);
  const dot = new Dot({ point: P(0, 0), radius: 0.09, color: '#ffffff' });
  const yRow = 1.6 - 0.8 * k;
  const label = (w) => new Text({ text: 'W(' + path.name + ') = ' + w.toFixed(2), fontSize: 28, color: path.color }).moveTo([3.4, yRow, 0]);
  let counter = label(0);
  let vecs = [];
  const draw = () => {
    const s = Math.min(tr.getValue(), 0.999), p = path.pos(s), t = path.tan(s);
    const fx = p[1], fy = 2 * p[0], ft = fx * t[0] + fy * t[1];
    const base = P(p[0], p[1]);
    if (vecs.length) scene.remove(...vecs);
    scene.remove(counter);
    counter = label(path.work(tr.getValue()));
    vecs = [counter];
    if (Math.hypot(fx, fy) > 0.02) vecs.push(new Arrow({ start: base, end: [base[0] + kF * fx, base[1] + kF * fy, 0], color: '#ffffff', buff: 0, strokeWidth: 3 }));
    if (Math.abs(ft) > 0.02) vecs.push(new Arrow({ start: base, end: [base[0] + kF * ft * t[0], base[1] + kF * ft * t[1], 0], color: '#ffff00', buff: 0, strokeWidth: 5 }));
    scene.add(...vecs);
  };
  dot.addUpdater((m) => { const p = path.pos(tr.getValue()); m.moveTo(P(p[0], p[1])); draw(); });
  scene.add(dot, counter);
  await scene.play(tr.animateTo(1, { duration: 3.5, rateFunc: linear }));
  dot.clearUpdaters();
  scene.remove(...vecs, dot);
  counter = label(path.work(1));
  scene.add(counter);
}
const note = new Text({ text: 'same endpoints, different work', fontSize: 24, color: '#ffffff' }).moveTo([3.4, -1.6, 0]);
await scene.play(new FadeIn(note));
await scene.wait(1.5);
```

**Fig. 5** A particle moves from $(0,0)$ to $(1,1)$ along paths $a$, $b$, and $c$ in the field $\mechanical{\vec F}=(\mechanical{y},2\mechanical{x})$. The white arrow is the force, and the yellow arrow is its component along the path. On the first leg of path $a$ the force is perpendicular to the motion, so the work counter does not change. The three totals are $2$, $1.50$, and $1.67$.

##### Conservative forces and potential energy

Now consider a position-dependent force $\mechanical{\vec F}(\mechanical{\vec r})$ whose work is path independent. Choose a reference position $\mechanical{\vec r}_0$ with potential energy zero. The potential energy at $\mechanical{\vec r}$ is the negative of the work from the reference.

$$
\energy{U}(\mechanical{\vec r})
=-\int_{\mechanical{\vec r}_0}^{\mechanical{\vec r}}
\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}'.
$$

This definition works only because the integral has one value for every path. Compare direct travel from the reference to point 2 with a path through point 1. Path independence and additivity give

$$
\begin{aligned}
\energy{W}(\mechanical{\vec r}_1\to\mechanical{\vec r}_2)
&=\energy{W}(\mechanical{\vec r}_0\to\mechanical{\vec r}_2)
-\energy{W}(\mechanical{\vec r}_0\to\mechanical{\vec r}_1)\\
&=-[\energy{U}(\mechanical{\vec r}_2)-\energy{U}(\mechanical{\vec r}_1)].
\end{aligned}
$$

When all work is conservative, $\Delta\energy{T}=-\Delta\energy{U}$ and $\energy{E}=\energy{T}+\energy{U}$ is constant. For a path parallel to the $x$ axis,

$$
\int_{\mechanical{x}_1}^{\mechanical{x}_2}\mechanical{F}_x\,\mathrm d\mechanical{x}
=-\int_{\mechanical{x}_1}^{\mechanical{x}_2}
\frac{\partial\energy{U}}{\partial\mechanical{x}}\,\mathrm d\mechanical{x}.
$$

##### Local work of a conservative force

Divide the path from $\mechanical{\vec r}_0$ to $\mechanical{\vec r}+\mathrm d\mechanical{\vec r}$ at $\mechanical{\vec r}$. Subtracting the two reference-point work integrals gives

$$
\begin{aligned}
\energy{W}(\mechanical{\vec r}\to\mechanical{\vec r}+\mathrm d\mechanical{\vec r})
&=-\energy{U}(\mechanical{\vec r}+\mathrm d\mechanical{\vec r})
+\energy{U}(\mechanical{\vec r})\\
&=-\mathrm d\energy{U}.
\end{aligned}
$$

##### Force as the negative gradient

Differentiate the work integral with respect to its endpoint along the $x$ direction. With the transverse coordinates held fixed, $\mechanical{F}_x=-\partial\energy{U}/\partial\mechanical{x}$.

For the scalar function $\energy{U}(\mechanical{x},\mechanical{y},\mechanical{z})$, the total differential is

$$
\mathrm d\energy{U}
=\frac{\partial\energy{U}}{\partial\mechanical{x}}\,\mathrm d\mechanical{x}
+\frac{\partial\energy{U}}{\partial\mechanical{y}}\,\mathrm d\mechanical{y}
+\frac{\partial\energy{U}}{\partial\mechanical{z}}\,\mathrm d\mechanical{z}.
$$

For a small displacement, equate this differential to minus the work.

$$
\begin{aligned}
\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
&=\mechanical{F}_x\,\mathrm d\mechanical{x}
+\mechanical{F}_y\,\mathrm d\mechanical{y}
+\mechanical{F}_z\,\mathrm d\mechanical{z}\\
&=-\left(
\frac{\partial\energy{U}}{\partial\mechanical{x}}\,\mathrm d\mechanical{x}
+\frac{\partial\energy{U}}{\partial\mechanical{y}}\,\mathrm d\mechanical{y}
+\frac{\partial\energy{U}}{\partial\mechanical{z}}\,\mathrm d\mechanical{z}
\right).
\end{aligned}
$$

The displacement components are independent. Matching coefficients gives $\mechanical{F}_x=-\partial\energy{U}/\partial\mechanical{x}$, $\mechanical{F}_y=-\partial\energy{U}/\partial\mechanical{y}$, and $\mechanical{F}_z=-\partial\energy{U}/\partial\mechanical{z}$. Together these give

$$
\mechanical{\vec F}=-\nabla\energy{U}.
$$

The force points in the direction in which the potential energy decreases fastest.

##### Closed paths and the curl

A conservative force does the same work along two paths $i$ and $ii$ from $a$ to $b$. Reversing path $ii$ changes the sign of its integral, so the loop formed by the two paths satisfies

$$
\int_{a\to b,\ i}\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
+\int_{b\to a,\ ii}\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
=\oint\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}=0.
$$

Stokes's theorem relates this closed integral to the curl through a spanning surface $S$.

$$
\oint_{\partial S}\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
=\int_S(\nabla\times\mechanical{\vec F})\cdot\mathrm d\mechanical{\vec A}.
$$

The Cartesian curl is

$$
\begin{aligned}
\nabla\times\mechanical{\vec F}
={}&\hat x\left(\frac{\partial\mechanical{F}_z}{\partial\mechanical{y}}
-\frac{\partial\mechanical{F}_y}{\partial\mechanical{z}}\right)
+\hat y\left(\frac{\partial\mechanical{F}_x}{\partial\mechanical{z}}
-\frac{\partial\mechanical{F}_z}{\partial\mechanical{x}}\right)\\
&+\hat z\left(\frac{\partial\mechanical{F}_y}{\partial\mechanical{x}}
-\frac{\partial\mechanical{F}_x}{\partial\mechanical{y}}\right).
\end{aligned}
$$

The permutation symbol condenses this determinant to

$$
\nabla\times\mechanical{\vec F}
=\sum_{i,j,k=1}^3\hat e_i\epsilon_{ijk}
\frac{\partial\mechanical{F}_k}{\partial\mechanical{x}_j}.
$$

##### Curl of a conservative force

If $\mechanical{\vec F}=-\nabla\energy{U}$ with a smooth potential, the mixed partial derivatives are equal. For example,

$$
\frac{\partial\mechanical{F}_x}{\partial\mechanical{y}}
=-\frac{\partial^2\energy{U}}{\partial\mechanical{y}\partial\mechanical{x}}
=-\frac{\partial^2\energy{U}}{\partial\mechanical{x}\partial\mechanical{y}}
=\frac{\partial\mechanical{F}_y}{\partial\mechanical{x}}.
$$

Cyclic permutations give $\partial\mechanical{F}_y/\partial\mechanical{z}=\partial\mechanical{F}_z/\partial\mechanical{y}$ and $\partial\mechanical{F}_z/\partial\mechanical{x}=\partial\mechanical{F}_x/\partial\mechanical{z}$. In the curl above, each difference of partial derivatives is zero. Hence $\nabla\times\mechanical{\vec F}=\vec 0$.

The converse also holds when the field is smooth in a simply connected region: zero curl gives zero work around every loop, and thus path-independent work. The test is local and needs only derivatives.

**Back to the three-path example.** For $\mechanical{\vec F}=(\mechanical{y},2\mechanical{x})$, the $z$ component of the curl is $2-1=1$. It is not zero, which agrees with the different work values $2$, $3/2$, and $5/3$.

##### Example of a curl-free force

Is the following force conservative? The coefficients are in the units of the example.

$$
\mechanical{\vec F}
=(2\mechanical{x}\mechanical{y}-\mechanical{z}^3)\hat x
+\mechanical{x}^2\hat y-(3\mechanical{x}\mechanical{z}^2+1)\hat z
$$

The constant in the last component drops out of all the derivatives. The curl's $x$ component is $0-0=0$, the $y$ component is $-3\mechanical{z}^2-(-3\mechanical{z}^2)=0$, and the $z$ component is $2\mechanical{x}-2\mechanical{x}=0$. The field is smooth throughout space, so it is conservative.

##### Potential with explicit time dependence

For $\energy{U}(\mechanical{\vec r},t)$, the total differential includes an explicit time term. If $\mechanical{\vec F}=-\nabla\energy{U}$, then

$$
\mathrm d\energy{U}=\nabla\energy{U}\cdot\mathrm d\mechanical{\vec r}
+\frac{\partial\energy{U}}{\partial t}\,\mathrm dt
=-\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}
+\frac{\partial\energy{U}}{\partial t}\,\mathrm dt.
$$

With $\mathrm d\energy{T}=\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}$, this gives

$$
\frac{\mathrm d}{\mathrm dt}(\energy{T}+\energy{U})
=\frac{\partial\energy{U}}{\partial t}.
$$

Mechanical energy is conserved only if the potential energy does not depend explicitly on time.

Stokes's theorem holds for a general vector field $\vec G$:

$$
\int_S(\nabla\times\vec G)\cdot\mathrm d\mechanical{\vec A}
=\oint_{\partial S}\vec G\cdot\mathrm d\mechanical{\vec r}.
$$

##### Conservative work in one dimension

For a force depending on the single coordinate $\mechanical{x}$,

$$
\energy{W}(\mechanical{x}_1\to\mechanical{x}_2)
=\int_{\mechanical{x}_1}^{\mechanical{x}_2}\mechanical{F}(\mechanical{x})\,\mathrm d\mechanical{x}.
$$

Take points $A$, $B$, and $C$ along a line. Any extra excursion from $B$ to $C$ and back to $B$ contributes zero because the two directed work integrals cancel. Thus every force that depends only on $\mechanical{x}$ is conservative in one dimension. A potential with zero at $\mechanical{x}_0$ is

$$
\energy{U}(\mechanical{x})
=-\int_{\mechanical{x}_0}^{\mechanical{x}}\mechanical{F}(u)\,\mathrm du.
$$

##### Spring potential

Take the equilibrium coordinate to be $\mechanical{x}_0=0$. Hooke's law is $\mechanical{F}=-\mechanical{k}\mechanical{x}$ and gives

$$
\energy{U}(\mechanical{x})
=-\int_0^{\mechanical{x}}(-\mechanical{k}u)\,\mathrm du
=\tfrac12\mechanical{k}\mechanical{x}^2.
$$

For equilibrium at a general $\mechanical{x}_0$, the result is $\energy{U}(\mechanical{x})=\tfrac12\mechanical{k}(\mechanical{x}-\mechanical{x}_0)^2$. The graph is an upward-opening parabola with its minimum at the equilibrium coordinate. The magnitude of the force is the magnitude of the slope, and its signed value is the negative slope.

##### Pair potential and turning points

The pair-potential sketch uses particle diameter $\mechanical{\sigma}$ as the length scale. The potential is positive at short separation, crosses zero near $\mechanical{r}/\mechanical{\sigma}=1$, and has a minimum marked near $\mechanical{r}/\mechanical{\sigma}=1.120$. It tends to zero from below at large separation. The line at total energy $-0.5$ in the plotted energy units marks two turning points where $\energy{T}=0$. Between them $\energy{T}=\energy{E}-\energy{U}>0$, and outside them the motion is not possible.

![[Kyle Kabasares - Classical Mechanics - Pair potential and turning points.png|**Fig. 6** A pair potential and the two separations where the potential meets the selected total energy.]]

##### Finding elapsed time from a potential

In one dimension, $\energy{E}=\energy{T}+\energy{U}(\mechanical{x})$ and $\energy{T}=\tfrac12\mechanical{m}\mechanical{\dot x}^2$. On a segment where $\mechanical{x}$ increases,

$$
\mechanical{\dot x}
=\sqrt{\frac{2}{\mechanical{m}}[\energy{E}-\energy{U}(\mechanical{x})]},
\qquad
t-t_0
=\sqrt{\frac{\mechanical{m}}{2}}\int_{\mechanical{x}_0}^{\mechanical{x}}
\frac{\mathrm du}{\sqrt{\energy{E}-\energy{U}(u)}}.
$$

The integral applies to a general potential. For a falling body, let $\mechanical{x}$ increase downward, so $\energy{U}=-\mechanical{m}\mechanical{g}\mechanical{x}$. A release from rest at $\mechanical{x}=0$ gives $\energy{E}=0$ and $\mechanical{\dot x}=\sqrt{2\mechanical{g}\mechanical{x}}$.

## Appendix

The sections below are review material from the same lectures. They support other notes and are not part of the conservative-force argument.

##### Summation notation

The lower limit gives the starting value of the index and the upper limit gives the ending value.

$$
\sum_{i=1}^n a_i=a_1+a_2+a_3+a_4+\cdots+a_{n-1}+a_n.
$$

Compare two sums of squares with different starting values.

$$
\begin{aligned}
\sum_{i=0}^4i^2&=0^2+1^2+2^2+3^2+4^2=30,\\
\sum_{i=2}^4i^2&=2^2+3^2+4^2=29.
\end{aligned}
$$

A summand can have several terms. Substitute each index value in turn.

$$
\sum_{i=4}^7\left(2i+\frac1i\right)
=\left(2\cdot4+\frac14\right)+\left(2\cdot5+\frac15\right)
+\left(2\cdot6+\frac16\right)+\left(2\cdot7+\frac17\right).
$$

For example, $1+2+3+4+5=15$. The general result, often told with a story about Gauss, is

$$
\sum_{i=1}^n i=\frac{n(n+1)}{2}.
$$

##### Net force in a multiparticle system

Separate the internal forces on particle $\alpha$ from a possible external force. For particle mass $\mechanical{m}_\alpha$ and momentum $\mechanical{\vec p}_\alpha$, exclude $\beta=\alpha$ from the internal force sum.

$$
\mechanical{\dot{\vec p}}_\alpha=\mechanical{\vec F}_\alpha
=\sum_{\beta\ne\alpha}\mechanical{\vec F}_{\alpha\beta}
+\mechanical{\vec F}_\alpha^{(\mathrm{ext})}.
$$

The total momentum and its rate of change are sums over the particles.

$$
\begin{aligned}
\mechanical{\vec P}
&=\sum_{\alpha=1}^N\mechanical{\vec p}_\alpha
=\mechanical{\vec p}_1+\mechanical{\vec p}_2+\cdots+\mechanical{\vec p}_N,\\
\mechanical{\dot{\vec P}}
&=\sum_{\alpha=1}^N\mechanical{\dot{\vec p}}_\alpha
=\sum_{\alpha=1}^N\sum_{\beta\ne\alpha}\mechanical{\vec F}_{\alpha\beta}
+\sum_{\alpha=1}^N\mechanical{\vec F}_\alpha^{(\mathrm{ext})}.
\end{aligned}
$$

For $N=2$, the double sum contains $\mechanical{\vec F}_{12}$ and $\mechanical{\vec F}_{21}$. Newton’s third law makes these equal and opposite, leaving

$$
\mechanical{\dot{\vec P}}
=\mechanical{\vec F}_1^{(\mathrm{ext})}+\mechanical{\vec F}_2^{(\mathrm{ext})}.
$$

##### Useful series

$$
\begin{aligned}
\exp(x)&=\sum_{n=0}^\infty\frac{x^n}{n!}
=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}+\cdots,\\
\exp(-x)&=1-x+\frac{x^2}{2!}-\frac{x^3}{3!}+\cdots,\\
\frac1{1-x}&=1+x+x^2+x^3+\cdots,\\
\frac1{1+x}&=1-x+x^2-x^3+\cdots.
\end{aligned}
$$

The two geometric series converge for $-1<x<1$. At the endpoints the terms do not approach zero, so the series diverge there.

##### BAC–CAB rule

Verify $\vec A\times(\vec B\times\vec C)=\vec B(\vec A\cdot\vec C)-\vec C(\vec A\cdot\vec B)$ for vectors in the $xy$ plane. In the determinant for $\vec B\times\vec C$, the first two minors vanish because both $z$ components are zero. With $D=B_xC_y-B_yC_x$,

$$
\vec B\times\vec C=D\hat{k},
\qquad
\vec A\times(\vec B\times\vec C)
=\begin{vmatrix}
\hat{\imath}&\hat{\jmath}&\hat{k}\\
A_x&A_y&0\\
0&0&D
\end{vmatrix}
=D(A_y\hat{\imath}-A_x\hat{\jmath}).
$$

##### Comparing both sides of the vector triple product

For the same planar vectors,

$$
\vec A\cdot\vec C=A_xC_x+A_yC_y,
\qquad
\vec A\cdot\vec B=A_xB_x+A_yB_y.
$$

The right-hand side of the BAC–CAB identity therefore has components

$$
\begin{aligned}
\vec B(\vec A\cdot\vec C)-\vec C(\vec A\cdot\vec B)
={}&[B_x(A_xC_x+A_yC_y)-C_x(A_xB_x+A_yB_y)]\hat{\imath}\\
&+[B_y(A_xC_x+A_yC_y)-C_y(A_xB_x+A_yB_y)]\hat{\jmath}\\
={}&A_y(B_xC_y-B_yC_x)\hat{\imath}
-A_x(B_xC_y-B_yC_x)\hat{\jmath}.
\end{aligned}
$$

This agrees with the determinant for $\vec A\times(\vec B\times\vec C)$.

##### Scalar triple product for coplanar vectors

Check $\vec A\cdot(\vec B\times\vec C)=(\vec A\times\vec B)\cdot\vec C$ with $\vec A=(A_x,A_y,0)$, $\vec B=(B_x,B_y,0)$, and $\vec C=(C_x,C_y,0)$.

$$
\vec B\times\vec C=(B_xC_y-B_yC_x)\hat{k},
\qquad
\vec A\times\vec B=(A_xB_y-A_yB_x)\hat{k}.
$$

Each remaining dot product pairs a vector along $\hat{k}$ with one in the plane. Both scalar triple products are zero for this choice of vectors.

##### Cross product using the Levi-Civita symbol

Identify indices $1,2,3$ with $x,y,z$. For each component $i$ of $\vec a\times\vec b$, expand the nine terms in the sum over $j$ and $k$. Only the two terms with three distinct indices survive.

$$
\begin{aligned}
(\vec a\times\vec b)_i&=\sum_{j=1}^3\sum_{k=1}^3\epsilon_{ijk}a_jb_k,\\
(\vec a\times\vec b)_1&=\epsilon_{123}a_2b_3+\epsilon_{132}a_3b_2
=a_2b_3-a_3b_2,\\
(\vec a\times\vec b)_2&=\epsilon_{213}a_1b_3+\epsilon_{231}a_3b_1
=a_3b_1-a_1b_3,\\
(\vec a\times\vec b)_3&=\epsilon_{312}a_1b_2+\epsilon_{321}a_2b_1
=a_1b_2-a_2b_1.
\end{aligned}
$$

Thus the Cartesian result is

$$
\vec A\times\vec B
=(A_yB_z-A_zB_y)\hat x
+(A_zB_x-A_xB_z)\hat y
+(A_xB_y-A_yB_x)\hat z.
$$

##### Rocket momentum problem

Exhaust leaves the rocket downward at relative speed $\mechanical{v}_{\mathrm{ex}}$. The starting expressions are $\mechanical{F}_{\mathrm{ext}}=-\mechanical{m}\mechanical{g}$ and $\mathrm d\mechanical{m}/\mathrm dt=-\mechanical{\alpha}$. The momentum derivative equated to gravity must account for rocket and emitted fuel, as in the balance on [[Rocket momentum, centers of mass, and internal torque#Rocket momentum balance|the section on Rocket momentum balance]].

##### Integrating the rocket equation in gravity

For constant exhaust speed and constant gravitational acceleration, the corrected momentum equation is

$$
\frac{\mathrm d\mechanical{v}}{\mathrm dt}
=\frac{\mechanical{\alpha}\mechanical{v}_{\mathrm{ex}}}{\mechanical{m}}
-\mechanical{g}
=-\frac{\mechanical{v}_{\mathrm{ex}}}{\mechanical{m}}
\frac{\mathrm d\mechanical{m}}{\mathrm dt}-\mechanical{g}.
$$

Integrate each term over the corresponding interval.

$$
\begin{aligned}
\int_{\mechanical{v}_0}^{\mechanical{v}}\mathrm d\mechanical{v}'
&=-\mechanical{v}_{\mathrm{ex}}
\int_{\mechanical{m}_0}^{\mechanical{m}}\frac{\mathrm d\mechanical{m}'}{\mechanical{m}'}
-\int_0^t\mechanical{g}\,\mathrm dt',\\
\mechanical{v}(t)&=\mechanical{v}_0+
\mechanical{v}_{\mathrm{ex}}\ln\frac{\mechanical{m}_0}{\mechanical{m}(t)}
-\mechanical{g}t.
\end{aligned}
$$

##### Review of planar polar velocity

The horizontal and vertical projections of the position are $\mechanical{r}\cos\mechanical{\phi}$ and $\mechanical{r}\sin\mechanical{\phi}$. Apply the product rule to each projection, then group the terms with $\mechanical{\dot r}$ and those with $\mechanical{\dot\phi}$.

$$
\begin{aligned}
\frac{\mathrm d\mechanical{\vec r}}{\mathrm dt}
&=\mechanical{\dot r}(\cos\mechanical{\phi}\,\hat x+\sin\mechanical{\phi}\,\hat y)
+\mechanical{r}\mechanical{\dot\phi}(-\sin\mechanical{\phi}\,\hat x+\cos\mechanical{\phi}\,\hat y)\\
&=\mechanical{\dot r}\hat r+\mechanical{r}\mechanical{\dot\phi}\,\hat\phi.
\end{aligned}
$$

##### Degrees of freedom

A free particle in space has three degrees of freedom, one for each coordinate of its position vector. A point at a fixed distance from the origin in a plane has one degree of freedom: only its angle $\theta$ can change.

The kinematic identities $\mechanical{\vec a}=\mathrm d\mechanical{\vec v}/\mathrm dt$ and $\mechanical{\vec v}=\mathrm d\mechanical{\vec r}/\mathrm dt$ also apply. In one dimension, $\mathrm d\mechanical{x}=\mechanical{v}(t)\,\mathrm dt$, and integrating $\mechanical{v}(t)$ gives position up to an additive constant.

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec r}$, $\mechanical{r}$ | $\unit{m}$ | Position vector and radial distance | The displacement from the origin and its magnitude. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$, $\mechanical{x}_j$ | $\unit{m}$ | Cartesian position components | Projections of position onto the three coordinate axes. |
| $\mechanical{\vec v}$, $\mechanical{v}$, $\mechanical{v}_x$ | $\unit{m\,s^{-1}}$ | Velocity, speed, and component | The directed rate of change of position. |
| $\theta$, $\mechanical{\phi}$ | $\unit{rad}$ | Angles | The direction of a straight path or the polar angle. |
| $\mechanical{\vec F}$, $\mechanical{F}_x$ | $\unit{N}$ | Force and component | The force on the body and its Cartesian components. |
| $\mechanical{m}$, $\mechanical{m}_0$ | $\unit{kg}$ | Mass and initial mass | The inertia of the body or rocket in Newton’s second law. |
| $\mechanical{\vec a}$ | $\unit{m\,s^{-2}}$ | Acceleration | Rate of change of the velocity. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $t$ | $\unit{s}$ | Time | The time coordinate. |
| $\energy{W}$, $\energy{W}_a$, $\energy{W}_b$, $\energy{W}_c$ | $\unit{J}$ | Work | The line integral of force along a path. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The energy associated with motion. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | Energy defined from the work of a conservative force. |
| $\energy{E}$, $\energy{E}_{\mathrm T}$ | $\unit{J}$ | Total mechanical energy | The sum of kinetic and potential energy. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Linear momentum | Mass times velocity. |
| $\mechanical{\vec P}$ | $\unit{kg\,m\,s^{-1}}$ | Total linear momentum | Vector sum of the individual particle momenta. |
| $\mechanical{\dot\phi}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | Rate of rotation of the position vector in the plane. |
| $\mechanical{v}_{\mathrm{ex}}$ | $\unit{m\,s^{-1}}$ | Relative exhaust speed | Speed of the emitted material measured from the rocket. |
| $\mechanical{\alpha}$ | $\unit{kg\,s^{-1}}$ | Mass loss rate | Positive rate at which rocket mass is expelled. |
| $\mathrm d\mechanical{\vec A}$ | $\unit{m^2}$ | Directed area element | The normal area element in surface integrals. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Force magnitude per unit extension or compression. |
| $\mechanical{\sigma}$ | $\unit{m}$ | Particle diameter | Length scale for separation in the pair-potential sketch. |

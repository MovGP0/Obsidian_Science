---
title: "Phase space"
tags:
  - ClassicalMechanics
---

> [!TLDR]
> Phase space is the space of all positions and momenta of a system. One point is one exact state, and a region is a set of possible states, for example when the initial state is not exactly known.

We combine the concepts [[07 Glossary/Momentum|Momentum]] and the [[Coordinate Systems and Configuration Space|configuration space]] into the idea of a **phase space**.

### Example in 1D space

Consider a particle that can move back and forth along the $x$-axis. To know its state at one instant, the position $\mechanical{x}$ is not sufficient: a particle at the same position can move to the left or to the right, fast or slowly. We also need its momentum $\mechanical{p}_x$.

The two-dimensional plane with $\mechanical{x}$ on the horizontal axis and $\mechanical{p}_x$ on the vertical axis is called a **phase plane**. It contains all combinations of position and momentum for that one dimension.

- **A point is a state.** The exact state of the particle at one instant is a single point $(\mechanical{x},\mechanical{p}_x)$ in this plane.
- **A curve is a motion.** As time passes, the point moves and draws a trajectory in the phase plane.
- **A region is a set of states.** If we know the state only approximately, for example $\mechanical{x}$ in some interval and $\mechanical{p}_x$ in another interval, then all the states that agree with our knowledge fill a region (a patch) of the plane.

**Example: harmonic oscillator.** A mass $\mechanical{m}$ on a spring of stiffness $\mechanical{k}$ has the constant energy

$$
\energy{E}=\frac{\mechanical{p}_x^2}{2\mechanical{m}}+\frac12\mechanical{k}\mechanical{x}^2.
$$

For each value of $\energy{E}$, this is an ellipse in the phase plane with semi-axes $\sqrt{2\energy{E}/\mechanical{k}}$ along $\mechanical{x}$ and $\sqrt{2\mechanical{m}\energy{E}}$ along $\mechanical{p}_x$. The state point goes around its ellipse clockwise: when $\mechanical{p}_x>0$, the particle moves to the right. A larger energy gives a larger ellipse. Trajectories with different energies never cross. See also [[04.05 Phase Space of the Harmonic Oscillator]].

```graph
bounds: [-1.7, 2.85, 2.25, -2.65]
height: 460
width: 520
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [f:0.5*cos(x), f:sin(x), 0, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [f:0.7071*cos(x), f:1.4142*sin(x), 0, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [f:cos(x), f:2*sin(x), 0, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [f:1.2247*cos(x), f:2.4495*sin(x), 0, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[-0.12, 2.441], [0.12, 2.441]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[0.12, -2.441], [-0.12, -2.441]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: polygon, def: [[0.35, 0.95], [0.6, 0.95], [0.6, 1.25], [0.35, 1.25]], att: {fillColor: '#e67e22', fillOpacity: 0.35, borders: {strokeColor: '#e67e22'}, vertices: {visible: false}}},
  {type: point, def: [0.6124, -0.7071], att: {size: 4, fixed: true, withLabel: false, fillColor: '#c0392b', strokeColor: '#c0392b'}},
  {type: line, def: [[1.32, -1.45], [0.66, -0.76]], att: {straightFirst: false, straightLast: false, strokeColor: '#c0392b', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.35, -1.5, 'one state'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#c0392b'}},
  {type: line, def: [[1.32, 1.6], [0.62, 1.15]], att: {straightFirst: false, straightLast: false, strokeColor: '#e67e22', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.35, 1.62, 'region'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#e67e22'}},
  {type: text, def: [2.2, -0.18, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.08, 2.72, 'p'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Phase portrait of a harmonic oscillator with $\mechanical{m}=1$ and $\mechanical{k}=4$: the ellipses $\mechanical{p}^2/(2\mechanical{m})+\tfrac12\mechanical{k}\mechanical{x}^2=\energy{E}$ for $\energy{E}=0.5$, $1$, $2$, and $3$. The arrows show the clockwise direction of motion. The red point is one exact state. The orange square is a region of states that agree with an inexact measurement.

### Example in 3D space

Now use the same idea for each of the three Cartesian directions $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ and their momenta $\mechanical{p}_x$, $\mechanical{p}_y$, $\mechanical{p}_z$. The phase space of one particle in three dimensions is six-dimensional. We cannot draw it, but the rules stay the same: one point in the six-dimensional space is one state of the particle, and a **volume of phase space** is a set of possible states.

The state of the system is described not only by its position but also by its momentum. We could also use position and velocity, which gives a velocity phase space.

### General case

The state of a system with $n$ degrees of freedom is described by a point in a $2n$-dimensional phase space, with $n$ generalized coordinates and $n$ momenta. A region (volume) of phase space describes an ensemble of systems or uncertain initial conditions.

For more than one degree of freedom, we cannot draw the full phase space. A common simplification is to write all coordinates as one vector $\mechanical{\mathbf q}$ and all momenta as one vector $\mechanical{\mathbf p}$, and to draw them as two axes. A third axis for time then shows the time evolution. A phase space with a time axis is an **extended phase space**.

**Regions move, but keep their area.** Under Hamiltonian motion, every point of a region follows its own trajectory. The region moves and changes its shape, but its area (in higher dimensions, its volume) stays constant. This is Liouville's theorem (see [[12.07 Liouville's Theorem]]). In Fig. 2, the points of a small square move under the motion of a pendulum. Points with larger amplitude have a longer period and fall behind, so the square becomes a long, thin band, but its area does not change.

```manim
const { Axes, Polygon, Dot, Text, MathTex, ValueTracker, FadeIn, Create, linear } = manim;

const axes = new Axes({ xRange: [-3.2, 3.2, 1], yRange: [-2.4, 2.4, 1], xLength: 9, yLength: 5.4, tips: false }).shift([0, -0.45, 0]);
const sepUp = axes.plot((x) => 2 * Math.cos(x / 2), { color: '#888888', strokeWidth: 2 });
const sepDn = axes.plot((x) => -2 * Math.cos(x / 2), { color: '#888888', strokeWidth: 2 });
const lx = new MathTex({ latex: String.raw`\theta`, fontSize: 40, color: '#ffffff' });
await lx.waitForRender();
lx.moveTo(axes.c2p(3.35, -0.3));
const lp = new Text({ text: 'p', fontSize: 28, color: '#ffffff' }).moveTo(axes.c2p(0.25, 2.55));
const title = new MathTex({ latex: String.raw`\text{Pendulum flow: } H = \tfrac{p^2}{2} - \cos\theta`, fontSize: 36, color: '#ffffff' });
await title.waitForRender();
title.moveTo([-3.3, 3.45, 0]);
await scene.play(new Create(axes), new FadeIn(title), new FadeIn(lx), new FadeIn(lp));
await scene.play(new Create(sepUp), new Create(sepDn));

// Initial square theta in [1.2, 2.0], p in [-0.4, 0.4]: 400 boundary points and 49 interior points.
const th0 = 1.2, th1 = 2.0, p0 = -0.4, p1 = 0.4, nb = 100;
const pts = [];
for (let i = 0; i < nb; i++) pts.push([th0 + (th1 - th0) * i / nb, p0]);
for (let i = 0; i < nb; i++) pts.push([th1, p0 + (p1 - p0) * i / nb]);
for (let i = 0; i < nb; i++) pts.push([th1 - (th1 - th0) * i / nb, p1]);
for (let i = 0; i < nb; i++) pts.push([th0, p1 - (p1 - p0) * i / nb]);
const nB = pts.length;
for (let i = 1; i <= 7; i++) for (let j = 1; j <= 7; j++) pts.push([th0 + (th1 - th0) * i / 8, p0 + (p1 - p0) * j / 8]);

// Precompute frames with the leapfrog (symplectic) method.
const Tend = 16, df = 0.04, sub = 4, h = df / sub;
const frames = [];
let cur = pts.map((q) => [q[0], q[1]]);
frames.push(cur.map((q) => [q[0], q[1]]));
for (let f = 1; f <= Math.round(Tend / df); f++) {
  for (let s = 0; s < sub; s++) {
    for (const q of cur) { q[1] -= 0.5 * h * Math.sin(q[0]); q[0] += h * q[1]; q[1] -= 0.5 * h * Math.sin(q[0]); }
  }
  frames.push(cur.map((q) => [q[0], q[1]]));
}
const area = (fr) => {
  let A = 0;
  for (let i = 0; i < nB; i++) { const a = fr[i], b = fr[(i + 1) % nB]; A += a[0] * b[1] - b[0] * a[1]; }
  return Math.abs(A) / 2;
};
const shape = (fr) => new Polygon({ vertices: fr.slice(0, nB).map((q) => axes.c2p(q[0], q[1])), color: '#e67e22', fillOpacity: 0.35, strokeWidth: 2 });
const region = shape(frames[0]);
const dots = [];
for (let i = nB; i < pts.length; i++) dots.push(new Dot({ point: axes.c2p(pts[i][0], pts[i][1]), radius: 0.04, color: '#5b8def' }));
let areaStr = 'area = ' + area(frames[0]).toFixed(2);
const areaText = new Text({ text: areaStr, fontSize: 26, color: '#e67e22' }).moveTo([4.6, 3.45, 0]);
await scene.play(new FadeIn(region), ...dots.map((d) => new FadeIn(d)), new FadeIn(areaText));

const t = new ValueTracker(0);
const driver = new Dot({ point: [0, 0, 0], radius: 0.001, color: '#000000' });
driver.addUpdater(() => {
  const k = Math.min(frames.length - 1, Math.round(t.getValue() / df));
  const fr = frames[k];
  region.become(shape(fr));
  for (let i = 0; i < dots.length; i++) dots[i].moveTo(axes.c2p(fr[nB + i][0], fr[nB + i][1]));
  const s = 'area = ' + area(fr).toFixed(2);
  if (s !== areaStr) { areaStr = s; areaText.become(new Text({ text: s, fontSize: 26, color: '#e67e22' }).moveTo([4.6, 3.45, 0])); }
});
scene.add(driver);
await scene.play(t.animateTo(Tend, { duration: 12, rateFunc: linear }));
driver.clearUpdaters();
await scene.wait(2);
```

**Fig. 2** Liouville's theorem for a pendulum ($\mechanical{m}=\mechanical{\ell}=\mechanical{g}=1$). The orange square contains the initial states $1.2\le\theta\le2.0$, $-0.4\le\mechanical{p}\le0.4$, and the blue dots are sample states inside it. Each state moves clockwise on its own closed curve inside the separatrix $\mechanical{p}=\pm2\cos(\theta/2)$ (gray). States with a larger amplitude have a longer period, so the square shears into a thin band. The displayed area stays $0.64$.

## Notes

> [!note]
> The **configuration space** is all the possible positions of the system, and phase space is all the possible positions *and* all the possible momenta the system can take on.

> [!note]
> The idea of phase space is important in **Hamiltonian mechanics** and **Statistical Entropy**.

> [!note]
> Knowing the point in phase space a system occupies satisfies the conditions necessary to be deterministic: Hamilton's equations then give the complete future motion. A point in configuration space does not satisfy this, because it does not contain the velocities.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{x},\mechanical{y},\mechanical{z}$ | $\unit{m}$ | Position | The Cartesian coordinates of the particle. |
| $\mechanical{p}_x,\mechanical{p}_y,\mechanical{p}_z,\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | The momentum components of the particle. For the pendulum, $\mechanical{p}$ is the angular momentum in units of $\mechanical{m}\mechanical{\ell}\sqrt{\mechanical{g}\mechanical{\ell}}$. |
| $\mechanical{\mathbf q},\mechanical{\mathbf p}$ | — | Generalized coordinates and momenta | All coordinates and all conjugate momenta of a system, written as vectors. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The mass of the oscillator or of the pendulum bob. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring stiffness | The stiffness of the oscillator spring. |
| $\energy{E}$ | $\unit{J}$ | Energy | The constant total energy of the oscillator. |
| $\theta$ | $\unit{rad}$ | Pendulum angle | The angle of the pendulum from the vertical. |
| $\mechanical{\ell}$ | $\unit{m}$ | Pendulum length | The length of the pendulum. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The free-fall acceleration. |

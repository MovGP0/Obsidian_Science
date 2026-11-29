---
title: "Rotation using an axis–angle vector"
---

> [!TLDR]
> Every rotation of $ℝ^3$ is a turn by an angle $θ$ about an axis $\hat e$, which you can write as one vector $\vec θ=θ\,\hat e$. The rotation matrix follows from Rodrigues' formula, but axis–angle vectors do not combine by addition, because rotations do not commute.

## Axis and angle

**Euler's rotation theorem.** Every rotation of $ℝ^3$ about the origin keeps at least one line through the origin fixed. This line is the rotation axis. Thus every rotation is a turn by some angle $θ$ about some axis $\hat e$, and an object can be brought from any orientation into any other orientation by one such turn.

> [!Note]
> See [Euler's rotation theorem](https://en.wikipedia.org/wiki/Euler%27s_rotation_theorem) for a proof.

The pair $(\hat e,θ)$ is not completely unique:

- The turn by $θ$ about $\hat e$ is the same as the turn by $-θ$ about $-\hat e$.
- Angles that differ by $2\pi$ give the same rotation.
- For the identity ($θ=0$), every axis is possible.
- For a half turn ($θ=\pi$), $\hat e$ and $-\hat e$ give the same rotation.

If you restrict the angle to $0<θ<\pi$, every rotation other than the identity and the half turns has exactly one axis and one angle.

The axis–angle vector $\vecθ$ combines the angle $θ$ and the unit axis $\hat e$ in one vector:

$$
\vecθ = θ\,\hat{e}
$$

Its direction is the axis and its length is the angle. With $0\leθ\le\pi$, all rotations fill a solid ball of radius $\pi$; refer to [[Homotopology classes in the Axis-Angle Space]].

> [!Note]
> By convention, the angle is right-handed: point the right thumb along $\hat e$; the fingers curl in the direction of positive $θ$.

> [!Note]
> Angles are periodic. With
> $$θ ∈ [0,2\pi)=[0°,360°),$$
> the angle
> $$θ = \tau = 2\pi = 360°$$
> gives the same rotation as
> $$θ = 0°.$$

## From axis–angle to a rotation matrix

Rodrigues' formula gives the image of a vector $\vec v$ under the turn by $θ$ about $\hat e$:

$$
R\vec v=\vec v\cos θ+(\hat e\times\vec v)\sin θ+\hat e\,(\hat e\cdot\vec v)(1-\cos θ).
$$

**Why this works.** Split $\vec v$ into a part along the axis and a part perpendicular to it. The axial part $\hat e(\hat e\cdot\vec v)$ does not change. The perpendicular part turns by $θ$ in the plane perpendicular to $\hat e$. In this plane, $\vec v_\perp$ and $\hat e\times\vec v$ are two perpendicular vectors of equal length, so the turn is $\vec v_\perp\cosθ+(\hat e\times\vec v)\sinθ$. Thus the tip of $\vec v$ moves on a circle about the axis, and $\vec v$ sweeps a cone.

In matrix form, $R=I+\sinθ\,K+(1-\cosθ)\,K^2$, where $K$ is the matrix of the cross product with $\hat e$ ($K\vec v=\hat e\times\vec v$). Refer to [[Rotation using Matrices]].

```graph3d
bounds: [-3.4, 3.0, 3.4, -3.2]
bounds3d: [[-1.6, 1.6], [-1.6, 1.6], [-0.3, 1.9]]
height: 420
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 0.9, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: line3d, def: [[0, 0, 0], [1.6, 0, 0]], att: {strokeColor: '#9a9a9a', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 1.6, 0]], att: {strokeColor: '#9a9a9a', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: text3d, def: [[1.7, 0, 0], 'x'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 1.7, 0], 'y'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: line3d, def: [[-0.6, 1.039, 1.0], [-0.919, 0.771, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-0.919, 0.771, 1.0], [-1.128, 0.41, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-1.128, 0.41, 1.0], [-1.2, 0.0, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-1.2, 0.0, 1.0], [-1.128, -0.41, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-1.128, -0.41, 1.0], [-0.919, -0.771, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-0.919, -0.771, 1.0], [-0.6, -1.039, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-0.6, -1.039, 1.0], [-0.208, -1.182, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[-0.208, -1.182, 1.0], [0.208, -1.182, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[0.208, -1.182, 1.0], [0.6, -1.039, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[0.6, -1.039, 1.0], [0.919, -0.771, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[0.919, -0.771, 1.0], [1.128, -0.41, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[1.128, -0.41, 1.0], [1.2, 0.0, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line3d, def: [[1.2, 0.0, 1.0], [1.128, 0.41, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[1.128, 0.41, 1.0], [0.919, 0.771, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0.919, 0.771, 1.0], [0.6, 1.039, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0.6, 1.039, 1.0], [0.208, 1.182, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0.208, 1.182, 1.0], [-0.208, 1.182, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[-0.208, 1.182, 1.0], [-0.6, 1.039, 1.0]], att: {strokeColor: '#e08a00', strokeWidth: 3, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1, dash: 1, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [-1.2, 0, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, -1.2, 1.0]], att: {strokeColor: '#888888', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 1.7]], att: {strokeColor: '#2a9d4b', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [1.2, 0, 1.0]], att: {strokeColor: '#2455e6', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [-0.6, 1.039, 1.0]], att: {strokeColor: '#d62728', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0.1, 0, 1.85], 'ê'], att: {fontSize: 18, fixed: true, color: '#2a9d4b', anchorX: 'left'}},
  {type: text3d, def: [[1.28, 0, 0.95], 'v'], att: {fontSize: 18, fixed: true, color: '#2455e6', anchorX: 'left'}},
  {type: text3d, def: [[-0.65, 1.12, 1.05], 'Rv'], att: {fontSize: 18, fixed: true, color: '#d62728', anchorX: 'left'}},
  {type: text3d, def: [[1.0, 1.5, 1.0], 'θ'], att: {fontSize: 18, fixed: true, color: '#e08a00', anchorX: 'left'}}
]
```

**Fig. 1** A turn by $θ=120°$ about the unit axis $\hat e$ (green) maps the vector $v$ (blue) to $Rv$ (red). The tip of the vector moves on a circle about the axis (orange arc, dashed circle), so the vector sweeps a cone. The axial component of $v$ does not change.

### Example: a quarter turn about $z$

Take $\vecθ=(\pi/2)\,\hat z$, so $\hat e=\hat z$ and $θ=\pi/2$. Then

$$
K=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix},\qquad
K^2=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&0\end{pmatrix},
$$

and with $\sin θ=1$, $\cos θ=0$:

$$
R=I+K+K^2=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}.
$$

Thus $R\hat x=\hat y$, $R\hat y=-\hat x$, and $R\hat z=\hat z$: a counterclockwise quarter turn seen from $+z$, as the right-hand rule requires. Rodrigues' vector form gives the same result: $R\hat x=\hat x\cdot0+(\hat z\times\hat x)\cdot1+\hat z\cdot0=\hat y$.

## Axis–angle vectors do not add

Rotations about different axes do not commute, so the composition of two rotations is in general not the rotation with the sum of the axis–angle vectors. Turn a box by $90°$ about $x$ and then by $90°$ about $y$. Then do the same two turns in the other order. The final orientations are different, but $\vecθ_1+\vecθ_2=\vecθ_2+\vecθ_1$. Thus the sum cannot describe both results.

```manim
const { Line, Polygon, Text, MathTex, VGroup, ValueTracker, FadeIn, FadeOut, Write, smooth } = manim;

const H = [1.1, 0.6, 0.3];
const S = 1.25;
const proj = (p, c) => [c[0] + S * (p[1] - 0.6 * p[0]), c[1] + S * (p[2] - 0.45 * p[0]), 0];
const mul = (A, B) => A.map((r) => [0, 1, 2].map((j) => r[0] * B[0][j] + r[1] * B[1][j] + r[2] * B[2][j]));
const app = (A, v) => A.map((r) => r[0] * v[0] + r[1] * v[1] + r[2] * v[2]);
const Rx = (a) => [[1, 0, 0], [0, Math.cos(a), -Math.sin(a)], [0, Math.sin(a), Math.cos(a)]];
const Ry = (a) => [[Math.cos(a), 0, Math.sin(a)], [0, 1, 0], [-Math.sin(a), 0, Math.cos(a)]];

const corners = [];
for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) corners.push([sx * H[0], sy * H[1], sz * H[2]]);
const edges = [];
for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) {
  let d = 0;
  for (let k = 0; k < 3; k++) if (corners[i][k] !== corners[j][k]) d++;
  if (d === 1) edges.push([i, j]);
}
const faceX = [[H[0], -H[1], -H[2]], [H[0], H[1], -H[2]], [H[0], H[1], H[2]], [H[0], -H[1], H[2]]];
const faceZ = [[-H[0], -H[1], H[2]], [H[0], -H[1], H[2]], [H[0], H[1], H[2]], [-H[0], H[1], H[2]]];

const tA = new ValueTracker(0);
const tB = new ValueTracker(0);
const q = Math.PI / 2;
const RL = () => mul(Ry(q * tB.getValue()), Rx(q * tA.getValue()));
const RR = () => mul(Rx(q * tB.getValue()), Ry(q * tA.getValue()));

function makeBox(Rf, c) {
  const g = new VGroup();
  const fx = () => new Polygon({ vertices: faceX.map((p) => proj(app(Rf(), p), c)), color: '#e5534b', fillOpacity: 0.55, strokeWidth: 1 });
  const fz = () => new Polygon({ vertices: faceZ.map((p) => proj(app(Rf(), p), c)), color: '#5b8def', fillOpacity: 0.55, strokeWidth: 1 });
  const px = fx();
  px.addUpdater((m) => m.become(fx()));
  const pz = fz();
  pz.addUpdater((m) => m.become(fz()));
  g.add(px, pz);
  for (const [i, j] of edges) {
    const mk = () => new Line({ start: proj(app(Rf(), corners[i]), c), end: proj(app(Rf(), corners[j]), c), color: '#dddddd', strokeWidth: 2 });
    const l = mk();
    l.addUpdater((m) => m.become(mk()));
    g.add(l);
  }
  return g;
}

const cL = [-3.4, -0.2, 0];
const cR = [3.4, -0.2, 0];
const boxL = makeBox(RL, cL);
const boxR = makeBox(RR, cR);

const cA = [0, -2.6, 0];
const triad = new VGroup();
const names = ['x', 'y', 'z'];
for (let k = 0; k < 3; k++) {
  const e = [0, 0, 0];
  e[k] = 0.7;
  triad.add(new Line({ start: proj([0, 0, 0], cA), end: proj(e, cA), color: '#9aa5b1', strokeWidth: 2 }));
  const t = new Text({ text: names[k], fontSize: 20, color: '#9aa5b1' });
  t.moveTo(proj([e[0] * 1.35, e[1] * 1.35, e[2] * 1.35], cA));
  triad.add(t);
}

const lL = new Text({ text: 'first x, then y', fontSize: 26 }).moveTo([-3.4, 2.8, 0]);
const lR = new Text({ text: 'first y, then x', fontSize: 26 }).moveTo([3.4, 2.8, 0]);
await scene.play(new FadeIn(boxL), new FadeIn(boxR), new FadeIn(lL), new FadeIn(lR), new FadeIn(triad));
await scene.wait(0.5);

const s1 = new Text({ text: 'step 1: left 90° about x, right 90° about y', fontSize: 20 }).moveTo([0, 2.2, 0]);
await scene.play(new FadeIn(s1));
await scene.play(tA.animateTo(1, { duration: 2.5, rateFunc: smooth }));
const s2 = new Text({ text: 'step 2: left 90° about y, right 90° about x', fontSize: 20 }).moveTo([0, 2.2, 0]);
await scene.play(new FadeIn(s2), new FadeOut(s1));
await scene.play(tB.animateTo(1, { duration: 2.5, rateFunc: smooth }));

const eq = new MathTex({ latex: String.raw`R_y R_x \neq R_x R_y`, fontSize: 44 });
await eq.waitForRender();
eq.moveTo([0, -0.2, 0]);
await scene.play(new Write(eq));
for (const m of [...boxL.submobjects, ...boxR.submobjects]) m.clearUpdaters();
await scene.wait(2);
```

**Fig. 2** The same box (red face at $+x$, blue face at $+z$) turned by $90°$ about the fixed $x$ axis and $90°$ about the fixed $y$ axis. Left: $x$ first, then $y$. Right: $y$ first, then $x$. The final orientations are different, so rotations do not commute and axis–angle vectors cannot simply be added.

> [!Note]
> Every rotation in 3 dimensions is represented by a 3-parameter axis–angle vector, because $SO(3)$ is 3-dimensional. But axis–angle vectors do not compose by addition, and they do not record the homotopy class of the path of rotations.
> A representation with a "flag" (vector + twist), for example a unit quaternion on $S^3\subset ℝ^4$, records this class; refer to [[Rotation using Quaternions]].
> Similar issues arise in higher dimensions.

## Angular velocity

An **angular velocity** $\mechanical{\vec ω}_{s}$, in a given [[Reference Frame]] $s$, is defined by

- the angular speed, the rate at which the angle changes, $\frac{d}{dt}θ(t) = \dot{θ}$, and
- the unit vector $\hat{ω}_{s}$ along the instantaneous rotation axis.

$$
\mechanical{\vec ω}_{s} = \hat{ω}_{s}\, \dot{θ}
$$

A point at position $\mechanical{\vec r}$ on the rotating object has the **linear velocity** $\mechanical{\dot{\vec r}}=\mechanical{\vec ω}_s\times\mechanical{\vec r}$. This velocity is tangential to the circle that the point follows about the axis.

For example, the unit vectors of a frame $b$ that rotates with $\mechanical{\vec ω}_{s}$ change by the equations below. All vectors in these equations are expressed in frame $s$.

$$
\dot{\hat{x}}_{b} = \mechanical{\vec ω}_{s} \times \hat{x}_{b}
$$

$$
\dot{\hat{y}}_{b} = \mechanical{\vec ω}_{s} \times \hat{y}_{b}
$$

$$
\dot{\hat{z}}_{b} = \mechanical{\vec ω}_{s} \times \hat{z}_{b}
$$

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $θ$ | $\unit{rad}$ | Rotation angle | Angle of the turn about the axis $\hat e$. |
| $\dot θ$ | $\unit{rad\,s^{-1}}$ | Angular speed | Rate at which the rotation angle changes. |
| $\mechanical{\vec ω}_s$ | $\unit{rad\,s^{-1}}$ | Angular velocity | Angular speed times the unit axis, expressed in frame $s$. |
| $\mechanical{\vec r}$ | $\unit{m}$ | Position | Position of a point on the rotating object, measured from the axis origin. |
| $\mechanical{\dot{\vec r}}$ | $\unit{m\,s^{-1}}$ | Linear velocity | Velocity of a point on the rotating object. |

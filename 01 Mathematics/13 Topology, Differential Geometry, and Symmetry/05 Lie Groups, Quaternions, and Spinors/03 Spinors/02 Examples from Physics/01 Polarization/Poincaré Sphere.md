---
title: "Poincaré Sphere"
---

> [!TLDR]
> The Poincaré sphere shows every fully polarized state of light as a point on a unit sphere, with coordinates given by the Stokes parameters. Lossless waveplates act on the Jones vectors as unitary matrices and turn this sphere as rotations.

## Why a sphere?

[[Waveplates]] are represented by Jones matrices $Q$. They change the polarization state, which is represented by a [[Jones Vectors|Jones vector]] $J$. The six basic states are $\{H, V, D, A, L, R\}$.

A Jones vector $J = (J_x, J_y)$ has two complex components, which are four real numbers. Two of these numbers do not change the polarization:

1. The total intensity. We normalize $|J_x|^2 + |J_y|^2 = 1$.
2. The global phase. $J$ and $e^{i\alpha} J$ describe the same polarization.

Two real numbers remain. Thus the polarization states form a surface with two dimensions, and this surface is a sphere.

## Stokes parameters

The **Stokes parameters** give the coordinates of the point on the sphere:

$$
\begin{aligned}
\energy{S_0} &= |J_x|^2 + |J_y|^2, \\
\energy{S_1} &= |J_x|^2 - |J_y|^2, \\
\energy{S_2} &= 2\,\mathrm{Re}\left(J_x^* J_y\right), \\
\energy{S_3} &= 2\,\mathrm{Im}\left(J_x^* J_y\right).
\end{aligned}
$$

They do not change when $J$ is multiplied by a global phase $e^{i\alpha}$, because $J_x^* J_y$ and $|J_x|^2$, $|J_y|^2$ do not change. For a fully polarized wave,

$$
\energy{S_1}^2 + \energy{S_2}^2 + \energy{S_3}^2 = \left(|J_x|^2 - |J_y|^2\right)^2 + 4\,|J_x|^2|J_y|^2 = \energy{S_0}^2 .
$$

For a normalized Jones vector ($\energy{S_0} = 1$), the point $(\energy{S_1}, \energy{S_2}, \energy{S_3})$ is therefore on the unit sphere. Each parameter compares two opposite states:

- $\energy{S_1}$: horizontal minus vertical,
- $\energy{S_2}$: diagonal minus antidiagonal,
- $\energy{S_3}$: left-circular minus right-circular (with the convention of [[Jones Vectors]]).

| State | Jones vector | $\energy{S_1}$ | $\energy{S_2}$ | $\energy{S_3}$ |
| --- | --- | --- | --- | --- |
| $H$ | $(1, 0)$ | $1$ | $0$ | $0$ |
| $V$ | $(0, 1)$ | $-1$ | $0$ | $0$ |
| $D$ | $\frac{1}{\sqrt2}(1, 1)$ | $0$ | $1$ | $0$ |
| $A$ | $\frac{1}{\sqrt2}(1, -1)$ | $0$ | $-1$ | $0$ |
| $L$ | $\frac{1}{\sqrt2}(1, i)$ | $0$ | $0$ | $1$ |
| $R$ | $\frac{1}{\sqrt2}(1, -i)$ | $0$ | $0$ | $-1$ |

Thus the three pairs H/V, D/A, and L/R are the three axes of the sphere. Linear polarizations are on the equator, and circular polarizations are at the poles. All other points are elliptical polarizations.

### Angle doubling

Take a linear polarization at the angle $\signal{\alpha}$ to the x axis, $J = (\cos\signal{\alpha}, \sin\signal{\alpha})$. Then

$$
(\energy{S_1}, \energy{S_2}, \energy{S_3}) = (\cos 2\signal{\alpha},\ \sin 2\signal{\alpha},\ 0).
$$

If you turn the polarization by $\signal{\alpha}$ in physical space, the point moves by $2\signal{\alpha}$ on the equator. Thus $H$ ($0°$) and $V$ ($90°$) are opposite points on the sphere, although they are only $90°$ apart in physical space. In general, two orthogonal Jones vectors are opposite points (antipodes) on the sphere.

The same half angle appears in every Jones vector. With the sphere angles $\signal{\vartheta}$ (from the $\energy{S_1}$ axis) and $\signal{\varphi}$ (about the $\energy{S_1}$ axis), we can write

$$
J = \begin{bmatrix} \cos(\signal{\vartheta}/2) \\ e^{i\signal{\varphi}} \sin(\signal{\vartheta}/2) \end{bmatrix}
\quad\Rightarrow\quad
(\energy{S_1}, \energy{S_2}, \energy{S_3}) = (\cos\signal{\vartheta},\ \sin\signal{\vartheta}\cos\signal{\varphi},\ \sin\signal{\vartheta}\sin\signal{\varphi}).
$$

This is the same construction as the Bloch sphere of a spin-1/2 state (see [[Spinors]] and [[Stern-Gerlach-Experiment]]).

## Waveplates as rotations

The matrix $Q = \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}$ changes the polarization states in the cycle $D \Rightarrow L \Rightarrow A \Rightarrow R \Rightarrow D$.
The matrix $Q' = {\color{lightgrey} e^{i \frac{\pi}{4}}} \frac{1}{\sqrt{2}} \begin{bmatrix}1 & i \\ i & 1 \end{bmatrix}$ changes them in the cycle $H \Rightarrow L \Rightarrow V \Rightarrow R \Rightarrow H$.

We can arrange these polarization states on a sphere that represents the polarization state space:

![[PolarizationSpaces.svg|**Fig. 1** Sketch of the six polarization states H, V, D, A, L, and R on the Poincaré sphere.|400]]

We can now construct a new matrix $Q''$ that changes the polarizations in the cycle $H \Rightarrow A \Rightarrow V \Rightarrow D \Rightarrow H$.
These are all linear polarizations, so $Q''$ only turns the field in physical space. A real rotation matrix of this form turns a vector by $-\theta$:

$$
\begin{bmatrix}
\cos \theta & \sin \theta \\
-\sin \theta & \cos \theta
\end{bmatrix}
$$

Each step of the cycle moves the point by $90°$ on the equator, so the field must turn by $45°$ in physical space (angle doubling). With $\theta = 45°$ we get

$$
Q'' = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}
$$

Check: $Q'' H = \frac{1}{\sqrt2}(1, -1) = A$, $Q'' A = (0, -1) = -V$, $Q'' V = \frac{1}{\sqrt2}(1, 1) = D$, and $Q'' D = (1, 0) = H$. The sign of $-V$ is a global phase.

With the Stokes parameters, we can check the rotation axes:

- $Q$ multiplies $J_y$ by $i$. Thus $J_x^* J_y$ is multiplied by $i$, and the complex number $\energy{S_2} + i\energy{S_3}$ turns by $90°$. This is a quarter turn about the **H–V axis** ($\energy{S_1}$), and $\energy{S_1}$ does not change. A general retarder $\mathrm{diag}(1, e^{i\signal{\delta}})$ turns the sphere by the angle $\signal{\delta}$ about the same axis.
- $Q'$ is the same retarder with its axes along D and A (see [[Waveplates]]). It is a quarter turn about the **D–A axis** ($\energy{S_2}$).
- $Q''$ turns the field by $-45°$ in physical space. It is a turn by $-90°$ about the **L–R axis** ($\energy{S_3}$).

```graph3d
bounds: [-1.25, 0.95, 1.25, -0.95]
bounds3d: [[-1.45, 1.45], [-1.45, 1.45], [-1.45, 1.45]]
height: 460
width: 600
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 0.55, visible: false}, pointer: {enabled: false}}
  el: {slider: {start: 0.35, visible: false}, pointer: {enabled: false}}
elements: [
  {"type":"line3d","def":[[-1.35,0,0],[1.35,0,0]],"att":{"strokeColor":"#6b7280","strokeWidth":1.5,"lastArrow":true,"fixed":true,"highlight":false}},
  {"type":"line3d","def":[[0,-1.35,0],[0,1.35,0]],"att":{"strokeColor":"#6b7280","strokeWidth":1.5,"lastArrow":true,"fixed":true,"highlight":false}},
  {"type":"line3d","def":[[0,0,-1.35],[0,0,1.35]],"att":{"strokeColor":"#6b7280","strokeWidth":1.5,"lastArrow":true,"fixed":true,"highlight":false}},
  {"type":"curve3d","def":[[1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0],[0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],"att":{"strokeColor":"#2f9e44","strokeWidth":3,"fixed":true,"highlight":false}},
  {"type":"curve3d","def":[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0],[0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0]],"att":{"strokeColor":"#2455e6","strokeWidth":3,"fixed":true,"highlight":false}},
  {"type":"curve3d","def":[[1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0.1305,0.2588,0.3827,0.5,0.6088,0.7071,0.7934,0.866,0.9239,0.9659,0.9914,1.0,0.9914,0.9659,0.9239,0.866,0.7934,0.7071,0.6088,0.5,0.3827,0.2588,0.1305,0,-0.1305,-0.2588,-0.3827,-0.5,-0.6088,-0.7071,-0.7934,-0.866,-0.9239,-0.9659,-0.9914,-1.0,-0.9914,-0.9659,-0.9239,-0.866,-0.7934,-0.7071,-0.6088,-0.5,-0.3827,-0.2588,-0.1305,0]],"att":{"strokeColor":"#d9480f","strokeWidth":3,"fixed":true,"highlight":false}},
  {"type":"point3d","def":[1,0,0],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"point3d","def":[-1,0,0],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"point3d","def":[0,1,0],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"point3d","def":[0,-1,0],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"point3d","def":[0,0,1],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"point3d","def":[0,0,-1],"att":{"size":4,"fixed":true,"highlight":false,"withLabel":false,"fillColor":"#222222","strokeColor":"#222222"}},
  {"type":"text3d","def":[[1.12,0,0.1],"H"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"middle"}},
  {"type":"text3d","def":[[-1.12,0,0.1],"V"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"middle"}},
  {"type":"text3d","def":[[0,1.12,0.1],"D"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"middle"}},
  {"type":"text3d","def":[[0,-1.12,0.1],"A"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"middle"}},
  {"type":"text3d","def":[[0.1,0,1.12],"L"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"left"}},
  {"type":"text3d","def":[[0.1,0,-1.12],"R"],"att":{"fontSize":17,"fixed":true,"highlight":false,"anchorX":"left"}},
  {"type":"text3d","def":[[1.42,0,-0.1],"S₁"],"att":{"fontSize":15,"fixed":true,"highlight":false,"anchorX":"middle","strokeColor":"#6b7280"}},
  {"type":"text3d","def":[[0,1.42,-0.1],"S₂"],"att":{"fontSize":15,"fixed":true,"highlight":false,"anchorX":"middle","strokeColor":"#6b7280"}},
  {"type":"text3d","def":[[0,0,1.45],"S₃"],"att":{"fontSize":15,"fixed":true,"highlight":false,"anchorX":"left","strokeColor":"#6b7280"}}
]
```

**Fig. 2** Poincaré sphere with the six basic states. The blue great circle $D \to L \to A \to R$ is the path of $Q$ (rotation about the H–V axis). The orange great circle $H \to L \to V \to R$ is the path of $Q'$ (rotation about the D–A axis). The green equator $H \to A \to V \to D$ is the path of $Q''$ (rotation about the L–R axis).

The animation below shows a diagonal input that passes a retarder $\mathrm{diag}(1, e^{i\signal{\delta}})$ with a retardance $\signal{\delta}$ that grows from $0$ to $2\pi$. The field ellipse changes, and the Stokes point moves once around the blue great circle of Fig. 2.

```manim
const { Line, Arrow, Dot, Circle, Text, ParametricFunction, ValueTracker, FadeIn, linear } = manim;

// Input D through diag(1, e^{i delta}): field (cos t, cos(t + delta)), Stokes (S2, S3) = (cos delta, sin delta).
const E = [-3.9, -0.3, 0], se = 1.6;
const tip = (t, d) => [E[0] + se * Math.cos(t), E[1] + se * Math.cos(t + d), 0];
const S = [3.0, -0.3, 0], rs = 2.1;
const sp = (d) => [S[0] + rs * Math.cos(d), S[1] + rs * Math.sin(d), 0];
const T = new ValueTracker(0);
const Dl = new ValueTracker(0);
const lbl = (txt, p, size, color) => new Text({ text: txt, fontSize: size, color: color }).moveTo(p);

const fixedParts = [
  new Line({ start: [E[0] - 2.0, E[1], 0], end: [E[0] + 2.0, E[1], 0], color: '#777777', strokeWidth: 2 }),
  new Line({ start: [E[0], E[1] - 2.0, 0], end: [E[0], E[1] + 2.0, 0], color: '#777777', strokeWidth: 2 }),
  lbl('field at z = 0', [E[0], 2.6, 0], 26, '#ffffff'),
  new Circle({ radius: rs, color: '#888888', strokeWidth: 2, fillOpacity: 0 }).moveTo(S),
  new Line({ start: [S[0] - 2.6, S[1], 0], end: [S[0] + 2.6, S[1], 0], color: '#555555', strokeWidth: 2 }),
  new Line({ start: [S[0], S[1] - 2.6, 0], end: [S[0], S[1] + 2.6, 0], color: '#555555', strokeWidth: 2 }),
  lbl('great circle ⊥ H–V axis', [S[0], 2.85, 0], 26, '#ffffff'),
  lbl('S₂', [S[0] + 2.85, S[1] - 0.3, 0], 22, '#999999'),
  lbl('S₃', [S[0] + 0.35, S[1] + 2.75, 0], 22, '#999999'),
  lbl('D', [S[0] + 2.4, S[1] + 0.3, 0], 28, '#a3e635'),
  lbl('L', [S[0] - 0.3, S[1] + 2.4, 0], 28, '#a3e635'),
  lbl('A', [S[0] - 2.4, S[1] + 0.3, 0], 28, '#a3e635'),
  lbl('R', [S[0] - 0.3, S[1] - 2.4, 0], 28, '#a3e635'),
  lbl('S₁ (H–V) points out of the screen', [S[0], -3.4, 0], 20, '#999999'),
];

let parts = [], readout = null, lastKey = '';
const redraw = () => {
  const t = T.getValue(), d = Dl.getValue();
  if (parts.length) scene.remove(...parts);
  const p = tip(t, d), q = sp(d);
  parts = [
    new ParametricFunction({ func: (u) => tip(u, d), tRange: [0, 2 * Math.PI], numSamples: 120, color: '#38bdf8', strokeWidth: 3 }),
    Math.hypot(p[0] - E[0], p[1] - E[1]) > 0.1
      ? new Arrow({ start: E, end: p, color: '#f59e0b', buff: 0, strokeWidth: 5 })
      : new Dot({ point: E, color: '#f59e0b', radius: 0.06 }),
    new Line({ start: S, end: q, color: '#f59e0b', strokeWidth: 2 }),
    new Dot({ point: q, color: '#f59e0b', radius: 0.11 }),
  ];
  if (d > 0.03) parts.unshift(new ParametricFunction({ func: (u) => sp(u), tRange: [0, d], numSamples: 80, color: '#2455e6', strokeWidth: 6 }));
  scene.add(...parts);
  const key = (d / Math.PI).toFixed(2);
  if (key !== lastKey) {
    lastKey = key;
    if (readout) scene.remove(readout);
    readout = lbl('δ = ' + key + ' π', [E[0], -3.0, 0], 28, '#ffffff');
    scene.add(readout);
  }
};
const driver = new Dot({ point: E, radius: 0.01, color: '#000000' });
driver.addUpdater(() => redraw());

scene.add(driver);
redraw();
await scene.play(...fixedParts.map((m) => new FadeIn(m)));
await scene.play(Dl.animateTo(2 * Math.PI, { duration: 13, rateFunc: linear }), T.animateTo(26 * Math.PI, { duration: 13, rateFunc: linear }));
driver.clearUpdaters();
redraw();
await scene.wait(1);
```

**Fig. 3** A retarder with the growing retardance $\signal{\delta}$ acts on a diagonal input. Left: the real field (orange arrow) and its path (blue). Right: the Stokes point moves on the great circle perpendicular to the H–V axis, through $D \to L \to A \to R \to D$. The angle on the sphere is equal to $\signal{\delta}$.

>[!note]
> The matrices
>
> $\begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}$, ${\color{grey} e^{i \frac{\pi}{4}}} {\color{blue} \frac{1}{\sqrt{2}} } \begin{bmatrix} 1 & i \\ i & 1 \end{bmatrix}$, and ${\color{blue} \frac{1}{\sqrt{2}} } \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}$
>
> are all unitary $2\times 2$ matrices ($U^\dagger U = 1$), so they are elements of the group $U(2)$.

These matrices turn the *Poincaré sphere* <u>without a change of the length</u> of the [[Jones Vectors]].

> [!note] From $U(2)$ to rotations of the sphere
> Rotations in 3D space $\mathbb{R}^3$ are matrices $R$ with $R^T R = 1$ and $\det R = 1$. They keep the length of every vector and they form the group $SO(3)$. The larger group $O(3)$ also contains reflections ($\det R = -1$).
>
> A unitary Jones matrix acts on the sphere as follows. With the Pauli matrices, the Stokes parameters of a normalized Jones vector are
> $$ J J^\dagger = \frac{1}{2}\left(\energy{S_0}\,\mathbb 1 + \energy{S_1}\,\sigma_z + \energy{S_2}\,\sigma_x + \energy{S_3}\,\sigma_y\right). $$
> A unitary matrix $U$ changes $J J^\dagger$ into $U J J^\dagger U^\dagger$. This gives a new point on the sphere with the same length.
>
> - Write $U = e^{i\alpha}\,U_0$ with $U_0 \in SU(2)$. The global phase $e^{i\alpha}$ cancels in $U J J^\dagger U^\dagger$, so only $U_0$ acts on the sphere.
> - Each $U_0 \in SU(2)$ gives a proper rotation in $SO(3)$, never a reflection. The two matrices $U_0$ and $-U_0$ give the same rotation, so the map $SU(2) \to SO(3)$ is two-to-one.
> - A retardance $\signal{\delta}$ gives a rotation by the angle $\signal{\delta}$ on the sphere. A physical turn of the polarization by $\signal{\alpha}$ gives a rotation by $2\signal{\alpha}$.
>
> This two-to-one map is the same relation between $SU(2)$ and $SO(3)$ that defines [[Spinors]].

## References

- [YouTube: Polarizations and SU(2) Matrices](https://www.youtube.com/watch?v=qICXIY5Dynk)
- [Wikipedia: Poincaré-Kugel](https://de.wikipedia.org/wiki/Poincar%C3%A9-Kugel)

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{S_0}$, $\energy{S_1}$, $\energy{S_2}$, $\energy{S_3}$ | $1$ | Stokes parameters | The total intensity and the three intensity differences of the wave, normalized here with $\energy{S_0} = 1$. |
| $\signal{\alpha}$ | $\unit{rad}$ | Polarization angle | The angle of a linear polarization to the x axis. |
| $\signal{\vartheta}$, $\signal{\varphi}$ | $\unit{rad}$ | Sphere angles | The polar angle from the $\energy{S_1}$ axis and the azimuth about it. |
| $\signal{\delta}$ | $\unit{rad}$ | Retardance | The phase difference that a waveplate adds between its two axes. |

---
title: "Waveplates"
---

> [!TLDR]
> A waveplate is a birefringent plate that delays one field component relative to the other. Its Jones matrix changes one polarization into another, for example diagonal into circular polarization.

A **waveplate** changes one polarization into another with a *phase delay*.

When an electromagnetic (light) wave passes through a medium, it travels more slowly than in a vacuum. Thus the wave that went through the medium has a phase shift relative to a wave that did not.

In a **birefringent crystal** (German: „Doppelbrechung”), the refractive index is different for the two perpendicular field directions. These two directions are the *slow axis* (larger index) and the *fast axis* (smaller index). After a plate with the thickness $\mechanical{d}$, the two components have the relative phase

$$
\signal{\phi} = \frac{2\pi\,\signal{\Delta n}\,\mechanical{d}}{\signal{\lambda_0}}
$$

where $\signal{\Delta n}$ is the difference of the two refractive indices and $\signal{\lambda_0}$ is the vacuum wavelength. A *quarter-wave plate* has $\signal{\phi} = \pi/2$. A *half-wave plate* has $\signal{\phi} = \pi$.

The plate does not absorb light. It only changes the phase difference between the components, so its Jones matrix is unitary.

## Quarter Waveplate

Put the axes of the plate along x and y. When the plate adds a *quarter phase* ($\pi/2$) to the vertical component relative to the horizontal component, the Jones matrix is

$$
Q = \begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix}
$$

> [!note] Sign convention
> The factor $i = e^{i\pi/2}$ adds the phase $+\pi/2$ to the y component. With the time convention $e^{i(\signal{\omega}\signal{t} - \signal{k}\mechanical{z})}$ of [[Jones Vectors]], the y component then *leads* the x component by a quarter cycle. Thus, in this note, y is the fast axis and x is the slow axis of $Q$. Texts that use $e^{i(\signal{k}\mechanical{z} - \signal{\omega}\signal{t})}$ write the same plate with $-i$.

The plate changes a diagonal polarization $\left|D\right>$ into a left-circular polarization $\left|L\right>$. The horizontal component does not change:

$$
Q D = L
$$

$$
\begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ 1
\end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ i
\end{bmatrix}
$$

A second pass gives the antidiagonal polarization, which is perpendicular to the original diagonal polarization. Two passes through a quarter waveplate act as one half waveplate ($Q^2 = \mathrm{diag}(1, -1)$):

$$
Q L = A
$$

$$
\begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ i
\end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ -1
\end{bmatrix}
$$

A third pass gives the right-circular polarization:

$$
Q A = R
$$

$$
\begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ -1
\end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ -i
\end{bmatrix}
$$

A fourth pass gives the original diagonal polarization again ($Q^4 = 1$):

$$
Q R = D
$$

$$
\begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ -i
\end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ 1
\end{bmatrix}
$$

Each pass adds $\pi/2$ to the phase of the y component. Thus the cycle $D \to L \to A \to R \to D$ is the phase difference $0 \to \pi/2 \to \pi \to 3\pi/2 \to 2\pi$.

## Elliptical Polarization

A plate with a different thickness gives a different phase difference $\signal{\phi}$:

$$
\begin{bmatrix}
1 & 0 \\ 0 & e^{i\signal{\phi}}
\end{bmatrix}
$$

If $\signal{\phi}$ is not a multiple of $\pi/2$, the output from a diagonal input is **elliptical polarization**. The real field at a fixed position is $(\cos\signal{t}, \cos(\signal{t}+\signal{\phi}))$ (for $\signal{\omega} = 1$). The tip of the field vector moves on an ellipse between the line $D$ ($\signal{\phi} = 0$), the circle $L$ ($\signal{\phi} = \pi/2$), and the line $A$ ($\signal{\phi} = \pi$).

```graph
bounds: [-1.5, 1.6, 12.3, -1.94]
height: 200
width: 780
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: line, def: [[-1.25, 0], [1.25, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[0, -1.25], [0, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[1.45, 0], [3.95, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[2.7, -1.25], [2.7, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[4.15, 0], [6.65, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[5.4, -1.25], [5.4, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[6.85, 0], [9.35, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[8.1, -1.25], [8.1, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[9.55, 0], [12.05, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[10.8, -1.25], [10.8, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: curve, def: [f:cos(x), f:cos(x), 0, 6.283185307], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [f:2.7+cos(x), f:cos(x+PI/4), 0, 6.283185307], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [f:5.4+cos(x), f:cos(x+PI/2), 0, 6.283185307], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [f:8.1+cos(x), f:cos(x+3*PI/4), 0, 6.283185307], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [f:10.8+cos(x), f:cos(x+PI), 0, 6.283185307], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[3.7, 0.7071], [3.6004, 0.3291]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d9480f', strokeWidth: 3, fixed: true}},
  {type: line, def: [[6.4, 0], [6.3004, -0.435]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d9480f', strokeWidth: 3, fixed: true}},
  {type: line, def: [[7.6839, -0.3487], [7.3298, 0.0937]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d9480f', strokeWidth: 3, fixed: true}},
  {type: text, def: [0, -1.6, 'φ = 0 (D)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.7, -1.6, 'φ = π/4'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [5.4, -1.6, 'φ = π/2 (L)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [8.1, -1.6, 'φ = 3π/4'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [10.8, -1.6, 'φ = π (A)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Path of the real field vector $(\cos\signal{t}, \cos(\signal{t}+\signal{\phi}))$ for five phase differences, with x to the right and y up. The arrows show the direction of motion: the field turns clockwise for $0 < \signal{\phi} < \pi$.

### Examples for Elliptical Polarization

Elliptical polarization between D and L ($0 < \signal{\phi} < \pi/2$):

$$
\frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ e^{i\frac{\pi}{4}}
\end{bmatrix}
$$

Elliptical polarization between L and A ($\pi/2 < \signal{\phi} < \pi$):

$$
\frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ e^{i\frac{7\pi}{8}}
\end{bmatrix}
$$

The animation below increases the phase difference of the plate continuously from $0$ to $2\pi$ for a diagonal input. The output passes through the full cycle $D \to L \to A \to R \to D$.

```manim
const { Line, Arrow, Dot, Rectangle, Triangle, Text, ParametricFunction, ValueTracker, FadeIn, linear } = manim;

// Input D, plate diag(1, e^{i delta}): output field (cos t, cos(t + delta)).
const C = [2.0, 0.3, 0], s = 1.7;
const tip = (t, d) => [C[0] + s * Math.cos(t), C[1] + s * Math.cos(t + d), 0];
const T = new ValueTracker(0);
const Dl = new ValueTracker(0);

const title = new Text({ text: 'Diagonal light through a plate with growing retardance δ', fontSize: 26, color: '#ffffff' }).moveTo([0, 3.5, 0]);
const axes = [
  new Line({ start: [C[0] - 2.2, C[1], 0], end: [C[0] + 2.2, C[1], 0], color: '#777777', strokeWidth: 2 }),
  new Line({ start: [C[0], C[1] - 2.2, 0], end: [C[0], C[1] + 2.2, 0], color: '#777777', strokeWidth: 2 }),
];
const plateLabel = new Text({ text: 'plate thickness ∝ δ', fontSize: 22, color: '#bbbbbb' }).moveTo([-4.2, -1.9, 0]);
const outLabel = new Text({ text: 'output field', fontSize: 22, color: '#bbbbbb' }).moveTo([C[0], -2.15, 0]);

// State row: D, L, A, R, D at delta = 0, pi/2, pi, 3pi/2, 2pi.
const X0 = -0.4, dx = 1.2, rowY = -3.2;
const row = ['D', 'L', 'A', 'R', 'D'].map((n, i) => new Text({ text: n, fontSize: 30, color: '#a3e635' }).moveTo([X0 + dx * i, rowY, 0]));
const rowLine = new Line({ start: [X0, rowY + 0.45, 0], end: [X0 + 4 * dx, rowY + 0.45, 0], color: '#555555', strokeWidth: 2 });

let plate = null, path = null, arrow = null, marker = null, readout = null, lastKey = '';
const redraw = () => {
  const t = T.getValue(), d = Dl.getValue();
  if (plate) scene.remove(plate, path, arrow, marker);
  plate = new Rectangle({ width: 0.3 + 1.4 * d / (2 * Math.PI), height: 3.0, color: '#38bdf8', fillOpacity: 0.3 }).moveTo([-4.2, 0.3, 0]);
  path = new ParametricFunction({ func: (u) => tip(u, d), tRange: [0, 2 * Math.PI], numSamples: 120, color: '#38bdf8', strokeWidth: 3 });
  const p = tip(t, d);
  arrow = Math.hypot(p[0] - C[0], p[1] - C[1]) > 0.1
    ? new Arrow({ start: C, end: p, color: '#f59e0b', buff: 0, strokeWidth: 5 })
    : new Dot({ point: C, color: '#f59e0b', radius: 0.06 });
  marker = new Dot({ point: [X0 + 4 * dx * d / (2 * Math.PI), rowY + 0.45, 0], color: '#f59e0b', radius: 0.1 });
  scene.add(plate, path, arrow, marker);
  const key = (d / Math.PI).toFixed(2);
  if (key !== lastKey) {
    lastKey = key;
    if (readout) scene.remove(readout);
    readout = new Text({ text: 'δ = ' + key + ' π', fontSize: 28, color: '#ffffff' }).moveTo([-4.2, 2.4, 0]);
    scene.add(readout);
  }
};
const driver = new Dot({ point: C, radius: 0.01, color: '#000000' });
driver.addUpdater(() => redraw());

scene.add(...axes, rowLine, ...row, driver);
redraw();
await scene.play(new FadeIn(title), new FadeIn(plateLabel), new FadeIn(outLabel));
await scene.play(T.animateTo(2 * Math.PI, { duration: 1.5, rateFunc: linear }));
await scene.play(Dl.animateTo(2 * Math.PI, { duration: 13, rateFunc: linear }), T.animateTo(28 * Math.PI, { duration: 13, rateFunc: linear }));
driver.clearUpdaters();
redraw();
await scene.wait(1);
```

**Fig. 2** A diagonal input passes a birefringent plate whose retardance $\signal{\delta}$ grows from $0$ to $2\pi$ (the plate width on the left grows with $\signal{\delta}$). The output field (orange arrow) and its path (blue) pass through $D \to L \to A \to R \to D$. The marker in the lower row shows the current state.

## Rotated Quarter Waveplate

Now turn the quarter waveplate in its plane. We use a matrix $G$ that changes between our coordinate system and the coordinate system of the plate:

$$
G = \begin{bmatrix}
\cos 45° & -\sin 45° \\
\sin 45° & \cos 45°
\end{bmatrix}
= \begin{bmatrix}
\cos \frac{\pi}{4} & -\sin \frac{\pi}{4} \\
\sin \frac{\pi}{4} & \cos \frac{\pi}{4}
\end{bmatrix}
= \begin{bmatrix} \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{2}}\\ \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \end{bmatrix}
= \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}
$$

To change back to the original coordinate system, we need the inverse matrix. It turns by $-45°$, and it is equal to the transpose $G^T$:

$$
G^{-1} = G^T = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}
$$

The procedure has three steps: change into the coordinate system of the plate with $G$, apply the plate matrix $Q$, and change back with $G^{-1}$:

$$
Q' = G^{-1} {\color{purple} Q} {\color{brown} G}
$$

$$
=\frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}
{\color{purple} \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}}
{\color{brown} \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}}
$$

$$
= \frac{1}{2} \begin{bmatrix}
1+i & -1+i \\
-1+i & 1+i
\end{bmatrix}
$$

$$
= \frac{1}{\sqrt{2}} \begin{bmatrix}
1 & i \\ i & 1
\end{bmatrix} {\color{lightgrey} e^{i \frac{\pi}{4}}}
$$

> [!note] Which way is the plate turned?
> $G$ turns the field vector by $+45°$. This is the same as a description of the field in axes that are turned by $-45°$. Thus $Q' = R(-45°)\,Q\,R(45°)$ is a plate that is turned by $-45°$ (clockwise) in the usual active convention.
>
> Check with the eigenvectors: $Q' A = A$ and $Q' D = i D$. The slow axis (factor $1$, like x for $Q$) is along $A$ at $-45°$. The fast axis (factor $i$, like y for $Q$) is along $D$ at $+45°$.
>
> A plate turned by $+45°$ is $R(45°)\,Q\,R(-45°)$. Its axes are interchanged, so it changes $H$ into $R$ instead of $L$.

> [!note]
> The factor $e^{i \frac{\pi}{4}}$ is a global phase. It changes the phase of both components equally, which is the same as a small shift along the direction of travel. It does not change the polarization, so we can ignore it.

If we apply the turned plate to a horizontally polarized wave, we get a left-circularly polarized wave:

$$
Q' {\color{blue} H} = {\color{lightgrey} e^{i \frac{\pi}{4}}} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 & i \\ i & 1
\end{bmatrix}  {\color{blue} \begin{bmatrix}
1 \\ 0
\end{bmatrix}} = {\color{lightgrey} e^{i \frac{\pi}{4}}} \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ i
\end{bmatrix} = {\color{lightgrey} e^{i \frac{\pi}{4}}} L
$$

Physically: $H = (D + A)/\sqrt{2}$ has equal parts along the two plate axes. The plate delays one part by a quarter cycle relative to the other, which gives circular light.

If we apply this plate again and again (and ignore the global phase), we get this cycle:

$$
Q' H = L
$$

$$
Q' L = V
$$

$$
Q' V = R
$$

$$
Q' R = H
$$

On the [[Pointcaré Sphere|Poincaré sphere]], $Q$ turns the states about the H–V axis, and $Q'$ turns them about the D–A axis.

## Arbitrary rotations of the Waveplate

When we turn the plate by an arbitrary angle, we change the axis about which the plate turns the polarization state. With

$$
G_{\theta} = \begin{bmatrix}
\cos \theta & -\sin \theta \\
\sin \theta & \cos \theta
\end{bmatrix}
$$

the same procedure gives

$$
Q' = G_{\theta}^{-1} {\color{purple} Q} {\color{brown} G_{\theta}}
$$

$$
= \begin{bmatrix}
\cos \theta & \sin \theta \\
-\sin \theta & \cos \theta
\end{bmatrix}
{\color{purple} \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}}
{\color{brown}
\begin{bmatrix}
\cos \theta & -\sin \theta \\
\sin \theta & \cos \theta
\end{bmatrix}}
$$

$$
= \begin{bmatrix}
\cos^2\theta + i \sin^2\theta & (i-1) \cos\theta \sin\theta \\
(i-1) \cos\theta \sin\theta & \sin^2\theta + i \cos^2\theta
\end{bmatrix}
$$

As in the 45° case, this matrix describes a plate whose slow axis is turned by $-\theta$ from the x axis. For a plate turned by $+\theta$ (counterclockwise), replace $\theta$ with $-\theta$. Then the off-diagonal elements change to $(1-i)\cos\theta\sin\theta$.

Limiting cases:

- $\theta = 0$ gives $Q$ again.
- $\theta = 45°$ gives the matrix $Q'$ from above.
- $\theta = 90°$ gives $\mathrm{diag}(i, 1) = i\,\mathrm{diag}(1, -i)$: the axes are interchanged, and the plate turns the states in the opposite direction.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\signal{\phi}$, $\signal{\delta}$ | $\unit{rad}$ | Retardance | The phase difference between the slow and the fast component after the plate. |
| $\signal{\Delta n}$ | $1$ | Birefringence | The difference between the refractive indices of the slow and the fast axis. |
| $\mechanical{d}$ | $\unit{m}$ | Plate thickness | The thickness of the birefringent plate. |
| $\signal{\lambda_0}$ | $\unit{m}$ | Vacuum wavelength | The wavelength of the light in a vacuum. |
| $\signal{\omega}$ | $\unit{rad/s}$ | Angular frequency | The rate of the oscillation in time. |
| $\signal{k}$ | $\unit{rad/m}$ | Angular wavenumber | The rate of the oscillation in space. |
| $\signal{t}$ | $\unit{s}$ | Time | The time at which the field is evaluated. |
| $\mechanical{z}$ | $\unit{m}$ | Position | The position along the direction of travel. |

---
title: "Legendre transformation"
---

> [!TLDR]
> The Legendre transformation describes a convex function by the intercepts of its tangent lines as a function of their slope $p$. In mechanics it changes the Lagrangian $\energy{L}(\dot q)$ into the Hamiltonian $\energy{H}(p)=p\dot q-\energy{L}$.

Relates the [[Hamiltonian Equation]] with the [[Lagrange Equation]].

## Idea

A convex curve $y=f(x)$ has exactly one tangent line for each slope $p$. Thus we can describe the curve in two ways:

- by its points $(x, f(x))$, or
- by its tangent lines: for each slope $p$, give where the tangent line crosses the vertical axis.

The Legendre transformation uses the second description. It changes the variable from $x$ to the slope $p=f'(x)$ and keeps all the information in $f$.

## Definition

For a convex function $f(x)$, the Legendre transformation is

$$
g(p) = \sup_x\,\bigl[p\,x - f(x)\bigr]. \tag{1}
$$

If $f$ is differentiable and strictly convex, the maximum is at the point $x$ where the derivative of $px-f(x)$ is zero, that is, where $f'(x)=p$. Then

$$
g(p) = p\,x - f(x), \qquad \text{with } p = f'(x). \tag{2}
$$

**Geometric meaning.** The tangent line at $x$ is $y=f(x)+p\,(t-x)$ in the coordinate $t$. At $t=0$ it has the value $f(x)-px=-g(p)$. Thus the intercept of the tangent line with the vertical axis is $-g(p)$. Eq. (1) gives the same number: $g(p)$ is the largest vertical distance between the line $y=px$ and the curve $y=f(x)$. This distance is largest where the curve is parallel to the line, that is, at the tangent point.

**Inverse.** The derivative of Eq. (2) is $g'(p)=x$. Thus the roles of $x$ and $p$ change places, and applying the transformation a second time gives $f$ again.

## Example: $f(x)=x^2/2$

The slope is $p=f'(x)=x$, so $x=p$. Eq. (2) gives

$$
g(p) = p\cdot p - \frac{p^2}{2} = \frac{p^2}{2}. \tag{3}
$$

For $p=1.5$, the tangent point is $x=1.5$, $f(1.5)=1.125$. The tangent line is $y=1.5\,x-1.125$, and its intercept is $-1.125=-g(1.5)$.

```graph
bounds: [-1.25, 3.5, 3.0, -1.9]
height: 420
width: 560
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:1.5*x, -0.5, 2.25], att: {strokeColor: '#888888', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:1.5*x-1.125, -0.45, 2.9], att: {strokeColor: '#e67e22', strokeWidth: 3, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:x*x/2, -1.2, 2.55], att: {strokeColor: '#1f4e8c', strokeWidth: 4, fixed: true, highlight: false}},
  {type: line, def: [[1.5, 1.125], [1.5, 2.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#c0392b', strokeWidth: 3, fixed: true, highlight: false}},
  {type: point, def: [1.5, 1.125], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e67e22', strokeColor: '#e67e22'}},
  {type: point, def: [0, -1.125], att: {size: 4, fixed: true, withLabel: false, fillColor: '#c0392b', strokeColor: '#c0392b'}},
  {type: text, def: [1.42, 1.6, 'g(p)'], att: {fixed: true, fontSize: 15, strokeColor: '#c0392b', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.12, -1.06, 'intercept −g(p)'], att: {fixed: true, fontSize: 15, strokeColor: '#c0392b', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.62, 0.95, 'tangent point x = 1.5'], att: {fixed: true, fontSize: 14, strokeColor: '#e67e22', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, -0.7, 'f(x) = x²/2'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, -1.05, 'tangent, slope p = 1.5'], att: {fixed: true, fontSize: 14, strokeColor: '#e67e22', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, -1.4, 'line y = p·x'], att: {fixed: true, fontSize: 14, strokeColor: '#888888', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.95, -0.25, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.08, 3.35, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** The convex function $f(x)=x^2/2$ and its tangent line with slope $p=1.5$. The tangent line crosses the vertical axis at $-g(p)$. The red vertical segment shows the same value $g(p)$ as the largest distance between the line $y=px$ and the curve.

```graph
bounds: [-2.6, 2.9, 2.6, -0.55]
height: 300
width: 560
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:x*x/2, -2.25, 2.25], att: {strokeColor: '#c0392b', strokeWidth: 3, fixed: true, highlight: false}},
  {type: line, def: [[1.5, 0], [1.5, 1.125]], att: {straightFirst: false, straightLast: false, strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true, highlight: false}},
  {type: point, def: [1.5, 1.125], att: {size: 4, fixed: true, withLabel: false, fillColor: '#c0392b', strokeColor: '#c0392b'}},
  {type: text, def: [1.6, 0.95, 'p = 1.5, g = 1.125'], att: {fixed: true, fontSize: 14, strokeColor: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.9, 2.5, 'g(p) = p²/2'], att: {fixed: true, fontSize: 14, strokeColor: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.55, -0.3, 'p'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.08, 2.75, 'g'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 2** The Legendre transformation $g(p)=p^2/2$ of $f(x)=x^2/2$. The point marks the value that belongs to the tangent line in Fig. 1.

```manim
const { Axes, Dot, Line, Text, ValueTracker, Create, FadeIn, linear, smooth } = manim;

// f(x) = x^2/2; tangent of slope p touches at x = p and crosses x = 0 at -g(p) = -p^2/2.
const f = (x) => x * x / 2;
const g = (p) => p * p / 2;

const axL = new Axes({ xRange: [-2.5, 2.5, 1], yRange: [-2.5, 3, 1], xLength: 5.2, yLength: 5.2, tips: false,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([-3.4, -0.3, 0]);
const axR = new Axes({ xRange: [-2.5, 2.5, 1], yRange: [-2.5, 3, 1], xLength: 5.2, yLength: 5.2, tips: false,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([3.4, -0.3, 0]);
const labs = [
  new Text({ text: 'f(x) = x²/2 and tangent', fontSize: 22 }).moveTo(axL.c2p(0, 3.5)),
  new Text({ text: 'g(p) = intercept × (−1)', fontSize: 22 }).moveTo(axR.c2p(0, 3.5)),
  new Text({ text: 'x', fontSize: 20 }).moveTo(axL.c2p(2.7, -0.3)),
  new Text({ text: 'p', fontSize: 20 }).moveTo(axR.c2p(2.7, -0.3)),
];
const curve = axL.plot(f, { xRange: [-2.3, 2.3], color: '#58c4dd', strokeWidth: 4 });
scene.add(axL, axR, ...labs);
await scene.play(new Create(curve, { duration: 1.2 }));

const p = new ValueTracker(-2);
let parts = [];
const draw = () => {
  const s = p.getValue();
  if (parts.length) scene.remove(...parts);
  // Clip the tangent y = s x - g(s) to the box -2.5 <= x <= 2.5, -2.5 <= y <= 3.
  let a = -2.5, b = 2.5;
  if (Math.abs(s) > 1e-6) {
    const u = (-2.5 + g(s)) / s, v = (3 + g(s)) / s;
    a = Math.max(a, Math.min(u, v)); b = Math.min(b, Math.max(u, v));
  }
  const tangent = new Line({ start: axL.c2p(a, s * a - g(s)), end: axL.c2p(b, s * b - g(s)), color: '#ff862f', strokeWidth: 3 });
  const touch = new Dot({ point: axL.c2p(s, f(s)), color: '#ff862f', radius: 0.08 });
  const icpt = new Dot({ point: axL.c2p(0, -g(s)), color: '#fc6255', radius: 0.1 });
  const trace = axR.plot(g, { xRange: [-2, Math.max(-1.99, s)], color: '#fc6255', strokeWidth: 4 });
  const now = new Dot({ point: axR.c2p(s, g(s)), color: '#fc6255', radius: 0.1 });
  parts = [tangent, touch, icpt, trace, now];
  scene.add(...parts);
};
const driver = new Dot({ point: [0, -10, 0], radius: 0.01 });
driver.addUpdater(() => draw());
draw();
scene.add(driver);
await scene.wait(0.5);
await scene.play(p.animateTo(2, { duration: 9, rateFunc: linear }));
await scene.play(p.animateTo(1.5, { duration: 1.2, rateFunc: smooth }));
driver.clearUpdaters();
await scene.wait(1.5);
```

**Fig. 3** Animation of the tangent line as its slope $p$ increases from $-2$ to $2$. The red dot on the vertical axis (left) is the intercept $-g(p)$. The right panel plots $g(p)$ for each slope and traces the parabola $g(p)=p^2/2$.

## Application in mechanics

The Lagrangian $\energy{L}(q,\dot q,t)$ is usually convex in the velocity $\dot q$. Apply the transformation to the variable $\dot q$, and keep $q$ and $t$ as fixed parameters:

$$
p = \frac{\partial\energy{L}}{\partial\dot q}, \qquad
\energy{H}(q,p,t) = p\,\dot q - \energy{L}(q,\dot q,t). \tag{4}
$$

The momentum $p$ is the slope of $\energy{L}$ with respect to $\dot q$, and the Hamiltonian $\energy{H}$ is the transformed function. The inverse relation $g'(p)=x$ becomes $\dot q=\partial\energy{H}/\partial p$, the first of Hamilton's equations.

**Example.** For a particle with $\energy{L}=\frac12\mechanical{m}\dot q^2-\energy{V}(q)$:

**Step 1.** The slope is $p=\mechanical{m}\dot q$, so $\dot q=p/\mechanical{m}$.

**Step 2.** Insert this into Eq. (4):

$$
\energy{H} = p\,\frac{p}{\mechanical{m}} - \frac12\mechanical{m}\left(\frac{p}{\mechanical{m}}\right)^2 + \energy{V}(q) = \frac{p^2}{2\mechanical{m}} + \energy{V}(q).
$$

The kinetic part is the same calculation as Eq. (3), with the factor $\mechanical{m}$. The potential energy does not depend on $\dot q$, so it only changes sign. The result is the total energy. For a full treatment, see [[12.02 Legendre Transformation]].

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | Kinetic energy minus potential energy, the function that is transformed. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Legendre transformation of the Lagrangian with respect to the velocity. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | Energy of position of the particle. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the particle. |
| $q,\dot q$ | — | Generalized coordinate and velocity | Coordinate of the system and its time derivative. |
| $p$ | — | Generalized momentum | Slope of the Lagrangian with respect to the velocity. |
| $t$ | $\unit{s}$ | Time | Parameter that the transformation keeps fixed. |

---
title: "Principle of Least Action"
---

> [!TLDR]
> The physical path makes the action $\energy{S}=\int\energy{\mathcal L}\,dt$ stationary among all paths with the same endpoints. This condition gives the Euler–Lagrange equation.

## Lagrangian and action

From the **Lagrangian**:

$$
\begin{align*}
\energy{\mathcal{L}} &= \energy{T} - \energy{V} \\
&= \energy{E_{kin}} - \energy{E_{pot}} \\
&= \frac{1}{2} \mechanical{m} \mechanical{v}^2 - \energy{V}(\mechanical{x})
\end{align*}
$$

where
- $\mechanical{m}$ is the mass of an object (at position $\mechanical{x}$)
- $\mechanical{v} = \frac{d}{dt} \mechanical{x} = \dot{\mechanical{x}}$ is the velocity of the object
- $\energy{V}(\mechanical{x})$ is the potential energy at position $\mechanical{x}$ <br>(i.e. $\mechanical{m}\,\mechanical{g}\,\mechanical{h}$ of a mass in gravity)

**Action** $\energy{S}$ is the integral of the Lagrangian over time, from a start time $t_1$ to an end time $t_2$:

$$
\energy{S} = \int_{t_1}^{t_2} \left( \energy{E_{kin}} - \energy{E_{pot}} \right) dt \tag{1}
$$

The action is one number for one complete path. A different path between the same endpoints gives a different number. The principle says: the path that nature selects is the path for which this number is stationary.

> [!note]
> Dependent on the literature, the symbols $A$ or $I$ may be used for Action.

> [!note]
> The **Principle of Least Action** is related to the **Principle of Least Time** for the propagation of light in Optics and the **Principle of Least Distance**

> [!example] Examples
> Examples of analogous variational principles (these are not instances of $\delta \energy{S} = 0$):
> - Running on a beach vs. swimming in water to reach a goal (least time, as in Fermat's principle).
> - The *Catenary line* minimizes the static potential energy of a chain or rope.
> - Refraction of light with a medium where the speed of light is reduced (Fermat's principle of least time).
>
> The action of a physical path is stationary ($\delta \energy{S} = 0$), but it is not necessarily a minimum.

> [!note]
> - the **Kinetic Energy** $\energy{T}$ is a function of **velocities**
> - the **Potential Energy** $\energy{V}$ is a function of **positions**

## Varied paths

Assume that the function of the path $g$ over time $t$ is the sum of the path of least action $\hat{g}$, an added (error) function $f$, and a scaling factor $α$:

$$
g = \hat{g} + α f \tag{2}
$$

![[PrincipleOfLeastAction1.svg|**Fig. 1** Sketch of the path of least action ĝ and a varied path g = ĝ + αf. Both paths start and end at the same points.|350]]

> [!note]
> in spacetime diagrams in Physics, the time axis is usually the vertical one, while in Mathematics the independent variable is usually the horizontal axis.

All compared paths must start and end at the same points. Thus the added function must be zero at both endpoints:

$$
f(t_1) = f(t_2) = 0 \tag{3}
$$

When we differentiate by $α$, the only part that changes is the function $f$:

$$
\frac{d}{d α} g = \frac{d}{dα} (\hat{g} + α f) = f
$$

When we differentiate by time, we get

$$
\dot{g} = \dot{\hat{g}} + α \dot{f}
$$

For a fixed function $f$, the action is now an ordinary function of one number, $\energy{S}(α)$. The value $α=0$ gives the physical path $\hat g$. For the physical path to make the action stationary, we need

$$
\left.\frac{d \energy{S}(α)}{d α}\right|_{α=0} = 0 \tag{4}
$$

for every allowed function $f$.

## Example: a ball thrown upward

Before the general derivation, look at a case where we can compute everything. A ball with mass $\mechanical{m}$ moves vertically. Its height is $\mechanical{x}(t)$, and

$$
\energy{\mathcal L} = \frac12\mechanical{m}\dot{\mechanical{x}}^2 - \mechanical{m}\mechanical{g}\mechanical{x}.
$$

The ball leaves the ground at $t_1=0$ and lands again at $t_2$, so $\mechanical{x}(0)=\mechanical{x}(t_2)=0$. The physical path is the parabola

$$
\hat{\mechanical{x}}(t) = \frac{\mechanical{g}}{2}\,t\,(t_2-t).
$$

Use the variation $f(t)=\sin(\pi t/t_2)$. It is zero at both endpoints. Insert $\mechanical{x}=\hat{\mechanical{x}}+αf$ into Eq. (1) and integrate. The terms linear in $α$ cancel, and only a term in $α^2$ remains:

$$
\energy{S}(α) = -\frac{\mechanical{m}\mechanical{g}^2t_2^3}{24} + \frac{\pi^2\mechanical{m}}{4t_2}\,α^2 . \tag{5}
$$

For $\mechanical{m}=\quantity{1}{kg}$, $\mechanical{g}=\quantity{10}{m\,s^{-2}}$, and $t_2=\quantity{2}{s}$, this gives $\energy{S}(α) = \quantity{-33.3}{J\,s} + \quantity{1.23}{J\,s\,m^{-2}}\;α^2$. Here $α$ is a length in metres.

```graph
bounds: [-0.35, 8.3, 2.45, -1.0]
height: 400
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:5*x*(2-x)-2*sin(PI*x/2), 0, 2], att: {strokeColor: '#c0392b', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:5*x*(2-x)-1*sin(PI*x/2), 0, 2], att: {strokeColor: '#e67e22', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:5*x*(2-x)+1*sin(PI*x/2), 0, 2], att: {strokeColor: '#16a085', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:5*x*(2-x)+2*sin(PI*x/2), 0, 2], att: {strokeColor: '#8e44ad', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:5*x*(2-x), 0, 2], att: {strokeColor: '#1f4e8c', strokeWidth: 4, fixed: true, highlight: false}},
  {type: text, def: [1.62, 7.7, 'α = 2 m'], att: {fixed: true, fontSize: 14, strokeColor: '#8e44ad', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.62, 7.1, 'α = 1 m'], att: {fixed: true, fontSize: 14, strokeColor: '#16a085', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.62, 6.5, 'α = 0 (physical path)'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.62, 5.9, 'α = −1 m'], att: {fixed: true, fontSize: 14, strokeColor: '#e67e22', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.62, 5.3, 'α = −2 m'], att: {fixed: true, fontSize: 14, strokeColor: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.4, -0.55, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.3, 8.0, 'x (m)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 2** Ball thrown upward with $t_2=\quantity{2}{s}$ and $\mechanical{g}=\quantity{10}{m\,s^{-2}}$. The solid curve is the physical path $\hat{\mechanical{x}}(t)$. The dashed curves are the varied paths $\hat{\mechanical{x}}+α\sin(\pi t/t_2)$. All paths have the same endpoints.

```graph
bounds: [-2.9, 9.0, 2.9, -1.3]
height: 360
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:PI*PI/8*x*x, -2.5, 2.5], att: {strokeColor: '#1f4e8c', strokeWidth: 3, fixed: true, highlight: false}},
  {type: point, def: [-2, 4.9348], att: {size: 4, fixed: true, withLabel: false, fillColor: '#c0392b', strokeColor: '#c0392b'}},
  {type: point, def: [-1, 1.2337], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e67e22', strokeColor: '#e67e22'}},
  {type: point, def: [0, 0], att: {size: 5, fixed: true, withLabel: false, fillColor: '#1f4e8c', strokeColor: '#1f4e8c'}},
  {type: point, def: [1, 1.2337], att: {size: 4, fixed: true, withLabel: false, fillColor: '#16a085', strokeColor: '#16a085'}},
  {type: point, def: [2, 4.9348], att: {size: 4, fixed: true, withLabel: false, fillColor: '#8e44ad', strokeColor: '#8e44ad'}},
  {type: text, def: [0.12, -0.85, 'minimum at α = 0: physical path'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.85, -0.6, 'α (m)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, 8.6, 'S(α) − S(0) (J·s)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 3** Action of the paths in Fig. 2, measured from the action of the physical path. The curve is the upward parabola of Eq. (5). The colored points belong to the paths of the same color in Fig. 2. The slope is zero at $α=0$.

```manim
const { Axes, Dot, Line, Text, ValueTracker, Create, FadeIn, linear, smooth } = manim;

// Ball thrown up: x(t) = 5 t (2 - t) + a sin(pi t / 2), T = 2 s, g = 10 m/s^2, m = 1 kg.
// Action measured from the physical path: dS(a) = (pi^2 / 8) a^2.
const xPath = (a) => (t) => 5 * t * (2 - t) + a * Math.sin(Math.PI * t / 2);
const dS = (a) => Math.PI * Math.PI / 8 * a * a;

const axL = new Axes({ xRange: [0, 2, 0.5], yRange: [0, 8, 2], xLength: 5, yLength: 4.4, tips: false,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 } }).shift([-3.4, -0.4, 0]);
const axR = new Axes({ xRange: [-2.5, 2.5, 1], yRange: [0, 8, 2], xLength: 4.6, yLength: 4.4, tips: false,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([3.4, -0.4, 0]);
const labs = [
  new Text({ text: 'path x(t)', fontSize: 24 }).moveTo(axL.c2p(1, 8.9)),
  new Text({ text: 't (s)', fontSize: 20 }).moveTo(axL.c2p(2.15, -1.0)),
  new Text({ text: 'action S(α) − S(0)', fontSize: 24 }).moveTo(axR.c2p(0, 8.9)),
  new Text({ text: 'α (m)', fontSize: 20 }).moveTo(axR.c2p(2.3, -1.0)),
];
const truePath = axL.plot(xPath(0), { xRange: [0, 2], color: '#58c4dd', strokeWidth: 5 });
const sCurve = axR.plot(dS, { xRange: [-2.5, 2.5], color: '#888888', strokeWidth: 2 });

scene.add(axL, axR, ...labs);
await scene.play(new Create(truePath, { duration: 1.2 }), new Create(sCurve, { duration: 1.2 }));

const a = new ValueTracker(0);
let varied = null;
let guide = null;
const dot = new Dot({ point: axR.c2p(0, 0), color: '#ffff00', radius: 0.11 });
const redraw = () => {
  const v = a.getValue();
  if (varied) scene.remove(varied);
  if (guide) scene.remove(guide);
  varied = axL.plot(xPath(v), { xRange: [0, 2], color: '#ffff00', strokeWidth: 3 });
  guide = new Line({ start: axR.c2p(v, 0), end: axR.c2p(v, dS(v)), color: '#ffff00', strokeWidth: 1.5 });
  scene.add(varied, guide);
};
dot.addUpdater((m) => { m.moveTo(axR.c2p(a.getValue(), dS(a.getValue()))); redraw(); });
redraw();
await scene.play(new FadeIn(dot));
await scene.play(a.animateTo(-2, { duration: 2.5, rateFunc: smooth }));
await scene.play(a.animateTo(2, { duration: 5, rateFunc: linear }));
await scene.play(a.animateTo(0, { duration: 2.5, rateFunc: smooth }));
dot.clearUpdaters();
const note = new Text({ text: 'lowest action: varied path = physical path', fontSize: 22, color: '#ffff00' }).moveTo([0, -3.4, 0]);
await scene.play(new FadeIn(note));
await scene.wait(1.5);
```

**Fig. 4** Animation of the varied path (yellow, left) as $α$ sweeps from $-2$ to $2\,\unit{m}$ and back to $0$. The dot on the right shows the action of the current path. The action is lowest exactly when the varied path agrees with the physical path.

The terms linear in $α$ cancel because the physical path obeys $\mechanical{m}\ddot{\hat{\mechanical{x}}}=-\mechanical{m}\mechanical{g}$. The general derivation below shows why this is true for every Lagrangian.

## Derivation of the Euler–Lagrange equation

Assume that the Lagrangian depends on the path $g$, its derivative $\dot{g}$, and possibly on time:

$$
\energy{S}(α) = \int_{t_1}^{t_2} \energy{\mathcal{L}} (g, \dot{g}, t)\, dt
$$

**Step 1: differentiate under the integral.** The endpoints $t_1$ and $t_2$ do not depend on $α$. With the chain rule and $dg/dα=f$, $d\dot g/dα=\dot f$:

$$
\frac{d\energy{S}}{dα} = \int_{t_1}^{t_2} \left( \frac{\partial\energy{\mathcal L}}{\partial g}\,f + \frac{\partial\energy{\mathcal L}}{\partial\dot g}\,\dot f \right) dt
$$

**Step 2: integrate the second term by parts.** This moves the time derivative from $f$ to $\partial\energy{\mathcal L}/\partial\dot g$:

$$
\int_{t_1}^{t_2} \frac{\partial\energy{\mathcal L}}{\partial\dot g}\,\dot f\,dt
= \left[\frac{\partial\energy{\mathcal L}}{\partial\dot g}\,f\right]_{t_1}^{t_2}
- \int_{t_1}^{t_2} \frac{d}{dt}\!\left(\frac{\partial\energy{\mathcal L}}{\partial\dot g}\right) f\,dt
$$

The boundary term is zero because of Eq. (3).

**Step 3: collect the terms.** At $α=0$, $g=\hat g$:

$$
\left.\frac{d\energy{S}}{dα}\right|_{α=0} = \int_{t_1}^{t_2} \left( \frac{\partial\energy{\mathcal L}}{\partial g} - \frac{d}{dt}\frac{\partial\energy{\mathcal L}}{\partial\dot g} \right)_{g=\hat g} f\,dt = 0
$$

**Step 4: use that $f$ is arbitrary.** This integral must be zero for every smooth $f$ that is zero at the endpoints. If the bracket were not zero at some time, we could choose an $f$ that is positive only near that time, and the integral would not be zero. Thus the bracket itself is zero (the fundamental lemma of the calculus of variations):

$$
\frac{d}{dt}\frac{\partial\energy{\mathcal L}}{\partial\dot g} - \frac{\partial\energy{\mathcal L}}{\partial g} = 0 \tag{6}
$$

This is the [[Euler-Lagrange equation]]. For several coordinates, the same argument gives one such equation for each coordinate.

**Check with the ball.** For $\energy{\mathcal L}=\frac12\mechanical{m}\dot{\mechanical{x}}^2-\mechanical{m}\mechanical{g}\mechanical{x}$, we get $\partial\energy{\mathcal L}/\partial\dot{\mechanical{x}}=\mechanical{m}\dot{\mechanical{x}}$ and $\partial\energy{\mathcal L}/\partial\mechanical{x}=-\mechanical{m}\mechanical{g}$. Eq. (6) gives $\mechanical{m}\ddot{\mechanical{x}}=-\mechanical{m}\mechanical{g}$. This is Newton's second law for free fall, and its solution with $\mechanical{x}(0)=\mechanical{x}(t_2)=0$ is the parabola of Fig. 2.

> [!note]
> Eq. (6) only requires that the action is stationary. For short time intervals the stationary point is a minimum, as in Fig. 3. For long intervals it can be a saddle point. The name "least action" is therefore historical; "stationary action" is the exact statement. See also [[Lagrange Equation]].

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{\mathcal L}$ | $\unit{J}$ | Lagrangian | Kinetic energy minus potential energy. |
| $\energy{S}$ | $\unit{J\,s}$ | Action | Time integral of the Lagrangian along one path. |
| $\energy{T},\energy{E_{kin}}$ | $\unit{J}$ | Kinetic energy | Energy of motion. |
| $\energy{V},\energy{E_{pot}}$ | $\unit{J}$ | Potential energy | Energy of position. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the object. |
| $\mechanical{x},\mechanical{h}$ | $\unit{m}$ | Position, height | Position of the object; height of the ball. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Velocity | Time derivative of the position. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | Acceleration of free fall. |
| $t,t_1,t_2$ | $\unit{s}$ | Time | Time and the fixed start and end times (launch and landing of the ball). |

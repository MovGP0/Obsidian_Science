---
title: "Atwood machine"
---

> [!TLDR]
> In an Atwood machine, two masses hang on a string over a pulley. The Lagrangian method gives the acceleration $\mechanical{\ddot x}_1=(\mechanical{m}_2-\mechanical{m}_1)\mechanical{g}/(\mechanical{m}_1+\mechanical{m}_2+\mechanical{I}/\mechanical{r}^2)$, where the pulley term $\mechanical{I}/\mechanical{r}^2$ acts as extra inertial mass.

The [Atwood machine](https://en.wikipedia.org/wiki/Atwood_machine) has two masses $\mechanical{m}_1$ and $\mechanical{m}_2$ on the two ends of one string. The string runs over a pulley. The heavier mass goes down and pulls the lighter mass up. The net driving force is only the weight difference $(\mechanical{m}_2-\mechanical{m}_1)\mechanical{g}$, but both masses must accelerate. Thus the motion is a slow, controlled version of free fall. Atwood used it to measure $\mechanical{g}$.

**Assumptions.** The string is massless and does not stretch. The string does not slip on the pulley. There is no friction and no air resistance. First the pulley is massless; the last section adds its moment of inertia $\mechanical{I}$.

**Coordinates.** Let $\mechanical{x}_i$ be the height of mass $i$, measured upward. The string length is constant, so when one mass goes up by some distance, the other mass goes down by the same distance. With a suitable constant $\mechanical{l}$, the constraint is $\mechanical{x}_1+\mechanical{x}_2=\mechanical{l}$. Only one coordinate, $\mechanical{x}_1$, is independent.

The Atwood machine is defined by:

Kinetic energy:

$$
\energy{T}_i = \frac{1}{2} \mechanical{m}_i\, \mechanical{\dot{x}}_i^2
$$

Potential energy:

$$
\energy{V}_i = \mechanical{m}_i \mechanical{g} \mechanical{x}_i
$$

Constraint by the pulley:

$$
\mechanical{l} = \mechanical{x}_1 + \mechanical{x}_2 \quad\Rightarrow\quad \mechanical{x}_2 = \mechanical{l}-\mechanical{x}_1,\quad \mechanical{\dot{x}}_2 = -\mechanical{\dot{x}}_1
$$

## Solving the [[Lagrange Equation]]

Lagrangian:

$$
\energy{L} = \energy{T} - \energy{V}
$$

Substitution:

$$
\energy{L} = \frac{1}{2} \mechanical{m}_1 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{m}_2 (-\mechanical{\dot{x}}_1)^2 - \mechanical{m}_1 \mechanical{g} \mechanical{x}_1 - \mechanical{m}_2 \mechanical{g} (\mechanical{l} - \mechanical{x}_1)
$$

Simplifying:

$$
\energy{L} = \frac{1}{2} \mechanical{m}_1 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{m}_2 \mechanical{\dot{x}}_1^2 - \mechanical{m}_1 \mechanical{g} \mechanical{x}_1 - \mechanical{m}_2 \mechanical{g} \mechanical{l} + \mechanical{m}_2 \mechanical{g} \mechanical{x}_1
$$

Rearranging:

$$
\energy{L} = \frac{1}{2} (\mechanical{m}_1 + \mechanical{m}_2) \mechanical{\dot{x}}_1^2 - (\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g} \mechanical{x}_1 - \mechanical{m}_2 \mechanical{g} \mechanical{l}
$$

The constant $-\mechanical{m}_2\mechanical{g}\mechanical{l}$ has no effect on the equation of motion, because only derivatives of $\energy{L}$ occur.

## Solving the [[Euler-Lagrange equation]] for $\mechanical{m}_1$

Euler–Lagrange equation:

$$
\frac{d}{dt} \left( \frac{\partial \energy{L}}{\partial \dot{q}_i} \right) - \frac{\partial \energy{L}}{\partial q_i} = 0
$$

Partial derivative with respect to $\mechanical{\dot{x}}_1$ (generalized momentum of $\mechanical{m}_1$):

$$
\frac{\partial \energy{L}}{\partial \mechanical{\dot{x}}_1} = (\mechanical{m}_1 + \mechanical{m}_2) \mechanical{\dot{x}}_1
$$

Time derivative of the above expression:

$$
\frac{d}{dt} \left( \frac{\partial \energy{L}}{\partial \mechanical{\dot{x}}_1} \right) = (\mechanical{m}_1 + \mechanical{m}_2) \mechanical{\ddot{x}}_1
$$

Partial derivative with respect to $\mechanical{x}_1$:

$$
\frac{\partial \energy{L}}{\partial \mechanical{x}_1} = -(\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g}
$$

Substitution:

$$
(\mechanical{m}_1 + \mechanical{m}_2) \mechanical{\ddot{x}}_1 + (\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g} = 0
$$

Rearranging:

$$
\mechanical{\ddot{x}}_1 = \frac{(\mechanical{m}_2 - \mechanical{m}_1) \mechanical{g}}{\mechanical{m}_1 + \mechanical{m}_2}
\tag{1}
$$

**Interpretation.** The numerator is the net driving force, the weight difference. The denominator is the total mass that this force must accelerate. If $\mechanical{m}_2>\mechanical{m}_1$, then $\mechanical{\ddot x}_1>0$ and $\mechanical{m}_1$ goes up.

**Check with Newton's second law.** Treat the two masses and the string as one body that moves along the string. The tension is internal and cancels. The net force along the string is $(\mechanical{m}_2-\mechanical{m}_1)\mechanical{g}$, and the moving mass is $\mechanical{m}_1+\mechanical{m}_2$. This gives Eq. (1) again. The Lagrangian method gets the same result without the tension, because the constraint force does no work.

## Pulley with inertia $\mechanical{I}$

A real pulley has mass. It must be set into rotation, so part of the released potential energy goes into its rotational kinetic energy.

**Kinetic Energy**

Kinetic energy of the pulley:

$$
\energy{T}_{\text{pulley}} = \frac{1}{2} \mechanical{I} \mechanical{\omega}^2
$$

where $\mechanical{\omega}$ is the angular velocity of the pulley.

The string does not slip, so the angular velocity of the pulley is set by the speed of the string $\mechanical{v}$ and the radius of the pulley $\mechanical{r}$:

$$
\mechanical{\omega} = \frac{\mechanical{v}}{\mechanical{r}} = \frac{\mechanical{\dot{x}}_1}{\mechanical{r}}
$$

Substitution:

$$
\energy{T}_{\text{pulley}} = \frac{1}{2} \mechanical{I} \left( \frac{\mechanical{\dot{x}}_1}{\mechanical{r}} \right)^2
$$

Total kinetic energy:

$$
\energy{T} = \frac{1}{2} \mechanical{m}_1 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{m}_2 \mechanical{\dot{x}}_2^2 + \frac{1}{2} \mechanical{I} \left( \frac{\mechanical{\dot{x}}_1}{\mechanical{r}} \right)^2
$$

Using the constraint $\mechanical{\dot{x}}_2 = -\mechanical{\dot{x}}_1$:

$$
\energy{T} = \frac{1}{2} \mechanical{m}_1 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{m}_2 (-\mechanical{\dot{x}}_1)^2 + \frac{1}{2} \mechanical{I} \left( \frac{\mechanical{\dot{x}}_1}{\mechanical{r}} \right)^2
$$

**Potential Energy**

The potential energy remains the same as before, because the pulley's rotation does not change its height:

$$
\energy{V} = \mechanical{m}_1 \mechanical{g} \mechanical{x}_1 + \mechanical{m}_2 \mechanical{g} \mechanical{x}_2
$$

**Lagrangian**

Substitution:

$$
\energy{L} = \frac{1}{2} \mechanical{m}_1 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{m}_2 \mechanical{\dot{x}}_1^2 + \frac{1}{2} \mechanical{I} \left( \frac{\mechanical{\dot{x}}_1}{\mechanical{r}} \right)^2 - \mechanical{m}_1 \mechanical{g} \mechanical{x}_1 - \mechanical{m}_2 \mechanical{g} (\mechanical{l} - \mechanical{x}_1)
$$

Simplifying:

$$
\energy{L} = \left( \frac{1}{2} \mechanical{m}_1 + \frac{1}{2} \mechanical{m}_2 + \frac{1}{2} \frac{\mechanical{I}}{\mechanical{r}^2} \right) \mechanical{\dot{x}}_1^2 - (\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g} \mechanical{x}_1 - \mechanical{m}_2 \mechanical{g} \mechanical{l}
$$

**Euler–Lagrange equation**

Partial derivative with respect to $\mechanical{\dot{x}}_1$:

$$
\frac{\partial \energy{L}}{\partial \mechanical{\dot{x}}_1} = \left(\mechanical{m}_1 + \mechanical{m}_2 + \frac{\mechanical{I}}{\mechanical{r}^2}\right) \mechanical{\dot{x}}_1
$$

Time derivative:

$$
\frac{d}{dt} \left( \frac{\partial \energy{L}}{\partial \mechanical{\dot{x}}_1} \right) = \left(\mechanical{m}_1 + \mechanical{m}_2 + \frac{\mechanical{I}}{\mechanical{r}^2}\right) \mechanical{\ddot{x}}_1
$$

Partial derivative with respect to $\mechanical{x}_1$:

$$
\frac{\partial \energy{L}}{\partial \mechanical{x}_1} = -(\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g}
$$

Substitution of the derivatives into the Euler–Lagrange equation:

$$
\left(\mechanical{m}_1 + \mechanical{m}_2 + \frac{\mechanical{I}}{\mechanical{r}^2}\right) \mechanical{\ddot{x}}_1 + (\mechanical{m}_1 - \mechanical{m}_2) \mechanical{g} = 0
$$

Rearranging for $\mechanical{\ddot{x}}_1$:

$$
\mechanical{\ddot{x}}_1 = \frac{(\mechanical{m}_2 - \mechanical{m}_1) \mechanical{g}}{\mechanical{m}_1 + \mechanical{m}_2 + \frac{\mechanical{I}}{\mechanical{r}^2}}
\tag{2}
$$

The pulley does not change the driving force. It only adds the term $\mechanical{I}/\mechanical{r}^2$ to the denominator. This term has the unit of mass, so a pulley acts like an **extra inertial mass** $\mechanical{I}/\mechanical{r}^2$ that must be accelerated but has no weight in the force balance. For a uniform disk, $\mechanical{I}=\tfrac12\mechanical{m}_p\mechanical{r}^2$, so the extra mass is half the pulley mass $\mechanical{m}_p$.

## Limiting cases

Check Eq. (2) in simple cases:

- **Equal masses**, $\mechanical{m}_1=\mechanical{m}_2$: $\mechanical{\ddot x}_1=0$. The weights balance, and the masses stay at rest or move at constant speed.
- **Very heavy second mass**, $\mechanical{m}_2\gg\mechanical{m}_1$ and $\mechanical{I}/\mechanical{r}^2\ll\mechanical{m}_2$: $\mechanical{\ddot x}_1\to\mechanical{g}$. The heavy mass falls freely, and it pulls the light mass up with the acceleration $\mechanical{g}$.
- **Very heavy first mass**, $\mechanical{m}_1\gg\mechanical{m}_2$: $\mechanical{\ddot x}_1\to-\mechanical{g}$. Now $\mechanical{m}_1$ falls freely.
- **Very heavy pulley**, $\mechanical{I}/\mechanical{r}^2\gg\mechanical{m}_1+\mechanical{m}_2$: $\mechanical{\ddot x}_1\to0$. The weight difference cannot set the pulley into rotation quickly.

In all cases $\lvert\mechanical{\ddot x}_1\rvert<\mechanical{g}$. This is why an Atwood machine makes the slow measurement of free-fall-like motion possible.

```graph
bounds: [-0.75, 1.32, 5.55, -1.32]
height: 420
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [5.3, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -1.15], [0, 1.2]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, 1], [5, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 2}},
  {type: line, def: [[0, -1], [5, -1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 2}},
  {type: line, def: [[1, -0.05], [1, 0.05]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: functiongraph, def: [f:(x-1)/(x+1), 0, 5], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:(x-1)/(x+2), 0, 5], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2.5, dash: 2}},
  {type: text, def: [5.25, -0.1, 'm₂/m₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.08, 1.2, 'ẍ₁/g'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1, -0.08, '1'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [5, -0.08, '5'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.08, 1, '1'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.08, 0, '0'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.08, -1, '−1'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[2.7, -0.55], [3.1, -0.55]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 2.5}},
  {type: line, def: [[2.7, -0.75], [3.1, -0.75]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 2.5, dash: 2}},
  {type: text, def: [3.2, -0.55, 'massless pulley, I = 0'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [3.2, -0.75, 'pulley with I/r² = m₁'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 1** Acceleration $\mechanical{\ddot x}_1/\mechanical{g}$ of the first mass against the mass ratio $\mechanical{m}_2/\mechanical{m}_1$, from Eq. (2). Solid: massless pulley, $(\mechanical{m}_2/\mechanical{m}_1-1)/(\mechanical{m}_2/\mechanical{m}_1+1)$. Dashed: pulley with $\mechanical{I}/\mechanical{r}^2=\mechanical{m}_1$, $(\mechanical{m}_2/\mechanical{m}_1-1)/(\mechanical{m}_2/\mechanical{m}_1+2)$. Both curves are zero at equal masses and stay between $-\mechanical{g}$ and $\mechanical{g}$ (dotted lines). The pulley inertia makes every acceleration smaller.

```manim
const { Circle, Line, Rectangle, Text, ValueTracker, FadeIn, Create, linear } = manim;

// Two Atwood machines with m1 = 1, m2 = 2 (scene units). Left: massless pulley, a = g/3.
// Right: heavy pulley with I/r^2 = 3 m1, a = g/6. Both start from rest at the same time.
const R = 0.6, yP = 2.4, T = 4;
const aLight = 2.0 / (0.5 * T * T);      // light pulley: displacement 2.0 units in T
const machines = [
  { cx: -3.3, a: aLight, label: 'massless pulley', acc: 'a = g/3 ≈ 3.3 m/s²', color: '#58c4dd' },
  { cx: 3.3, a: aLight / 2, label: 'heavy pulley, I/r² = 3m₁', acc: 'a = g/6 ≈ 1.6 m/s²', color: '#fc6255' },
];
const tracker = new ValueTracker(0);
const y10 = -1.5, y20 = 0.5, h1 = 0.6, h2 = 0.8;
const all = [];
for (const M of machines) {
  const s = () => 0.5 * M.a * tracker.getValue() ** 2;    // m1 goes up by s, m2 goes down by s
  const wheel = new Circle({ radius: R, color: M.color, fillOpacity: 0.25 }).moveTo([M.cx, yP, 0]);
  const spoke = new Line({ start: [M.cx, yP, 0], end: [M.cx, yP + R, 0], color: '#ffffff', strokeWidth: 3 });
  spoke.addUpdater((m) => {
    const phi = Math.PI / 2 - s() / R;      // right side moves down: clockwise rotation
    m.become(new Line({ start: [M.cx, yP, 0], end: [M.cx + R * Math.cos(phi), yP + R * Math.sin(phi), 0], color: '#ffffff', strokeWidth: 3 }));
  });
  const box1 = new Rectangle({ width: 0.6, height: h1, color: '#ffff00', fillOpacity: 0.5 });
  const box2 = new Rectangle({ width: 0.8, height: h2, color: '#83c167', fillOpacity: 0.5 });
  box1.addUpdater((m) => { m.moveTo([M.cx - R, y10 + s(), 0]); });
  box2.addUpdater((m) => { m.moveTo([M.cx + R, y20 - s(), 0]); });
  const str1 = new Line({ start: [M.cx - R, yP, 0], end: [M.cx - R, y10 + h1 / 2, 0], color: '#dddddd', strokeWidth: 2 });
  const str2 = new Line({ start: [M.cx + R, yP, 0], end: [M.cx + R, y20 + h2 / 2, 0], color: '#dddddd', strokeWidth: 2 });
  str1.addUpdater((m) => { m.become(new Line({ start: [M.cx - R, yP, 0], end: [M.cx - R, y10 + s() + h1 / 2, 0], color: '#dddddd', strokeWidth: 2 })); });
  str2.addUpdater((m) => { m.become(new Line({ start: [M.cx + R, yP, 0], end: [M.cx + R, y20 - s() + h2 / 2, 0], color: '#dddddd', strokeWidth: 2 })); });
  const t1 = new Text({ text: 'm₁', fontSize: 20, color: '#ffff00' });
  const t2 = new Text({ text: 'm₂ = 2m₁', fontSize: 20, color: '#83c167' });
  t1.addUpdater((m) => { m.moveTo([M.cx - R - 0.75, y10 + s(), 0]); });
  t2.addUpdater((m) => { m.moveTo([M.cx + R + 1.15, y20 - s(), 0]); });
  const title = new Text({ text: M.label, fontSize: 24, color: M.color }).moveTo([M.cx, 3.55, 0]);
  const accText = new Text({ text: M.acc, fontSize: 24, color: M.color }).moveTo([M.cx, -3.0, 0]);
  const ceiling = new Line({ start: [M.cx - 0.4, yP + R + 0.25, 0], end: [M.cx + 0.4, yP + R + 0.25, 0], color: '#aaaaaa', strokeWidth: 4 });
  const hanger = new Line({ start: [M.cx, yP, 0], end: [M.cx, yP + R + 0.25, 0], color: '#aaaaaa', strokeWidth: 2 });
  all.push({ parts: [ceiling, hanger, str1, str2, wheel, spoke, box1, box2, t1, t2, title], movers: [spoke, box1, box2, str1, str2, t1, t2], accText });
}
await scene.play(...all.flatMap((m) => m.parts.map((p) => new FadeIn(p, { duration: 0.8 }))));
await scene.play(...all.map((m) => new FadeIn(m.accText, { duration: 0.6 })));
await scene.play(tracker.animateTo(T, { duration: T * 2, rateFunc: linear }));
for (const m of all) for (const p of m.movers) p.clearUpdaters();
const note = new Text({ text: 'same weight difference, more inertia: half the distance in the same time', fontSize: 22, color: '#ffffff' }).moveTo([0, -3.6, 0]);
await scene.play(new FadeIn(note));
await scene.wait(2);
```

**Fig. 2** Two Atwood machines with $\mechanical{m}_2=2\mechanical{m}_1$ start from rest at the same time (slow motion). Left: massless pulley, $\mechanical{\ddot x}_1=\mechanical{g}/3$. Right: heavy pulley with $\mechanical{I}/\mechanical{r}^2=3\mechanical{m}_1$, $\mechanical{\ddot x}_1=\mechanical{g}/6$. The white spoke shows the pulley rotation $\mechanical{\omega}=\mechanical{\dot x}_1/\mechanical{r}$. After the same time, the masses on the heavy pulley have moved half as far.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}_1,\mechanical{m}_2,\mechanical{m}_i$ | $\unit{kg}$ | Mass | The masses on the two ends of the string. |
| $\mechanical{m}_p$ | $\unit{kg}$ | Pulley mass | The mass of a uniform disk pulley. |
| $\mechanical{x}_1,\mechanical{x}_2,\mechanical{x}_i$ | $\unit{m}$ | Height | The height of each mass, measured upward. |
| $\mechanical{\dot x}_1,\mechanical{\dot x}_2,\mechanical{\dot x}_i$ | $\unit{m\,s^{-1}}$ | Velocity | The vertical velocity of each mass. |
| $\mechanical{\ddot x}_1$ | $\unit{m\,s^{-2}}$ | Acceleration | The vertical acceleration of the first mass. |
| $\mechanical{l}$ | $\unit{m}$ | Constraint constant | The constant sum of the two heights, set by the string length. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The free-fall acceleration near the Earth's surface. |
| $\energy{T},\energy{T}_i,\energy{T}_{\text{pulley}}$ | $\unit{J}$ | Kinetic energy | The kinetic energy of the system, of one mass, or of the pulley. |
| $\energy{V},\energy{V}_i$ | $\unit{J}$ | Potential energy | The gravitational potential energy of the system or of one mass. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | The difference of kinetic and potential energy. |
| $q_i,\dot q_i$ | — | Generalized coordinate and velocity | A general coordinate in the Euler–Lagrange equation and its time derivative. |
| $\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | The rotational inertia of the pulley about its axle. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The rotation rate of the pulley. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | String speed | The speed of the string over the pulley. |
| $\mechanical{r}$ | $\unit{m}$ | Pulley radius | The radius at which the string touches the pulley. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

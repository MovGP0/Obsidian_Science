---
title: "Unicycle Model"
---

> [!TLDR]
> The unicycle model describes a wheeled robot with position $(x, y)$ and heading $\phi$ that can only drive along its heading and turn. The no-sideways-slip rule is the Pfaffian constraint $\dot x\sin\phi - \dot y\cos\phi = 0$, which is nonholonomic: every pose stays reachable, but only with maneuvers.

The **Unicycle Model** is the simplest model of a wheeled robot with a non-holonomic (Pfaffian) constraint. It describes a single wheel that rolls without slip and turns about its vertical axis. A differential-drive robot (two driven wheels on one axle) has the same kinematics. A car with steered front wheels has the same no-sideways-slip constraint, but it cannot turn on the spot; the kinematic bicycle model at the end of [[#Relation to the Path Curvature]] describes it.

## Configuration and Kinematics

The configuration of the robot is

$$q = (\mechanical{\phi}, \mechanical{x}, \mechanical{y})$$

- $(\mechanical{x}, \mechanical{y})$: position of a reference point (the wheel contact point; for a differential-drive robot the axle midpoint)
- $\mechanical{\phi}$: heading angle of the robot body

The velocity is constrained to lie **along the body axis**:

$$\dot{\mechanical{x}} = \mechanical{v} \cos \mechanical{\phi}, \qquad
\dot{\mechanical{y}} = \mechanical{v} \sin \mechanical{\phi}, \qquad
\dot{\mechanical{\phi}} = \mechanical{\omega}$$

The inputs are the forward speed $\mechanical{v}$ and the turning rate $\mechanical{\omega}$. The unicycle has no steering angle.

This already encodes the key physical restriction:
- The robot can only move in the direction it is pointing.
- Sideways velocity is forbidden.

### Example trajectories

For constant inputs and the start pose $(\mechanical{\phi}, \mechanical{x}, \mechanical{y}) = (0, 0, 0)$, integration gives

$$
\mechanical{\phi}(t) = \mechanical{\omega} t, \qquad
\mechanical{x}(t) = \frac{\mechanical{v}}{\mechanical{\omega}}\sin(\mechanical{\omega} t), \qquad
\mechanical{y}(t) = \frac{\mechanical{v}}{\mechanical{\omega}}\bigl(1 - \cos(\mechanical{\omega} t)\bigr)
$$

for $\mechanical{\omega} \neq 0$: a circle with radius $\mechanical{v}/|\mechanical{\omega}|$. For $\mechanical{\omega} = 0$, the path is the straight line $\mechanical{x} = \mechanical{v} t$, $\mechanical{y} = 0$.

```graph
bounds: [-2.9, 4.9, 7.0, -4.9]
height: 480
width: 480
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: ['f(t):t', 'f(t):0', 0, 6], att: {strokeColor: '#222222', strokeWidth: 3, fixed: true}},
  {type: curve, def: ['f(t):2*sin(0.5*t)', 'f(t):2*(1-cos(0.5*t))', 0, 6], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: ['f(t):2*sin(0.5*t)', 'f(t):-2*(1-cos(0.5*t))', 0, 6], att: {strokeColor: '#2455e6', strokeWidth: 3, dash: 2, fixed: true}},
  {type: curve, def: ['f(t):sin(t)', 'f(t):1-cos(t)', 0, 6], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve, def: ['f(t):sin(t)', 'f(t):-(1-cos(t))', 0, 6], att: {strokeColor: '#d62828', strokeWidth: 3, dash: 2, fixed: true}},
  {type: point, def: [0, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: line, def: [[0, 0], [0.9, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2a9d8f', strokeWidth: 4, fixed: true}},
  {type: text, def: [6.0, 0.35, 'ω = 0'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom'}},
  {type: text, def: [2.2, 3.4, 'ω = 0.5'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [2.2, -3.4, 'ω = −0.5'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [-1.15, 1.75, 'ω = 1'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [-1.15, -1.75, 'ω = −1'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [6.6, -0.45, 'x (m)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.25, 4.5, 'y (m)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 1** Unicycle paths for v = 1 m/s and ω = 0, ±0.5, ±1 rad/s over t = 0 … 6 s, all from the origin with heading φ = 0 (teal arrow). Positive ω turns left, negative ω (dashed) turns right. The path radius is v/|ω|.

## Eliminating the Speed (v)

The speed $\mechanical{v}$ is an input, so it can have any value. To get a constraint that contains only the configuration and its rate, eliminate $\mechanical{v}$. Multiply $\dot{\mechanical{x}}$ by $\sin\mechanical{\phi}$ and $\dot{\mechanical{y}}$ by $\cos\mechanical{\phi}$, and subtract:

$$\dot{\mechanical{x}} \sin \mechanical{\phi} - \dot{\mechanical{y}} \cos \mechanical{\phi} = \mechanical{v}\cos\mechanical{\phi}\sin\mechanical{\phi} - \mechanical{v}\sin\mechanical{\phi}\cos\mechanical{\phi} = 0$$

This is the **Pfaffian constraint**. This derivation does not divide by $\cos\mechanical{\phi}$ or $\sin\mechanical{\phi}$, so it is also correct when the robot points exactly along an axis ($\mechanical{\phi} = 0$ or $\mechanical{\phi} = \pi/2$).

## Pfaffian Form ($A(q)\dot{q} = 0$)

Write the generalized velocity:

$$\dot{q} =
\begin{bmatrix}
\dot{\mechanical{\phi}} \\
\dot{\mechanical{x}} \\
\dot{\mechanical{y}}
\end{bmatrix}$$

The constraint is written compactly as:

$$A(q)\dot{q} = 0$$

with

$$A(q) =
\begin{bmatrix}
0 & \sin \mechanical{\phi} & -\cos \mechanical{\phi}
\end{bmatrix}
\in \mathbb{R}^{1 \times 3}$$

so that:

$$A(q)\dot{q}
= 0\cdot \dot{\mechanical{\phi}}
+ \sin \mechanical{\phi} \, \dot{\mechanical{x}}
- \cos \mechanical{\phi} \, \dot{\mechanical{y}}
= 0$$

### Interpretation

- This equation **eliminates all sideways motion**
- The velocity vector $(\dot{\mechanical{x}}, \dot{\mechanical{y}})$ must always be collinear with $(\cos\mechanical{\phi}, \sin\mechanical{\phi})$
- This is a **velocity-level constraint**, not a position constraint

## Why This Is a Non-Holonomic Constraint

A constraint is **holonomic** if it can be integrated to:

$$f(\mechanical{x}, \mechanical{y}, \mechanical{\phi}) = \text{constant}$$

This one **cannot** be integrated into a pure position-level restriction.

At each instant, the robot can move in only **2 of the 3** directions of the configuration space $(\mechanical{x}, \mechanical{y}, \mechanical{\phi})$:

- **drive**: $\dot q = (0, \cos\mechanical{\phi}, \sin\mechanical{\phi})$ for $\mechanical{v} = 1$, $\mechanical{\omega} = 0$
- **turn**: $\dot q = (1, 0, 0)$ for $\mechanical{v} = 0$, $\mechanical{\omega} = 1$

But you can combine them. Drive a short distance, turn a little, drive back the same distance, and turn back. The net result is a small sideways shift. This third direction is the **Lie bracket** of the drive and turn motions. Because the robot can move in all three directions with such sequences, it can reach **every** configuration $(\mechanical{x}, \mechanical{y}, \mechanical{\phi})$. A holonomic constraint $f(\mechanical{x}, \mechanical{y}, \mechanical{\phi}) = \text{constant}$ would keep the robot on a 2-D surface, so no such $f$ exists.

> [!note]
> "You can reach the same position with different orientations" is not the important point: a free body in the plane can do that too. The important point is that the velocity is limited to 2 directions at every instant, but the reachable set is still the full 3-D configuration space.

This is exactly why:
- You cannot move a car sideways directly
- You must perform maneuvers (forward/backward arcs), as in Fig. 2
- The allowed paths depend on the full **history of steering**

```manim
const { Polygon, Arrow, Text, ParametricFunction, DashedLine, ValueTracker, Create, FadeIn, GrowArrow, Transform, linear } = manim;

const K = 2.2, T = 0.8, X0 = -1.6, Y0 = -1.7;
const segs = [[1, 1], [1, -1], [-1, -1], [-1, 1]];
const names = ['1: forward, turn left', '2: forward, turn right', '3: backward, turn right', '4: backward, turn left'];
const step = (p, v, w, tau) => {
  const R = v / w;
  return [p[0] + R * (Math.sin(p[2] + w * tau) - Math.sin(p[2])), p[1] - R * (Math.cos(p[2] + w * tau) - Math.cos(p[2])), p[2] + w * tau];
};
const starts = [[0, 0, 0]];
for (const [v, w] of segs) starts.push(step(starts[starts.length - 1], v, w, T));
const s = new ValueTracker(0);
const pose = (u) => { const i = Math.min(Math.floor(u), 3); return step(starts[i], segs[i][0], segs[i][1], (u - i) * T); };
const P = (q) => [X0 + K * q[0], Y0 + K * q[1], 0];
const body = (q, color, op) => {
  const c = P(q), ca = Math.cos(q[2]), sa = Math.sin(q[2]);
  const pts = [[0.75, 0.32], [-0.3, 0.32], [-0.3, -0.32], [0.75, -0.32]].map(([a, b]) => [c[0] + a * ca - b * sa, c[1] + a * sa + b * ca, 0]);
  return new Polygon({ vertices: pts, color: color, fillOpacity: op, strokeWidth: 3 });
};
const tEnd = (q) => { const c = P(q); return [c[0] + 1.0 * Math.cos(q[2]), c[1] + 1.0 * Math.sin(q[2]), 0]; };
const nEnd = (q) => { const c = P(q); return [c[0] + 0.8 * Math.sin(q[2]), c[1] - 0.8 * Math.cos(q[2]), 0]; };

const legend1 = new Text({ text: 'green: heading t (allowed)', fontSize: 24, color: '#6fcf97' }).moveTo([-3.6, 3.3, 0]);
const legend2 = new Text({ text: 'red: lateral direction n (forbidden)', fontSize: 24, color: '#eb5757' }).moveTo([-3.0, 2.8, 0]);
let label = new Text({ text: 'start', fontSize: 28, color: '#ffffff' }).moveTo([3.4, 3.0, 0]);

const ghost = body(starts[0], '#888888', 0.15);
const car = body(starts[0], '#56ccf2', 0.35);
const t0 = new Arrow({ start: P(starts[0]), end: tEnd(starts[0]), color: '#6fcf97', strokeWidth: 4, tipLength: 0.2 });
const n0 = new Arrow({ start: P(starts[0]), end: nEnd(starts[0]), color: '#eb5757', strokeWidth: 4, tipLength: 0.2 });
car.addUpdater((m) => m.become(body(pose(s.getValue()), '#56ccf2', 0.35)));
t0.addUpdater((m) => { const q = pose(s.getValue()); m.putStartAndEndOn(P(q), tEnd(q)); });
n0.addUpdater((m) => { const q = pose(s.getValue()); m.putStartAndEndOn(P(q), nEnd(q)); });

scene.add(ghost, car, t0, n0);
await scene.play(new FadeIn(legend1), new FadeIn(legend2), new FadeIn(label));
await scene.wait(0.5);

for (let i = 0; i < 4; i++) {
  const p0 = starts[i], v = segs[i][0], w = segs[i][1];
  const arc = new ParametricFunction({ func: (tau) => { const q = step(p0, v, w, tau); const c = P(q); return [c[0], c[1]]; }, tRange: [0, T], color: '#f2c94c', strokeWidth: 3 });
  const next = new Text({ text: names[i], fontSize: 28, color: '#ffffff' }).moveTo([3.4, 3.0, 0]);
  await scene.play(new Transform(label, next, { duration: 0.4 }));
  await scene.play(s.animateTo(i + 1, { duration: 2.2, rateFunc: linear }), new Create(arc, { duration: 2.2, rateFunc: linear }));
}
car.clearUpdaters(); t0.clearUpdaters(); n0.clearUpdaters();
car.become(body(starts[4], '#56ccf2', 0.35));
t0.putStartAndEndOn(P(starts[4]), tEnd(starts[4]));
n0.putStartAndEndOn(P(starts[4]), nEnd(starts[4]));

const shift = new Arrow({ start: P(starts[0]), end: P(starts[4]), color: '#ffffff', strokeWidth: 3, tipLength: 0.2 });
const guide = new DashedLine({ start: P(starts[0]), end: [P(starts[0])[0] + 3.4, P(starts[0])[1], 0], color: '#888888', strokeWidth: 2 });
const result = new Text({ text: 'net result: sideways shift, same heading', fontSize: 28, color: '#ffffff' }).moveTo([3.0, -3.2, 0]);
await scene.play(new GrowArrow(shift), new Create(guide), new FadeIn(result));
await scene.wait(2);
```

**Fig. 2** Parallel parking with four arcs: forward-left, forward-right, backward-right, backward-left. At every instant the robot moves only along its heading (green) and never along the lateral direction n (red), but the net result is a sideways shift with the same heading.

## Relation to the Path Curvature

The velocity direction is always aligned with $\mechanical{\phi}$.
The ratio of the inputs sets the **curvature** of the path, $\kappa = \mechanical{\omega} / \mechanical{v}$:

- $\mechanical{\omega} = 0$ → $\mechanical{\phi}$ constant → straight line
- Constant $\kappa$ → circular arc (Fig. 1)
- Time-varying $\kappa$ → clothoids / complex curves

In a car (kinematic bicycle) model with wheelbase $\mechanical{L}$ and steering angle $\mechanical{\delta}$, the turning rate is $\dot{\mechanical{\phi}} = (\mechanical{v} / \mechanical{L})\tan\mechanical{\delta}$, so $\kappa = \tan\mechanical{\delta} / \mechanical{L}$. Because $|\mechanical{\delta}|$ has a maximum, a car has a minimum turning radius, while the unicycle can turn on the spot ($\mechanical{v} = 0$, $\mechanical{\omega} \neq 0$).

Thus the constraint does **not** say where the robot goes — it strictly says:

> “At every instant, your velocity must lie along your current heading.”

That is what produces the family of feasible paths.

## Geometric Meaning (Coordinate-Free)

Define:

- Heading direction:
    $$\mathbf{t} = (\cos\mechanical{\phi}, \sin\mechanical{\phi})$$
- Normal direction:
    $$\mathbf{n} = (\sin\mechanical{\phi}, -\cos\mechanical{\phi})$$

Then the constraint is simply:

$$\mathbf{n} \cdot (\dot{\mechanical{x}}, \dot{\mechanical{y}}) = 0$$

So the velocity has **zero projection onto the lateral direction**.

## What This Means for Motion Planning and Control

This single Pfaffian constraint causes:

- Nonlinear reachability
- Lie-bracket motion (parallel parking, Fig. 2)
- Need for **nonlinear control methods**
- In robotics: this is the canonical example of a **driftless, control-affine, non-holonomic system**

## Bottom Line

The equation

$$A(q)\dot{q} = 0$$

is nothing more and nothing less than the **mathematical expression of the fact that a wheel cannot move sideways**.

The turning rate $\mechanical{\omega}$ rotates the constraint direction, which bends the admissible paths into curved trajectories.

## See also

- [[Holonomic and Pfaffian constraints]]

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{x}, \mechanical{y}$ | $\mathrm{m}$ | Position | Position of the reference point in the plane. |
| $\mechanical{\phi}$ | $\mathrm{rad}$ | Heading angle | Direction of the body axis, measured from the $x$ axis. |
| $\mechanical{v}$ | $\mathrm{m/s}$ | Forward speed | Speed along the heading. It is an input. |
| $\mechanical{\omega}$ | $\mathrm{rad/s}$ | Turning rate | Rate of change of the heading. It is an input. |
| $t$ | $\mathrm{s}$ | Time | Time since the start of the motion. |
| $\kappa$ | $\mathrm{m^{-1}}$ | Path curvature | Inverse of the path radius, $\kappa = \mechanical{\omega}/\mechanical{v}$. |
| $\mechanical{L}$ | $\mathrm{m}$ | Wheelbase | Distance between the front and rear axles of a car. |
| $\mechanical{\delta}$ | $\mathrm{rad}$ | Steering angle | Angle of the front wheels of a car relative to the body. |

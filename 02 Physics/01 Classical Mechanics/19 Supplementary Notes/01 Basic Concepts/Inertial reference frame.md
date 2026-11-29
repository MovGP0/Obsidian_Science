---
title: "Inertial reference frame"
tags:
  - ClassicalMechanics
---

> [!TLDR]
> An inertial reference frame is a frame in which a free body, with zero net force, moves with constant velocity. Every frame that moves at constant velocity relative to an inertial frame is also inertial.

An **inertial reference frame** is one in which Newtonian physics is valid. This statement is short, but it does not tell us how to test a frame. The test is [[Newton’s 1st Law]].

## Operational definition

A reference frame is **inertial** if a free body, which feels zero net force, moves with constant velocity in that frame:

$$
\sum\mechanical{\vec F}=\vec 0\quad\Longrightarrow\quad\mechanical{\vec a}=\vec 0.
$$

To test a frame, remove all forces from a body as well as possible, for example with a puck on an air table. If the puck moves in a straight line at constant speed, the frame is inertial for this experiment. If the puck accelerates although no force acts on it, the frame is non-inertial.

**Many inertial frames.** Let a second frame move at the constant velocity $\mechanical{\vec V}$ relative to an inertial frame. The Galilean transformation connects the positions:

$$
\mechanical{\vec r}'=\mechanical{\vec r}-\mechanical{\vec V}t,\qquad\mechanical{\vec v}'=\mechanical{\vec v}-\mechanical{\vec V},\qquad\mechanical{\vec a}'=\mechanical{\vec a}.
$$

The acceleration is the same in both frames. Thus a free body has zero acceleration in the second frame too, and the second frame is also inertial. No mechanical experiment can find an absolute rest frame among them (see [[10.14 Lagrangian and the Galilean Principle of Relativity]]).

## Non-inertial frames

**Accelerating car.** A ball lies on the floor of a car that accelerates forward with $\mechanical{\vec A}$. In the ground frame, no horizontal force acts on the ball, and it stays at rest. In the car frame, the ball accelerates backward with $-\mechanical{\vec A}$. To keep Newton's second law in the car frame, we must add the fictitious force $-\mechanical{m}\mechanical{\vec A}$:

$$
\mechanical{m}\mechanical{\vec a}'=\sum\mechanical{\vec F}-\mechanical{m}\mechanical{\vec A}.
$$

**Rotating carousel.** On a carousel that turns with constant angular velocity $\mechanical{\vec\omega}$, a free puck moves in a straight line in the ground frame, but its path curves in the carousel frame (Fig. 1). In the rotating frame, two fictitious forces appear:

$$
\mechanical{m}\mechanical{\vec a}'=\sum\mechanical{\vec F}-2\mechanical{m}\,\mechanical{\vec\omega}\times\mechanical{\vec v}'-\mechanical{m}\,\mechanical{\vec\omega}\times(\mechanical{\vec\omega}\times\mechanical{\vec r}').
$$

The second term is the Coriolis force, and the third term is the centrifugal force. No body exerts these forces. They come only from the choice of frame. For the full treatment, see [[02.07 Noninertial Reference Frames]].

```manim
const { Circle, Line, Dot, Text, ValueTracker, FadeIn, Create, linear } = manim;

const Rd = 2.2, w = 0.6, Tend = 4;
const cL = [-3.4, -0.4, 0], cR = [3.4, -0.4, 0];
const r0 = [-1.9, -0.7], v = [0.95, 0.35];
const ground = (t) => [r0[0] + v[0] * t, r0[1] + v[1] * t];
const rotating = (t) => {
  const p = ground(t), c = Math.cos(-w * t), s = Math.sin(-w * t);
  return [c * p[0] - s * p[1], s * p[0] + c * p[1]];
};
const at = (c, p) => [c[0] + p[0], c[1] + p[1], 0];

const diskL = new Circle({ radius: Rd, color: '#888888', fillOpacity: 0.12 }).moveTo(cL);
const diskR = new Circle({ radius: Rd, color: '#888888', fillOpacity: 0.12 }).moveTo(cR);
const stripe = (c, ang) => new Line({ start: c, end: [c[0] + Rd * Math.cos(ang), c[1] + Rd * Math.sin(ang), 0], color: '#f2c94c', strokeWidth: 4 });
const stripeL = stripe(cL, Math.PI / 2);
const stripeR = stripe(cR, Math.PI / 2);
const titleL = new Text({ text: 'Ground frame (inertial)', fontSize: 26, color: '#ffffff' }).moveTo([-3.4, 2.6, 0]);
const titleR = new Text({ text: 'Turntable frame (rotating)', fontSize: 26, color: '#ffffff' }).moveTo([3.4, 2.6, 0]);
const puckL = new Dot({ point: at(cL, ground(0)), radius: 0.13, color: '#5b8def' });
const puckR = new Dot({ point: at(cR, rotating(0)), radius: 0.13, color: '#5b8def' });

await scene.play(new FadeIn(titleL), new FadeIn(titleR), new Create(diskL), new Create(diskR));
scene.add(stripeL, stripeR, puckL, puckR);

const t = new ValueTracker(0);
const nSeg = 80;
let drawn = 0;
const driver = new Dot({ point: [0, 0, 0], radius: 0.001, color: '#000000' });
driver.addUpdater(() => {
  const tt = t.getValue();
  stripeL.become(stripe(cL, Math.PI / 2 + w * tt));
  puckL.moveTo(at(cL, ground(tt)));
  puckR.moveTo(at(cR, rotating(tt)));
  while (drawn < nSeg && (drawn + 1) * Tend / nSeg <= tt + 1e-9) {
    const ta = drawn * Tend / nSeg, tb = (drawn + 1) * Tend / nSeg;
    scene.add(new Line({ start: at(cL, ground(ta)), end: at(cL, ground(tb)), color: '#5b8def', strokeWidth: 3 }));
    scene.add(new Line({ start: at(cR, rotating(ta)), end: at(cR, rotating(tb)), color: '#5b8def', strokeWidth: 3 }));
    drawn++;
  }
});
scene.add(driver);
await scene.play(t.animateTo(Tend, { duration: 8, rateFunc: linear }));
driver.clearUpdaters();

const capL = new Text({ text: 'straight line: no force', fontSize: 22, color: '#5b8def' }).moveTo([-3.4, -3.1, 0]);
const capR = new Text({ text: 'curved path: Coriolis and centrifugal', fontSize: 22, color: '#5b8def' }).moveTo([3.4, -3.1, 0]);
await scene.play(new FadeIn(capL), new FadeIn(capR));
await scene.wait(2);
```

**Fig. 1** A free puck slides across a turntable that turns counterclockwise. In the ground frame (left), the turntable turns under the puck, and the puck moves in a straight line at constant speed. In the turntable frame (right), the turntable is at rest, and the same puck moves on a curved path. A free body that accelerates shows that the rotating frame is not inertial.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec F}$ | $\unit{N}$ | Force | A real force that acts on the body. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The mass of the body. |
| $\mechanical{\vec r},\mechanical{\vec r}'$ | $\unit{m}$ | Position | The position of the body in the first and in the second frame. |
| $\mechanical{\vec v},\mechanical{\vec v}'$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of the body in the first and in the second frame. |
| $\mechanical{\vec a},\mechanical{\vec a}'$ | $\unit{m\,s^{-2}}$ | Acceleration | The acceleration of the body in the first and in the second frame. |
| $\mechanical{\vec V}$ | $\unit{m\,s^{-1}}$ | Frame velocity | The constant velocity of the second frame relative to the first frame. |
| $\mechanical{\vec A}$ | $\unit{m\,s^{-2}}$ | Frame acceleration | The acceleration of a linearly accelerating frame, for example a car. |
| $\mechanical{\vec\omega}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The constant angular velocity of a rotating frame. |
| $t$ | $\unit{s}$ | Time | The time, which is the same in all Galilean frames. |

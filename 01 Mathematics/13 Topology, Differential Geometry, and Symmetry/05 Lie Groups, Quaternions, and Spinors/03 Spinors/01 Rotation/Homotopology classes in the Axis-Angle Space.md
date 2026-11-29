---
title: "Homotopy classes in the axis–angle space"
---

> [!TLDR]
> In the axis–angle ball, a closed sequence of rotations is a loop that can jump between antipodal boundary points. Loops with an even number of jumps can be contracted to a point and loops with an odd number cannot, so $SO(3)$ has exactly two homotopy classes of loops.

There are multiple ways to turn an object by a sequence of rotations so that it comes back to its original orientation. For example, turn it once by $360°$ about one axis, or twice by $360°$, or along a more complicated path. The question of this note: which of these paths can be deformed continuously into each other?

## The axis–angle space

Every rotation is a turn by an angle $\theta$ about an axis $\hat e$ (refer to [[Rotation using Axis-Angle Vector]]). Draw it as the point $\theta\,\hat e$ in $\mathbb R^3$, with $0\le\theta\le\pi$:

- the center of the ball is the identity (no rotation);
- the direction from the center is the rotation axis;
- the distance from the center is the rotation angle.

Angles larger than $\pi$ are not necessary: a turn by $\theta>\pi$ about $\hat e$ is the same as a turn by $2\pi-\theta$ about $-\hat e$. Thus all rotations fill the solid ball of radius $\pi$.

On the boundary, a turn by $\pi$ about $\hat e$ is the same rotation as a turn by $\pi$ about $-\hat e$. Antipodal points on the boundary are therefore the same rotation, and we identify them. The resulting space is the real projective space $\mathbb{RP}^3$, which is a model of $SO(3)$.

When a path of rotations reaches the boundary, it continues from the antipodal boundary point. In the ball picture this is a jump ("teleport"), but the rotation itself changes continuously.

## Loops and their classes

Every sequence of rotations that brings the object back to its original orientation is a loop in this space. The fundamental group of $SO(3)$ is $\mathbb Z_2$, so the loops form exactly two different [[Homotopology#Homotopic classes|homotopy classes]]. Unlike loops around a hole in the plane, these loops have no integer winding number. Only the parity of the number of jumps is invariant.

**Two jumps cancel.** Take a loop with two jumps at the boundary points $P$ and $Q$. Slide $Q$ along the boundary toward $-P$. Its partner $-Q$ then slides toward $P$. When $Q$ reaches $-P$, the part of the loop between $-P$ and $Q$ has length zero, and the two jumps cancel. The remaining loop has no jump and can be contracted to the center.

**One jump cannot be removed.** A single jump has two ends, $P$ and $-P$, which are always antipodal. You can move them along the boundary, but they can never meet, so the jump cannot disappear.

The same argument removes jumps in pairs from any loop. Therefore:

- *Class Ⅰ (trivial)*: the loop jumps an even number of times (0, 2, 4, …). It can be contracted to a point.
- *Class Ⅱ (nontrivial)*: the loop jumps an odd number of times (1, 3, 5, …). It cannot be contracted.

```graph
bounds: [-7.9, 4.3, 7.9, -4.3]
height: 430
width: 790
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: circle, def: [[-4.2, 0], 3.1416], att: {fixed: true, strokeColor: '#666666', strokeWidth: 1.5, fillColor: '#9aa5b1', fillOpacity: 0.15}},
  {type: circle, def: [[4.2, 0], 3.1416], att: {fixed: true, strokeColor: '#666666', strokeWidth: 1.5, fillColor: '#9aa5b1', fillOpacity: 0.15}},
  {type: line, def: [[-4.2, 0], [-1.058, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[-7.342, 0], [-4.2, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: point, def: [-1.058, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e08a00', strokeColor: '#e08a00'}},
  {type: point, def: [-7.342, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e08a00', strokeColor: '#e08a00'}},
  {type: point, def: [-4.2, 0], att: {size: 2, fixed: true, withLabel: false, fillColor: '#333333', strokeColor: '#333333'}},
  {type: text, def: [-0.95, 0.3, 'P'], att: {fixed: true, fontSize: 16, color: '#e08a00', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-7.45, 0.3, '−P'], att: {fixed: true, fontSize: 16, color: '#e08a00', anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[4.2, 0], [5.771, 2.721]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[2.629, -2.721], [1.248, -1.074]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[7.152, 1.074], [4.2, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: point, def: [5.771, 2.721], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e08a00', strokeColor: '#e08a00'}},
  {type: point, def: [2.629, -2.721], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e08a00', strokeColor: '#e08a00'}},
  {type: point, def: [1.248, -1.074], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2a9d4b', strokeColor: '#2a9d4b'}},
  {type: point, def: [7.152, 1.074], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2a9d4b', strokeColor: '#2a9d4b'}},
  {type: point, def: [4.2, 0], att: {size: 2, fixed: true, withLabel: false, fillColor: '#333333', strokeColor: '#333333'}},
  {type: curve, def: [f:4.2+3.6*cos(x), f:3.6*sin(x), 3.55, 4.1], att: {strokeColor: '#888888', strokeWidth: 2, dash: 2, lastArrow: true}},
  {type: curve, def: [f:4.2+3.6*cos(x), f:3.6*sin(x), 0.41, 0.96], att: {strokeColor: '#888888', strokeWidth: 2, dash: 2, lastArrow: true}},
  {type: text, def: [5.85, 3.0, 'P'], att: {fixed: true, fontSize: 16, color: '#e08a00', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.55, -3.0, '−P'], att: {fixed: true, fontSize: 16, color: '#e08a00', anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [1.05, -0.95, 'Q'], att: {fixed: true, fontSize: 16, color: '#2a9d4b', anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [7.35, 0.95, '−Q'], att: {fixed: true, fontSize: 16, color: '#2a9d4b', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-4.2, -3.75, 'one jump: class Ⅱ'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4.2, -3.75, 'two jumps: class Ⅰ'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 1** A slice through the center of the axis–angle ball (a disk of radius $\pi$). Points of the same color on the boundary are the same rotation. Left: the loop leaves the center, reaches $P$, continues from $-P$, and returns; this is one full $360°$ turn about a fixed axis. Right: a loop with two jumps. The gray arrows show the deformation that moves $Q$ to $-P$ and $-Q$ to $P$, so that the two jumps cancel.

```manim
const { Circle, Line, Dot, Text, VGroup, ValueTracker, Create, FadeIn, FadeOut, Rotate, linear, smooth } = manim;

const R = 2.5;
const cL = [-3.5, -0.3, 0];
const cR = [3.5, -0.3, 0];
const deg = Math.PI / 180;
const pt = (c, a, r = R) => [c[0] + r * Math.cos(a), c[1] + r * Math.sin(a), 0];
const BLUE = '#5b8def', ORANGE = '#f2a33a', GREEN = '#4cc38a';

const diskL = new Circle({ radius: R, color: '#9aa5b1', fillOpacity: 0.12 }).moveTo(cL);
const diskR = new Circle({ radius: R, color: '#9aa5b1', fillOpacity: 0.12 }).moveTo(cR);
const tL = new Text({ text: 'one jump: class II', fontSize: 26 }).moveTo([-3.5, 2.85, 0]);
const tR = new Text({ text: 'two jumps: class I', fontSize: 26 }).moveTo([3.5, 2.85, 0]);
await scene.play(new Create(diskL), new Create(diskR), new FadeIn(tL), new FadeIn(tR));

const leftLoop = new VGroup(
  new Line({ start: cL, end: pt(cL, 0), color: BLUE, strokeWidth: 4 }),
  new Line({ start: pt(cL, Math.PI), end: cL, color: BLUE, strokeWidth: 4 }),
  new Dot({ point: pt(cL, 0), color: ORANGE }),
  new Dot({ point: pt(cL, Math.PI), color: ORANGE })
);

const s = new ValueTracker(0);
const aP = 60 * deg;
const aQ = () => (200 + 40 * s.getValue()) * deg;
const r1 = new Line({ start: cR, end: pt(cR, aP), color: BLUE, strokeWidth: 4 });
const r2 = new Line({ start: pt(cR, aP + Math.PI), end: pt(cR, aQ()), color: BLUE, strokeWidth: 4 });
const r3 = new Line({ start: pt(cR, aQ() + Math.PI), end: cR, color: BLUE, strokeWidth: 4 });
const dP = new Dot({ point: pt(cR, aP), color: ORANGE });
const dmP = new Dot({ point: pt(cR, aP + Math.PI), color: ORANGE });
const dQ = new Dot({ point: pt(cR, aQ()), color: GREEN });
const dmQ = new Dot({ point: pt(cR, aQ() + Math.PI), color: GREEN });
await scene.play(
  new Create(leftLoop),
  new Create(new VGroup(r1, r2, r3, dP, dmP, dQ, dmQ))
);

const bL = new Text({ text: 'the jump ends stay antipodal', fontSize: 22 }).moveTo([-3.5, -3.3, 0]);
await scene.play(new FadeIn(bL));
await scene.play(new Rotate(leftLoop, { angle: Math.PI / 2, aboutPoint: cL, duration: 2, rateFunc: smooth }));

r2.addUpdater((m) => m.become(new Line({ start: pt(cR, aP + Math.PI), end: pt(cR, aQ()), color: BLUE, strokeWidth: 4 })));
r3.addUpdater((m) => m.become(new Line({ start: pt(cR, aQ() + Math.PI), end: cR, color: BLUE, strokeWidth: 4 })));
dQ.addUpdater((m) => m.moveTo(pt(cR, aQ())));
dmQ.addUpdater((m) => m.moveTo(pt(cR, aQ() + Math.PI)));
const bR = new Text({ text: 'Q slides to -P: the jumps cancel', fontSize: 22 }).moveTo([3.5, -3.3, 0]);
await scene.play(new FadeIn(bR));
await scene.play(s.animateTo(0.99, { duration: 3, rateFunc: smooth }));
r2.clearUpdaters();
r3.clearUpdaters();
dQ.clearUpdaters();
dmQ.clearUpdaters();
await scene.play(new FadeOut(r2), new FadeOut(r3), new FadeOut(dQ), new FadeOut(dmQ), new FadeOut(dmP));

const rr = new ValueTracker(R);
r1.addUpdater((m) => m.become(new Line({ start: cR, end: pt(cR, aP, Math.max(rr.getValue(), 0.02)), color: BLUE, strokeWidth: 4 })));
dP.addUpdater((m) => m.moveTo(pt(cR, aP, rr.getValue())));
const bR2 = new Text({ text: 'the loop contracts to a point', fontSize: 22 }).moveTo([3.5, -3.3, 0]);
await scene.play(new FadeOut(bR), new FadeIn(bR2));
await scene.play(rr.animateTo(0, { duration: 2, rateFunc: smooth }));
r1.clearUpdaters();
dP.clearUpdaters();
await scene.wait(1.5);
```

**Fig. 2** Left: a loop with one jump. Turning the loop moves its jump ends $P$ and $-P$ along the boundary, but they stay antipodal and never meet. Right: a loop with two jumps. The jump point $Q$ slides to $-P$ (and $-Q$ to $P$), the two jumps cancel, and the remaining loop contracts to the identity at the center.

## Example: 360° and 720° turns

Turn an object about a fixed axis $\hat e$ while $\theta$ increases from $0$ to $2\pi$. In the ball, the path goes from the center to the boundary point $\pi\hat e$, jumps to $-\pi\hat e$, and returns to the center. This is one jump, so a $360°$ turn is in Class Ⅱ and cannot be deformed into "no rotation".

A $720°$ turn about the same axis passes through the boundary twice. It has two jumps, so it is in Class Ⅰ and can be deformed into "no rotation". This is the mathematics behind the belt trick (plate trick).

## Vectors and spinors

[[Vectors - Overview|Vectors]] are not sensitive to the homotopy class: after a $360°$ turn, every vector is back at its original value. [[Spinors]] are sensitive to it. A $360°$ turn (Class Ⅱ) multiplies a spinor by $-1$, and only a $720°$ turn (Class Ⅰ) brings it back to its original value. In $SU(2)$, the path that follows a $360°$ turn starts at $I$ and ends at $-I$, so it is not closed; refer to [[Rotation using Matrices]] and [[Rotation using Quaternions]].

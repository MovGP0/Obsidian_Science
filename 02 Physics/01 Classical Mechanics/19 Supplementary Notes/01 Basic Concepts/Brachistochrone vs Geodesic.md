---
title: "Brachistochrone vs geodesic"
aliases:
  - Brachistochrone
  - Geodesic
---

> [!TLDR]
> A geodesic makes the path length stationary, and a brachistochrone makes the travel time of a sliding bead minimal. The brachistochrone is a cycloid, which is longer than the straight line but faster.

A **geodesic** is a curve on a curved surface with stationary length. Locally, it is the shortest path between two nearby points. A long geodesic is not always the shortest path, for example a great-circle arc longer than half a circle. In a flat plane, the geodesics are straight lines.

A **brachistochrone** is a curve between two points that minimizes the time it takes for a particle to slide without friction under the influence of gravity.

Both problems use the same variational method: write a quantity as an integral along the curve, and find the curve that makes the integral stationary with the [[Euler-Lagrange equation]]. The same method gives the [[Principle of Least Action]]. Only the integrand is different:

$$
\mechanical{L}=\int d\mechanical{s}\quad\text{(geodesic)},\qquad
t_{\mathrm{AB}}=\int\frac{d\mechanical{s}}{\mechanical{v}}\quad\text{(brachistochrone)}.
$$

## Brachistochrone solution

Let the bead start at rest at the origin, and let $\mechanical{h}=-\mechanical{y}\ge0$ be its depth below the start point. Energy conservation gives the speed $\mechanical{v}=\sqrt{2\mechanical{g}\mechanical{h}}$. With $d\mechanical{s}=\sqrt{1+\mechanical{h}'^2}\,d\mechanical{x}$, the travel time is

$$
t_{\mathrm{AB}}[\mechanical{h}]=\int\frac{\sqrt{1+\mechanical{h}'^2}}{\sqrt{2\mechanical{g}\mechanical{h}}}\,d\mechanical{x}.
$$

The integrand does not contain $\mechanical{x}$ explicitly. Thus the Euler–Lagrange equation has a first integral (the Beltrami identity), which simplifies to

$$
\mechanical{h}\,(1+\mechanical{h}'^2)=2\mechanical{a}=\text{constant}.
$$

The solution is the **cycloid**, the curve that a point on the rim of a rolling wheel of radius $\mechanical{a}$ draws:

$$
\mechanical{x}=\mechanical{a}(\varphi-\sin\varphi),\qquad\mechanical{y}=-\mechanical{a}(1-\cos\varphi).
$$

Check: $\mechanical{h}'=\sin\varphi/(1-\cos\varphi)$ gives $1+\mechanical{h}'^2=2/(1-\cos\varphi)$, so $\mechanical{h}(1+\mechanical{h}'^2)=2\mechanical{a}$. The wheel radius $\mechanical{a}$ is set by the end point. The full derivation is in [[11.03 Detailed Example of the Brachistochrone]], and the geometry of the curve is in [[Cycloids and trochoids]].

**Why the longer path is faster.** The cycloid starts vertically downward. The bead gains speed early, and then it uses this high speed for most of the path. The straight line is shorter, but the bead stays slow for longer on it.

**Tautochrone.** The cycloid has a second property: a bead released from rest at any point of the cycloid arrives at the lowest point after the same time $\pi\sqrt{\mechanical{a}/\mechanical{g}}$. Huygens used this property for an isochronous pendulum clock.

## Example: three paths between the same points

Go from $(0,0)$ to $(\pi\mechanical{a},-2\mechanical{a})$. This end point is the lowest point of the cycloid with $\varphi=\pi$. Compare three paths:

| Path | Length | Descent time |
| --- | --- | --- |
| Straight line | $3.72\,\mechanical{a}$ | $3.72\sqrt{\mechanical{a}/\mechanical{g}}$ |
| Circular arc (center above the end point, horizontal at the end) | $3.93\,\mechanical{a}$ | $3.18\sqrt{\mechanical{a}/\mechanical{g}}$ |
| Cycloid | $4.00\,\mechanical{a}$ | $\pi\sqrt{\mechanical{a}/\mechanical{g}}=3.14\sqrt{\mechanical{a}/\mechanical{g}}$ |

For $\mechanical{a}=\quantity{1}{m}$ and $\mechanical{g}=\quantity{9.81}{m\,s^{-2}}$, the times are $\quantity{1.19}{s}$, $\quantity{1.02}{s}$, and $\quantity{1.00}{s}$. The straight line has the shortest length (it is the geodesic of the plane) but the longest time. For the straight line, $t=\mechanical{L}\sqrt{2/(\mechanical{g}\mechanical{h})}$ with $\mechanical{h}=2\mechanical{a}$. The arc time is a numerical integral.

```graph
bounds: [-0.45, 0.6, 3.75, -2.45]
height: 440
width: 640
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[0, 0], [3.1416, -2]], att: {straightFirst: false, straightLast: false, strokeColor: '#888888', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [f:3.1416+3.4674*cos(x), f:1.4674+3.4674*sin(x), -2.7046, -1.5708], att: {strokeColor: '#e67e22', strokeWidth: 2.5}},
  {type: curve, def: [f:x-sin(x), f:-(1-cos(x)), 0, 3.1416], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: point, def: [0, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [3.1416, -2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [0.08, 0.25, 'A (start)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.1416, -2.25, 'B'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.75, -0.75, 'line: 3.72'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#666666'}},
  {type: text, def: [0.9, -0.98, 'arc: 3.18'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#e67e22'}},
  {type: text, def: [0.3, -1.75, 'cycloid: 3.14'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [3.7, 0.4, 'times in √(a/g)'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', useMathJax: false, strokeColor: '#555555'}}
]
```

**Fig. 1** Three paths from $A=(0,0)$ to $B=(\pi\mechanical{a},-2\mechanical{a})$, drawn with $\mechanical{a}=1$: straight line (gray), circular arc (orange), and cycloid (blue). The labels give the descent time from rest in units of $\sqrt{\mechanical{a}/\mechanical{g}}$. The cycloid is the longest path but the fastest.

```manim
const { Line, Dot, DashedLine, Text, ValueTracker, FadeIn, Create, linear, VGroup } = manim;

const g = 1, S = 1.75, ox = -2.75, oy = 1.9;
const P = (x, y) => [ox + S * x, oy + S * y, 0];
const R = (Math.PI ** 2 + 4) / 4, yc = R - 2, th0 = Math.atan2(-yc, -Math.PI);
const curves = {
  line: (u) => [Math.PI * u, -2 * u],
  arc: (u) => { const th = th0 + (-Math.PI / 2 - th0) * u; return [Math.PI + R * Math.cos(th), yc + R * Math.sin(th)]; },
  cyc: (u) => { const p = Math.PI * u; return [p - Math.sin(p), -(1 - Math.cos(p))]; },
};
// Travel-time table: dt = ds / sqrt(2 g h), with u = s^2 to remove the start singularity.
const table = (c) => {
  const M = 3000, ts = [0], pts = [c(0)];
  let T = 0;
  for (let i = 1; i <= M; i++) {
    const s0 = (i - 1) / M, s1 = i / M;
    const p0 = c(s0 * s0), p1 = c(s1 * s1), pm = c(((s0 + s1) / 2) ** 2);
    T += Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / Math.sqrt(2 * g * Math.max(-pm[1], 1e-12));
    ts.push(T); pts.push(p1);
  }
  return { ts, pts, T };
};
const at = (tab, t) => {
  if (t >= tab.T) return tab.pts[tab.pts.length - 1];
  let lo = 0, hi = tab.ts.length - 1;
  while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (tab.ts[mid] <= t) lo = mid; else hi = mid; }
  const f = (t - tab.ts[lo]) / (tab.ts[hi] - tab.ts[lo]);
  const a = tab.pts[lo], b = tab.pts[hi];
  return [a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])];
};
const cols = { line: '#aaaaaa', arc: '#e67e22', cyc: '#5b8def' };
const tabs = {}, paths = [], beads = {};
for (const k of ['line', 'arc', 'cyc']) {
  tabs[k] = table(curves[k]);
  const segs = [];
  const n = 60;
  for (let i = 0; i < n; i++) {
    const a = curves[k](i / n), b = curves[k]((i + 1) / n);
    segs.push(new Line({ start: P(a[0], a[1]), end: P(b[0], b[1]), color: cols[k], strokeWidth: 3 }));
  }
  paths.push(new VGroup(...segs));
  beads[k] = new Dot({ point: P(0, 0), radius: 0.12, color: cols[k] });
}
const ground = new DashedLine({ start: P(-0.2, -2), end: P(3.6, -2), color: '#666666' });
const title = new Text({ text: 'Frictionless beads released together, v = √(2g|y|)', fontSize: 26, color: '#ffffff' }).moveTo([0, 3.25, 0]);
await scene.play(new FadeIn(title), new Create(ground));
await scene.play(...paths.map((p) => new Create(p, { duration: 1.5 })));
scene.add(beads.line, beads.arc, beads.cyc);

const t = new ValueTracker(0);
const driver = new Dot({ point: [0, 0, 0], radius: 0.001, color: '#000000' });
driver.addUpdater(() => {
  for (const k of ['line', 'arc', 'cyc']) { const p = at(tabs[k], t.getValue()); beads[k].moveTo(P(p[0], p[1])); }
});
scene.add(driver);

const slow = 1.7;
const label = (txt, col, y) => new Text({ text: txt, fontSize: 24, color: col }).moveTo([4.6, y, 0]);
await scene.play(t.animateTo(tabs.cyc.T, { duration: slow * tabs.cyc.T, rateFunc: linear }));
const l1 = label('1. cycloid  3.14 √(a/g)', cols.cyc, 1.4);
await scene.play(new FadeIn(l1, { duration: 0.3 }), t.animateTo(tabs.arc.T, { duration: 0.3, rateFunc: linear }));
const l2 = label('2. arc  3.18 √(a/g)', cols.arc, 0.9);
await scene.play(new FadeIn(l2, { duration: 0.3 }), t.animateTo(tabs.line.T, { duration: slow * (tabs.line.T - tabs.arc.T), rateFunc: linear }));
const l3 = label('3. line  3.72 √(a/g)', cols.line, 0.4);
await scene.play(new FadeIn(l3, { duration: 0.4 }));
driver.clearUpdaters();
await scene.wait(2);
```

**Fig. 2** Three beads start together from rest and slide without friction on the line, the arc, and the cycloid of Fig. 1. The time runs $1.7$ times slower than for $\mechanical{a}=1$, $\mechanical{g}=1$. The cycloid bead arrives first, just before the arc bead, and the bead on the shortest path (the line) arrives last.

**Geodesic view of the brachistochrone.** If we measure the "length" of a curve by its travel time, $d\tau=d\mechanical{s}/\sqrt{2\mechanical{g}\mechanical{h}}$, then the brachistochrone is a geodesic for this new measure of length. Light in a medium with a changing refractive index follows the same type of path (Fermat's principle).

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{x},\mechanical{y}$ | $\unit{m}$ | Coordinates | The horizontal position and the height, with the start point at the origin. |
| $\mechanical{h}$ | $\unit{m}$ | Depth | The vertical distance below the start point, $\mechanical{h}=-\mechanical{y}$. |
| $\mechanical{s},\mechanical{L}$ | $\unit{m}$ | Arc length and path length | The length along the curve and the total length of a path. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Speed | The speed of the bead, $\sqrt{2\mechanical{g}\mechanical{h}}$ for a start from rest. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The free-fall acceleration. |
| $\mechanical{a}$ | $\unit{m}$ | Rolling-circle radius | The radius of the circle that generates the cycloid. |
| $\varphi$ | $\unit{rad}$ | Rolling angle | The angle through which the generating circle has turned. |
| $t_{\mathrm{AB}},t,\tau$ | $\unit{s}$ | Travel time | The time to slide from $A$ to $B$, and the time measure along a curve. |

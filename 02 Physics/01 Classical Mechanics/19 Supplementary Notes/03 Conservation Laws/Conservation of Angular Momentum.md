---
title: "Conservation of Angular Momentum"
---

> [!TLDR]
> Central internal forces exert no net torque, so only external torques change the total angular momentum $\mechanical{\vec L}=\sum\mechanical{\vec r}_i\times\mechanical{\vec p}_i$. If the external torque about a fixed point is zero, $\mechanical{\vec L}$ about that point is constant.

A skater spins faster when she pulls in her arms, and a planet moves faster near the Sun than far from it. Nobody pushes the skater or the planet in the direction of motion. Both effects come from one law: the conservation of angular momentum.

> [!note]
> Linear and angular momentum are **distinct conserved quantities**: linear momentum comes from translation symmetry and angular momentum from rotation symmetry. They are connected because translations and rotations belong to one symmetry group (see [[Hamiltonian formulation of Angular Momentum]]).

## Derivation

Consider $n$ particles with positions $\mechanical{\vec r}_i$, measured from a fixed point $O$, and momenta $\mechanical{\vec p}_i=\mechanical{m}_i\mechanical{\vec v}_i$. The total angular momentum about $O$ is

$$
\mechanical{\vec L}=\sum_{i=1}^n \mechanical{\vec r}_i\times\mechanical{\vec p}_i .
$$

Differentiate with the product rule:

$$
\frac{d\mechanical{\vec L}}{dt}
=\sum_{i=1}^n \mechanical{\vec v}_i\times\mechanical{m}_i\mechanical{\vec v}_i
+\sum_{i=1}^n \mechanical{\vec r}_i\times\frac{d\mechanical{\vec p}_i}{dt}.
$$

The first sum is zero, because the cross product of a vector with itself is zero. In the second sum, use Newton's second law. The force on particle $i$ is the external force $\mechanical{\vec F}_i^{(e)}$ plus the internal forces $\mechanical{\vec F}_{ij}$ from the other particles:

$$
\frac{d\mechanical{\vec L}}{dt}
=\sum_{i} \mechanical{\vec r}_i\times\mechanical{\vec F}_i^{(e)}
+\sum_{i}\sum_{j\neq i} \mechanical{\vec r}_i\times\mechanical{\vec F}_{ij}.
$$

**Internal torques cancel.** Group the internal terms in pairs $(i,j)$ and $(j,i)$. With the third law, $\mechanical{\vec F}_{ji}=-\mechanical{\vec F}_{ij}$:

$$
\mechanical{\vec r}_i\times\mechanical{\vec F}_{ij}+\mechanical{\vec r}_j\times\mechanical{\vec F}_{ji}
=(\mechanical{\vec r}_i-\mechanical{\vec r}_j)\times\mechanical{\vec F}_{ij}.
$$

Now assume the **strong form of the third law**: the internal forces are central, so $\mechanical{\vec F}_{ij}$ points along the line $\mechanical{\vec r}_i-\mechanical{\vec r}_j$ between the two particles. Then the cross product is zero. Gravity, the electrostatic force, and ideal springs satisfy this condition.

What remains is the total external torque $\mechanical{\vec\tau}^{(e)}$:

$$
\frac{d\mechanical{\vec L}}{dt}=\sum_{i} \mechanical{\vec r}_i\times\mechanical{\vec F}_i^{(e)}=\mechanical{\vec\tau}^{(e)} .
$$

> [!theorem] Conservation of angular momentum
> If the total external torque about a fixed point $O$ is zero, the total angular momentum about $O$ is constant:
>
> $$
> \mechanical{\vec\tau}^{(e)}=0\quad\Rightarrow\quad\mechanical{\vec L}=\text{constant}.
> $$

The law also applies to one component. If only the torque component $\mechanical{\tau}_z^{(e)}$ is zero, then only $\mechanical{L}_z$ is conserved. Compare this with [[Conservation of Linear Momentum]], where the internal forces cancel and only external forces change $\mechanical{\vec P}$. Here the internal *torques* cancel, which needs the additional condition that the forces are central.

In the Lagrangian picture, the same law follows from rotation symmetry: if the Lagrangian does not change when the whole system turns about an axis, the angular momentum about that axis is conserved (see [[Noethers Theorem]]).

## Example: the spinning skater

A skater spins on the ice about a vertical axis. The ice exerts almost no torque about this axis, so $\mechanical{L}_z=\mechanical{I}\mechanical{\omega}$ is constant. When she pulls in her arms, mass comes closer to the axis, and her moment of inertia $\mechanical{I}$ becomes smaller. Thus

$$
\mechanical{I}_1\mechanical{\omega}_1=\mechanical{I}_2\mechanical{\omega}_2
\quad\Rightarrow\quad
\mechanical{\omega}_2=\frac{\mechanical{I}_1}{\mechanical{I}_2}\,\mechanical{\omega}_1 .
$$

With $\mechanical{I}_1=\quantity{4.0}{kg\,m^2}$ (arms out), $\mechanical{I}_2=\quantity{1.6}{kg\,m^2}$ (arms in), and $\mechanical{\omega}_1=\quantity{2.0}{rad\,s^{-1}}$, the new angular speed is $\mechanical{\omega}_2=\quantity{5.0}{rad\,s^{-1}}$.

The rotational kinetic energy is not conserved. It increases from $\tfrac12\mechanical{I}_1\mechanical{\omega}_1^2=\quantity{8}{J}$ to $\tfrac12\mechanical{I}_2\mechanical{\omega}_2^2=\quantity{20}{J}$. The skater's muscles supply the difference of $\quantity{12}{J}$, because they must pull the arms inward against the outward tendency of the rotating mass.

## Example: Kepler's second law

The Sun pulls a planet with a central force, directed along $\mechanical{\vec r}$ from the planet to the Sun. Take the Sun as the fixed point (a good approximation, because the Sun is much heavier). The torque $\mechanical{\vec r}\times\mechanical{\vec F}$ is zero, so the planet's angular momentum $\mechanical{\vec L}=\mechanical{m}\mechanical{\vec r}\times\mechanical{\vec v}$ is constant.

In a short time $dt$, the planet moves by $d\mechanical{\vec r}=\mechanical{\vec v}\,dt$. The line from the Sun to the planet sweeps out a thin triangle with the area

$$
d\mechanical{A}=\tfrac12\left|\mechanical{\vec r}\times d\mechanical{\vec r}\right|
=\tfrac12\left|\mechanical{\vec r}\times\mechanical{\vec v}\right|dt
=\frac{\left|\mechanical{\vec L}\right|}{2\mechanical{m}}\,dt .
$$

Thus the areal velocity is constant:

$$
\frac{d\mechanical{A}}{dt}=\frac{\left|\mechanical{\vec L}\right|}{2\mechanical{m}}=\text{constant}.
$$

This is **Kepler's second law**: the line from the Sun to a planet sweeps out equal areas in equal times. Near the Sun (perihelion), $\mechanical{r}$ is small, so the planet must move faster to sweep the same area. Far from the Sun (aphelion), it moves more slowly. The law holds for every central force, not only for gravity. See also [[06.08 Kepler's Three Laws]].

```graph
bounds: [-1.85, 1.0, 0.75, -1.0]
height: 538
width: 700
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: curve, def: ['f:cos(x)-0.6', 'f:0.8*sin(x)', 0, 6.2832], att: {fixed: true, strokeColor: '#475569', strokeWidth: 2}},
  {type: polygon, def: [[0, 0], [0.121, -0.555], [0.177, -0.504], [0.23, -0.446], [0.28, -0.38], [0.324, -0.307], [0.359, -0.226], [0.385, -0.138], [0.398, -0.047], [0.398, 0.047], [0.385, 0.138], [0.359, 0.226], [0.324, 0.307], [0.28, 0.38], [0.23, 0.446], [0.177, 0.504], [0.121, 0.555]], att: {fixed: true, fillColor: '#2563eb', fillOpacity: 0.35, borders: {strokeColor: '#2563eb', strokeWidth: 1}, vertices: {visible: false}}},
  {type: polygon, def: [[0, 0], [-1.576, 0.174], [-1.582, 0.151], [-1.587, 0.128], [-1.591, 0.105], [-1.595, 0.082], [-1.597, 0.058], [-1.599, 0.035], [-1.6, 0.012], [-1.6, -0.012], [-1.599, -0.035], [-1.597, -0.058], [-1.595, -0.082], [-1.591, -0.105], [-1.587, -0.128], [-1.582, -0.151], [-1.576, -0.174]], att: {fixed: true, fillColor: '#dc2626', fillOpacity: 0.35, borders: {strokeColor: '#dc2626', strokeWidth: 1}, vertices: {visible: false}}},
  {type: point, def: [0, 0], att: {size: 6, fixed: true, withLabel: false, fillColor: '#f59e0b', strokeColor: '#b45309'}},
  {type: text, def: [-0.06, -0.09, 'Sun'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.24, 0.0, 'A₁'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle', color: '#1e3a8a'}},
  {type: text, def: [-1.2, 0.22, 'A₂'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'bottom', color: '#991b1b'}},
  {type: text, def: [0.7, 0.9, 'perihelion: fast'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-1.8, 0.9, 'aphelion: slow'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.45, 0.84], [0.3, 0.44]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#475569', strokeWidth: 1}},
  {type: line, def: [[-1.5, 0.84], [-1.58, 0.22]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#475569', strokeWidth: 1}}
]
```

**Fig. 1** Kepler orbit with eccentricity $0.6$; the Sun is at one focus. The two shaded sectors are swept in equal times, each $0.7/(2\pi)\approx11\,\%$ of the period, one around perihelion and one around aphelion. The sectors have different shapes but the same area, $\mechanical{A}_1=\mechanical{A}_2$, because $d\mechanical{A}/dt=\lvert\mechanical{\vec L}\rvert/(2\mechanical{m})$ is constant.

```manim
const { Polygon, Dot, Text, ParametricFunction, ValueTracker, FadeIn, Create, linear } = manim;

// Kepler orbit: semi-major axis a = 3, eccentricity e = 0.6, Sun at the focus.
const a = 3, e = 0.6, b = a * Math.sqrt(1 - e * e), sx = 0.3, sy = -0.2;
const solveE = (M) => { let E = M; for (let k = 0; k < 30; k++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E)); return E; };
const pos = (M) => { const E = solveE(M); return [sx + a * (Math.cos(E) - e), sy + b * Math.sin(E), 0]; };
const sun = [sx, sy, 0];
const n = 8, dM = 2 * Math.PI / n;      // equal time intervals: equal steps of the mean anomaly M
const colors = ['#58c4dd', '#fc6255', '#83c167', '#ffff00', '#9a72ac', '#ff862f', '#5cd0b3', '#f7a1a3'];
const sector = (M0, M1, color) => {
  const pts = [sun];
  for (let k = 0; k <= 30; k++) pts.push(pos(M0 + (M1 - M0) * k / 30));
  return new Polygon({ vertices: pts, color: color, fillOpacity: 0.45, strokeWidth: 1 });
};
const area = (M0, M1) => {      // shoelace area of the sector polygon, in scene units
  const pts = [sun]; for (let k = 0; k <= 200; k++) pts.push(pos(M0 + (M1 - M0) * k / 200));
  let s = 0; for (let k = 0; k < pts.length; k++) { const p = pts[k], q = pts[(k + 1) % pts.length]; s += p[0] * q[1] - q[0] * p[1]; }
  return Math.abs(s) / 2;
};

const orbit = new ParametricFunction({ func: (t) => [sx + a * (Math.cos(t) - e), sy + b * Math.sin(t), 0], tRange: [0, 2 * Math.PI], numSamples: 200, color: '#aaaaaa', strokeWidth: 2 });
const sunDot = new Dot({ point: sun, radius: 0.14, color: '#ffcc00' });
const title = new Text({ text: 'equal times → equal areas', fontSize: 28, color: '#ffffff' }).moveTo([-2.0, 3.45, 0]);
await scene.play(new Create(orbit, { duration: 1 }), new FadeIn(sunDot), new FadeIn(title));

const M = new ValueTracker(0);
const planet = new Dot({ point: pos(0), radius: 0.11, color: '#ffffff' });
planet.addUpdater((m) => { m.moveTo(pos(M.getValue())); });
scene.add(planet);
for (let k = 0; k < n; k++) {
  const M0 = k * dM;
  const live = sector(M0, M0 + 1e-3, colors[k]);
  live.addUpdater((m) => { m.become(sector(M0, Math.max(M.getValue(), M0 + 1e-3), colors[k])); });
  scene.add(live);
  await scene.play(M.animateTo(M0 + dM, { duration: 1.5, rateFunc: linear }));
  live.clearUpdaters();
  live.become(sector(M0, M0 + dM, colors[k]));
  const label = new Text({ text: 'sector ' + (k + 1) + ':  A = ' + area(M0, M0 + dM).toFixed(2), fontSize: 22, color: colors[k] })
    .moveTo([4.8, 2.6 - 0.62 * k, 0]);
  scene.add(label);
}
planet.clearUpdaters();
await scene.wait(2);
```

**Fig. 2** A planet on a Kepler orbit (eccentricity $0.6$) sweeps out one colored sector in each of eight equal time intervals, starting at perihelion. The planet moves fast near the Sun and slowly far from it. The sectors are long and thin far from the Sun and short and wide near it, but the computed areas on the right are all equal (in scene units).

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec L},\mechanical{L}_z$ | $\unit{kg\,m^2\,s^{-1}}$ | Angular momentum | The total angular momentum about the fixed point and its axial component. |
| $\mechanical{\vec r}_i,\mechanical{\vec r},\mechanical{r}$ | $\unit{m}$ | Position | The position of a particle or planet relative to the fixed point, and its distance. |
| $\mechanical{\vec p}_i$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | The linear momentum of particle $i$. |
| $\mechanical{\vec P}$ | $\unit{kg\,m\,s^{-1}}$ | Total momentum | The sum of the momenta of all particles. |
| $\mechanical{m}_i,\mechanical{m}$ | $\unit{kg}$ | Mass | The mass of a particle or planet. |
| $\mechanical{\vec v}_i,\mechanical{\vec v}$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of a particle or planet. |
| $\mechanical{\vec F}_i^{(e)},\mechanical{\vec F}$ | $\unit{N}$ | External force | The force on a particle from outside the system, or the Sun's force on the planet. |
| $\mechanical{\vec F}_{ij},\mechanical{\vec F}_{ji}$ | $\unit{N}$ | Internal force | The force on one particle by another particle of the system. |
| $\mechanical{\vec\tau}^{(e)},\mechanical{\tau}_z^{(e)}$ | $\unit{N\,m}$ | External torque | The total torque of the external forces about the fixed point and its axial component. |
| $\mechanical{I},\mechanical{I}_1,\mechanical{I}_2$ | $\unit{kg\,m^2}$ | Moment of inertia | The rotational inertia of the skater about the vertical axis. |
| $\mechanical{\omega},\mechanical{\omega}_1,\mechanical{\omega}_2$ | $\unit{rad\,s^{-1}}$ | Angular speed | The rotation rate of the skater. |
| $\mechanical{A},\mechanical{A}_1,\mechanical{A}_2$ | $\unit{m^2}$ | Swept area | The area swept by the line from the Sun to the planet. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

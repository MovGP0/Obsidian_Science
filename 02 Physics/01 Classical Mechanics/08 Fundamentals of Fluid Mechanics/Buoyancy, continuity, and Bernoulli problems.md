---
title: "Buoyancy, continuity, and Bernoulli problems"
---

> [!TLDR]
> Use displaced fluid weight, mass conservation, and mechanical energy balance to predict buoyancy and flow.

These worked problems follow a lecture course. Buoyancy depends on pressure, so the note starts with fluid statics. Then it treats buoyancy, continuity, and Bernoulli's equation. Theory: [[08.02 Pressure and Hydrostatics]], [[08.04 Archimedes' Principle]], [[08.05 Continuity Equation]], and [[08.06 Bernoulli's Equation]].

## Fluid statics

Pressure is force per unit area. For uniform pressure, $\mechanical{P}=\mechanical{F}/\mechanical{A}$. Locally, $\mechanical{P}=\mathrm{d}\mechanical{F}_\perp/\mathrm{d}\mechanical{A}$. A pascal is $\unit{N/m^2}$, and $\quantity{1}{atm}\approx\quantity{1.013\times10^5}{Pa}$. Density is $\mechanical{\rho}=\mechanical{m}/\mechanical{V}$ in $\unit{kg/m^3}$, so $\mechanical{m}=\mechanical{\rho}\mechanical{V}$.

A hammer exerts $\quantity{500}{N}$ on a nail with tip area $\quantity{1}{mm^2}=\quantity{10^{-6}}{m^2}$. The pressure at the tip is

$$
\mechanical{P}=\frac{\quantity{500}{N}}{\quantity{10^{-6}}{m^2}}
=\quantity{5\times10^8}{Pa}\approx\quantity{5{,}000}{atm}.
$$

In a fluid at rest, pressure increases with depth: $\mechanical{P}=\mechanical{P}_0+\mechanical{\rho}\mechanical{g}\mechanical{h}$ at depth $\mechanical{h}$ below a surface at pressure $\mechanical{P}_0$.

## Buoyancy

### Archimedes' principle

The buoyant force equals the weight of the displaced fluid. For a submerged cube of side $\mechanical{h}$, take the pressure at the top face as $\mechanical{P}_0$. The pressure at the bottom face is $\mechanical{P}_0+\mechanical{\rho}\mechanical{g}\mechanical{h}$, and each horizontal face has area $\mechanical{A}=\mechanical{h}^2$. The forces on the vertical faces cancel.

![[Kyle Kabasares - Newtonian Mechanics - Buoyancy from Pressure Difference.png|**Fig. 202** The cube, fluid pressure at the top and bottom, and forces on the two faces.]]

$$
\mechanical{F}_B=\mechanical{F}_{\mathrm{bottom}}-\mechanical{F}_{\mathrm{top}}
=(\mechanical{P}_0+\mechanical{\rho}\mechanical{g}\mechanical{h})\mechanical{A}-\mechanical{P}_0\mechanical{A}
=\mechanical{\rho}\mechanical{g}\mechanical{h}^3.
$$

In general, $\mechanical{F}_B=\mechanical{\rho}_f\mechanical{V}_f\mechanical{g}$, with $\mechanical{V}_f$ the displaced fluid volume and $\mechanical{\rho}_f$ its density.

### Floating steel ship

A ship contains air, and the displaced water gives the upward force that balances its weight. Use a ship of mass $\mechanical{m}=\quantity{2\times10^5}{kg}$ with a rectangular footprint $\mechanical{w}=\quantity{15}{m}$ by $\mechanical{L}=\quantity{25}{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Floating Ship and Displaced Volume.png|**Fig. 203** The waterline, buoyant force, and weight of the ship.]]

$$
\mechanical{F}_B-\mechanical{m}\mechanical{g}=0,\qquad
\mechanical{m}\mechanical{g}=\quantity{1.96\times10^6}{N},\qquad
\mechanical{F}_B=\mechanical{\rho}_w\mechanical{g}\mechanical{h}\mechanical{w}\mechanical{L}.
$$

With $\mechanical{\rho}_w=\quantity{1{,}000}{kg/m^3}$, the ship floats with $\mechanical{h}=\mechanical{m}/(\mechanical{\rho}_w\mechanical{w}\mechanical{L})\approx\quantity{0.53}{m}$ below the waterline.

### Displacement and buoyancy

A dense metal chunk of mass $\mechanical{m}$ falls from a ship and sinks. The water level goes down. On the ship, the chunk displaces its weight in water, a volume $\mechanical{m}/\mechanical{\rho}_w$. On the bottom, it displaces only its own volume, $\mechanical{m}/\mechanical{\rho}_{\mathrm{metal}}$. Since $\mechanical{\rho}_{\mathrm{metal}}>\mechanical{\rho}_w$,

$$
\frac{\mechanical{m}}{\mechanical{\rho}_w}>\frac{\mechanical{m}}{\mechanical{\rho}_{\mathrm{metal}}},
$$

so less water is displaced after the chunk sinks. The lighter ship also floats higher.

### Balloon carrying cargo

A spherical balloon of radius $\mechanical{r}$ and envelope mass $\mechanical{m}_b$ is filled with helium. Find the maximum cargo mass $\mechanical{m}_c$.

![[Kyle Kabasares - Newtonian Mechanics - Balloon Carrying Cargo.png|**Fig. 204** Helium-filled balloon, payload, and upward buoyant force.]]

The displaced air volume equals the helium volume, $\mechanical{V}=\tfrac43\pi\mechanical{r}^3$. At the maximum load, the forces balance:

$$
\sum\mechanical{F}_y=\mechanical{\rho}_{\mathrm{air}}\mechanical{V}\mechanical{g}-\mechanical{\rho}_{\mathrm{He}}\mechanical{V}\mechanical{g}-\mechanical{m}_b\mechanical{g}-\mechanical{m}_c\mechanical{g}=0,
\qquad
\mechanical{m}_c=\tfrac43\pi\mechanical{r}^3(\mechanical{\rho}_{\mathrm{air}}-\mechanical{\rho}_{\mathrm{He}})-\mechanical{m}_b.
$$

The factor $\mechanical{g}$ cancels. Only the density difference between air and helium lifts the load.

**Numerical case (assumed values).** For $\mechanical{r}=\quantity{5}{m}$, $\mechanical{\rho}_{\mathrm{air}}=\quantity{1.29}{kg/m^3}$, $\mechanical{\rho}_{\mathrm{He}}=\quantity{0.18}{kg/m^3}$ (both at $0\,^\circ\mathrm{C}$ and $\quantity{1}{atm}$), and $\mechanical{m}_b=\quantity{100}{kg}$: $\mechanical{V}\approx\quantity{524}{m^3}$, the net lift is $\mechanical{V}(\mechanical{\rho}_{\mathrm{air}}-\mechanical{\rho}_{\mathrm{He}})\approx\quantity{580}{kg}$, and $\mechanical{m}_c\approx\quantity{480}{kg}$.

## Fluid dynamics

### Assumptions and continuity

The simplifying assumptions are:

- inviscid flow (no internal friction);
- steady flow (the velocity at each point does not change with time);
- incompressible flow (constant density); and
- irrotational flow.

For steady incompressible flow in a pipe, mass conservation gives $\mechanical{A}_1\mechanical{v}_1=\mechanical{A}_2\mechanical{v}_2$. The volume flow rate is $\mechanical{R}=\mechanical{A}\mechanical{v}$ in $\unit{m^3/s}$. At a fixed flow rate, a larger cross section gives a smaller flow speed.

![[Kyle Kabasares - Newtonian Mechanics - Continuity in a Widening Pipe.png|**Fig. 205** Flow from a narrow to a wider section.]]

### Bernoulli's equation

The quantity $\mechanical{P}+\tfrac12\mechanical{\rho}\mechanical{v}^2+\mechanical{\rho}\mechanical{g}\mechanical{y}$ is constant along a streamline for steady incompressible inviscid flow.

![[Kyle Kabasares - Newtonian Mechanics - Bernoulli Pipe at Two Heights.png|**Fig. 206** Two cross sections with different pressures, speeds, and elevations.]]

$$
\mechanical{P}_1+\tfrac12\mechanical{\rho}\mechanical{v}_1^2+\mechanical{\rho}\mechanical{g}\mechanical{y}_1=\mechanical{P}_2+\tfrac12\mechanical{\rho}\mechanical{v}_2^2+\mechanical{\rho}\mechanical{g}\mechanical{y}_2.
$$

Each term is an energy per unit volume. The pressure $\mechanical{P}$ is the work that the surrounding fluid does per unit volume to push a parcel along. The term $\tfrac12\mechanical{\rho}\mechanical{v}^2$ is the kinetic energy per unit volume, and $\mechanical{\rho}\mechanical{g}\mechanical{y}$ is the potential energy per unit volume. Bernoulli's equation is thus the work–energy theorem for a fluid parcel without friction. The density is the same at both points, because the flow is incompressible.

### Flow through a rising pipe

Find the exit speed $\mechanical{v}_2$ for a pipe like the one in Fig. 206. The pipe rises by $\mechanical{y}_2=\quantity{1}{m}$ and $\mechanical{A}_1=\mechanical{A}_2/2$. Take $\mechanical{y}_1=0$ and $\mechanical{P}_1=\mechanical{P}_2$, because both ends are open to the air.

Bernoulli's equation reduces to $\tfrac12\mechanical{v}_1^2=\tfrac12\mechanical{v}_2^2+\mechanical{g}\mechanical{y}_2$. Continuity gives $\mechanical{v}_1=(\mechanical{A}_2/\mechanical{A}_1)\mechanical{v}_2=2\mechanical{v}_2$. Therefore

$$
\tfrac12(2\mechanical{v}_2)^2-\tfrac12\mechanical{v}_2^2=\mechanical{g}\mechanical{y}_2,\qquad
\mechanical{v}_2=\sqrt{\tfrac23\mechanical{g}\mechanical{y}_2}\approx\quantity{2.6}{m/s}.
$$

### Torricelli's law

Find the initial efflux speed from a small hole of area $\mechanical{A}_1$ at height $\mechanical{y}_1$. The tank is open, with its free surface at $\mechanical{y}_2$ and surface area $\mechanical{A}_2$.

![[Kyle Kabasares - Newtonian Mechanics - Torricelli Efflux from a Tank.png|**Fig. 207** Open tank, free surface, and outlet.]]

Both points are at atmospheric pressure $\mechanical{P}_0$. Since $\mechanical{A}_2\gg\mechanical{A}_1$, continuity gives $\mechanical{v}_2\approx0$. Bernoulli's equation reduces to

$$
\tfrac12\mechanical{\rho}\mechanical{v}_1^2+\mechanical{\rho}\mechanical{g}\mechanical{y}_1=\mechanical{\rho}\mechanical{g}\mechanical{y}_2,\qquad
\mechanical{v}_1=\sqrt{2\mechanical{g}(\mechanical{y}_2-\mechanical{y}_1)}.
$$

This is the speed of free fall from the surface to the hole. For a depth of $\quantity{2}{m}$, $\mechanical{v}_1\approx\quantity{6.3}{m/s}$.

Continuity and Bernoulli's equation together imply that, at the same height, the pressure falls where the flow speed increases.

### Pressure in a narrowing pipe

The two sections are at the same height, so the height terms in Bernoulli's equation cancel. Continuity gives $\mechanical{A}_1\mechanical{v}_1=\mechanical{A}_2\mechanical{v}_2$, and $\mechanical{A}_2<\mechanical{A}_1$ gives $\mechanical{v}_2>\mechanical{v}_1$.

![[Kyle Kabasares - Newtonian Mechanics - Pressure Drop in a Narrowing Pipe.png|**Fig. 208** The pipe narrows from cross section A₁ to A₂.]]

$$
\mechanical{P}_1+\tfrac12\mechanical{\rho}\mechanical{v}_1^2=\mechanical{P}_2+\tfrac12\mechanical{\rho}\mechanical{v}_2^2,\qquad
\mechanical{P}_2-\mechanical{P}_1=\tfrac12\mechanical{\rho}(\mechanical{v}_1^2-\mechanical{v}_2^2)<0.
$$

At a fixed flow rate $\mechanical{R}$, both quantities depend only on the local cross section $\mechanical{A}$:

$$
\mechanical{v}(\mechanical{A})=\frac{\mechanical{R}}{\mechanical{A}},\qquad
\mechanical{P}(\mechanical{A})=\mechanical{P}_1+\tfrac12\mechanical{\rho}\mechanical{R}^2\left(\frac{1}{\mechanical{A}_1^2}-\frac{1}{\mechanical{A}^2}\right).
$$

For water with $\mechanical{R}=\quantity{0.01}{m^3/s}$ and $\mechanical{A}_1=\quantity{100}{cm^2}$, the speed is $\quantity{1}{m/s}$ at $\mechanical{A}_1$. When the pipe narrows to $\quantity{20}{cm^2}$, the speed is $\quantity{5}{m/s}$ and the pressure drop is $\quantity{12}{kPa}$. The pressure drop grows as $1/\mechanical{A}^2$, so the last part of the narrowing gives most of the drop.

```graph
bounds: [-10, 14.2, 110, -2.2]
height: 400
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
    ticks: {ticksDistance: 20, minorTicks: 1}
  y:
    withLabel: false
    ticks: {ticksDistance: 2, minorTicks: 1}
elements: [
  {type: functiongraph, def: [f:100/x, 20, 100], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:0.5*((100/x)**2-1), 20, 100], att: {strokeColor: '#d62728', strokeWidth: 3}},
  {type: line, def: [[100, 0], [100, 13]], att: {straightFirst: false, straightLast: false, strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [104, -1.2, 'A (cm²)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [98, 12.6, 'A₁'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [36, 9.5, 'v = R/A (m/s)'], att: {fixed: true, fontSize: 16, color: '#2455e6', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [36, 8.2, 'P₁ − P (kPa)'], att: {fixed: true, fontSize: 16, color: '#d62728', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [21.5, 12.0, '12 kPa'], att: {fixed: true, fontSize: 14, color: '#d62728', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [22, 5.4, '5 m/s'], att: {fixed: true, fontSize: 14, color: '#2455e6', anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 209** Flow speed $\mechanical{v}$ (blue, in $\unit{m/s}$) and pressure drop $\mechanical{P}_1-\mechanical{P}$ (red, in $\unit{kPa}$) against the cross section $\mechanical{A}$ for water at $\mechanical{R}=\quantity{0.01}{m^3/s}$ and $\mechanical{A}_1=\quantity{100}{cm^2}$.

```manim
const { Line, Dot, Text, ValueTracker, FadeIn, Create, linear } = manim;

// Pipe with half-height y(x): wide (1.0), narrow (0.4), wide again. Plug flow, flow rate Q per unit depth.
const yc = -1.6, X0 = -6.6, X1 = 6.6, Yw = 1.0, Yn = 0.4, Q = 1.4;
const yHalf = (x) => {
  const a = Math.abs(x);
  if (a <= 0.8) return Yn;
  if (a >= 2.2) return Yw;
  const s = (a - 0.8) / 1.4;
  return Yn + (Yw - Yn) * (1 - Math.cos(Math.PI * s)) / 2;
};
const speed = (x) => Q / (2 * yHalf(x));

// Travel time T(x) from the inlet; parcels enter at equal time intervals.
const xs = [], Ts = [];
let T = 0;
const n = 1320, dx = (X1 - X0) / n;
for (let i = 0; i <= n; i++) {
  const x = X0 + i * dx;
  if (i > 0) T += dx / speed(x - dx / 2);
  xs.push(x); Ts.push(T);
}
const Ttot = T;
const xAt = (tau) => {
  let lo = 0, hi = n;
  while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (Ts[mid] <= tau) lo = mid; else hi = mid; }
  const f = (tau - Ts[lo]) / (Ts[hi] - Ts[lo]);
  return xs[lo] + f * (xs[hi] - xs[lo]);
};

const walls = [];
for (let i = 0; i < 88; i++) {
  const a = X0 + (i / 88) * (X1 - X0), b = X0 + ((i + 1) / 88) * (X1 - X0);
  walls.push(new Line({ start: [a, yc + yHalf(a), 0], end: [b, yc + yHalf(b), 0], color: '#e5e7eb', strokeWidth: 3 }));
  walls.push(new Line({ start: [a, yc - yHalf(a), 0], end: [b, yc - yHalf(b), 0], color: '#e5e7eb', strokeWidth: 3 }));
}

// Piezometer tubes: pressure head P/(rho g) = H0 - v^2/(2g), drawn to scale.
const tubesX = [-4.4, 0, 4.4];
const head = (x) => 2.9 - 0.5 * speed(x) ** 2;
const tubes = [];
tubesX.forEach((x) => {
  const y0 = yc + yHalf(x);
  tubes.push(new Line({ start: [x - 0.16, y0, 0], end: [x - 0.16, y0 + 3.0, 0], color: '#9ca3af', strokeWidth: 2 }));
  tubes.push(new Line({ start: [x + 0.16, y0, 0], end: [x + 0.16, y0 + 3.0, 0], color: '#9ca3af', strokeWidth: 2 }));
});
const labels = [
  new Text({ text: 'wide: slow, high P', fontSize: 22, color: '#93c5fd' }).moveTo([-4.4, -3.15, 0]),
  new Text({ text: 'narrow: fast, low P', fontSize: 22, color: '#fca5a5' }).moveTo([0, -3.15, 0]),
  new Text({ text: 'wide: slow, high P', fontSize: 22, color: '#93c5fd' }).moveTo([4.4, -3.15, 0]),
  new Text({ text: 'A₁v₁ = A₂v₂', fontSize: 26, color: '#facc15' }).moveTo([-4.4, 3.45, 0]),
  new Text({ text: 'P + ½ρv² = constant', fontSize: 26, color: '#facc15' }).moveTo([2.6, 3.45, 0]),
];

const rows = [-0.66, -0.22, 0.22, 0.66], N = 18, dtau = Ttot / N;
const dots = [];
rows.forEach((eta) => { for (let k = 0; k < N; k++) dots.push({ eta, k, d: new Dot({ point: [X0, yc, 0], color: '#38bdf8', radius: 0.07 }) }); });

const tr = new ValueTracker(0);
const fill = new ValueTracker(0);
let cols = [];
const place = () => {
  const t = tr.getValue();
  for (const p of dots) {
    const x = xAt(((t + p.k * dtau) % Ttot + Ttot) % Ttot);
    p.d.moveTo([x, yc + p.eta * yHalf(x), 0]);
  }
  if (cols.length) scene.remove(...cols);
  cols = tubesX.map((x) => {
    const y0 = yc + yHalf(x), top = y0 + Math.max(0.02, fill.getValue() * (head(x) - yHalf(x)));
    return new Line({ start: [x, y0, 0], end: [x, top, 0], color: '#38bdf8', strokeWidth: 12 });
  });
  scene.add(...cols);
};
place();
await scene.play(...walls.map((w) => new Create(w)), ...tubes.map((w) => new Create(w)));
scene.add(...dots.map((p) => p.d));
walls[0].addUpdater(() => place());
await scene.play(fill.animateTo(1, { duration: 2.5, rateFunc: linear }), tr.animateTo(2.5, { duration: 2.5, rateFunc: linear }), ...labels.slice(0, 3).map((l) => new FadeIn(l)));
await scene.play(tr.animateTo(6, { duration: 3.5, rateFunc: linear }), ...labels.slice(3).map((l) => new FadeIn(l)));
await scene.play(tr.animateTo(15, { duration: 9, rateFunc: linear }));
walls[0].clearUpdaters();
await scene.wait(1);
```

**Fig. 210** Fluid parcels in a pipe that narrows and then widens. Parcels enter at equal time intervals. In the narrow part they move faster and their spacing increases, because $\mechanical{A}_1\mechanical{v}_1=\mechanical{A}_2\mechanical{v}_2$. The water columns in the vertical tubes show the pressure: the column above the narrow part is lower, because $\mechanical{P}+\tfrac12\mechanical{\rho}\mechanical{v}^2$ is constant.

This pressure drop is called the Bernoulli effect. On a wing, the air above the wing moves faster, so the lower pressure there contributes an upward force. Bernoulli's equation relates the pressure difference to the speed difference. It does not by itself explain why the upper flow is faster; that follows from the shape and angle of the wing, which turn the flow downward. Over a chimney, the wind moves fast across the opening. This reduces the pressure there and helps to draw the smoke out.

![[Kyle Kabasares - Newtonian Mechanics - Pressure Above and Below a Wing.png|**Fig. 211** Wing section and airflow above and below it.]]
![[Kyle Kabasares - Newtonian Mechanics - Wind across a Chimney.png|**Fig. 212** Wind passing across the chimney opening.]]

## Other topics in the same lecture

The lecture also treats two topics that are not fluid mechanics. They are kept here for completeness. The theory is in [[06.02 Law of Gravitation]] and [[Acoustic Doppler shift and wave optics practice]].

### Newton's law of universal gravitation

Every pair of particles attracts with a force proportional to the product of their masses and inversely proportional to the square of their separation.

$$
\mechanical{F}=\frac{\mechanical{G}\mechanical{m}_1\mechanical{m}_2}{\mechanical{r}^{\,2}}.
$$

### Doppler effect

The observed frequency is $\signal{f}'=\signal{f}\,(\mechanical{v}\pm\mechanical{v}_o)/(\mechanical{v}\mp\mechanical{v}_s)$, where $\mechanical{v}$ is the speed of sound. Use $+\mechanical{v}_o$ and $-\mechanical{v}_s$ for observer and source motion toward each other, and $-\mechanical{v}_o$ and $+\mechanical{v}_s$ for motion away. Set the applicable speed to zero for a stationary observer or source.

A fire truck emits a $\quantity{400}{Hz}$ tone and drives at $\quantity{33.5}{m/s}$. An oncoming car drives at $\quantity{24.6}{m/s}$. With the speed of sound $\quantity{343}{m/s}$, the observed frequencies are

$$
\begin{aligned}
\signal{f}'_{\mathrm{approach}}&=400\frac{343+24.6}{343-33.5}\,\unit{Hz}\approx\quantity{475}{Hz},\\
\signal{f}'_{\mathrm{recede}}&=400\frac{343-24.6}{343+33.5}\,\unit{Hz}\approx\quantity{338}{Hz}.
\end{aligned}
$$

If the car moves away while the truck moves toward it,

$$
\signal{f}'=400\frac{343-24.6}{343-33.5}\,\unit{Hz}\approx\quantity{412}{Hz}.
$$

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*. The balloon example is titled "hot air balloon" in the source, but it uses helium as the lifting gas.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{P},\mechanical{P}_0,\mechanical{P}_1,\mechanical{P}_2$ | $\unit{Pa}$ | Pressure | The force per unit area in the fluid, at a surface, and at two sections of a pipe. |
| $\mechanical{F},\mechanical{F}_\perp,\mechanical{F}_y,\mechanical{F}_{\mathrm{top}},\mechanical{F}_{\mathrm{bottom}}$ | $\unit{N}$ | Force | The force, its normal or vertical component, and the pressure forces on the cube faces. |
| $\mechanical{F}_B$ | $\unit{N}$ | Buoyant force | The upward force equal to the weight of the displaced fluid. |
| $\mechanical{A},\mechanical{A}_1,\mechanical{A}_2$ | $\unit{m^2}$ | Area | A surface area or the cross section of a pipe or tank. |
| $\mechanical{\rho},\mechanical{\rho}_f,\mechanical{\rho}_w,\mechanical{\rho}_{\mathrm{metal}},\mechanical{\rho}_{\mathrm{air}},\mechanical{\rho}_{\mathrm{He}}$ | $\unit{kg/m^3}$ | Density | The mass per unit volume of a fluid or of a solid. |
| $\mechanical{m},\mechanical{m}_b,\mechanical{m}_c,\mechanical{m}_1,\mechanical{m}_2$ | $\unit{kg}$ | Mass | The mass of a body, the balloon envelope, the cargo, or two attracting particles. |
| $\mechanical{V},\mechanical{V}_f$ | $\unit{m^3}$ | Volume | The volume of a body and the displaced fluid volume. |
| $\mechanical{g}$ | $\unit{m/s^2}$ | Gravitational acceleration | The local acceleration of free fall. |
| $\mechanical{h}$ | $\unit{m}$ | Depth or side length | The depth below a surface, the cube side, or the draft of the ship. |
| $\mechanical{w},\mechanical{L}$ | $\unit{m}$ | Ship dimensions | The width and the length of the ship's footprint. |
| $\mechanical{r}$ | $\unit{m}$ | Radius or separation | The radius of the balloon or the distance between two particles. |
| $\mechanical{y},\mechanical{y}_1,\mechanical{y}_2$ | $\unit{m}$ | Height | The height of a point above a reference level. |
| $\mechanical{v},\mechanical{v}_1,\mechanical{v}_2$ | $\unit{m/s}$ | Flow speed | The speed of the fluid at a cross section, or the speed of sound in the Doppler section. |
| $\mechanical{v}_o,\mechanical{v}_s$ | $\unit{m/s}$ | Observer and source speed | The speeds of the observer and the source of sound. |
| $\mechanical{R}$ | $\unit{m^3/s}$ | Volume flow rate | The volume of fluid that passes a cross section per unit time. |
| $\mechanical{G}$ | $\unit{N\,m^2/kg^2}$ | Gravitational constant | The proportionality constant in Newton's law of gravitation. |
| $\signal{f},\signal{f}'$ | $\unit{Hz}$ | Frequency | The emitted and the observed frequency of sound. |

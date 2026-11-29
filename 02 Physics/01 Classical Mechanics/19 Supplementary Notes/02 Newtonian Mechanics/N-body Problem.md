---
title: "N-body problem"
tags:
  - ClassicalMechanics
---

> [!TLDR]
> The N-body problem asks for the motion of $N$ particles that attract each other with central forces. Its 10 classical conserved quantities are enough for $N=2$ but not for $N\ge3$, where the motion is in general not solvable in closed form and can be chaotic.

Two bodies, such as the Sun and one planet, move on simple conic sections. Add a third body, and the motion can become irregular: small changes in the start can lead to completely different orbits. This note states the problem, counts the conserved quantities, and explains why they are not sufficient for three or more bodies.

## Equations of motion

Look at a system of $N$ particles with a central force between each pair. The force has constant coefficients $\mechanical{\kappa}_{ij}=\mechanical{\kappa}_{ji}$ such that

$$
\mechanical{\vec{F}}_{ij} = -\mechanical{\kappa}_{ij} \frac{\mechanical{\vec{r}}_i - \mechanical{\vec{r}}_j}{\left|\mechanical{\vec{r}}_i - \mechanical{\vec{r}}_j\right|^n}, \quad j \neq i
$$

where $\mechanical{\vec{F}}_{ij}$ is the force on $i$ due to $j$ (see [[System of Particles]]). The force points along the line between the two particles. A coefficient $\mechanical{\kappa}_{ij} > 0$ gives attraction: the force on $i$ points from $i$ toward $j$. For gravity, $\mechanical{\kappa}_{ij} = \mechanical{G} \mechanical{m}_i \mechanical{m}_j$ and $n = 3$, which gives the inverse-square law $\lvert\mechanical{\vec F}_{ij}\rvert=\mechanical{G}\mechanical{m}_i\mechanical{m}_j/\mechanical{r}_{ij}^2$.

The equations of motion come from [[Newton’s 2nd Law]]. Write $\mechanical{r}_{ij}=\left|\mechanical{\vec r}_i-\mechanical{\vec r}_j\right|$ for the distance between particles $i$ and $j$. The net force on particle $i$ is the sum of the pair forces from all other particles:

$$
\mechanical{m}_i \mechanical{\ddot{\vec{r}}}_i = -\sum_{j \neq i}^{N} \mechanical{\kappa}_{ij} \frac{\mechanical{\vec{r}}_i - \mechanical{\vec{r}}_j}{\mechanical{r}_{ij}^n}, \qquad i = 1, \dots, N.
$$

This is a system of $N$ coupled second-order differential equations. Each equation contains the positions of all particles, so no equation can be solved alone. Together with a set of initial positions and velocities, this system is known as the **N-body problem**.

> [!info]
> Motivated by Newton’s [Philosophiæ Naturalis Principia Mathematica](https://en.wikipedia.org/wiki/Philosophi%C3%A6_Naturalis_Principia_Mathematica), the solution to the problem was the subject of a prize in honor of the 60th birthday of [King Oscar II of Sweden](https://en.wikipedia.org/wiki/Oscar_II) in 1889.
> Although nobody found a general solution, the prize was awarded to [Henri Poincaré](https://en.wikipedia.org/wiki/Henri_Poincar%C3%A9) for his work on the problem.
> In three dimensions, this system has $6N$ variables, $(x_i, y_i, z_i, \dot{x}_i, \dot{y}_i, \dot{z}_i)$ for each particle. The [Cauchy-Lipschitz theorem](https://en.wikipedia.org/wiki/Picard%E2%80%93Lindel%C3%B6f_theorem) shows that a unique solution exists for given initial values, at least until two or more particles collide (the force is infinite at $\mechanical{r}_{ij}=0$).

## First integrals

Certain quantities of a dynamical system stay constant along every solution. They are called **first integrals** of the motion. Each first integral confines the motion to a surface in phase space with one dimension fewer. Thus each first integral reduces the dimension of the problem by one.

For the N-body system there are 10 classical first integrals:

- 3 integrals for the center of [[Inertia and Mass|mass]]: the center of mass moves in a straight line, $\mechanical{\vec R}(t)=\mechanical{\vec R}_0+\mechanical{\vec P}t/\mechanical{M}$, so its initial position $\mechanical{\vec R}_0$ is constant
- 3 integrals for the total linear momentum $\mechanical{\vec P}$ (see [[Conservation of Linear Momentum]])
- 3 integrals for the total angular momentum $\mechanical{\vec L}$ (see [[Conservation of Angular Momentum]])
- 1 integral for the total [[Energy]]

The momentum and the center-of-mass integrals follow from the third law: the internal forces cancel in pairs. The angular momentum integral follows because the forces are central. The energy integral follows because the forces come from a potential.

These integrals reduce the problem to a dimension of $6N - 10$.

A further reduction by two dimensions is possible with the elimination of the nodes, as shown by [Jacobi](https://en.wikipedia.org/wiki/Carl_Gustav_Jacob_Jacobi).

- For $N = 1$ the particle moves freely. For $N = 2$ the problem reduces to the motion of one body in a central field (the Kepler problem). In both cases there are enough integrals of motion, and the problem can be solved analytically.
- For $N = 3$ there is still a six-dimensional system of equations after all these reductions.

Bruns (1887) proved that the system contains no further algebraic integrals of the motion other than those above, and Poincaré extended this result to analytic integrals. This means that the three-body problem cannot be solved using the method of first integrals.

> [!note]
> Karl Sundman (1912) found a convergent power series for the three-body problem when the total angular momentum is not zero. The series converges much too slowly for practical use, so it does not change the conclusion above.

## Special and chaotic solutions

"Not solvable in closed form" does not mean that every solution is irregular. Some special initial values give periodic orbits. A famous example is the figure-eight choreography that Chenciner and Montgomery proved to exist in 2000. Three equal masses chase each other along one closed figure-eight curve.

```graph
bounds: [-1.4, 0.62, 1.4, -0.62]
height: 310
width: 700
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: line, def: [[-1.3, 0], [1.3, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1}},
  {type: line, def: [[0, -0.55], [0, 0.55]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1}},
  {type: curve, def: [[0.97, 1.003, 1.03, 1.05, 1.065, 1.075, 1.08, 1.081, 1.077, 1.069, 1.056, 1.037, 1.013, 0.982, 0.944, 0.897, 0.842, 0.778, 0.706, 0.626, 0.541, 0.453, 0.366, 0.282, 0.201, 0.124, 0.049, -0.025, -0.099, -0.175, -0.255, -0.338, -0.424, -0.511, -0.598, -0.68, -0.755, -0.822, -0.88, -0.929, -0.97, -1.003, -1.03, -1.05, -1.065, -1.075, -1.08, -1.081, -1.077, -1.069, -1.056, -1.037, -1.013, -0.982, -0.944, -0.897, -0.842, -0.778, -0.706, -0.626, -0.541, -0.453, -0.366, -0.282, -0.201, -0.124, -0.049, 0.025, 0.099, 0.175, 0.255, 0.338, 0.424, 0.511, 0.598, 0.68, 0.755, 0.822, 0.88, 0.929, 0.97], [-0.243, -0.208, -0.172, -0.135, -0.099, -0.062, -0.025, 0.012, 0.049, 0.086, 0.123, 0.16, 0.196, 0.232, 0.265, 0.297, 0.323, 0.344, 0.356, 0.357, 0.345, 0.32, 0.282, 0.233, 0.176, 0.112, 0.045, -0.023, -0.09, -0.155, -0.215, -0.267, -0.309, -0.338, -0.355, -0.358, -0.349, -0.331, -0.306, -0.276, -0.243, -0.208, -0.172, -0.135, -0.099, -0.062, -0.025, 0.012, 0.049, 0.086, 0.123, 0.16, 0.196, 0.232, 0.265, 0.297, 0.323, 0.344, 0.356, 0.357, 0.345, 0.32, 0.282, 0.233, 0.176, 0.112, 0.045, -0.023, -0.09, -0.155, -0.215, -0.267, -0.309, -0.338, -0.355, -0.358, -0.349, -0.331, -0.306, -0.276, -0.243]], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2.5}},
  {type: line, def: [[0.97, -0.243], [1.156, -0.07]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: line, def: [[-0.97, 0.243], [-0.784, 0.416]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: line, def: [[0, 0], [-0.373, -0.346]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: point, def: [0.97, -0.243], att: {size: 5, fixed: true, withLabel: false, fillColor: '#f59e0b', strokeColor: '#92400e'}},
  {type: point, def: [-0.97, 0.243], att: {size: 5, fixed: true, withLabel: false, fillColor: '#f59e0b', strokeColor: '#92400e'}},
  {type: point, def: [0, 0], att: {size: 5, fixed: true, withLabel: false, fillColor: '#f59e0b', strokeColor: '#92400e'}},
  {type: text, def: [0.97, -0.32, '1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.97, 0.17, '2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0, 0.08, '3'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom'}},
  {type: text, def: [1.28, -0.03, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.04, 0.55, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 1** Figure-eight choreography of three equal masses ($\mechanical{G}=\mechanical{m}=1$), computed numerically over several periods. All three bodies move on the same closed curve (blue), one third of a period $\signal{T}\approx6.326$ apart. The dots show the bodies at $t=0$ and the red arrows their velocities. The total momentum and the total angular momentum are zero.

The figure-eight orbit is an exception. For most initial values, three bodies move on bounded orbits that never close, with close encounters at irregular times. Such motion is **chaotic**: two runs that start almost at the same point separate exponentially in time. Fig. 2 shows this. The conserved quantities are the same for both runs, but they do not fix the path. This is the practical meaning of the missing additional first integrals.

```manim
const { Dot, Text, Rectangle, ParametricFunction, DecimalNumber, ValueTracker, FadeIn, Create, linear } = manim;

// Planar three-body problem, G = m = 1. Run B differs from run A only by 1e-6 in x of body 1.
const raw = [0.116, 0.464, 0.417, -0.88, -0.534, 0.416, -0.436, 0.358, 0.514, -0.066, -0.079, -0.293];
const center = (y) => {
  for (const o of [0, 6]) {
    const mx = (y[o] + y[o + 2] + y[o + 4]) / 3, my = (y[o + 1] + y[o + 3] + y[o + 5]) / 3;
    for (let i = 0; i < 3; i++) { y[o + 2 * i] -= mx; y[o + 2 * i + 1] -= my; }
  }
  return y;
};
const rhs = (y) => {
  const d = new Array(12).fill(0);
  for (let i = 0; i < 3; i++) { d[2 * i] = y[6 + 2 * i]; d[2 * i + 1] = y[7 + 2 * i]; }
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
    if (i === j) continue;
    const dx = y[2 * i] - y[2 * j], dy = y[2 * i + 1] - y[2 * j + 1], r3 = Math.pow(dx * dx + dy * dy, 1.5);
    d[6 + 2 * i] -= dx / r3; d[7 + 2 * i] -= dy / r3;
  }
  return d;
};
const minSep = (y) => Math.min(Math.hypot(y[0] - y[2], y[1] - y[3]), Math.hypot(y[0] - y[4], y[1] - y[5]), Math.hypot(y[2] - y[4], y[3] - y[5]));
const add = (y, k, h) => y.map((v, i) => v + h * k[i]);
const T = 12, h = 0.01, N = Math.round(T / h), eta = 0.005;
// Classical RK4 with a step that shrinks during close encounters, resampled at equal times.
const solve = (y0) => {
  let y = y0.slice(), t = 0, next = h;
  const out = [0, 1, 2, 3, 4, 5].map((c) => [y[c]]);
  while (t < T - 1e-12) {
    const dt = Math.min(eta * Math.pow(minSep(y), 1.5), T - t);
    const k1 = rhs(y), k2 = rhs(add(y, k1, dt / 2)), k3 = rhs(add(y, k2, dt / 2)), k4 = rhs(add(y, k3, dt));
    const yn = y.map((v, i) => v + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
    while (next <= t + dt + 1e-12 && out[0].length <= N) {
      const u = (next - t) / dt;
      for (let c = 0; c < 6; c++) out[c].push(y[c] * (1 - u) + yn[c] * u);
      next += h;
    }
    y = yn; t += dt;
  }
  return out;
};
const yA = center(raw.slice());
const yB = yA.slice(); yB[0] += 1e-6;
const runs = [solve(yA), solve(yB)];
const at = (arr, t) => { const i = Math.min(arr.length - 2, Math.floor(t / h)); const u = t / h - i; return arr[i] * (1 - u) + arr[i + 1] * u; };

const S = 2.3, cxs = [-3.55, 3.55];
const P = (p, x, y) => [cxs[p] + S * (x - 0.22), S * (y + 0.07) - 0.45, 0];
const colors = ['#58c4dd', '#fc6255', '#ffff00'];
const tracker = new ValueTracker(0);
const intro = [], paths = [], dots = [];
['run A', 'run B: x₁ shifted by 10⁻⁶'].forEach((name, p) => {
  intro.push(new Rectangle({ width: 6.6, height: 5.6, color: '#666666', strokeWidth: 1.5 }).moveTo([cxs[p], -0.45, 0]));
  intro.push(new Text({ text: name, fontSize: 24, color: '#ffffff' }).moveTo([cxs[p], 2.75, 0]));
  for (let b = 0; b < 3; b++) {
    const xs = runs[p][2 * b], ys = runs[p][2 * b + 1];
    paths.push(new ParametricFunction({ func: (t) => P(p, at(xs, t), at(ys, t)), tRange: [0, T], numSamples: N + 1, color: colors[b], strokeWidth: 2 }));
    const d = new Dot({ point: P(p, xs[0], ys[0]), radius: 0.09, color: colors[b] });
    d.addUpdater((m) => { const t = tracker.getValue(); m.moveTo(P(p, at(xs, t), at(ys, t))); });
    dots.push(d);
  }
});
const tLabel = new Text({ text: 't =', fontSize: 26, color: '#ffffff' }).moveTo([-0.45, 3.5, 0]);
const tNum = new DecimalNumber({ value: 0, numDecimalPlaces: 1, fontSize: 30, color: '#ffffff' }).moveTo([0.45, 3.5, 0]);
tNum.addUpdater((m) => { m.setValue(tracker.getValue()); });

await scene.play(...intro.map((m) => new FadeIn(m, { duration: 0.8 })), ...dots.map((d) => new FadeIn(d, { duration: 0.8 })),
  new FadeIn(tLabel, { duration: 0.8 }), new FadeIn(tNum, { duration: 0.8 }));
await scene.play(...paths.map((c) => new Create(c, { duration: 15, rateFunc: linear })), tracker.animateTo(T, { duration: 15, rateFunc: linear }));
for (const d of dots) d.clearUpdaters();
tNum.clearUpdaters();
scene.remove(tNum);
scene.add(new DecimalNumber({ value: T, numDecimalPlaces: 1, fontSize: 30, color: '#ffffff' }).moveTo([0.45, 3.5, 0]));
await scene.wait(2);
```

**Fig. 2** Numerical solution of a planar three-body problem with $\mechanical{G}=\mechanical{m}=1$ for $0\le t\le12$. Run B starts with body 1 shifted by $10^{-6}$ in $x$. The orbits look the same until about $t\approx8$, then the difference grows to the size of the orbits within about one time unit. The close encounters at $t\approx6.4$ amplify the small difference most. The integrator uses classical Runge–Kutta (RK4) steps that become smaller during close encounters; it agrees with a high-accuracy reference to about $0.02$ over the whole interval for run A and up to $t\approx11.5$ for run B.

> [!note]
> Due to this problem, new analytical methods were developed, most notably [perturbation theory](https://en.wikipedia.org/wiki/Perturbation_theory), while the [KAM theory](https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Arnold%E2%80%93Moser_theorem) is about the stability of perturbative solutions.

> [!note]
> Instead of single trajectories, one can also follow a density $\rho(\mechanical{\vec r}, \mechanical{\vec p}, t)$ of many systems in [[Phase Space|phase space]]. [Liouville's theorem](https://en.wikipedia.org/wiki/Liouville%27s_theorem_%28Hamiltonian%29) states that this phase-space density stays constant along each trajectory (see [[12.07 Liouville's Theorem]]). The theorem governs the density; it is not itself a distribution function.

> [!note]
> Numerical methods have been developed to compute solutions step by step, such as the [Runge-Kutta methods](https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods) and [[Verlet Integration]].

> [!note]
> The **N-body problem** is still an open problem in mechanics. Although much headway has been made in the case $N = 3$, known solutions usually apply only to restricted cases, for example motion without collisions, special periodic orbits, or fixed inter-particle distances.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec F}_{ij}$ | $\unit{N}$ | Pair force | The force on particle $i$ due to particle $j$. |
| $\mechanical{\kappa}_{ij}$ | $\unit{N\,m^{\mathit{n}-1}}$ | Force coefficient | The constant strength of the pair force; $\mechanical{G}\mechanical{m}_i\mechanical{m}_j$ for gravity. |
| $\mechanical{\vec r}_i$ | $\unit{m}$ | Position | The position vector of particle $i$. |
| $\mechanical{\ddot{\vec r}}_i$ | $\unit{m\,s^{-2}}$ | Acceleration | The acceleration of particle $i$. |
| $\mechanical{r}_{ij}$ | $\unit{m}$ | Distance | The distance between particles $i$ and $j$. |
| $n$ | $1$ | Force exponent | The exponent in the denominator of the force law; $n=3$ for gravity. |
| $\mechanical{m},\mechanical{m}_i,\mechanical{m}_j$ | $\unit{kg}$ | Mass | The mass of a particle. |
| $\mechanical{M}$ | $\unit{kg}$ | Total mass | The sum of all particle masses. |
| $\mechanical{G}$ | $\unit{N\,m^2\,kg^{-2}}$ | Gravitational constant | The constant in Newton's law of gravitation. |
| $x_i,y_i,z_i$ | $\unit{m}$ | Coordinates | The Cartesian coordinates of particle $i$. |
| $\dot x_i,\dot y_i,\dot z_i$ | $\unit{m\,s^{-1}}$ | Velocity components | The Cartesian velocity components of particle $i$. |
| $\mechanical{\vec R},\mechanical{\vec R}_0$ | $\unit{m}$ | Center of mass | The position of the center of mass and its initial value. |
| $\mechanical{\vec P}$ | $\unit{kg\,m\,s^{-1}}$ | Total momentum | The sum of the momenta of all particles. |
| $\mechanical{\vec L}$ | $\unit{kg\,m^2\,s^{-1}}$ | Total angular momentum | The sum of the angular momenta of all particles. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | The momentum coordinate in phase space. |
| $\rho$ | — | Phase-space density | The density of systems in phase space; its unit depends on the normalization. |
| $\signal{T}$ | $\unit{s}$ | Period | The period of the figure-eight orbit (in units with $\mechanical{G}=\mechanical{m}=1$). |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

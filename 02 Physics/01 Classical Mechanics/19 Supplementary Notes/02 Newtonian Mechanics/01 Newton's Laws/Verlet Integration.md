---
title: "Verlet integration"
tags:
  - ClassicalMechanics
---

> [!TLDR]
> For a constant force, $\mechanical{x}(t)=\mechanical{x}_0+\mechanical{v}_0t+\tfrac12\mechanical{a}t^2$ is exact. The Verlet algorithm extends this step to a general force with a time step $\Delta t$, and its energy error stays bounded, while the energy of the explicit Euler method drifts.

## Exact motion under a constant force

We can imagine a scenario of a constant applied force, $\mechanical{F}_x$, for a particle free to move in one dimension.

> [!note]
> We aim to arrive at a formula for the motion of a particle as a function of time.

We rearrange [[Newton’s 2nd Law]]

$$
\mechanical{F}_x=\mechanical{m}\mechanical{a}_x=\mechanical{m}\frac{d\mechanical{v}_x}{dt}
$$

to get the acceleration in terms of the applied force:

$$
\frac{d\mechanical{v}_x}{dt}=\frac{\mechanical{F}_x}{\mechanical{m}}.
$$

We now integrate both sides with respect to time from $0$ to $t$. The force is constant, so the right side is easy to integrate:

$$
\int_0^t\frac{d\mechanical{v}_x}{dt'}\,dt'=\int_0^t\frac{\mechanical{F}_x}{\mechanical{m}}\,dt'
\quad\Longrightarrow\quad
\mechanical{v}_x(t)-\mechanical{v}_x(0)=\frac{\mechanical{F}_x}{\mechanical{m}}\,t.
$$

The velocity is the rate of change of the position $\mechanical{x}$. Another integration from $0$ to $t$ gives

$$
\mechanical{x}(t)-\mechanical{x}(0)=\int_0^t\left(\mechanical{v}_x(0)+\frac{\mechanical{F}_x}{\mechanical{m}}t'\right)dt'
\quad\Longrightarrow\quad
\mechanical{x}(t)=\mechanical{x}(0)+\mechanical{v}_x(0)\,t+\frac{\mechanical{F}_x}{2\mechanical{m}}t^2.
$$

With $\mechanical{F}_x=\mechanical{m}\mechanical{a}_x$ we can write this as

$$
\mechanical{x}(t)=\mechanical{x}(0)+\dot{\mechanical{x}}(0)\,t+\frac{1}{2}\ddot{\mechanical{x}}\,t^2.
$$

This result is the exact solution for a constant force.

## The Verlet algorithm

Most forces are not constant: a spring force, for example, depends on the position. Then we cannot integrate in closed form, and we use a computer to advance the motion in small time steps $\Delta t$. The idea of the [Verlet integration algorithm](https://en.wikipedia.org/wiki/Verlet_integration) is to use the constant-force formula over one short step, with the acceleration $\mechanical{a}(\mechanical{x}_n)=\mechanical{F}(\mechanical{x}_n)/\mechanical{m}$ at the current position. Here $\mechanical{x}_n$ is the position at the time $t_n=n\,\Delta t$.

**Position Verlet.** Write the Taylor expansions of $\mechanical{x}(t+\Delta t)$ and $\mechanical{x}(t-\Delta t)$:

$$
\mechanical{x}(t\pm\Delta t)=\mechanical{x}\pm\mechanical{v}\,\Delta t+\tfrac12\mechanical{a}\,\Delta t^2\pm\tfrac16\dddot{\mechanical{x}}\,\Delta t^3+O(\Delta t^4).
$$

When we add the two expansions, the odd-order terms cancel:

$$
\mechanical{x}_{n+1}=2\mechanical{x}_n-\mechanical{x}_{n-1}+\mechanical{a}(\mechanical{x}_n)\,\Delta t^2+O(\Delta t^4).
$$

The step needs only positions and forces. For a constant force, this step reproduces the result above exactly.

**Velocity Verlet.** An equivalent form keeps the velocity explicitly:

$$
\begin{aligned}
\mechanical{x}_{n+1}&=\mechanical{x}_n+\mechanical{v}_n\,\Delta t+\tfrac12\mechanical{a}(\mechanical{x}_n)\,\Delta t^2,\\
\mechanical{v}_{n+1}&=\mechanical{v}_n+\tfrac12\bigl[\mechanical{a}(\mechanical{x}_n)+\mechanical{a}(\mechanical{x}_{n+1})\bigr]\Delta t.
\end{aligned}
$$

The position step is the constant-force formula. The velocity step uses the mean of the old and the new acceleration.

**Comparison with the Euler method.** The explicit Euler method uses $\mechanical{x}_{n+1}=\mechanical{x}_n+\mechanical{v}_n\Delta t$ and $\mechanical{v}_{n+1}=\mechanical{v}_n+\mechanical{a}(\mechanical{x}_n)\Delta t$. It looks simpler, but its error per step is larger, and it is not time-reversible. For an oscillator, each Euler step multiplies the energy by $1+(\signal{\omega}\Delta t)^2$, so the energy grows without limit. The Verlet method is time-reversible and symplectic: it keeps phase-space area, like the exact motion. Its energy error stays small and bounded for a very long time.

## Example: harmonic oscillator

Use $\mechanical{a}=-\signal{\omega}^2\mechanical{x}$ with $\signal{\omega}=1$, $\mechanical{x}_0=1$, $\mechanical{v}_0=0$, and the large step $\Delta t=0.3$. The exact solution is $\mechanical{x}=\cos t$. For this linear problem, both methods have closed forms at the step times:

- Euler: $\mechanical{x}_n=(1+\Delta t^2)^{n/2}\cos(n\arctan\Delta t)$. The amplitude grows by a factor of $1.044$ per step.
- Velocity Verlet: $\mechanical{x}_n=\cos(n\theta)$ with $\cos\theta=1-\Delta t^2/2$. The amplitude stays exactly $1$. Only the frequency is a little too high, $\theta/\Delta t=1.0038$.

```graph
bounds: [-1.6, 3.4, 31.5, -3.4]
height: 380
width: 720
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:cos(x), 0, 30], att: {strokeColor: '#222222', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:exp(0.14363*x)*cos(0.971523*x), 0, 9.8], att: {strokeColor: '#c0392b', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:cos(1.003788*x), 0, 30], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: text, def: [10.5, 2.95, 'explicit Euler'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#c0392b'}},
  {type: text, def: [18.5, 2.95, 'velocity Verlet'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [25.5, 2.95, 'exact cos t'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#222222'}},
  {type: text, def: [31.3, -0.35, 't'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.5, 3.2, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Harmonic oscillator with $\Delta t=0.3$. The curves pass through the step values $\mechanical{x}_n$ of each method. The explicit Euler solution (red) grows and leaves the plot after about $t=9$. The velocity Verlet solution (blue) keeps the amplitude $1$ and only slowly gets ahead of the exact solution $\cos t$ (dashed).

```graph
bounds: [-1.6, 4.3, 31.5, -0.6]
height: 340
width: 720
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:0.124755*x, 0, 30], att: {strokeColor: '#c0392b', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:log10(1-0.0225*sin(1.003788*x)**2), 0, 30], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: text, def: [17, 2.6, 'explicit Euler: E grows by 9 % per step'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false, strokeColor: '#c0392b'}},
  {type: text, def: [16, 0.3, 'velocity Verlet: error below 2.3 %'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [31.3, -0.3, 't'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.5, 4.12, 'log₁₀(E/E₀)'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 2** Energy of the two numerical solutions of Fig. 1 on a logarithmic scale, $\log_{10}(\energy{E}_n/\energy{E}_0)$ with $\energy{E}=\tfrac12\mechanical{m}\mechanical{v}^2+\tfrac12\mechanical{m}\signal{\omega}^2\mechanical{x}^2$. The Euler energy grows exponentially, by a factor of more than $5000$ at $t=30$. The Verlet energy oscillates by at most $\Delta t^2/4=2.25\,\%$ and does not drift.

```manim
const { Axes, Circle, Dot, Line, Square, Text, FadeIn, Create, VGroup } = manim;

const dt = 0.3, nSteps = 25;
const mk = (cx) => new Axes({ xRange: [-3.2, 3.2, 1], yRange: [-3.2, 3.2, 1], xLength: 4.6, yLength: 4.6, tips: false }).shift([cx, 0.35, 0]);
const axE = mk(-3.4), axV = mk(3.4);
const ref = (ax) => new Circle({ radius: ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], color: '#777777', strokeWidth: 2 }).moveTo(ax.c2p(0, 0));
const tE = new Text({ text: 'explicit Euler', fontSize: 26, color: '#ff6b6b' }).moveTo([-3.4, 3.2, 0]);
const tV = new Text({ text: 'velocity Verlet', fontSize: 26, color: '#5b8def' }).moveTo([3.4, 3.2, 0]);
const lab = (ax) => new VGroup(
  new Text({ text: 'x', fontSize: 22, color: '#ffffff' }).moveTo(ax.c2p(3.0, -0.4)),
  new Text({ text: 'v', fontSize: 22, color: '#ffffff' }).moveTo(ax.c2p(0.35, 3.0))
);
await scene.play(new Create(axE), new Create(axV), new FadeIn(tE), new FadeIn(tV));
await scene.play(new Create(ref(axE)), new Create(ref(axV)), new FadeIn(lab(axE)), new FadeIn(lab(axV)));

// Mass on a spring below each panel: block position follows x.
const yb = -2.65, sc = 0.45;
const wallE = new Line({ start: [-6.3, yb - 0.3, 0], end: [-6.3, yb + 0.3, 0], color: '#ffffff' });
const wallV = new Line({ start: [0.5, yb - 0.3, 0], end: [0.5, yb + 0.3, 0], color: '#ffffff' });
const blockE = new Square({ sideLength: 0.35, color: '#ff6b6b', fillOpacity: 0.8 });
const blockV = new Square({ sideLength: 0.35, color: '#5b8def', fillOpacity: 0.8 });
const springE = new Line({ start: [-6.3, yb, 0], end: [-3.4, yb, 0], color: '#aaaaaa' });
const springV = new Line({ start: [0.5, yb, 0], end: [3.4, yb, 0], color: '#aaaaaa' });
const place = (block, spring, wallX, cx, x) => {
  const bx = cx + sc * x;
  block.moveTo([bx, yb, 0]);
  spring.become(new Line({ start: [wallX, yb, 0], end: [bx - 0.175, yb, 0], color: '#aaaaaa' }));
};

let xe = 1, ve = 0, xv = 1, vv = 0;
const dE = new Dot({ point: axE.c2p(xe, ve), radius: 0.08, color: '#ff6b6b' });
const dV = new Dot({ point: axV.c2p(xv, vv), radius: 0.08, color: '#5b8def' });
place(blockE, springE, -6.3, -3.4, xe);
place(blockV, springV, 0.5, 3.4, xv);
await scene.play(new FadeIn(dE), new FadeIn(dV), new FadeIn(wallE), new FadeIn(wallV), new FadeIn(blockE), new FadeIn(blockV), new FadeIn(springE), new FadeIn(springV));

for (let n = 0; n < nSteps; n++) {
  const xe1 = xe + dt * ve, ve1 = ve - dt * xe;
  const a0 = -xv, xv1 = xv + dt * vv + 0.5 * a0 * dt * dt, vv1 = vv + 0.5 * (a0 - xv1) * dt;
  const sE = new Line({ start: axE.c2p(xe, ve), end: axE.c2p(xe1, ve1), color: '#ff6b6b', strokeWidth: 3 });
  const sV = new Line({ start: axV.c2p(xv, vv), end: axV.c2p(xv1, vv1), color: '#5b8def', strokeWidth: 3 });
  await scene.play(new Create(sE, { duration: 0.3 }), new Create(sV, { duration: 0.3 }));
  xe = xe1; ve = ve1; xv = xv1; vv = vv1;
  dE.moveTo(axE.c2p(xe, ve));
  dV.moveTo(axV.c2p(xv, vv));
  place(blockE, springE, -6.3, -3.4, xe);
  place(blockV, springV, 0.5, 3.4, xv);
}
await scene.wait(2);
```

**Fig. 3** The first $25$ steps ($\Delta t=0.3$) of a mass on a spring, in the phase plane $(\mechanical{x},\mechanical{v})$ and as a moving block. The gray circle is the exact orbit. The Euler points spiral outward, because each step adds energy. The Verlet points stay on a closed curve near the circle.

Under Newton’s formalism, we get — in principle — full predictability: by knowing the parameters of our system, we can predict exactly what will happen under a known applied force.

> [!note]
> Some equations of motion may have more than one solution: it is the choice of the **initial conditions** which provide the specific solution.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{F}_x,\mechanical{F}$ | $\unit{N}$ | Force | The force on the particle along $x$. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The mass of the particle. |
| $\mechanical{x},\mechanical{x}_n$ | $\unit{m}$ | Position | The position of the particle and its value at the step time $t_n$. |
| $\mechanical{v}_x,\mechanical{v},\mechanical{v}_n$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of the particle and its value at the step time $t_n$. |
| $\mechanical{a}_x,\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Acceleration | The acceleration, $\mechanical{F}/\mechanical{m}$. |
| $t,t_n,\Delta t$ | $\unit{s}$ | Time and time step | The time, the time of step $n$, and the step size. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | The angular frequency of the harmonic oscillator. |
| $\energy{E}$ | $\unit{J}$ | Energy | The total mechanical energy of the oscillator. |

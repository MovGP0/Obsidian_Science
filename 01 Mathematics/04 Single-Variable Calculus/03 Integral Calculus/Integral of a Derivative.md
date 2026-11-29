---
title: "Integral of a derivative"
---

> [!TLDR]
> The integral of a derivative $F'$ from $a$ to $b$ is the net change $F(b)-F(a)$, because the small changes of $F$ add up and the intermediate values cancel. Integration by parts follows from this rule and the product rule.

This note gives the intuition behind the second part of [[08.03 The fundamental theorem]]. The full statement and its proof are in that note. The application to products is treated in detail in [[08.05 Integration by parts]].

## Adding up small changes

Let $F$ be a function on $[a,b]$ whose derivative $F'$ is continuous. The derivative $F'(t)$ is the rate of change of $F$. We want to add up all changes of $F$ between $t=a$ and $t=b$:

$$
\int_a^b F'(t)\,dt.
$$

Divide $[a,b]$ into $N$ equal steps of width $\Delta t=(b-a)/N$, with points $t_i=a+i\,\Delta t$ for $i=0,1,\dots,N$. The change of $F$ over step $i$ is $F(t_i)-F(t_{i-1})$. If we add all these changes, the intermediate values cancel in pairs:

$$
\bigl(F(t_1)-F(t_0)\bigr)+\bigl(F(t_2)-F(t_1)\bigr)+\dots+\bigl(F(t_N)-F(t_{N-1})\bigr)=F(t_N)-F(t_0)=F(b)-F(a).
$$

A sum of this type is called a **telescoping sum**. This equation is exact for every $N$. It does not use an integral yet.

## Why the sum becomes the integral

By the mean value theorem, each step contains a point $\xi_i\in(t_{i-1},t_i)$ with

$$
F(t_i)-F(t_{i-1})=F'(\xi_i)\,\Delta t.
$$

Thus the telescoping sum is also a Riemann sum of $F'$:

$$
F(b)-F(a)=\sum_{i=1}^{N}F'(\xi_i)\,\Delta t.
$$

The left side does not depend on $N$. When $N\to\infty$, the right side tends to $\int_a^b F'(t)\,dt$ because $F'$ is continuous. Therefore

$$
\int_a^b F'(t)\,dt=F(b)-F(a).
$$

> [!note]
> The integral of a derivative is the difference of the function values at the endpoints of the interval. Only the net change counts: an increase and a later decrease of the same size cancel.

**Example.** For $F(t)=t^2$ on $[1,3]$, $F'(t)=2t$ and

$$
\int_1^3 2t\,dt=F(3)-F(1)=9-1=8.
$$

The step points do not have to be integers, and $b-a$ does not have to be a whole number of unit steps. Only the limit $\Delta t\to0$ is important.

```manim
const { Axes, Line, DashedLine, Text, Create, FadeIn, FadeOut, Shift } = manim;

// F(t) = 1 + 0.5 t + 0.7 sin(1.6 t) on [0, 4]; the rises F(t_i) - F(t_{i-1}) move to one column.
const F = (t) => 1 + 0.5 * t + 0.7 * Math.sin(1.6 * t);
const n = 4;
const axes = new Axes({ xRange: [0, 5.2, 1], yRange: [0, 3.6, 1], xLength: 9, yLength: 5,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([-0.6, -0.4, 0]);
const graph = axes.plot(F, { xRange: [0, n], numSamples: 200, color: '#58c4dd', strokeWidth: 4 });
const lab = new Text({ text: 'F(t)', fontSize: 26, color: '#58c4dd' }).moveTo(axes.c2p(1.3, 3.0));
const tLab = new Text({ text: 't', fontSize: 26 }).moveTo(axes.c2p(5.2, 0)).shift([0.3, 0, 0]);
const base = new DashedLine({ start: axes.c2p(0, F(0)), end: axes.c2p(5.0, F(0)), color: '#aaaaaa', strokeWidth: 2 });
const top = new DashedLine({ start: axes.c2p(n, F(n)), end: axes.c2p(5.0, F(n)), color: '#aaaaaa', strokeWidth: 2 });
const total = new Text({ text: 'F(4) − F(0)', fontSize: 24, color: '#ffff00' }).moveTo(axes.c2p(4.75, 3.45));
scene.add(axes, tLab);
await scene.play(new Create(graph, { duration: 1.5 }), new FadeIn(lab));
await scene.play(new FadeIn(base), new FadeIn(top), new FadeIn(total));

let info = null;
for (const N of [4, 8, 16]) {
  const dt = n / N;
  const rises = [], steps = [];
  for (let i = 1; i <= N; i++) {
    const t0 = (i - 1) * dt, t1 = i * dt, up = F(t1) >= F(t0);
    const color = up ? '#83c167' : '#fc6255';
    steps.push(new Line({ start: axes.c2p(t0, F(t0)), end: axes.c2p(t1, F(t0)), color: '#888888', strokeWidth: 2 }));
    rises.push(new Line({ start: axes.c2p(t1, F(t0)), end: axes.c2p(t1, F(t1)), color: color, strokeWidth: 5 }));
  }
  if (info) scene.remove(info);
  info = new Text({ text: 'N = ' + N + ' steps,  Δt = ' + dt.toFixed(2), fontSize: 24 }).moveTo([-2.2, 3.3, 0]);
  scene.add(info);
  await scene.play(...steps.map((s) => new Create(s, { duration: 0.8 })), ...rises.map((r) => new Create(r, { duration: 0.8 })));
  // Move every rise to the column at t = 4.3 ... 4.9 without changing its height.
  await scene.play(...rises.map((r, i) => new Shift(r, { direction: [axes.c2p(4.3 + 0.6 * i / N, 0)[0] - axes.c2p((i + 1) * dt, 0)[0], 0, 0], duration: 1.6 })));
  await scene.wait(0.8);
  if (N !== 16) await scene.play(...steps.map((s) => new FadeOut(s, { duration: 0.6 })), ...rises.map((r) => new FadeOut(r, { duration: 0.6 })));
}
await scene.wait(1.5);
```

**Fig. 1** The rises $F(t_i)-F(t_{i-1})$ of $F$ (green for an increase, red for a decrease) move to one column. For every step width $\Delta t$, they stack from $F(0)$ to $F(4)$, so their sum is always $F(4)-F(0)$.

## Notation in textbooks

Textbooks write the difference of a function at two endpoints in one of two ways. The upper limit is a superscript and the lower limit is a subscript:

$$
\Bigl[F(t)\Bigr]_a^b=F(t)\Big|_a^b=F(b)-F(a).
$$

## Application: integration by parts

Let $F$ be the product of two functions $f$ and $g$ with continuous derivatives:

$$
F(t)=f(t)\,g(t).
$$

The product rule gives its derivative:

$$
F'(t)=f'(t)\,g(t)+f(t)\,g'(t).
$$

Apply the rule of this note to $F'$:

$$
\int_a^b\bigl(f'(t)\,g(t)+f(t)\,g'(t)\bigr)\,dt=f(t)\,g(t)\Big|_a^b.
$$

Move one of the two integrals to the right side. This gives the formula for integration by parts:

$$
\int_a^b f'(t)\,g(t)\,dt=f(t)\,g(t)\Big|_a^b-\int_a^b f(t)\,g'(t)\,dt.
$$

Thus we can move the derivative from one factor to the other factor. The cost is a change of sign and the boundary term $fg\big|_a^b$.

**Example.** With $f(t)=t$ and $g(t)=e^t$ on $[0,1]$, we have $f'(t)=1$ and $g'(t)=e^t$. Read the formula from right to left:

$$
\int_0^1 t\,e^t\,dt=t\,e^t\Big|_0^1-\int_0^1 e^t\,dt=e-(e-1)=1.
$$

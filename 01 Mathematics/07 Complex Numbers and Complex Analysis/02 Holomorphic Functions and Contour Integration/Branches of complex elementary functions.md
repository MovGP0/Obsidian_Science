---
title: "Branches of complex elementary functions"
---

> [!TLDR]
> The complex logarithm, complex powers, and inverse trigonometric functions have many values at each point. A branch cut and an argument interval select one continuous, analytic value.

## Why branches are necessary

The real logarithm has one value. The complex logarithm has infinitely many values, because $e^w$ repeats when $w$ increases by $2\pi i$. A function must give one value, so we must select one of them in a continuous way. This selection is a **branch**. The price is a **branch cut**: a curve that the function cannot cross continuously.

This note first studies the exponential, then the logarithm and its branches, then powers and inverse functions. Exercises on harmonic functions and the Cauchy–Riemann equations from the same lectures are at the end.

## The exponential function

For $z=x+iy$, the complex exponential is

$$
e^z=e^{x+iy}=e^xe^{iy}=e^x(\cos y+i\sin y).
$$

It satisfies the usual exponential identities:

$$
e^{z_1}e^{z_2}=e^{z_1+z_2},\qquad
\frac{e^{z_1}}{e^{z_2}}=e^{z_1-z_2},\qquad
\frac{1}{e^z}=e^{-z}.
$$

To compute its complex derivative, write $u=e^x\cos y$ and $v=e^x\sin y$. Their partial derivatives are

$$
\begin{aligned}
u_x&=e^x\cos y, & v_x&=e^x\sin y,\\
u_y&=-e^x\sin y, & v_y&=e^x\cos y.
\end{aligned}
$$

They are continuous and satisfy the Cauchy–Riemann equations $u_x=v_y$, $u_y=-v_x$ everywhere. Therefore $e^z$ is entire and

$$
\frac{d}{dz}e^z=u_x+iv_x=e^x\cos y+ie^x\sin y=e^xe^{iy}=e^z.
$$

**Geometry of the map.** The real part $x$ sets the modulus $e^x$ and the imaginary part $y$ sets the angle. Thus a vertical line $x=c_1$ goes to a circle of radius $e^{c_1}$, and a horizontal line $y=c_2$ goes to a ray at angle $c_2$ (modulo $2\pi$).

![[Kyle Kabasares - Complex Variables - Exponential maps lines to circles and rays.png|**Fig. 57** The exponential maps a vertical line $x=c_1$ to a circle of radius $e^{c_1}$ and a horizontal line $y=c_2$ to a ray at angle $c_2$ with its endpoint excluded.]]

**Other properties of $e^z$.**

1. The exponential never vanishes: the modulus of $e^z=e^x(\cos y+i\sin y)$ is $e^x>0$.
2. The exponential is periodic: $e^{z+c}=e^z$ for $c=2\pi i$, because $\cos y$ and $\sin y$ have period $2\pi$.
3. The equation $e^z=-1$ has the solution $x=0$, $y=\pi$. By periodicity, all solutions are $z=i(\pi+2\pi n)$, $n\in\mathbb Z$.

Property 2 is the source of all branch problems: $e^z$ is not one-to-one, so its inverse has many values.

## The logarithm

### All values

A value $w=\log z$ is any solution of $e^w=z$. Write $z=re^{i\theta}$ with $r>0$ and $w=u+iv$. The equation $e^ue^{iv}=re^{i\theta}$ requires equal moduli and angles that differ by a multiple of $2\pi$:

$$
e^u=r,\qquad u=\ln r,\qquad v=\theta+2\pi n,\quad n\in\mathbb Z.
$$

Each integer $n$ gives a value, so the logarithm is multivalued:

$$
\log z=\ln|z|+i\arg z=\ln|z|+i(\theta+2\pi n).
$$

The **principal value** uses $\theta=\operatorname{Arg}z\in(-\pi,\pi]$. Then $\operatorname{Log}z=\ln r+i\operatorname{Arg}z$, and all values of $\log z$ are $\operatorname{Log}z+2\pi ni$. There is no logarithm of $0$, because $e^w\ne0$.

### Examples

**Example 1.** Let $z=-1-i\sqrt3$. Its modulus is $\sqrt{1^2+(\sqrt3)^2}=2$. The point is in the third quadrant. Its acute angle with the negative real axis is $\arctan(\sqrt3/1)=\pi/3$, so the principal argument is $-\pi+\pi/3=-2\pi/3$. Thus

$$
\log z=\ln 2+i(-2\pi/3+2\pi n),\qquad n\in\mathbb Z,
\qquad
\operatorname{Log}z=\ln2-\frac{2\pi i}{3}.
$$

![[Kyle Kabasares - Complex Variables - Argument triangle in the third quadrant.png|**Fig. 58** The horizontal leg has length $1$ and the downward vertical leg has length $\sqrt3$. The angle marked at the origin is measured from the negative real axis.]]

**Example 2.** For a negative real input,

$$
\log(-2)=\ln 2+i(\pi+2\pi n),\qquad n\in\mathbb Z.
$$

### Does $\log$ undo $\exp$, and $\exp$ undo $\log$?

Is $z$ the only value of $\log(e^z)$? No. For $z=x+iy$, the numbers $x+iy$, $x+i(y+2\pi)$, and in general $x+i(y+2\pi n)$ have the same exponential. Since $|e^z|=e^x$ and $\arg(e^z)$ consists of the angles $y+2\pi n$,

$$
\log(e^z)=\ln|e^z|+i\arg(e^z)
=x+i(y+2\pi n)=z+2\pi ni,\qquad n\in\mathbb Z.
$$

Does $e^{\log z}$ have the single value $z$? Yes, for $z\ne0$. Cosine and sine have period $2\pi$, so the result does not depend on the choice $\arg z=\operatorname{Arg}z+2\pi n$:

$$
e^{\log z}
=e^{\ln|z|}e^{i\arg z}
=|z|e^{i\operatorname{Arg}z}
=z.
$$

## Branches, branch cuts, and branch points

### Definitions

A **branch** of a multivalued function $f$ is a single-valued analytic function $F$ on a domain $D$, such that $F(z)$ is one of the values of $f(z)$ at every point of $D$.

A **branch cut** is a line or curve that we remove from the plane to define a branch. A **branch point** is a point that every branch cut must touch. The operational test is this: follow the values of $f$ continuously along a small closed loop around the point. If the value at the end differs from the value at the start, the point is a branch point.

- For $\log z$, one turn around $0$ adds $2\pi$ to the angle, so the value changes by $2\pi i$.
- For $z^{1/2}=\sqrt r\,e^{i\theta/2}$, one turn adds $\pi$ to $\theta/2$, so the value changes sign.

So no continuous branch can exist on any loop around $0$. A cut from $0$ to $\infty$ blocks every such loop. Thus $0$ is a branch point of both functions, and every cut must start there.

### The principal branch

For the logarithm, $\log z=\ln|z|+i\arg z$ and $\operatorname{Log}z=\ln|z|+i\operatorname{Arg}z$. The principal branch removes the nonpositive real axis. On the domain $\mathbb C\setminus(-\infty,0]$, $\operatorname{Log}$ is single-valued and analytic.

![[Kyle Kabasares - Complex Variables - Principal logarithm branch cut.png|**Fig. 59** The principal logarithm uses a cut along the nonpositive real axis. The limiting arguments above and below the negative real axis are $\pi$ and $-\pi$, respectively.]]

The imaginary part of $\operatorname{Log}z$ is $\operatorname{Arg}z$. Its graph over the plane shows the jump at the cut. If you stack the shifted values $\operatorname{Arg}z+2\pi$ on top, the two sheets join into one continuous spiral surface, the graph of $\operatorname{Im}\log z$ over all values.

```graph3d
bounds: [-5.2, 4.8, 5.2, -4.8]
bounds3d: [[-2.2, 2.2], [-2.2, 2.2], [-1.3, 3.3]]
height: 520
width: 580
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.3, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):v/PI', [0.05, 2], [-3.1416, 3.1416]], att: {strokeColor: '#2455e6', strokeWidth: 1, stepsU: 6, stepsV: 36, fixed: true}},
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):v/PI+2', [0.05, 2], [-3.1416, 3.1416]], att: {strokeColor: '#e67e22', strokeWidth: 1, strokeOpacity: 0.55, stepsU: 6, stepsV: 36, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [-2.2, 0, 0]], att: {strokeColor: '#c0392b', strokeWidth: 4, fixed: true}},
  {type: line3d, def: [[-2, 0, -1], [-2, 0, 1]], att: {strokeColor: '#c0392b', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line3d, def: [[0, 0, -1.3], [0, 0, 3.3]], att: {strokeColor: '#555555', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [2.2, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 2.2, 0]], att: {strokeColor: '#555555', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.35, 0, 0], 'x'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 2.35, 0], 'y'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0.1, 0, 3.35], 'v'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[-2.1, 0, 1.08], 'v = π'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[-2.1, 0, -1.08], 'v = −π'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[-1.2, 0, -0.3], 'cut'], att: {fontSize: 14, fixed: true, anchorX: 'left', color: '#c0392b'}}
]
```

**Fig. 59a** Graph of $v=\operatorname{Arg}(x+iy)$ over the disk $|z|\le2$ (blue) and of the next sheet $v=\operatorname{Arg}(x+iy)+2\pi$ (orange). The blue sheet jumps by $2\pi$ across the negative real axis, the principal cut (red). Together the sheets form part of the helicoid of $\operatorname{Im}\log z$. The vertical axis is marked in multiples of $\pi$.

The animation shows the same jump in the $w$-plane. A point goes once counterclockwise around the unit circle, starting at $z=1$. If we follow $\log z$ continuously (yellow), the value moves up the imaginary axis from $0$ to $2\pi i$. It ends at $\operatorname{Log}1+2\pi i$, not at the start. The principal branch (red) cannot do this: when the path crosses the negative real axis, it jumps from $\pi i$ to $-\pi i$.

```manim
const { Axes, Dot, Line, DashedLine, MathTex, ValueTracker, Create, FadeIn, linear } = manim;

const zAx = new Axes({ xRange: [-1.5, 1.5, 1], yRange: [-1.5, 1.5, 1], xLength: 4, yLength: 4, tips: false }).shift([-3.2, -0.3, 0]);
const wAx = new Axes({ xRange: [-1, 1, 1], yRange: [-3.5, 7, 1], xLength: 2, yLength: 6.6, tips: false }).shift([2.6, -0.3, 0]);
const circ = [];
for (let k = 0; k < 64; k++) {
  const a = 2 * Math.PI * k / 64, b = 2 * Math.PI * (k + 1) / 64;
  circ.push(new Line({ start: zAx.c2p(Math.cos(a), Math.sin(a)), end: zAx.c2p(Math.cos(b), Math.sin(b)), color: '#888888', strokeWidth: 2 }));
}
const zTitle = new MathTex({ latex: String.raw`z\text{-plane}`, fontSize: 36 });
const wTitle = new MathTex({ latex: String.raw`w=\log z`, fontSize: 36 });
await zTitle.waitForRender();
await wTitle.waitForRender();
zTitle.moveTo([-3.2, 2.4, 0]);
wTitle.moveTo([2.6, 3.55, 0]);
await scene.play(new Create(zAx), new Create(wAx), new FadeIn(zTitle), new FadeIn(wTitle));
scene.add(...circ);

const marks = [[Math.PI, String.raw`\pi i`], [2 * Math.PI, String.raw`2\pi i`], [-Math.PI, String.raw`-\pi i`]];
for (const [y, s] of marks) {
  const m = new MathTex({ latex: s, fontSize: 28 });
  await m.waitForRender();
  m.moveTo(wAx.c2p(-1.25, y));
  const tick = new DashedLine({ start: wAx.c2p(-0.6, y), end: wAx.c2p(0.6, y), color: '#666666' });
  scene.add(m, tick);
}

const t = new ValueTracker(0.001);
const zDot = new Dot({ point: zAx.c2p(1, 0), color: '#f2c94c' });
const wDot = new Dot({ point: wAx.c2p(0, 0), color: '#f2c94c' });
const trail = new Line({ start: wAx.c2p(0, 0), end: wAx.c2p(0, 0.001), color: '#f2c94c', strokeWidth: 6 });
zDot.addUpdater((m) => { m.moveTo(zAx.c2p(Math.cos(t.getValue()), Math.sin(t.getValue()))); });
wDot.addUpdater((m) => { m.moveTo(wAx.c2p(0, t.getValue())); });
trail.addUpdater((m) => { m.become(new Line({ start: wAx.c2p(0, 0), end: wAx.c2p(0, t.getValue()), color: '#f2c94c', strokeWidth: 6 })); });
scene.add(trail, zDot, wDot);
await scene.play(t.animateTo(2 * Math.PI, { duration: 6, rateFunc: linear }));
zDot.clearUpdaters(); wDot.clearUpdaters(); trail.clearUpdaters();
const endLabel = new MathTex({ latex: String.raw`\operatorname{Log}1+2\pi i`, fontSize: 30, color: '#f2c94c' });
await endLabel.waitForRender();
endLabel.moveTo(wAx.c2p(1.9, 2 * Math.PI));
await scene.play(new FadeIn(endLabel));
await scene.wait(1);

const cut = new Line({ start: zAx.c2p(0, 0), end: zAx.c2p(-1.5, 0), color: '#e74c3c', strokeWidth: 7 });
const cutLabel = new MathTex({ latex: String.raw`\text{cut}`, fontSize: 28, color: '#e74c3c' });
await cutLabel.waitForRender();
cutLabel.moveTo(zAx.c2p(-1.3, 0.3));
await scene.play(new Create(cut), new FadeIn(cutLabel));

const s = new ValueTracker(0.001);
const pz = new Dot({ point: zAx.c2p(1, 0), color: '#e74c3c' });
const pw = new Dot({ point: wAx.c2p(0, 0), color: '#e74c3c' });
const princ = (a) => (a <= Math.PI ? a : a - 2 * Math.PI);
const upper = new Line({ start: wAx.c2p(0, 0), end: wAx.c2p(0, 0.001), color: '#e74c3c', strokeWidth: 6 });
const lower = new Line({ start: wAx.c2p(0, -Math.PI), end: wAx.c2p(0, -Math.PI + 0.001), color: '#e74c3c', strokeWidth: 6 });
pz.addUpdater((m) => { m.moveTo(zAx.c2p(Math.cos(s.getValue()), Math.sin(s.getValue()))); });
pw.addUpdater((m) => { m.moveTo(wAx.c2p(0, princ(s.getValue()))); });
upper.addUpdater((m) => { m.become(new Line({ start: wAx.c2p(0, 0), end: wAx.c2p(0, Math.min(s.getValue(), Math.PI)), color: '#e74c3c', strokeWidth: 6 })); });
lower.addUpdater((m) => { const e = s.getValue() > Math.PI ? s.getValue() - 2 * Math.PI : -Math.PI + 0.001; m.become(new Line({ start: wAx.c2p(0, -Math.PI), end: wAx.c2p(0, e), color: '#e74c3c', strokeWidth: 6 })); });
scene.add(upper, lower, pz, pw);
await scene.play(s.animateTo(2 * Math.PI - 0.001, { duration: 6, rateFunc: linear }));
pz.clearUpdaters(); pw.clearUpdaters(); upper.clearUpdaters(); lower.clearUpdaters();
const jump = new MathTex({ latex: String.raw`\operatorname{Log}:\ \pi i\to-\pi i`, fontSize: 30, color: '#e74c3c' });
await jump.waitForRender();
jump.moveTo(wAx.c2p(2.1, -Math.PI));
await scene.play(new FadeIn(jump));
await scene.wait(2);
```

**Fig. 59b** One turn around the branch point $z=0$. The continuous value of $\log z$ (yellow) increases by $2\pi i$. The principal branch $\operatorname{Log}z$ (red) stays single-valued, but it jumps from $\pi i$ to $-\pi i$ where the path crosses the cut.

### A branch is a choice of cut

The principal branch is not the only branch. In the lectures, the opening example takes $r>0$ and $0\le\theta<2\pi$ and defines $f(z)=\ln r+i\theta$. This branch has its cut on the nonnegative real axis instead.

The two branches agree at some points and differ at others:

| Point | Branch with $0\le\theta<2\pi$ | Principal branch, $-\pi<\theta\le\pi$ |
| --- | --- | --- |
| $z=-1$ | $\log(-1)=i\pi$ | $\operatorname{Log}(-1)=i\pi$ |
| $z=-i$ | $\log(-i)=\dfrac{3\pi i}{2}$ | $\operatorname{Log}(-i)=-\dfrac{\pi i}{2}$ |

Both values at $-i$ are correct logarithms, because $e^{3\pi i/2}=e^{-\pi i/2}=-i$. They differ by $2\pi i$. The choice of cut decides which value the branch takes.

### The derivative of a logarithm branch

Check analyticity with the polar Cauchy–Riemann equations $ru_r=v_\theta$ and $u_\theta=-rv_r$. For $f(z)=\ln r+i\theta$, $u=\ln r$ and $v=\theta$, so

$$
u_r=\frac{1}{r},\qquad v_\theta=1,\qquad v_r=0,\qquad u_\theta=0.
$$

Thus $ru_r=1=v_\theta$ and $u_\theta=0=-rv_r$. The partial derivatives are continuous where $\theta$ varies continuously. For $0\le\theta<2\pi$ this is everywhere except on the cut, the nonnegative real axis ($r=0$ is always excluded). The polar derivative formula $f'(z)=e^{-i\theta}(u_r+iv_r)$ then gives

$$
\frac{d}{dz}\log z=e^{-i\theta}\,\frac1r=\frac{1}{re^{i\theta}}=\frac1z
\qquad\text{off the cut.}
$$

The same calculation applies to every branch, in particular $\frac{d}{dz}\operatorname{Log}z=1/z$ on $\mathbb C\setminus(-\infty,0]$. All branches have the same derivative, because they differ by a constant $2\pi ni$.

### Branches in integrals

To evaluate $\int_C\log(z)\,dz$, choose one branch of the logarithm whose cut does not meet the path $C$. On that branch, $z\log z-z$ is a primitive, because its derivative is $\log z+1-1=\log z$.

![[Kyle Kabasares - Complex Variables - Integration path avoiding the logarithm cut.png|**Fig. 60** The contour $C$ joins $A$ and $B$ and crosses the positive real axis. The shaded cut for the principal branch extends left from the origin.]]

## Complex powers

For $z=re^{i\theta}\ne0$ and a complex exponent $c$, the values of $z^c$ are

$$
z^c=e^{c\log z}=e^{c(\ln r+i(\theta+2\pi n))},\qquad n\in\mathbb Z.
$$

A change of $n$ multiplies the value by $e^{2\pi inc}$. So the number of different values depends on $c$:

- For an integer $c$, $e^{2\pi inc}=1$, and there is only one value.
- For $c=p/q$ in lowest terms, there are exactly $q$ values.
- Otherwise there are infinitely many values.

**Example: $i^i$.** With $\log i=i(\pi/2+2\pi n)$, we get $i^i=e^{i\log i}=e^{-(\pi/2+2\pi n)}$. All values are real, and the principal value is $e^{-\pi/2}\approx0.208$.

**Example: the square root.** For $c=1/2$, the two values are $\pm\sqrt r\,e^{i\theta/2}$. The principal branch is

$$
z^{1/2}=\sqrt r\,e^{i\operatorname{Arg}z/2},
\qquad z\in\mathbb C\setminus(-\infty,0].
$$

It has the same cut as $\operatorname{Log}$. Just above the negative real axis, $\operatorname{Arg}z\to\pi$ and $z^{1/2}\to i\sqrt r$. Just below it, $\operatorname{Arg}z\to-\pi$ and $z^{1/2}\to-i\sqrt r$. The two limits differ by a sign, as the branch-point test predicts. A principal branch of $z^c$, defined by $e^{c\operatorname{Log}z}$, is analytic off the cut with derivative $cz^{c-1}$.

## Complex sine and cosine

Euler's formula gives $\cos x=(e^{ix}+e^{-ix})/2$ and $\sin x=(e^{ix}-e^{-ix})/(2i)$ for real $x$. Use the same formulas as definitions for complex $z$:

$$
\sin z=\frac{e^{iz}-e^{-iz}}{2i},
\qquad
\cos z=\frac{e^{iz}+e^{-iz}}{2}.
$$

**Exercise.** Show that $\sin(-z)=-\sin z$ and $\cos(-z)=\cos z$. Replacing $z$ by $-z$ swaps $e^{iz}$ and $e^{-iz}$. This changes the sign of the numerator of $\sin$ and does not change the numerator of $\cos$. Thus sine is odd and cosine is even.

For real $x$, the complex definition gives the ordinary sine:

$$
\sin(x+i0)
=\frac{e^{ix}-e^{-ix}}{2i}
=\frac{(\cos x+i\sin x)-(\cos x-i\sin x)}{2i}
=\sin x.
$$

For a complex input, use $e^{i\pi/2}=i$ and $e^{-i\pi/2}=\cos(\pi/2)-i\sin(\pi/2)=-i$:

$$
\begin{aligned}
\sin\left(\frac{\pi}{2}-100i\right)
&=\frac{e^{i(\pi/2-100i)}-e^{-i(\pi/2-100i)}}{2i}\\
&=\frac{e^{i\pi/2}e^{100}-e^{-i\pi/2}e^{-100}}{2i}\\
&=\frac{ie^{100}-(-i)e^{-100}}{2i}
=\frac{e^{100}+e^{-100}}{2}
=\cosh(100).
\end{aligned}
$$

So the complex sine is not bounded: $|\sin z|\le1$ is true only on the real axis.

## Inverse trigonometric functions

Because $\sin$ and $\cos$ are periodic, their inverses are multivalued like the logarithm. To find $w=\sin^{-1}z$, solve $z=\sin w=(e^{iw}-e^{-iw})/(2i)$. Set $\zeta=e^{iw}$ and multiply by $2i\zeta$:

$$
\zeta^2-2iz\,\zeta-1=0,
\qquad
\zeta=iz+(1-z^2)^{1/2}.
$$

The quadratic formula gives both roots, because $(1-z^2)^{1/2}$ already has two values. Then $w=-i\log\zeta$:

$$
\sin^{-1}z=-i\log\bigl(iz+(1-z^2)^{1/2}\bigr).
$$

This formula has two sources of multiple values: the square root (two values) and the logarithm (values that differ by $2\pi i$, so $w$ changes by $2\pi$). To get a branch, choose a branch of each. The branch points of the square root are $z=\pm1$, where $1-z^2=0$. On the real interval $-1\le x\le1$, the principal choices give the real $\arcsin x$.

## Related exercises: harmonic functions and the Cauchy–Riemann equations

The same lectures contain these exercises. For the theory, see [[Complex limits, derivatives, and analyticity]] and [[Conformal maps and harmonic functions]].

### Harmonic functions

A function is **analytic** at $z_0\in\mathbb C$ if it is complex differentiable at every point in a neighborhood of $z_0$. A real-valued function $u(x,y)$ is **harmonic** when its Laplacian vanishes:

$$
\nabla^2u=u_{xx}+u_{yy}=0.
$$

Let $f(z)=u(x,y)+iv(x,y)$ be analytic in a neighborhood of $z_0$, and assume that all second partial derivatives of $u$ and $v$ exist and are continuous. (A later theorem shows that analyticity already implies this.) Differentiate $u_x=v_y$ with respect to $x$ and $u_y=-v_x$ with respect to $y$:

$$
u_{xx}=v_{yx},\qquad u_{yy}=-v_{xy}.
$$

Continuous mixed partial derivatives are equal, $v_{yx}=v_{xy}$, so $u_{xx}+u_{yy}=0$. Differentiate the same equations in the other variables to get $v_{xx}+v_{yy}=0$. Thus the real and imaginary parts of an analytic function are both harmonic. In the analytic pair $u+iv$, $v$ is a **harmonic conjugate** of $u$.

Analyticity is a strong condition. It ties $u$ and $v$ together so closely that $u$ alone determines $v$ up to a constant.

![[Kyle Kabasares - Complex Variables - Domain and range of an analytic map.png|**Fig. 61** The map $f$ takes points in the $(x,y)$ plane to points with coordinates $(u(x,y),v(x,y))$.]]

**Example.** For $f(z)=z^2$, $u=x^2-y^2$ and $v=2xy$. Both Laplacians vanish:

$$
u_{xx}+u_{yy}=2-2=0,\qquad v_{xx}+v_{yy}=0+0=0.
$$

**Example.** For $z=x+iy$,

$$
f(z)=ie^{iz}
=ie^{ix-y}
=i(\cos x+i\sin x)e^{-y}
=-\sin x\,e^{-y}+i\cos x\,e^{-y}.
$$

Thus $u(x,y)=-\sin x\,e^{-y}$ and $v(x,y)=\cos x\,e^{-y}$. For $u$, $u_{xx}=\sin x\,e^{-y}$ and $u_{yy}=-\sin x\,e^{-y}$, so $u_{xx}+u_{yy}=0$.

### Finding a harmonic conjugate

Let $u(x,y)=2x(1-y)$. First check that $u$ is harmonic:

$$
u_x=2(1-y),\qquad u_y=-2x,\qquad u_{xx}=0,\qquad u_{yy}=0.
$$

To find $v$, integrate one Cauchy–Riemann equation and use the other to fix the unknown function. The equation $v_y=u_x$ gives

$$
v(x,y)=\int 2(1-y)\,dy=2y-y^2+g(x).
$$

The other equation gives $v_x=-u_y=2x$, hence $g'(x)=2x$. With the additive constant zero, $g(x)=x^2$ and

$$
v(x,y)=2y-y^2+x^2.
$$

Check that $v$ is harmonic:

$$
v_x=2x,\qquad v_y=2-2y,\qquad
v_{xx}=2,\qquad v_{yy}=-2.
$$

Thus $v_{xx}+v_{yy}=0$. The analytic function is

$$
f(z)=u+iv=2x-2xy+i(x^2-y^2+2y)=iz^2+2z,
$$

because $iz^2=-2xy+i(x^2-y^2)$ and $2z=2x+2iy$.

### Necessary and sufficient conditions for differentiability

**Necessary condition.** If $f(z)=u(x,y)+iv(x,y)$ and $f'(z_0)$ exists at $z_0=x_0+iy_0$, then $u_x=v_y$, $u_y=-v_x$, and $f'(z_0)=u_x+iv_x$, with the partial derivatives evaluated at $(x_0,y_0)$.

For example, $f(z)=3z^2-2z+4$ has $f'(z)=6z-2$, so the Cauchy–Riemann equations must hold. The Cartesian expansion is

$$
\begin{aligned}
f(z)&=3(x^2-y^2+2ixy)-2(x+iy)+4\\
&=\underbrace{(3x^2-3y^2-2x+4)}_{u(x,y)}
+i\underbrace{(6xy-2y)}_{v(x,y)}.
\end{aligned}
$$

Indeed $u_x=6x-2=v_y$ and $u_y=-6y=-v_x$.

**Sufficient condition.** The first partial derivatives of $u$ and $v$ exist in a neighborhood of $(x_0,y_0)$, are continuous at $(x_0,y_0)$, and satisfy the Cauchy–Riemann equations at $(x_0,y_0)$. Then $f'(z_0)$ exists. Analyticity at $z_0$ requires differentiability in a whole neighborhood of $z_0$. An entire function is differentiable everywhere in $\mathbb C$.

**1(a).** For $f(z)=xy+iy$, compare $u_x=y$ with $v_y=1$, and $v_x=0$ with $-u_y=-x$. The equations hold only at $(0,1)$. So $f$ is differentiable only at $z=i$ and is analytic nowhere.

**1(b).** For $f(z)=2xy+i(x^2-y^2)$,

$$
u_x=2y,\quad v_y=-2y,\qquad v_x=2x,\quad -u_y=-2x.
$$

Both equations hold only at the origin.

**1(c).** For $f(z)=e^{2y}e^{ix}=e^{2y}\cos x+ie^{2y}\sin x$,

$$
\begin{aligned}
u_x&=-e^{2y}\sin x, & v_y&=2e^{2y}\sin x,\\
-u_y&=-2e^{2y}\cos x, & v_x&=e^{2y}\cos x.
\end{aligned}
$$

The equations would require both $\sin x=0$ and $\cos x=0$, so they hold nowhere.

**2(a).** For $f(z)=(3x+y)+i(3y-x)$, $u_x=3=v_y$ and $u_y=1=-v_x$ everywhere, and the partial derivatives are continuous. So $f$ is entire. In fact $f(z)=(3-i)z$.

**2(b).** For $f(z)=(z^2-2)e^{-z}$, use $z=x+iy$ to write

$$
\begin{aligned}
f(z)&=\bigl((x+iy)^2-2\bigr)e^{-x}e^{-iy}\\
&=e^{-x}(x^2-y^2-2+2ixy)(\cos y-i\sin y).
\end{aligned}
$$

Multiply out and collect the real and imaginary parts:

$$
\begin{aligned}
u(x,y)&=e^{-x}\bigl[(x^2-y^2-2)\cos y+2xy\sin y\bigr],\\
v(x,y)&=e^{-x}\bigl[2xy\cos y-(x^2-y^2-2)\sin y\bigr].
\end{aligned}
$$

The function is a product of entire functions, so it is entire and these $u$, $v$ satisfy the Cauchy–Riemann equations everywhere.

**3.** Let $f(r,\theta)=u(r,\theta)+iv(r,\theta)$ be analytic in a domain $D$ that does not contain $0$. Show that $u$ satisfies the polar Laplace equation

$$
r^2u_{rr}+ru_r+u_{\theta\theta}=0.
$$

Start from the polar Cauchy–Riemann equations $ru_r=v_\theta$ and $rv_r=-u_\theta$. Differentiate the first with respect to $r$ and the second with respect to $\theta$:

$$
u_r+ru_{rr}=v_{\theta r},\qquad rv_{r\theta}=-u_{\theta\theta}.
$$

Multiply the first equation by $r$. With equal mixed partial derivatives, $rv_{\theta r}=rv_{r\theta}=-u_{\theta\theta}$, so $r^2u_{rr}+ru_r=-u_{\theta\theta}$. This is the polar Laplace equation.

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

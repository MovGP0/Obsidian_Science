---
title: "The wave equation on a line and a finite string"
---

> [!TLDR]
> On a finite string with fixed ends, the wave equation gives standing sine modes whose amplitudes come from the initial position and velocity. On the whole line, d'Alembert's formula writes the solution as two profiles that travel left and right at the wave speed.

## Units in the string equation

The string equation $\mechanical{\rho}_0\,\partial^2\mechanical{u}/\partial t^2=\mechanical{T}_0\,\partial^2\mechanical{u}/\partial x^2$ balances inertia against tension per unit length. Both terms have the same SI units, $\unit{N\,m^{-1}}=\unit{kg\,s^{-2}}$. (The page writes $\unit{kg\,m\,s^{-2}}$, which applies to the force on the short segment before dividing by its length.)

For $\mechanical{c}^{\,2}=\mechanical{T}_0/\mechanical{\rho}_0(x)$ (Exercise 4.2.2), the units of $\mechanical{T}_0$ are $\unit{N}$ and the units of $\mechanical{\rho}_0(x)$ are $\unit{kg\,m^{-1}}$. Therefore

$$
[\mechanical{c}^{\,2}]
=\frac{\unit{N}}{\unit{kg\,m^{-1}}}
=\frac{\unit{kg\,m\,s^{-2}}}{\unit{kg\,m^{-1}}}
=\unit{m^2\,s^{-2}},
$$

so $\mechanical{c}$ is a speed.

## Wave equation and its data

Recall the hyperbolic equation $\mechanical{u}_{tt}=\mechanical{c}^{\,2}\mechanical{u}_{xx}$ with $\mechanical{c}^{\,2}=\mechanical{T}_0/\mechanical{\rho}_0$. Two common choices of boundary conditions are

$$
\begin{aligned}
\text{Fixed ends:}&\qquad \mechanical{u}(0,t)=\mechanical{u}(L,t)=0,\\
\text{Zero endpoint slope:}&\qquad \mechanical{u}_x(0,t)=\mechanical{u}_x(L,t)=0.
\end{aligned}
$$

The equation is second order in time, so it needs two initial conditions, the initial displacement and the initial velocity:

$$
\mechanical{u}(x,0)=\mechanical{f}(x),
\qquad
\mechanical{u}_t(x,0)=\mechanical{g}(x).
$$

This is the main difference from the heat equation, which needs only the initial temperature.

## Vibrating string with fixed ends

The fixed-end string problem is

$$
\begin{cases}
\mechanical{u}_{tt}=\mechanical{c}^{\,2}\mechanical{u}_{xx},&0<x<L,\quad t>0,\\
\mechanical{u}(0,t)=\mechanical{u}(L,t)=0,\\
\mechanical{u}(x,0)=\mechanical{f}(x),\\
\mechanical{u}_t(x,0)=\mechanical{g}(x),
\end{cases}
$$

with constant wave speed $\mechanical{c}$.

### Separation of variables

Set $\mechanical{u}(x,t)=X(x)T(t)$. Substitution into the wave equation gives $X(x)T''(t)=\mechanical{c}^{\,2}T(t)X''(x)$ and hence

$$
\frac{1}{\mechanical{c}^{\,2}}\frac{T''(t)}{T(t)}
=\frac{X''(x)}{X(x)}=-\lambda.
$$

The separated problems are

$$
X''=-\lambda X,\qquad X(0)=X(L)=0,
\qquad
T''=-\lambda\mechanical{c}^{\,2}T.
$$

The spatial problem is the same as for the heat equation with fixed end temperatures. For $\lambda=0$ and $\lambda<0$, the fixed-end conditions give only the zero solution. For $\lambda>0$ the eigenvalues and eigenfunctions are

$$
\lambda_n=\left(\frac{n\pi}{L}\right)^2,
\qquad
X_n(x)=\sin\left(\frac{n\pi x}{L}\right),
\qquad n=1,2,\ldots.
$$

The time equation is different. For $\lambda>0$ the characteristic equation $r^2=-\lambda\mechanical{c}^{\,2}$ has the roots $r=\pm i\mechanical{c}\sqrt{\lambda}$. The exponential form and the equivalent real form of the solution are

$$
\begin{aligned}
T(t)&=D_1 e^{i\mechanical{c}\sqrt{\lambda}\,t}
+D_2 e^{-i\mechanical{c}\sqrt{\lambda}\,t},\\
T(t)&=C_1\cos\left(\sqrt{\lambda}\,\mechanical{c}t\right)
+C_2\sin\left(\sqrt{\lambda}\,\mechanical{c}t\right).
\end{aligned}
$$

At $\lambda=\lambda_n$, substitute $\sqrt{\lambda_n}=n\pi/L$. (The handwriting labels $n\pi/L$ as $\lambda_n$; it is used as $\sqrt{\lambda_n}$ here.) The time factor oscillates instead of decaying. Superposition of the separated solutions gives

$$
\boxed{\mechanical{u}(x,t)=\sum_{n=1}^{\infty}\sin\left(\frac{n\pi x}{L}\right)
\left[A_n\cos\left(\frac{n\pi\mechanical{c}t}{L}\right)
+B_n\sin\left(\frac{n\pi\mechanical{c}t}{L}\right)\right].}
\tag{1}
$$

### Coefficients from the initial position

At $t=0$, $\mechanical{f}(x)=\sum_{n=1}^{\infty}A_n\sin(n\pi x/L)$. Multiply by $\sin(m\pi x/L)$ and integrate the odd extension $\mechanical{f}_{\mathrm{odd}}$ on $[-L,L]$:

$$
\int_{-L}^L \mechanical{f}_{\mathrm{odd}}(x)\sin\left(\frac{m\pi x}{L}\right)\,dx
=\sum_{n=1}^{\infty}A_n\int_{-L}^L
\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi x}{L}\right)\,dx.
$$

The inner integral is zero for $n\ne m$ and $L$ for $n=m$. Therefore, using the half-range formula,

$$
A_n=\frac{1}{L}\int_{-L}^L \mechanical{f}_{\mathrm{odd}}(x)
\sin\left(\frac{n\pi x}{L}\right)\,dx
=\frac{2}{L}\int_0^L \mechanical{f}(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
$$

### Coefficients from the initial velocity

Differentiating (1) with respect to $t$ gives

$$
\frac{\partial\mechanical{u}}{\partial t}(x,t)=
\sum_{n=1}^{\infty}\frac{n\pi\mechanical{c}}{L}\sin\left(\frac{n\pi x}{L}\right)
\left[-A_n\sin\left(\frac{n\pi\mechanical{c}t}{L}\right)
+B_n\cos\left(\frac{n\pi\mechanical{c}t}{L}\right)\right].
$$

At $t=0$, $\mechanical{g}(x)=\sum_{n=1}^{\infty}B_n(n\pi\mechanical{c}/L)\sin(n\pi x/L)$. Project this series onto $\sin(m\pi x/L)$ in the same way:

$$
\int_{-L}^L \mechanical{g}_{\mathrm{odd}}(x)\sin\left(\frac{m\pi x}{L}\right)\,dx
=\sum_{n=1}^{\infty}B_n\frac{n\pi\mechanical{c}}{L}
\int_{-L}^L\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi x}{L}\right)\,dx
=B_m\frac{m\pi\mechanical{c}}{L}L.
$$

Thus the two coefficient formulas, marked $(*)$ and $(**)$ in the notes, are

$$
\begin{aligned}
A_n&=\frac{2}{L}\int_0^L\mechanical{f}(x)\sin\left(\frac{n\pi x}{L}\right)\,dx,\\
B_n&=\frac{2}{n\pi\mechanical{c}}\int_0^L\mechanical{g}(x)
\sin\left(\frac{n\pi x}{L}\right)\,dx,
\qquad n=1,2,\ldots.
\end{aligned}
$$

The initial position fixes the cosine parts and the initial velocity fixes the sine parts. A string released from rest ($\mechanical{g}=0$) has $B_n=0$.

### Example: the plucked string

Pluck a string with $L=\mechanical{c}=1$ into a triangle of height $1$ with its peak at $x=\tfrac12$, and release it from rest. Then $B_n=0$ and

$$
A_n=2\int_0^1\mechanical{f}(x)\sin(n\pi x)\,dx=\frac{8\sin(n\pi/2)}{n^2\pi^2},
$$

so only odd modes appear, with $A_1\approx0.811$, $A_3\approx-0.090$, $A_5\approx0.032$. The solution is

$$
\mechanical{u}(x,t)=\sum_{n\ \mathrm{odd}}\frac{8(-1)^{(n-1)/2}}{n^2\pi^2}\sin(n\pi x)\cos(n\pi t).
$$

```graph
bounds: [-0.07, 1.18, 1.07, -0.12]
height: 340
width: 680
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:0.810569*sin(1*PI*x)-0.090063*sin(3*PI*x)+0.032423*sin(5*PI*x)-0.016542*sin(7*PI*x)+0.010007*sin(9*PI*x)-0.006699*sin(11*PI*x)+0.004796*sin(13*PI*x)-0.003603*sin(15*PI*x)+0.002805*sin(17*PI*x)-0.002245*sin(19*PI*x)+0.001838*sin(21*PI*x)-0.001532*sin(23*PI*x)+0.001297*sin(25*PI*x)-0.001112*sin(27*PI*x)+0.000964*sin(29*PI*x), 0, 1], att: {strokeColor: '#222222', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0.748869*sin(1*PI*x)-0.034466*sin(3*PI*x)-0.012408*sin(5*PI*x)+0.015283*sin(7*PI*x)-0.009245*sin(9*PI*x)+0.002564*sin(11*PI*x)+0.001835*sin(13*PI*x)-0.003328*sin(15*PI*x)+0.002591*sin(17*PI*x)-0.000859*sin(19*PI*x)-0.000703*sin(21*PI*x)+0.001416*sin(23*PI*x)-0.001198*sin(25*PI*x)+0.000426*sin(27*PI*x)+0.000369*sin(29*PI*x), 0, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0.573159*sin(1*PI*x)+0.063684*sin(3*PI*x)-0.022926*sin(5*PI*x)-0.011697*sin(7*PI*x)+0.007076*sin(9*PI*x)+0.004737*sin(11*PI*x)-0.003391*sin(13*PI*x)-0.002547*sin(15*PI*x)+0.001983*sin(17*PI*x)+0.001588*sin(19*PI*x)-0.0013*sin(21*PI*x)-0.001083*sin(23*PI*x)+0.000917*sin(25*PI*x)+0.000786*sin(27*PI*x)-0.000682*sin(29*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0, 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[0.72, 1.1], [0.78, 1.1]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.79, 1.1, 't = 0'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.72, 1.02], [0.78, 1.02]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.79, 1.02, 't = 0.125'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.72, 0.94], [0.78, 0.94]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.79, 0.94, 't = 0.25'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.72, 0.86], [0.78, 0.86]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.79, 0.86, 't = 0.5 (flat)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.05, -0.04, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.01, 1.17, 'u'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 27a** The plucked string ($L=\mechanical{c}=1$, released from rest, 30 terms of the series) at $t=0$, $0.125$, $0.25$, and $0.5$. The corner of the triangle splits into two corners that move outward at speed $\mechanical{c}$, which leaves a flat top of height $1-2t$. At $t=0.5$ the string is momentarily flat; it then continues to the inverted triangle at $t=1$ and returns at $t=2$.

### Normal modes

The solution $\mechanical{u}(x,t)$ is the vertical displacement of the string. Each term in (1) is a **normal mode**: the spatial shape $\sin(n\pi x/L)$ times an oscillatory time factor,

$$
\sin\left(\frac{n\pi x}{L}\right)
\left[A_n\cos\left(\frac{n\pi\mechanical{c}t}{L}\right)
+B_n\sin\left(\frac{n\pi\mechanical{c}t}{L}\right)\right].
$$

In a normal mode every point of the string moves in phase, and the shape only changes its size and sign.

```graph
bounds: [-0.07, 1.15, 1.07, -1.55]
height: 320
width: 680
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:sin(PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:sin(2*PI*x), 0, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:sin(3*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: point, def: [0.5, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [0.3333, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [0.6667, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: text, def: [0.17, -1.4, 'n = 1: frequency ω₁'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [0.5, -1.4, 'n = 2: frequency 2ω₁'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#e76f51'}},
  {type: text, def: [0.83, -1.4, 'n = 3: frequency 3ω₁'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [1.05, -0.05, 'x/L'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}}
]
```

**Fig. 27b** The first three mode shapes $\sin(n\pi x/L)$. Mode $n$ has $n-1$ interior nodes (dots) and angular frequency $\mechanical{\omega}_n=n\pi\mechanical{c}/L=n\mechanical{\omega}_1$, so the frequencies of a string are integer multiples of the fundamental.

### Amplitude–phase form

Write the time factor as a single sine with amplitude $\mechanical{A}_n^{\mathrm{amp}}$, angular frequency $\mechanical{\omega}_n=n\pi\mechanical{c}/L$, and phase $\mechanical{\theta}_n$:

$$
A_n\cos(\mechanical{\omega}_n t)+B_n\sin(\mechanical{\omega}_n t)
=\mechanical{A}_n^{\mathrm{amp}}\sin(\mechanical{\omega}_n t+\mechanical{\theta}_n),
\qquad
\mechanical{A}_n^{\mathrm{amp}}=\sqrt{A_n^2+B_n^2}.
$$

The superscript $\mathrm{amp}$ distinguishes this amplitude (labeled $A$ on the page) from the cosine coefficient $A_n$.

**Derivation.** Use the identity $\sin(a+b)=\sin a\cos b+\sin b\cos a$. Matching the coefficients of $\cos(\mechanical{\omega}_nt)$ and $\sin(\mechanical{\omega}_nt)$ gives

$$
\mechanical{A}_n^{\mathrm{amp}}\sin\mechanical{\theta}_n=A_n,\qquad \mechanical{A}_n^{\mathrm{amp}}\cos\mechanical{\theta}_n=B_n.
$$

Squaring and adding gives $(\mechanical{A}_n^{\mathrm{amp}})^2=A_n^2+B_n^2$. Dividing gives $\tan\mechanical{\theta}_n=A_n/B_n$ when $B_n\ne 0$. The two coefficient equations, not the tangent alone, determine the quadrant of the phase for a nonzero mode.

The handwritten derivation reaches the same result in another way. It divides the angle-addition formula by $\cos\mechanical{\theta}_n$ and multiplies by $B_n$:

$$
\begin{aligned}
\frac{\sin(\mechanical{\omega}_n t+\mechanical{\theta}_n)}{\cos\mechanical{\theta}_n}
&=\sin(\mechanical{\omega}_n t)+\tan\mechanical{\theta}_n\cos(\mechanical{\omega}_n t),\\
\frac{B_n}{\cos\mechanical{\theta}_n}
\sin(\mechanical{\omega}_n t+\mechanical{\theta}_n)
&=B_n\sin(\mechanical{\omega}_n t)+A_n\cos(\mechanical{\omega}_n t).
\end{aligned}
$$

The identity

$$
1+\tan^2\mechanical{\theta}_n
=\frac{\sin^2\mechanical{\theta}_n+\cos^2\mechanical{\theta}_n}{\cos^2\mechanical{\theta}_n}
=\frac{1}{\cos^2\mechanical{\theta}_n}
$$

then gives $(B_n/\cos\mechanical{\theta}_n)^2=B_n^2+A_n^2$. With the phase chosen so that $\cos\mechanical{\theta}_n$ has the sign of $B_n$, the prefactor $B_n/\cos\mechanical{\theta}_n=\sqrt{A_n^2+B_n^2}$ is the positive amplitude.

Each normal mode is therefore

$$
\sin\left(\frac{n\pi x}{L}\right)\sqrt{A_n^2+B_n^2}
\sin(\mechanical{\omega}_n t+\mechanical{\theta}_n),
$$

a simple harmonic motion with angular frequency $\mechanical{\omega}_n=n\pi\mechanical{c}/L$. The $n=1$ term is the fundamental mode.

![[Kyle Kabasares - Partial Differential Equations - Fundamental mode of a fixed-end string.png|**Fig. 28** The fundamental mode has nodes at the fixed endpoints.]]

![[Kyle Kabasares - Partial Differential Equations - Second mode of a fixed-end string.png|**Fig. 29** The second mode has an additional node at the midpoint, with the two halves moving in opposite directions.]]

### Damping

Real strings usually lose energy. A simple model adds a damping term proportional to the transverse velocity:

$$
\mechanical{u}_{tt}=\mechanical{c}^{\,2}\mechanical{u}_{xx}
-\mechanical{\beta}\mechanical{u}_t.
$$

Substitute $\mechanical{u}=\sin(n\pi x/L)\,T(t)$. The time equation is the damped oscillator $T''+\mechanical{\beta}T'+\mechanical{\omega}_n^{2}T=0$ with $\mechanical{\omega}_n=n\pi\mechanical{c}/L$. For $\mechanical{\beta}<2\mechanical{\omega}_n$, the underdamped mode is

$$
\sin\left(\frac{n\pi x}{L}\right)
e^{-\mechanical{\beta}t/2}
\sin(\mechanical{\omega}_n' t+\mechanical{\theta}_n),
\qquad
\mechanical{\omega}_n'=\sqrt{\left(\frac{n\pi\mechanical{c}}{L}\right)^2-\frac{\mechanical{\beta}^2}{4}}.
$$

In this model, all modes decay with the same envelope $e^{-\mechanical{\beta}t/2}$, and damping lowers each frequency slightly. (An annotation on the page appears to read $e^{-\beta(n\pi/L)^2t}$. That factor does not solve this equation. A decay rate that grows with $n$ needs a different damping term, for example one proportional to $\mechanical{u}_{xxt}$.)

## Traveling waves on an infinite domain

On the full line, no fixed ends select a discrete set of harmonics. Instead, any profile can travel. The functions $R(x+\mechanical{c}t)$ and $S(x-\mechanical{c}t)$ satisfy $\mechanical{u}_{tt}=\mechanical{c}^{\,2}\mechanical{u}_{xx}$: the shape $S$ moves to the right with speed $\mechanical{c}$, and $R$ moves to the left.

To see why, factor the wave operator:

$$
\frac{\partial^2}{\partial t^2}-\mechanical{c}^{\,2}\frac{\partial^2}{\partial x^2}
=\left(\frac{\partial}{\partial t}-\mechanical{c}\frac{\partial}{\partial x}\right)
 \left(\frac{\partial}{\partial t}+\mechanical{c}\frac{\partial}{\partial x}\right).
$$

The factors commute for smooth functions. A solution of either $\mechanical{u}_t-\mechanical{c}\mechanical{u}_x=0$ or $\mechanical{u}_t+\mechanical{c}\mechanical{u}_x=0$ therefore solves the wave equation. The profile $R(x+\mechanical{c}t)$ satisfies the first equation and $S(x-\mechanical{c}t)$ satisfies the second.

### D'Alembert's solution

Build the solution for initial displacement $\mechanical{f}$ and velocity $\mechanical{g}$ from two parts.

**Part for the initial displacement.** Define

$$
A(x,t)=\frac{\mechanical{f}(x+\mechanical{c}t)+\mechanical{f}(x-\mechanical{c}t)}{2}.
$$

It has $A(x,0)=\mechanical{f}(x)$ and

$$
A_t(x,0)=\frac{\mechanical{c}\mechanical{f}'(x)-\mechanical{c}\mechanical{f}'(x)}{2}=0.
$$

**Part for the initial velocity.** Choose $G$ so that $G'=\mechanical{g}$, and define

$$
B(x,t)=\frac{G(x+\mechanical{c}t)-G(x-\mechanical{c}t)}{2\mechanical{c}}.
$$

Then $B(x,0)=0$ and

$$
B_t(x,0)=\frac{\mechanical{c}G'(x)+\mechanical{c}G'(x)}{2\mechanical{c}}
=G'(x)=\mechanical{g}(x).
$$

Adding $A$ and $B$ gives d'Alembert's solution.

$$
\begin{aligned}
\mechanical{u}(x,t)
&=\underbrace{\frac{\mechanical{f}(x+\mechanical{c}t)}{2}
+\frac{G(x+\mechanical{c}t)}{2\mechanical{c}}}_{R(x+\mechanical{c}t)}
+\underbrace{\frac{\mechanical{f}(x-\mechanical{c}t)}{2}
-\frac{G(x-\mechanical{c}t)}{2\mechanical{c}}}_{S(x-\mechanical{c}t)}.
\end{aligned}
$$

The $R$ profile travels left and the $S$ profile travels right. (The handwriting appears to place the denominators inside the function arguments. Their placement outside follows from the definitions of $A$ and $B$.)

For a string released from rest ($\mechanical{g}=0$), the initial shape splits into two copies of half height that move apart. On a finite string with fixed ends, extend $\mechanical{f}$ as an odd function with period $2L$. The same formula then gives the series solution (1): each half reflects at a fixed end with its sign inverted, which explains the shapes in Fig. 27a.

```manim
const { Axes, Text, FadeIn, FadeOut, Create, ValueTracker, linear } = manim;

// Part 1: infinite line, f(x) = exp(-x^2/0.18), g = 0, c = 1. u = (f(x - t) + f(x + t)) / 2.
const ax1 = new Axes({ xRange: [-6, 6, 2], yRange: [0, 1.1, 0.5], xLength: 11, yLength: 3.6,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 }, yAxisConfig: { decimalPlaces: 1 } }).shift([0, -1, 0]);
const f = (x) => Math.exp(-x * x / 0.18);
const title1 = new Text({ text: "d'Alembert: u = [f(x − ct) + f(x + ct)] / 2", fontSize: 28 }).moveTo([0, 3.2, 0]);
scene.add(ax1);
await scene.play(new FadeIn(title1));

const tr = new ValueTracker(0);
const plot1 = (t) => ax1.plot((x) => 0.5 * (f(x - t) + f(x + t)), { xRange: [-6, 6], numSamples: 400, color: '#58c4dd', strokeWidth: 4 });
let curve = plot1(0);
await scene.play(new Create(curve, { duration: 1 }));
const redraw1 = () => { scene.remove(curve); curve = plot1(tr.getValue()); scene.add(curve); };
ax1.addUpdater(redraw1);
await scene.play(tr.animateTo(4.5, { duration: 4.5, rateFunc: linear }));
ax1.clearUpdaters();
await scene.wait(0.5);
await scene.play(new FadeOut(ax1), new FadeOut(curve), new FadeOut(title1));

// Part 2: plucked string on [0, 1] with fixed ends, F = odd 2-periodic extension of the triangle.
const tri = (x) => (x < 0.5 ? 2 * x : 2 - 2 * x);
const F = (x) => { let y = ((x + 1) % 2 + 2) % 2 - 1; return y >= 0 ? tri(y) : -tri(-y); };
const ax2 = new Axes({ xRange: [0, 1, 0.25], yRange: [-1, 1, 0.5], xLength: 9, yLength: 4.4,
  axisConfig: { includeNumbers: true, decimalPlaces: 2 }, yAxisConfig: { decimalPlaces: 1 } }).shift([0, -0.6, 0]);
const title2 = new Text({ text: 'fixed ends: each half reflects with inverted sign', fontSize: 28 }).moveTo([0, 3.3, 0]);
const key = new Text({ text: 'dashed: F(x − ct)/2 and F(x + ct)/2    solid: their sum', fontSize: 20 }).moveTo([0, 2.75, 0]);
scene.add(ax2);
await scene.play(new FadeIn(title2), new FadeIn(key));
const parts2 = (t) => [
  ax2.plot((x) => 0.5 * F(x - t), { xRange: [0, 1], numSamples: 300, color: '#f59e0b', strokeWidth: 2, strokeOpacity: 0.7 }),
  ax2.plot((x) => 0.5 * F(x + t), { xRange: [0, 1], numSamples: 300, color: '#a3e635', strokeWidth: 2, strokeOpacity: 0.7 }),
  ax2.plot((x) => 0.5 * (F(x - t) + F(x + t)), { xRange: [0, 1], numSamples: 300, color: '#58c4dd', strokeWidth: 5 }),
];
tr.setValue(0);
let p2 = parts2(0);
await scene.play(...p2.map((p) => new Create(p, { duration: 1 })));
const redraw2 = () => { scene.remove(...p2); p2 = parts2(tr.getValue()); scene.add(...p2); };
ax2.addUpdater(redraw2);
await scene.play(tr.animateTo(2, { duration: 8, rateFunc: linear }));
ax2.clearUpdaters();
redraw2();
await scene.wait(1);
```

**Fig. 29a** First, a Gaussian bump on the infinite line, released from rest, splits into two pulses of half height that travel apart at speed $\mechanical{c}$. Then the plucked string on $[0,1]$: the two halves $\tfrac12F(x\mp\mechanical{c}t)$ of the odd periodic extension $F$ travel in opposite directions, and their sum (thick) is the string. At each fixed end a pulse comes back inverted. After one period $2L/\mechanical{c}$ the string has its initial shape again.

## Sturm–Liouville eigenvalue problems

### General classification

The spatial problems above are special cases of one family. A Sturm–Liouville equation has the form

$$
\frac{d}{dx}\left(p(x)\frac{d\phi}{dx}\right)+q(x)\phi+\lambda\sigma(x)\phi=0.
$$

Here $\lambda$ is the eigenvalue, $\phi(x)$ is the eigenfunction, and $p(x)$, $q(x)$, and $\sigma(x)$ are given functions. The separated boundary conditions on $[a,b]$ are

$$
\begin{cases}
\beta_1\phi(a)+\beta_2\phi'(a)=0,\\
\beta_3\phi(b)+\beta_4\phi'(b)=0.
\end{cases}
$$

1. A simple regular Sturm–Liouville problem is

   $$
   \phi''+\lambda\phi=0,\qquad \phi(0)=\phi(L)=0.
   $$

   Here $p=1$, $q=0$, $\sigma=1$, $\beta_1=\beta_3=1$, and $\beta_2=\beta_4=0$. This is the fixed-end string problem above.

2. Heat flow in a nonuniform rod gives the spatial equation

   $$
   \frac{d}{dx}\left(\thermal{k}_0(x)\frac{d\phi}{dx}\right)+\alpha\phi
   +\lambda\thermal{c}(x)\mechanical{\rho}(x)\phi=0.
   $$

   Here $p(x)=\thermal{k}_0(x)$, $q(x)=\alpha$, and $\sigma(x)=\thermal{c}(x)\mechanical{\rho}(x)$, where $\thermal{c}(x)$ is specific heat and $\mechanical{\rho}(x)$ is mass density.

For the heat equation with a source term, see the modal equation in [[Insulated, periodic, and forced heat problems#Eigenfunction expansion for a forced problem]].

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{c}$ | $\unit{J/(kg\,K)}$ | Specific heat capacity | Thermal energy per unit mass per unit temperature rise. |
| $\mechanical{\rho}$ | $\unit{kg/m^3}$ | Mass density | Mass per unit volume of the nonuniform rod. |
| $\thermal{k}_0$ | $\unit{W/(m\,K)}$ | Thermal conductivity | Material coefficient in Fourier's law. |
| $L$ | $\unit{m}$ | Length | Length of the rod or the string. |
| $\mechanical{u}(x,t)$ | $\unit{m}$ | Wave displacement | Transverse displacement of the string at position $x$ and time $t$. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Wave speed | Constant propagation speed in the wave equation. |
| $\mechanical{\rho}_0(x)$ | $\unit{kg\,m^{-1}}$ | Linear mass density | Mass per unit length of the string near $x$. |
| $\mechanical{T}_0$ | $\unit{N}$ | String tension | Constant tension in the idealized string model. |
| $\mechanical{f}(x)$ | $\unit{m}$ | Initial string displacement | Transverse displacement at $t=0$. |
| $\mechanical{g}(x)$ | $\unit{m\,s^{-1}}$ | Initial string velocity | Transverse velocity at $t=0$. |
| $\mechanical{A}_n^{\mathrm{amp}}$ | $\unit{m}$ | Normal-mode amplitude | Peak magnitude of the oscillatory time factor for mode $n$. |
| $\mechanical{\omega}_n$, $\mechanical{\omega}_n'$ | $\unit{rad\,s^{-1}}$ | Normal-mode angular frequency | Undamped and damped angular frequency of the time factor for mode $n$. |
| $\mechanical{\theta}_n$ | $\unit{rad}$ | Normal-mode phase | Phase offset determined by the two time coefficients. |
| $\mechanical{\beta}$ | $\unit{s^{-1}}$ | Velocity damping coefficient | Coefficient of the transverse velocity in the damped wave equation. |

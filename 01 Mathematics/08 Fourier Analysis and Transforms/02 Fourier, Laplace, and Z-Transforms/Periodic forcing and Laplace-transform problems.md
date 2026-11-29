---
title: "Periodic forcing and Laplace-transform problems"
---

> [!TLDR]
> Expand a periodic drive in harmonics and use the one-sided Laplace transform to solve initial-value problems with forcing.

These worked problems show two methods for a linear differential equation with a forcing term. If the forcing is periodic, write it as a Fourier series and solve for each harmonic separately. If the forcing is not periodic, has jumps, or starts at a given time, the Laplace transform changes the differential equation into an algebraic equation that already contains the initial values.

## Fourier series for periodic forcing

### Fourier series of a triangular wave

Let $f(x)=6-|x|$ on $[-2,2]$, extended periodically with period $4$. Then the half-period is $L=2$. The Fourier coefficients are

$$
a_n=\frac1L\int_{-L}^L f(x)\cos\left(\frac{n\pi x}{L}\right)\,dx,\qquad
b_n=\frac1L\int_{-L}^L f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
$$

The function is even, so all $b_n=0$. The constant coefficient is $a_0=\frac12\int_{-2}^2(6-|x|)\,dx=10$, and the series starts with $a_0/2=5$.

For $n\ge1$, the constant part $6$ contributes zero to $a_n$, because the integral of a cosine over full periods is zero. The even symmetry doubles the integral over $[0,2]$:

$$
a_n=-\int_0^2 x\cos\left(\frac{n\pi x}{2}\right)\,dx
=-\left[
\frac{2x}{n\pi}\sin\left(\frac{n\pi x}{2}\right)
+\left(\frac{2}{n\pi}\right)^2\cos\left(\frac{n\pi x}{2}\right)
\right]_0^2.
$$

Differentiate the bracket to check the plus sign between its two terms. At $x=2$ the sine term is zero and $\cos(n\pi)=(-1)^n$. Hence

$$
a_n=\frac{4\bigl(1-(-1)^n\bigr)}{n^2\pi^2}
=\begin{cases}
\dfrac{8}{n^2\pi^2}, & n \text{ odd},\\[1ex]
0, & n \text{ even}.
\end{cases}
$$

At $x=0$, the series $5+\sum_{n\ge1}a_n=5+\frac{8}{\pi^2}\sum_{n\text{ odd}}\frac1{n^2}=5+\frac8{\pi^2}\cdot\frac{\pi^2}{8}=6$ gives back $f(0)=6$.

### Fourier forcing of an initial-value problem

Solve $y''+4y=f(x)$ with $y(0)=y'(0)=0$ and the triangular wave $f$ from above. Its Fourier series is $5+\sum_{n=1}^\infty a_n\cos(k_nx)$ with $k_n=n\pi/2$.

**Step 1: particular solution.** Use a trial series with the same cosine modes:

$$
\begin{aligned}
y_p(x)&=A_0+\sum_{n=1}^\infty A_n\cos(k_nx),\\
y_p'(x)&=-\sum_{n=1}^\infty k_nA_n\sin(k_nx),\\
y_p''(x)&=-\sum_{n=1}^\infty k_n^2A_n\cos(k_nx).
\end{aligned}
$$

Substitution gives

$$
y_p''+4y_p=4A_0+\sum_{n=1}^\infty(4-k_n^2)A_n\cos(k_nx).
$$

The factor $4$ applies to both the constant and the series in $4y_p$. Compare the constant terms and the coefficients of each $\cos(k_nx)$ with the forcing series:

$$
A_0=\frac54,\qquad
A_n=\frac{a_n}{4-n^2\pi^2/4}.
$$

The denominator is never zero, because $k_n=2$ would require $n=4/\pi$, which is not an integer. Thus no mode of the forcing is in resonance with the natural frequency $2$.

**Step 2: initial conditions.** The particular solution alone does not meet the initial conditions. Add the homogeneous solution $c_1\cos2x+c_2\sin2x$:

$$
y(x)=c_1\cos2x+c_2\sin2x+y_p(x).
$$

All terms of $y_p'$ are sines, so $y_p'(0)=0$. Then $y'(0)=2c_2=0$ gives $c_2=0$. The condition $y(0)=0$ gives $c_1=-y_p(0)$. Therefore

$$
y(x)=y_p(x)-y_p(0)\cos2x,\qquad
y_p(0)=\frac54+\sum_{n=1}^\infty A_n\approx1.773.
$$

**Check.** On $0\le x\le2$ the forcing is $6-x$. There, direct undetermined coefficients give $y(x)=\frac{6-x}{4}-\frac32\cos2x+\frac18\sin2x$, which meets $y(0)=0$ and $y'(0)=0$. The series solution agrees with this formula on $[0,2]$, and its value $y_p(0)=\frac32-\frac{\tan2}{8}\approx1.773$ agrees with the sum above.

### Periodic driving force on a mass–spring system

Fourier series help find a particular solution when the driving force in a physical system is periodic. For an undamped mass–spring system,

$$
\mechanical{m}\frac{d^2\mechanical{x}}{d\signal{t}^2}
+\mechanical{k}\mechanical{x}
=\mechanical{f}(\signal{t}).
$$

In the example, $\mechanical{m}=\quantity{\frac1{16}}{slug}$ and $\mechanical{k}=\quantity{4}{lbf\,ft^{-1}}$. The natural angular frequency is therefore $\signal{\omega}_0=\sqrt{\mechanical{k}/\mechanical{m}}=\quantity{8}{rad\,s^{-1}}$. The force increases as $\mechanical{f}(\signal{t})=(\quantity{\pi}{lbf\,s^{-1}})\signal{t}$ for $0<\signal{t}<\quantity{1}{s}$. Fig. 5 shows its odd, periodic extension with half-period $\signal{L}=\quantity{1}{s}$. Because the force is odd, it has a Fourier sine series.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Sawtooth driving force.png|**Fig. 5** The driving force ramps from $-\pi$ to $\pi$ and repeats every two seconds.]]

The product of the odd force and the odd sine mode is even, so

$$
b_n
=\frac{1}{\signal{L}}\int_{-\signal{L}}^{\signal{L}}
\mechanical{f}(\signal{t})\sin\left(\frac{n\pi\signal{t}}{\signal{L}}\right)\,d\signal{t}
=\frac{2}{\signal{L}}\int_0^{\signal{L}}
\mechanical{f}(\signal{t})\sin\left(\frac{n\pi\signal{t}}{\signal{L}}\right)\,d\signal{t}.
$$

Use numerical time in seconds and force in pounds-force. Then $b_n$ reduces to $2\pi\int_0^1 t\sin(n\pi t)\,dt$. Integration by parts with $u=t$ and $dv=\sin(n\pi t)\,dt$ gives

$$
2\pi\int_0^1 t\sin(n\pi t)\,dt
=2\pi\left[-\frac{t}{n\pi}\cos(n\pi t)\right]_0^1
+\frac2n\int_0^1\cos(n\pi t)\,dt.
$$

### Fourier coefficients of the driving force

In the integration by parts, the term $\int_0^1\cos(n\pi t)\,dt$ is zero. The lower endpoint in $[-t\cos(n\pi t)/(n\pi)]_0^1$ is also zero because of the factor $t$. Only the upper endpoint remains, and $\cos(n\pi)=(-1)^n$ gives the force coefficient $b_n=2(-1)^{n+1}/n$ in pounds-force. Thus, in numerical time and force,

$$
f(t)=\sum_{n=1}^\infty\frac{2(-1)^{n+1}}{n}\sin(n\pi t)
$$

at all points where $f$ is continuous. At the jumps $t=\pm1,\pm3,\dots$, the series gives the mean value $0$.

```graph
bounds: [-0.45, 5.6, 4.35, -4.3]
height: 420
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[0, 0], [1, 3.14159]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line, def: [[1, -3.14159], [3, 3.14159]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line, def: [[3, -3.14159], [4, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:2*sin(PI*x), 0, 4], att: {strokeColor: '#9aa5b1', strokeWidth: 2}},
  {type: functiongraph, def: [f:2*sin(PI*x)-sin(2*PI*x)+2/3*sin(3*PI*x), 0, 4], att: {strokeColor: '#2a9d8f', strokeWidth: 2}},
  {type: functiongraph, def: [f:2*sin(PI*x)-sin(2*PI*x)+2/3*sin(3*PI*x)-2/4*sin(4*PI*x)+2/5*sin(5*PI*x)-2/6*sin(6*PI*x)+2/7*sin(7*PI*x)-2/8*sin(8*PI*x)+2/9*sin(9*PI*x)-2/10*sin(10*PI*x), 0, 4], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: text, def: [0.7, 4.95, 'N = 1'], att: {fixed: true, fontSize: 15, color: '#6b7680', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.4, 4.95, 'N = 3'], att: {fixed: true, fontSize: 15, color: '#2a9d8f', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.1, 4.95, 'N = 10'], att: {fixed: true, fontSize: 15, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.95, 4.95, 'sawtooth f(t)'], att: {fixed: true, fontSize: 15, color: '#222222', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.3, -0.45, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top', useMathJax: false}},
  {type: text, def: [0.05, 4.4, 'f (lbf)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 6** Partial sums of the sine series of the sawtooth force with $N=1$, $3$, and $10$ terms. The dashed lines show the exact force. The partial sums approach the ramps, but they overshoot near each jump.

### Trial solution for the forced oscillator

The oscillator equation in numerical units of feet, seconds, and pounds-force is

$$
\frac1{16}x''+4x
=\sum_{n=1}^\infty\frac{2(-1)^{n+1}}{n}\sin(n\pi t).
$$

The equation is linear, so each sine mode of the force produces its own response. Try a particular solution with the same sine modes. Its series and the differentiated series used in the substitution are

$$
\begin{aligned}
x_p(t)&=\sum_{n=1}^\infty B_n\sin(n\pi t),\\
x_p'(t)&=\sum_{n=1}^\infty n\pi B_n\cos(n\pi t),\\
x_p''(t)&=-\sum_{n=1}^\infty(n\pi)^2B_n\sin(n\pi t).
\end{aligned}
$$

The coefficients $B_n$ stay in each sum through the differentiation.

### Matching the oscillator's sine coefficients

Substitute the trial series into $\frac1{16}x_p''+4x_p=f(t)$, with $B_n$ inside each sum and a negative sign from the second derivative. Comparing the coefficients of $\sin(n\pi t)$ gives

$$
\left(4-\frac{n^2\pi^2}{16}\right)B_n
=\frac{2(-1)^{n+1}}n.
$$

Hence

$$
B_n=\frac{32(-1)^{n+1}}{n(64-n^2\pi^2)},\qquad
x_p(t)=\sum_{n=1}^\infty
\frac{32(-1)^{n+1}}{n(64-n^2\pi^2)}\sin(n\pi t).
$$

The denominators are nonzero for every positive integer $n$, because $n\pi=8$ has no integer solution.

**Which harmonic dominates?** The first coefficients are $B_1\approx0.591$, $B_2\approx-0.652$, $B_3\approx-0.430$, and $B_4\approx0.085$ (in feet). The force coefficients $b_n$ decrease as $1/n$, but $|B_2|\approx0.65$ is the largest response coefficient. The reason is the factor $64-n^2\pi^2$: the mode frequency $2\pi\approx\quantity{6.28}{rad\,s^{-1}}$ is the harmonic closest to the natural angular frequency $\signal{\omega}_0=\quantity{8}{rad\,s^{-1}}$, so the oscillator amplifies it most. If $\signal{\omega}_0$ were exactly equal to some $n\pi$, that mode would resonate and the method would fail.

**Check.** On $-1<t<1$ the force is $\pi t$. Direct undetermined coefficients give the odd, 2-periodic solution $x_p(t)=\frac{\pi}{4}\left(t-\frac{\sin 8t}{\sin 8}\right)$, which is zero at $t=\pm1$ so that the periodic extension is continuous. Its sine series is the series above.

```graph
bounds: [-0.45, 1.95, 4.35, -1.75]
height: 380
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:-32*sin(2*PI*x)/(2*(64-4*PI**2)), 0, 4], att: {strokeColor: '#e07a1f', strokeWidth: 1.8, dash: 2}},
  {type: functiongraph, def: [f:PI/4*((x-2*floor((x+1)/2))-sin(8*(x-2*floor((x+1)/2)))/sin(8)), 0, 4], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: text, def: [0.75, 1.68, 'particular response xₚ(t)'], att: {fixed: true, fontSize: 15, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.85, 1.68, 'n = 2 term only'], att: {fixed: true, fontSize: 15, color: '#e07a1f', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.3, -0.12, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top', useMathJax: false}},
  {type: text, def: [0.05, 1.5, 'x (ft)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 7** Particular response $x_p(t)$ of the oscillator to the sawtooth force, with the $n=2$ term $B_2\sin(2\pi t)$ for comparison. The $n=2$ mode is closest to the natural frequency and carries a large part of the response.

### Euler–Cauchy equation (practice problem)

For $y''+\frac1x y'+\frac{\lambda}{x^2}y=0$ with $x>0$, use the substitution $x=e^t$. The chain rule gives

$$
\frac{dy}{dx}=\frac1x\frac{dy}{dt},\qquad
\frac{d^2y}{dx^2}=\frac1{x^2}\left(\frac{d^2y}{dt^2}-\frac{dy}{dt}\right).
$$

Substitution gives $\frac1{x^2}\left(y_{tt}-y_t+y_t+\lambda y\right)=0$, so

$$
y_{tt}+\lambda y=0.
$$

The variable coefficients disappear. For $\lambda>0$, the solution is $y=c_1\cos(\sqrt\lambda\,t)+c_2\sin(\sqrt\lambda\,t)=c_1\cos(\sqrt\lambda\ln x)+c_2\sin(\sqrt\lambda\ln x)$.

## The Laplace-transform method

### Why a new method

The earlier methods include separation of variables, integrating factors, variation of parameters, undetermined coefficients, power series, and Fourier series. The Laplace transform gives another method for an oscillator

$$
\mechanical{m}\ddot{\mechanical{x}}+
\mechanical{b}\dot{\mechanical{x}}+
\mechanical{k}\mechanical{x}
=\mechanical{f}(\signal{t})
$$

with discontinuous forcing. The earlier methods are difficult to apply directly across a jump, because the solution must be found piece by piece and joined at each jump. A sawtooth is an example of a discontinuous input.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Discontinuous sawtooth.png|**Fig. 8** A ramp rises and resets abruptly at the end of each cycle.]]

### How the Laplace transform solves a linear equation

The method has three steps:

1. Apply $\mathcal L$ to the differential equation for $y(t)$. This gives an algebraic equation for $Y(s)=\mathcal L\{y\}(s)$. The initial values enter at this step.
2. Solve the algebraic equation for $Y(s)$.
3. Use $\mathcal L^{-1}\{Y\}$ to recover $y(t)$.

The transform of $f$ is

$$
\mathcal L\{f\}(s)=\int_0^\infty e^{-st}f(t)\,dt
$$

for values of $s$ for which the integral converges. Here $s$ is real and positive.

### Analogy with a generating function

The power series $A(x)=\sum_{n=0}^\infty a(n)x^n$ associates a function with a sequence $a(n)$. For $a(n)=1/n!$ this gives $e^x$. For $a(n)=1$ it gives $1/(1-x)$ on $|x|<1$.

A continuous analogue replaces the discrete index $n$ by $t$ and the sum by the integral $\int_0^\infty a(t)x^t\,dt$. A Riemann sum, $\int_a^b f(x)\,dx=\lim_{N\to\infty}\sum_{j=1}^{N} f(x_j^*)\,\Delta x$, makes the same passage from a sum to an integral.

For the continuous analogue $A(x)=\int_0^\infty a(t)x^t\,dt$, choose $0<x<1$. Then $\ln x<0$. Set $s=-\ln x>0$ and use $x^t=e^{t\ln x}=e^{-st}$ to get

$$
A(e^{-s})=\int_0^\infty a(t)e^{-st}\,dt.
$$

The decaying kernel helps the integral converge, but convergence also depends on the growth of $a(t)$. Rename $a(t)$ as $f(t)$ to get the Laplace transform.

The transform maps a function of $t$ to a function $F(s)$ of the transform variable. Ordinary differentiation is different: it produces $f'(t)$ or $f''(t)$, which are still functions of $t$.

### Linearity and the transform of the constant function

Where the integrals converge, additivity follows from

$$
\mathcal L\{f+g\}(s)
=\int_0^\infty (f(t)+g(t))e^{-st}\,dt
=\mathcal L\{f\}(s)+\mathcal L\{g\}(s).
$$

Constants can also move outside the integral, so $\mathcal L$ is linear. For $s>0$,

$$
\mathcal L\{1\}(s)=\int_0^\infty e^{-st}\,dt
=\left[-\frac{1}{s}e^{-st}\right]_0^\infty
=-\frac1s(0-1)=\frac1s.
$$

By linearity, a constant $c$ has the transform $\mathcal L\{c\}(s)=c/s$ for $s>0$.

### Powers of $t$

For $f(t)=t$, integrate by parts with $u=t$ and $dv=e^{-st}\,dt$:

$$
\begin{aligned}
\mathcal L\{t\}(s)
&=\int_0^\infty te^{-st}\,dt\\
&=\lim_{b\to\infty}\left[-\frac{t}{s}e^{-st}-\frac{1}{s^2}e^{-st}\right]_0^b
=\frac{1}{s^2}.
\end{aligned}
$$

For $s>0$, both $e^{-sb}$ and $be^{-sb}$ go to zero as $b\to\infty$. More generally, for integers $n\ge1$, integration by parts gives

$$
\mathcal L\{t^n\}(s)
=\frac{n}{s}\mathcal L\{t^{n-1}\}(s)
=\frac{n(n-1)}{s^2}\mathcal L\{t^{n-2}\}(s)\quad(n\ge2).
$$

Continue down to $\mathcal L\{1\}$ to get $\mathcal L\{t^n\}(s)=n!/s^{n+1}$ for all integers $n\ge0$. You can therefore transform a polynomial $a_0+a_1t+\cdots+a_nt^n$ term by term.

### Conditions for existence

The transform is a sum over $f(t)e^{-st}$, in the same way as $\sum_{n=0}^\infty f(n)x^n$ is a sum over a sequence, with $x=e^{-s}$. The integral uses only $t\ge0$, so only the positive-time part of $f$ matters for the one-sided transform.

Two conditions together are sufficient for the Laplace transform to exist for all sufficiently large real $s$:

1. The function $f$ is continuous or piecewise continuous on every finite interval $[0,B]$.
2. $f$ is of **exponential order**: there are constants $M>0$, $c$, and $T>0$ such that $|f(t)|\le Me^{ct}$ for all $t>T$.

Then the Laplace integral converges absolutely for real $s>c$. Intuitively, the factor $e^{-st}$ must decay faster than $f$ can grow. For $t^n$, the bound holds for every $c>0$, so the power examples converge for all $s>0$.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Exponential order.png|**Fig. 9** A function that grows more slowly than an exponential after some time can satisfy the exponential-order bound.]]

The conditions are sufficient, not necessary. In contrast, $f(t)=1/t^2$ has a divergent Laplace integral, because it is not integrable near $t=0$.

### Exponential, cosine, and sine

For a constant $a$ and $s\ne a$,

$$
\mathcal L\{e^{at}\}(s)
=\int_0^\infty e^{(a-s)t}\,dt
=\lim_{B\to\infty}\frac{e^{(a-s)B}-1}{a-s}.
$$

For real $s>a$, the exponential term at the upper limit goes to zero, which gives $\mathcal L\{e^{at}\}(s)=1/(s-a)$.

Euler's identity $e^{i\theta}=\cos\theta+i\sin\theta$ gives $\cos(at)=(e^{iat}+e^{-iat})/2$. For real $a$ and $s>0$, the exponential result with $a$ replaced by $\pm ia$ gives

$$
\mathcal L\{\cos(at)\}(s)
=\frac12\left(\frac{1}{s-ia}+\frac{1}{s+ia}\right)
=\frac{s}{s^2+a^2}.
$$

In the same way, the sine transform is $\mathcal L\{\sin(at)\}(s)=a/(s^2+a^2)$.

### A function that jumps at $t=1$

Let $f(t)=1$ on $0\le t<1$ and $f(t)=2$ on $t\ge1$. Split the transform integral at the jump. For $s>0$,

$$
\begin{aligned}
\mathcal L\{f\}(s)
&=\int_0^1 e^{-st}\,dt+\int_1^\infty 2e^{-st}\,dt\\
&=\frac{1-e^{-s}}{s}+\frac{2e^{-s}}s
=\frac{1+e^{-s}}s.
\end{aligned}
$$

The jump causes no difficulty: it only splits the integral. The factor $e^{-s}$ records the time $t=1$ of the jump.

### Shift in the transform variable

Suppose $\mathcal L\{f\}(s)=F(s)$. Wherever the integral on the right converges,

$$
\mathcal L\{e^{at}f(t)\}(s)
=\int_0^\infty e^{-st}e^{at}f(t)\,dt
=\int_0^\infty e^{-(s-a)t}f(t)\,dt
=F(s-a).
$$

Multiplication by $e^{at}$ in time is a shift by $a$ in $s$. For example, $\mathcal L\{e^{at}t^2\}(s)=2!/(s-a)^3$.

### Inverse Laplace transform

Given $F(s)$, find a function $f(t)$ such that

$$
\mathcal L\{f\}(s)=\int_0^\infty f(t)e^{-st}\,dt=F(s).
$$

Write this function as $f(t)=\mathcal L^{-1}\{F(s)\}(t)$. In practice, read the table of transform pairs backward:

$$
\mathcal L^{-1}\left\{\frac{c}{s}\right\}=c,\qquad
\mathcal L^{-1}\left\{\frac{n!}{s^{n+1}}\right\}=t^n.
$$

For example, $10/s^3=5\cdot2!/s^{2+1}$, so $\mathcal L^{-1}\{10/s^3\}=5t^2$. Also, $s+10=s-(-10)$, which gives

$$
\mathcal L^{-1}\left\{\frac1{s+10}\right\}=e^{-10t}.
$$

Since $3=(\sqrt3)^2$, the cosine pair gives

$$
\mathcal L^{-1}\left\{\frac{s}{s^2+3}\right\}=\cos(\sqrt3\,t).
$$

More methods are in [[Invert Laplace transforms]].

### Transform of a first derivative

Consider $ay'+by=f(t)$ with $y(0)=y_0$, where $a,b$ are real constants and $a\ne0$. Set $Y(s)=\mathcal L\{y\}(s)$ and $F(s)=\mathcal L\{f\}(s)$. The transform gives $a\mathcal L\{y'\}+bY=F$.

To transform the derivative, integrate by parts with $u=e^{-st}$ and $dv=y'(t)\,dt$. Then $du=-se^{-st}\,dt$ and $v=y(t)$, so

$$
\mathcal L\{y'\}(s)
=\left[e^{-st}y(t)\right]_0^\infty
+s\int_0^\infty e^{-st}y(t)\,dt.
$$

For $s$ large enough that $e^{-st}y(t)\to0$ at infinity, the boundary term is $-y_0$. Therefore

$$
\mathcal L\{y'\}(s)=sY(s)-y_0.
$$

This is the key property: differentiation in $t$ becomes multiplication by $s$, and the initial value appears automatically. Substitution gives $(as+b)Y(s)-ay_0=F(s)$, hence

$$
Y(s)=\frac{F(s)+ay_0}{as+b}.
$$

### A first-order initial-value problem

To recover $y(t)$ from $Y(s)$, apply the inverse transform. For $y'+6y=e^{4t}$, $y(0)=2$, the transformed equation is

$$
-2+sY(s)+6Y(s)=\frac1{s-4},\qquad s>4.
$$

Solve for $Y$ and split it into partial fractions:

$$
Y(s)=\frac{2s-7}{(s-4)(s+6)}
=\frac{A}{s-4}+\frac{B}{s+6}.
$$

Matching the numerator gives $A+B=2$ and $6A-4B=-7$. Substitute $A=2-B$ to get $-10B=-19$, hence $B=19/10$ and $A=1/10$. Invert term by term:

$$
y(t)=\frac1{10}e^{4t}+\frac{19}{10}e^{-6t}.
$$

Check: $y(0)=\frac1{10}+\frac{19}{10}=2$. The same example appears in compact form in [[Solve equations with Laplace transforms]].

### Second-order initial-value problems

For $ay''+by'+cy=f(t)$ with $y(0)=y_0$ and $y'(0)=v_0$, the transform gives

$$
a\mathcal L\{y''\}+b\bigl(sY(s)-y_0\bigr)+cY(s)=F(s).
$$

The remaining ingredient is the transform of $y''$.

### Laplace transform of higher derivatives

Integrate by parts with $u=e^{-st}$ and $dv=y''(t)\,dt$:

$$
\mathcal L\{y''\}
=\left[e^{-st}y'(t)\right]_0^\infty+s\mathcal L\{y'\}
=-v_0+s(sY-y_0)
=s^2Y-sy_0-v_0.
$$

Thus the equation $ay''+by'+cy=f(t)$ with the given initial data gives

$$
(as^2+bs+c)Y=F+(as+b)y_0+av_0,\qquad
Y(s)=\frac{F(s)+(as+b)y_0+av_0}{as^2+bs+c}.
$$

In the same way, $\mathcal L\{y'''\}=s\mathcal L\{y''\}-y''(0)$. Repeat this step to get

$$
\mathcal L\{y^{(n)}\}(s)
=s^nY(s)-\sum_{j=0}^{n-1}s^{n-1-j}y^{(j)}(0).
$$

### Polynomial forcing

Solve $y''-y'=2t$, $y(0)=1$, $y'(0)=-2$. The transform gives $(s^2-s)Y=2/s^2+(s-1)-2$. The numerator factors as $s^3-3s^2+2=(s-1)(s^2-2s-2)$, so the transformed solution simplifies:

$$
Y(s)
=\frac{2/s^2+(s-1)-2}{s^2-s}
=\frac{s^3-3s^2+2}{s^2(s^2-s)}
=\frac{s^2-2s-2}{s^3}
=\frac1s-\frac2{s^2}-\frac2{s^3}.
$$

Inverting gives $y(t)=1-2t-t^2$. Check: $y(0)=1$, $y'(0)=-2$, and $y''-y'=-2-(-2-2t)=2t$.

### Summary of the method

Transform the differential equation to get an algebraic equation for $Y(s)=\int_0^\infty y(t)e^{-st}\,dt$. Solve for $Y(s)$, split it into partial fractions, and invert each term with the table of transform pairs to recover $y(t)$. The next example shows all steps for a second-order equation.

### Example: $y''-2y'+5y=8e^t$

Solve $y''-2y'+5y=8e^t$ with $y(0)=1$ and $y'(0)=2$. Linearity and the exponential pair give

$$
\mathcal L\{y''\}-2\mathcal L\{y'\}+5Y(s)=\frac8{s-1},\qquad s>1.
$$

Recall

$$
\begin{aligned}
\mathcal L\{y'\}&=sY-y(0),\\
\mathcal L\{y''\}&=s^2Y-sy(0)-y'(0),\\
\mathcal L\{y^{(n)}\}
&=s^nY-s^{n-1}y(0)-s^{n-2}y'(0)-\cdots-y^{(n-1)}(0).
\end{aligned}
$$

Substitute the first and second derivative formulas and collect the terms in $Y$:

$$
(s^2-2s+5)Y(s)=s y(0)+y'(0)-2y(0)+\frac8{s-1}.
$$

With $y(0)=1$ and $y'(0)=2$, the constant terms $+2$ and $-2$ cancel, which leaves

$$
(s^2-2s+5)Y(s)=s+\frac8{s-1},\qquad
Y(s)=\frac{s^2-s+8}{(s-1)(s^2-2s+5)}.
$$

The quadratic $s^2-2s+5$ has no real roots, so the partial fractions keep it as one factor:

$$
Y(s)=\frac{A}{s-1}+\frac{Bs+C}{s^2-2s+5}.
$$

Multiply by the common denominator. Then evaluate at convenient values of $s$:

- At $s=1$: $8=4A$, so $A=2$.
- At $s=0$: $Y(0)=8/(-5)$, so $-8/5=-2+C/5$ and $C=2$.
- At $s=2$: $Y(2)=10/5=2$, so $2=2+(2B+2)/5$ and $B=-1$.

Thus

$$
Y(s)=\frac{2}{s-1}+\frac{-s+2}{s^2-2s+5}.
$$

The inverse of the first term is $2e^t$. The second term needs one more step.

### Inverting the shifted quadratic

For $s>a$ and real $a,b$, the shift rule applied to the sine and cosine pairs gives

$$
\mathcal L\{e^{at}\sin(bt)\}(s)=\frac{b}{(s-a)^2+b^2},\qquad
\mathcal L\{e^{at}\cos(bt)\}(s)=\frac{s-a}{(s-a)^2+b^2}.
$$

Complete the square, $s^2-2s+5=(s-1)^2+2^2$, in the remaining term of the example $y''-2y'+5y=8e^t$. Then write the numerator in terms of $s-1$:

$$
\frac{-s+2}{s^2-2s+5}
=-\frac{s-1}{(s-1)^2+2^2}+\frac12\cdot\frac{2}{(s-1)^2+2^2}.
$$

The factor $\frac12$ is necessary, because the sine pair has the numerator $b=2$. With $a=1$ and $b=2$, the solution is

$$
y(t)=2e^t-e^t\cos(2t)+\frac12e^t\sin(2t).
$$

Check: $y(0)=2-1=1$ and $y'(0)=2-1+1=2$.

### Shifting the starting time to zero

The one-sided transform needs initial values at $t=0$. If the initial conditions are given at $t=6$, set $\xi=t-6$ and $u(\xi)=y(\xi+6)$. Then $t=\xi+6$, $dt=d\xi$, and the derivatives with respect to $\xi$ are the same as the derivatives with respect to $t$ at $t=\xi+6$.

With the shifted forcing $8e^{t-6}=8e^\xi$, the problem

$$
y''-2y'+5y=8e^{t-6},\qquad y(6)=1,\qquad y'(6)=2
$$

becomes $u''-2u'+5u=8e^\xi$ with $u(0)=1$ and $u'(0)=2$. This is exactly the example $y''-2y'+5y=8e^t$ in the new variable. Hence $y(t)=u(t-6)=2e^{t-6}-e^{t-6}\cos(2(t-6))+\frac12e^{t-6}\sin(2(t-6))$.

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

> [!note]
> Corrections to the handwritten source: In the sawtooth coefficients, the first calculation keeps a nonzero lower-endpoint term; the corrected calculation gives $b_n=2(-1)^{n+1}/n$. In the first-order example, one intermediate fraction shows $s-6$ instead of $s+6$. In the example $y''-2y'+5y=8e^t$, one intermediate line shows a plus sign inside the square $(s-1)^2$, and the boxed solution omits the factor $\frac12$ on the sine term. In the time-shift example, the boxed line shows $u(0)=0$, but the stated data give $u(0)=y(6)=1$.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the vibrating body, given in slugs in the sawtooth example. |
| $\mechanical{x}$ | $\unit{m}$ | Displacement | Position relative to equilibrium in the oscillator, given in feet in the sawtooth example. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Proportionality between displacement and restoring force. |
| $\signal{t}$ | $\unit{s}$ | Time | Independent variable of the forced oscillator. |
| $\mechanical{f}(\signal{t})$ | $\unit{N}$ | Driving force | Time-dependent input to the oscillator, given in pounds-force in the sawtooth example. |
| $\signal{L}$ | $\unit{s}$ | Half-period | Half the time between successive repeats of the sawtooth force. |
| $\signal{\omega}_0$ | $\unit{rad\,s^{-1}}$ | Natural angular frequency | Angular frequency $\sqrt{\mechanical{k}/\mechanical{m}}$ of the free, undamped oscillator. |
| $\mechanical{b}$ | $\unit{N\,s\,m^{-1}}$ | Viscous damping coefficient | Coefficient of velocity in the damped oscillator equation. |

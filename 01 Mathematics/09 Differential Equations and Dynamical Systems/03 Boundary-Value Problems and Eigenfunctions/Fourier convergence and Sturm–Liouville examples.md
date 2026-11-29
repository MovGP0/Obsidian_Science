---
title: "Fourier convergence and Sturm–Liouville examples"
---

> [!TLDR]
> A Fourier series of a piecewise smooth function converges to the function at continuity points and to the midpoint at jumps, with a Gibbs overshoot of about $9\%$ of the jump in every partial sum. Parity simplifies the coefficients, and the self-adjoint (Sturm–Liouville) form $(py')'+(q+\lambda r)y=0$ gives real eigenvalues and eigenfunctions orthogonal with weight $r$.

The first part of this note answers two practical questions about Fourier series: where does the series converge, and how can symmetry save work in computing the coefficients? The second part explains why sines and cosines are orthogonal in the first place. They are eigenfunctions of a self-adjoint operator, the function analogue of a symmetric (Hermitian) matrix. Every equation that can be put into Sturm–Liouville form has eigenfunctions with the same property, possibly with a weight. The basic eigenvalue problems and the coefficient formulas are in [[Endpoint eigenvalues and Fourier orthogonality]].

## Convergence of Fourier series

### Convergence theorem

Suppose $f$ and $f'$ are piecewise continuous on $[-L,L]$, and extend $f$ periodically with period $2L$. Then its Fourier series converges at every point. At a continuity point it converges to $f(x)$. At a discontinuity it converges to the average of the one-sided limits,

$$
\frac{f(x^+)+f(x^-)}{2},
\qquad
f(x^+)=\lim_{h\to0^+}f(x+h),\qquad
f(x^-)=\lim_{h\to0^+}f(x-h).
$$

At an endpoint of $[-L,L]$, use the limits of the periodic extension.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Fourier midpoint.png|**Fig. 2** The marked midpoint averages the left- and right-hand limits at a jump.]]

A continuous function is piecewise continuous. A piecewise continuous function can also have finitely many jumps between its continuous pieces, for example a step function.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Piecewise continuous function.png|**Fig. 3** A piecewise continuous function on $[a,b]$ with breakpoints $x_1$, $x_2$, and $x_3$.]]

### Example: a step function

On one period let $f(x)=0$ for $-\pi\le x<0$ and $f(x)=1$ for $0<x\le\pi$. The left and right limits at zero are $0$ and $1$, respectively, so the Fourier series converges to $1/2$ at zero. It converges to the given function at continuity points. For the periodic extension, the same midpoint rule applies at every integer multiple of $\pi$.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Periodic step function.png|**Fig. 4** The step rises from zero to one at the origin, where its Fourier series takes the value $1/2$.]]

Here $L=\pi$. The coefficients are

$$
a_0=\frac1\pi\int_0^\pi1\,dx=1,\qquad
a_n=\frac1\pi\int_0^\pi\cos(nx)\,dx=0,\qquad
b_n=\frac1\pi\int_0^\pi\sin(nx)\,dx=\frac{1-\cos(n\pi)}{n\pi}.
$$

Since $\cos(n\pi)=(-1)^n$, $b_n=0$ for even $n$ and $b_n=2/(n\pi)$ for odd $n$. The series is

$$
\frac12+\sum_{n=1}^\infty\frac{1+(-1)^{n+1}}{n\pi}\sin(nx)
=\frac12+\frac2\pi\left(\sin x+\frac{\sin3x}{3}+\frac{\sin5x}{5}+\cdots\right).
$$

At $x=0$, all sine terms vanish, so the series gives exactly $1/2$, as the theorem predicts. Only the odd sines appear because $f-\frac12$ is an odd function.

### The Gibbs phenomenon

The theorem describes the limit at each fixed point. It does not say that the partial sums approach $f$ uniformly. Near a jump, every partial sum overshoots: the maximum of the partial sum near $x=0^+$ tends to

$$
\frac12+\frac1\pi\int_0^\pi\frac{\sin t}{t}\,dt\approx1.0895,
$$

which exceeds the upper value $1$ by about $9\%$ of the jump. As $N$ grows, the overshoot moves closer to the jump and becomes narrower, but its height does not decrease.

The two statements do not contradict each other. Fix any $x>0$. For large $N$ the overshoot peak, near $x\approx\pi/N$, has moved to the left of $x$, and the partial sums at $x$ approach $1$. So the series converges at every point, but no single partial sum is close to $f$ on a whole neighborhood of the jump.

```graph
bounds: [-3.75, 1.42, 3.75, -0.32]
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
  {type: line, def: [[-3.1416, 0], [0, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[0, 1], [3.1416, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:0.5+0.636620*sin(1*x), -3.1416, 3.1416], att: {strokeColor: '#2a9d8f', strokeWidth: 2, fixed: true}},
  {type: functiongraph, def: [f:0.5+0.636620*sin(1*x)+0.212207*sin(3*x)+0.127324*sin(5*x), -3.1416, 3.1416], att: {strokeColor: '#e9a03b', strokeWidth: 2, fixed: true}},
  {type: functiongraph, def: [f:0.5+0.636620*sin(1*x)+0.212207*sin(3*x)+0.127324*sin(5*x)+0.090946*sin(7*x)+0.070736*sin(9*x)+0.057875*sin(11*x)+0.048971*sin(13*x)+0.042441*sin(15*x)+0.037448*sin(17*x)+0.033506*sin(19*x)+0.030315*sin(21*x)+0.027679*sin(23*x)+0.025465*sin(25*x), -3.1416, 3.1416], att: {strokeColor: '#d1495b', strokeWidth: 2, fixed: true}},
  {type: line, def: [[-3.6, 1.0895], [3.6, 1.0895]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.2, dash: 2, fixed: true}},
  {type: point, def: [0, 0.5], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: text, def: [0.12, 0.5, '1/2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [-3.6, 1.17, 'overshoot ≈ 1.09'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#555555'}},
  {type: text, def: [-2.5, 0.85, 'N = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [-2.5, 0.72, 'N = 5'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#e9a03b'}},
  {type: text, def: [-2.5, 0.59, 'N = 25'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b'}},
  {type: text, def: [3.62, -0.05, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-3.1416, -0.06, '−π'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [3.1416, -0.06, 'π'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}}
]
```

**Fig. 5** The step function (black) and its Fourier partial sums $\frac12+\sum_{n\le N,\ n\text{ odd}}\frac{2}{n\pi}\sin(nx)$ for $N=1,5,25$. All partial sums pass through the midpoint $1/2$ at $x=0$. The overshoot next to the jump stays near $1.09$ (dashed line) as $N$ increases.

```manim
const { Axes, Line, DashedLine, Text, Dot, Create, FadeIn, Transform } = manim;

// Partial sums of the step function: 1/2 + sum over odd n <= N of 2/(n pi) sin(n x).
const axes = new Axes({
  xRange: [-Math.PI, Math.PI, Math.PI / 2], yRange: [-0.25, 1.25, 0.25], xLength: 10, yLength: 5.2,
  axisConfig: { includeNumbers: false },
}).shift([0, -0.4, 0]);
const S = (N) => (x) => {
  let s = 0.5;
  for (let n = 1; n <= N; n += 2) s += (2 / (n * Math.PI)) * Math.sin(n * x);
  return s;
};
const stepL = new Line({ start: axes.c2p(-Math.PI, 0), end: axes.c2p(0, 0), color: '#888888', strokeWidth: 3 });
const stepR = new Line({ start: axes.c2p(0, 1), end: axes.c2p(Math.PI, 1), color: '#888888', strokeWidth: 3 });
const peak = new DashedLine({ start: axes.c2p(-Math.PI, 1.0895), end: axes.c2p(Math.PI, 1.0895), color: '#83c167', strokeWidth: 2 });
const peakLab = new Text({ text: 'overshoot height 1.09', fontSize: 22, color: '#83c167' }).moveTo(axes.c2p(-1.75, 1.2));
const mid = new Dot({ point: axes.c2p(0, 0.5), radius: 0.08, color: '#58c4dd' });
const midLab = new Text({ text: 'value 1/2 at the jump', fontSize: 22, color: '#58c4dd' }).moveTo(axes.c2p(-1.45, 0.5));
scene.add(axes, stepL, stepR);

const plotN = (N) => axes.plot(S(N), { xRange: [-Math.PI, Math.PI], numSamples: 900, color: '#fc6255', strokeWidth: 3 });
const label = (N) => new Text({ text: 'N = ' + N, fontSize: 30, color: '#fc6255' }).moveTo(axes.c2p(1.6, 0.25));

let curve = plotN(1);
let lab = label(1);
await scene.play(new Create(curve, { duration: 1.2 }), new FadeIn(lab, { duration: 1.2 }));
await scene.play(new FadeIn(mid, { duration: 0.6 }), new FadeIn(midLab, { duration: 0.6 }));
await scene.wait(0.4);

const Ns = [3, 5, 7, 9, 13, 19, 27, 39, 55];
for (const N of Ns) {
  await scene.play(new Transform(curve, plotN(N), { duration: 0.8 }), new Transform(lab, label(N), { duration: 0.8 }));
  if (N === 9) {
    await scene.play(new Create(peak, { duration: 0.8 }), new FadeIn(peakLab, { duration: 0.8 }));
  }
}
await scene.wait(2);
```

**Fig. 6** The odd harmonics are added one at a time. The partial sum fits the step better away from the jump, and the overshoot spike becomes narrower, but its height stays at about $1.09$.

### Example: piecewise constant and linear function

Find the Fourier series of

$$
f(x)=\begin{cases}
1,&-1<x<0,\\
x,&0\le x<1.
\end{cases}
$$

Here $L=1$. The coefficients are

$$
a_0=\int_{-1}^01\,dx+\int_0^1x\,dx=\frac32,\qquad a_n=\frac{(-1)^n-1}{(n\pi)^2},\qquad b_n=-\frac{1}{n\pi}.
$$

For $a_n$ and $b_n$, the constant piece contributes $\int_{-1}^0\cos(n\pi x)\,dx=0$ and $\int_{-1}^0\sin(n\pi x)\,dx=\bigl((-1)^n-1\bigr)/(n\pi)$, and the linear piece is integrated by parts. The series is

$$
f(x)\sim\frac34+\sum_{n=1}^\infty\left[\frac{(-1)^n-1}{(n\pi)^2}\cos(n\pi x)-\frac{1}{n\pi}\sin(n\pi x)\right].
$$

By the theorem, it converges to $f(x)$ inside each piece, to $\frac12(1+0)=\frac12$ at $x=0$, and to $\frac12(1+1)=1$ at $x=\pm1$, where $f(1^-)=1$ and the periodic extension gives $f(-1^+)=1$. There is no jump at $x=\pm1$.

## Even and odd functions

An even function satisfies $f(-x)=f(x)$. Its graph is symmetric about the vertical axis, and $\int_{-L}^L f(x)\,dx=2\int_0^L f(x)\,dx$. An odd function satisfies $f(-x)=-f(x)$ and integrates to zero on $[-L,L]$. Products follow sign rules: even times even and odd times odd are even, and even times odd is odd.

Since $\cos$ is even and $\sin$ is odd:

- For even $f$, $f(x)\sin(n\pi x/L)$ is odd, so every $b_n=0$. A cosine series remains, with a possible constant term, and $a_n=\frac2L\int_0^Lf(x)\cos(n\pi x/L)\,dx$.
- For odd $f$, $f(x)\cos(n\pi x/L)$ is odd, so every $a_n=0$, including $a_0$. A sine series remains, with $b_n=\frac2L\int_0^Lf(x)\sin(n\pi x/L)\,dx$.

### Example 1: $f(x)=|x|$ on $[-\pi,\pi]$

The V-shaped graph is symmetric about the vertical axis, so use a cosine series. Its constant coefficient is

$$
a_0=\frac1\pi\int_{-\pi}^{\pi}|x|\,dx
=\frac2\pi\int_0^\pi x\,dx
=\pi.
$$

For $n\ge1$, parity and integration by parts give

$$
a_n=\frac1\pi\int_{-\pi}^{\pi}|x|\cos(nx)\,dx
=\frac2\pi\int_0^\pi x\cos(nx)\,dx
=\frac{2}{n^2\pi}\bigl((-1)^n-1\bigr).
$$

Therefore

$$
|x|=\frac{\pi}{2}
+\sum_{n=1}^\infty \frac{2\bigl((-1)^n-1\bigr)}{n^2\pi}\cos(nx),
\qquad -\pi\le x\le\pi.
$$

Only odd $n$ contribute, with $a_n=-4/(n^2\pi)$. The coefficients decay like $1/n^2$, faster than the $1/n$ of the step function, because the periodic extension of $|x|$ is continuous. The equality holds on the closed interval for the same reason.

### Example 2: $f(x)=5-|x|$ on $[-2,2]$

Let

$$
f(x)=\begin{cases}
x+5,&-2<x<0,\\
-x+5,&0\le x\le2.
\end{cases}
$$

Replacing $x$ by $-x$ interchanges the two expressions on the interior of the interval, so $f(-x)=f(x)$. Equivalently, $f(x)=5-|x|$. Its Fourier series therefore uses cosine modes, and $b_n=0$. With $L=2$,

$$
a_0=\frac22\int_0^2(5-x)\,dx=10-2=8.
$$

For $n\ge1$, the constant $5$ contributes $5\int_0^2\cos(n\pi x/2)\,dx=0$, and integration by parts gives $\int_0^2x\cos(n\pi x/2)\,dx=4\bigl((-1)^n-1\bigr)/(n\pi)^2$. Hence

$$
a_n=-\frac{4\bigl((-1)^n-1\bigr)}{n^2\pi^2}
=\begin{cases}\dfrac{8}{n^2\pi^2},&n\text{ odd},\\[1ex]0,&n\text{ even},\end{cases}
\qquad
5-|x|=4+\sum_{n\text{ odd}}\frac{8}{n^2\pi^2}\cos\left(\frac{n\pi x}{2}\right).
$$

### Example 3: $f(x)=6-|x|$ on $[-2,2]$

Let

$$
f(x)=\begin{cases}
x+6,&-2<x<0,\\
-x+6,&0\le x<2.
\end{cases}
$$

The function is even and $L=2$. The series starts with the constant $a_0/2$, followed by the modes $a_n\cos(n\pi x/2)+b_n\sin(n\pi x/2)$ for $n\ge1$. By parity, all $b_n=0$. Adding a constant changes only $a_0$: the constant integrates to zero against every $\cos(n\pi x/2)$ with $n\ge1$. So $a_n$ is the same as in Example 2, and $a_0=\int_0^2(6-x)\,dx=10$, giving the constant term $5$.

### Orthogonality and norms

Let $S=\{1,\cos(2015x),\sin(2015x)\}$ on $[-\pi,\pi]$. To show orthogonality, evaluate the pairwise inner products. For example,

$$
\langle 1,\cos(2015x)\rangle
=2\int_0^\pi\cos(2015x)\,dx
=2\left[\frac{\sin(2015x)}{2015}\right]_0^\pi=0.
$$

The other two products, $\langle1,\sin(2015x)\rangle$ and $\langle\sin(2015x),\cos(2015x)\rangle$, have odd integrands and integrate to zero over the symmetric interval.

The norm on $[a,b]$ is $\|f\|_{[a,b]}=\sqrt{\int_a^b f(x)^2\,dx}$. For real functions,

$$
\langle f+g,f+g\rangle
=\langle f,f\rangle+2\langle f,g\rangle+\langle g,g\rangle.
$$

Taking $f(x)=\sin(2015x)$ and $g(x)=\cos(2015x)$ removes the cross term by orthogonality, so $\|f+g\|^2=\|f\|^2+\|g\|^2=\pi+\pi=2\pi$. This is the Pythagorean theorem for functions.

## Sturm–Liouville problems (Section 11.4)

### Self-adjoint form

The earlier problems for $y''+\lambda y=0$, with either both values or both derivatives zero, are special cases of the equation in self-adjoint form

$$
\bigl(p(x)y'\bigr)'+\bigl(q(x)+\lambda r(x)\bigr)y=0.
$$

Here $\lambda$ is the eigenvalue parameter and $r$ is called the weight. Separated homogeneous boundary conditions at $a$ and $b$ have the form

$$
\alpha_1y(a)+\beta_1y'(a)=0,\qquad
\alpha_2y(b)+\beta_2y'(b)=0,
$$

with $(\alpha_i,\beta_i)\ne(0,0)$. Expanding the derivative identifies $a_2=p$, $a_1=p'$, and $a_0=q+\lambda r$ in the second-order form $a_2y''+a_1y'+a_0y=0$. So an equation is already in self-adjoint form exactly when the coefficient of $y'$ is the derivative of the coefficient of $y''$.

Define the operator $L y=(py')'+qy$. Then the equation reads $Ly=-\lambda ry$. With the boundary conditions, integration by parts twice gives $\langle Lu,v\rangle=\langle u,Lv\rangle$: $L$ is self-adjoint, like a symmetric matrix $A=A^{\mathsf T}$ (or a Hermitian matrix $A=A^\dagger=\overline{A}^{\mathsf T}$). Symmetric matrices have real eigenvalues and orthogonal eigenvectors, and the properties below are the same statements for $L$.

### Putting an equation in self-adjoint form

Consider

$$
a(x)y''+b(x)y'+[c(x)+\lambda d(x)]y=0,
$$

or $L_\lambda y=0$ with $L_\lambda=a\,\frac{d^2}{dx^2}+b\,\frac{d}{dx}+(c+\lambda d)$.

If $a'=b$, then $ay''+by'=(ay')'$, and the equation is already in the required form with $p=a$.

If $a'\ne b$, first divide by $a$ on an interval where it is nonzero:

$$
y''+\frac ba y'+\left(\frac ca+\lambda\frac da\right)y=0.
$$

Then multiply by an integrating factor, as for a first-order linear equation $y'+P(t)y=f(t)$, where $I=e^{\int P(t)\,dt}$. Here the factor is $p=e^{\int(b/a)\,dx}$. Since $p'=(b/a)p$, the derivative terms combine as $py''+p'y'=(py')'$. The resulting coefficients are

$$
p(x)=\exp\left(\int\frac{b(x)}{a(x)}\,dx\right)>0,\qquad
q(x)=\frac{c(x)}{a(x)}p(x),\qquad
r(x)=\frac{d(x)}{a(x)}p(x).
$$

The equation is then $(py')'+qy=-\lambda ry$, with the eigenvalue parameter separated from the operator $(py')'+qy$.

### Regular problems and their properties

On a finite interval $[a,b]$, the problem is **regular** if $p,p',q,r$ are continuous and $p>0$, $r>0$ on all of $[a,b]$, and the boundary conditions are separated. For $y''+\lambda y=0$ on $[0,L]$, the coefficients are $p=1$, $p'=0$, $q=0$, and $r=1$. This is regular with either $y(0)=y(L)=0$ or $y'(0)=y'(L)=0$.

For a regular Sturm–Liouville problem:

1. The eigenvalues are real and form a strictly increasing sequence $\lambda_1<\lambda_2<\lambda_3<\cdots$ with $\lambda_n\to+\infty$.
2. Each eigenvalue $\lambda_i$ has one eigenfunction up to a nonzero constant factor.
3. Eigenfunctions associated with distinct eigenvalues are linearly independent.
4. They are orthogonal with respect to the weight $r(x)$. For $\lambda_i\ne\lambda_j$,

   $$
   \langle y_{\lambda_i},y_{\lambda_j}\rangle_r=\int_a^b r(x)y_{\lambda_i}(x)y_{\lambda_j}(x)\,dx=0.
   $$

The weight enters because the equation reads $Ly=-\lambda ry$: the eigenvalue multiplies $ry$, not $y$. The coefficient formula of a generalized Fourier series uses the same weighted inner product, $c_n=\langle f,y_n\rangle_r/\langle y_n,y_n\rangle_r$.

### Singular problems: Legendre and Bessel

If $p$ vanishes at an endpoint (or $r$ does, or the interval is infinite), the problem is a **singular Sturm–Liouville problem**. At such an endpoint the equation itself degenerates, and a boundary value cannot be prescribed in the usual way. It is replaced by the requirement that the solution stays bounded there. The orthogonality property still holds.

**Legendre's equation** arises, for example, in the Schrödinger equation for hydrogen in spherical coordinates:

$$
(1-x^2)y''-2xy'+n(n+1)y=0.
$$

With $p(x)=1-x^2$, the product rule gives

$$
(p(x)y')'=p'(x)y'+p(x)y''=-2xy'+(1-x^2)y''.
$$

Thus Legendre's equation is already in self-adjoint form:

$$
\bigl[(1-x^2)y'\bigr]'+n(n+1)y=0,
$$

with $p(x)=1-x^2$, $q(x)=0$, $r(x)=1$, and $\lambda=n(n+1)$. On $[-1,1]$, $p$ vanishes at both endpoints $x=\pm1$, so the problem is singular. The bounded solutions are the Legendre polynomials.

**Bessel's equation** arises in wave propagation in circular or cylindrical regions. For fixed $n$ and $\alpha>0$, the equation is

$$
x^2y''+xy'+(\alpha^2x^2-n^2)y=0,\qquad x\ge0.
$$

The leading terms are $x(xy''+y')=x(xy')'$. For $x>0$, divide by $x$ to obtain the self-adjoint form

$$
(xy')'+\left(-\frac{n^2}{x}+\alpha^2x\right)y=0.
$$

Hence $p(x)=x$, $q(x)=-n^2/x$, $r(x)=x$, and $\lambda=\alpha^2$. The general recipe gives the same result: with $a=x^2$, $b=x$, $c=-n^2$, $d=x^2$, it gives $p=e^{\int dx/x}=x$, $q=-n^2/x$, and $r=x$. On $[0,b]$, $p(0)=0$ (and $q$ is unbounded at $0$), so the problem is singular at $x=0$, and the condition there is that $y$ stays bounded.

## Worked eigenvalue problems

### Mixed endpoint conditions

Find the eigenvalues of $y''+\lambda y=0$ with $y(0)=0$ and $y'(\pi)=0$.

- For $\lambda=0$, $y=C_1x+C_2$. The condition $y(0)=0$ gives $C_2=0$, and $y'(\pi)=C_1=0$. Only the zero solution remains.
- For $\lambda=-\alpha^2<0$, $y(0)=0$ leaves a multiple of $\sinh(\alpha x)$. Its derivative $\alpha\cosh(\alpha\pi)$ is never zero, so the multiple must be zero.
- For $\lambda=\alpha^2>0$, write $y=C_1\cos(\alpha x)+C_2\sin(\alpha x)$. The first condition gives $C_1=0$, and the second requires $C_2\alpha\cos(\alpha\pi)=0$. A nonzero solution has $\alpha\pi=\pi/2+n\pi$, so

$$
\lambda_n=\left(\frac{2n+1}{2}\right)^2,\qquad
y_{\lambda_n}(x)=C_2\sin\left(\frac{2n+1}{2}x\right),
\qquad n=0,1,2,\ldots,\quad C_2\ne0.
$$

Each eigenfunction starts at zero and reaches a crest or trough (zero slope) at $x=\pi$: it fits an odd number of quarter-waves into $[0,\pi]$.

For $y''+100y=0$ with the same boundary conditions, the eigenvalue condition would require $(2n+1)/2=10$, or $n=19/2$. Since this is not an integer, only the zero solution satisfies the problem.

### A Cauchy–Euler boundary-value problem

Consider

$$
x^2y''+xy'+\lambda y=0,\qquad 1<x<e^\pi,\qquad
y(1)=y(e^\pi)=0.
$$

Put the equation in self-adjoint form, show that the problem is regular, and find the eigenvalues and eigenfunctions.

**Self-adjoint form.** Here $a=x^2$, $b=x$, $c=0$, and $d=1$. Thus

$$
p(x)=e^{\int dx/x}=e^{\ln x}=x,\qquad q(x)=0,\qquad
r(x)=\frac{x}{x^2}=\frac1x,
\qquad
(xy')'+\frac{\lambda}{x}y=0.
$$

On $[1,e^\pi]$ these coefficients are continuous and $p,r$ are positive, so the problem is regular.

**Change of variable.** Let $x=e^t$, so $t=\ln x$ and $dt/dx=1/x=e^{-t}$. Write $Y(t)=y(e^t)$ to distinguish the derivatives with respect to $x$ and $t$. Then

$$
y'(x)=\frac{dY}{dt}\frac{dt}{dx}
=\frac{Y'(t)}{e^t}.
$$

Apply the chain rule again:

$$
y''(x)=\frac{d}{dt}\left(\frac{Y'(t)}{e^t}\right)\frac{1}{e^t}
=e^{-2t}\bigl(Y''(t)-Y'(t)\bigr).
$$

Thus $x^2y''+xy'=Y''-Y'+Y'=Y''$, giving the constant-coefficient equation $Y''+\lambda Y=0$. The interval $1<x<e^\pi$ becomes $0<t<\pi$, and the boundary conditions become $Y(0)=Y(\pi)=0$.

**Eigenvalues.** This is the problem with zero values at both endpoints and $L=\pi$. So $\lambda\le0$ gives only the zero solution, and

$$
\lambda_n=n^2,\qquad Y_n(t)=\sin(nt),\qquad y_n(x)=\sin(n\ln x),\qquad n=1,2,\ldots
$$

**Orthogonality with weight $1/x$.** With $t=\ln x$ and $dt=dx/x$,

$$
\int_1^{e^\pi}\sin(m\ln x)\sin(n\ln x)\,\frac{dx}{x}
=\int_0^\pi\sin(mt)\sin(nt)\,dt=0\qquad(m\ne n).
$$

The weight $r=1/x$ from the self-adjoint form is exactly the factor that turns the integral into the familiar sine orthogonality.

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

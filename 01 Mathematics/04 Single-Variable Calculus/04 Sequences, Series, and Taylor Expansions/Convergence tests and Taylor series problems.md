---
title: "Convergence tests and Taylor series problems"
---

> [!TLDR]
> Worked problems first apply comparison, alternating, ratio, and root tests to series. Then they build Taylor series from derivatives and known expansions and estimate the error of a truncation.

The note has two parts. The first part practices convergence tests. The second part builds Taylor and Maclaurin series and controls their error. The theory is in [[09.03 Convergence tests]], [[09.06 Taylor and Maclaurin expansions]], and [[09.07 Remainders and error]]. More worked test problems are in [[Convergence tests in worked series problems]] and [[Sequences, series tests, and power-series review]].

## Convergence-test practice

### Remainder bound from the integral test

**Example 1.** For $\sum_{n=1}^\infty 1/n^4$, choose the number of terms so that the remainder $R_n=S-S_n$ is below $0.0005$. The integral-test remainder bound gives

$$
\begin{aligned}
R_n&<\int_n^\infty x^{-4}\,dx\\
&=\lim_{t\to\infty}\left[-\frac1{3x^3}\right]_n^t
=\lim_{t\to\infty}\left(\frac1{3n^3}-\frac1{3t^3}\right)
=\frac1{3n^3}.
\end{aligned}
$$

To make the upper bound smaller than $0.0005$, require

$$
\frac1{3n^3}<0.0005
\quad\Longleftrightarrow\quad
3n^3>\frac1{0.0005}=2000
\quad\Longleftrightarrow\quad
n>\sqrt[3]{\frac{2000}{3}}\approx8.74.
$$

The smallest integer satisfying this bound is $\boxed{9}$.

### Comparison and limit comparison

**Example 2.** For $\sum_{n=1}^\infty 1/[n\sqrt{n^2+1}]$, take

$$
a_n=\frac1{n\sqrt{n^2+1}},\qquad b_n=\frac1{n\sqrt{n^2}}=\frac1{n^2}.
$$

For $n\ge1$, the inequality $n^2<n^2+1$ gives $n<\sqrt{n^2+1}$, hence $n^2<n\sqrt{n^2+1}$ and $a_n<b_n$. The series $\sum b_n$ converges because it is a $p$-series with $p=2$. Therefore $\sum a_n$ converges by comparison.

**Example 3.** For $a_n=(3+\cos^2 n)/n^2$, start with $0\le\cos^2 n\le1$. Adding $3$ and dividing by $n^2$ gives

$$
\frac3{n^2}\le\frac{3+\cos^2 n}{n^2}\le\frac4{n^2}.
$$

The upper comparison series is $\sum_{n=1}^\infty b_n=4\sum_{n=1}^\infty 1/n^2$ with $b_n=4/n^2$. It converges because $p=2>1$. Therefore $\sum a_n$ converges by the comparison test.

**Example 4.** Consider $a_n=(3n^3-2n^2)/(n^5-n^3)$ and compare with $b_n=3n^3/n^5=3/n^2$. At $n=1$ the denominator vanishes, so the series must start at $n=2$.

$$
\begin{aligned}
\lim_{n\to\infty}\frac{a_n}{b_n}
&=\lim_{n\to\infty}\frac{(3n^3-2n^2)n^2}{3(n^5-n^3)}\\
&=\lim_{n\to\infty}\frac{3n^5-2n^4}{3n^5-3n^3}
=1.
\end{aligned}
$$

Since $\sum_{n=2}^\infty b_n$ converges, $\sum_{n=2}^\infty a_n$ converges by limit comparison.

### Alternating series

**Example 5.** Test $\sum_{n=1}^\infty(-1)^{n-1}ne^{-n}$. Its term magnitudes are $b_n=ne^{-n}$. For $f(x)=xe^{-x}$, the product rule gives

$$
f'(x)=(1)e^{-x}+x(-e^{-x})
=e^{-x}-xe^{-x}
=e^{-x}(1-x).
$$

Thus $f$ decreases for $x>1$. Also, by l'Hôpital's rule applied to the corresponding real-variable limit,

$$
\lim_{n\to\infty}ne^{-n}
=\lim_{x\to\infty}\frac{x}{e^x}
=\lim_{x\to\infty}\frac1{e^x}=0.
$$

The series converges by the alternating series test.

**Example 6.** Test the series

$$
\sum_{n=2}^\infty\frac{9^n}{(-2)^{n+1}n}.
$$

The magnitudes of the terms are

$$
|a_n|=\frac{9^n}{2^{n+1}n}=\frac{(9/2)^n}{2n}\longrightarrow\infty,
$$

because an exponential with base $9/2>1$ grows faster than $n$. The terms do not tend to zero, so the series diverges by the test for divergence. The alternating series test does not apply because the magnitudes increase.

### Absolute convergence, conditional convergence, and divergence

1. If $\sum |a_n|$ converges, then $\sum a_n$ also converges and is called **absolutely convergent**.
2. If $\sum |a_n|$ diverges but $\sum a_n$ converges, then $\sum a_n$ is called **conditionally convergent**.
3. If both series diverge, then $\sum a_n$ is **divergent**.

**Example 7.** For $a_n=(-10)^n/n!$, the series of absolute values is $\sum_{n=0}^\infty 10^n/n!$. By the ratio test,

$$
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
=\lim_{n\to\infty}\frac{10^{n+1}}{(n+1)!}\frac{n!}{10^n}
=\lim_{n\to\infty}\frac{10}{n+1}=0<1.
$$

The series converges absolutely. The first terms grow (up to $n=10$), but the factorial wins in the end.

**Example 8.** Consider $\sum_{n=1}^\infty(-1)^{n+1}/\sqrt[4]n$. Its absolute-value series is $\sum_{n=1}^\infty 1/n^{1/4}$, a divergent $p$-series. For $b_n=n^{-1/4}$, $\lim_{n\to\infty}b_n=0$. Also, $f(x)=x^{-1/4}$ has $f'(x)=-\tfrac14x^{-5/4}<0$ for $x>0$, so the magnitudes decrease. The alternating series test gives convergence, and the original series is conditionally convergent.

**Example 9.** Consider $\sum_{n=1}^\infty(-1)^nn/(n+5)$. The terms of its absolute-value series satisfy $\lim_{n\to\infty}n/(n+5)=1\ne0$, so that series diverges. For the original series the even terms approach $1$ and the odd terms approach $-1$. Its term limit does not exist, so the original series also diverges by the test for divergence.

### Root test

Let $L=\lim_{n\to\infty}\sqrt[n]{|a_n|}$.

1. If $L<1$, then $\sum_{n=1}^\infty a_n$ converges absolutely.
2. If $L>1$ or $L=+\infty$, then the series diverges.
3. If $L=1$, the test is inconclusive.

**Example 10.** For $a_n=\left(\frac{n^2+1}{2n^2+1}\right)^n$,

$$
\lim_{n\to\infty}\sqrt[n]{|a_n|}
=\lim_{n\to\infty}\frac{n^2+1}{2n^2+1}
=\frac12.
$$

The series converges by the root test.

**Example 11.** For $\sum_{n=1}^\infty n^n/3^{1+3n}$, write $3^{1+3n}=3\cdot27^n$. Its $n$th root is $3^{1/n}\cdot27\to27$. Thus

$$
\lim_{n\to\infty}\left(\frac{n^n}{3^{1+3n}}\right)^{1/n}
=\lim_{n\to\infty}\frac{n}{3^{1/n}\cdot3^3}
=+\infty.
$$

The series diverges by the root test.

## Taylor and Maclaurin series

### Taylor series

When $f$ is represented by a power series about $a$, the coefficients are fixed by the derivatives of $f$ at $a$:

$$
f(x)=\sum_{n=0}^\infty c_n(x-a)^n,\qquad c_n=\frac{f^{(n)}(a)}{n!}.
$$

The reason is that the $n$th derivative of the series at $x=a$ keeps only the term $n!\,c_n$. A Taylor series about $a=0$ is called a **Maclaurin series**.

**Example 12.** Find the Maclaurin series for $f(x)=e^{5x}$. At $a=0$, the Taylor series $\sum c_n(x-a)^n$ becomes $\sum c_nx^n$.

| $n$ | $f^{(n)}(x)$ | $f^{(n)}(0)$ | $c_n=f^{(n)}(0)/n!$ |
| --- | --- | --- | --- |
| $0$ | $e^{5x}$ | $1$ | $1/0!$ |
| $1$ | $5e^{5x}$ | $5$ | $5/1!=5$ |
| $2$ | $25e^{5x}$ | $25$ | $25/2!=5^2/2!$ |
| $n$ | $5^ne^{5x}$ | $5^n$ | $5^n/n!$ |

$$
\boxed{e^{5x}=\sum_{n=0}^\infty\frac{5^nx^n}{n!}}.
$$

The same result follows faster if we substitute $5x$ into $e^u=\sum u^n/n!$.

**Example 13.** For $f(x)=\ln x$ and $a=1$:

| $n$ | $f^{(n)}(x)$ | $f^{(n)}(1)$ | $c_n$ |
| --- | --- | --- | --- |
| $0$ | $\ln x$ | $0$ | $0$ |
| $1$ | $x^{-1}$ | $1$ | $1$ |
| $2$ | $-x^{-2}$ | $-1$ | $-1/2!$ |
| $3$ | $2x^{-3}$ | $2$ | $2/3!$ |
| $4$ | $-3\cdot2\,x^{-4}$ | $-6$ | $-1/4$ |
| $5$ | $4\cdot3\cdot2\,x^{-5}$ | $24$ | $1/5$ |
| $6$ | $-5\cdot4\cdot3\cdot2\,x^{-6}$ | $-120$ | $-1/6$ |

The table uses $c_n=f^{(n)}(1)/n!$. Since $f^{(n)}(1)=(-1)^{n+1}(n-1)!$, we get $c_n=(-1)^{n+1}/n$ for $n\ge1$, giving

$$
\ln x=\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}(x-1)^n
=(x-1)-\frac12(x-1)^2+\frac13(x-1)^3-\cdots.
$$

### Interval of convergence

For $x\ne1$, the ratio test gives

$$
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
=\lim_{n\to\infty}|x-1|\frac{n}{n+1}
=|x-1|.
$$

The condition $|x-1|<1$ gives $0<x<2$. At the center $x=1$ all terms vanish. The ratio test says nothing at the endpoints, so test them separately:

- At $x=0$, $(-1)^{n+1}(x-1)^n/n=(-1)^{2n+1}/n=-1/n$, so the series diverges.
- At $x=2$, the series is $\sum_{n=1}^\infty(-1)^{n+1}/n$. The magnitudes satisfy $1/(n+1)<1/n$ and tend to zero. The series converges by the alternating series test.

The interval of convergence is $\boxed{(0,2]}$.

### Logarithmic series

$$
\ln x=\sum_{n=1}^\infty\frac{(-1)^{n+1}(x-1)^n}{n},\qquad 0<x\le2.
$$

### Challenge problem

Find $\ln 3$. The value $x=3$ lies outside $(0,2]$, so the series cannot be used directly. Use $\ln 3=-\ln(1/3)$, because $x=1/3$ lies in the interval of convergence. With $x-1=-2/3$,

$$
\ln 3=-\sum_{n=1}^\infty\frac{(-1)^{n+1}(-2/3)^n}{n}
=\sum_{n=1}^\infty\frac{(2/3)^n}{n}
=\frac23+\frac{2}{9}+\frac{8}{81}+\cdots.
$$

All terms are positive. The series converges slowly because the ratio of consecutive terms tends to $2/3$. Ten terms give $1.0959$ (error $0.0027$), and fifteen terms give $1.0984$ (error $0.0003$), compared with $\ln3\approx1.0986$.

### Binomial series expansion

The Taylor series about $x=0$ for $f(x)=(1+x)^k$ is the binomial series.

$$
(1+x)^k=\sum_{n=0}^\infty\binom{k}{n}x^n,\qquad |x|<1.
$$

Here $\binom{k}{0}=1$, and for $n\ge1$,

$$
\binom{k}{n}=\frac{k(k-1)(k-2)\cdots(k-n+1)}{n!}.
$$

| $n$ | $f^{(n)}(x)$ | $f^{(n)}(0)$ | $c_n$ |
| --- | --- | --- | --- |
| $0$ | $(1+x)^k$ | $1$ | $1/0!$ |
| $1$ | $k(1+x)^{k-1}$ | $k$ | $k/1!$ |
| $2$ | $k(k-1)(1+x)^{k-2}$ | $k(k-1)$ | $k(k-1)/2!$ |
| $3$ | $k(k-1)(k-2)(1+x)^{k-3}$ | $k(k-1)(k-2)$ | $k(k-1)(k-2)/3!$ |

For nonnegative integer $k$, the expansion terminates and the coefficients come from Pascal's triangle. The rows shown are $1$, $1,2,1$, and $1,3,3,1$.

$$
\begin{aligned}
(1+x)^3&=1+3x+3x^2+x^3,\\
(1+x)^4&=1+4x+6x^2+4x^3+x^4.
\end{aligned}
$$

For $k=-1$,

$$
\begin{aligned}
(1+x)^{-1}
&=1-x+\frac{(-1)(-2)}{2!}x^2+\frac{(-1)(-2)(-3)}{3!}x^3+\cdots\\
&=1-x+x^2-x^3+x^4-x^5+\cdots.
\end{aligned}
$$

This is the geometric series for $1/(1+x)$ with ratio $-x$.

### How good is the partial sum?

Write $f(x)=T_n(x)+R_n(x)$, where $T_n$ is the Taylor polynomial of degree $n$ and $R_n$ is the remainder. Near the expansion point $x=a$ the error is small. Farther away it grows, and a higher degree is necessary.

![[Kyle Kabasares - Integral Calculus - Sine and cubic Taylor sketch.png|**Fig. 54** The source sketch compares $\sin x$ with its third-degree Taylor polynomial near the expansion point.]]

```graph
bounds: [-7.2, 3.4, 7.2, -3.4]
height: 420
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
  {type: functiongraph, def: [f:sin(x), -6.2832, 6.2832], att: {strokeColor: '#222222', strokeWidth: 4, fixed: true}},
  {type: functiongraph, def: [f:x, -6.2832, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:x-x**3/6, -6.2832, 6.2832], att: {strokeColor: '#16a34a', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:x-x**3/6+x**5/120, -6.2832, 6.2832], att: {strokeColor: '#dc2626', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [4.9, -1.25, 'sin x'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#222222'}},
  {type: text, def: [2.25, 3.0, 'T₁'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [3.0, -2.7, 'T₃'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle', strokeColor: '#16a34a'}},
  {type: text, def: [4.55, 2.6, 'T₅'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [7.0, 0.3, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'bottom'}}
]
```

**Fig. 54b** The Maclaurin polynomials $T_1(x)=x$, $T_3(x)=x-x^3/3!$, and $T_5(x)=x-x^3/3!+x^5/5!$ of $\sin x$ on $[-2\pi,2\pi]$. Each higher degree follows the sine curve over a wider interval around $x=0$.

```manim
const { Axes, Text, Create, Transform, FadeIn } = manim;

// Maclaurin polynomials T_1, T_3, ..., T_15 of sin x, drawn only where |T| <= 3.2.
const fact = (k) => { let p = 1; for (let i = 2; i <= k; i++) p *= i; return p; };
const T = (x, n) => { let s = 0; for (let k = 0; 2 * k + 1 <= n; k++) s += (k % 2 ? -1 : 1) * x ** (2 * k + 1) / fact(2 * k + 1); return s; };
const reach = (n) => { let x = 0; while (x < 10 && Math.abs(T(x, n)) <= 3.2) x += 0.01; return Math.min(x, 10); };

const axes = new Axes({ xRange: [-10, 10, 2], yRange: [-3, 3, 1], xLength: 12, yLength: 4.8,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([0, -0.4, 0]);
const sine = axes.plot((x) => Math.sin(x), { xRange: [-10, 10], numSamples: 300, color: '#ffffff', strokeWidth: 3 });
const sLab = new Text({ text: 'sin x', fontSize: 24, color: '#ffffff' }).moveTo(axes.c2p(8.6, -1.9));
scene.add(axes);
await scene.play(new Create(sine, { duration: 1.2 }), new FadeIn(sLab));

const curve = (n) => { const r = reach(n); return axes.plot((x) => T(x, n), { xRange: [-r, r], numSamples: 300, color: '#fc6255', strokeWidth: 4 }); };
let poly = curve(1);
let lab = new Text({ text: 'T₁(x)', fontSize: 30, color: '#fc6255' }).moveTo([-4.6, 3.1, 0]);
await scene.play(new Create(poly, { duration: 1 }), new FadeIn(lab));
const sub = ['', '₁', '', '₃', '', '₅', '', '₇', '', '₉', '', '₁₁', '', '₁₃', '', '₁₅'];
for (let n = 3; n <= 15; n += 2) {
  const nextLab = new Text({ text: 'T' + sub[n] + '(x)', fontSize: 30, color: '#fc6255' }).moveTo([-4.6, 3.1, 0]);
  await scene.play(new Transform(poly, curve(n), { duration: 1.3 }), new Transform(lab, nextLab, { duration: 1.3 }));
  await scene.wait(0.4);
}
await scene.wait(1.5);
```

**Fig. 54c** The Maclaurin polynomials $T_1,T_3,\ldots,T_{15}$ of $\sin x$ (red) approach the sine curve (white). The interval of good agreement around $x=0$ grows with the degree.

### Taylor's inequality

If $M$ is an upper bound for $|f^{(n+1)}|$ on $|x-a|<d$, then throughout that interval

$$
|R_n(x)|\le\frac{M|x-a|^{n+1}}{(n+1)!}.
$$

The bound has the same form as the next term of the series, with $f^{(n+1)}(a)$ replaced by its largest possible size $M$.

**Example 14.** Estimate the error when $e^x$ is approximated by its fourth-degree Maclaurin polynomial on $-0.5<x<0.5$.

$$
T_4(x)=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}.
$$

![[Kyle Kabasares - Integral Calculus - Exponential and quartic Taylor sketch.png|**Fig. 55** The handwritten sketch marks the interval from $-0.5$ to $0.5$ around the expansion point.]]

Use $n=4$ and $a=0$. All derivatives of $f(x)=e^x$ equal $e^x$, so $M=e^{0.5}$ is an upper bound for the fifth derivative on the interval.

$$
|R_4(x)|\le\frac{e^{0.5}|x|^5}{5!}
<\frac{e^{0.5}(0.5)^5}{5!}
\approx0.0004294<0.0005.
$$

```graph
bounds: [-0.62, 4.9, 0.62, -0.75]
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
  {type: functiongraph, def: [f:10000*exp(0.5)*abs(x)**5/120, -0.5, 0.5], att: {strokeColor: '#dc2626', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:10000*abs(exp(x)-(1+x+x**2/2+x**3/6+x**4/24)), -0.5, 0.5], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[-0.5, 0], [-0.5, 4.29]], att: {straightFirst: false, straightLast: false, dash: 1, strokeColor: '#888888', strokeWidth: 1, fixed: true}},
  {type: line, def: [[0.5, 0], [0.5, 4.29]], att: {straightFirst: false, straightLast: false, dash: 1, strokeColor: '#888888', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.03, 3.9, 'bound √e·|x|⁵/5!'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [0.03, 1.2, '|eˣ − T₄(x)|'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [-0.6, 4.65, 'error (10⁻⁴)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.6, -0.4, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 55b** Actual error $|e^x-T_4(x)|$ (solid) and the Taylor-inequality bound $e^{0.5}|x|^5/5!$ (dashed) on $[-0.5,0.5]$, in units of $10^{-4}$. The actual error stays below the bound. Its largest value is about $2.8\times10^{-4}$ at $x=0.5$.

**Example 15.** Determine how many terms of the Maclaurin expansion of $\sin x$ are needed to estimate $\sin(0.5)$ within $0.00005$, the tolerance used here for four decimal places.

Use $a=0$ and $f(x)=\sin x$ in Taylor's inequality. Every derivative of $\sin x$ is $\pm\sin x$ or $\pm\cos x$, so $M=1$ is a bound for every derivative order.

$$
\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots.
$$

![[Kyle Kabasares - Integral Calculus - Sine near the Maclaurin center.png|**Fig. 56** The sketch highlights the sine curve near zero and marks $x=-0.5$ and $x=0.5$.]]

With $M=1$, require

$$
|R_n(0.5)|\le\frac{(0.5)^{n+1}}{(n+1)!}\le0.00005.
$$

For $n=4$ the bound is $(0.5)^5/5!\approx2.6\times10^{-4}$, which is too large. For $n=5$ it is $(0.5)^6/6!\approx2.2\times10^{-5}$. Thus the first degree satisfying this bound is $\boxed{n=5}$. The resulting polynomial has three nonzero terms, $x-x^3/3!+x^5/5!$.

### Creating new series from known series

Find the Taylor series for $f(x)=\sin(x^2)$, $f(x)=\cos^2 x$, and $f(x)=1/(1+x^2)$. Substitution into a known series is faster than the calculation of derivatives.

Substitute $x^2$ into the sine series.

$$
\sin(x^2)=x^2-\frac{x^6}{3!}+\frac{x^{10}}{5!}-\frac{x^{14}}{7!}+\cdots.
$$

For $\cos^2 x$, use the double-angle identity and substitute $2x$ into the cosine series.

$$
\cos^2 x=\frac12[1+\cos(2x)],
\qquad
\cos(2x)=1-\frac{(2x)^2}{2!}+\frac{(2x)^4}{4!}-\cdots=\sum_{n=0}^\infty\frac{(-1)^n2^{2n}x^{2n}}{(2n)!}.
$$

Add $1$, divide by $2$, and take the $n=0$ term out of the sum:

$$
\cos^2 x=1+\sum_{n=1}^\infty\frac{(-1)^n2^{2n-1}x^{2n}}{(2n)!}
=1-x^2+\frac{x^4}{3}-\frac{2x^6}{45}+\cdots.
$$

Both series converge for all $x$. For $1/(1+x^2)$, see the geometric series in the next section.

### New series by differentiation and integration

A power series can be differentiated and integrated term by term inside its interval of convergence.

- Find a series for $\cos x$ starting with the series for $\sin x$.
- Find a series for $\ln(1-x)$ starting with the series for $(1-x)^{-1}$.
- Find a series for $\arctan x$ starting with the series for $(1+x^2)^{-1}$.

**Cosine.** Differentiate the sine series term by term:

$$
\cos x=\frac{d}{dx}\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)
=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots
=\sum_{n=0}^\infty\frac{(-1)^nx^{2n}}{(2n)!}.
$$

**Logarithm.** For $|x|<1$, $1/(1-t)=1+t+t^2+\cdots$. Integrate from $0$ to $x$. The left side gives $\int_0^x dt/(1-t)=-\ln(1-x)$, so

$$
\ln(1-x)=-\left(x+\frac{x^2}{2}+\frac{x^3}{3}+\cdots\right)=-\sum_{n=1}^\infty\frac{x^n}{n},\qquad -1\le x<1.
$$

At $x=-1$ the series is the alternating harmonic series and converges. At $x=1$ it is the negative harmonic series and diverges.

**Arctangent.** For $|x|<1$, the geometric series gives

$$
\frac1{1+x^2}=1-x^2+x^4-x^6+x^8-\cdots.
$$

Integrate term by term from $0$ to $x$.

$$
\begin{aligned}
\arctan x&=\int_0^x\frac{dt}{1+t^2}
=\int_0^x(1-t^2+t^4-t^6+t^8-\cdots)\,dt\\
&=x-\frac{x^3}{3}+\frac{x^5}{5}-\frac{x^7}{7}+\cdots.
\end{aligned}
$$

At the endpoint $x=1$, the integrated series converges by the alternating series test. By Abel's theorem its sum is $\arctan1$:

$$
\arctan 1=\frac{\pi}{4}=1-\frac13+\frac15-\frac17+\cdots.
$$

## Source

Kyle Kabasares, *Calculus II - Integral Calculus (Math 22, UC Merced 2013)*.

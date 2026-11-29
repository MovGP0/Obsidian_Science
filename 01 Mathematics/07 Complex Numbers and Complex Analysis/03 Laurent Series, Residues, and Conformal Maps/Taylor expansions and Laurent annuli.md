---
title: "Taylor expansions and Laurent annuli"
---

> [!TLDR]
> A Taylor or Laurent series about $z_0$ converges up to the nearest singularity. Use the singularity locations to find the disk or annulus of each expansion, and build the series from the geometric series.

## Worked lecture material

These notes follow one path. First they define convergence of complex sequences and series. Then they show that a power series converges in a disk. Taylor's theorem gives a power series for each analytic function, and the disk ends at the nearest singularity. Laurent's theorem extends this to an annulus around a singularity. The main worked example expands $-1/((z-1)(z-2))$ about $0$ in three regions. For the background theorems, see [[Cauchy theorems and integral formulas]]. For residues, see [[Laurent series and residues]].

#### 1. Complex sequences and series

##### Complex sequences and series

A complex sequence is a function from the natural numbers to the complex numbers. Its terms are $z_1,z_2,z_3,\ldots$, and the sequence is denoted $\{z_n\}$.

**Example.** For $n\in\mathbb N$ with $n\ge1$, let

$$
z_n=\left(2-\frac1n\right)+i\left(5+\frac1n\right).
$$

The component sequences $x_n=2-1/n$ and $y_n=5+1/n$ both converge, to $2$ and $5$. The theorem below shows that the complex sequence then converges to $2+5i$.

##### Sequence limits

A sequence $\{z_n\}$ has limit $z$ if for each real $\epsilon>0$ there is an $N$ such that $|z_n-z|<\epsilon$ whenever $n>N$. Write $\lim_{n\to\infty}z_n=z$. Subtracting the proposed limit reduces the condition to convergence to $0$.

![[Kyle Kabasares - Complex Variables - Complex sequence eventually in the epsilon disk.png|**Fig. 120** Early terms may lie outside the circle of radius $\epsilon$. All terms with $n>N$ lie inside it.]]

![[Kyle Kabasares - Complex Variables - Real sequence terms beyond the index N.png|**Fig. 121** The real-variable sketch shows the terms $x_n$ staying near $x$ after index $N$.]]

A sequence may diverge. When its limit exists, the limit is unique. To prove uniqueness, assume two different limits and use the limit definition to get a contradiction.

##### Theorem

Suppose $z_n=x_n+iy_n$ and $z=x+iy$. Then

$$
\lim_{n\to\infty}z_n=z
\quad\Longleftrightarrow\quad
\lim_{n\to\infty}x_n=x\quad\text{and}\quad\lim_{n\to\infty}y_n=y.
$$

The idea of the proof: the modulus $|z_n-z|$ is at least each component error and at most their sum. Thus a small complex error and two small component errors mean the same thing.

##### From the component limits to the complex limit

Given $\epsilon>0$, choose $N_x$ and $N_y$ so that $|x_n-x|<\epsilon/2$ for $n>N_x$ and $|y_n-y|<\epsilon/2$ for $n>N_y$. Let $N=\max\{N_x,N_y\}$. For $n>N$, the triangle inequality gives

$$
|z_n-z|
=|(x_n-x)+i(y_n-y)|
\le|x_n-x|+|y_n-y|
<\frac{\epsilon}{2}+\frac{\epsilon}{2}=\epsilon.
$$

Thus $z_n\to z$ as $n\to\infty$.

##### From the complex limit to the component limits

For each $\epsilon>0$, choose $N$ so that $|z_n-z|<\epsilon$ for $n>N$. Then

$$
|x_n-x|\le|(x_n-x)+i(y_n-y)|=|z_n-z|<\epsilon.
$$

The same bound holds for $|y_n-y|$, giving both component limits.

**Example.** Find the limit of $z_n=(\sqrt n+i(n+1))/n$. The real component is $x_n=\sqrt n/n=1/\sqrt n$, which tends to zero. The proof begins by choosing an index $N$ that makes $|x_n-0|<\epsilon$ for $n>N$.

For the real component $x_n=1/\sqrt n$, the inequality $|x_n-0|<\epsilon$ holds when $n>1/\epsilon^2$. Choose $N=\lceil1/\epsilon^2\rceil$. For the imaginary component $y_n=(n+1)/n=1+1/n$,

$$
|y_n-1|=\frac1n<\epsilon
$$

whenever $n>N$ and $N>1/\epsilon$. Thus $x_n\to0$, $y_n\to1$, and $z_n\to i$.

##### Divergence example

Show that $z_n=(1+i)^n$ diverges. The polar form is

$$
(1+i)^n=(\sqrt2)^n e^{in\pi/4}
=(\sqrt2)^n\cos\frac{n\pi}{4}
+i(\sqrt2)^n\sin\frac{n\pi}{4}.
$$

It is sufficient to show that one component diverges. At $n=8k$ the real component equals $(\sqrt2)^{8k}=16^k$, which is unbounded.

##### Complex series

The infinite series $\sum_{n=1}^{\infty}z_n$ converges to $S$ if the sequence of partial sums

$$
S_N=\sum_{n=1}^N z_n=z_1+z_2+\cdots+z_N
$$

converges to $S$. For $z_n=x_n+iy_n$ and $S=X+iY$, the condition $\sum_{n=1}^{\infty}z_n=S$ is equivalent to $\sum_{n=1}^{\infty}x_n=X$ and $\sum_{n=1}^{\infty}y_n=Y$.

A series is **absolutely convergent** if $\sum_{n=1}^{\infty}|z_n|$ converges. This implies that both $\sum_{n=1}^{\infty}|x_n|$ and $\sum_{n=1}^{\infty}|y_n|$ converge.

##### Geometric series

For $|z|<1$,

$$
\sum_{n=0}^{\infty}z^n=\frac{1}{1-z}.
$$

For $|z|\ge1$, the series diverges because its terms do not tend to zero. Almost every expansion in this note comes from this one series.

##### D'Alembert's ratio test

For a complex series $\sum_{n=0}^{\infty}z_n$, suppose the ratios are eventually defined and $\lim_{n\to\infty}|z_{n+1}|/|z_n|=L$. The series converges absolutely if $L<1$ and diverges if $L>1$. The test is inconclusive if $L=1$.

##### Proof for $L<1$

The idea: far out, the terms shrink at least as fast as a geometric series with ratio $r<1$. Set $r=(L+1)/2$, so $L<r<1$. For sufficiently large $N$, $|z_{n+1}|<r|z_n|$ for $n\ge N$. Iteration gives $|z_{N+j}|\le r^j|z_N|$ for $j\ge1$. Thus

$$
\sum_{j=1}^{\infty}|z_{N+j}|
\le |z_N|\sum_{j=1}^{\infty}r^j
=|z_N|\frac{r}{1-r}<\infty.
$$

The finite sum $\sum_{n=0}^N |z_n|$ adds only a finite amount, so $\sum_{n=0}^{\infty}|z_n|$ converges.

#### 2. Power series

##### Power series

A power series is an infinite series of the form $\sum_{n=0}^{\infty}a_n(z-z_0)^n$, with complex coefficients $a_n$ and center $z_0$. The next theorem shows why the convergence set of a power series is always a disk.

##### Theorem A

If the series converges at some $z_1\ne z_0$, then it converges absolutely for every $z$ with $|z-z_0|<|z_1-z_0|$.

##### Start of proof

Choose $r$ such that $|z-z_0|\le r<|z_1-z_0|$.

![[Kyle Kabasares - Complex Variables - Power series convergence on a smaller disk.png|**Fig. 122** The smaller disk centered at $z_0$ contains $z$. The point $z_1$ lies on the outer circle.]]

Since $\sum_{n=0}^{\infty}a_n(z_1-z_0)^n$ converges, its terms tend to zero. Hence there is a constant $M$ such that $|a_n|\,|z_1-z_0|^n\le M$ for every $n$.

##### Proof of Theorem A

Set $p=r/|z_1-z_0|$. The choice $|z-z_0|\le r<|z_1-z_0|$ gives $0\le p<1$, so

$$
|a_n|\,|z-z_0|^n
=|a_n|\,|z_1-z_0|^n
\left(\frac{|z-z_0|}{|z_1-z_0|}\right)^n
\le Mp^n.
$$

Since the geometric series $\sum_{n=0}^{\infty}Mp^n$ converges, comparison gives convergence of $\sum_{n=0}^{\infty}|a_n|\,|z-z_0|^n$. Therefore the power series converges absolutely.

##### Radius of convergence

Theorem A gives three cases.

1. If the series converges only at $z=z_0$, then $R=0$.

   ![[Kyle Kabasares - Complex Variables - Convergence set with zero radius.png|**Fig. 123** The only point shown in the convergence set is $z_0$.]]

2. If it converges for every $z$, then $R=\infty$.

   ![[Kyle Kabasares - Complex Variables - Convergence across the whole plane.png|**Fig. 124** Hatching represents convergence throughout the plane.]]

3. If the radius is finite and positive, the series converges absolutely for $|z-z_0|<R$ and diverges for $|z-z_0|>R$. At $|z-z_0|=R$, use a separate convergence test.

   ![[Kyle Kabasares - Complex Variables - Convergence disk of radius five.png|**Fig. 125** The dashed boundary illustrates the finite-radius case with $R=5$.]]

##### Ratio test

For $z\ne0$, the ratio of successive terms of $\sum_{n=0}^{\infty}(-1)^n z^n/n!$ gives

$$
\lim_{n\to\infty}
\left|\frac{(-1)^{n+1}z^{n+1}}{(n+1)!}
\frac{n!}{(-1)^n z^n}\right|
=\lim_{n\to\infty}\frac{|z|}{n+1}=0.
$$

The ratio test gives absolute convergence below $1$, divergence above $1$, and no result at $1$. Here the limit is $0<1$ for every $z\ne0$, and the series also converges at $z=0$, so $R=\infty$.

##### Root test

Apply $\lim_{n\to\infty}\sqrt[n]{|a_n|}$, when the limit exists, to the terms $a_n$ of the series. For $\sum_{n=0}^{\infty}5^n(z-1)^n$, the limit is

$$
\lim_{n\to\infty}|5^n(z-1)^n|^{1/n}=5|z-1|.
$$

It is less than $1$ for $|z-1|<1/5$, giving $R=1/5$.

![[Kyle Kabasares - Complex Variables - Radius one fifth around the center one.png|**Fig. 126** The dashed circle shows the disk centered at $1$ with radius $1/5$.]]

##### Derivative of a power series

If $f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n$ has radius $R>0$, including $R=\infty$, then $f$ is infinitely differentiable for $|z-z_0|<R$. Termwise differentiation gives

$$
f^{(k)}(z)=\sum_{n=k}^{\infty}
n(n-1)\cdots(n-k+1)a_n(z-z_0)^{n-k}.
$$

**Example.** With $a_n=n$ and $z_0=0$,

$$
\begin{aligned}
f(z)&=\sum_{n=0}^{\infty}nz^n=z+2z^2+3z^3+\cdots,\\
f'(z)&=\sum_{n=1}^{\infty}n^2z^{n-1}=1+4z+9z^2+\cdots.
\end{aligned}
$$

##### Power series at the center

In the formula

$$
f^{(k)}(z)=\sum_{n=k}^{\infty}n(n-1)\cdots(n-k+1)a_n(z-z_0)^{n-k},
$$

the term with $n=k$ is constant, and the terms with $n>k$ vanish at $z=z_0$. The factor $(z-z_0)^0$ of the constant term is $1$, also at $z=z_0$, because it is the constant monomial. Thus $f^{(k)}(z_0)=k!a_k$, so

$$
a_k=\frac{f^{(k)}(z_0)}{k!}.
$$

This shows that a power series is the Taylor series of its own sum.

**Example.** Let $f(z)=\sum_{n=0}^{\infty}z^n/n!$. The center is $0$ and the radius of convergence is infinite. Differentiation and reindexing give

$$
f'(z)=\sum_{n=1}^{\infty}\frac{nz^{n-1}}{n!}
=\sum_{n=1}^{\infty}\frac{z^{n-1}}{(n-1)!}
=\sum_{n=0}^{\infty}\frac{z^n}{n!}=f(z).
$$

Therefore

$$
\frac{d}{dz}\bigl(e^{-z}f(z)\bigr)
=e^{-z}f'(z)-e^{-z}f(z)=0.
$$

Since $f(0)=1$, the constant $e^{-z}f(z)$ equals $1$, and $f(z)=e^z$.

##### Properties of power series

Let $f(z)=\sum_{n=0}^{\infty}a_nz^n$ and $g(z)=\sum_{n=0}^{\infty}b_nz^n$ on a common disk $|z|<R$.

$$
\begin{aligned}
f(z)+g(z)&=\sum_{n=0}^{\infty}(a_n+b_n)z^n,\\
f'(z)&=\sum_{n=1}^{\infty}na_nz^{n-1},\\
F(z)&=\sum_{n=0}^{\infty}\frac{a_n}{n+1}z^{n+1},\qquad F'=f,\\
f(z)g(z)&=\sum_{k=0}^{\infty}\left(\sum_{n=0}^k a_n b_{k-n}\right)z^k.
\end{aligned}
$$

The antiderivative includes the contribution $a_0z$, and the product coefficient collects powers with indices adding to $k$.

#### 3. Taylor series

##### Taylor series

Section 2 starts from a series and finds its disk. Taylor's theorem goes the other way: it starts from an analytic function and gives its series.

If $f$ is analytic in the disk $|z-z_0|<R_0$, then throughout that disk,

$$
f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n,\qquad
a_n=\frac{f^{(n)}(z_0)}{n!},\quad n=0,1,2,\ldots.
$$

Laurent series (Section 5) generalize this result to an annulus.

##### Proof of Taylor's theorem

Strategy: write $f$ with the Cauchy integral formula, expand the kernel $1/(s-z)$ as a geometric series, and show that the remainder tends to zero.

Translate the center to $z_0=0$. For fixed $z$ with $|z|=r<R_0$, choose $r<r_0<R_0$ and integrate with respect to $s$ on $C_{r_0}$. The intermediate circle keeps $|z/s|<1$ and keeps $f$ bounded on the circle.

![[Kyle Kabasares - Complex Variables - Intermediate circle for the Taylor proof.png|**Fig. 127** The point $z$ lies inside the dashed circle of radius $r_0$, which lies inside the disk of radius $R_0$.]]

$$
f(z)=\frac{1}{2\pi i}\int_{C_{r_0}}\frac{f(s)}{s-z}\,ds,\qquad
\frac1{s-z}=\frac1s\frac1{1-z/s},\qquad
\left|\frac zs\right|=\frac r{r_0}<1.
$$

##### Geometric series with a remainder

For $|p|<1$,

$$
\frac1{1-p}=\sum_{n=0}^{\infty}p^n
=\sum_{n=0}^{N-1}p^n+\sum_{n=N}^{\infty}p^n
=\sum_{n=0}^{N-1}p^n+\frac{p^N}{1-p}.
$$

In the Cauchy formula on $C_{r_0}$, substitute $p=z/s$. This gives

$$
\begin{aligned}
f(z)
&=\frac1{2\pi i}\int_{C_{r_0}}\frac{f(s)}s
\left[\sum_{n=0}^{N-1}\left(\frac zs\right)^n+
\frac{(z/s)^N}{1-z/s}\right]\,ds\\
&=\sum_{n=0}^{N-1}z^n\,\frac1{2\pi i}
\int_{C_{r_0}}\frac{f(s)}{s^{n+1}}\,ds+E_N(z)\\
&=\sum_{n=0}^{N-1}\frac{f^{(n)}(0)}{n!}z^n+E_N(z),
\end{aligned}
$$

where the last equality uses the Cauchy formula for derivatives and

$$
E_N(z)=\frac1{2\pi i}\int_{C_{r_0}}\frac{f(s)z^N}{(s-z)s^N}\,ds.
$$

On the circle, $|s|=r_0$ and $|s-z|\ge\bigl||s|-|z|\bigr|=r_0-r$ since $r_0>r$. Write $M_{r_0}=\max_{s\in C_{r_0}}|f(s)|$. Using the length $2\pi r_0$ in the ML inequality gives

$$
\begin{aligned}
|E_N(z)|
&\le \frac{r^N}{2\pi(r_0-r)}
\int_{C_{r_0}}\left|\frac{f(s)}{s^N}\right|\,|ds|\\
&\le\frac{r^N}{2\pi(r_0-r)}(2\pi r_0)\frac{M_{r_0}}{r_0^N}
=\frac{r_0M_{r_0}}{r_0-r}\left(\frac r{r_0}\right)^N.
\end{aligned}
$$

Here $|ds|$ denotes arc length along the circle. The remainder tends to zero as $N\to\infty$ because $r/r_0<1$.

##### Remarks

A Taylor series centered at $z_0$ converges inside the disk whose radius is the distance to the nearest point where the function fails to be analytic. The Taylor series is unique.

This rule explains the examples below. The function $1/(1-z)$ has its only singularity at $1$. Its series about $0$ thus has radius $1$, and its series about $3$ has radius $2$. The function $-1/((z-1)(z-2))$ has singularities at $1$ and $2$, so about $0$ it needs three different series, one for each region between the circles through the singularities (Section 5).

**Example 1.** Find the Taylor series of $3/(2+iz)$ about $0$. Multiply numerator and denominator by $i$ and factor $2i$.

$$
\frac{3}{2+iz}
=\frac{3i}{2i-z}
=\frac32\frac1{1-z/(2i)}
=\frac32\sum_{n=0}^{\infty}\left(\frac z{2i}\right)^n,\qquad |z|<2.
$$

The radius is $2$ because the singularity $z=2i$ is at distance $2$ from the center.

**Example 2.** Expand $1/z$ about $z_0=1$.

$$
\frac1z=\frac1{1-(1-z)}
=\sum_{n=0}^{\infty}(1-z)^n
=\sum_{n=0}^{\infty}(-1)^n(z-1)^n,\qquad |z-1|<1.
$$

##### Expansion of $1/(1-z)$ about $0$

For $f(z)=1/(1-z)$, the series $\sum_{n=0}^{\infty}z^n$ converges for $|z|<1$.

![[Kyle Kabasares - Complex Variables - Unit disk for the geometric series at zero.png|**Fig. 128** The dashed unit circle bounds the convergence disk centered at $0$.]]

The Taylor coefficients can be computed from the derivatives or by a contour integral.

$$
a_n=\frac{f^{(n)}(0)}{n!}
=\frac1{2\pi i}\int_C\frac{f(z)}{z^{n+1}}\,dz.
$$

Here $f(0)=1$, $f'(0)=1$, and $f''(0)=2$. In general $f^{(n)}(z)=n!(1-z)^{-(n+1)}$, giving $a_n=1$. This agrees with the geometric series.

##### Expansion about $z_0=3$

The same function has a different series about $3$. The distance from $3$ to the pole at $1$ is $2$, so the disk is $|z-3|<2$. Along the real axis it reaches from $1$ to $5$.

![[Kyle Kabasares - Complex Variables - Taylor disk centered at three.png|**Fig. 129** The disk centered at $3$ reaches the pole at $1$ on its boundary.]]

To use the geometric series, write the fraction in the form $A/[B-(z-3)]$. With $c=z-3$, the denominator is $1/(-2-c)=1/[-2(1+c/2)]$, and the factor $1+c/2$ gives the alternating signs.

$$
\begin{aligned}
\frac1{1-z}
&=\frac1{1-3-(z-3)}
=-\frac12\frac1{1+(z-3)/2}\\
&=-\frac12\sum_{n=0}^{\infty}\left(-\frac{z-3}{2}\right)^n
=\sum_{n=0}^{\infty}\frac{(-1)^{n+1}}{2^{n+1}}(z-3)^n.
\end{aligned}
$$

Fig. 129a compares both series with the function on the real axis. Each family of partial sums approaches $1/(1-x)$ only inside its own interval of convergence, and the partial sums move away from the function outside it.

```graph
bounds: [-1.5, 4.6, 6.5, -4.8]
height: 460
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
  {type: line, def: [[1, -4.8], [1, 4.6]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#888888', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1, -3.7], [1, -3.7]], att: {straightFirst: false, straightLast: false, strokeColor: '#1f4fbf', strokeWidth: 5, fixed: true}},
  {type: line, def: [[1, -4.3], [5, -4.3]], att: {straightFirst: false, straightLast: false, strokeColor: '#b35400', strokeWidth: 5, fixed: true}},
  {type: functiongraph, def: [f:1+x+x**2, -1.5, 1.6], att: {strokeColor: '#9ec5ff', strokeWidth: 2}},
  {type: functiongraph, def: [f:1+x+x**2+x**3+x**4+x**5, -1.5, 1.6], att: {strokeColor: '#4f8fe6', strokeWidth: 2}},
  {type: functiongraph, def: [f:1+x+x**2+x**3+x**4+x**5+x**6+x**7+x**8+x**9+x**10, -1.5, 1.6], att: {strokeColor: '#1f4fbf', strokeWidth: 2}},
  {type: functiongraph, def: [f:-0.5+0.25*(x-3)-0.125*(x-3)**2, 0, 6.5], att: {strokeColor: '#ffc48a', strokeWidth: 2}},
  {type: functiongraph, def: [f:-0.5+0.25*(x-3)-0.125*(x-3)**2+0.0625*(x-3)**3-0.03125*(x-3)**4+0.015625*(x-3)**5, 0, 6.5], att: {strokeColor: '#f08a24', strokeWidth: 2}},
  {type: functiongraph, def: [f:-0.5+0.25*(x-3)-0.125*(x-3)**2+0.0625*(x-3)**3-0.03125*(x-3)**4+0.015625*(x-3)**5-0.0078125*(x-3)**6+0.00390625*(x-3)**7-0.001953125*(x-3)**8+0.0009765625*(x-3)**9-0.00048828125*(x-3)**10, 0, 6.5], att: {strokeColor: '#b35400', strokeWidth: 2}},
  {type: functiongraph, def: [f:1/(1-x), -1.5, 0.98], att: {strokeColor: '#222222', strokeWidth: 3}},
  {type: functiongraph, def: [f:1/(1-x), 1.02, 6.5], att: {strokeColor: '#222222', strokeWidth: 3}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#1f4fbf', strokeColor: '#1f4fbf'}},
  {type: point, def: [3, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b35400', strokeColor: '#b35400'}},
  {type: text, def: [1.08, 0.45, 'pole x = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.3, 4.25, 'y = 1/(1 − x)'], att: {fixed: true, fontSize: 14, color: '#222222', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.3, 3.7, 'about 0: N = 2, 5, 10'], att: {fixed: true, fontSize: 14, color: '#1f4fbf', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.3, 3.15, 'about 3: N = 2, 5, 10'], att: {fixed: true, fontSize: 14, color: '#b35400', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.5, -3.45, '|x| < 1'], att: {fixed: true, fontSize: 13, color: '#1f4fbf', anchorX: 'middle', anchorY: 'bottom', useMathJax: false}},
  {type: text, def: [3, -4.05, '|x − 3| < 2'], att: {fixed: true, fontSize: 13, color: '#b35400', anchorX: 'middle', anchorY: 'bottom', useMathJax: false}},
  {type: text, def: [6.4, 0.25, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'bottom', useMathJax: false}}
]
```

**Fig. 129a** Taylor partial sums of $1/(1-x)$ with $N=2,5,10$ about $0$ (blue, lighter for smaller $N$) and about $3$ (orange). Each family approaches the black curve only on its interval of convergence (bars at the bottom), which ends at the distance to the pole at $x=1$.

#### 4. Consequences of the Cauchy integral formula

The Cauchy integral formula gives these results. They do not need series, but the worksheet below uses them together with the coefficient formulas above.

- **Liouville's theorem.** An entire function bounded on $\mathbb C$ is constant.
- **Fundamental theorem of algebra.** Every polynomial $P$ of degree $n\ge1$ has at least one root $z_0$, so $P(z_0)=0$.
- **Mean value theorem.** If $f$ is analytic on and inside the circle $|z-z_0|=\rho$, then $f(z_0)=\frac1{2\pi}\int_0^{2\pi}f(z_0+\rho e^{i\theta})\,d\theta$.

**Example.** Let $f$ be entire and suppose $u(x,y)=\operatorname{Re}f(z)\le u_0$ everywhere. Put $g(z)=e^{f(z)}$. With $f=u+iv$,

$$
|g(z)|=|e^ue^{iv}|=e^u\le e^{u_0}.
$$

The entire function $g$ is bounded and therefore constant by Liouville's theorem. Then $g'(z)=e^{f(z)}f'(z)=0$. Since the exponential is nonzero, $f'(z)=0$, so $f$ and its real part $u$ are constant.

**Worksheet**

**1(a).** Evaluate $\int_C\cosh z/z^4\,dz$ on the positively oriented contour around the origin.

![[Kyle Kabasares - Complex Variables - Worksheet contour around the origin.png|**Fig. 130** The circular contour encloses the origin.]]

Since $\cosh z=(e^z+e^{-z})/2$, its third derivative is $\sinh z$. The Cauchy formula for derivatives, with the exponent $4$ giving $3!$, gives

$$
\int_C\frac{\cosh z}{z^4}\,dz
=\frac{2\pi i}{3!}\sinh(0)=0.
$$

**1(b).** For $-2<x_0<2$, apply the same formula to the first derivative of $\tan(z/2)$ at $x_0$. Take $C$ as the positively oriented circle $|z|=2$. Inside it $\tan(z/2)$ is analytic, because its poles are at $z=\pm\pi,\pm3\pi,\ldots$, and $\pi>2$. Since $x_0$ is inside $C$,

$$
\int_C\frac{\tan(z/2)}{(z-x_0)^2}\,dz
=\frac{2\pi i}{1!}\,\frac12\sec^2(x_0/2)
=\pi i\sec^2(x_0/2).
$$

**3.** Show that $\int_0^{2\pi}\cos(\cos\theta)\cosh(\sin\theta)\,d\theta=2\pi$. One method expands the product into exponentials.

$$
\begin{aligned}
\cos(\cos\theta)\cosh(\sin\theta)
&=\tfrac14(e^{i\cos\theta}+e^{-i\cos\theta})(e^{\sin\theta}+e^{-\sin\theta})\\
&=\tfrac14\bigl(e^{i\cos\theta+\sin\theta}+e^{i\cos\theta-\sin\theta}
+e^{-i\cos\theta+\sin\theta}+e^{-i\cos\theta-\sin\theta}\bigr).
\end{aligned}
$$

A shorter method uses $\cos(a+ib)=\cos a\cosh b-i\sin a\sinh b$ with $e^{i\theta}=\cos\theta+i\sin\theta$:

$$
\cos(\cos\theta)\cosh(\sin\theta)=\operatorname{Re}\cos\!\left(e^{i\theta}\right).
$$

The mean value theorem with $f=\cos$, $z_0=0$, and $\rho=1$ gives $\int_0^{2\pi}\cos(e^{i\theta})\,d\theta=2\pi\cos0=2\pi$. The real part of this result is the required integral, $2\pi$.

#### 5. Laurent series

##### Laurent's theorem

A Taylor series cannot represent a function near a singularity at its center. A Laurent series adds negative powers, and these negative powers describe the singular part.

Suppose $f$ is analytic throughout an annular domain $R_1<|z-z_0|<R_2$. Let $C$ be any positively oriented simple closed contour enclosing $z_0$ and lying in the annulus.

![[Kyle Kabasares - Complex Variables - Annulus with inner and outer radii.png|**Fig. 131** Two concentric circles mark the inner and outer boundaries of the annulus.]]

![[Kyle Kabasares - Complex Variables - Contour C between the two annular radii.png|**Fig. 132** The contour $C$ lies between the circles of radii $R_1$ and $R_2$.]]

For every $z$ with $R_1<|z-z_0|<R_2$,

$$
f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n+
\sum_{n=1}^{\infty}\frac{b_n}{(z-z_0)^n}.
$$

##### Laurent coefficients

On the contour $C$ from the theorem, the coefficients are

$$
a_n=\frac{1}{2\pi i}\int_C\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}\,d\zeta,
\qquad
b_n=\frac{1}{2\pi i}\int_C f(\zeta)(\zeta-z_0)^{n-1}\,d\zeta.
$$

The first formula has the same form as the Cauchy integral formula for derivatives. If $f$ is analytic on the full disk $|z-z_0|<R_2$, including the center, then all $b_n$ vanish by Cauchy–Goursat. In that case $a_n=f^{(n)}(z_0)/n!$, and the Laurent series is the Taylor series.

In practice, the coefficient integrals are seldom evaluated directly. It is usually easier to rearrange the expression with a known series, such as the geometric series or $e^x=\sum_{n=0}^{\infty}x^n/n!$. Because the Laurent series on a given annulus is unique, any correct rearrangement gives the coefficients.

##### Cauchy–Goursat theorem

If $f$ is analytic on and inside a simple closed contour $C$, then $\int_C f(z)\,dz=0$.

##### Isolated singular points

A singular point is a point where $f$ fails to be analytic. It is isolated if $f$ is analytic on a punctured disk $0<|z-z_0|<\delta$ for some $\delta>0$. A Laurent series about an isolated singular point uses the annulus $0<|z-z_0|<\delta$.

1. For $f(z)=1/z$, the origin is an isolated singularity.
2. For $f(z)=1/\sin(\pi/z)$, the points $z=1/n$ for nonzero integers $n$ are isolated singularities. They accumulate at $0$, so the origin is a nonisolated singularity.

##### Example: a punctured disk

**Example 3.** Seek a series centered at $0$ for $f(z)=(1+2z^2)/(z^3+z^5)$, which fails to be analytic at the center. First rewrite

$$
f(z)=\frac1{z^3}\frac{1+2z^2}{1+z^2}
=\frac1{z^3}\left(2-\frac1{1+z^2}\right).
$$

The geometric series gives $1/(1+z^2)=\sum_{n=0}^{\infty}(-1)^nz^{2n}$ for $|z|<1$. Hence

$$
f(z)=\frac1{z^3}(2-1+z^2-z^4+z^6-z^8+\cdots)
=\frac1{z^3}+\frac1z-z+z^3-z^5+\cdots,\qquad 0<|z|<1.
$$

The annulus is $0<|z|<1$: the inner radius $0$ comes from the singularity at the center, and the outer radius $1$ comes from the singularities $\pm i$.

##### Example: $1/(1-z)$ outside the unit circle

Expand $f(z)=1/(1-z)$ about $0$. The pole at $1$ lies on the unit circle.

![[Kyle Kabasares - Complex Variables - Unit circle through the pole at one.png|**Fig. 133** The circle is centered at $0$ and goes through the pole $z=1$.]]

The geometric series gives the Taylor expansion $\frac1{1-z}=\sum_{n=0}^{\infty}z^n$ for $|z|<1$. For the exterior annulus $1<|z|<\infty$, use $|1/z|<1$ there.

$$
\frac1{1-z}=-\frac1z\frac1{1-1/z}
=-\frac1z\sum_{n=0}^{\infty}\left(\frac1z\right)^n
=-\sum_{m=1}^{\infty}z^{-m}.
$$

Check at $z=2$: the function gives $1/(1-2)=-1$, and the Laurent series gives $-(1/2)/(1-1/2)=-1$. The same exterior series also gives $f(3)=-(1/3)/(1-1/3)=-1/2$.

##### Example: one function, three regions

Find the series about $0$ for

$$
f(z)=-\frac1{(z-1)(z-2)}
=\frac1{z-1}-\frac1{z-2}.
$$

The poles divide the problem into $D_1$ with $|z|<1$, $D_2$ with $1<|z|<2$, and $D_3$ with $|z|>2$. In each region, expand each partial fraction in the variable that has modulus less than $1$ there: $z$ or $1/z$ for the first, $z/2$ or $2/z$ for the second. Taylor and Laurent series may be added term by term on their common region of convergence.

![[Kyle Kabasares - Complex Variables - Circles through the poles at one and two.png|**Fig. 134** The circles of radii $1$ and $2$ separate the three regions for the expansions centered at $0$.]]

##### Region $D_1$

For $|z|<1$,

$$
\frac1{z-1}=-\frac1{1-z}=-\sum_{n=0}^{\infty}z^n.
$$

The other term expands for $|z|<2$.

$$
-\frac1{z-2}=\frac1{2-z}
=\frac12\frac1{1-z/2}
=\frac12\sum_{n=0}^{\infty}\left(\frac z2\right)^n.
$$

Adding the two gives

$$
f(z)=\sum_{n=0}^{\infty}\left(-1+\frac1{2^{n+1}}\right)z^n,
\qquad |z|<1.
$$

Check at $z=0$: $f(0)=-1/2$, and the constant coefficient is $-1+1/2=-1/2$. The coefficients can also be computed directly with $a_n=(2\pi i)^{-1}\int_C f(z)/z^{n+1}\,dz$.

##### Region $D_2$

For $1<|z|<2$, expand the first term in inverse powers because $|1/z|<1$.

$$
\frac1{z-1}=\frac1z\frac1{1-1/z}
=\frac1z\sum_{n=0}^{\infty}\left(\frac1z\right)^n.
$$

Since $|z|<2$, the second term is

$$
-\frac1{z-2}=\frac1{2-z}=\frac12\sum_{n=0}^{\infty}\left(\frac z2\right)^n.
$$

On $1<|z|<2$, combine it with the inverse-power expansion of $1/(z-1)$ above.

$$
f(z)=\frac1z\sum_{n=0}^{\infty}\left(\frac1z\right)^n+
\frac12\sum_{n=0}^{\infty}\left(\frac z2\right)^n
=\sum_{m=1}^{\infty}z^{-m}+\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}.
$$

This series has both negative and nonnegative powers, so it is a true Laurent series. The geometric tail $\sum_{n=k}^{\infty}r^n=r^k/(1-r)$ for $|r|<1$, with first term $r^k$, sums either part.

##### Region $D_3$

For $|z|>2$, the first fraction keeps the inverse-power expansion from $D_2$, which is valid for $|z|>1$. Expand the second partial fraction using $|2/z|<1$.

$$
-\frac1{z-2}
=-\frac1z\frac1{1-2/z}
=-\frac1z\sum_{n=0}^{\infty}\left(\frac2z\right)^n
=-\sum_{n=0}^{\infty}\frac{2^n}{z^{n+1}}.
$$

Both fractions now expand in inverse powers. Adding them and reindexing gives

$$
f(z)=\sum_{n=0}^{\infty}\frac{1-2^n}{z^{n+1}}
=\sum_{m=1}^{\infty}(1-2^{m-1})z^{-m},
\qquad |z|>2.
$$

The coefficient of $z^{-1}$ is $0$, so $f(z)\approx-1/z^2$ for large $|z|$. This agrees with $-1/((z-1)(z-2))\approx-1/z^2$.

| Region | Series of $f(z)=-1/((z-1)(z-2))$ about $0$ | Powers present |
| --- | --- | --- |
| $D_1$: $\lvert z\rvert<1$ | $\sum_{n=0}^{\infty}\left(-1+2^{-(n+1)}\right)z^n$ | Nonnegative only (Taylor) |
| $D_2$: $1<\lvert z\rvert<2$ | $\sum_{m=1}^{\infty}z^{-m}+\sum_{n=0}^{\infty}z^n/2^{n+1}$ | Negative and nonnegative |
| $D_3$: $\lvert z\rvert>2$ | $\sum_{m=1}^{\infty}(1-2^{m-1})z^{-m}$ | Negative only |

> [!note]- Corrections to the handwritten source
> The transcription corrects these points in the handwritten pages:
>
> - The boxed sequence limit uses $n\to0$; the theorem and the proof use $n\to\infty$.
> - The first expansion of $(1+i)^n$ drops the exponent on $\sqrt2$, which reappears in the component formulas.
> - The ratio-test tail bound uses $z_{N+1}$ with powers that start at $r^1$. Using $z_N$ with those powers aligns the indices.
> - In the proof of Theorem A, the reminder for $p<1$ uses $z$ in one place; the denominator and the bound on $r$ use $z_1$.
> - The side calculation $\lim_{t\to0^+}t^t=1$ marks the $0^0$ constant term in the derivative formula at the center.
> - In the proof that $f=e^z$, the second term of the product rule also carries a prime by mistake.
> - In the power-series properties, the indices of the antiderivative and the product formula are inconsistent.
> - The opening statement of Taylor's theorem writes a closed radius bound; the proof uses the open disk.
> - The handwritten kernel on the last line of the Taylor proof reverses the order of $1/(s-z)$; the modulus bound writes $ds$ for $|ds|$.
> - In Example 2, one intermediate term combines the factor $(-1)^n$ with the power $(1-z)^n$.
> - In worksheet 1(a), the denominator of the coefficient is unclear. Worksheet problem 2, on $z^k-z_0^k$, stops after the equals sign and is omitted.
> - In the exterior series of $1/(1-z)$, a later restatement drops the minus sign that the boxed result and the numerical check include.
> - In Region $D_1$, the prefactor of the coefficient integral omits $i$.
> - In the expansion about $3$, one line writes the disk as $|z|<2$, and the intermediate series drops the minus sign of the geometric ratio.
> - In Region $D_3$, the product form loses its leading minus sign, and the ratio condition and the final region are reversed in places.

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

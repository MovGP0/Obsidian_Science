---
title: "Complex line integrals and primitives"
---

> [!TLDR]
> Parametrize contours, compare paths, bound integrals by length, and use antiderivatives where a single-valued primitive exists. A primitive makes an integral depend only on the endpoints of the path.

## Overview

The goal is to define $\int_C f(z)\,dz$ for a complex function along a curve $C$ in the plane, and to find ways to evaluate it.

![[Kyle Kabasares - Complex Variables - Oriented closed integration contour.png|**Fig. 62** Arrows mark the direction of traversal around a closed contour $C$ in the complex plane.]]

The note uses this order:

1. integrals of complex functions of one real variable;
2. curves and their parametrizations;
3. contour integrals and their properties;
4. the ML inequality, which bounds an integral without evaluating it;
5. antiderivatives and path independence.

Exercises on the elementary functions (exponential, logarithm, powers, trigonometric functions) from the same lectures are collected at the end.

## Integrals of complex functions of a real variable

### Definition

Let $w(t)=u(t)+iv(t)$ be a complex-valued function of a real parameter $a\le t\le b$, with real-valued $u$ and $v$. Integrate the real and imaginary parts separately:

$$
\int_a^b w(t)\,dt
=\int_a^b\bigl(u(t)+iv(t)\bigr)\,dt
=\int_a^b u(t)\,dt+i\int_a^b v(t)\,dt.
$$

**Example.**

$$
\begin{aligned}
\int_0^{\pi/4}e^{it}\,dt
&=\int_0^{\pi/4}\cos t\,dt+i\int_0^{\pi/4}\sin t\,dt\\
&=\left[\sin t\right]_0^{\pi/4}
+i\left[-\cos t\right]_0^{\pi/4}\\
&=\frac{1}{\sqrt2}+i\left(1-\frac{1}{\sqrt2}\right).
\end{aligned}
$$

**Example.**

$$
\begin{aligned}
\int_0^{\pi/6}e^{2it}\,dt
&=\int_0^{\pi/6}(\cos 2t+i\sin 2t)\,dt\\
&=\left[\frac{\sin 2t}{2}-i\frac{\cos 2t}{2}\right]_0^{\pi/6}\\
&=\left(\frac{\sqrt3}{4}-\frac{i}{4}\right)-\left(-\frac{i}{2}\right)
=\frac{\sqrt3+i}{4}.
\end{aligned}
$$

### Fundamental theorem of calculus

The real fundamental theorem applies to each part. Let $W(t)=U(t)+iV(t)$ satisfy $W'(t)=w(t)$. Then $\int_a^b u\,dt=U(b)-U(a)$ and $\int_a^b v\,dt=V(b)-V(a)$, so

$$
\int_a^b w(t)\,dt
=(U(b)-U(a))+i(V(b)-V(a))
=W(b)-W(a).
$$

So you can integrate complex exponentials directly, as for real exponentials. This is often much faster than splitting into cosine and sine.

**Problem 3.** Evaluate $\int_0^\pi e^{(1+i)x}\,dx$.

*Method 1: real and imaginary parts.*

$$
\int_0^\pi e^{(1+i)x}\,dx
=\int_0^\pi e^x\cos x\,dx+i\int_0^\pi e^x\sin x\,dx.
$$

For the real part, integrate by parts twice (differentiate $e^x$, integrate $\cos x$ to $\sin x$ and then to $-\cos x$). The original integral comes back:

$$
\int_0^\pi e^x\cos x\,dx
=\left[e^x(\sin x+\cos x)\right]_0^\pi
-\int_0^\pi e^x\cos x\,dx.
$$

Thus $2\int_0^\pi e^x\cos x\,dx=-e^\pi-1$, and the real part is $-(e^\pi+1)/2$.

*Method 2: antiderivative.* Use $e^{i\pi}=-1$ and multiply by $(1-i)/(1-i)$:

$$
\begin{aligned}
\int_0^\pi e^{(1+i)x}\,dx
&=\left[\frac{e^{(1+i)x}}{1+i}\right]_0^\pi
=\frac{-e^\pi-1}{1+i}\\
&=\frac{(-e^\pi-1)(1-i)}{2}
=\frac{-e^\pi-1}{2}+i\frac{e^\pi+1}{2}.
\end{aligned}
$$

The real parts of the two methods agree.

### Modulus of an integral

When $a\le b$ and the integrals exist,

$$
\left|\int_a^b w(t)\,dt\right|\le\int_a^b|w(t)|\,dt.
$$

**Proof.** For real functions, this is clear. The idea for complex functions: turn the integral into a positive real number by a rotation, then use the real case.

If $\int_a^b w(t)\,dt=0$, the inequality holds because the right side is nonnegative. Otherwise write

$$
\int_a^b w(t)\,dt=r_0e^{i\theta_0},\qquad r_0>0.
$$

Multiplying by $e^{-i\theta_0}$ gives the real number $r_0$. Move the constant into the integral and take real parts:

$$
r_0=\operatorname{Re}\left(\int_a^b e^{-i\theta_0}w(t)\,dt\right)
=\int_a^b\operatorname{Re}\bigl(e^{-i\theta_0}w(t)\bigr)\,dt.
$$

The real part of a number is at most its modulus, and $|e^{-i\theta_0}|=\sqrt{\cos^2\theta_0+\sin^2\theta_0}=1$:

$$
\operatorname{Re}\bigl(e^{-i\theta_0}w(t)\bigr)
\le\bigl|e^{-i\theta_0}w(t)\bigr|
=|w(t)|.
$$

Integrate to get $\left|\int_a^b w(t)\,dt\right|=r_0\le\int_a^b|w(t)|\,dt$.

## Curves

### Parametrized curves

A parametrized curve $\gamma(t)$ has a real parameter $t\in[a,b]$, a starting point $\gamma(a)$, an endpoint $\gamma(b)$, and a direction given by increasing $t$. You can think of the parameter as time.

![[Kyle Kabasares - Complex Variables - Curve with initial point A and terminal point B.png|**Fig. 63** The curve starts at $\gamma(a)=A$ and follows the arrows to $\gamma(b)=B$.]]

A **simple** curve has no self-intersections: distinct parameter values give distinct points. A simple closed curve may have the same initial and terminal point.

![[Kyle Kabasares - Complex Variables - Simple curve and self intersection.png|**Fig. 64** The solid curve from $A$ to $B$ has no self-intersection. The small sketch at right marks a repeated point.]]

A **closed** curve has $\gamma(a)=\gamma(b)$, so its starting point and endpoint are the same.

![[Kyle Kabasares - Complex Variables - Closed curve with coincident endpoints.png|**Fig. 65** The labels $A$ and $B$ mark the same point on the loop.]]

### Smooth curves and contours

Write the curve and its derivative in components:

$$
\gamma(t)=x(t)+iy(t),\qquad
\gamma'(t)=x'(t)+iy'(t).
$$

A **smooth** arc has a continuous derivative with $\gamma'(t)\ne0$ for all $t$. The condition $\gamma'\ne0$ is necessary: a parametrization with continuous derivative can stop and trace a cusp. A **contour** is piecewise smooth: it consists of finitely many smooth pieces joined end to end. A curve with a cusp can be split at the cusp into two smooth segments.

![[Kyle Kabasares - Complex Variables - Smooth curve from A to B.png|**Fig. 66** A smooth path follows the arrows from $A$ to $B$.]]

![[Kyle Kabasares - Complex Variables - Two smooth segments joined at a cusp.png|**Fig. 67** Segment 1 runs from $A$ to the cusp, and segment 2 runs from the cusp to $B$.]]

![[Kyle Kabasares - Complex Variables - General parametrized contour in the complex plane.png|**Fig. 68** Arrows give the direction of traversal along the open contour $C$.]]

### Examples

**2(a).** The parametrization $z(\theta)=e^{-i\theta}=\cos\theta-i\sin\theta$ starts at $(1,0)$ when $\theta=0$ and reaches $(0,-1)$ when $\theta=\pi/2$. So it goes around the unit circle clockwise. The sign in the exponent sets the direction.

![[Kyle Kabasares - Complex Variables - Clockwise unit circle parametrization.png|**Fig. 69** The arrows show clockwise traversal as $\theta$ increases.]]

**2(b).** Sketch $z(t)=\sin(2t)+i\cos t$ for $0\le t\le\pi$. Compute sample points:

| $t$ | $x(t)=\sin(2t)$ | $y(t)=\cos t$ |
| --- | --- | --- |
| $0$ | $0$ | $1$ |
| $\pi/6$ | $\sqrt3/2$ | $\sqrt3/2$ |
| $\pi/4$ | $1$ | $\sqrt2/2$ |
| $\pi/3$ | $\sqrt3/2$ | $1/2$ |
| $\pi/2$ | $0$ | $0$ |
| $3\pi/4$ | $-1$ | $-\sqrt2/2$ |
| $\pi$ | $0$ | $-1$ |

![[Kyle Kabasares - Complex Variables - Curve with components sine of twice t and cosine of t.png|**Fig. 70** The curve runs from $(0,1)$ through the origin to $(0,-1)$, bending to the right above the real axis and to the left below it.]]

## Contour integrals

### Definition

For a contour $C$ parametrized by a piecewise differentiable $z(t)$ with $a\le t\le b$,

$$
\boxed{\int_C f(z)\,dz=\int_a^b f(z(t))z'(t)\,dt.}
$$

The recipe has three steps: parametrize $C$, replace $z$ by $z(t)$ and $dz$ by $z'(t)\,dt$, and integrate over $t$. The right side is an integral of the type in the previous section. If $z(t)=x(t)+iy(t)$ has differentiable components, then $z'(t)=x'(t)+iy'(t)$.

![[Kyle Kabasares - Complex Variables - Parametrized contour and endpoints.png|**Fig. 71** The sketch labels the endpoints of $C$ by their parameter values $a$ and $b$.]]

The value does not depend on the choice of parametrization, only on the curve and its direction. When the integral is independent of the path, you can write $\int_{z_1}^{z_2}f(z)\,dz$ with the endpoints alone.

> [!note]
> Do not confuse $dz$ with arc length $ds$. Here $dz=z'(t)\,dt$ is complex, while $ds=|z'(t)|\,dt$ is real and positive. A Riemann sum $\sum_{j=1}^n u(x_j,y_j)\Delta s$ approximates the real integral $\int_C u\,ds$, not $\int_C u\,dz$. By linearity, $\int_C f\,dz=\int_C u\,dz+i\int_C v\,dz$ for $f=u+iv$.

**Example.** Integrate $f(z)=\bar z$ along the right half of the circle $|z|=2$, $z(t)=2e^{it}$ for $-\pi/2\le t\le\pi/2$.

![[Kyle Kabasares - Complex Variables - Counterclockwise right semicircle of radius two.png|**Fig. 72** The right semicircle is traversed from $-2i$ through $2$ to $2i$.]]

![[Kyle Kabasares - Complex Variables - Right semicircle with labeled endpoints.png|**Fig. 73** The arrows show the right half of the circle traversed from $-2i$ to $2i$.]]

Here $z(t)=2(\cos t+i\sin t)$, so $z'(t)=2ie^{it}$ and $\overline{z(t)}=2e^{-it}$. Thus

$$
\begin{aligned}
\int_C\bar z\,dz
&=\int_{-\pi/2}^{\pi/2}\overline{z(t)}z'(t)\,dt\\
&=\int_{-\pi/2}^{\pi/2}(2e^{-it})(2ie^{it})\,dt
=4i\int_{-\pi/2}^{\pi/2}dt
=4\pi i.
\end{aligned}
$$

### Properties

1. Integration is linear in the integrand: $\int_C(f(z)+g(z))\,dz=\int_C f(z)\,dz+\int_C g(z)\,dz$, and constants move out of the integral.
2. Reversing the direction changes the sign: $\int_C f(z)\,dz=-\int_{-C}f(z)\,dz$.

![[Kyle Kabasares - Complex Variables - A contour and its reverse.png|**Fig. 74** The paths $C$ and $-C$ trace the same curve in opposite directions.]]

3. If $C$ is formed by following $C_1$ and then $C_2$, then $\int_C f(z)\,dz=\int_{C_1}f(z)\,dz+\int_{C_2}f(z)\,dz$.

**Example.** Evaluate $\int_C f(z)\,dz$ for

$$
f(x+iy)=
\begin{cases}
1,&y<0,\\
4y,&y\ge0,
\end{cases}
$$

where $C$ is the arc of $y=x^3$ from $-1-i$ to $1+i$.

![[Kyle Kabasares - Complex Variables - Cubic contour through the origin.png|**Fig. 75** The arrows point from $-1-i$ toward $1+i$ through the origin, where the definition of the integrand changes.]]

Take $x(t)=t$ and $y(t)=t^3$ for $-1\le t\le1$. Then $z(t)=t+it^3$ and $z'(t)=1+3it^2$. The integrand changes its formula at the origin, so use property 3 and split the integral at $t=0$:

$$
\int_C f(z)\,dz
=\int_{-1}^0(1+3it^2)\,dt
+\int_0^1 4t^3(1+3it^2)\,dt.
$$

The first part is $\left[t+it^3\right]_{-1}^0=1+i$. The second is

$$
\int_0^1(4t^3+12it^5)\,dt
=\left[t^4+2it^6\right]_0^1
=1+2i.
$$

Adding the two parts gives $\boxed{2+3i}$.

**Example.** Let $C$ be the upper semicircle $z(\theta)=3e^{i\theta}$ for $0\le\theta\le\pi$. Integrate the square root $f(z)=\sqrt r\,e^{i\theta/2}$ along this path.

![[Kyle Kabasares - Complex Variables - Upper semicircle of radius three.png|**Fig. 76** The upper semicircle runs counterclockwise from $3$ to $-3$.]]

Since $z(\theta)=3\cos\theta+3i\sin\theta$, its derivative is $-3\sin\theta+3i\cos\theta=3ie^{i\theta}$. Thus

$$
\begin{aligned}
\int_C f(z)\,dz
&=\int_0^\pi f(z(\theta))z'(\theta)\,d\theta\\
&=\int_0^\pi \sqrt3\,e^{i\theta/2}(3ie^{i\theta})\,d\theta
=3^{3/2}i\int_0^\pi e^{3i\theta/2}\,d\theta.
\end{aligned}
$$

*Method 1.* Integrate the cosine and sine separately:

$$
\int_0^\pi e^{3i\theta/2}\,d\theta
=\left[\frac23\sin\frac{3\theta}{2}\right]_0^\pi
+i\left[-\frac23\cos\frac{3\theta}{2}\right]_0^\pi
=-\frac23+\frac{2i}{3}.
$$

*Method 2.* Integrate the exponential directly:

$$
\int_0^\pi e^{3i\theta/2}\,d\theta
=\left[\frac{2}{3i}e^{3i\theta/2}\right]_0^\pi
=\frac{2}{3i}\bigl(e^{3i\pi/2}-1\bigr)
=\frac{2}{3i}(-i-1)=-\frac23+\frac{2i}{3}.
$$

Multiply by the prefactor $3^{3/2}i=3\sqrt3\,i$:

$$
\int_C f(z)\,dz=3\sqrt3\,i\cdot\frac{2}{3i}(-i-1)=-2\sqrt3(1+i).
$$

**Example.** Integrate $f(z)=z^2$ along the line segment from $0$ to $2i$.

![[Kyle Kabasares - Complex Variables - Imaginary axis segment from zero to two i.png|**Fig. 77** The arrows point upward along the segment from the origin to $2i$.]]

Set $z(t)=it$ for $0\le t\le2$. Then $z'(t)=i$ and $f(it)=-t^2$, so

$$
\int_C f(z)\,dz=\int_0^2 f(it)\,i\,dt=-i\int_0^2t^2\,dt
=-i\left[\frac{t^3}{3}\right]_0^2=-\frac{8i}{3}.
$$

As a check, pretend that the real rule $\int z^2\,dz=z^3/3$ is valid. Then $[z^3/3]_0^{2i}=(2i)^3/3=-8i/3$, the same result. The section on antiderivatives shows that this shortcut is correct.

## The ML inequality

### Statement and proof

If $|f(z)|\le M$ on $C$ and $L$ is the length of $C$, then

$$
\left|\int_C f(z)\,dz\right|\le ML.
$$

You can take $M$ as the maximum of $|f|$ along the contour when this maximum exists.

**Proof.** Parametrize the contour by $z(t)$, $a\le t\le b$.

![[Kyle Kabasares - Complex Variables - Endpoints above the contour integral.png|**Fig. 78** The sketch marks the endpoints $z(a)$ and $z(b)$.]]

The modulus inequality for integrals gives

$$
\begin{aligned}
\left|\int_C f(z)\,dz\right|
&=\left|\int_a^b f(z(t))z'(t)\,dt\right|\\
&\le\int_a^b|f(z(t))z'(t)|\,dt
=\int_a^b|f(z(t))|\,|z'(t)|\,dt.
\end{aligned}
$$

Set $M=\max_{a\le t\le b}|f(z(t))|=\max_{z\in C}|f(z)|$. The last integral is at most

$$
M\int_a^b|z'(t)|\,dt=ML,
$$

because $\int_a^b|z'(t)|\,dt$ is the length $L$ of the contour.

### Example: an integral that vanishes as $R\to\infty$

Let $C_R$ be the upper half of $|z|=R$ with $R>2$, traversed counterclockwise, $z(t)=Re^{it}$ for $0\le t\le\pi$.

![[Kyle Kabasares - Complex Variables - Upper half circle for the ML estimate.png|**Fig. 79** The circle is drawn in full. The arrows on its upper half show the contour from $R$ to $-R$.]]

Show that

$$
\int_{C_R}\frac{2z^2-1}{z^4+5z^2+4}\,dz\longrightarrow0
\qquad\text{as }R\to\infty.
$$

**Strategy.** Bound the modulus by a function $g(R)$ of $R$ alone that tends to zero. For a quotient, bound the numerator from above and the denominator from below.

The upper semicircle has length $L=\pi R$. On $C_R$, $|z|=R$, and the triangle inequality bounds the numerator:

$$
|2z^2-1|\le|2z^2|+|-1|=2R^2+1.
$$

For the denominator, factor $z^4+5z^2+4=(z^2+1)(z^2+4)$ and use the reverse triangle inequality $|a+b|\ge\bigl||a|-|b|\bigr|$. Since $R>2$,

$$
|z^2+1|\ge R^2-1,\qquad
|z^2+4|\ge R^2-4.
$$

It follows that

$$
|f(z)|=\left|\frac{2z^2-1}{z^4+5z^2+4}\right|
\le\frac{2R^2+1}{(R^2-1)(R^2-4)}.
$$

With $L=\pi R$, the ML inequality gives

$$
\left|\int_{C_R} f(z)\,dz\right|
\le g(R)=\frac{\pi R(2R^2+1)}{(R^2-1)(R^2-4)}
\longrightarrow0
\qquad\text{as }R\to\infty.
$$

The numerator of $g$ grows like $2\pi R^3$ and the denominator like $R^4$, so $g(R)\approx2\pi/R$ for large $R$. Fig. 79a compares the bound with the true modulus of the integral, computed numerically.

```graph
bounds: [-1.4, 3.35, 21.2, -0.45]
height: 380
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:PI*x*(2*x*x+1)/((x*x-1)*(x*x-4)), 3.52, 20], att: {strokeColor: '#c0392b', strokeWidth: 3}},
  {type: curve, def: [[2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2, 4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0], [1.2327, 1.1747, 1.1205, 1.07, 1.0231, 0.9794, 0.9388, 0.901, 0.8658, 0.8329, 0.8023, 0.7736, 0.7467, 0.7215, 0.6979, 0.6757, 0.6547, 0.635, 0.5511, 0.4862, 0.4347, 0.3928, 0.3582, 0.3292, 0.3044, 0.2831, 0.2645, 0.2482, 0.2338, 0.221, 0.2095, 0.1991]], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[2, -0.3], [2, 3.3]], att: {straightFirst: false, straightLast: false, strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [5.6, 1.75, 'ML bound g(R)'], att: {fixed: true, fontSize: 15, color: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [10.5, 0.13, '|∫ f dz| (numerical)'], att: {fixed: true, fontSize: 15, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.2, 3.1, 'R = 2'], att: {fixed: true, fontSize: 13, color: '#666666', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [20.9, -0.25, 'R'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 79a** The ML bound $g(R)$ (red) and the modulus of $\int_{C_R}(2z^2-1)/(z^4+5z^2+4)\,dz$ (blue, numerical) for $R>2$. Both tend to zero like $1/R$: the bound behaves like $2\pi/R$ and the true value like $4/R$. The bound is always above the true value, but it is not sharp.

The true value behaves like $4/R$, because for large $|z|$ the integrand is close to $2/z^2$, and $\int_{C_R}2z^{-2}\,dz=[-2/z]_R^{-R}=4/R$.

## Antiderivatives and path independence

### Antiderivatives

Let $f$ be continuous on a domain $D$. A function $F$ with $F'(z)=f(z)$ for all $z\in D$ is an **antiderivative** (primitive) of $f$ on $D$. The domain is open, so $F$ is analytic there. Two antiderivatives differ by a constant.

### Fundamental theorem for contour integrals

Let $F$ be an antiderivative of $f$ on a domain that contains the contour $C$, $z=z(t)$, $a\le t\le b$. The chain rule gives

$$
\frac{d}{dt}F(z(t))
=F'(z(t))z'(t)=f(z(t))z'(t).
$$

Apply the fundamental theorem for functions of a real variable to $F(z(t))$:

$$
\int_C f(z)\,dz
=\int_a^b\underbrace{f(z(t))z'(t)}_{\frac{d}{dt}F(z(t))}\,dt
=F(z(b))-F(z(a)).
$$

![[Kyle Kabasares - Complex Variables - Contour endpoints for the antiderivative theorem.png|**Fig. 80** The contour starts at $z(a)$ and ends at $z(b)$.]]

![[Kyle Kabasares - Complex Variables - Open contour for endpoint evaluation.png|**Fig. 81** The curve $C$ joins $z(a)$ to $z(b)$.]]

If $C$ is closed, the endpoints are the same and $\int_C f(z)\,dz=0$.

![[Kyle Kabasares - Complex Variables - Closed contour for zero integral.png|**Fig. 82** The arrows indicate counterclockwise traversal of the closed curve $C$.]]

### Path independence

An integral is **path independent** if its value depends only on the endpoints $z_1$ and $z_2$. When $F'=f$, both $\int_{C_1}f(z)\,dz$ and $\int_{C_2}f(z)\,dz$ equal $F(z_2)-F(z_1)$ for paths with these endpoints.

![[Kyle Kabasares - Complex Variables - Two paths with the same endpoints.png|**Fig. 83** Both $C_1$ and $C_2$ run from the lower-left point to $z_2$.]]

Follow $C_1$ and then the reverse of $C_2$. This gives the closed path $C=C_1-C_2$, and its integral is $F(z_1)-F(z_1)=0$.

> [!note]
> **Theorem.** Let $f$ be continuous on a domain $D$. The following conditions are equivalent.
>
> 1. The function $f$ has an antiderivative $F$ in $D$.
> 2. All contours in $D$ from $z_1$ to $z_2$ give the same integral of $f$.
> 3. The integral of $f$ around every closed contour in $D$ is zero.

The theorem holds on every domain; it does not require $D$ to be simply connected. Simple connectivity enters only later, through the Cauchy–Goursat theorem, which gives condition 3 for every analytic $f$ on a simply connected domain. See [[Cauchy’s theorem and integral formula problems]].

**Counterexample.** On $D=\mathbb C\setminus\{0\}$, $f(z)=1/z$ is analytic, but

$$
\oint_{|z|=1}\frac{dz}{z}=\int_0^{2\pi}\frac{ie^{i\theta}}{e^{i\theta}}\,d\theta=2\pi i\ne0.
$$

So condition 3 fails, and $1/z$ has no antiderivative on all of $\mathbb C\setminus\{0\}$. A branch of $\log z$ is an antiderivative only on a slit plane, where closed paths cannot go around $0$.

### Examples

**Example.** The integral of $f(z)=z^2$ around the circle $|z|=2$ is zero, because $F(z)=z^3/3$ is an antiderivative on all of $\mathbb C$.

![[Kyle Kabasares - Complex Variables - Circle of radius two with left and right points.png|**Fig. 84** The sketch shows the circle and marks its left and right intersections with the real axis. The arrows show counterclockwise traversal.]]

For a direct calculation, use $z(\theta)=2e^{i\theta}$ with $\pi\le\theta\le3\pi/2$, a quarter of the circle from $-2$ to $-2i$. On that arc,

$$
f(z(\theta))z'(\theta)=(4e^{2i\theta})(2ie^{i\theta})=8ie^{3i\theta}.
$$

Integrate with the cosine and sine antiderivatives:

$$
8i\int_\pi^{3\pi/2}e^{3i\theta}\,d\theta
=\frac{8i}{3}\left[\sin(3\theta)-i\cos(3\theta)\right]_\pi^{3\pi/2}
=\frac{8i}{3}(1-i)
=\frac{8}{3}(1+i).
$$

The antiderivative gives the same value with much less work:

$$
\left[\frac{z^3}{3}\right]_{-2}^{-2i}=\frac{(-2i)^3-(-2)^3}{3}=\frac{8i+8}{3}=\frac83(1+i).
$$

For the full turn, $e^{3i\theta}$ has the same value at both endpoints, so the integral is zero.

**Example.** Integrate $f(z)=(z+2)/z$ along the upper semicircle $z(\theta)=2e^{i\theta}$, $0\le\theta\le\pi$, from $2$ to $-2$. Along the path,

$$
f(z(\theta))=\frac{2e^{i\theta}+2}{2e^{i\theta}},
\qquad
z'(\theta)=2ie^{i\theta}.
$$

The common factor $2e^{i\theta}$ cancels:

$$
\int_C f(z)\,dz
=i\int_0^\pi(2e^{i\theta}+2)\,d\theta
=2i\left(\int_0^\pi e^{i\theta}\,d\theta+\pi\right).
$$

Here

$$
\int_0^\pi e^{i\theta}\,d\theta
=\left[\sin\theta-i\cos\theta\right]_0^\pi
=-i(\cos\pi-\cos0)
=2i.
$$

Therefore $\int_C f(z)\,dz=2i(2i+\pi)=\boxed{-4+2\pi i}$.

**Check with an antiderivative.** Since $f(z)=1+2/z$, an antiderivative is $F(z)=z+2\log z$ on a branch of the logarithm whose cut does not meet the path. The principal branch is not suitable, because its cut contains the endpoint $-2$. Use the branch with $-\pi/2<\arg z<3\pi/2$, whose cut is the negative imaginary axis. Then $\log2=\ln2$ and $\log(-2)=\ln2+i\pi$, and

$$
F(-2)-F(2)=(-2+2\ln2+2\pi i)-(2+2\ln2)=-4+2\pi i.
$$

The term $2\pi i$ comes from the change of $\arg z$ along the path, from $0$ to $\pi$. The lower semicircle from $2$ to $-2$ would give $-4-2\pi i$ instead: the integral of $1/z$ depends on how the path goes around $0$.

## Related exercises: elementary functions and branches

The same lectures review the elementary functions. For the full treatment of branches, see [[Branches of complex elementary functions]].

### The exponential function

For $z=x+iy$ with $x,y\in\mathbb R$, $e^z=e^xe^{iy}=e^x(\cos y+i\sin y)$. For $w=s+it$,

$$
e^{(x+iy)+(s+it)}=e^{z+w}=e^ze^w.
$$

![[Kyle Kabasares - Complex Variables - Cartesian coordinates of a complex input.png|**Fig. 85** A point $z$ in the plane has horizontal coordinate $x$ and vertical coordinate $y$.]]

The real part of $e^z$ is $e^x\cos y$ and the imaginary part is $e^x\sin y$. So $|e^z|=e^x>0$: the exponential is never zero. (Sine and cosine are never zero at the same time.)

![[Kyle Kabasares - Complex Variables - Modulus triangle for the exponential.png|**Fig. 86** The radial segment for $e^z$ has length $e^x$ and makes angle $y$ with the real axis.]]

Unlike the real exponential, $e^z$ can take negative real values, for instance $e^{i(2n+1)\pi}=-1$ for $n\in\mathbb Z$. It is periodic with period $2\pi i$: $e^{z+2\pi i}=e^ze^{2\pi i}=e^z$.

### Solving $w=e^z$

For $w\ne0$, write $w=r(\cos\theta+i\sin\theta)$ and compare with $e^x(\cos y+i\sin y)$.

![[Kyle Kabasares - Complex Variables - Polar coordinates of an exponential output.png|**Fig. 87** The sketch decomposes $w$ into components $r\cos\theta$ and $r\sin\theta$.]]

Equal moduli give $r=e^x$. Equal angles modulo $2\pi$ give

$$
x=\ln r,\qquad y=\theta+2n\pi,\qquad n\in\mathbb Z.
$$

So each $w\ne0$ has infinitely many solutions.

### Mapping by $f(z)=e^z$

For a fixed $y$, varying $x$ maps the horizontal line at height $y$ to the ray with angle $y$ (modulo $2\pi$) and radius $e^x$.

![[Kyle Kabasares - Complex Variables - Exponential sends horizontal strip lines to rays.png|**Fig. 88** The blue horizontal line in the strip maps to the blue ray. A different height maps to a different angle within the strip.]]

When $y$ goes through one full turn, the rays cover all angles. A strip of height $2\pi$ that includes one of its boundary lines therefore maps onto $\mathbb C\setminus\{0\}$, one-to-one.

![[Kyle Kabasares - Complex Variables - Strip of height two pi mapped to radial directions.png|**Fig. 89** Horizontal lines between the heights $y_0$ and $y_0+2\pi$ map to rays at the corresponding angles.]]

**Example 1.** Solve $e^z=1+i$. The polar form $1+i=\sqrt2\,e^{i\pi/4}$ gives $x=\ln\sqrt2=\frac12\ln2$ and $y=(2n+\frac14)\pi$. Hence

$$
z=\frac12\ln2+\left(2n+\frac14\right)\pi i,\qquad n\in\mathbb Z.
$$

**Discussion 1(a).** Since $\sin(3\pi)=0$ and $\cos(3\pi)=-1$,

$$
e^{2\pm3\pi i}=e^2e^{\pm3\pi i}
=e^2\bigl(\cos(3\pi)\pm i\sin(3\pi)\bigr)
=-e^2.
$$

**1(b).**

$$
e^{(2+\pi i)/4}
=e^{1/2}\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)
=e^{1/2}\left(\frac{1}{\sqrt2}+\frac{i}{\sqrt2}\right)
=\sqrt{\frac e2}\,(1+i).
$$

**2(a).** Solve $e^z=-2$. The modulus of $e^z$ is $e^x$, so $e^x=2$ and $x=\ln 2$. The arguments of $-2$ are the odd multiples of $\pi$. Thus

$$
z=\ln2+i(2n+1)\pi,\qquad n\in\mathbb Z.
$$

**2(b).** Solve $e^{2z-1}=1$. In Cartesian and polar form,

$$
e^{2z-1}=e^{2x-1}e^{2iy}=e^{2x-1}(\cos 2y+i\sin 2y).
$$

The modulus gives $e^{2x-1}=1$, so $2x-1=0$. The arguments of $1$ are $2\pi n$, so $2y=2\pi n$. Equivalently,

$$
2x-1+2iy=2\pi ni,\qquad
z=\frac12+\pi ni,\quad n\in\mathbb Z.
$$

### The logarithm

A value $w$ of $\log z$ satisfies $e^w=z$. Write

$$
z=|z|\cos\theta+i|z|\sin\theta=|z|(\cos\theta+i\sin\theta).
$$

![[Kyle Kabasares - Complex Variables - Modulus and argument of a logarithm input.png|**Fig. 90** The segment from the origin to $z$ has length $|z|$ and angle $\theta$.]]

For $w=s+it$, the equation $e^w=z$ becomes

$$
e^s(\cos t+i\sin t)=|z|(\cos\theta+i\sin\theta).
$$

Thus $e^s=|z|$ and $t=\theta+2\pi n$, so $w=\ln|z|+i(\theta+2\pi n)$ for $n\in\mathbb Z$. The multivalued logarithm is $\log z=\ln|z|+i\arg z$.

To make the logarithm single-valued, restrict the angle. For a unique principal value $\operatorname{Log}z$, use $-\pi<\theta\le\pi$. For the analytic principal branch, use $-\pi<\theta<\pi$ and remove the cut.

![[Kyle Kabasares - Complex Variables - Principal argument of a first quadrant point.png|**Fig. 91** For this first-quadrant point, the principal angle is $\pi/4$. Adding a nonzero integer multiple of $2\pi$ leaves the principal range.]]

**Example.** Find $w=\operatorname{Log}(1+i)$. The modulus of $1+i$ is $\sqrt2$, and its argument in $(-\pi,\pi)$ is $\pi/4$. Thus

$$
w=\ln\sqrt2+\frac{\pi i}{4}.
$$

![[Kyle Kabasares - Complex Variables - Polar triangle for one plus i.png|**Fig. 92** The point $1+i$ has coordinates $(1,1)$ and distance $\sqrt2$ from the origin.]]

### The principal branch and its cut

The analytic principal branch is $\operatorname{Log}z=\ln r+i\Theta$ for $r>0$ and $-\pi<\Theta<\pi$.

![[Kyle Kabasares - Complex Variables - Approaching the principal branch cut from both sides.png|**Fig. 93** The same point on the dashed cut can be approached from above or below, giving limiting angles $\pi$ and $-\pi$.]]

Follow the lower half of a circle toward the negative real axis. When the path crosses that axis, the principal angle jumps from near $-\pi$ to near $\pi$. So no value on the cut can make $\operatorname{Log}$ continuous across it.

![[Kyle Kabasares - Complex Variables - Argument jump on crossing the negative real axis.png|**Fig. 94** The lower arc approaches the negative real axis with argument tending to $-\pi$.]]

Remove the negative real axis and the origin from the domain. The principal logarithm is continuous on the resulting slit plane.

![[Kyle Kabasares - Complex Variables - Nonpositive real axis removed for the principal logarithm.png|**Fig. 95** The shaded negative ray and the open circle at $0$ indicate the excluded set.]]

On the slit plane, the components $u=\ln r$, $v=\Theta$ satisfy the polar Cauchy–Riemann equations $ru_r=v_\theta$, $u_\theta=-rv_r$, so $\operatorname{Log}$ is differentiable there, with derivative $1/z$.

![[Kyle Kabasares - Complex Variables - Principal argument limits at the logarithm cut.png|**Fig. 96** The arrows approach the negative real axis from above with angle tending to $\pi$ and from below with angle tending to $-\pi$.]]

**Example.** Show that $\operatorname{Log}(i^3)\ne3\operatorname{Log}(i)$. Since $i^3=-i$, the two sides are

$$
\operatorname{Log}(i^3)=\ln1-\frac{\pi i}{2}=-\frac{\pi i}{2},
\qquad
3\operatorname{Log}(i)=3\left(\ln1+\frac{\pi i}{2}\right)=\frac{3\pi i}{2}.
$$

They differ by $2\pi i$. The real rule $\ln(x^n)=n\ln x$ does not carry over to $\operatorname{Log}$, because $3\cdot\frac{\pi}{2}$ is outside the principal range.

![[Kyle Kabasares - Complex Variables - Arguments at the four unit axis points.png|**Fig. 97** The axis diagram marks the angles $\pi/2$ at $i$ and $-\pi/2$ at $-i$ used in the example.]]

### Other branches

A **branch** of a multivalued function $f$ is a single-valued analytic function $F$ on a domain, with $F(z)$ one of the values of $f(z)$ at each point. A **branch cut** is a line or curve that is removed to define a branch $F$. The points on the cut are singular points of that branch.

To construct another branch of the logarithm, remove a different ray from the origin. Then choose an argument interval $(\alpha,\alpha+2\pi)$ whose endpoints point along that ray. The branch is $\ln r+i\theta$ with $\theta\in(\alpha,\alpha+2\pi)$.

**Example.** Remove the ray at angle $\pi/4$ and choose arguments in $(\pi/4,9\pi/4)$, an interval of length $2\pi$.

![[Kyle Kabasares - Complex Variables - Branch cut at angle pi over four.png|**Fig. 98** The shaded ray leaves the origin at angle $\pi/4$.]]

**Example.** For the cut along the positive imaginary axis, either $(\pi/2,5\pi/2)$ or $(-3\pi/2,\pi/2)$ works. Each interval has length $2\pi$ and defines a continuous logarithm on the slit plane. The two branches differ by $2\pi i$.

![[Kyle Kabasares - Complex Variables - Branch cut along the positive imaginary axis.png|**Fig. 99** The thick upward ray is removed. The surrounding hatched region represents the domain of the branch.]]

### Complex powers

If $z=e^w$, then $w=\log z$. For a nonzero complex base $a$ and a complex exponent $z$, define the values of $a^z$ by $e^{z\log a}$.

![[Kyle Kabasares - Complex Variables - Unit modulus of i.png|**Fig. 100** The point $i$ lies one unit above the origin. Its principal argument is $\pi/2$.]]

Since $|i|=1$ and the arguments of $i$ are $\pi/2+2\pi n$,

$$
i^i=e^{i\log i}
=e^{i\left(\ln1+i(\pi/2+2\pi n)\right)}
=e^{-\pi(1/2+2n)},\qquad n\in\mathbb Z.
$$

All values are real. The principal choice $n=0$ gives $e^{-\pi/2}\approx0.2079$: an imaginary number to an imaginary power can be real.

### Trigonometric and hyperbolic functions

$$
\cos z=\frac{e^{iz}+e^{-iz}}{2},\qquad
\sin z=\frac{e^{iz}-e^{-iz}}{2i}.
$$

The other functions are defined where their denominators are not zero:

$$
\tan z=\frac{\sin z}{\cos z},\qquad
\cot z=\frac{\cos z}{\sin z},\qquad
\sec z=\frac{1}{\cos z},\qquad
\csc z=\frac{1}{\sin z}.
$$

Since $e^{2\pi i}=e^{-2\pi i}=1$,

$$
\cos(z+2\pi)
=\frac{e^{iz}e^{2\pi i}+e^{-iz}e^{-2\pi i}}{2}
=\frac{e^{iz}+e^{-iz}}{2}
=\cos z.
$$

So sine and cosine keep the period $2\pi$. Define the hyperbolic functions by

$$
\cosh z=\frac{e^z+e^{-z}}{2},\qquad
\sinh z=\frac{e^z-e^{-z}}{2}.
$$

They give the real and imaginary parts of sine and cosine for $z=x+iy$:

$$
\begin{aligned}
\cos(x+iy)&=\cos x\cosh y-i\sin x\sinh y,\\
\sin(x+iy)&=\sin x\cosh y+i\cos x\sinh y.
\end{aligned}
$$

### Homework 5: a limit of a product

Assume $\lim_{z\to0}f(z)=0$ and $|g(z)|\le M$ for $|z|<R$. Show that $\lim_{z\to0}f(z)g(z)=0$.

Given $\epsilon>0$, we need $\delta>0$ such that $0<|z|<\delta$ implies $|f(z)g(z)|<\epsilon$. For any $\epsilon_1>0$, the limit of $f$ gives $\delta_1>0$ such that $0<|z|<\delta_1$ implies $|f(z)|<\epsilon_1$. Let $\delta=\min\{\delta_1,R\}$. Then for $0<|z|<\delta$,

$$
|f(z)g(z)-0|=|f(z)g(z)|\le M|f(z)|.
$$

If $M>0$, choose $\epsilon_1=\epsilon/M$. Then for $0<|z|<\delta$,

$$
|f(z)g(z)|\le M|f(z)|<M\epsilon_1=\epsilon.
$$

If $M=0$, the product is zero for $|z|<R$, and the claim is clear.

### Problem 5: a harmonic logarithm

Since $|z|=\sqrt{x^2+y^2}$, we have $|z|^2=x^2+y^2=z\bar z$. Take $u(x,y)=\ln(x^2+y^2)=2\ln|z|$ and $v(x,y)=0$, so $v_x=v_y=0$. For $(x,y)\ne(0,0)$,

$$
\begin{aligned}
u_x&=\frac{2x}{x^2+y^2}, & u_y&=\frac{2y}{x^2+y^2},\\
u_{xx}&=\frac{2(x^2+y^2)-4x^2}{(x^2+y^2)^2}
=\frac{-2x^2+2y^2}{(x^2+y^2)^2},\\
u_{yy}&=\frac{2(x^2+y^2)-4y^2}{(x^2+y^2)^2}
=\frac{2x^2-2y^2}{(x^2+y^2)^2}.
\end{aligned}
$$

Thus $u_{xx}+u_{yy}=0$, and $\ln(x^2+y^2)$ is harmonic on $\mathbb R^2\setminus\{(0,0)\}$. It is the real part of $2\operatorname{Log}z$ on each slit plane.

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

---
title: "Cauchy’s theorem and integral formula problems"
---

> [!TLDR]
> Deform contours within analytic regions and use Cauchy’s integral formula to recover values and derivatives. Cauchy's inequality then gives Liouville's theorem and the mean value theorem.

## Overview

Parametrizing a contour and integrating directly is often long. Analyticity gives shortcuts:

1. The Cauchy–Goursat theorem: the integral of an analytic function around a closed contour is zero.
2. Contour deformation: you can move a contour through a region where the function is analytic without changing the integral.
3. The Cauchy integral formula: one singular point inside the contour gives the value $2\pi i f(z_0)$.
4. The derivative formula and Cauchy's inequality, which give Liouville's theorem and the mean value theorem.

This note follows that order. Each step uses the previous one.

## Path independence

Suppose $f$ is continuous in a domain $D$, an open connected set. These three conditions are equivalent:

1. The function $f$ has an antiderivative $F$ in $D$, with $F'(z)=f(z)$ throughout the domain.
2. Integrals along paths in $D$ are path independent. When $F$ is an antiderivative, the common value from $z_1$ to $z_2$ is $\int_{z_1}^{z_2}f(z)\,dz=F(z_2)-F(z_1)$.
3. For each closed contour $C$ in $D$, $\int_C f(z)\,dz=0$.

The Cauchy–Goursat theorem gives a simple test for condition 3.

## The Cauchy–Goursat theorem

> [!note]
> **Cauchy–Goursat theorem.** If $f$ is analytic on and inside a simple closed contour $C$, then $\int_C f(z)\,dz=0$.

### Green's theorem

Let $D$ be a region in $\mathbb R^2$ bounded by a positively oriented simple closed contour $\Gamma$. Suppose $P$ and $Q$ are defined on a larger open set that contains the region and have continuous first partial derivatives there. Positive orientation means that $D$ is on the left as you move along $\Gamma$.

![[Kyle Kabasares - Complex Variables - Positive boundary orientation in Green theorem.png|**Fig. 101** The arrows follow $\Gamma$ with $D$ on the left.]]

$$
\int_\Gamma P\,dx+Q\,dy
=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,dx\,dy.
$$

**Example.** Use Green's theorem to evaluate $\int_C y^3\,dx-x^3\,dy$, where $C$ is the positively oriented circle of radius $2$ about the origin. Set $P=y^3$ and $Q=-x^3$. Then $P_y=3y^2$ and $Q_x=-3x^2$, which gives

$$
\int_C y^3\,dx-x^3\,dy=-3\iint_D(x^2+y^2)\,dx\,dy.
$$

Use $x=r\cos\theta$, $y=r\sin\theta$, and $dx\,dy=r\,dr\,d\theta$ on the disk $D$:

$$
-3\int_0^{2\pi}\int_0^2 r^3\,dr\,d\theta
=-6\pi\left[\frac{r^4}{4}\right]_0^2
=-24\pi.
$$

### Proof with Green's theorem

Let $C$ be a simple closed contour parametrized by $z(t)$, $t\in[a,b]$, with $z(a)=z(b)$.

![[Kyle Kabasares - Complex Variables - Simple closed contour with matching parameter endpoints.png|**Fig. 102** The contour is traversed counterclockwise and returns to its starting point.]]

The contour integral and its component formulas are

$$
\begin{aligned}
\int_C f(z)\,dz&=\int_a^b f(z(t))z'(t)\,dt,\\
f(z)&=u(x,y)+iv(x,y),\\
z(t)&=x(t)+iy(t),\\
z'(t)&=x'(t)+iy'(t).
\end{aligned}
$$

Multiply $f(z(t))=u+iv$ by $z'(t)=x'+iy'$ and separate the real and imaginary parts:

$$
\int_C f(z)\,dz
=\int_a^b(ux'-vy')\,dt+i\int_a^b(vx'+uy')\,dt.
$$

Each part is a real line integral $\int_C\vec F\cdot d\vec r$, with the dot product $\langle a_1,a_2\rangle\cdot\langle b_1,b_2\rangle=a_1b_1+a_2b_2$. The fields are $\vec F_1(x,y)=\langle u,-v\rangle$ and $\vec F_2(x,y)=\langle v,u\rangle$:

$$
\int_C f(z)\,dz=\int_C\vec F_1\cdot d\vec r+i\int_C\vec F_2\cdot d\vec r.
$$

Apply Green's theorem to each line integral on the positively oriented contour $C$ and its interior $D$:

$$
\int_C f(z)\,dz
=\iint_D(-v_x-u_y)\,dx\,dy
+i\iint_D(u_x-v_y)\,dx\,dy.
$$

The Cauchy–Riemann equations $u_x=v_y$ and $u_y=-v_x$ make both integrands zero. So $\int_C f(z)\,dz=0$. This proof needs the assumptions of Green's theorem, in particular continuous first partial derivatives of $u$ and $v$.

### Goursat's contribution

Goursat proved the theorem without the extra assumption that $f'$ is continuous. Analyticity alone is sufficient. (The derivative formula below then shows that $f'$ is automatically continuous.)

**Example.** For an integer $n>1$, $f(z)=z^{-n}$ is analytic everywhere in $\mathbb C$ except at $z=0$. Take a simple closed contour whose interior does not contain the origin. There are two ways to see that the integral is zero:

- $f$ has the antiderivative $F(z)=z^{-n+1}/(-n+1)$ away from $0$, so condition 3 of path independence holds.
- $f$ is analytic on and inside this contour, so the Cauchy–Goursat theorem applies.

![[Kyle Kabasares - Complex Variables - Contour excluding the origin for a negative power.png|**Fig. 103** The loop $C$ lies away from the origin and does not enclose it.]]

**Example.** Show that the integral of $\operatorname{sech}z=1/\cosh z$ around $|z|=1$ is zero. The denominator $\cosh z=(e^z+e^{-z})/2$ is entire. It is zero exactly when $e^{2z}=-1$. Write $z=x+iy$:

$$
-1=e^{2x}\bigl(\cos(2y)+i\sin(2y)\bigr).
$$

The imaginary part gives $\sin(2y)=0$, so $2y=k\pi$. The real part gives $e^{2x}(-1)^k=-1$, so $x=0$ and $k$ is odd. Thus the zeros are $z=ik\pi/2$ for odd $k$. Their moduli are at least $\pi/2>1$, so $\operatorname{sech}z$ is analytic on and inside $|z|=1$, and Cauchy–Goursat gives zero.

## The ML inequality

Let $C$ be a contour of length $L$ and let $f$ be piecewise continuous on $C$. If $|f(z)|\le M$ for all $z$ on $C$, then

$$
\left|\int_C f(z)\,dz\right|\le ML.
$$

The idea: the integral cannot be larger than the largest value of the integrand times the length of the path.

**Example 1.** Show without evaluating that, for the circle $C$ given by $|z|=4$,

$$
\left|\int_C\frac{e^z}{z+1}\,dz\right|\le \frac{8\pi e^4}{3}.
$$

First find an upper bound $M$ for the modulus of the integrand. To bound a quotient, bound the numerator from above and the denominator from below. On $|z|=4$, the reverse triangle inequality gives $|z+1|\ge|z|-1=3$. Also $|e^z|=e^{\operatorname{Re}z}\le e^4$, so

$$
\left|\frac{e^z}{z+1}\right|\le\frac{e^4}{3}.
$$

The circle has length $L=2\pi(4)=8\pi$. The ML inequality gives the stated bound.

**Discussion problem 1.** Estimate $\left|\int_C z/(z-1)\,dz\right|$ for $C$ given by $|z|=3$. On $C$, $|z|=3$ and $|z-1|\ge|z|-1=2$, so

$$
\left|\frac{z}{z-1}\right|\le\frac32,
\qquad
\left|\int_C\frac{z}{z-1}\,dz\right|\le\frac32\cdot6\pi=9\pi.
$$

The Cauchy integral formula below gives the exact value. With $f(z)=z$ and $z_0=1$ inside $C$, the integral is $2\pi i f(1)=2\pi i$, with modulus $2\pi\approx6.3$. This is well below the bound $9\pi\approx28.3$: the ML bound is safe but not sharp.

## Contour deformation

### One singular region inside

Let $C_1$ be an inner contour and $C_2$ an outer contour, both counterclockwise. Suppose all points where $f$ is not analytic are inside $C_1$, and $f$ is analytic on the region between $C_1$ and $C_2$, including both contours.

Cut the region between the contours into two pieces with two connecting segments $L_1$ and $L_2$. Each piece has a closed boundary with no singular point inside.

![[Kyle Kabasares - Complex Variables - Splitting the region between nested contours.png|**Fig. 104** Two connecting arcs divide the shaded region between the contours into $D_1$ and $D_2$. The crosses mark points inside $C_1$.]]

![[Kyle Kabasares - Complex Variables - Upper and lower boundaries for contour deformation.png|**Fig. 105** The upper and lower pieces each have a closed boundary. Their directions along the shared segments are opposite.]]

The upper boundary uses $L_1$, $-C_{1,\mathrm{upper}}$, $L_2$, and $C_{2,\mathrm{upper}}$. The lower boundary uses $-L_1$, $-C_{1,\mathrm{lower}}$, $-L_2$, and $C_{2,\mathrm{lower}}$. By Cauchy–Goursat, each boundary integral is zero.

Now add the two boundary integrals. Each connecting segment occurs once in each direction, and $\int_{-L}f(z)\,dz=-\int_{L}f(z)\,dz$, so the segments cancel. The two halves of each contour join into the full contour:

$$
0=\int_{-C_1}f(z)\,dz+\int_{C_2}f(z)\,dz
=-\int_{C_1}f(z)\,dz+\int_{C_2}f(z)\,dz.
$$

Thus

$$
\int_{C_2}f(z)\,dz=\int_{C_1}f(z)\,dz.
$$

In words: you can shrink or deform a contour freely, as long as it does not pass over a point where $f$ is not analytic.

```manim
const { Polygon, Dot, Arrow, MathTex, ValueTracker, Create, FadeIn, Write, Transform, smooth } = manim;

const c = [-3.0, -0.3, 0];
const shape = (s) => {
  const pts = [];
  for (let k = 0; k < 90; k++) {
    const th = 2 * Math.PI * k / 90;
    const rOut = 2.4 + 0.35 * Math.cos(3 * th) + 0.2 * Math.sin(2 * th);
    const r = (1 - s) * rOut + s * 0.55;
    pts.push([c[0] + r * Math.cos(th), c[1] + r * Math.sin(th), 0]);
  }
  return pts;
};

const z0 = new Dot({ point: c, color: '#f2c94c' });
const z0Label = new MathTex({ latex: String.raw`z_0`, fontSize: 32, color: '#f2c94c' });
await z0Label.waitForRender();
z0Label.moveTo([c[0] + 0.05, c[1] - 0.3, 0]);
const sing = new MathTex({ latex: String.raw`\times`, fontSize: 44, color: '#e74c3c' });
await sing.waitForRender();
sing.moveTo([c[0] + 3.2, c[1] + 2.4, 0]);
const singLabel = new MathTex({ latex: String.raw`\text{not analytic}`, fontSize: 26, color: '#e74c3c' });
await singLabel.waitForRender();
singLabel.moveTo([c[0] + 3.2, c[1] + 2.85, 0]);

const contour = new Polygon({ vertices: shape(0), color: '#5b8def', fillOpacity: 0 });
const cLabel = new MathTex({ latex: String.raw`C`, fontSize: 34, color: '#5b8def' });
await cLabel.waitForRender();
cLabel.moveTo([c[0] - 2.2, c[1] + 2.0, 0]);
await scene.play(new Create(contour), new FadeIn(z0), new FadeIn(z0Label), new FadeIn(sing), new FadeIn(singLabel), new FadeIn(cLabel));

const formula = new MathTex({ latex: String.raw`\oint_C \frac{f(z)}{z-z_0}\,dz = 2\pi i\,f(z_0)`, fontSize: 38 });
await formula.waitForRender();
formula.moveTo([3.3, 1.4, 0]);
const note = new MathTex({ latex: String.raw`\text{same value for every } C`, fontSize: 30, color: '#bbbbbb' });
await note.waitForRender();
note.moveTo([3.3, 0.5, 0]);
await scene.play(new Write(formula), new FadeIn(note));

const s = new ValueTracker(0);
contour.addUpdater((m) => { m.become(new Polygon({ vertices: shape(s.getValue()), color: '#5b8def', fillOpacity: 0 })); });
await scene.play(s.animateTo(1, { duration: 4, rateFunc: smooth }));
contour.clearUpdaters();
await scene.wait(1);

const outer = new Polygon({ vertices: shape(0), color: '#5b8def', fillOpacity: 0, strokeOpacity: 0.6 });
const up = new Arrow({ start: [c[0] + 0.6, c[1] + 0.14, 0], end: [c[0] + 2.7, c[1] + 0.14, 0], color: '#2ecc71', buff: 0 });
const down = new Arrow({ start: [c[0] + 2.7, c[1] - 0.14, 0], end: [c[0] + 0.6, c[1] - 0.14, 0], color: '#2ecc71', buff: 0 });
const cancel = new MathTex({ latex: String.raw`\int_{L}+\int_{-L}=0`, fontSize: 32, color: '#2ecc71' });
await cancel.waitForRender();
cancel.moveTo([3.3, -0.6, 0]);
const result = new MathTex({ latex: String.raw`\oint_{C_2} f\,dz=\oint_{C_1} f\,dz`, fontSize: 36 });
await result.waitForRender();
result.moveTo([3.3, -1.7, 0]);
const c2Label = new MathTex({ latex: String.raw`C_2`, fontSize: 34, color: '#5b8def' });
await c2Label.waitForRender();
c2Label.moveTo([c[0] - 2.2, c[1] + 2.0, 0]);
const c1Label = new MathTex({ latex: String.raw`C_1`, fontSize: 30, color: '#5b8def' });
await c1Label.waitForRender();
c1Label.moveTo([c[0] - 0.55, c[1] + 0.75, 0]);
await scene.play(new Create(outer), new Transform(cLabel, c2Label), new FadeIn(c1Label));
await scene.play(new Create(up), new Create(down), new FadeIn(cancel));
await scene.play(new Write(result));
await scene.wait(2);
```

**Fig. 105a** The contour $C$ shrinks onto a small circle around $z_0$. It never crosses the point where the integrand is not analytic, so the integral keeps the value $2\pi i f(z_0)$. In the second part, the outer and inner contours are joined by a cut. The two cut segments (green) are traversed in opposite directions and cancel, which leaves $\oint_{C_2}=\oint_{C_1}$.

### Several singular points

If $f$ is analytic on and inside $C$ except at $z_1,z_2,z_3$, put three small contours $C_1,C_2,C_3$ around these points. With all contours counterclockwise, the same cutting argument gives

$$
\int_C f(z)\,dz=\int_{C_1}f(z)\,dz+\int_{C_2}f(z)\,dz+\int_{C_3}f(z)\,dz.
$$

![[Kyle Kabasares - Complex Variables - Three inner contours around exceptional points.png|**Fig. 106** The outer contour $C$ encloses three smaller contours, each around one exceptional point.]]

### Multiply connected regions

In a simply connected domain, the integral of an analytic function around every closed contour is zero. A region with holes is multiply connected. Let $C$ be its outer boundary and $C_j$ the boundaries of the holes. If $f$ is analytic on the region and on its boundary, then

$$
\int_C f(z)\,dz+\sum_{j=1}^n\int_{C_j}f(z)\,dz=0,
$$

where the outer boundary is counterclockwise and the inner boundaries are clockwise. With this orientation, the region is always on the left. If all the $C_j$ are taken counterclockwise instead, this is the formula of the previous subsection.

![[Kyle Kabasares - Complex Variables - Boundary orientation in a region with a hole.png|**Fig. 107** The connecting segments are traversed in both directions. The outer and inner boundaries have opposite orientations.]]

## The basic integrals $\int dz/(z-z_0)^n$

Let $C$ be a positively oriented simple closed contour with $z_0$ in its interior, and let $f(z)=1/(z-z_0)$. The only singular point is $z_0$, so deform $C$ to a small circle $C_1$ of radius $R$ centered at $z_0$.

![[Kyle Kabasares - Complex Variables - Small circle centered at z0 inside an outer contour.png|**Fig. 108** The inner circle surrounds $z_0$ and lies entirely inside $C$.]]

Parametrize the small circle by $z(\theta)=z_0+Re^{i\theta}$, $0\le\theta\le2\pi$. Then $z'(\theta)=iRe^{i\theta}$ and $z-z_0=Re^{i\theta}$, so

$$
\int_C\frac{dz}{z-z_0}
=\int_{C_1}\frac{dz}{z-z_0}
=\int_0^{2\pi}\frac{iRe^{i\theta}}{Re^{i\theta}}\,d\theta
=2\pi i.
$$

For an integer $n>1$, the same circle gives

$$
\int_{C_1}\frac{dz}{(z-z_0)^n}
=iR^{1-n}\int_0^{2\pi}e^{i(1-n)\theta}\,d\theta
=iR^{1-n}\left[\frac{e^{i(1-n)\theta}}{i(1-n)}\right]_0^{2\pi}
=0,
$$

because the exponential has the same value at $0$ and $2\pi$. Only the power $n=1$ gives a nonzero result. The value does not depend on $R$ or on the shape of $C$.

## The Cauchy integral formula

> [!note]
> **Cauchy integral formula.** Let $f$ be analytic on and inside a positively oriented simple closed contour $C$. If $z_0$ is interior to $C$, then
>
> $$
> f(z_0)=\frac{1}{2\pi i}\int_C\frac{f(z)}{z-z_0}\,dz,
> \qquad
> \int_C\frac{f(z)}{z-z_0}\,dz=2\pi i f(z_0).
> $$

This is a surprising result: the values of $f$ on the boundary determine its values everywhere inside.

### Proof

**Idea.** Shrink the contour to a small circle. On a very small circle, $f(z)$ is almost the constant $f(z_0)$, and the basic integral gives $2\pi i f(z_0)$.

Choose $\rho>0$ so that $C_\rho$, the circle $|z-z_0|=\rho$, lies entirely inside $C$. The integrand $f(z)/(z-z_0)$ is analytic between and on the two contours, so contour deformation gives

$$
\int_C\frac{f(z)}{z-z_0}\,dz
=\int_{C_\rho}\frac{f(z)}{z-z_0}\,dz.
$$

Subtract $2\pi i f(z_0)=f(z_0)\int_{C_\rho}dz/(z-z_0)$:

$$
\begin{aligned}
\int_C\frac{f(z)}{z-z_0}\,dz-2\pi i f(z_0)
&=\int_{C_\rho}\frac{f(z)}{z-z_0}\,dz
-f(z_0)\int_{C_\rho}\frac{dz}{z-z_0}\\
&=\int_{C_\rho}\frac{f(z)-f(z_0)}{z-z_0}\,dz.
\end{aligned}
$$

Now show that this difference is zero. For every $\epsilon>0$, continuity at $z_0$ gives $\delta>0$ such that $|f(z)-f(z_0)|<\epsilon$ when $|z-z_0|<\delta$. Choose $\rho<\delta$ with $C_\rho$ inside $C$.

![[Kyle Kabasares - Complex Variables - Contours for the Cauchy integral formula estimate.png|**Fig. 109** The inner circle $C_\rho$ is centered at $z_0$ and both contours have positive orientation.]]

On $C_\rho$, the modulus of the difference quotient is less than $\epsilon/\rho$. The circle has length $2\pi\rho$. With arc length $ds$,

$$
\left|\int_{C_\rho}\frac{f(z)-f(z_0)}{z-z_0}\,dz\right|
\le\int_{C_\rho}\frac{|f(z)-f(z_0)|}{|z-z_0|}\,ds
\le\frac{\epsilon}{\rho}(2\pi\rho)=2\pi\epsilon.
$$

The left side of the previous display does not depend on $\rho$ or $\epsilon$, and it is at most $2\pi\epsilon$ for every $\epsilon>0$. So it is zero, which proves the formula.

### Contours that are not simple

A simple curve has no self-intersections. For a figure-eight path, split the curve at its crossing into two simple loops and apply the formula to each loop.

![[Kyle Kabasares - Complex Variables - Figure eight split into two loops.png|**Fig. 110** The two lobes of the self-intersecting path are labeled $C_1$ and $C_2$.]]

A contour can also consist of several differentiable pieces, such as the sides of a polygon.

![[Kyle Kabasares - Complex Variables - Piecewise differentiable polygon contour.png|**Fig. 111** Four straight segments form a closed contour oriented counterclockwise.]]

### Examples

**Example.** Let $f(z)=(z+1)^2$ and let $C$ be the counterclockwise circle centered at $1$ with radius $5$. The function $f$ is entire, and $1$ is inside $C$, so

$$
\int_C\frac{f(z)}{z-1}\,dz=2\pi i f(1)
=2\pi i(1+1)^2=\boxed{8\pi i}.
$$

![[Kyle Kabasares - Complex Variables - Circle centered at one with a distant real point.png|**Fig. 112** The sketch marks the center $1$ and the distant real point $1000$ outside the circle.]]

To check directly, use $z(\theta)=1+5e^{i\theta}$, $0\le\theta\le2\pi$. Then $z'(\theta)/(z(\theta)-1)=i$ and $f(z(\theta))=(5e^{i\theta}+2)^2$, so

$$
\begin{aligned}
\int_C\frac{f(z)}{z-1}\,dz
&=i\int_0^{2\pi}(5e^{i\theta}+2)^2\,d\theta\\
&=i\int_0^{2\pi}(25e^{2i\theta}+20e^{i\theta}+4)\,d\theta
=8\pi i.
\end{aligned}
$$

The two nonconstant exponentials integrate to zero over the full turn. If the point were outside the contour, for example $z_0=1000$, Cauchy–Goursat would give zero instead.

**Example 1.** Evaluate $\int_C dz/(z^2-z)$ on the figure-eight path of Fig. 113. The integrand $1/(z(z-1))$ has singular points at $0$ and $1$. Split the path into the loops $C_1$ and $C_2$. The loop $C_1$ contains neither point. The loop $C_2$ encloses $0$ and leaves $1$ outside.

![[Kyle Kabasares - Complex Variables - Two loops with only the larger enclosing zero.png|**Fig. 113** The small left loop is $C_1$. The larger loop $C_2$ contains the origin.]]

By Cauchy–Goursat, the $C_1$ integral is zero. On $C_2$, use $f(z)=1/(z-1)$, which is analytic on and inside $C_2$:

$$
\int_{C_2}\frac{dz}{z^2-z}
=\int_{C_2}\frac{1/(z-1)}{z-0}\,dz
=2\pi i f(0)=-2\pi i.
$$

> [!note]
> When one figure-eight is traversed once, its two lobes usually have opposite senses: one is counterclockwise and the other is clockwise. The result $-2\pi i$ assumes that $C_2$ is counterclockwise. If $C_2$ is clockwise, the result is $+2\pi i$.

Partial fractions give the same result: $1/(z^2-z)=1/(z-1)-1/z$, and only the term $-1/z$ has its singular point inside $C_2$.

**1(a).** Evaluate $\int_C \cos z/[z(z^2+8)]\,dz$ on the positively oriented square in Fig. 114.

![[Kyle Kabasares - Complex Variables - Square contour with coordinates plus and minus two.png|**Fig. 114** The square has sides on $x=\pm2$ and $y=\pm2$. It encloses $0$ and leaves $\pm i\sqrt8$ outside.]]

Since $z^2+8=(z+i\sqrt8)(z-i\sqrt8)$ and $\sqrt8\approx2.83>2$, the function $f(z)=\cos z/(z^2+8)$ is analytic on and inside the square. The integral is $2\pi i f(0)=2\pi i/8=\pi i/4$.

**1(b).** For the same square, first make the coefficient of $z$ in the denominator equal to 1:

$$
\int_C\frac{z}{2z+1}\,dz
=\int_C\frac{z/2}{z-(-1/2)}\,dz
=2\pi i\frac{-1/2}{2}
=-\frac{\pi i}{2}.
$$

**2.** On the positively oriented circle $|z-i|=2$, the singular point $2i$ is inside (distance $1$ from $i$) and $-2i$ is outside (distance $3$). Therefore

$$
\int_C\frac{dz}{z^2+4}
=\int_C\frac{1/(z+2i)}{z-2i}\,dz
=2\pi i\frac{1}{4i}
=\frac{\pi}{2}.
$$

**3(a).** The denominator $z^2+2z+2$ factors as $(z+1+i)(z+1-i)$, with roots $-1\pm i$ at distance $\sqrt2$ from the origin. The source does not record the contour. For any simple closed contour that does not enclose $-1\pm i$, for example $|z|=1$, and an entire numerator, the integrand is analytic on and inside $C$, so the integral is zero.

**3(b).** Consider $\int_C \tan z\,dz=\int_C\sin z/\cos z\,dz$. The function $\tan z$ is analytic except where $\cos z=0$, that is, at $z=\pi/2+k\pi$, $k\in\mathbb Z$. These points are all real, and the nearest ones to the origin are $\pm\pi/2\approx\pm1.57$. So for any contour inside the disk $|z|<\pi/2$, for example $|z|=1$, Cauchy–Goursat gives zero. A contour that encloses some of these points needs the residue theorem.

## The Cauchy integral formula for derivatives

> [!note]
> Suppose $f$ is analytic on and inside a positively oriented simple closed contour $C$, and $z_0$ lies inside $C$. Then for $n=0,1,2,\ldots$
>
> $$
> \int_C\frac{f(z)}{(z-z_0)^{n+1}}\,dz
> =\frac{2\pi i}{n!}f^{(n)}(z_0).
> $$

Formally, you get this formula by differentiating the Cauchy integral formula $n$ times with respect to $z_0$ under the integral sign. The lemma below justifies this step.

**Lemma.** If $f$ is continuous on $C$, then for each positive integer $n$ the function

$$
F_n(z)=\int_C\frac{f(w)}{(w-z)^n}\,dw
$$

is analytic for $z$ off $C$, and $F_n'(z)=nF_{n+1}(z)$.

**Consequence.** If $f$ is analytic in a neighborhood of $z_0$, then all derivatives $f^{(n)}(z_0)$ exist. An analytic function is infinitely differentiable. There is no real analogue of this: a real function can have one derivative and no second derivative.

**Example.** Evaluate $\int_C e^{z^2}/(z-i)^4\,dz$ for the circle centered at $0$ of radius $2$. The numerator $f(z)=e^{z^2}$ is entire, and $i$ is inside $C$. The power $4=n+1$ gives $n=3$, so the integral is $2\pi i f^{(3)}(i)/3!$. Compute

$$
\begin{aligned}
f'(z)&=2ze^{z^2},\\
f''(z)&=(2+4z^2)e^{z^2},\\
f^{(3)}(z)&=(12z+8z^3)e^{z^2}.
\end{aligned}
$$

Then $f^{(3)}(i)=(12i+8i^3)e^{-1}=4i/e$, so

$$
\int_C\frac{e^{z^2}}{(z-i)^4}\,dz
=\frac{2\pi i(4i)}{6e}
=\boxed{-\frac{4\pi}{3e}}.
$$

### How to evaluate contour integrals

1. For an open contour, parametrize $C$ and evaluate directly, or use an antiderivative when one exists on a domain that contains the path.
2. For a closed contour, check where the integrand is not analytic.
   - If $f$ is analytic on and inside a simple closed contour, Cauchy–Goursat gives zero.
   - If there is one singular point $z_0$ inside $C$, write the integrand as $g(z)/(z-z_0)^k$ with $g$ analytic on and inside $C$, and use the (derivative) formula.
   - If there are several singular points, deform $C$ into small contours around each point, or use partial fractions.
   - Otherwise, parametrize and evaluate directly, possibly after deforming the contour.

## Cauchy's inequality and its consequences

### Cauchy's inequality

Suppose $f$ is analytic on and inside the positively oriented circle $C_R$ of radius $R$ centered at $z_0$. Let $M_R$ be the maximum of $|f(z)|$ on $C_R$. Then

$$
|f^{(n)}(z_0)|\le\frac{n!M_R}{R^n},\qquad n=0,1,2,\ldots.
$$

![[Kyle Kabasares - Complex Variables - Circle for the Cauchy derivative estimate.png|**Fig. 115** The radius from $z_0$ to the circle is $R$.]]

**Proof.** Solve the derivative formula for $f^{(n)}(z_0)$, which gives the coefficient $n!/(2\pi i)$. Use $z(t)=z_0+Re^{it}$ for one full turn. On $C_R$, $|z-z_0|=R$, so the modulus of the integrand is at most $M_R/R^{n+1}$. The circle has length $2\pi R$. The ML inequality gives

$$
|f^{(n)}(z_0)|
=\frac{n!}{2\pi}\left|\int_{C_R}\frac{f(z)}{(z-z_0)^{n+1}}\,dz\right|
\le\frac{n!}{2\pi}\frac{M_R}{R^{n+1}}\,2\pi R
=\frac{n!M_R}{R^n}.
$$

![[Kyle Kabasares - Complex Variables - Radius R for the derivative bound.png|**Fig. 116** The circle used in the estimate has center $z_0$ and radius $R$.]]

The maximum $M_R$ exists because $|f|$ is continuous on the circle, a closed and bounded set. This is the extreme value theorem, as for a continuous function on a closed real interval.

![[Kyle Kabasares - Complex Variables - Maximum on a closed real interval.png|**Fig. 117** The extreme value theorem is illustrated by a continuous graph with a marked maximum on $[a,b]$.]]

### Liouville's theorem

> [!note]
> **Liouville's theorem.** Every bounded entire function is constant.

**Proof.** Suppose $|f(z)|\le M$ for all $z$. Fix any $z_0$. Because $f$ is entire, Cauchy's inequality holds for circles of every radius $R$. For $n=1$,

$$
|f'(z_0)|\le\frac{M_R}{R}\le\frac{M}{R}.
$$

Let $R\to\infty$. The right side goes to $0$, so $f'(z_0)=0$. This is true for every $z_0$, so $f'\equiv0$ and $f$ is constant on the connected set $\mathbb C$.

For example, $\sin z$ is entire and not constant, so it cannot be bounded. This agrees with $\sin(\pi/2-100i)=\cosh100$.

### Linear growth

**Example.** Let $f$ be entire with $|f(z)|\le A|z|$ for a fixed positive real $A$. Show that $f(z)=a_1z$ with $a_1\in\mathbb C$ and $|a_1|\le A$.

Fix $z_0$ and use the circle $C_R$, $z(\theta)=z_0+Re^{i\theta}$. On $C_R$, the triangle inequality gives

$$
|f(z(\theta))|\le A|z_0+Re^{i\theta}|\le A(|z_0|+R),
$$

so $M_R\le A(|z_0|+R)$. Cauchy's inequality at the center $z_0$ gives

$$
|f^{(n)}(z_0)|\le\frac{n!M_R}{R^n}
\le\frac{n!A(|z_0|+R)}{R^n}.
$$

For $n\ge2$, the right side goes to $0$ as $R\to\infty$, so $f^{(n)}(z_0)=0$. In particular $f''(z_0)=0$ for every $z_0$, so $f$ is affine: $f(z)=a_0+a_1z$. The bound $|f(0)|\le A\cdot0$ gives $a_0=f(0)=0$. Finally $|a_1|=|f(z)/z|\le A$ for $z\ne0$.

Liouville's theorem is the case of bounded growth. In general, an entire function with $|f(z)|\le A|z|^k$ is a polynomial of degree at most $k$.

### The fundamental theorem of algebra

Every polynomial $P$ of positive degree has a root in $\mathbb C$.

**Proof sketch.** Suppose $P(z)\ne0$ for all $z$. Then $1/P$ is entire. Because $|P(z)|\to\infty$ as $|z|\to\infty$, there is an $R$ with $|1/P(z)|\le1$ for $|z|>R$. On the closed disk $|z|\le R$, the continuous function $|1/P|$ has a maximum. So $1/P$ is bounded, and Liouville's theorem makes it constant. Then $P$ is constant, which contradicts positive degree.

Apply the theorem again to $P(z)/(z-z_1)$, and so on. This gives the complete factorization $P(z)=a_n\prod_{j=1}^n(z-z_j)$.

## Gauss's mean value theorem

Suppose $f$ is analytic in a simply connected domain $D$ that contains the circle $C_R$ given by $|z-z_0|=R$. Then the value at the center is the average of the values on the circle:

$$
f(z_0)=\frac{1}{2\pi}\int_0^{2\pi} f(z_0+Re^{i\theta})\,d\theta.
$$

![[Kyle Kabasares - Complex Variables - Disk within the mean value theorem domain.png|**Fig. 118** The circle of radius $R$ centered at $z_0$ and the disk it encloses lie inside $D$.]]

**Proof.** Put $z=z_0+Re^{i\theta}$ in Cauchy's formula. The factor $Re^{i\theta}$ cancels, and the factor $i$ cancels with the one in the prefactor:

$$
\begin{aligned}
f(z_0)
&=\frac{1}{2\pi i}\int_{C_R}\frac{f(z)}{z-z_0}\,dz\\
&=\frac{1}{2\pi i}\int_0^{2\pi}
\frac{f(z_0+Re^{i\theta})}{Re^{i\theta}}\,iRe^{i\theta}\,d\theta
=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+Re^{i\theta})\,d\theta.
\end{aligned}
$$

For $f=u+iv$, take the real and imaginary parts of the formula separately. Both parts of an analytic function have the mean value property:

$$
\begin{aligned}
u(z_0)&=\frac{1}{2\pi}\int_0^{2\pi}u(z_0+Re^{i\theta})\,d\theta,\\
v(z_0)&=\frac{1}{2\pi}\int_0^{2\pi}v(z_0+Re^{i\theta})\,d\theta.
\end{aligned}
$$

**Example.** Find the average of $u(x,y)=x^2-y^2-x$ on the circle centered at $(0,1)$ with radius $2$. The function satisfies $u_{xx}+u_{yy}=0$. It is the real part of $f(z)=z^2-z$, whose imaginary part is $v(x,y)=2xy-y$.

![[Kyle Kabasares - Complex Variables - Mean value example circle centered at i.png|**Fig. 119** The example averages values on the circle of radius $2$ around $i$.]]

By the mean value property, the average is the value at the center: $u(0,1)=0-1-0=-1$. No integration is necessary.

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

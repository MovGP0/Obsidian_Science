---
title: "Partial derivatives and constrained extrema"
---

> [!TLDR]
> Test multivariable limits, find tangent planes and gradients, and compare interior and boundary extrema.

## Worked lecture material

### Projectile motion with a three-dimensional launch direction

Both examples resolve a launch velocity into Cartesian components with spherical angles and then integrate a constant acceleration twice.

**First example.** The initial speed is $\quantity{240}{m\,s^{-1}}$. The calculation uses azimuth $\mechanical{\theta}=3\pi/4$ measured from east toward north and inclination $\mechanical{\phi}=\pi/3$ from the positive vertical. (The compass sketch marks $\pi/3$ from west, which would give an azimuth of $2\pi/3$. The calculation uses $3\pi/4$.)

![[Kyle Kabasares - Calculus III - Vector Calculus - Projectile compass direction.png|**Fig. 77** The horizontal launch direction points northwest. The angle in the sketch and the angle used in the component calculation differ.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Projectile inclination.png|**Fig. 78** The inclination is $\pi/3$ from the vertical.]]

Using the spherical-coordinate direction vector,

$$
\mechanical{\mathbf v}(0)=
(\quantity{240}{m\,s^{-1}})
\left\langle
\cos\left(\frac{3\pi}{4}\right)\sin\left(\frac{\pi}{3}\right),
\sin\left(\frac{3\pi}{4}\right)\sin\left(\frac{\pi}{3}\right),
\cos\left(\frac{\pi}{3}\right)
\right\rangle.
$$

The acceleration is $\langle0,0,-10\rangle$ in $\unit{m\,s^{-2}}$. With numerical time in seconds, integration gives the velocity in $\unit{m\,s^{-1}}$ and the position in $\unit{m}$:

$$
\begin{aligned}
\mechanical{\mathbf v}(t)&=\langle-60\sqrt6,60\sqrt6,120-10t\rangle,\\
\mechanical{\mathbf r}(t)&=\langle-60t\sqrt6,60t\sqrt6,120t-5t^2\rangle.
\end{aligned}
$$

The projectile starts at the origin. The horizontal speed is $120\sqrt3\,\unit{m\,s^{-1}}\approx\quantity{208}{m\,s^{-1}}$ toward the northwest, and the vertical speed decreases by $\quantity{10}{m\,s^{-1}}$ every second.

**Second example.** The projectile again has numerical acceleration $\mechanical{\mathbf a}=\langle0,0,-10\rangle$. Its initial velocity is $\mechanical{\mathbf v}_0=\langle\mechanical{v}_{0x},\mechanical{v}_{0y},\mechanical{v}_{0z}\rangle$. The launch angles in this example are $\pi/6$ from the vertical and azimuth $5\pi/4$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Practice projectile direction.png|**Fig. 90** The sketch marks the inclination and azimuth used in the initial velocity.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Spherical coordinate components.png|**Fig. 91** The horizontal projection is $r=\rho\sin\phi$, giving $x=r\cos\theta$ and $y=r\sin\theta$. The vertical component is $z=\rho\cos\phi$.]]

In the numerical units of the exercise, the spherical components give

$$
\mechanical{\mathbf v}_0
=\left\langle
120\sin\left(\frac{\pi}{6}\right)\cos\left(\frac{5\pi}{4}\right),
120\sin\left(\frac{\pi}{6}\right)\sin\left(\frac{5\pi}{4}\right),
120\cos\left(\frac{\pi}{6}\right)
\right\rangle
=\langle-30\sqrt2,\,-30\sqrt2,\,60\sqrt3\rangle.
$$

The horizontal part points southwest because the azimuth $5\pi/4$ lies in the third quadrant.

Integrate the acceleration, then the velocity:

$$
\begin{aligned}
\mechanical{\mathbf v}(t)
&=\langle\mechanical{v}_{0x},\mechanical{v}_{0y},\mechanical{v}_{0z}-10t\rangle,\\
\mechanical{\mathbf r}(t)
&=\langle
\mechanical{v}_{0x}t+\mechanical{x}_0,\,
\mechanical{v}_{0y}t+\mechanical{y}_0,\,
\mechanical{v}_{0z}t-5t^2+\mechanical{z}_0
\rangle.
\end{aligned}
$$

Each integration adds a constant: the initial velocity in the first step and the initial position $(\mechanical{x}_0,\mechanical{y}_0,\mechanical{z}_0)$ in the second step. To find a time, for example the landing time, set one component equal to its target value and solve for $t$.


### Multivariable functions

A scalar function of two variables sends an input pair $(x,y)$ in a domain in $\mathbb R^2$ to a real value $z=f(x,y)$.

For $f(x,y)=\sqrt{x}+\sqrt{3-y}$, the domain is $x\ge0$ and $y\le3$. For instance $f(1,2)=2$. The domain is the quarter-plane to the right of the $y$-axis and below the line $y=3$; $y$ can be arbitrarily negative. The range is $[0,\infty)$ because $f(0,3)=0$ and $f(x,3)=\sqrt{x}$ takes all nonnegative values.

For $f(x,y)=\sqrt{y-x}\ln(x+y)$, the square root requires $y\ge x$ and the logarithm requires $y>-x$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Domain of square root and logarithm.png|**Fig. 79** The domain lies above both lines, including the allowable part of $y=x$ and excluding $y=-x$.]]

For $f(x,y)=e^{\sqrt{4-x^2-y^2}}$, the domain is the closed disk $x^2+y^2\le4$. The square root ranges from $0$ to $2$, so $1\le f(x,y)\le e^2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Disk domain and exponential range.png|**Fig. 80** The disk has radius $2$, and the vertical range extends from $1$ to $e^2$.]]

### Traces and contours of the exponential surface

For $f(x,y)=e^{\sqrt{4-x^2-y^2}}$, the trace at $x=0$ is $f(0,y)=e^{\sqrt{4-y^2}}$ for $|y|\le2$. The traces at $x=\pm\sqrt3$ both have $f(\pm\sqrt3,y)=e^{\sqrt{1-y^2}}$ for $|y|\le1$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Exponential surface vertical traces.png|**Fig. 81** The trace at $x=0$ is higher and wider than those at $x=\pm\sqrt3$.]]

A fixed height $z$ gives a level curve or contour. There is no level curve at $z=0$. At $z=1$, the contour is $x^2+y^2=4$. At $z=2$, taking the logarithm gives $x^2+y^2=4-(\ln2)^2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Exponential surface contours.png|**Fig. 82** The level curve at $z=2$ lies inside the boundary circle at $z=1$.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Exponential dome.png|**Fig. 83** The graph rises from its circular boundary toward its maximum at the center.]]

### Level curves and intercepts of a plane

For $z=-x-2y+4$, set $z=k$ and solve to get the level line $y=-x/2+(4-k)/2$. All levels have slope $-1/2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Parallel level lines.png|**Fig. 84** The level curves of the plane are parallel lines in the $xy$-plane.]]

To find the axis intercepts, set the other two coordinates to zero. The intercepts are $(0,0,4)$, $(4,0,0)$, and $(0,2,0)$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Plane intercepts.png|**Fig. 85** The three intercepts bound the portion of the plane in the first octant.]]

### Level surfaces

For $w=f(x,y,z)$, a fixed level $w=k$ can give a surface in three dimensions. In the example $f(x,y,z)=(x-1)^2+y^2+z^2$, the levels with $k>0$ are spheres centered at $(1,0,0)$ of radius $\sqrt{k}$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Concentric level spheres.png|**Fig. 86** Level surfaces with different positive values of $k$ share the center $(1,0,0)$.]]

### Limits and continuity

For a function of one variable, continuity at an interior point $x_0$ means $\lim_{x\to x_0}f(x)=f(x_0)$. Equivalently, the limits from the left and the right both equal $f(x_0)$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Continuity in one variable.png|**Fig. 87** Both one-sided approaches to $x_0$ give the function value at $x_0$.]]

For a function with a two-dimensional domain, the limit

$$
\lim_{(x,y)\to(x_0,y_0)}f(x,y)=L
$$

requires the same value regardless of the path through the domain. The precise definition uses $\varepsilon$ and $\delta$, as in one variable. To disprove a limit, it is enough to find two paths with different limiting values. For approaches to the origin, useful test paths include $y=mx$, $y=ax^2$, $x=by^2$, $x=0$, and $y=0$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Paths to a point.png|**Fig. 88** Many straight and curved paths can approach $(x_0,y_0)$.]]

Examples of functions continuous on their natural domains include polynomials such as $xy+x^3y^5$, trigonometric functions, exponentials, logarithms, noninteger powers such as $(xy)^\pi$, and rational functions. The denominator of a rational function must be nonzero.

### Path tests and polar coordinates

First consider $f(x,y)=\log(x^2+y^2)$ away from the origin and $f(0,0)=0$. In polar coordinates $x^2+y^2=r^2$. Then $\log(r^2)\to-\infty$ as $r\to0^+$, so there is no finite limit at the origin.

![[Kyle Kabasares - Calculus III - Vector Calculus - Logarithm near the origin.png|**Fig. 89** The logarithm decreases without bound as its positive argument tends to zero.]]

For $f(x,y)=x^2/(x^2+y^2)$ off the origin and $f(0,0)=1$, approach along $y=mx$. For $x\ne0$,

$$
f(x,mx)=\frac{x^2}{x^2+m^2x^2}=\frac1{1+m^2}.
$$

The values for $m=0$ and $m=1$ differ, so the limit does not exist.

For $f(x,y)=y^4/(x^2+y^4)$ off the origin and $f(0,0)=0$, a line $y=mx$ of finite slope gives

$$
\frac{m^4x^4}{x^2+m^4x^4}
=\frac{m^4x^2}{1+m^4x^2}\longrightarrow0.
$$

Along $x=ay^2$, however,

$$
\frac{y^4}{a^2y^4+y^4}=\frac1{1+a^2}
$$

for $y\ne0$, so the limit again does not exist.

Polar coordinates offer another approach. The expression $x^2/(x^2+y^2)=\cos^2\theta$ still depends on the direction as $r\to0$. By contrast,

$$
\frac{x^4}{x^2+y^2}=r^2\cos^4\theta.
$$

This lies between $0$ and $r^2$ for all $\theta$, so its limit at the origin is $0$.

### Partial derivatives

For a function of one variable, $f'(x)=\lim_{h\to0}[f(x+h)-f(x)]/h$. For a function of two variables, differentiate along one coordinate while holding the other fixed:

$$
\begin{aligned}
f_x(x,b)
&=\left.\frac{\partial f}{\partial x}\right|_{y=b}
=\lim_{h\to0}\frac{f(x+h,b)-f(x,b)}h,\\
f_y(a,y)
&=\left.\frac{\partial f}{\partial y}\right|_{x=a}
=\lim_{h\to0}\frac{f(a,y+h)-f(a,y)}h.
\end{aligned}
$$

### Partial derivatives from contours and formulas

The contour sketch shows $f(0,1)=1$ and $f(3,1)=2$. Along $y=1$, the difference quotient estimates

$$
f_x(0,1)\approx\frac{f(3,1)-f(0,1)}3=\frac{2-1}3=\frac13.
$$

This is the slope over a finite interval. Without more information about the function, it is only an estimate of the derivative.

![[Kyle Kabasares - Calculus III - Vector Calculus - Contour estimate of a partial derivative.png|**Fig. 92** Moving from $(0,1)$ to $(3,1)$ keeps $y$ fixed while crossing from level $1$ to level $2$.]]

For $f(x,y)=3x^2y^4$, holding $y$ fixed gives $f_x=6xy^4$, and holding $x$ fixed gives $f_y=12x^2y^3$.

For the hemisphere $f(x,y)=\sqrt{4-x^2-y^2}$, the partial derivatives in the interior of its domain are

$$
f_x(x,y)=\frac{-x}{\sqrt{4-x^2-y^2}},\qquad
f_y(x,y)=\frac{-y}{\sqrt{4-x^2-y^2}}.
$$

At $(1,0)$ they are $-1/\sqrt3$ and $0$, respectively.

![[Kyle Kabasares - Calculus III - Vector Calculus - Hemisphere partial derivatives.png|**Fig. 93** The point above $(1,0)$ lies on the upper hemisphere.]]

### Tangent planes and linear approximation

The tangent line to $y=f(x)$ at $x_0$ gives the linear approximation

$$
f(x)\approx f(x_0)+f'(x_0)(x-x_0).
$$

The tangent line has the constant term $f(x_0)$ and the slope $f'(x_0)$. The tangent plane below adds one slope term for each input variable.

![[Kyle Kabasares - Calculus III - Vector Calculus - Tangent line approximation.png|**Fig. 94** The tangent line approximates the curve near the point of contact.]]

For a differentiable surface $z=f(x,y)$, put $z_0=f(x_0,y_0)$. The tangent plane is

$$
z-z_0=f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0).
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Tangent plane sketch.png|**Fig. 95** The tangent plane meets the surface at the point above $(x_0,y_0)$.]]

For $f(x,y)=x^2+y^2/4$ above $(1/2,1)$, the partial derivatives are $2x$ and $y/2$, giving slopes $1$ and $1/2$ at the point. The height is $1/4+1/4=1/2$. Therefore the tangent plane is

$$
z-\frac12=\left(x-\frac12\right)+\frac12(y-1).
$$

The tangent-plane function from the preceding example is $L(x,y)=1/2+(x-1/2)+(y-1)/2$. It gives

$$
f(0.47,1.02)\approx L(0.47,1.02)
=\frac12-0.03+\frac12(0.02)=0.48.
$$

The starting value is $f(1/2,1)=0.5$. The linear change in the plane is $\Delta z_{\mathrm{lin}}=f_x\Delta x+f_y\Delta y$, with derivatives evaluated at the starting point.

### Chain rule

For $f$ depending on $r(t)$ alone, $df/dt=(df/dr)(dr/dt)$. For two inputs depending on $t$, take $B(r,s)=20r+s^2$ with $r(t)=1+t/2$ and $s(t)=2+3t^3$. Substitution gives

$$
B(r(t),s(t))=20\left(1+\frac t2\right)+(2+3t^3)^2
=24+10t+12t^3+9t^6.
$$

Differentiating this expression gives $10+36t^2+54t^5$. The same result follows directly from the chain rule:

$$
\begin{aligned}
\frac{dB}{dt}
&=\frac{\partial B}{\partial r}\frac{dr}{dt}
+\frac{\partial B}{\partial s}\frac{ds}{dt}\\
&=20\left(\frac12\right)+2(2+3t^3)(9t^2)
=10+36t^2+54t^5.
\end{aligned}
$$

In general, for $z=z(x,y)$ with $x=x(t)$ and $y=y(t)$,

$$
\frac{dz}{dt}=\frac{\partial z}{\partial x}\frac{dx}{dt}
+\frac{\partial z}{\partial y}\frac{dy}{dt}.
$$

### Chain rule with two independent parameters

Let $B$ depend on $r(t,d)=1+d^2-4d$ and $s(t,d)=(2+3t^3)e^{dt}$. The composite function has two partial derivatives,

$$
B_t=B_r r_t+B_s s_t,\qquad B_d=B_r r_d+B_s s_d,
$$

where the left sides denote derivatives of the composite function, and $B_r,B_s$ are evaluated at $(r(t,d),s(t,d))$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Chain rule dependency paths.png|**Fig. 96** For the derivative with respect to $t$, multiply the derivatives along each path through $r$ or $s$ and add the two products.]]

For $f=f(x,y,z)$ with $x=r\cos\theta$, $y=r\sin\theta$, and $z=1-r^2$, let $F(r,\theta)$ denote the composite function. Then

$$
\begin{aligned}
F_r&=f_x x_r+f_y y_r+f_z z_r
=f_x\cos\theta+f_y\sin\theta-2rf_z,\\
F_\theta&=f_x x_\theta+f_y y_\theta+f_z z_\theta
=-rf_x\sin\theta+rf_y\cos\theta.
\end{aligned}
$$

The last term in the second line vanishes since $z_\theta=0$.

### Implicit differentiation

Suppose $f(x,y,z)=g(x,y,z)$ along functions $x(r,\theta)$, $y(r,\theta)$, and $z(r,\theta)$. Differentiating with respect to $r$ at fixed $\theta$ gives

$$
f_x x_r+f_y y_r+f_z z_r
=g_x x_r+g_y y_r+g_z z_r.
$$

Where $f_z-g_z\ne0$, solve for

$$
z_r=\frac{g_x x_r+g_y y_r-f_x x_r-f_y y_r}{f_z-g_z}.
$$

### Directional derivatives

The partial derivatives $f_x(a,b)$ and $f_y(a,b)$ give rates of change in the positive coordinate directions. To measure the rate in another direction $\mathbf v\ne\mathbf0$, take the unit vector $\mathbf u=\mathbf v/\|\mathbf v\|=\langle u_x,u_y\rangle$. Define

$$
D_{\mathbf u}f(a,b)=
\lim_{h\to0}\frac{f(a+hu_x,b+hu_y)-f(a,b)}h.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Directional derivative surface.png|**Fig. 97** The directional derivative measures how the surface height changes along a chosen input direction.]]

If $f$ is differentiable at $(a,b)$, its linear approximation along $\mathbf u$ is

$$
f(a+hu_x,b+hu_y)=f(a,b)+h f_x(a,b)u_x+h f_y(a,b)u_y+h\varepsilon(h),
$$

where $\varepsilon(h)\to0$ as $h\to0$. Subtract $f(a,b)$, divide by $h$, and take the limit. With the **gradient** $\nabla f(a,b)=\langle f_x(a,b),f_y(a,b)\rangle$,

$$
D_{\mathbf u}f(a,b)=f_x(a,b)u_x+f_y(a,b)u_y
=\nabla f(a,b)\cdot\mathbf u.
$$

When $\nabla f\ne\mathbf0$, this is $\|\nabla f\|\cos\alpha$, with $\alpha$ the angle between $\nabla f$ and $\mathbf u$. Thus one vector, the gradient, gives the rate of change in every direction.

### Example

For $f(x,y)=x\cos y$ at $(2,\pi/4)$ in the direction $\mathbf v=\langle-3,4\rangle$, the unit vector is $\langle-3/5,4/5\rangle$. Since $f_x=\cos y$ and $f_y=-x\sin y$, the partial derivatives at the point are $\sqrt2/2$ and $-\sqrt2$. Hence

$$
D_{\mathbf u}f(2,\pi/4)
=-\frac35\frac{\sqrt2}{2}-\frac45\sqrt2
=-\frac{11\sqrt2}{10}\approx-1.56.
$$

The value is negative, so $f$ decreases in this direction. It is close to $-\|\nabla f\|=-\sqrt{5/2}\approx-1.58$ because $\mathbf v$ points almost opposite to $\nabla f=\langle\sqrt2/2,-\sqrt2\rangle$.

### Properties of the gradient

At a point where $f$ is differentiable, $\nabla f$ is a vector. When it is nonzero, it points in the direction of steepest increase, where the angle in $D_{\mathbf u}f=\|\nabla f\|\cos\alpha$ is $0$ and the cosine is $1$. The opposite direction $-\nabla f$ gives the steepest decrease, with $\cos\pi=-1$. The gradient is perpendicular to any regular level curve through the point.

![[Kyle Kabasares - Calculus III - Vector Calculus - Gradients normal to contours.png|**Fig. 98** The gradient arrows are perpendicular to the contours. The direction of increase depends on the level values.]]

```manim
const { Axes, Arrow, Dot, Text, ValueTracker, Create, FadeIn, ParametricFunction, linear } = manim;

// f = x cos y at P = (2, pi/4): grad f = (sqrt2/2, -sqrt2), |grad f| = 1.581.
const gx = Math.SQRT2 / 2, gy = -Math.SQRT2, gn = Math.hypot(gx, gy);
const P = [2, Math.PI / 4];
const left = new Axes({ xRange: [0, 4, 1], yRange: [-0.4, 2.0, 0.5], xLength: 5.0, yLength: 3.0,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 } }).shift([-3.6, -0.6, 0]);
const right = new Axes({ xRange: [0, 6.2832, 1.5708], yRange: [-2, 2, 1], xLength: 5.2, yLength: 3.4,
  axisConfig: { includeNumbers: false } }).shift([3.4, -0.6, 0]);
// Level curve x = c / cos y, cut where x reaches 4 or y reaches 2.
const level = (c, color) => new ParametricFunction({ func: (s) => [c / Math.cos(s), s], tRange: [-Math.min(0.4, Math.acos(c / 4)), Math.min(1.95, Math.acos(c / 4))], axes: left, numSamples: 120, color: color, strokeWidth: 2 });
const lvl = level(Math.SQRT2, '#83c167');
const others = [level(1, '#555555'), level(2.2, '#555555')];
const pDot = new Dot({ point: left.c2p(P[0], P[1]), radius: 0.07, color: '#ffffff' });
const gArrow = new Arrow({ start: left.c2p(P[0], P[1]), end: left.c2p(P[0] + 0.8 * gx / gn * 1.25, P[1] + 0.8 * gy / gn * 1.25), color: '#ffff00', buff: 0, strokeWidth: 4 });
const labs = [
  new Text({ text: 'level curve x cos y = √2', fontSize: 18, color: '#83c167' }).moveTo(left.c2p(2.3, 1.9)),
  new Text({ text: '∇f', fontSize: 22, color: '#ffff00' }).moveTo(left.c2p(P[0] + 0.75, P[1] - 0.95)),
  new Text({ text: 'D_u f = |∇f| cos α', fontSize: 22 }).moveTo(right.c2p(3.14, 2)).shift([0, 0.45, 0]),
  new Text({ text: 'direction angle of u', fontSize: 18 }).moveTo(right.c2p(3.14, -2)).shift([0, -0.35, 0]),
];
const peak = Math.atan2(gy, gx) + 2 * Math.PI;   // direction of grad f, about 296.6 degrees
const D = (phi) => gx * Math.cos(phi) + gy * Math.sin(phi);
const curve = right.plot(D, { xRange: [0, 2 * Math.PI], numSamples: 200, color: '#58c4dd', strokeWidth: 3 });
scene.add(left, right, ...others);
await scene.play(new Create(lvl), new FadeIn(pDot), new FadeIn(gArrow), ...labs.map((l) => new FadeIn(l)));

const tr = new ValueTracker(0);
let uArrow = null, val = null;
const rDot = new Dot({ point: right.c2p(0, D(0)), radius: 0.07, color: '#fc6255' });
const draw = () => {
  const phi = tr.getValue();
  if (uArrow) scene.remove(uArrow, val);
  uArrow = new Arrow({ start: left.c2p(P[0], P[1]), end: left.c2p(P[0] + 0.8 * Math.cos(phi), P[1] + 0.8 * Math.sin(phi)), color: '#fc6255', buff: 0, strokeWidth: 4 });
  val = new Text({ text: 'u: D_u f = ' + D(phi).toFixed(2), fontSize: 22, color: '#fc6255' }).moveTo(left.c2p(2, -0.4)).shift([0, -0.75, 0]);
  scene.add(uArrow, val);
};
rDot.addUpdater((m) => { m.moveTo(right.c2p(tr.getValue(), D(tr.getValue()))); draw(); });
scene.add(rDot);
await scene.play(tr.animateTo(2 * Math.PI, { duration: 10, rateFunc: linear }), new Create(curve, { duration: 10, rateFunc: linear }));
rDot.clearUpdaters();
draw();
const top = new Dot({ point: right.c2p(peak, gn), radius: 0.08, color: '#ffff00' });
const topLab = new Text({ text: 'max |∇f| ≈ 1.58 along ∇f', fontSize: 18, color: '#ffff00' }).moveTo(right.c2p(peak, gn)).shift([-1.3, 0.3, 0]);
await scene.play(new FadeIn(top), new FadeIn(topLab));
await scene.wait(1.5);
```

**Fig. 98b** For $f(x,y)=x\cos y$ at $(2,\pi/4)$, the unit vector $\mathbf u$ (red) turns once around the point. The right panel plots $D_{\mathbf u}f=\nabla f\cdot\mathbf u=\|\nabla f\|\cos\alpha$ against the direction angle of $\mathbf u$. The value is largest, $\|\nabla f\|=\sqrt{5/2}\approx1.58$, when $\mathbf u$ points along $\nabla f$ (yellow). It is zero when $\mathbf u$ is tangent to the level curve (green).

For the hemisphere $f(x,y)=\sqrt{4-x^2-y^2}$,

$$
\nabla f(x,y)=\frac{\langle-x,-y\rangle}{\sqrt{4-x^2-y^2}}
$$

in the interior of its disk. Away from the center, this points radially inward toward greater height.

![[Kyle Kabasares - Calculus III - Vector Calculus - Hemisphere gradient directions.png|**Fig. 99** The arrows in the horizontal plane point toward the center beneath the top of the hemisphere.]]

### The gradient as the normal to a level surface

For $g(x,y,z)=k$, the gradient $\nabla g=\langle g_x,g_y,g_z\rangle$ is normal to the level surface wherever it is nonzero. In particular, $z=f(x,y)$ is the level $g=0$ of $g(x,y,z)=z-f(x,y)$, and $\nabla g=\langle-f_x,-f_y,1\rangle$. At $(a,b,f(a,b))$, the tangent plane is

$$
-f_x(a,b)(x-a)-f_y(a,b)(y-b)+z-f(a,b)=0.
$$

For $g(x,y,z)=2x^2+y^2+z^2$, the level $g=4$ has $\nabla g=\langle4x,2y,2z\rangle$. At $(1,1,1)$, this gives normal $\langle4,2,2\rangle$ and tangent plane

$$
4(x-1)+2(y-1)+2(z-1)=0.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Tangent plane to an ellipsoid.png|**Fig. 100** The sketch marks the tangent plane to the ellipsoid at $(1,1,1)$.]]

### Optimization

At an interior local maximum or minimum of a differentiable function of one variable, $f'(x)=0$. The tangent line there is horizontal. For a differentiable function of two variables, an interior local extremum at $(a,b)$ requires $f_x(a,b)=f_y(a,b)=0$, so the tangent plane is horizontal.

To classify such a point, consider the second-order Taylor approximation. In one variable,

$$
f(a+\Delta x)\approx f(a)+f'(a)\Delta x+\frac12f''(a)(\Delta x)^2.
$$

In two variables, with all derivatives evaluated at $(a,b)$, the quadratic approximation is

$$
f(a+\Delta x,b+\Delta y)
\approx f(a,b)+f_x\Delta x+f_y\Delta y+
\frac12\bigl[f_{xx}(\Delta x)^2+2f_{xy}\Delta x\Delta y+f_{yy}(\Delta y)^2\bigr].
$$

At a critical point $f_x=f_y=0$, so the bracket decides the local shape. The mixed term has the factor $2$ because $f_{xy}=f_{yx}$ for continuous mixed partials.

At the origin, $u^2+v^2+c$ has a minimum, $-u^2-v^2+c$ has a maximum, and $u^2-v^2+c$ has a saddle point. The second-derivative test at an interior critical point uses

$$
D=f_{xx}f_{yy}-f_{xy}^2.
$$

| Conditions | Classification |
| --- | --- |
| $D>0$, $f_{xx}>0$ | Local minimum |
| $D>0$, $f_{xx}<0$ | Local maximum |
| $D<0$ | Saddle point |
| $D=0$ | The test is inconclusive |

At a saddle point the function can increase in one direction and decrease in another.

### Classifying critical points

Let

$$
f(x,y)=\frac{x^3}{3}-\frac{5x^2}{2}+4x+100+(y-2)^2.
$$

The first derivatives are $f_x=x^2-5x+4=(x-4)(x-1)$ and $f_y=2(y-2)$. The two critical points are $(1,2)$ and $(4,2)$. Since $f_{xx}=2x-5$, $f_{xy}=0$, and $f_{yy}=2$, the determinant is $D=4x-10$.

- At $(1,2)$, $D=-6<0$, so the point is a saddle.
- At $(4,2)$, $D=6>0$ and $f_{xx}=3>0$, so the point is a local minimum.

### Constrained optimization

A global maximum at $(x_0,y_0)$ satisfies $f(x_0,y_0)\ge f(x,y)$ for every point in the domain under consideration. A global minimum satisfies the reverse inequality. Look for extrema at interior local extrema and along the boundary, including corners. A function unbounded above has no global maximum, and one unbounded below has no global minimum.

In the study-time example, $x$ and $y$ are numerical hours per day spent studying mathematics and studying all subjects, respectively. The polynomial

$$
f(x,y)=\frac{x^3}{3}-\frac{5x^2}{2}+4x+100+(y-2)^2
$$

from [[#Classifying critical points]] models accumulated knowledge. Optimize it over the triangle $0\le x\le y\le24$.

**Interior.** Only $(1,2)$ of the two critical points lies in the region, because $(4,2)$ has $x>y$. The point $(1,2)$ is a saddle with $f(1,2)=1/3-5/2+4+100=101.8\overline3$. A saddle is not an extremum, so the extrema must lie on the boundary.

**Boundary.** The triangle has three edges. On each edge, $f$ becomes a function of one variable.

- On $x=0$, $f(0,y)=(y-2)^2+100$ has its minimum at $y=2$, where $f(0,2)=100$.
- On $y=24$, write $g(x)=f(x,24)=x^3/3-5x^2/2+4x+584$. Its critical points are $x=1,4$. Because $g''(x)=2x-5$, the first is a local maximum along the edge and the second is a local minimum. Their values are $f(1,24)=584+\tfrac{11}{6}$ and $f(4,24)=584-\tfrac83$.
- On $y=x$, write $g(x)=f(x,x)=x^3/3-5x^2/2+4x+100+(x-2)^2$. Then $g'(x)=x^2-3x$ vanishes at $0$ and $3$. Since $g''(x)=2x-3$, the endpoint $0$ is a local maximum on this edge and $3$ is a local minimum. The values are $f(0,0)=104$ and $f(3,3)=9-45/2+12+100+1=99.5$.

**Corners.** The corner values are $f(0,0)=104$, $f(0,24)=584$, and

$$
f(24,24)=\frac{24^3}{3}-\frac{5\cdot24^2}{2}+4\cdot24+100+484=3848.
$$

**Comparison.** The candidates are $101.8\overline3$ (saddle, not an extremum), $100$, $585.8\overline3$, $581.\overline3$, $104$, $99.5$, $584$, and $3848$. The global maximum is $f(24,24)=3848$, and the global minimum is $f(3,3)=99.5$. Fig. 100b shows the contours near the lower corner of the triangle.

```graph
bounds: [-0.9, 5.5, 5.5, -1.3]
height: 520
width: 600
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, 0], [5.5, 5.5], [0, 5.5]], att: {fillColor: '#fde68a', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 2}, vertices: {visible: false}, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.499, -0.499, -0.498, -0.497, -0.496, -0.494, -0.492, -0.49, -0.488, -0.485, -0.483, -0.48, -0.477, -0.474, -0.471, -0.468, -0.464, -0.461, -0.457, -0.454, -0.45, -0.446, -0.443, -0.439, -0.436, -0.432, -0.429, -0.426, -0.422, -0.419, -0.416, -0.414, -0.411, -0.409, -0.406, -0.404, -0.403, -0.401, -0.4, -0.399, -0.398, -0.397, -0.397, -0.397], [2.816, 2.816, 2.814, 2.812, 2.808, 2.804, 2.798, 2.791, 2.783, 2.775, 2.765, 2.755, 2.743, 2.731, 2.717, 2.703, 2.688, 2.672, 2.655, 2.638, 2.619, 2.6, 2.581, 2.56, 2.539, 2.517, 2.495, 2.472, 2.449, 2.425, 2.401, 2.376, 2.351, 2.325, 2.3, 2.273, 2.247, 2.22, 2.193, 2.166, 2.139, 2.111, 2.083, 2.056, 2.028, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.499, -0.499, -0.498, -0.497, -0.496, -0.494, -0.492, -0.49, -0.488, -0.485, -0.483, -0.48, -0.477, -0.474, -0.471, -0.468, -0.464, -0.461, -0.457, -0.454, -0.45, -0.446, -0.443, -0.439, -0.436, -0.432, -0.429, -0.426, -0.422, -0.419, -0.416, -0.414, -0.411, -0.409, -0.406, -0.404, -0.403, -0.401, -0.4, -0.399, -0.398, -0.397, -0.397, -0.397], [1.184, 1.184, 1.186, 1.188, 1.192, 1.196, 1.202, 1.209, 1.217, 1.225, 1.235, 1.245, 1.257, 1.269, 1.283, 1.297, 1.312, 1.328, 1.345, 1.362, 1.381, 1.4, 1.419, 1.44, 1.461, 1.483, 1.505, 1.528, 1.551, 1.575, 1.599, 1.624, 1.649, 1.675, 1.7, 1.727, 1.753, 1.78, 1.807, 1.834, 1.861, 1.889, 1.917, 1.944, 1.972, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[3.272, 3.273, 3.278, 3.287, 3.298, 3.313, 3.33, 3.351, 3.375, 3.401, 3.43, 3.462, 3.496, 3.532, 3.57, 3.61, 3.652, 3.695, 3.739, 3.785, 3.831, 3.878, 3.925, 3.972, 4.019, 4.066, 4.112, 4.157, 4.202, 4.245, 4.286, 4.327, 4.365, 4.401, 4.435, 4.466, 4.496, 4.522, 4.546, 4.566, 4.584, 4.599, 4.61, 4.618, 4.623, 4.625, 4.625, 4.623, 4.618, 4.61, 4.599, 4.584, 4.566, 4.546, 4.522, 4.496, 4.466, 4.435, 4.401, 4.365, 4.327, 4.286, 4.245, 4.202, 4.157, 4.112, 4.066, 4.019, 3.972, 3.925, 3.878, 3.831, 3.785, 3.739, 3.695, 3.652, 3.61, 3.57, 3.532, 3.496, 3.462, 3.43, 3.401, 3.375, 3.351, 3.33, 3.313, 3.298, 3.287, 3.278, 3.273, 3.272, 3.272], [2.0, 2.052, 2.104, 2.156, 2.207, 2.257, 2.307, 2.355, 2.402, 2.447, 2.491, 2.533, 2.573, 2.61, 2.645, 2.677, 2.706, 2.732, 2.755, 2.775, 2.791, 2.803, 2.811, 2.816, 2.816, 2.812, 2.805, 2.793, 2.776, 2.756, 2.732, 2.704, 2.672, 2.636, 2.596, 2.554, 2.508, 2.459, 2.408, 2.354, 2.298, 2.241, 2.182, 2.122, 2.061, 2.0, 2.0, 1.939, 1.878, 1.818, 1.759, 1.702, 1.646, 1.592, 1.541, 1.492, 1.446, 1.404, 1.364, 1.328, 1.296, 1.268, 1.244, 1.224, 1.207, 1.195, 1.188, 1.184, 1.184, 1.189, 1.197, 1.209, 1.225, 1.245, 1.268, 1.294, 1.323, 1.355, 1.39, 1.427, 1.467, 1.509, 1.553, 1.598, 1.645, 1.693, 1.743, 1.793, 1.844, 1.896, 1.948, 2.0, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.499, -0.497, -0.495, -0.492, -0.488, -0.484, -0.479, -0.473, -0.467, -0.461, -0.454, -0.446, -0.438, -0.43, -0.421, -0.412, -0.403, -0.394, -0.384, -0.374, -0.364, -0.355, -0.345, -0.335, -0.326, -0.316, -0.307, -0.298, -0.289, -0.281, -0.273, -0.266, -0.259, -0.252, -0.246, -0.24, -0.236, -0.231, -0.228, -0.225, -0.222, -0.22, -0.219, -0.219], [3.291, 3.29, 3.287, 3.283, 3.277, 3.269, 3.259, 3.248, 3.234, 3.22, 3.203, 3.185, 3.166, 3.145, 3.123, 3.099, 3.074, 3.047, 3.02, 2.991, 2.961, 2.93, 2.898, 2.865, 2.831, 2.796, 2.761, 2.725, 2.688, 2.65, 2.612, 2.574, 2.534, 2.495, 2.455, 2.415, 2.374, 2.333, 2.292, 2.251, 2.209, 2.168, 2.126, 2.084, 2.042, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.499, -0.497, -0.495, -0.492, -0.488, -0.484, -0.479, -0.473, -0.467, -0.461, -0.454, -0.446, -0.438, -0.43, -0.421, -0.412, -0.403, -0.394, -0.384, -0.374, -0.364, -0.355, -0.345, -0.335, -0.326, -0.316, -0.307, -0.298, -0.289, -0.281, -0.273, -0.266, -0.259, -0.252, -0.246, -0.24, -0.236, -0.231, -0.228, -0.225, -0.222, -0.22, -0.219, -0.219], [0.709, 0.71, 0.713, 0.717, 0.723, 0.731, 0.741, 0.752, 0.766, 0.78, 0.797, 0.815, 0.834, 0.855, 0.877, 0.901, 0.926, 0.953, 0.98, 1.009, 1.039, 1.07, 1.102, 1.135, 1.169, 1.204, 1.239, 1.275, 1.312, 1.35, 1.388, 1.426, 1.466, 1.505, 1.545, 1.585, 1.626, 1.667, 1.708, 1.749, 1.791, 1.832, 1.874, 1.916, 1.958, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[2.762, 2.765, 2.773, 2.786, 2.804, 2.828, 2.857, 2.89, 2.929, 2.972, 3.019, 3.07, 3.125, 3.184, 3.246, 3.311, 3.378, 3.448, 3.52, 3.594, 3.669, 3.745, 3.821, 3.898, 3.974, 4.05, 4.125, 4.199, 4.271, 4.341, 4.408, 4.473, 4.535, 4.594, 4.649, 4.7, 4.748, 4.79, 4.829, 4.862, 4.891, 4.915, 4.933, 4.947, 4.955, 4.957, 4.957, 4.955, 4.947, 4.933, 4.915, 4.891, 4.862, 4.829, 4.79, 4.748, 4.7, 4.649, 4.594, 4.535, 4.473, 4.408, 4.341, 4.271, 4.199, 4.125, 4.05, 3.974, 3.898, 3.821, 3.745, 3.669, 3.594, 3.52, 3.448, 3.378, 3.311, 3.246, 3.184, 3.125, 3.07, 3.019, 2.972, 2.929, 2.89, 2.857, 2.828, 2.804, 2.786, 2.773, 2.765, 2.762, 2.762], [2.0, 2.076, 2.153, 2.228, 2.304, 2.378, 2.452, 2.525, 2.596, 2.665, 2.733, 2.798, 2.861, 2.921, 2.978, 3.031, 3.08, 3.125, 3.165, 3.201, 3.231, 3.255, 3.273, 3.285, 3.291, 3.29, 3.282, 3.267, 3.245, 3.216, 3.181, 3.138, 3.089, 3.033, 2.971, 2.903, 2.83, 2.752, 2.668, 2.581, 2.49, 2.396, 2.299, 2.2, 2.101, 2.0, 2.0, 1.899, 1.8, 1.701, 1.604, 1.51, 1.419, 1.332, 1.248, 1.17, 1.097, 1.029, 0.967, 0.911, 0.862, 0.819, 0.784, 0.755, 0.733, 0.718, 0.71, 0.709, 0.715, 0.727, 0.745, 0.769, 0.799, 0.835, 0.875, 0.92, 0.969, 1.022, 1.079, 1.139, 1.202, 1.267, 1.335, 1.404, 1.475, 1.548, 1.622, 1.696, 1.772, 1.847, 1.924, 2.0, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.498, -0.496, -0.493, -0.488, -0.483, -0.478, -0.471, -0.463, -0.455, -0.446, -0.437, -0.426, -0.415, -0.404, -0.392, -0.38, -0.367, -0.355, -0.342, -0.328, -0.315, -0.302, -0.288, -0.275, -0.262, -0.249, -0.236, -0.224, -0.212, -0.201, -0.19, -0.18, -0.17, -0.161, -0.153, -0.146, -0.139, -0.133, -0.128, -0.124, -0.121, -0.118, -0.117, -0.116], [3.472, 3.471, 3.468, 3.462, 3.455, 3.445, 3.434, 3.42, 3.404, 3.387, 3.367, 3.346, 3.323, 3.298, 3.272, 3.244, 3.214, 3.183, 3.151, 3.117, 3.082, 3.046, 3.009, 2.971, 2.932, 2.892, 2.851, 2.81, 2.768, 2.725, 2.682, 2.638, 2.594, 2.55, 2.505, 2.46, 2.415, 2.369, 2.323, 2.277, 2.231, 2.185, 2.139, 2.093, 2.046, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.5, -0.498, -0.496, -0.493, -0.488, -0.483, -0.478, -0.471, -0.463, -0.455, -0.446, -0.437, -0.426, -0.415, -0.404, -0.392, -0.38, -0.367, -0.355, -0.342, -0.328, -0.315, -0.302, -0.288, -0.275, -0.262, -0.249, -0.236, -0.224, -0.212, -0.201, -0.19, -0.18, -0.17, -0.161, -0.153, -0.146, -0.139, -0.133, -0.128, -0.124, -0.121, -0.118, -0.117, -0.116], [0.528, 0.529, 0.532, 0.538, 0.545, 0.555, 0.566, 0.58, 0.596, 0.613, 0.633, 0.654, 0.677, 0.702, 0.728, 0.756, 0.786, 0.817, 0.849, 0.883, 0.918, 0.954, 0.991, 1.029, 1.068, 1.108, 1.149, 1.19, 1.232, 1.275, 1.318, 1.362, 1.406, 1.45, 1.495, 1.54, 1.585, 1.631, 1.677, 1.723, 1.769, 1.815, 1.861, 1.907, 1.954, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[2.537, 2.54, 2.549, 2.565, 2.586, 2.614, 2.647, 2.686, 2.73, 2.78, 2.834, 2.894, 2.958, 3.026, 3.097, 3.173, 3.251, 3.332, 3.415, 3.501, 3.587, 3.675, 3.764, 3.853, 3.941, 4.029, 4.116, 4.201, 4.284, 4.365, 4.444, 4.519, 4.591, 4.659, 4.723, 4.782, 4.837, 4.886, 4.931, 4.969, 5.003, 5.03, 5.052, 5.067, 5.076, 5.079, 5.079, 5.076, 5.067, 5.052, 5.03, 5.003, 4.969, 4.931, 4.886, 4.837, 4.782, 4.723, 4.659, 4.591, 4.519, 4.444, 4.365, 4.284, 4.201, 4.116, 4.029, 3.941, 3.853, 3.764, 3.675, 3.587, 3.501, 3.415, 3.332, 3.251, 3.173, 3.097, 3.026, 2.958, 2.894, 2.834, 2.78, 2.73, 2.686, 2.647, 2.614, 2.586, 2.565, 2.549, 2.54, 2.537, 2.537], [2.0, 2.083, 2.167, 2.25, 2.333, 2.415, 2.496, 2.577, 2.656, 2.734, 2.81, 2.885, 2.956, 3.025, 3.091, 3.153, 3.21, 3.264, 3.312, 3.354, 3.391, 3.421, 3.445, 3.461, 3.47, 3.472, 3.465, 3.45, 3.427, 3.396, 3.357, 3.31, 3.255, 3.192, 3.121, 3.044, 2.96, 2.87, 2.774, 2.673, 2.568, 2.459, 2.347, 2.233, 2.117, 2.0, 2.0, 1.883, 1.767, 1.653, 1.541, 1.432, 1.327, 1.226, 1.13, 1.04, 0.956, 0.879, 0.808, 0.745, 0.69, 0.643, 0.604, 0.573, 0.55, 0.535, 0.528, 0.53, 0.539, 0.555, 0.579, 0.609, 0.646, 0.688, 0.736, 0.79, 0.847, 0.909, 0.975, 1.044, 1.115, 1.19, 1.266, 1.344, 1.423, 1.504, 1.585, 1.667, 1.75, 1.833, 1.917, 2.0, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.499, -0.498, -0.495, -0.49, -0.485, -0.478, -0.471, -0.462, -0.452, -0.442, -0.43, -0.417, -0.404, -0.39, -0.375, -0.36, -0.344, -0.327, -0.31, -0.293, -0.276, -0.259, -0.241, -0.224, -0.207, -0.19, -0.173, -0.156, -0.14, -0.125, -0.11, -0.096, -0.083, -0.07, -0.058, -0.048, -0.038, -0.029, -0.022, -0.015, -0.01, -0.005, -0.002, -0.001, 0.0], [3.633, 3.632, 3.628, 3.622, 3.613, 3.602, 3.588, 3.572, 3.554, 3.533, 3.511, 3.486, 3.459, 3.43, 3.4, 3.367, 3.333, 3.297, 3.26, 3.222, 3.182, 3.141, 3.099, 3.056, 3.012, 2.967, 2.922, 2.876, 2.829, 2.782, 2.735, 2.687, 2.639, 2.59, 2.541, 2.493, 2.444, 2.394, 2.345, 2.296, 2.247, 2.197, 2.148, 2.099, 2.049, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.499, -0.498, -0.495, -0.49, -0.485, -0.478, -0.471, -0.462, -0.452, -0.442, -0.43, -0.417, -0.404, -0.39, -0.375, -0.36, -0.344, -0.327, -0.31, -0.293, -0.276, -0.259, -0.241, -0.224, -0.207, -0.19, -0.173, -0.156, -0.14, -0.125, -0.11, -0.096, -0.083, -0.07, -0.058, -0.048, -0.038, -0.029, -0.022, -0.015, -0.01, -0.005, -0.002, -0.001, 0.0], [0.367, 0.368, 0.372, 0.378, 0.387, 0.398, 0.412, 0.428, 0.446, 0.467, 0.489, 0.514, 0.541, 0.57, 0.6, 0.633, 0.667, 0.703, 0.74, 0.778, 0.818, 0.859, 0.901, 0.944, 0.988, 1.033, 1.078, 1.124, 1.171, 1.218, 1.265, 1.313, 1.361, 1.41, 1.459, 1.507, 1.556, 1.606, 1.655, 1.704, 1.753, 1.803, 1.852, 1.901, 1.951, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[2.314, 2.317, 2.328, 2.345, 2.369, 2.4, 2.438, 2.482, 2.532, 2.588, 2.65, 2.717, 2.789, 2.866, 2.947, 3.032, 3.12, 3.212, 3.306, 3.403, 3.501, 3.6, 3.7, 3.8, 3.9, 3.999, 4.097, 4.194, 4.288, 4.38, 4.468, 4.553, 4.634, 4.711, 4.783, 4.85, 4.912, 4.968, 5.018, 5.062, 5.1, 5.131, 5.155, 5.172, 5.183, 5.186, 5.186, 5.183, 5.172, 5.155, 5.131, 5.1, 5.062, 5.018, 4.968, 4.912, 4.85, 4.783, 4.711, 4.634, 4.553, 4.468, 4.38, 4.288, 4.194, 4.097, 3.999, 3.9, 3.8, 3.7, 3.6, 3.501, 3.403, 3.306, 3.212, 3.12, 3.032, 2.947, 2.866, 2.789, 2.717, 2.65, 2.588, 2.532, 2.482, 2.438, 2.4, 2.369, 2.345, 2.328, 2.317, 2.314, 2.314], [2.0, 2.088, 2.176, 2.264, 2.352, 2.439, 2.527, 2.613, 2.699, 2.784, 2.868, 2.949, 3.029, 3.106, 3.18, 3.25, 3.316, 3.378, 3.434, 3.484, 3.528, 3.565, 3.594, 3.615, 3.629, 3.633, 3.629, 3.615, 3.592, 3.56, 3.518, 3.467, 3.407, 3.337, 3.26, 3.174, 3.08, 2.979, 2.872, 2.759, 2.64, 2.518, 2.391, 2.262, 2.132, 2.0, 2.0, 1.868, 1.738, 1.609, 1.482, 1.36, 1.241, 1.128, 1.021, 0.92, 0.826, 0.74, 0.663, 0.593, 0.533, 0.482, 0.44, 0.408, 0.385, 0.371, 0.367, 0.371, 0.385, 0.406, 0.435, 0.472, 0.516, 0.566, 0.622, 0.684, 0.75, 0.82, 0.894, 0.971, 1.051, 1.132, 1.216, 1.301, 1.387, 1.473, 1.561, 1.648, 1.736, 1.824, 1.912, 2.0, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.499, -0.496, -0.491, -0.484, -0.476, -0.465, -0.453, -0.439, -0.423, -0.406, -0.387, -0.367, -0.345, -0.322, -0.298, -0.274, -0.248, -0.221, -0.194, -0.167, -0.139, -0.111, -0.083, -0.055, -0.027, 0.001, 0.028, 0.054, 0.08, 0.105, 0.129, 0.151, 0.173, 0.193, 0.212, 0.229, 0.245, 0.259, 0.271, 0.282, 0.291, 0.297, 0.302, 0.305, 0.306], [3.915, 3.913, 3.908, 3.899, 3.887, 3.872, 3.853, 3.832, 3.807, 3.779, 3.748, 3.715, 3.679, 3.641, 3.6, 3.557, 3.513, 3.466, 3.418, 3.369, 3.319, 3.267, 3.215, 3.161, 3.108, 3.053, 2.999, 2.944, 2.889, 2.835, 2.78, 2.726, 2.672, 2.618, 2.564, 2.511, 2.459, 2.407, 2.355, 2.303, 2.252, 2.201, 2.151, 2.1, 2.05, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.499, -0.496, -0.491, -0.484, -0.476, -0.465, -0.453, -0.439, -0.423, -0.406, -0.387, -0.367, -0.345, -0.322, -0.298, -0.274, -0.248, -0.221, -0.194, -0.167, -0.139, -0.111, -0.083, -0.055, -0.027, 0.001, 0.028, 0.054, 0.08, 0.105, 0.129, 0.151, 0.173, 0.193, 0.212, 0.229, 0.245, 0.259, 0.271, 0.282, 0.291, 0.297, 0.302, 0.305, 0.306], [0.085, 0.087, 0.092, 0.101, 0.113, 0.128, 0.147, 0.168, 0.193, 0.221, 0.252, 0.285, 0.321, 0.359, 0.4, 0.443, 0.487, 0.534, 0.582, 0.631, 0.681, 0.733, 0.785, 0.839, 0.892, 0.947, 1.001, 1.056, 1.111, 1.165, 1.22, 1.274, 1.328, 1.382, 1.436, 1.489, 1.541, 1.593, 1.645, 1.697, 1.748, 1.799, 1.849, 1.9, 1.95, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[1.825, 1.829, 1.842, 1.863, 1.893, 1.932, 1.978, 2.032, 2.094, 2.163, 2.239, 2.322, 2.411, 2.506, 2.606, 2.711, 2.82, 2.933, 3.049, 3.168, 3.289, 3.412, 3.535, 3.659, 3.782, 3.905, 4.026, 4.145, 4.261, 4.374, 4.483, 4.588, 4.688, 4.783, 4.872, 4.954, 5.031, 5.1, 5.162, 5.216, 5.262, 5.3, 5.33, 5.352, 5.365, 5.369, 5.369, 5.365, 5.352, 5.33, 5.3, 5.262, 5.216, 5.162, 5.1, 5.031, 4.954, 4.872, 4.783, 4.688, 4.588, 4.483, 4.374, 4.261, 4.145, 4.026, 3.905, 3.782, 3.659, 3.535, 3.412, 3.289, 3.168, 3.049, 2.933, 2.82, 2.711, 2.606, 2.506, 2.411, 2.322, 2.239, 2.163, 2.094, 2.032, 1.978, 1.932, 1.893, 1.863, 1.842, 1.829, 1.825, 1.825], [2.0, 2.088, 2.176, 2.265, 2.355, 2.446, 2.538, 2.631, 2.725, 2.82, 2.914, 3.009, 3.103, 3.196, 3.286, 3.374, 3.458, 3.538, 3.612, 3.679, 3.74, 3.793, 3.837, 3.872, 3.897, 3.911, 3.915, 3.906, 3.886, 3.855, 3.811, 3.755, 3.688, 3.609, 3.519, 3.418, 3.307, 3.187, 3.058, 2.922, 2.779, 2.63, 2.477, 2.32, 2.161, 2.0, 2.0, 1.839, 1.68, 1.523, 1.37, 1.221, 1.078, 0.942, 0.813, 0.693, 0.582, 0.481, 0.391, 0.312, 0.245, 0.189, 0.145, 0.114, 0.094, 0.085, 0.089, 0.103, 0.128, 0.163, 0.207, 0.26, 0.321, 0.388, 0.462, 0.542, 0.626, 0.714, 0.804, 0.897, 0.991, 1.086, 1.18, 1.275, 1.369, 1.462, 1.554, 1.645, 1.735, 1.824, 1.912, 2.0, 2.0]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.498, -0.493, -0.484, -0.471, -0.455, -0.435, -0.412, -0.386, -0.357, -0.325, -0.29, -0.253, -0.213, -0.17, -0.126, -0.08, -0.032, 0.017, 0.067, 0.118, 0.169, 0.222, 0.274, 0.326, 0.377, 0.429, 0.479, 0.528, 0.575, 0.621, 0.666, 0.708, 0.748, 0.785, 0.82, 0.853, 0.882, 0.908, 0.931, 0.95, 0.966, 0.979, 0.988, 0.993, 0.995], [4.121, 4.118, 4.11, 4.095, 4.075, 4.05, 4.019, 3.983, 3.942, 3.896, 3.846, 3.792, 3.735, 3.673, 3.609, 3.542, 3.473, 3.402, 3.329, 3.256, 3.182, 3.107, 3.033, 2.959, 2.885, 2.813, 2.743, 2.674, 2.608, 2.544, 2.483, 2.424, 2.369, 2.317, 2.269, 2.224, 2.183, 2.147, 2.114, 2.085, 2.061, 2.041, 2.025, 2.014, 2.006, 2.0]], att: {strokeColor: '#dc2626', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[-0.5, -0.498, -0.493, -0.484, -0.471, -0.455, -0.435, -0.412, -0.386, -0.357, -0.325, -0.29, -0.253, -0.213, -0.17, -0.126, -0.08, -0.032, 0.017, 0.067, 0.118, 0.169, 0.222, 0.274, 0.326, 0.377, 0.429, 0.479, 0.528, 0.575, 0.621, 0.666, 0.708, 0.748, 0.785, 0.82, 0.853, 0.882, 0.908, 0.931, 0.95, 0.966, 0.979, 0.988, 0.993, 0.995], [-0.121, -0.118, -0.11, -0.095, -0.075, -0.05, -0.019, 0.017, 0.058, 0.104, 0.154, 0.208, 0.265, 0.327, 0.391, 0.458, 0.527, 0.598, 0.671, 0.744, 0.818, 0.893, 0.967, 1.041, 1.115, 1.187, 1.257, 1.326, 1.392, 1.456, 1.517, 1.576, 1.631, 1.683, 1.731, 1.776, 1.817, 1.853, 1.886, 1.915, 1.939, 1.959, 1.975, 1.986, 1.994, 2.0]], att: {strokeColor: '#dc2626', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[1.005, 1.01, 1.027, 1.054, 1.092, 1.14, 1.199, 1.268, 1.346, 1.434, 1.531, 1.636, 1.748, 1.869, 1.995, 2.129, 2.267, 2.41, 2.558, 2.709, 2.862, 3.017, 3.174, 3.331, 3.487, 3.643, 3.796, 3.947, 4.094, 4.238, 4.376, 4.509, 4.636, 4.756, 4.869, 4.974, 5.071, 5.158, 5.237, 5.306, 5.364, 5.413, 5.451, 5.478, 5.495, 5.5, 5.5, 5.495, 5.478, 5.451, 5.413, 5.364, 5.306, 5.237, 5.158, 5.071, 4.974, 4.869, 4.756, 4.636, 4.509, 4.376, 4.238, 4.094, 3.947, 3.796, 3.643, 3.487, 3.331, 3.174, 3.017, 2.862, 2.709, 2.558, 2.41, 2.267, 2.129, 1.995, 1.869, 1.748, 1.636, 1.531, 1.434, 1.346, 1.268, 1.199, 1.14, 1.092, 1.054, 1.027, 1.01, 1.005, 1.005], [2.0, 2.011, 2.032, 2.065, 2.111, 2.169, 2.238, 2.318, 2.407, 2.505, 2.61, 2.721, 2.837, 2.956, 3.076, 3.196, 3.315, 3.431, 3.543, 3.648, 3.746, 3.835, 3.914, 3.982, 4.037, 4.079, 4.107, 4.12, 4.118, 4.1, 4.066, 4.017, 3.951, 3.87, 3.774, 3.664, 3.54, 3.403, 3.255, 3.096, 2.928, 2.752, 2.57, 2.382, 2.192, 2.0, 2.0, 1.808, 1.618, 1.43, 1.248, 1.072, 0.904, 0.745, 0.597, 0.46, 0.336, 0.226, 0.13, 0.049, -0.017, -0.066, -0.1, -0.118, -0.12, -0.107, -0.079, -0.037, 0.018, 0.086, 0.165, 0.254, 0.352, 0.457, 0.569, 0.685, 0.804, 0.924, 1.044, 1.163, 1.279, 1.39, 1.495, 1.593, 1.682, 1.762, 1.831, 1.889, 1.935, 1.968, 1.989, 2.0, 2.0]], att: {strokeColor: '#dc2626', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[-0.5, -0.493, -0.471, -0.434, -0.384, -0.319, -0.241, -0.149, -0.044, 0.073, 0.202, 0.342, 0.493, 0.653, 0.822, 1.0, 1.185, 1.376, 1.573, 1.774, 1.979, 2.186, 2.395, 2.605, 2.814, 3.021, 3.226, 3.427, 3.624, 3.815, 4.0, 4.178, 4.347, 4.507, 4.658, 4.798, 4.927, 5.044, 5.149, 5.241, 5.319, 5.384, 5.434, 5.471, 5.493, 5.5], [4.38, 4.37, 4.339, 4.288, 4.219, 4.131, 4.028, 3.911, 3.784, 3.65, 3.514, 3.382, 3.263, 3.167, 3.103, 3.08, 3.103, 3.167, 3.263, 3.382, 3.514, 3.65, 3.784, 3.911, 4.028, 4.131, 4.219, 4.288, 4.339, 4.37, 4.38, 4.37, 4.339, 4.288, 4.219, 4.131, 4.028, 3.911, 3.784, 3.65, 3.514, 3.382, 3.263, 3.167, 3.103, 3.08]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.493, -0.471, -0.434, -0.384, -0.319, -0.241, -0.149, -0.044, 0.073, 0.202, 0.342, 0.493, 0.653, 0.822, 1.0, 1.185, 1.376, 1.573, 1.774, 1.979, 2.186, 2.395, 2.605, 2.814, 3.021, 3.226, 3.427, 3.624, 3.815, 4.0, 4.178, 4.347, 4.507, 4.658, 4.798, 4.927, 5.044, 5.149, 5.241, 5.319, 5.384, 5.434, 5.471, 5.493, 5.5], [-0.38, -0.37, -0.339, -0.288, -0.219, -0.131, -0.028, 0.089, 0.216, 0.35, 0.486, 0.618, 0.737, 0.833, 0.897, 0.92, 0.897, 0.833, 0.737, 0.618, 0.486, 0.35, 0.216, 0.089, -0.028, -0.131, -0.219, -0.288, -0.339, -0.37, -0.38, -0.37, -0.339, -0.288, -0.219, -0.131, -0.028, 0.089, 0.216, 0.35, 0.486, 0.618, 0.737, 0.833, 0.897, 0.92]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.493, -0.471, -0.434, -0.384, -0.319, -0.241, -0.149, -0.044, 0.073, 0.202, 0.342, 0.493, 0.653, 0.822, 1.0, 1.185, 1.376, 1.573, 1.774, 1.979, 2.186, 2.395, 2.605, 2.814, 3.021, 3.226, 3.427, 3.624, 3.815, 4.0, 4.178, 4.347, 4.507, 4.658, 4.798, 4.927, 5.044, 5.149, 5.241, 5.319, 5.384, 5.434, 5.471, 5.493, 5.5], [4.769, 4.76, 4.734, 4.69, 4.631, 4.558, 4.472, 4.377, 4.276, 4.173, 4.072, 3.978, 3.896, 3.833, 3.793, 3.78, 3.793, 3.833, 3.896, 3.978, 4.072, 4.173, 4.276, 4.377, 4.472, 4.558, 4.631, 4.69, 4.734, 4.76, 4.769, 4.76, 4.734, 4.69, 4.631, 4.558, 4.472, 4.377, 4.276, 4.173, 4.072, 3.978, 3.896, 3.833, 3.793, 3.78]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: curve, def: [[-0.5, -0.493, -0.471, -0.434, -0.384, -0.319, -0.241, -0.149, -0.044, 0.073, 0.202, 0.342, 0.493, 0.653, 0.822, 1.0, 1.185, 1.376, 1.573, 1.774, 1.979, 2.186, 2.395, 2.605, 2.814, 3.021, 3.226, 3.427, 3.624, 3.815, 4.0, 4.178, 4.347, 4.507, 4.658, 4.798, 4.927, 5.044, 5.149, 5.241, 5.319, 5.384, 5.434, 5.471, 5.493, 5.5], [-0.769, -0.76, -0.734, -0.69, -0.631, -0.558, -0.472, -0.377, -0.276, -0.173, -0.072, 0.022, 0.104, 0.167, 0.207, 0.22, 0.207, 0.167, 0.104, 0.022, -0.072, -0.173, -0.276, -0.377, -0.472, -0.558, -0.631, -0.69, -0.734, -0.76, -0.769, -0.76, -0.734, -0.69, -0.631, -0.558, -0.472, -0.377, -0.276, -0.173, -0.072, 0.022, 0.104, 0.167, 0.207, 0.22]], att: {strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: point, def: [1, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#dc2626', strokeColor: '#dc2626'}},
  {type: text, def: [1.0, 2.2, 'S'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#dc2626'}},
  {type: point, def: [3, 3], att: {size: 4, fixed: true, withLabel: false, fillColor: '#16a34a', strokeColor: '#16a34a'}},
  {type: text, def: [2.85, 3.15, 'M'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'bottom', strokeColor: '#16a34a'}},
  {type: point, def: [0, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: text, def: [0.15, -0.15, 'O'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'top', strokeColor: '#111111'}},
  {type: point, def: [0, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#7c3aed', strokeColor: '#7c3aed'}},
  {type: text, def: [0.12, 2.0, 'A'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', strokeColor: '#7c3aed'}},
  {type: text, def: [0.25, 5.1, 'region 0 ≤ x ≤ y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b45309'}},
  {type: text, def: [5.4, -0.2, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.2, 5.35, 'y'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 100b** Contours of the study-time function $f$ for the levels $98$, $99$, $99.5$, $100$, $101$, $101.8\overline3$ (red, through the saddle), $103$, and $105$. The shaded part is the region $0\le x\le y$; the corners $(0,24)$ and $(24,24)$ lie outside the plot. Marked points: $S=(1,2)$, the saddle with $f\approx101.83$; $M=(3,3)$, the global minimum with $f=99.5$, where the level $99.5$ touches the edge $y=x$; $A=(0,2)$, the minimum on the edge $x=0$ with $f=100$; $O=(0,0)$, a corner with $f=104$. The red level crosses itself at $S$.

## Source

Kyle Kabasares, *Calculus III - Vector Calculus (Math 23, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\mathbf r}$ | $\unit{m}$ | Position | Vector from the coordinate origin to the moving point. |
| $\mechanical{\mathbf v}$ | $\unit{m\,s^{-1}}$ | Velocity | Time derivative of the position vector. |
| $\mechanical{\mathbf a}$ | $\unit{m\,s^{-2}}$ | Acceleration | Time derivative of velocity. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Azimuth | Horizontal direction of the initial velocity measured from the positive $x$-axis. |
| $\mechanical{\phi}$ | $\unit{rad}$ | Launch inclination | Angle of the initial velocity from the positive vertical. |
| $\mechanical{\mathbf v}_0$, $\mechanical{v}_{0x}$, $\mechanical{v}_{0y}$, $\mechanical{v}_{0z}$ | $\unit{m\,s^{-1}}$ | Initial velocity and components | Velocity at launch resolved into Cartesian components. |
| $\mechanical{x}_0$, $\mechanical{y}_0$, $\mechanical{z}_0$ | $\unit{m}$ | Initial position coordinates | Position components at launch. |

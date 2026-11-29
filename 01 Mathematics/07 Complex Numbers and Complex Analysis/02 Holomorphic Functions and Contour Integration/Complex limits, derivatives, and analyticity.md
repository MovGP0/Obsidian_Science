---
title: "Complex limits, derivatives, and analyticity"
---

> [!TLDR]
> Use the geometry of disks and the Cauchy–Riemann equations to test continuity and complex differentiability. The note goes from sets in the plane, through limits and continuity, to derivatives and analytic functions.

## Overview

A complex limit is like a real limit, but $z$ can approach $z_0$ from every direction in the plane, not only from the left or the right. This one change has strong consequences. Complex differentiability becomes much stronger than real differentiability, and it leads to the Cauchy–Riemann equations.

The note uses this order:

1. distance and sets in the plane;
2. functions and mappings;
3. limits, including limits at infinity;
4. continuity;
5. the derivative and the Cauchy–Riemann equations;
6. analytic, entire, and singular points.

## Distance in the complex plane

The modulus $|z|$ is the distance from the origin to $z$. The modulus $|z_1-z_2|$ is the length of the segment between $z_1$ and $z_2$. For example, $|1+i|=\sqrt2$, $|2|=|2i|=2$, and $\overline{3+i}=3-i$.

![[Kyle Kabasares - Complex Variables - Modulus of one plus i.png|**Fig. 16** The segment from the origin to $1+i$ has length $\sqrt2$.]]

![[Kyle Kabasares - Complex Variables - Equal moduli along two axes.png|**Fig. 17** The positive real and imaginary axes show equal distances to $2$ and $2i$.]]

The difference $z_1-z_2$ is the vector from $z_2$ to $z_1$. Its components can be negative. Only its length $|z_1-z_2|$ is a distance.

![[Kyle Kabasares - Complex Variables - Difference of two complex points as a vector.png|**Fig. 18** The vector $z_1-z_2$ points from $z_2$ to $z_1$ and is redrawn from the origin.]]

**Triangle inequality for distances.** For three complex numbers $z,w,y$, use $a=-(z-w)$ and $b=z-y$ in $|a+b|\le|a|+|b|$:

$$
|w-y|=|-(z-w)+(z-y)|\le|w-z|+|z-y|.
$$

Geometrically, the direct distance from $w$ to $y$ is at most the length of the path through $z$. The reverse form $|a+b|\ge|a|-|b|$ follows from the same inequality and gives lower bounds.

## Sets in the complex plane

### Neighborhoods

On the real line, the $\epsilon$-neighborhood of $x_0$ is the interval

$$
N_\epsilon(x_0)=\{x\in\mathbb R\mid |x-x_0|<\epsilon\}
=(x_0-\epsilon,x_0+\epsilon).
$$

![[Kyle Kabasares - Complex Variables - Epsilon neighborhood on the real line.png|**Fig. 19** The neighborhood extends a distance $\epsilon$ to either side of $x_0$.]]

In $\mathbb C$, the condition $|z-z_0|<\epsilon$ gives an open disk. A **deleted neighborhood** also removes the center: $0<|z-z_0|<\epsilon$. The real analogue is $(x_0-\epsilon,x_0)\cup(x_0,x_0+\epsilon)$. Limits use deleted neighborhoods, because the value at the center does not matter for a limit.

![[Kyle Kabasares - Complex Variables - Shaded deleted neighborhood.png|**Fig. 20** The shaded disk has its center removed and its circumference dashed.]]

![[Kyle Kabasares - Complex Variables - Deleted neighborhood centered at zero.png|**Fig. 21** The origin is excluded from its deleted neighborhood.]]

### Interior, exterior, and boundary points

Let $S\subseteq\mathbb C$.

- An **interior point** $z_0$ has a neighborhood contained in $S$.
- An **exterior point** $z_0$ has a neighborhood that contains no point of $S$.
- At a **boundary point**, every neighborhood meets both $S$ and its complement.

![[Kyle Kabasares - Complex Variables - Interior and boundary points of a region.png|**Fig. 22** A small disk about the interior point lies in the region. The other marked point lies on the boundary.]]

**Example.** For the closed unit disk $S=\{z\in\mathbb C\mid |z|\le1\}$,

$$
\begin{aligned}
\operatorname{Int}(S)&=\{z\mid |z|<1\},\\
\operatorname{Ext}(S)&=\{z\mid |z|>1\},\\
\operatorname{Bdry}(S)&=\{z\mid |z|=1\}.
\end{aligned}
$$

If we add a point $z_1$ outside the disk, giving $S=\{z\in\mathbb C\mid |z|\le1\}\cup\{z_1\}$, then $z_1$ is also a boundary point. Every disk around $z_1$ contains $z_1\in S$ and points outside $S$.

![[Kyle Kabasares - Complex Variables - Unit disk and isolated boundary point.png|**Fig. 23** The point $z_1$ lies away from the disk and belongs to the boundary of the union.]]

### Open and closed sets

A set is **open** if it contains none of its boundary points. The open unit disk is an example.

![[Kyle Kabasares - Complex Variables - Open unit disk with dashed circumference.png|**Fig. 24** The dashed circle is excluded from the open disk.]]

A set is **closed** if it contains all its boundary points. The closed disk with the isolated point $z_1$ is an example.

![[Kyle Kabasares - Complex Variables - Closed disk with an isolated point.png|**Fig. 25** Both the solid circumference and the point $z_1$ belong to the set.]]

"Open" and "closed" are not opposites. Add the single boundary point $i$ to the open unit disk. The resulting set is neither open (it contains the boundary point $i$) nor closed (it does not contain the other boundary points).

![[Kyle Kabasares - Complex Variables - Open disk with one boundary point included.png|**Fig. 26** The dashed circumference is excluded except for the marked point $i$.]]

The **closure** of $S$ is $S$ together with all its boundary points.

### Accumulation points

A point $z_0$ is an **accumulation point** of $S$ if each deleted neighborhood $D_\epsilon(z_0)=\{z\in\mathbb C\mid 0<|z-z_0|<\epsilon\}$, $\epsilon>0$, contains at least one point of $S$. So there are points of $S$ arbitrarily close to $z_0$ but different from it. A limit $z\to z_0$ makes sense only at such a point.

![[Kyle Kabasares - Complex Variables - Deleted neighborhood of an accumulation point.png|**Fig. 27** The point $z\in S$ lies within distance $\epsilon$ of $z_0$ and is distinct from it.]]

### Connected and bounded sets, domains

An open set is **connected** if each pair of points $z_1,z_2$ in the set can be joined by a polygonal path, made of finitely many line segments, that lies entirely in the set. For open subsets of $\mathbb C$, this criterion is equivalent to the general definition of connectedness.

![[Kyle Kabasares - Complex Variables - Connected and disconnected sets.png|**Fig. 28** The points in the left sketch can be joined inside the region. The segment on the right crosses the gap between two components.]]

A **domain** is a nonempty, open, and connected set.

A set $S$ is **bounded** if there is a real $R>0$ such that every point of $S$ lies inside the circle $C_R=\{z\mid |z|=R\}$. Otherwise it is unbounded.

**Example.** The half-plane $S=\{z\mid\operatorname{Re}z\ge1\}$, that is, $x\ge1$ for $z=x+iy$, is closed, connected, and unbounded.

![[Kyle Kabasares - Complex Variables - Closed right half plane.png|**Fig. 29** The shaded half-plane includes the vertical boundary line $\operatorname{Re}z=1$.]]

The entire plane $\mathbb C$ is both open and closed as a subset of itself, because it has no boundary points. The real axis $\mathbb R$ is closed in the complex plane.

For a finite set $S=\{z_1,\ldots,z_n\}\subseteq\mathbb C$, every point of $S$ is a boundary point and every point outside $S$ is exterior. Thus $S$ is bounded and closed. It has no accumulation points. If it has more than one point, it is disconnected.

![[Kyle Kabasares - Complex Variables - Finite set of isolated complex points.png|**Fig. 30** Each dot is an isolated point and belongs to the boundary of the finite set.]]

### Worksheet 4

**1(a).** The half-plane $\operatorname{Im}z>1$ is a domain: it is nonempty, open, and connected.

![[Kyle Kabasares - Complex Variables - Open half plane above imaginary coordinate one.png|**Fig. 31** The shaded half-plane excludes the dashed line $\operatorname{Im}z=1$.]]

**1(b).** The set $|z-2+i|\le1$ can be written $|(x-2)+i(y+1)|\le1$. It is a closed disk of radius 1 centered at $2-i$. It contains its boundary, so it is not open and is not a domain.

![[Kyle Kabasares - Complex Variables - Closed disk centered at two minus i.png|**Fig. 32** The disk is centered at $(2,-1)$ and tangent to the real axis.]]

**2(a).** For $z_n=i^n$ with $n=1,2,3,\ldots$, the values repeat in the order $i,-1,-i,1$. The set of these four values is finite, so it has no accumulation points.

![[Kyle Kabasares - Complex Variables - Four points from the powers of i.png|**Fig. 33** The four distinct powers lie on the coordinate axes.]]

**2(b).** For $z_n=i^n/n$, the first four terms are $i,-1/2,-i/3,1/4$. The points cycle through the axes with modulus $1/n$. They approach zero, so $0$ is the only accumulation point.

![[Kyle Kabasares - Complex Variables - Powers of i scaled by the reciprocal index.png|**Fig. 34** The first four terms lie on different axes at decreasing distances from the origin.]]

### Limits of sequences

A sequence $z_n$ converges to $P$ if every open disk about $P$ contains all but finitely many terms. In Fig. 35, infinitely many terms stay outside a disk about $M$, so $M$ is not the limit.

![[Kyle Kabasares - Complex Variables - Disks around two candidate sequence limits.png|**Fig. 35** The sketch compares neighborhoods of $P$ and $M$ for a sequence approaching $P$.]]

**Examples.**

$$
\frac12+\frac in\longrightarrow\frac12,
\qquad
\left(-\frac13\right)^n+\left(2+\frac1{3n}\right)i
\longrightarrow2i.
$$

The sequence $i^n$ cycles through $i,-1,-i,1$ and does not converge. If $z_n\to x$ and $s_n\to y$, then $z_ns_n\to xy$ and $z_n+ws_n\to x+wy$ for any fixed $w\in\mathbb C$. Also $z_n/s_n\to x/y$ if $y\ne0$.

## Functions and mappings

### Real and imaginary parts

A function $f$ on a set $D$ of complex numbers assigns one complex number $w=f(z)$ to each $z\in D$. The set $D$ is the domain of definition. The set of all values $f(z)$ for $z\in D$ is the range $R$.

For $z=x+iy$, write $f(z)=u(x,y)+iv(x,y)$. The real-valued functions $u$ and $v$ of two real variables are the real and imaginary parts of the output. If the domain is all of $\mathbb C$, each part is a map $\mathbb R^2\to\mathbb R$.

![[Kyle Kabasares - Complex Variables - Mapping from the domain to the range.png|**Fig. 36** The map $w=f(z)$ takes points of $D$ in the $(x,y)$ plane to points of $R$ in the $(u,v)$ plane.]]

**Example.** For $f(z)=z^3$, expand the cube:

$$
\begin{aligned}
(x+iy)^3
&=x^3+3ix^2y-3xy^2-iy^3\\
&=(x^3-3xy^2)+i(3x^2y-y^3).
\end{aligned}
$$

Thus $u(x,y)=x^3-3xy^2$ and $v(x,y)=3x^2y-y^3$.

**Example.** For $f(z)=e^z=e^x(\cos y+i\sin y)$, the real and imaginary parts are $u=e^x\cos y$ and $v=e^x\sin y$.

![[Kyle Kabasares - Complex Variables - Exponential map sends lines to circles and rays.png|**Fig. 37** Under the exponential, $x=c$ maps to the circle of radius $e^c$. The line $y=c$ maps to the ray at angle $c$, excluding its origin.]]

### Mappings and images

We cannot draw the graph of a complex function, because it needs four real dimensions. Instead, we draw two planes and show where sets go. The **image** of a set $A$ under $f$ is $B=\{f(z)\mid z\in A\}$. A complex map $w=f(z)$ sends the input coordinates $(x,y)$ to output coordinates $(u,v)$, where $z=x+iy$ and $w=u+iv$.

For comparison, the graph of the real function $f(x)=1$ is a horizontal line, but its image is the single value 1.

![[Kyle Kabasares - Complex Variables - Constant function graph and singleton image.png|**Fig. 38** The graph of $f(x)=1$ is a horizontal line, while its image on $\mathbb R$ is the single value 1.]]

The range need not be open or connected. A continuous function maps a connected set to a connected set. An arbitrary function need not do this.

### Example: an affine map of a circle

Find the image of the circle $z(t)=(1+\cos t)+i(1+\sin t)$, $-\pi\le t\le\pi$, under $w=f(z)=(3+4i)z+(-2+i)$. The circle has center $1+i$ and radius 1.

Expand the map in components:

$$
w=(3+4i)(x+iy)+(-2+i)=(3x-4y-2)+i(4x+3y+1).
$$

Substitute $x(t)=1+\cos t$ and $y(t)=1+\sin t$:

$$
f(z(t))=(-3+3\cos t-4\sin t)+i(8+4\cos t+3\sin t),
$$

so

$$
u(t)=3\cos t-4\sin t-3,\qquad
v(t)=4\cos t+3\sin t+8.
$$

Then $(u(t)+3)^2+(v(t)-8)^2=(3\cos t-4\sin t)^2+(4\cos t+3\sin t)^2=25$, or $|w(t)-(-3+8i)|=5$. The image is the circle of radius 5 about $-3+8i$.

![[Kyle Kabasares - Complex Variables - Image of a circle under an affine map.png|**Fig. 39** The unit circle centered at $1+i$ maps to a circle of radius 5 centered at $-3+8i$.]]

There is a faster geometric way. Write $3+4i=5e^{i\alpha}$ with $\alpha=\arctan(4/3)\approx53.13^\circ$. Then the map does three simple steps: rotate about the origin by $\alpha$, scale by $|3+4i|=5$, and translate by $-2+i$. A rotation and a scaling map circles to circles. The center goes to $(3+4i)(1+i)+(-2+i)=-3+8i$ and the radius becomes $5\cdot1=5$.

```manim
const { Axes, Polygon, Dot, MathTex, ValueTracker, Create, FadeIn, Write, smooth } = manim;

const ax = new Axes({ xRange: [-9, 5, 1], yRange: [-1, 14, 1], xLength: 6.5, yLength: 7.2, tips: false }).shift([-3.0, 0, 0]);
const rot = new ValueTracker(0);
const scl = new ValueTracker(1);
const tr = new ValueTracker(0);
const alpha = Math.atan2(4, 3);
const map = (x, y) => {
  const a = rot.getValue(), s = scl.getValue(), t = tr.getValue();
  const X = s * (x * Math.cos(a) - y * Math.sin(a)) - 2 * t;
  const Y = s * (x * Math.sin(a) + y * Math.cos(a)) + 1 * t;
  return ax.c2p(X, Y);
};
const circlePts = () => {
  const pts = [];
  for (let k = 0; k < 80; k++) {
    const th = 2 * Math.PI * k / 80;
    pts.push(map(1 + Math.cos(th), 1 + Math.sin(th)));
  }
  return pts;
};
const orig = new Polygon({ vertices: circlePts(), color: '#888888', fillOpacity: 0, strokeWidth: 2 });
const circ = new Polygon({ vertices: circlePts(), color: '#5b8def', fillOpacity: 0.15 });
const center = new Dot({ point: map(1, 1), color: '#f2c94c' });
const marker = new Dot({ point: map(2, 1), color: '#e74c3c' });
circ.addUpdater((m) => { m.become(new Polygon({ vertices: circlePts(), color: '#5b8def', fillOpacity: 0.15 })); });
center.addUpdater((m) => { m.moveTo(map(1, 1)); });
marker.addUpdater((m) => { m.moveTo(map(2, 1)); });

await scene.play(new Create(ax));
scene.add(orig, circ, center, marker);
const title = new MathTex({ latex: String.raw`w=(3+4i)\,z+(-2+i)`, fontSize: 38 });
await title.waitForRender();
title.moveTo([3.6, 3.0, 0]);
await scene.play(new Write(title));

const steps = [
  [String.raw`1.\ \text{rotate by } 53.13^\circ`, rot, alpha],
  [String.raw`2.\ \text{scale by } |3+4i|=5`, scl, 5],
  [String.raw`3.\ \text{translate by } -2+i`, tr, 1],
];
let y = 1.8;
for (const [s, tracker, target] of steps) {
  const label = new MathTex({ latex: s, fontSize: 32 });
  await label.waitForRender();
  label.moveTo([3.6, y, 0]);
  await scene.play(new FadeIn(label));
  await scene.play(tracker.animateTo(target, { duration: 2.5, rateFunc: smooth }));
  y -= 0.9;
}
circ.clearUpdaters(); center.clearUpdaters(); marker.clearUpdaters();
const result = new MathTex({ latex: String.raw`|w-(-3+8i)|=5`, fontSize: 36, color: '#5b8def' });
await result.waitForRender();
result.moveTo([3.6, -1.2, 0]);
await scene.play(new Write(result));
await scene.wait(2);
```

**Fig. 39a** The affine map $w=(3+4i)z+(-2+i)$ in three steps. The gray unit circle about $1+i$ is rotated about the origin by $\arg(3+4i)\approx53.13^\circ$, scaled by 5, and translated by $-2+i$. The yellow center ends at $-3+8i$. The red point $2+i$ shows the rotation.

To invert the map, move the translation to the other side and divide: $z=(w-(-2+i))/(3+4i)$.

## Limits

### Real limits

For a real function defined around $c$, continuity at $c$ requires both one-sided limits to exist and to agree with the function value:

$$
\lim_{x\to c^+}f(x)=f(c)=\lim_{x\to c^-}f(x).
$$

![[Kyle Kabasares - Complex Variables - Continuous real function at c.png|**Fig. 40** The graph approaches the marked value $f(c)$ from either side.]]

The $\epsilon$–$\delta$ definition of $\lim_{x\to x_0}f(x)=L$: for every $\epsilon>0$ there is a $\delta>0$ such that $|f(x)-L|<\epsilon$ whenever $0<|x-x_0|<\delta$ and $x$ is in the domain. The condition $0<|x-x_0|$ excludes $x=x_0$. Fig. 41 shows the continuous case $f(x_0)=L$, where the inequality also holds at $x_0$.

![[Kyle Kabasares - Complex Variables - Epsilon and delta intervals for a real limit.png|**Fig. 41** A horizontal interval of radius $\delta$ about $x_0$ keeps the corresponding function values within $\epsilon$ of $L$.]]

### Complex limits

Let $z_0$ be an accumulation point of the domain. The statement $\lim_{z\to z_0}f(z)=w_0$ means: for every real $\epsilon>0$ there is a real $\delta>0$ such that

$$
0<|z-z_0|<\delta\quad\Longrightarrow\quad |f(z)-w_0|<\epsilon
$$

for $z$ in the domain. The value $f(z_0)$ does not need to exist.

Read it as a game. Someone gives you an output disk of radius $\epsilon$ around $w_0$. You must find an input disk of radius $\delta$ around $z_0$ whose points (except the center) all map **into** the output disk. The image does not have to fill the output disk.

![[Kyle Kabasares - Complex Variables - Neighborhoods in the input and output planes.png|**Fig. 42** The image of the relevant input neighborhood fits inside the $\epsilon$-neighborhood of $w_0$.]]

![[Kyle Kabasares - Complex Variables - Deleted input disk mapped inside the output disk.png|**Fig. 43** The arrows show points of the input disk mapping into the output disk.]]

In one real dimension you can approach only from two sides. In the complex plane the condition must hold for every approach through the domain: along lines, spirals, or any other path.

![[Kyle Kabasares - Complex Variables - Approach directions for a complex limit.png|**Fig. 44** The dotted arrows show several directions toward $z_0$, and the disk around $L$ represents the tolerance for the corresponding outputs.]]

The choice of $\delta$ depends on $\epsilon$, and it is not unique: if a positive $\delta$ works, then so do $\delta/2$ and $\delta/4$.

### Epsilon–delta proofs

**Example.** For $f(z)=i\bar z/2$ on the open unit disk, prove $\lim_{z\to1}f(z)=i/2$.

![[Kyle Kabasares - Complex Variables - Open disk for the conjugation limit.png|**Fig. 45** The domain is the open disk $|z|<1$, and the approach point $1$ lies on its boundary.]]

Start with the distance to the proposed limit and simplify it until it contains $|z-1|$. Use $|z_1z_2|=|z_1||z_2|$ and $|\bar w|=|w|$:

$$
\left|f(z)-\frac i2\right|
=\left|\frac{i(\bar z-1)}2\right|
=\frac{|\bar z-1|}{2}=\frac{|z-1|}{2}.
$$

Choose $\delta=2\epsilon$. Then $0<|z-1|<\delta$ implies $\left|f(z)-i/2\right|<\epsilon$.

**Worksheet 1(a).** To show $\lim_{z\to z_0}\bar z=\bar z_0$, use $|\bar z-\bar z_0|=|\overline{z-z_0}|=|z-z_0|$. The choice $\delta=\epsilon$ gives the required estimate.

**Problem 4.** Show that $\lim_{z\to z_0}(az+b)=az_0+b$. Estimate the difference directly:

$$
|(az+b)-(az_0+b)|=|az-az_0|=|a(z-z_0)|=|a|\,|z-z_0|.
$$

For $a\ne0$, this is less than $\epsilon$ whenever $|z-z_0|<\epsilon/|a|$, so $\delta=\epsilon/|a|$. For $a=0$, the difference is identically zero and every $\delta$ works.

### Showing that a limit does not exist

If two paths to $z_0$ give different limits, then the limit does not exist.

**Example.** Show that $z/\bar z$ has no limit as $z\to0$. On the real axis, $z=x$ with $x\ne0$, and the quotient is $x/x=1$. On the imaginary axis, $z=iy$ with $y\ne0$, and $z/\bar z=iy/(-iy)=-1$. The two path limits differ, so $\lim_{z\to0}z/\bar z$ does not exist.

![[Kyle Kabasares - Complex Variables - Real axis approach to the origin.png|**Fig. 46** The arrow marks an approach to zero along the real axis.]]

Polar form shows all directions at once. For $z=re^{i\theta}$, $\bar z=re^{-i\theta}$ and

$$
\frac{z}{\bar z}=e^{2i\theta},
\qquad
\operatorname{Re}\frac{z}{\bar z}=\cos2\theta=\frac{x^2-y^2}{x^2+y^2}.
$$

The value depends only on the direction $\theta$, not on the distance $r$. So along each ray it is constant, and different rays give different constants. Other paths give the same kind of result: along $x=y$ ($\theta=\pi/4$) the value is $i$, and along the parabola $x=y^2$, which is tangent to the imaginary axis at $0$, the limit is $-1$.

```graph3d
bounds: [-5.2, 4.6, 5.2, -4.6]
bounds3d: [[-1.15, 1.15], [-1.15, 1.15], [-1.3, 1.3]]
height: 460
width: 560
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
  az: {slider: {start: 0.5, visible: false}}
  el: {slider: {start: 0.8, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):cos(2*v)', [0.02, 1], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 1, stepsU: 6, stepsV: 48, fixed: true}},
  {type: line3d, def: [[0, 0, 1], [1, 0, 1]], att: {strokeColor: '#c0392b', strokeWidth: 4, fixed: true}},
  {type: line3d, def: [[0, 0, -1], [0, 1, -1]], att: {strokeColor: '#1e8449', strokeWidth: 4, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0.7071, 0.7071, 0]], att: {strokeColor: '#e67e22', strokeWidth: 4, fixed: true}},
  {type: line3d, def: [[0, 0, -1.3], [0, 0, 1.3]], att: {strokeColor: '#555555', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line3d, def: [[-1.15, 0, -1.3], [1.15, 0, -1.3]], att: {strokeColor: '#555555', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, -1.15, -1.3], [0, 1.15, -1.3]], att: {strokeColor: '#555555', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: text3d, def: [[1.25, 0, -1.3], 'x'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 1.25, -1.3], 'y'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[1.08, 0, 1.0], 'real axis: 1'], att: {fontSize: 13, fixed: true, anchorX: 'right', color: '#c0392b'}},
  {type: text3d, def: [[0, 1.05, -1.08], 'imaginary axis: −1'], att: {fontSize: 13, fixed: true, anchorX: 'left', color: '#1e8449'}},
  {type: text3d, def: [[0.76, 0.76, 0], 'x = y: 0'], att: {fontSize: 13, fixed: true, anchorX: 'right', color: '#e67e22'}}
]
```

**Fig. 46a** Surface of $\operatorname{Re}(z/\bar z)=\cos2\theta=(x^2-y^2)/(x^2+y^2)$ over the punctured unit disk. Each ray toward $0$ keeps a constant height: $1$ on the real axis (red), $-1$ on the imaginary axis (green), and $0$ on the diagonal $x=y$ (orange). So the limit at $0$ does not exist.

### Uniqueness of the limit

A function cannot have two different limits at the same point. The idea: choose $\epsilon$ so small that the two $\epsilon$-disks around the candidates do not overlap. Then $f(z)$ cannot be in both disks.

![[Kyle Kabasares - Complex Variables - Two candidate complex limits.png|**Fig. 47** The two proposed limits have disjoint neighborhoods of radius $D/10$.]]

**Proof.** Suppose $w_0\ne y_0$ are both limits of $f(z)$ as $z\to z_0$. Choose $\epsilon=|w_0-y_0|/3$. (Any $\epsilon\le|w_0-y_0|/2$ works; Fig. 47 uses $D/10$ with $D=|w_0-y_0|$.) The two limit conditions supply $\delta_1,\delta_2>0$. Let $\delta=\min\{\delta_1,\delta_2\}$. Because $z_0$ is an accumulation point of the domain, there is a domain point $z$ with $0<|z-z_0|<\delta$. At this point both $|f(z)-w_0|<\epsilon$ and $|f(z)-y_0|<\epsilon$. The triangle inequality gives

$$
3\epsilon=|w_0-y_0|
\le|f(z)-w_0|+|f(z)-y_0|
<2\epsilon,
$$

a contradiction.

### Limits of the real and imaginary parts

Write $f(z)=u(x,y)+iv(x,y)$, $z=x+iy$, $z_0=x_0+iy_0$, and $w_0=u_0+iv_0$. Then $\lim_{z\to z_0}f(z)=w_0$ if and only if

$$
\lim_{(x,y)\to(x_0,y_0)}u(x,y)=u_0
\qquad\text{and}\qquad
\lim_{(x,y)\to(x_0,y_0)}v(x,y)=v_0.
$$

For the proof, compare the distances: $|u-u_0|\le|f-w_0|$ and $|v-v_0|\le|f-w_0|$, while $|f-w_0|\le|u-u_0|+|v-v_0|$.

**Example.** Find the limit of $f(z)=(z+i)^2$ as $z\to2-i$. With $z=x+iy$,

$$
\begin{aligned}
f(z)&=z^2+2iz-1\\
&=(x^2-y^2-2y-1)+i(2xy+2x).
\end{aligned}
$$

The two parts are polynomials, so they are continuous at $(2,-1)$. Substitution gives the real part $4-1+2-1=4$ and the imaginary part $2(2)(-1)+2(2)=0$. Therefore the limit is $4$. As a check, $(2-i+i)^2=4$.

### Limits at infinity

The extended complex plane adds one point, $\infty$, to $\mathbb C$. A point can go to infinity in any direction.

![[Kyle Kabasares - Complex Variables - Directions toward complex infinity.png|**Fig. 48** The arrows indicate that points can tend to infinity in any direction in the plane.]]

For each $\epsilon>0$, the region $|z|>1/\epsilon$ together with $\infty$ is a neighborhood of infinity. Under stereographic projection, it corresponds to a cap around the north pole of the sphere.

![[Kyle Kabasares - Complex Variables - Neighborhood outside a circle at infinity.png|**Fig. 49** The finite part of the neighborhood lies outside the circle $|z|=1/\epsilon$.]]

![[Kyle Kabasares - Complex Variables - Neighborhood of infinity on the sphere.png|**Fig. 50** The cap around the north pole represents a neighborhood of infinity on the extended complex plane.]]

"$f(z)\to\infty$" means that $|f(z)|$ becomes larger than every bound. The reciprocal $w\mapsto1/w$ exchanges $0$ and $\infty$. This gives three rules that reduce limits at infinity to ordinary limits at $0$:

$$
\begin{aligned}
\lim_{z\to z_0} f(z)=\infty
&\iff \lim_{z\to z_0}\frac{1}{f(z)}=0,\\
\lim_{z\to\infty} f(z)=w_0
&\iff \lim_{\zeta\to0} f(1/\zeta)=w_0,\\
\lim_{z\to\infty} f(z)=\infty
&\iff \lim_{\zeta\to0}\frac{1}{f(1/\zeta)}=0.
\end{aligned}
$$

**Proof of the first rule.** $\lim_{z\to z_0}f(z)=\infty$ means: for every $\epsilon>0$ there is $\delta>0$ such that $|f(z)|>1/\epsilon$ whenever $0<|z-z_0|<\delta$ in the domain. That is, $f(z)$ is in the neighborhood of infinity.

![[Kyle Kabasares - Complex Variables - Function value outside the radius one over epsilon.png|**Fig. 51** The value $f(z)$ lies outside the circle of radius $1/\epsilon$.]]

Where the reciprocal is defined, this inequality is equivalent to

$$
\left|\frac1{f(z)}-0\right|=\frac1{|f(z)|}<\epsilon,
$$

which is the definition of $\lim_{z\to z_0}1/f(z)=0$. The other two rules follow in the same way with $z=1/\zeta$, because $|z|>1/\delta$ exactly when $0<|\zeta|<\delta$.

**Example.** $\lim_{z\to-1}(iz+3)/(z+1)=\infty$ by the first rule, because

$$
\lim_{z\to-1}\frac{z+1}{iz+3}=\frac{0}{-i+3}=0.
$$

**Example.** Find the limit of $f(z)=(2z^3-1)/(z^2+1)$ as $z\to\infty$. The numerator has higher degree, so we expect $\infty$. Use the third rule with $\zeta=1/z$ and multiply the numerator and denominator by $\zeta^3$:

$$
g(\zeta)=\frac1{f(1/\zeta)}
=\frac{(1/\zeta)^2+1}{2(1/\zeta)^3-1}
=\frac{\zeta+\zeta^3}{2-\zeta^3}.
$$

We show $g(\zeta)\to0$ as $\zeta\to0$. You can do this with the $\epsilon$–$\delta$ definition, with $\zeta=re^{i\theta}$ and $r\to0$, or with the two real parts of $g$. Here is the $\epsilon$–$\delta$ proof. We need $\delta>0$ such that

$$
\left|\frac{\zeta+\zeta^3}{2-\zeta^3}\right|<\epsilon
\qquad\text{whenever }0<|\zeta|<\delta.
$$

Let $r=|\zeta|$. Bound the numerator from above with the triangle inequality, $|\zeta+\zeta^3|\le r+r^3$. Bound the denominator from below with the reverse form, $|2-\zeta^3|\ge2-r^3$. For $r<1$, $r^3<r$ and $2-r^3>1$, so

$$
|g(\zeta)|\le\frac{r+r^3}{2-r^3}\le\frac{2r}{1}=2r.
$$

Choose $\delta=\min(1,\epsilon/2)$. Then $0<r<\delta$ gives $|g(\zeta)|<2\delta\le\epsilon$. Thus $g(\zeta)\to0$, and $f(z)\to\infty$ as $z\to\infty$.

**Problem 5(a).** Find $\lim_{z\to\infty}4z^2/(z-1)^2$. Substitute $z=1/\zeta$ and let $\zeta\to0$. Multiply the numerator and denominator by $\zeta^2$:

$$
\lim_{\zeta\to0}\frac{4(1/\zeta)^2}{(1/\zeta-1)^2}
=\lim_{\zeta\to0}\frac{4}{1-2\zeta+\zeta^2}
=4.
$$

**Problem 5(b).** Show that $\lim_{z\to1}1/(z-1)^3=\infty$. By the first rule, it is sufficient that the reciprocal has limit $\lim_{z\to1}(z-1)^3=0$.

**Worksheet 3(a).** For a linear fractional map $T(z)=(az+b)/(cz+d)$ with $ad-bc\ne0$, $\lim_{z\to\infty}T(z)=\infty$ if $c=0$. In this case $d\ne0$ and $T(z)=(a/d)z+b/d$ with $a\ne0$, a nonconstant affine function, whose modulus goes to infinity.

## Continuity

A function $f$ is **continuous** at $z_0$ if three conditions hold: the limit $\lim_{z\to z_0}f(z)$ exists, $f(z_0)$ is defined, and the two are equal:

$$
\lim_{z\to z_0}f(z)=f(z_0).
$$

For example, $\bar z$ and $az+b$ are continuous everywhere (Worksheet 1(a) and Problem 4). The function $z/\bar z$ cannot be made continuous at $0$ with any value, because its limit there does not exist.

## The complex derivative

### Definition

The real difference quotient is $[f(x+h)-f(x)]/h$. For a complex increment $\Delta z=\Delta x+i\Delta y$, the derivative is

$$
f'(z_0)
=\lim_{\Delta z\to0}\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}
=\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0},
$$

when the limit exists. As for every complex limit, $\Delta z$ can go to $0$ from every direction, and all directions must give the same value.

**Example.** For $f(z)=3z^2+1$, the constants cancel in the difference quotient:

$$
\frac{3(z+\Delta z)^2+1-(3z^2+1)}{\Delta z}
=\frac{6z\Delta z+3(\Delta z)^2}{\Delta z}
=6z+3\Delta z.
$$

Let $\Delta z\to0$ to get $f'(z)=6z$ at every $z\in\mathbb C$.

**Example.** For $f(z)=\bar z$, the difference quotient at any $z$ is

$$
\frac{\overline{z+\Delta z}-\bar z}{\Delta z}
=\frac{\overline{\Delta z}}{\Delta z}
=\frac{\Delta x-i\Delta y}{\Delta x+i\Delta y}.
$$

With $\Delta y=0$ and $\Delta x\to0$, the quotient is $\Delta x/\Delta x=1$. With $\Delta x=0$ and $\Delta y\to0$, the quotient is $-i\Delta y/(i\Delta y)=-1$. The two path limits are different, so conjugation is nowhere complex differentiable. This is the same direction dependence as for $z/\bar z$.

![[Kyle Kabasares - Complex Variables - Conjugation reflects a point.png|**Fig. 52** The point $z$ and its conjugate are reflections across the real axis.]]

Conjugation is a very simple map, a reflection. As a map $\mathbb R^2\to\mathbb R^2$ it is differentiable everywhere. Complex differentiability is a much stronger condition.

### Differentiation rules

The usual rules hold, with the same proofs as in real analysis: the power rule $\frac{d}{dz}z^n=nz^{n-1}$, the sum rule $[f(z)+g(z)]'=f'(z)+g'(z)$, the product rule, the quotient rule, and the chain rule.

**Worksheet. Power rule by induction.** Use the product rule

$$
\frac{d}{dz}[f(z)g(z)]=f(z)g'(z)+f'(z)g(z).
$$

For $n=1$, $\frac{d}{dz}z=1$ directly from the difference quotient. For $n=2$, apply the product rule to $f(z)=g(z)=z$:

$$
\frac{d}{dz}(z^2)=\frac{d}{dz}(zz)=z(1)+1(z)=2z.
$$

For the inductive step, assume $\frac{d}{dz}(z^k)=kz^{k-1}$. Then

$$
\frac{d}{dz}(z^{k+1})
=\frac{d}{dz}(z^k z)
=z^k(1)+kz^{k-1}z
=z^k+kz^k
=(1+k)z^k.
$$

Thus $\frac{d}{dz}(z^n)=nz^{n-1}$ for every positive integer $n$.

## The Cauchy–Riemann equations

### Derivation

The derivative must be the same along every path. Compare two simple paths, horizontal and vertical. This gives two conditions on $u$ and $v$.

Write $f(z)=u(x,y)+iv(x,y)$ for $z=x+iy$. Let $z_0=x_0+iy_0$ and $\Delta z=\Delta x+i\Delta y$. The difference quotient is

$$
\frac{u(x_0+\Delta x,y_0+\Delta y)-u(x_0,y_0)
+i\bigl[v(x_0+\Delta x,y_0+\Delta y)-v(x_0,y_0)\bigr]}
{\Delta x+i\Delta y}.
$$

**Horizontal path.** Take $\Delta y=0$ and let $\Delta x\to0$. The quotient separates into two real difference quotients, one multiplied by $i$. If the complex derivative exists,

$$
f'(z_0)=u_x(x_0,y_0)+iv_x(x_0,y_0).
$$

**Vertical path.** Take $\Delta x=0$ and let $\Delta y\to0$. The quotient is

$$
\frac{u(x_0,y_0+\Delta y)-u(x_0,y_0)}{i\Delta y}
+i\frac{v(x_0,y_0+\Delta y)-v(x_0,y_0)}{i\Delta y}.
$$

Use $1/i=-i$:

$$
\begin{aligned}
f'(z_0)
&=\lim_{\Delta y\to0}\left[
\frac{v(x_0,y_0+\Delta y)-v(x_0,y_0)}{\Delta y}
-i\frac{u(x_0,y_0+\Delta y)-u(x_0,y_0)}{\Delta y}
\right]\\
&=v_y(x_0,y_0)-iu_y(x_0,y_0).
\end{aligned}
$$

**Compare.** If $f$ is differentiable at $z_0$, both paths give the same number:

$$
\begin{aligned}
f'(z_0)&=u_x(x_0,y_0)+iv_x(x_0,y_0),\\
f'(z_0)&=v_y(x_0,y_0)-iu_y(x_0,y_0).
\end{aligned}
$$

Equate the real parts and the imaginary parts:

$$
\boxed{
\begin{aligned}
u_x(x_0,y_0)&=v_y(x_0,y_0),\\
v_x(x_0,y_0)&=-u_y(x_0,y_0).
\end{aligned}}
$$

These **Cauchy–Riemann equations** are necessary for complex differentiability. Alone, they are not sufficient; the theorem below adds a continuity condition.

### What the equations mean

As a map $\mathbb R^2\to\mathbb R^2$, $(x,y)\mapsto(u,v)$ has the Jacobian matrix of partial derivatives. With $a=u_x$ and $b=v_x$, the Cauchy–Riemann equations say that it has the special form

$$
\begin{pmatrix}u_x&u_y\\v_x&v_y\end{pmatrix}
=\begin{pmatrix}a&-b\\b&a\end{pmatrix}
=\sqrt{a^2+b^2}\begin{pmatrix}\cos\varphi&-\sin\varphi\\\sin\varphi&\cos\varphi\end{pmatrix}.
$$

This is a rotation by $\varphi$ followed by a scaling, which is exactly multiplication by the complex number $f'(z_0)=a+ib$. So a complex differentiable function acts near each point like the map $w=f'(z_0)\,z$: it rotates and scales small pieces of the plane, without stretching them in one direction only.

**Question.** How does complex differentiability compare with differentiability for maps $\mathbb R^2\to\mathbb R^2$? Consider

$$
f(x,y)=\underbrace{(3x+2y)}_{u}+i\underbrace{(2x+5y)}_{v}.
$$

Here $u_x=3$, $u_y=2$, $v_x=2$, and $v_y=5$. As a real map, $f$ is linear and therefore differentiable everywhere. But its Jacobian $\begin{pmatrix}3&2\\2&5\end{pmatrix}$ is not of the form $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$: the Cauchy–Riemann equations $3=5$ and $2=-2$ fail everywhere. So $f$ is nowhere complex differentiable.

### Examples

**Example.** Let $f(z)=z^2$, so $f'(z)=2z$. In Cartesian form,

$$
f(z)=(x+iy)^2=\underbrace{(x^2-y^2)}_{u(x,y)}+i\underbrace{2xy}_{v(x,y)},
$$

$$
\begin{aligned}
u_x&=2x, & v_x&=2y,\\
u_y&=-2y, & v_y&=2x.
\end{aligned}
$$

Both equations hold, since $u_x=v_y$ and $v_x=-u_y$. Also $u_x+iv_x=2x+2iy=2z$, as expected.

**Example.** For $f(z)=|z|^2$, write

$$
f(x,y)=|x+iy|^2=\underbrace{(x^2+y^2)}_{u(x,y)}+i\underbrace{0}_{v(x,y)}.
$$

The equation $u_x=v_y$ gives $2x=0$, and $v_x=-u_y$ gives $0=-2y$. Together they give the single candidate point $(0,0)$.

**Extra credit.** Prove that $f(z)=|z|^2$ is differentiable at $0$. The difference quotient at $0$ is

$$
\frac{|\Delta z|^2-0}{\Delta z}=\frac{\Delta z\,\overline{\Delta z}}{\Delta z}=\overline{\Delta z}\longrightarrow0.
$$

So $f'(0)=0$. At every other point the Cauchy–Riemann equations fail, so $f$ is differentiable only at $0$.

### Sufficient conditions

> [!note]
> **Theorem.** Let $f(z)=u(x,y)+iv(x,y)$ be defined throughout an $\epsilon$-neighborhood of $z_0=x_0+iy_0$. Suppose that all first-order partial derivatives of $u$ and $v$ exist throughout that neighborhood. If these partial derivatives are continuous at $(x_0,y_0)$ and satisfy $u_x=v_y$ and $v_x=-u_y$ there, then $f'(z_0)$ exists, and $f'(z_0)=u_x+iv_x$.

The continuity condition is important. It makes $(u,v)$ differentiable as a real map, so the horizontal and vertical directions control all other directions.

### Polar form

Near a point $z_0\ne0$, polar coordinates are often simpler. Use $x=r\cos\theta$ and $y=r\sin\theta$ and apply the chain rule to $u$:

$$
\begin{aligned}
u_r
&=u_x\frac{\partial x}{\partial r}+u_y\frac{\partial y}{\partial r}
=u_x\cos\theta+u_y\sin\theta,\\
u_\theta
&=u_x\frac{\partial x}{\partial\theta}+u_y\frac{\partial y}{\partial\theta}
=-ru_x\sin\theta+ru_y\cos\theta.
\end{aligned}
$$

The same calculation for $v$ gives

$$
\begin{aligned}
v_r&=v_x\cos\theta+v_y\sin\theta,\\
v_\theta&=-rv_x\sin\theta+rv_y\cos\theta.
\end{aligned}
$$

Use $v_x=-u_y$ and $v_y=u_x$ in the last two equations:

$$
\begin{aligned}
v_r&=-u_y\cos\theta+u_x\sin\theta,\\
v_\theta&=ru_y\sin\theta+ru_x\cos\theta.
\end{aligned}
$$

Compare with the expressions for $u_r$ and $u_\theta$. This gives the **Cauchy–Riemann equations in polar coordinates**:

$$
\boxed{v_\theta=ru_r,\qquad u_\theta=-rv_r}
$$

The derivative in polar form is $f'(z_0)=e^{-i\theta}(u_r+iv_r)$. To check this, substitute the chain-rule expressions and the Cartesian equations: $u_r+iv_r=(u_x+iv_x)(\cos\theta+i\sin\theta)$.

**Example.** Consider $f(z)=\ln r+i\theta$ for $z=re^{i\theta}$ with $r>0$ and $-\pi<\theta<\pi$. Here $u=\ln r$ and $v=\theta$, so

$$
ru_r=r\cdot\frac1r=1=v_\theta,
\qquad
u_\theta=0=-rv_r.
$$

The partial derivatives are continuous on this domain, so $f$ is differentiable there, with

$$
f'(z)=e^{-i\theta}\left(\frac1r+i\cdot0\right)=\frac{1}{re^{i\theta}}=\frac1z.
$$

This function is the principal logarithm $\operatorname{Log}z$ away from its cut; see [[Branches of complex elementary functions]].

## Analytic functions

### Definitions

A function $f$ is **analytic at $z_0$** if it is complex differentiable at every $z$ in some $\epsilon$-neighborhood of $z_0$. Differentiability at a single point is not sufficient. For example, $|z|^2$ is differentiable at $0$ but analytic nowhere.

![[Kyle Kabasares - Complex Variables - Analytic neighborhood of z0.png|**Fig. 53** The hatched region around $z_0$ marks a neighborhood where $f$ is differentiable.]]

For comparison, real functions can be continuous without being differentiable. The function $f(x)=|x|$ is continuous, but it is not differentiable at the origin. Its derivative is $-1$ for $x<0$ and $1$ for $x>0$.

![[Kyle Kabasares - Complex Variables - Absolute value and its derivative.png|**Fig. 54** The V-shaped graph of $|x|$ and the two constant branches of its derivative.]]

A function $f$ is **entire** if it is analytic everywhere in the complex plane.

> [!note]
> **Liouville's theorem** (proved with the Cauchy integral formula in [[Cauchy’s theorem and integral formula problems]]). If $f$ is entire and bounded, so that $|f(z)|\le M$ for every $z\in\mathbb C$ and a constant $M$, then $f(z)=k$ for a constant $k\in\mathbb C$.

A point $z_0$ is a **singularity** (singular point) of $f$ if $f$ is not analytic at $z_0$ but is analytic at some point in every neighborhood of $z_0$.

![[Kyle Kabasares - Complex Variables - Singularity at the origin.png|**Fig. 55** The sketch shows two branches rising near the vertical axis and marks $0$ as a singularity.]]

**Examples**

1. Polynomials are entire and have no singularities in the complex plane. A degree-$n$ polynomial with leading coefficient $a_n$ factors as $f(z)=a_n\prod_{j=1}^n(z-z_j)$.
2. The function $f(z)=1/z$ is analytic at every $z\ne0$. The origin is a singular point.
3. For $f(z)=\bar z=x-iy$, we have $u(x,y)=x$ and $v(x,y)=-y$. Then $u_x=1$ and $v_y=-1$, so the first Cauchy–Riemann equation fails everywhere. Thus $\bar z$ is nowhere differentiable and nowhere analytic. It has no singularities in the sense above, because there are no analytic points near any point.
4. The function $f(z)=|z|^2=z\bar z$ is differentiable only at $0$, so it is also analytic nowhere.

### Properties of analytic functions

1. The sum of two analytic functions is analytic.
2. The product of two analytic functions is analytic.
3. The quotient of two analytic functions is analytic where the denominator is not zero.
4. The composition $f(g(z))$ is analytic where $g$ is analytic and $f$ is analytic at $g(z)$.

These follow from the differentiation rules.

**Example.** Show that exactly one of $f(z)=z^2$ and $\overline{f(z)}=\overline{z^2}$ is analytic. For $f$,

$$
f(z)=(x+iy)^2=\underbrace{(x^2-y^2)}_{u(x,y)}+i\underbrace{2xy}_{v(x,y)}.
$$

The partial derivatives are continuous and satisfy $u_x=2x=v_y$ and $v_x=2y=-u_y$ everywhere. Thus $f$ is entire. Conjugation changes $u+iv$ to $u-iv$:

$$
\overline{f(z)}=(x-iy)^2=(x^2-y^2)+i(-2xy).
$$

Now $U=x^2-y^2$ and $V=-2xy$. The equations $U_x=V_y$ and $V_x=-U_y$ become $2x=-2x$ and $-2y=2y$. They hold only at $x=y=0$, which is not a neighborhood. So $\overline{z^2}$ is analytic nowhere.

## Appendix: argument of a product

**Claim.** $\operatorname{Arg}(z_1z_2)=\operatorname{Arg}(z_1)+\operatorname{Arg}(z_2)$ when $\operatorname{Re}(z_1)>0$ and $\operatorname{Re}(z_2)>0$.

Write $z_1=r_1e^{i\theta_1}$ and $z_2=r_2e^{i\theta_2}$ with $\theta_j=\operatorname{Arg}(z_j)$. Then

$$
z_1z_2=r_1r_2e^{i(\theta_1+\theta_2)}.
$$

Both principal arguments lie strictly between $-\pi/2$ and $\pi/2$, so $-\pi<\theta_1+\theta_2<\pi$. This is in the principal range $(-\pi,\pi]$, so $\operatorname{Arg}(z_1z_2)=\theta_1+\theta_2$. Without the condition the rule can fail: for $z_1=z_2=-1$, $\operatorname{Arg}(z_1)+\operatorname{Arg}(z_2)=2\pi$, but $\operatorname{Arg}(1)=0$.

![[Kyle Kabasares - Complex Variables - Principal arguments in the right half-plane.png|**Fig. 56** The right semicircle spans angles from $-\pi/2$ to $\pi/2$.]]

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

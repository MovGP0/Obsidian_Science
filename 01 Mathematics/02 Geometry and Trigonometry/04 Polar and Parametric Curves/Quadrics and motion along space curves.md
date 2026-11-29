---
title: "Quadrics and motion along space curves"
---

> [!TLDR]
> Classify surfaces from their cross-sections, then use vector-valued functions to describe motion, arc length, and coordinates.

This note has two parts. The first part recognizes quadric surfaces from their traces, which are the curves that you get when you fix one coordinate. The second part describes curves in space with vector-valued functions and uses them for velocity, acceleration, arc length, and curvilinear coordinates. For a systematic classification of quadrics, see [[Quadric surfaces and their classification]]. For moving frames along space curves, see [[Space curves and moving frames]]. For more on circular and cylindrical coordinates, see [[04.08 Circular and cylindrical coordinates]].

## Graphs in the plane and in space

### Conic sections as a reminder

The hyperbola $y^2/b^2-x^2/a^2=1$ opens along the $y$-axis. The equations $y=c_1x^2$ and $x=c_2y^2$ give parabolas with different axes. These plane curves appear again below as the traces of quadric surfaces.

![[Kyle Kabasares - Calculus III - Vector Calculus - Vertical hyperbola.png|**Fig. 29** The hyperbola opens upward and downward.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Parabola orientations.png|**Fig. 30** For positive coefficients, $y=c_1x^2$ opens upward and $x=c_2y^2$ opens to the right.]]

### Explicit and implicit graphs

In $y=f(x)$, the input $x$ is in the domain and the output $y$ is in the range. In three dimensions, $z=f(x,y)$ gives a height at each input pair. Equivalently, the graph is the zero set of $g(x,y,z)=f(x,y)-z$. The implicit form $g(x,y,z)=0$ is more general: it also describes surfaces, such as a sphere, that are not the graph of one function.

![[Kyle Kabasares - Calculus III - Vector Calculus - Graph of one variable.png|**Fig. 31** The value $y_0=f(x_0)$ is read from a graph in the plane.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Graph of two variables.png|**Fig. 32** The value $z_0=f(x_0,y_0)$ lies over the input pair $(x_0,y_0)$.]]

### Planes and quadrics

A plane has the form $ax+by+cz+d=0$ with the normal vector $\langle a,b,c\rangle$. A plane is the set of zeros of a polynomial of degree one. A **quadric** is the set of zeros of a polynomial of degree two:

$$
Ax^2+By^2+Cz^2+Dxy+Eyz+Fxz+Gx+Hy+Iz+J=0.
$$

The mixed terms $Dxy$, $Eyz$, and $Fxz$ correspond to a rotation of the surface. The linear terms $Gx$, $Hy$, and $Iz$ correspond to a translation. This note uses only axis-aligned surfaces without mixed terms. Most examples also have no linear terms, so they have the form $Ax^2+By^2+Cz^2+J=0$.

## Quadric surfaces from traces

A surface in space is difficult to draw directly. Its traces are plane curves, which are easier to draw. Use this method:

1. Fix $x$ (for example $x=0$) and identify the curve in the $yz$-plane.
2. Fix $y$ and identify the curve in the $xz$-plane.
3. Fix $z$ at several heights and identify the horizontal curves.
4. Put the traces together. The signs of the squared terms and the constant decide which conic sections occur.

### Parabolic cylinder

For $z=x^2$, the equation does not contain $y$. Thus $y$ is free: the same parabola repeats along the $y$ direction and forms a trough. A surface in which one variable is missing is called a **cylinder** over the curve in the other two variables.

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-2.5, 2.5], [-2.5, 2.5], [-0.5, 4.5]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: functiongraph3d, def: ['x*x', [-2, 2], [-2, 2]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 16, stepsV: 12, fixed: true}},
  {type: curve3d, def: ['f(t):t', 'f(t):1', 'f(t):t*t', [-2, 2]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[-2.0, 1, 4.2], 'trace y = 1'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [2.4, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.75, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 2.4, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 2.75, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 4.4]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 4.75], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 33** The parabolic cylinder $z=x^2$ for $-2\le x,y\le2$. Every trace at fixed $y$ is the same parabola. The red curve is the trace at $y=1$.

### Elliptic cylinder

In $x^2+z^2/4=1$, the variable $y$ is free again. The vertical trace at $y=0$ is an ellipse with the $(x,z)$ intercepts $(\pm1,0)$ and $(0,\pm2)$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Elliptic cylinder vertical trace.png|**Fig. 34** The $xz$-plane trace has semiaxes $1$ along $x$ and $2$ along $z$.]]

At a fixed height $z$ with $|z|<2$, the trace is $x=\pm\sqrt{1-z^2/4}$, a pair of lines parallel to the $y$-axis. The sketch labels the pairs at $z=0$ and $z=1$. At $z=\pm2$ the two lines become one line, and for $|z|>2$ there is no trace.

![[Kyle Kabasares - Calculus III - Vector Calculus - Elliptic cylinder level traces.png|**Fig. 35** The horizontal traces at $z=1$ are closer to the $y$-axis than those at $z=0$.]]

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3.5, 3.5], [-3, 3]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):cos(u)', 'f(u,v):v', 'f(u,v):2*sin(u)', [0, 6.2832], [-3, 3]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 24, stepsV: 8, fixed: true}},
  {type: curve3d, def: ['f(t):cos(t)', 'f(t):0', 'f(t):2*sin(t)', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[0.4, 0, 2.3], 'trace y = 0'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [2.6, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.95, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.3, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.65, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 2.6]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 2.95], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 36** The elliptic cylinder $x^2+z^2/4=1$ for $-3\le y\le3$. The red curve is the elliptical trace at $y=0$. The same cross section repeats along the $y$-axis.

### Ellipsoid

If the coefficients $A,B,C$ are nonzero and have the same sign as $-J$, the surface is an ellipsoid. An example is

$$
\frac{x^2}{4}+\frac{y^2}{9}+z^2=1.
$$

Each coordinate is bounded: $|x|\le2$, $|y|\le3$, and $|z|\le1$. Set one variable to zero to get the coordinate-plane traces. All three traces are ellipses.

![[Kyle Kabasares - Calculus III - Vector Calculus - Ellipsoid yz trace.png|**Fig. 37** At $x=0$, the ellipse $y^2/9+z^2=1$ has semiaxes $3$ and $1$.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Ellipsoid xz trace.png|**Fig. 38** At $y=0$, the ellipse $x^2/4+z^2=1$ has semiaxes $2$ and $1$.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Ellipsoid xy trace.png|**Fig. 39** At $z=0$, the ellipse $x^2/4+y^2/9=1$ has semiaxes $2$ and $3$.]]

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3.5, 3.5], [-2, 2]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.45, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):2*sin(u)*cos(v)', 'f(u,v):3*sin(u)*sin(v)', 'f(u,v):cos(u)', [0, 3.1416], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 14, stepsV: 24, fixed: true}},
  {type: curve3d, def: ['f(t):2*cos(t)', 'f(t):3*sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):2*cos(t)', 'f(t):0', 'f(t):sin(t)', [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):0', 'f(t):3*cos(t)', 'f(t):sin(t)', [0, 6.2832]], att: {strokeColor: '#e07a1f', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [2.7, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[3.0500000000000003, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.4, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.75, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 1.7]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 2.05], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 40** The ellipsoid $x^2/4+y^2/9+z^2=1$ with its three coordinate traces: $z=0$ (red), $y=0$ (green), and $x=0$ (orange).

### Two-sheet hyperboloid

Now let the coefficients of $x^2$, $y^2$, and $z^2$ have mixed signs, with two negative and one positive:

$$
z^2-x^2-y^2=1.
$$

At $x=0$, the trace is $z^2-y^2=1$. At $y=0$, the trace is $z^2-x^2=1$. Both are hyperbolas that open along $z$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Hyperboloid yz trace.png|**Fig. 41** The trace at $x=0$ has two branches separated along the $z$-axis.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Hyperboloid xz trace.png|**Fig. 42** The trace at $y=0$ has the same form in the $xz$-plane.]]

The horizontal traces satisfy $x^2+y^2=z^2-1$. The right side is negative for $|z|<1$, so there is no real trace between the two sheets. At $z=1$ there is a single point. At $z=2$ and $z=3$ the traces are circles with squared radii $3$ and $8$.

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3, 3], [-3.4, 3.4]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):sinh(u)*cos(v)', 'f(u,v):sinh(u)*sin(v)', 'f(u,v):cosh(u)', [0, 1.8], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 10, stepsV: 24, fixed: true}},
  {type: parametricsurface3d, def: ['f(u,v):sinh(u)*cos(v)', 'f(u,v):sinh(u)*sin(v)', 'f(u,v):-cosh(u)', [0, 1.8], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 10, stepsV: 24, fixed: true}},
  {type: curve3d, def: ['f(t):1.7321*cos(t)', 'f(t):1.7321*sin(t)', 'f(t):2', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):1.7321*cos(t)', 'f(t):1.7321*sin(t)', 'f(t):-2', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[0, 1.9, 2.2], 'z = 2'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [3.0, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[3.35, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.35, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 3.3]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 3.65], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 43** The two-sheet hyperboloid $z^2-x^2-y^2=1$. The sheets begin at $z=\pm1$. The red circles are the traces at $z=\pm2$, with radius $\sqrt3$.

### One-sheet hyperboloid

Change the right side to $-1$:

$$
z^2-x^2-y^2=-1.
$$

The traces in the vertical coordinate planes are hyperbolas again, but now they open along $x$ or $y$. For a fixed $z$, rearrange to $x^2+y^2=1+z^2$. The right side is always positive, so every horizontal trace is a circle and the surface is connected. At $z=0$, the trace is a circle of radius $1$. At $z=\pm1$, the trace is a circle of radius $\sqrt2$.

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3, 3], [-3, 3]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):cosh(u)*cos(v)', 'f(u,v):cosh(u)*sin(v)', 'f(u,v):sinh(u)', [-1.75, 1.75], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 14, stepsV: 24, fixed: true}},
  {type: curve3d, def: ['f(t):cos(t)', 'f(t):sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):1.4142*cos(t)', 'f(t):1.4142*sin(t)', 'f(t):1', [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[0, 1.6, 1.1], 'z = 1'], att: {fontSize: 14, fixed: true, color: '#2a9d8f', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [3.0, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[3.35, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.35, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 3.0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 3.35], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 44** The one-sheet hyperboloid $z^2-x^2-y^2=-1$. The smallest circular section is the red circle of radius $1$ at $z=0$. The green circle at $z=1$ has radius $\sqrt2$.

### Cone

The cone is the boundary case between the two hyperboloids. With zero constant term, $z^2-x^2-y^2=0$, or $z^2=x^2+y^2$. The trace at $x=0$ consists of the lines $z=\pm y$. The trace at $y=0$ consists of the lines $z=\pm x$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cone yz trace.png|**Fig. 45** The lines $z=\pm y$ form the trace in the $yz$-plane.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Cone xz trace.png|**Fig. 46** The lines $z=\pm x$ form the trace in the $xz$-plane.]]

At $z=0$, the trace is the single point $x=y=0$. At $z=1$, it is the unit circle. At $z=2$, it is a circle of radius $2$. In general, the radius is $|z|$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cone horizontal traces.png|**Fig. 47** Horizontal traces are concentric circles in the projected view, with radius $|z|$.]]

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3, 3], [-3.2, 3.2]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):u', [-3, 3], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 12, stepsV: 24, fixed: true}},
  {type: curve3d, def: ['f(t):cos(t)', 'f(t):sin(t)', 'f(t):1', [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):2*cos(t)', 'f(t):2*sin(t)', 'f(t):2', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[0, 2.15, 2.1], 'z = 2'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: text3d, def: [[0, 1.15, 1.0], 'z = 1'], att: {fontSize: 14, fixed: true, color: '#2a9d8f', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [3.0, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[3.35, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.35, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 3.1]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 3.45], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 48** The double cone $z^2=x^2+y^2$. The horizontal traces at $z=1$ (green) and $z=2$ (red) are circles of radius $|z|$. The two parts meet at the origin.

### Elliptic paraboloid

If there is no $z^2$ term but a linear term in $z$, and the coefficients of $x^2$ and $y^2$ are positive, the surface is an elliptic paraboloid. An example is $z=x^2+4y^2$. Its $x$-traces at $x=0,1$ are $z=4y^2$ and $z=1+4y^2$. Its $y$-traces at $y=0,1$ are $z=x^2$ and $z=x^2+4$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Elliptic paraboloid x traces.png|**Fig. 49** Fixing $x$ gives upward-opening parabolas in the $yz$ coordinates.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Elliptic paraboloid y traces.png|**Fig. 50** Fixing $y$ gives upward-opening parabolas in the $xz$ coordinates. The trace at $y=1$ lies above the one at $y=0$.]]

At $z=0$, $x^2+4y^2=0$ gives only the origin. At $z=1$ and $z=2$, the equations $x^2+4y^2=1$ and $x^2+4y^2=2$ give ellipses. There is no trace for $z<0$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Elliptic paraboloid level traces.png|**Fig. 51** The elliptical traces grow as the height increases.]]

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-2.5, 2.5], [-2.5, 2.5], [-0.5, 4.5]]
height: 400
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
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)/2', 'f(u,v):u*u', [0, 2], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 10, stepsV: 24, fixed: true}},
  {type: curve3d, def: ['f(t):cos(t)', 'f(t):sin(t)/2', 'f(t):1', [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):1.4142*cos(t)', 'f(t):0.7071*sin(t)', 'f(t):2', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text3d, def: [[0, 0.8, 2.1], 'z = 2'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: text3d, def: [[0, 0.6, 1.0], 'z = 1'], att: {fontSize: 14, fixed: true, color: '#2a9d8f', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [2.4, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.75, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 2.4, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 2.75, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 4.4]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 4.75], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 52** The elliptic paraboloid $z=x^2+4y^2$ for $0\le z\le4$. The level traces at $z=1$ (green) and $z=2$ (red) are ellipses with semiaxes $\sqrt z$ along $x$ and $\sqrt z/2$ along $y$.

### Hyperbolic paraboloid

If the coefficients of $x^2$ and $y^2$ have opposite signs, the surface is a saddle. For $z=x^2-4y^2$, set $x=0$ or $x=1$ to get $z=-4y^2$ or $z=1-4y^2$. These parabolas open downward. At $y=0$ and $y=1$, the equations are $z=x^2$ and $z=x^2-4$. These parabolas open upward.

![[Kyle Kabasares - Calculus III - Vector Calculus - Saddle x traces.png|**Fig. 53** The traces at fixed $x$ open downward.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Saddle y traces.png|**Fig. 54** The traces at fixed $y$ open upward.]]

At $z=0$, $x^2=4y^2$ gives the two lines $x=\pm2y$. At $z=1$, $x^2-4y^2=1$ is a hyperbola that opens along $x$. At $z=-1$, the hyperbola opens along $y$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Saddle level traces.png|**Fig. 55** Horizontal traces include two lines through the origin at height zero and hyperbolas at positive heights.]]

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-2.5, 2.5], [-2.5, 2.5], [-2.5, 2.5]]
height: 400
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
  az: {slider: {start: 0.9, visible: false}}
  el: {slider: {start: 0.35, visible: false}}
elements: [
  {type: functiongraph3d, def: ['x*x-4*y*y', [-1.5, 1.5], [-0.75, 0.75]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 16, stepsV: 10, fixed: true}},
  {type: curve3d, def: ['f(t):2*t', 'f(t):t', 'f(t):0', [-0.75, 0.75]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):-2*t', 'f(t):t', 'f(t):0', [-0.75, 0.75]], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):t', 'f(t):0', 'f(t):t*t', [-1.5, 1.5]], att: {strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):0', 'f(t):t', 'f(t):-4*t*t', [-0.75, 0.75]], att: {strokeColor: '#e07a1f', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [2.4, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.75, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 2.4, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 2.75, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 2.4]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 2.75], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 56** The hyperbolic paraboloid $z=x^2-4y^2$ for $|x|\le1.5$ and $|y|\le0.75$. The trace $y=0$ (green) opens upward, the trace $x=0$ (orange) opens downward, and the level trace $z=0$ is the pair of lines $x=\pm2y$ (red).

### Summary of the axis-aligned quadrics

| Example equation | Horizontal traces | Vertical traces | Surface |
| --- | --- | --- | --- |
| $z=x^2$ | Pairs of lines | Parabolas (fixed $y$) | Parabolic cylinder |
| $x^2+z^2/4=1$ | Pairs of lines | Ellipses (fixed $y$) | Elliptic cylinder |
| $x^2/4+y^2/9+z^2=1$ | Ellipses | Ellipses | Ellipsoid |
| $z^2-x^2-y^2=1$ | Circles for $\lvert z\rvert\ge1$ | Hyperbolas opening along $z$ | Two-sheet hyperboloid |
| $z^2-x^2-y^2=-1$ | Circles for all $z$ | Hyperbolas opening along $x$ or $y$ | One-sheet hyperboloid |
| $z^2=x^2+y^2$ | Circles of radius $\lvert z\rvert$ | Pairs of lines | Cone |
| $z=x^2+4y^2$ | Ellipses for $z>0$ | Upward parabolas | Elliptic paraboloid |
| $z=x^2-4y^2$ | Hyperbolas, lines at $z=0$ | Upward and downward parabolas | Hyperbolic paraboloid |

## Vector-valued functions and space curves

### Vector-valued functions

A vector-valued function maps a scalar parameter to a vector:

$$
t\longmapsto \mathbf r(t)=\langle x(t),y(t),z(t)\rangle.
$$

The input is in $\mathbb R$ and the output is in $\mathbb R^3$. Think of the tip of $\mathbf r(t)$ as a point that moves through space as $t$ increases. Its path is a space curve. In a physical trajectory, the parameter can be the time $\mechanical{t}$. Examples of time-dependent vectors are the position $\mechanical{\mathbf r}(\mechanical{t})$, the velocity $\mechanical{\mathbf v}(\mechanical{t})$, and the force $\mechanical{\mathbf F}(\mechanical{t})$.

For a line, $\mathbf r(t)=\langle2,3,0\rangle+t\langle1,-2,1\rangle$ gives $x(t)=2+t$, $y(t)=3-2t$, and $z(t)=t$. The line starts at $(2,3,0)$ for $t=0$ and moves in the direction $\langle1,-2,1\rangle$.

### Parametric examples

To find the shape of a parametric curve, eliminate the parameter.

**1.** With $x(t)=t$ and $y(t)=t^2$, eliminating $t$ gives $y=x^2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Parametric parabola.png|**Fig. 57** The curve with coordinates $x=t$ and $y=t^2$ is a parabola.]]

**2.** With $x(t)=\cos t$ and $y(t)=3\sin t$, use $\cos^2t+\sin^2t=1$ to get $x^2+(y/3)^2=1$. The sketch marks $t$ as an angle. It is the angle in the scaled coordinates $(x,y/3)$. The polar angle of the point $(x,y)$ is generally different.

![[Kyle Kabasares - Calculus III - Vector Calculus - Parametric ellipse.png|**Fig. 58** The ellipse has semiaxes $1$ and $3$.]]

**3.** With $x(t)=\cos t$, $y(t)=t$, and $z(t)=\sin t$, the curve lies on the cylinder $x^2+z^2=1$. At $t=0$ it passes through $(1,0,0)$. As $t$ increases, the point circles the $y$-axis while it moves along it.

![[Kyle Kabasares - Calculus III - Vector Calculus - Helix around the y axis.png|**Fig. 59** The unit-radius helix starts at $(1,0,0)$.]]

### More examples of space curves

For $\mathbf r(t)=\langle t,t^2,t^3\rangle$, the points at $t=-1,0,1,2$ are $(-1,1,-1)$, $(0,0,0)$, $(1,1,1)$, and $(2,4,8)$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cubic space curve.png|**Fig. 60** Arrows indicate increasing parameter on the curve $\langle t,t^2,t^3\rangle$.]]

### Space curves as intersections of surfaces

A space curve can come from the intersection of two surfaces. Parametrize the simpler surface first, then use the other equation to get the remaining coordinate.

The cylinder $y^2+z^2=16$ and the plane $x+y=1$ give

$$
y(t)=4\cos t,\qquad z(t)=4\sin t,\qquad x(t)=1-4\cos t.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Plane cutting a cylinder.png|**Fig. 61** The cylinder and the plane meet along a curve. Parametrize the circular coordinates first, then recover $x$ from the plane.]]

For the cone $z^2=x^2+y^2$ and the plane $z=(x-6)/3$, substitute for $z$ and complete the square:

$$
\frac{(x-6)^2}{9}=x^2+y^2
\quad\Longrightarrow\quad
\frac89\left(x+\frac34\right)^2+y^2=\frac92.
$$

This is the projection of the curve onto the $xy$-plane. It is an ellipse with the $x$ semiaxis $\sqrt{(9/2)/(8/9)}=9/4$ and the $y$ semiaxis $3/\sqrt2$. Parametrize the ellipse, then get $z$ from the plane:

$$
x(t)=-\frac34+\frac94\cos t,\qquad
y(t)=\frac3{\sqrt2}\sin t,\qquad
z(t)=-\frac94+\frac34\cos t.
$$

**Check.** At $t=0$, the point $(3/2,0,-3/2)$ satisfies $z^2=x^2+y^2$ and $z=(x-6)/3$. At $t=\pi$, the point $(-3,0,-3)$ also satisfies both equations. Because $z<0$ for all $t$, the curve is on the lower sheet of the cone.

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3.5, 3.5], [-3.5, 3.5], [-3.6, 2.4]]
height: 400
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
  az: {slider: {start: 1.1, visible: false}}
  el: {slider: {start: 0.55, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):u', [-3.5, 2], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 12, stepsV: 24, fixed: true}},
  {type: functiongraph3d, def: ['(x-6)/3', [-3.5, 2], [-2.6, 2.6]], att: {strokeColor: '#8a8f96', strokeWidth: 0.8, stepsU: 8, stepsV: 8, fixed: true}},
  {type: curve3d, def: ['f(t):-0.75+2.25*cos(t)', 'f(t):2.1213*sin(t)', 'f(t):-2.25+0.75*cos(t)', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3.5, fixed: true}},
  {type: text3d, def: [[1.8, 0.4, -1.3], '(3/2, 0, −3/2)'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [2.4, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.75, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 3.2, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 3.5500000000000003, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 2.2]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[0, 0, 2.5500000000000003], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 62** The double cone $z^2=x^2+y^2$ cut by the plane $z=(x-6)/3$ (gray). The intersection (red) is an ellipse on the lower sheet, from $(-3,0,-3)$ to $(3/2,0,-3/2)$.

## Calculus of vector-valued functions

### Limits, derivatives, and integrals

Limits, derivatives, and integrals are taken component by component:

$$
\begin{aligned}
\lim_{t\to t_0}\mathbf r(t)
&=\left\langle\lim_{t\to t_0}x(t),\lim_{t\to t_0}y(t),\lim_{t\to t_0}z(t)\right\rangle,\\
\mathbf r'(t)&=\langle x'(t),y'(t),z'(t)\rangle,\\
\int\mathbf r(t)\,dt
&=\left\langle\int x(t)\,dt,\int y(t)\,dt,\int z(t)\,dt\right\rangle.
\end{aligned}
$$

For a physical trajectory, the derivative of position is velocity. For differentiable vector functions $\mathbf u,\mathbf v$, a differentiable scalar function $f$, and a constant $c$,

$$
\begin{aligned}
(\mathbf u\pm\mathbf v)'&=\mathbf u'\pm\mathbf v',\\
(c\mathbf u)'&=c\mathbf u',\\
(\mathbf u\circ f)'(t)&=\mathbf u'(f(t))f'(t),\\
(f\mathbf u)'&=f\mathbf u'+f'\mathbf u,\\
(\mathbf u\times\mathbf v)'&=\mathbf u'\times\mathbf v+\mathbf u\times\mathbf v',\\
(\mathbf u\cdot\mathbf v)'&=\mathbf u'\cdot\mathbf v+\mathbf u\cdot\mathbf v'.
\end{aligned}
$$

These rules are the ordinary product and chain rules applied to each component. The cross-product derivative is a vector, and the dot-product derivative is a scalar. In the cross-product rule, keep the order of the factors, because $\mathbf u\times\mathbf v=-\mathbf v\times\mathbf u$.

### Circular satellite orbit

Let $\mechanical{\mathbf r}(\mechanical{t})$ be the position of a satellite relative to the center of the Earth, and let $\mechanical{R}$ be the constant orbital radius. Then $\mechanical{\mathbf r}\cdot\mechanical{\mathbf r}=\mechanical{R}^2$. Differentiation gives

$$
\frac{d}{d\mechanical{t}}
\left(\mechanical{\mathbf r}\cdot\mechanical{\mathbf r}\right)
=\mechanical{\mathbf r}'\cdot\mechanical{\mathbf r}
+\mechanical{\mathbf r}\cdot\mechanical{\mathbf r}'
=2\mechanical{\mathbf r}\cdot\mechanical{\mathbf v}=0.
$$

Thus the position and the velocity are perpendicular. The same argument applies to any vector of constant length. In uniform circular motion the speed is constant, so $\mechanical{\mathbf v}\cdot\mechanical{\mathbf v}$ is constant and $\mechanical{\mathbf v}\perp\mechanical{\mathbf a}$ as well.

![[Kyle Kabasares - Calculus III - Vector Calculus - Circular satellite orbit.png|**Fig. 63** The radius points toward the satellite and the velocity is tangent to the circular orbit.]]

### Constant-acceleration kinematics

For constant acceleration in one dimension, $d\mechanical{v}/d\mechanical{t}=\mechanical{a}$. Integrate from time $0$ to $\mechanical{t}$ and from the initial velocity $\mechanical{v}_0$ to $\mechanical{v}$ to get $\mechanical{v}-\mechanical{v}_0=\mechanical{a}\mechanical{t}$, or

$$
\mechanical{v}=\mechanical{v}_0+\mechanical{a}\mechanical{t}.
$$

### Velocity, speed, and acceleration

Velocity is the instantaneous rate of change of position:

$$
\mechanical{\mathbf v}(\mechanical{t})
=\frac{d\mechanical{\mathbf r}}{d\mechanical{t}}
=\lim_{h\to0}
\frac{\mechanical{\mathbf r}(\mechanical{t}+h)-\mechanical{\mathbf r}(\mechanical{t})}{h}.
$$

The magnitude $\|\mechanical{\mathbf v}\|$ is the speed. At a point of nonzero velocity, the unit tangent is $\mathbf T=\mechanical{\mathbf r}'/\|\mechanical{\mathbf r}'\|$. It has length one and points in the direction of motion.

Acceleration is $\mechanical{\mathbf a}=\mechanical{\mathbf r}''=d\mechanical{\mathbf v}/d\mechanical{t}$. Integration recovers the position and velocity from their starting values:

$$
\mechanical{\mathbf r}(\mechanical{t})-\mechanical{\mathbf r}(0)
=\int_0^{\mechanical{t}}\mechanical{\mathbf v}(\tau)\,d\tau,\qquad
\mechanical{\mathbf v}(\mechanical{t})-\mechanical{\mathbf v}(0)
=\int_0^{\mechanical{t}}\mechanical{\mathbf a}(\tau)\,d\tau.
$$

Without the starting values, these formulas are correct only when the corresponding starting vector is zero.

### Velocity and acceleration on a helix

For $\mathbf r(t)=\langle\cos t,t,\sin t\rangle$ in numerical coordinates,

$$
\mathbf v(t)=\mathbf r'(t)=\langle-\sin t,1,\cos t\rangle,\qquad
\mathbf a(t)=\mathbf r''(t)=\langle-\cos t,0,-\sin t\rangle.
$$

At $t=0$, the position is $\langle1,0,0\rangle$, the tangent velocity is $\langle0,1,1\rangle$, and the acceleration $\langle-1,0,0\rangle$ points radially inward. The speed is $\sqrt{\sin^2t+1+\cos^2t}=\sqrt2$ for all $t$. The acceleration has no $y$ component, because the motion along the axis is uniform.

![[Kyle Kabasares - Calculus III - Vector Calculus - Helix tangent and acceleration.png|**Fig. 64** At the starting point of the helix, the velocity is tangent and the acceleration points inward toward the axis.]]

### Arc length

Arc length is the distance along a curve. An ant that moves along a string travels approximately $\Delta s=\|\mathbf r'(t)\|\Delta t$ in a short parameter interval $\Delta t$: speed multiplied by time.

![[Kyle Kabasares - Calculus III - Vector Calculus - Arc length along a string.png|**Fig. 65** The distance traveled by the ant follows the curve of the string.]]

Add these distances over a partition of $[0,t]$ and take a limit:

$$
s(t)=\lim_{n\to\infty}\sum_{i=1}^n\|\mathbf r'(t_i^*)\|\Delta t_i
=\int_0^t\|\mathbf r'(\tau)\|\,d\tau
=\int_0^t\sqrt{x'(\tau)^2+y'(\tau)^2+z'(\tau)^2}\,d\tau.
$$

For example, the helix above has the constant speed $\sqrt2$, so $s(t)=\sqrt2\,t$.

By the fundamental theorem of calculus, if $f(t)=\int_0^t g(x)\,dx$ and $g$ is continuous, then $f'(t)=g(t)$. Therefore $ds/dt=\|\mathbf r'(t)\|$.

You can use $s$ instead of $t$ as the curve parameter. In this parameterization, $\mathbf r(1)$ is the position after one unit of distance along the curve. By the chain rule, where $\mathbf r'(t)\ne\mathbf0$,

$$
\frac{d\mathbf r}{ds}
=\frac{d\mathbf r}{dt}\frac{dt}{ds}
=\frac{\mathbf r'(t)}{\|\mathbf r'(t)\|}
=\mathbf T(t).
$$

The rate $d\mathbf T/ds$ measures how fast the direction of the curve changes per unit length. The scalar curvature is its magnitude, $\kappa=\|d\mathbf T/ds\|$. A straight line has $\kappa=0$. Moving frames and curvature are developed further in [[Space curves and moving frames]].

## Cylindrical and spherical coordinates

### Cylindrical coordinates

In the plane, polar coordinates $(r,\theta)$ give $x=r\cos\theta$ and $y=r\sin\theta$. When $x\ne0$, $\tan\theta=y/x$, with the quadrant chosen from the signs of $x$ and $y$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Polar coordinates.png|**Fig. 66** The radius $r$ and azimuth $\theta$ locate a point in the plane.]]

Add the unchanged vertical coordinate $z$ to get cylindrical coordinates $(r,\theta,z)$ with $r\ge0$ and $0\le\theta\le2\pi$. The angles $0$ and $2\pi$ give the same direction. Cylindrical coordinates are useful for surfaces with an axis of symmetry along $z$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cylindrical coordinates.png|**Fig. 67** At fixed $r$ and $z$, varying $\theta$ traces a horizontal circle.]]

| Equation | Surface |
| --- | --- |
| $r=2$ | Circular cylinder extending along the full $z$-axis. |
| $\theta=\pi/4$ | Vertical half-plane with arbitrary $z$ and $r\ge0$. |
| $z=r$ | Upper half of a cone. |
| $z=r^2=x^2+y^2$ | Circular paraboloid. |

![[Kyle Kabasares - Calculus III - Vector Calculus - Fixed cylindrical radius.png|**Fig. 68** Fixing $r=2$ gives a cylinder of radius $2$.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Fixed azimuth half plane.png|**Fig. 69** Fixing the azimuth and taking $r\ge0$ gives one side of a vertical plane through the axis.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Cone from cylindrical coordinates.png|**Fig. 70** For $z=r$, the horizontal trace has radius equal to its nonnegative height.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Paraboloid from cylindrical coordinates.png|**Fig. 71** For $z=r^2$, the height grows quadratically with the cylindrical radius.]]

### Spherical coordinates

Use $(\rho,\theta,\phi)$, where $\rho=\sqrt{x^2+y^2+z^2}$ is the distance from the origin, $\theta$ is the same azimuth, and $\phi$ is the angle from the positive $z$-axis. The ranges are $\rho\ge0$, $0\le\theta\le2\pi$, and $0\le\phi\le\pi$. The right triangle in Fig. 73 gives $z=\rho\cos\phi$ and $r=\rho\sin\phi$. Therefore

$$
x=\rho\sin\phi\cos\theta,\qquad
y=\rho\sin\phi\sin\theta,\qquad
z=\rho\cos\phi.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Spherical coordinates.png|**Fig. 72** The radius $\rho$ makes angle $\phi$ with the positive $z$-axis. Its projection into the horizontal plane has radius $r$ and azimuth $\theta$.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Spherical coordinate triangle.png|**Fig. 73** The vertical and horizontal components of $\rho$ are $z$ and $r$.]]

### Surfaces in spherical coordinates

The equation $\rho=2$ is a sphere of radius $2$ centered at the origin. With $\phi=\pi/4$, all azimuths $0\le\theta\le2\pi$ and all $\rho\ge0$ give the upper cone $z=r$. Compare with the table above: the same cone is $z=r$ in cylindrical coordinates.

![[Kyle Kabasares - Calculus III - Vector Calculus - Fixed spherical radius.png|**Fig. 74** Fixing $\rho=2$ gives a sphere.]]

![[Kyle Kabasares - Calculus III - Vector Calculus - Fixed spherical inclination.png|**Fig. 75** Fixing $\phi=\pi/4$ gives a cone with its axis along positive $z$.]]

## Cycloid of a rolling circle

A circle of radius $\mechanical{R}$ rolls to the left without slipping, with constant angular speed $\mechanical{\omega}>0$. A marked point $P$ starts at $(\mechanical{R},\mechanical{R})$ on the right side of the circle. After a rotation through $\mechanical{\theta}=\mechanical{\omega}\mechanical{t}$, the center has moved the distance $\mechanical{d}=\mechanical{R}\mechanical{\theta}$ to the left. This is the condition for rolling without slipping: the arc that touched the ground has the same length as the distance rolled.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cycloid rolling circle.png|**Fig. 76** The center stays at height $\mechanical{R}$ as the circle rolls left. The point $P$ rotates around the moving center.]]

The position of $P$ is the position of the center plus a rotating radius vector. The position and velocity components are

$$
\begin{aligned}
\mechanical{x}(\mechanical{t})&=-\mechanical{R}\mechanical{\omega}\mechanical{t}+\mechanical{R}\cos(\mechanical{\omega}\mechanical{t}),\\
\mechanical{y}(\mechanical{t})&=\mechanical{R}+\mechanical{R}\sin(\mechanical{\omega}\mechanical{t}),\\
\mechanical{x}'(\mechanical{t})&=-\mechanical{R}\mechanical{\omega}\bigl(1+\sin(\mechanical{\omega}\mechanical{t})\bigr),\\
\mechanical{y}'(\mechanical{t})&=\mechanical{R}\mechanical{\omega}\cos(\mechanical{\omega}\mechanical{t}).
\end{aligned}
$$

With $\sin^2\mechanical{\theta}+\cos^2\mechanical{\theta}=1$, the speed is

$$
\|\mechanical{\mathbf r}'\|
=\mechanical{R}\mechanical{\omega}\sqrt{2(1+\sin\mechanical{\theta})}.
$$

At the top, $\mechanical{\theta}=\pi/2$ gives $2\mechanical{R}\mechanical{\omega}$: the velocity of the center plus the same velocity from the rotation. At the bottom, $\mechanical{\theta}=-\pi/2$ modulo $2\pi$ gives zero speed: at the contact point, the forward motion of the center and the backward motion from the rotation cancel. This is why a rolling wheel does not slip.

```manim
const { Circle, Dot, Arrow, Line, Text, ValueTracker, Create, FadeIn, linear } = manim;

// Circle of radius R = 1 rolls to the left with omega = 1; theta = omega t.
const R = 1, G = -1.6, X0 = 3.9, k = 0.75;          // ground height, start of centre, arrow scale
const C = (th) => [X0 - R * th, G + R, 0];            // centre moves left by R*theta
const P = (th) => [X0 - R * th + R * Math.cos(th), G + R + R * Math.sin(th), 0];
const V = (th) => [-R * (1 + Math.sin(th)), R * Math.cos(th), 0];   // velocity for omega = 1

const ground = new Line({ start: [-6.5, G, 0], end: [6.5, G, 0], color: '#9ca3af', strokeWidth: 2 });
const legend = [
  new Text({ text: 'velocity of P:  |v| = Rω √(2(1 + sin θ))', fontSize: 24, color: '#f59e0b' }),
  new Text({ text: 'contact point: |v| = 0     top: |v| = 2Rω', fontSize: 24, color: '#ffffff' }),
];
legend.forEach((t, i) => t.moveTo([0, 3.2 - 0.6 * i, 0]));

const tr = new ValueTracker(0);
const wheel = new Circle({ radius: R, color: '#60a5fa', strokeWidth: 3 }).moveTo(C(0));
const centre = new Dot({ point: C(0), color: '#60a5fa', radius: 0.06 });
const dot = new Dot({ point: P(0), color: '#f472b6', radius: 0.09 });
const label = new Text({ text: 'P', fontSize: 26, color: '#f472b6' }).moveTo([P(0)[0] + 0.3, P(0)[1] + 0.3, 0]);

let parts = [];
let trail = [];
let last = P(0);
const draw = () => {
  const th = tr.getValue(), p = P(th), c = C(th), v = V(th);
  if (parts.length) scene.remove(...parts);
  parts = [new Line({ start: c, end: p, color: '#60a5fa', strokeWidth: 2 })];
  const speed = Math.hypot(v[0], v[1]);
  if (speed > 0.03) {
    parts.push(new Arrow({ start: p, end: [p[0] + k * v[0], p[1] + k * v[1], 0], color: '#f59e0b', buff: 0, strokeWidth: 5 }));
  }
  scene.add(...parts);
  if (Math.hypot(p[0] - last[0], p[1] - last[1]) > 0.06) {
    const seg = new Line({ start: last, end: p, color: '#f472b6', strokeWidth: 2 });
    trail.push(seg);
    scene.add(seg);
    last = p;
  }
};
dot.addUpdater((m) => {
  const th = tr.getValue();
  m.moveTo(P(th));
  wheel.moveTo(C(th));
  centre.moveTo(C(th));
  label.moveTo([P(th)[0] + 0.3, P(th)[1] + 0.3, 0]);
  draw();
});

await scene.play(new Create(ground, { duration: 0.8 }), new Create(wheel, { duration: 0.8 }));
draw();
await scene.play(new FadeIn(centre), new FadeIn(dot), new FadeIn(label), ...legend.map((t) => new FadeIn(t)));
// Roll until P touches the ground (theta = 3*pi/2): the velocity vanishes.
await scene.play(tr.animateTo(1.5 * Math.PI, { duration: 5, rateFunc: linear }));
await scene.wait(1.5);
// Roll on until P is at the top (theta = 5*pi/2): the speed is 2*R*omega.
await scene.play(tr.animateTo(2.5 * Math.PI, { duration: 3.5, rateFunc: linear }));
dot.clearUpdaters();
await scene.wait(1.5);
```

**Fig. 77** A circle rolls to the left and the marked point $P$ draws a cycloid. The orange arrow is the velocity of $P$. It is zero when $P$ touches the ground and has its largest length $2\mechanical{R}\mechanical{\omega}$ when $P$ is at the top.

Since $(\sin(\mechanical{\theta}/2)+\cos(\mechanical{\theta}/2))^2=1+\sin\mechanical{\theta}$, the square root gives an absolute value. On the initial interval $0\le\mechanical{\theta}\le3\pi/2$, the expression inside the absolute value is nonnegative. Integrate the speed on this interval to get the arc length:

$$
\mechanical{s}(\mechanical{t})
=2\sqrt2\,\mechanical{R}\left[1+\sin\left(\frac{\mechanical{\omega}\mechanical{t}}{2}\right)
-\cos\left(\frac{\mechanical{\omega}\mechanical{t}}{2}\right)\right].
$$

At $\mechanical{\theta}=3\pi/2$, when $P$ first touches the ground, this gives $\mechanical{s}=(4+2\sqrt2)\mechanical{R}\approx6.83\,\mechanical{R}$. A full arch, from one ground contact to the next, has the length $8\mechanical{R}$.

Differentiate the velocity to get the acceleration:

$$
\mechanical{\mathbf a}(\mechanical{t})
=\left\langle
-\mechanical{\omega}^2\mechanical{R}\cos(\mechanical{\omega}\mechanical{t}),
-\mechanical{\omega}^2\mechanical{R}\sin(\mechanical{\omega}\mechanical{t})
\right\rangle.
$$

The center moves with constant velocity, so only the rotation contributes. The acceleration has the constant magnitude $\mechanical{R}\mechanical{\omega}^2$ and always points from $P$ to the center, even at the contact point where the velocity is zero. More rolling curves are in [[Cycloids and trochoids]].

## Source

Kyle Kabasares, *Calculus III - Vector Calculus (Math 23, UC Merced 2014)*.

> [!note]
> Corrections to the handwritten source: In the one-sheet hyperboloid, a few intermediate equalities lose the minus sign on the right side; the original equation and the trace radii use $-1$. In the hyperbolic paraboloid, the $x=0$ line omits the minus sign; the equation and the downward-opening sketch give $z=-4y^2$. In the cone–plane intersection, the $x$ coefficient is multiplied by $\sqrt{8/9}$, but the ellipse equation requires division by that factor. The integral formulas for position and velocity omit the starting values. The curvature formula omits the magnitude bars. In the cycloid, the value of the speed at the top keeps an extra factor $\sqrt2$. The surface sketches of Figs. 33, 36, 40, 43, 44, 48, 52, 56, and 62 are replaced by computed plots.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{t}$ | $\unit{s}$ | Time | Parameter of a physical trajectory. |
| $\mechanical{\mathbf r}$ | $\unit{m}$ | Position | Vector from the coordinate origin to the moving point. |
| $\mechanical{\mathbf v}$ | $\unit{m\,s^{-1}}$ | Velocity | Time derivative of the position vector. |
| $\mechanical{\mathbf F}$ | $\unit{N}$ | Force | Vector describing a mechanical interaction. |
| $\mechanical{R}$ | $\unit{m}$ | Radius | Distance from Earth’s center to the satellite, or radius of the rolling circle. |
| $\mechanical{\mathbf a}$, $\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Acceleration | Time derivative of velocity, or its signed one-dimensional value. |
| $\mechanical{v}$, $\mechanical{v}_0$ | $\unit{m\,s^{-1}}$ | One-dimensional velocity | Signed velocity and its value at the initial time. |
| $\mechanical{x}$, $\mechanical{y}$ | $\unit{m}$ | Position components | Horizontal and vertical coordinates of the marked point. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular speed | Constant rate at which the circle rotates. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Rotation angle | Angle swept by the rolling circle. |
| $\mechanical{d}$ | $\unit{m}$ | Distance traveled by the center | Arc swept at the circumference, equal to the distance rolled. |
| $\mechanical{s}$ | $\unit{m}$ | Arc length | Distance traveled by the marked point along its trajectory. |

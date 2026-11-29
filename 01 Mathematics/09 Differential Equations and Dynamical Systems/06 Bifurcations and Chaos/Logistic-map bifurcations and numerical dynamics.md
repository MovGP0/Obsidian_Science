---
title: "Logistic-map bifurcations and numerical dynamics"
---

> [!TLDR]
> The logistic map $x_{n+1}=\beta x_n(1-x_n)$ has a stable fixed point for $1<\beta<3$, then a cascade of period doublings that accumulates at $\beta\approx3.5699$, after which chaos appears. Cobweb plots, bifurcation diagrams, and sampled separations of nearby orbits make this behavior visible.

## Worked lecture material

The logistic map is a simple population model with discrete generations. The value $x_n\in[0,1]$ is the population in generation $n$ as a fraction of the maximum. The factor $\beta x_n$ describes growth, and the factor $1-x_n$ describes crowding. The questions are: where does the population settle, and how does the answer change with $\beta$?

##### Fixed points and their stability

A fixed point is a value that the map does not change. Solve $x^*=f(x^*)$ for $f(x)=\beta x(1-x)$. Rearranging gives

$$
x^*-\beta x^*(1-x^*)=0
\quad\Longleftrightarrow\quad
\beta(x^*)^2+(1-\beta)x^*=0.
$$

For $\beta\ne0$, the fixed points are $0$ and $1-1/\beta=(\beta-1)/\beta$.

**Why the derivative decides stability.** Start near a fixed point, at $x_n=x^*+e_n$ with a small error $e_n$. A first-order Taylor expansion gives

$$
e_{n+1}=f(x^*+e_n)-x^*\approx f'(x^*)\,e_n.
$$

Each step multiplies the error by about $f'(x^*)$. The error shrinks if $|f'(x^*)|<1$ and grows if $|f'(x^*)|>1$. If $f'(x^*)$ is negative, the error also changes sign at each step, so the iterates jump from one side of $x^*$ to the other.

If $|f'(x^*)|<1$, iteration therefore converges to $x^*$ from a sufficiently close starting point. The notes write a geometric error bound with the base $|f'(x^*)|$. A rigorous local contraction bound follows by choosing any $q$ with $|f'(x^*)|<q<1$ and keeping the iterates in a neighborhood where $|f'|\le q$.

$$
|x_n-x^*|\le q^n|x_0-x^*|.
$$

For the logistic map,

$$
f'(x)=\beta(1-2x),\qquad
f'(0)=\beta,\qquad
f'\left(\frac{\beta-1}{\beta}\right)=2-\beta.
$$

For $0<\beta<1$, the origin attracts nearby iterates. For $1<\beta<3$, the positive fixed point attracts nearby iterates and the origin is repelling. At $\beta=3$ the derivative $2-\beta$ reaches $-1$, and the positive fixed point loses its stability.

##### Logistic map

The lecture focuses on how to visualize the results of iterating the logistic map and how to explain them.

Write $x_{n+1}=f(x_n)=\beta x_n(1-x_n)$. The fixed points are $x_1^*=0$ and $x_2^*=(\beta-1)/\beta$, with derivatives $f'(x_1^*)=\beta$ and $f'(x_2^*)=2-\beta$.

**How to read a cobweb plot.** Draw the parabola $y=f(x)$ and the diagonal $y=x$. Start at $x_0$ on the horizontal axis. Go vertically to the parabola: the height is $x_1=f(x_0)$. Go horizontally to the diagonal: this moves the value $x_1$ back to the horizontal axis. Repeat. Fixed points are the intersections of the parabola and the diagonal. A staircase pattern shows monotone convergence ($0<f'(x^*)<1$). A spiral pattern shows alternating convergence ($-1<f'(x^*)<0$).

##### Example with $0<\beta<1$

Take $\beta=0.5$. At $x=1/2$ the map has value $\beta/4=1/8$. The sketch starts at $x_0$, reads $x_1=f(x_0)$ from the parabola, and uses the diagonal to feed $x_1$ back into the map.

![[Kyle Kabasares - Mathematical Modeling - Logistic map cobweb at beta one half.png|**Fig. 76** The graph of $f(x)=0.5x(1-x)$ and the diagonal $y=x$ show successive iterates moving toward the origin.]]

For this parameter value any $0\le x_0\le1$ gives $x_n\to0$: the parabola lies below the diagonal, so each step decreases $x_n$. The population dies out. The page ends by introducing the range $1\le\beta\le2$ and the example $\beta=2$.

##### Example with $\beta=2$

Every initial point strictly between 0 and 1 gives $x_n\to1/2$. The endpoints themselves map to zero. Here $f'(1/2)=2-2=0$, so the error shrinks faster than geometrically. Such a fixed point is called superstable.

![[Kyle Kabasares - Mathematical Modeling - Logistic map cobweb at beta two.png|**Fig. 77** The cobweb construction shows iterates from two starting values moving toward $1/2$.]]

##### Example with $\beta=3.2$

Now $f'(x_2^*)=2-3.2=-1.2$, so the fixed point $x_2^*=0.6875$ repels. The cobweb suggests a loop that repeats every two steps.

![[Kyle Kabasares - Mathematical Modeling - Logistic map cobweb at beta three point two.png|**Fig. 78** The sketch follows two successive iterates near a repeating orbit.]]

With $f(x)=\beta x(1-x)$, the condition for returning after two iterations is

$$
x_n=x_{n+2}
=\beta x_{n+1}(1-x_{n+1})
=\beta\bigl[\beta x_n(1-x_n)\bigr]
\bigl[1-\beta x_n(1-x_n)\bigr].
$$

This equation finds fixed points of $f\circ f$. Two distinct values $y_1,y_2$ form a two-cycle if $y_2=f(y_1)$ and $y_1=f(y_2)$. The notes describe other starting points approaching the pair as $n\to\infty$, with the even and odd subsequences approaching different members of the cycle.

**The explicit two-cycle.** The equation $f(f(x))=x$ has degree four. Its roots include the two fixed points $0$ and $(\beta-1)/\beta$, so divide them out. The remaining quadratic is $\beta^2x^2-\beta(\beta+1)x+(\beta+1)=0$, with roots

$$
x_\pm=\frac{\beta+1\pm\sqrt{(\beta-3)(\beta+1)}}{2\beta}.
$$

The roots are real and distinct only for $\beta>3$, so the two-cycle is born exactly where the fixed point loses stability. For $\beta=3.2$,

$$
x_-\approx0.5130,\qquad x_+\approx0.7995.
$$

Check: $3.2\cdot0.5130\cdot0.4870\approx0.7995$ and $3.2\cdot0.7995\cdot0.2005\approx0.5130$.

**Stability of the two-cycle.** Apply the fixed-point test to $f\circ f$. By the chain rule, $(f\circ f)'(x_\pm)=f'(x_+)f'(x_-)$. With $x_++x_-=(\beta+1)/\beta$ and $x_+x_-=(\beta+1)/\beta^2$, this multiplier is

$$
\mu=\beta^2(1-2x_+)(1-2x_-)=-\beta^2+2\beta+4.
$$

For $\beta=3.2$, $\mu=-10.24+6.4+4=0.16$, so the two-cycle attracts. The condition $|\mu|<1$ holds for $3<\beta<1+\sqrt6\approx3.449$. At $\beta=1+\sqrt6$ the multiplier reaches $-1$ and the next period doubling occurs. [[Routes to chaos]] derives these thresholds in the general period-doubling setting.

The panels below repeat the hand-drawn cobwebs with exact iterates, all from $x_0=0.1$.

```graph
bounds: [-0.35, 2.55, 2.45, -0.2]
height: 640
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: polygon, def: [[0, 1.45], [1, 1.45], [1, 2.45], [0, 2.45]], att: {fillColor: '#ffffff', fillOpacity: 0, borders: {strokeColor: '#888888', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[0, 1.45], [1, 2.45]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:1.45+0.5*(x-0)*(1-(x-0)), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[0.1, 0.1, 0.045, 0.045, 0.021, 0.021, 0.011, 0.011, 0.005, 0.005, 0.003, 0.003, 0.001], [1.45, 1.495, 1.495, 1.471, 1.471, 1.461, 1.461, 1.455, 1.455, 1.453, 1.453, 1.451, 1.451]], att: {strokeColor: '#d1495b', strokeWidth: 1.6, fixed: true}},
  {type: text, def: [0.04, 2.37, 'β = 0.5'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1, 1.39, 'xₙ'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.03, 2.45, 'xₙ₊₁'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [-0.03, 1.45, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: polygon, def: [[1.35, 1.45], [2.35, 1.45], [2.35, 2.45], [1.35, 2.45]], att: {fillColor: '#ffffff', fillOpacity: 0, borders: {strokeColor: '#888888', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[1.35, 1.45], [2.35, 2.45]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:1.45+2*(x-1.35)*(1-(x-1.35)), 1.35, 2.35], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[1.45, 1.45, 1.53, 1.53, 1.645, 1.645, 1.766, 1.766, 1.836, 1.836, 1.85, 1.85, 1.85], [1.45, 1.63, 1.63, 1.745, 1.745, 1.866, 1.866, 1.936, 1.936, 1.95, 1.95, 1.95, 1.95]], att: {strokeColor: '#d1495b', strokeWidth: 1.6, fixed: true}},
  {type: text, def: [1.39, 2.37, 'β = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.35, 1.39, 'xₙ'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [1.32, 2.45, 'xₙ₊₁'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [1.32, 1.45, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: polygon, def: [[0, 0], [1, 0], [1, 1], [0, 1]], att: {fillColor: '#ffffff', fillOpacity: 0, borders: {strokeColor: '#888888', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[0, 0], [1, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:0+3.2*(x-0)*(1-(x-0)), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[0.1, 0.1, 0.288, 0.288, 0.656, 0.656, 0.722, 0.722, 0.642, 0.642, 0.735, 0.735, 0.623, 0.623, 0.752, 0.752, 0.598, 0.598, 0.77, 0.77, 0.567, 0.567, 0.785, 0.785, 0.539, 0.539, 0.795, 0.795, 0.521, 0.521, 0.799, 0.799, 0.515, 0.515, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513], [0, 0.288, 0.288, 0.656, 0.656, 0.722, 0.722, 0.642, 0.642, 0.735, 0.735, 0.623, 0.623, 0.752, 0.752, 0.598, 0.598, 0.77, 0.77, 0.567, 0.567, 0.785, 0.785, 0.539, 0.539, 0.795, 0.795, 0.521, 0.521, 0.799, 0.799, 0.515, 0.515, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513, 0.513, 0.799, 0.799, 0.513, 0.513]], att: {strokeColor: '#d1495b', strokeWidth: 1.6, fixed: true}},
  {type: text, def: [0.04, 0.92, 'β = 3.2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1, -0.06, 'xₙ'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.03, 1, 'xₙ₊₁'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [-0.03, 0, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: polygon, def: [[1.35, 0], [2.35, 0], [2.35, 1], [1.35, 1]], att: {fillColor: '#ffffff', fillOpacity: 0, borders: {strokeColor: '#888888', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[1.35, 0], [2.35, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:0+3.9*(x-1.35)*(1-(x-1.35)), 1.35, 2.35], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[1.45, 1.45, 1.701, 1.701, 2.238, 2.238, 1.737, 1.737, 2.275, 2.275, 1.621, 1.621, 2.121, 2.121, 2.04, 2.04, 2.185, 2.185, 1.888, 1.888, 2.319, 2.319, 1.466, 1.466, 1.749, 1.749, 2.285, 2.285, 1.586, 1.586, 2.053, 2.053, 2.165], [0, 0.351, 0.351, 0.888, 0.888, 0.387, 0.387, 0.925, 0.925, 0.271, 0.271, 0.771, 0.771, 0.69, 0.69, 0.835, 0.835, 0.538, 0.538, 0.969, 0.969, 0.116, 0.116, 0.399, 0.399, 0.935, 0.935, 0.236, 0.236, 0.703, 0.703, 0.815, 0.815]], att: {strokeColor: '#d1495b', strokeWidth: 1.6, fixed: true}},
  {type: text, def: [1.39, 0.92, 'β = 3.9'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.35, -0.06, 'xₙ'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [1.32, 1, 'xₙ₊₁'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [1.32, 0, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 78a** Cobwebs of the logistic map from $x_0=0.1$ (red) with the parabola $y=\beta x(1-x)$ (blue) and the diagonal (dashed). For $\beta=0.5$ the orbit goes to 0. For $\beta=2$ it climbs a staircase to $1/2$. For $\beta=3.2$ it spirals out to the two-cycle $\{0.513,\,0.799\}$. For $\beta=3.9$ it never settles.

As $\beta$ increases beyond the first period doubling, the logistic map can have an attracting cycle of four distinct values.

$$
y_1=f(y_4),\qquad y_2=f(y_1),\qquad
y_3=f(y_2),\qquad y_4=f(y_3).
$$

The sketch labels the first split “Hopf bifurcation.” Here the fixed-point derivative crosses $-1$ at $\beta=3$, so the split is a period-doubling (flip) bifurcation. A Hopf bifurcation needs a complex pair of multipliers, which a one-dimensional map cannot have. The doublings come faster and faster: period 4 appears at $\beta\approx3.449$, period 8 at $\beta\approx3.544$, and period 16 at $\beta\approx3.564$. The doubling values accumulate at $\beta_\infty\approx3.5699$, which marks the onset of chaos.

![[Kyle Kabasares - Mathematical Modeling - Logistic map period doubling and onset of chaos.png|**Fig. 79** Schematic bifurcation diagram of long-term values of $x_n$ as $\beta$ increases. The handwritten axis is approximate.]]

To draw an accurate bifurcation diagram, take many values of $\beta$. For each value, iterate from $x_0=0.1$, discard the first 1000 iterates as the transient, and plot the next 200 iterates above that $\beta$. A stable fixed point gives one dot per $\beta$, a two-cycle gives two dots, and a chaotic orbit fills a whole interval.

```graph
bounds: [2.36, 1.1, 4.06, -0.13]
height: 460
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[2.5, 0], [4.02, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[2.5, 0], [2.5, 1.06]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[3, 0], [3, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: line, def: [[3.449, 0], [3.449, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: line, def: [[3.5699, 0], [3.5699, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: curve, def: ['f:(createdElements.bif||(createdElements.bif=(function(){var X=[],Y=[],i,j,b,v,s,k;for(i=0;i<400;i++){b=2.5+1.5*i/399;v=0.1;for(j=0;j<1000;j++){v=b*v*(1-v);}s={};for(j=0;j<200;j++){v=b*v*(1-v);k=Math.round(v*400);if(!s[k]){s[k]=1;X.push(b-0.0015,b+0.0015,NaN);Y.push(v,v,NaN);}}}return [X,Y];})()))[0][Math.floor(x)]', 'f:createdElements.bif?createdElements.bif[1][Math.floor(x)]:NaN', 0, 45000], att: {curveType: 'parameter', doAdvancedPlot: false, numberPointsHigh: 45000, numberPointsLow: 45000, strokeColor: '#2455e6', strokeWidth: 1.6, fixed: true}},
  {type: text, def: [2.5, -0.05, '2.5'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3, -0.05, '3'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.449, -0.05, '3.449'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.5699, -0.05, '3.570'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4, -0.05, '4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4.02, -0.1, 'β'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [2.48, 0, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [2.48, 1, '1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [2.53, 1.06, 'long-term xₙ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.7, 0.25, 'fixed point'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.22, 0.25, '2-cycle'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.63, 0.13, 'chaos'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 79a** Computed bifurcation diagram of the logistic map: 400 values of $\beta$ in $[2.5,4]$, 1000 discarded iterates, and the next 200 iterates. Dashed lines mark the first doubling at $\beta=3$, the second at $1+\sqrt6\approx3.449$, and the accumulation point $\beta_\infty\approx3.570$. White vertical gaps in the chaotic region are periodic windows, for example the period-3 window near $\beta\approx3.83$.

The animation connects the two pictures. As $\beta$ increases, the cobweb on the left changes from a spiral into a fixed point to loops around a 2-cycle, a 4-cycle, and an 8-cycle. The red marker on the right shows the same $\beta$ in the bifurcation diagram, and the red dots are the points of the current attracting cycle.

```manim
const { Axes, Dot, Line, DashedLine, Text, VGroup, Create, FadeIn, FadeOut, Transform, linear } = manim;

// Logistic map f(x) = b x (1 - x). Left: cobweb. Right: bifurcation diagram.
const f = (b, x) => b * x * (1 - x);
const cob = new Axes({ xRange: [0, 1, 0.5], yRange: [0, 1, 0.5], xLength: 4.6, yLength: 4.6,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 } }).shift([-3.9, -0.5, 0]);
const bif = new Axes({ xRange: [2.8, 3.6, 0.2], yRange: [0.3, 1, 0.1], xLength: 6.2, yLength: 4.6,
  axisConfig: { includeNumbers: false } }).shift([2.9, -0.5, 0]);
const diag = new DashedLine({ start: cob.c2p(0, 0), end: cob.c2p(1, 1), color: '#aaaaaa', strokeWidth: 2 });
const labs = [
  new Text({ text: 'cobweb', fontSize: 24 }).moveTo(cob.c2p(0.5, 1)).shift([0, 0.45, 0]),
  new Text({ text: 'long-term values of x', fontSize: 24 }).moveTo(bif.c2p(3.2, 1)).shift([0, 0.45, 0]),
  new Text({ text: '2.8', fontSize: 20 }).moveTo(bif.c2p(2.8, 0.3)).shift([0, -0.35, 0]),
  new Text({ text: '3.2', fontSize: 20 }).moveTo(bif.c2p(3.2, 0.3)).shift([0, -0.35, 0]),
  new Text({ text: '3.6', fontSize: 20 }).moveTo(bif.c2p(3.6, 0.3)).shift([0, -0.35, 0]),
  new Text({ text: 'β', fontSize: 26 }).moveTo(bif.c2p(3.6, 0.3)).shift([0.4, 0, 0]),
  new Text({ text: '0.3', fontSize: 20 }).moveTo(bif.c2p(2.8, 0.3)).shift([-0.4, 0, 0]),
  new Text({ text: '1', fontSize: 20 }).moveTo(bif.c2p(2.8, 1)).shift([-0.3, 0, 0]),
  new Line({ start: bif.c2p(2.8, 0.3), end: bif.c2p(2.8, 1), color: '#ffffff', strokeWidth: 2 }),
];

// Bifurcation diagram: 100 values of b, 600 transient steps, then up to 48 distinct points.
const pts = [];
for (let i = 0; i < 100; i++) {
  const b = 2.8 + 0.8 * i / 99;
  let x = 0.2;
  for (let j = 0; j < 600; j++) x = f(b, x);
  const seen = {};
  for (let j = 0; j < 48; j++) {
    x = f(b, x);
    const k = Math.round(x * 150);
    if (!seen[k]) { seen[k] = 1; pts.push(new Dot({ point: bif.c2p(b, x), radius: 0.025, color: '#58c4dd' })); }
  }
}
scene.add(cob, bif, diag, ...labs, new VGroup(...pts));

const parabola = (b) => cob.plot((x) => f(b, x), { xRange: [0, 1], color: '#58c4dd', strokeWidth: 3 });
const web = (b) => {
  const segs = [];
  let x = 0.2;
  for (let n = 0; n < 40; n++) {
    const y = f(b, x);
    const c = n < 20 ? '#8a8a3a' : '#ffff00';
    segs.push(new Line({ start: cob.c2p(x, n === 0 ? 0 : x), end: cob.c2p(x, y), color: c, strokeWidth: 1.5 }));
    segs.push(new Line({ start: cob.c2p(x, y), end: cob.c2p(y, y), color: c, strokeWidth: 1.5 }));
    x = y;
  }
  return new VGroup(...segs);
};
const marker = (b) => new Line({ start: bif.c2p(b, 0.3), end: bif.c2p(b, 1), color: '#fc6255', strokeWidth: 3 });
// Points of the attracting cycle for parameter b, drawn on the marker line.
const cycle = (b) => {
  let x = 0.2;
  for (let j = 0; j < 3000; j++) x = f(b, x);
  const seen = {}, ds = [];
  for (let j = 0; j < 16; j++) {
    x = f(b, x);
    const k = Math.round(x * 300);
    if (!seen[k]) { seen[k] = 1; ds.push(new Dot({ point: bif.c2p(b, x), radius: 0.07, color: '#fc6255' })); }
  }
  return new VGroup(...ds);
};
const caption = (b, s) => new Text({ text: 'β = ' + b.toFixed(2) + ': ' + s, fontSize: 26, color: '#fc6255' }).moveTo([0, 3.45, 0]);

const steps = [[2.8, 'stable fixed point'], [3.2, '2-cycle'], [3.4, '2-cycle'], [3.5, '4-cycle'], [3.56, '8-cycle']];
let curve = parabola(steps[0][0]);
let cw = web(steps[0][0]);
let mk = marker(steps[0][0]);
let cap = caption(steps[0][0], steps[0][1]);
let cy = cycle(steps[0][0]);
await scene.play(new Create(curve, { duration: 1 }), new FadeIn(mk, { duration: 1 }), new FadeIn(cap, { duration: 1 }), new FadeIn(cy, { duration: 1 }));
await scene.play(new Create(cw, { duration: 2, rateFunc: linear }));
await scene.wait(0.5);
for (const [b, s] of steps.slice(1)) {
  const nc = parabola(b), nw = web(b), nm = marker(b), ncap = caption(b, s), ncy = cycle(b);
  await scene.play(new FadeOut(cw, { duration: 0.4 }), new FadeOut(cap, { duration: 0.4 }), new FadeOut(cy, { duration: 0.4 }));
  await scene.play(new Transform(curve, nc, { duration: 1 }), new Transform(mk, nm, { duration: 1 }), new FadeIn(ncap, { duration: 1 }), new FadeIn(ncy, { duration: 1 }));
  await scene.play(new Create(nw, { duration: 2, rateFunc: linear }));
  await scene.wait(0.3);
  cw = nw; cap = ncap; cy = ncy;
}
await scene.wait(1);
```

**Fig. 79b** Cobweb (left) and bifurcation diagram (right) for $\beta=2.8$, $3.2$, $3.4$, $3.5$, and $3.56$. Faint lines are the first 20 iterates from $x_0=0.2$ and bright lines are the next 20. The fixed point loses stability at $\beta=3$, and the attracting cycle doubles from period 2 to period 4 and then to period 8.

##### Logistic difference equation

A first-order recurrence has the form $y_{n+1}=g(y_n)$. For comparison, the Euler step for $y'=f(t,y)$ is $y_{n+1}=y_n+\Delta t\,f(t_n,y_n)$. The logistic map is such a recurrence, but it is not a small-step approximation of a differential equation. Its steps are whole generations, and this is why it can oscillate and become chaotic while the logistic differential equation cannot.

The discussion recalls the logistic difference and differential equations.

$$
y_{n+1}=\beta y_n(1-y_n),
\qquad
\frac{dy}{dt}=\alpha y(1-y).
$$

The proposed program for the difference equation takes an initial value $y_0$, a parameter $1<\beta<4$, and a number of generations. The notes call for a phase portrait using successive generation values. In this plot, the points $(y_n,y_{n+1})$ lie on the parabola $y_{n+1}=\beta y_n(1-y_n)$. A cycle of period $p$ shows up as $p$ points that the orbit visits in turn.

![[Kyle Kabasares - Mathematical Modeling - Successive generation values phase plot.png|**Fig. 80** A sketch plotting the value at generation $n+1$ against the value at generation $n$.]]

##### Introduction to chaos

The lecture asks how to recognize, measure, and observe chaos. In a chaotic system, small differences in initial conditions can become large within a finite time. The notes call this the butterfly effect.

Consider the predator–prey phase plane near the axes. Two nearby initial points can have markedly different trajectories, especially near the separatrix. The notes describe that separation as confined to a small region near the axes. This planar example shows only local sensitivity near a separatrix, not chaos. By the Poincaré–Bendixson theorem, a two-dimensional autonomous flow cannot be chaotic. Chaos needs at least three dimensions for a flow, such as the Lorenz system, or one dimension for a noninvertible map, such as the logistic map.

![[Kyle Kabasares - Mathematical Modeling - Nearby initial conditions near predator prey axes.png|**Fig. 81** The sketch marks two nearby starting points near the horizontal axis and shows their differing paths.]]

The page describes a chaotic domain as one where separation occurs from arbitrarily small perturbations and says those perturbations can point in any direction. The usual sensitivity condition requires that arbitrarily near each point there exist initial conditions whose orbits eventually separate by a fixed positive distance. Requiring every perturbation direction is stronger.

The notes list three difficulties in modeling chaotic systems.

1. Initial conditions are known only approximately.
2. The model omits some aspects of the real system.
3. Numerical errors can produce large differences in the computed results.

To study systems that may be chaotic, the notes start with a periodic reference motion. If $\vec f(\vec x_0,t)$ is the solution from initial state $\vec x_0$ and has period $T$, then

$$
\vec f(\vec x_0,t)=\vec f(\vec x_0,t+T).
$$

The page describes stroboscopic sampling as a Poincaré map. At a fixed phase $t_0$, record one measurement per period, $\vec F_i(\vec x_0)=\vec f(\vec x_0,t_0+iT)$. To compare nearby initial conditions, measure

$$
\left\|\vec F_i(\vec x_0)-\vec F_i(\vec x_0+\Delta\vec x)\right\|.
$$

![[Kyle Kabasares - Mathematical Modeling - Separation sampled once per period.png|**Fig. 82** The sketch plots the distance between the sampled trajectories against the sampling index $i$.]]

The notes model exponential separation by $\|\vec F_i(\vec x_0)-\vec F_i(\vec x_0+\Delta\vec x)\|\approx e^{\lambda t}\|\Delta\vec x\|$, where elapsed time is $t=iT$. Here $\lambda$ is a Lyapunov exponent. A positive value corresponds to exponential growth of a sufficiently small perturbation along the expanding direction. The handwritten line uses $\lambda=0$ to indicate no chaos. Zero for a measured direction indicates no exponential growth in that direction. [[Entropy and Lyapunov exponents]] gives the precise definition.

**Example.** For $y''+y=0$, the characteristic equation $r^2+1=0$ gives $r=\pm i$. Thus

$$
y(x)=c_1e^{ix}+c_2e^{-ix}=A\cos x+B\sin x.
$$

The initial conditions on the page are $y(0)=1$ and $y'(0)=0$. They give $A=1$ and $B=0$.

For $y''+y=0$ with $y(0)=1$ and $y'(0)=0$, the solution is $y(t)=\cos t$, with $y'(t)=-\sin t$ and $y''(t)=-\cos t$. In the $(y,y')$ plane the reference trajectory is the unit circle.

![[Kyle Kabasares - Mathematical Modeling - Oscillator phase circle with initial perturbation.png|**Fig. 83** The perturbation $\Delta\vec x$ shifts the starting point along the horizontal axis of the phase plane.]]

Apply $\Delta\vec x=(\epsilon,0)$ with a small positive $\epsilon$. The perturbed solution has $y_1(0)=1+\epsilon$ and $y_1'(0)=0$, so

$$
y_1(t)=(1+\epsilon)\cos t,\qquad
y_1''(t)=-(1+\epsilon)\cos t.
$$

Both trajectories have period $T=2\pi$ in these normalized coordinates.

![[Kyle Kabasares - Mathematical Modeling - Concentric oscillator trajectories.png|**Fig. 84** The reference and perturbed solutions trace concentric circles of radii 1 and $1+\epsilon$.]]

At each sample, $\|\vec F_i(\vec x_0)-\vec F_i(\vec x_0+\Delta\vec x)\|=\epsilon$. The separation stays constant, giving zero exponential growth. The harmonic oscillator is therefore a reference case without chaos.

## Other topics from the same lectures

The lecture pages also contain the topics below. They are not part of the logistic-map analysis and are kept here only as a record. Their full treatment is in the linked notes.

##### Sample population model

The lecture lists an age-structured model. Time $t$ is in years. The four populations are $y_1$ for ages 0–19, $y_2$ for ages 20–39, $y_3$ for ages 40–59, and $y_4$ for ages 60 and above. The last two groups are annotated “mature” and “old,” respectively. Related population models are in [[Markov models and population dynamics]].

$$
\begin{aligned}
\frac{dy_1}{dt}&=-d_1(t)+a_2(t)y_2+a_3(t)y_3+a_1y_1+a_4y_4,\\
\frac{dy_2}{dt}&=-d_2y_2+\frac{y_1}{20}-\frac{y_2}{20}+I_2(t),\\
\frac{dy_3}{dt}&=-d_3(t)y_3+\frac{y_2}{20}+I_3(t)-\frac{y_3}{20},\\
\frac{dy_4}{dt}&=-d_4y_4+\frac{y_3}{20}+I_4(t).
\end{aligned}
$$

The first equation is transcribed as written, with $-d_1(t)$ standing alone and no explicit aging outflow. The other rows show the aging transfers between groups: each group spans 20 years, so about $1/20$ of it moves to the next group per year.

Let $M$ be the maximum capacity in the age-structured model. The symbol for the total population appears to be $\tau$.

$$
\tau=y_1+y_2+y_3+y_4,
\qquad
1-\frac{\tau}{M}.
$$

The page writes the capacity factor on its own and leaves its placement in the system unspecified.

##### Newton's method

To solve $f(x)=0$, choose an initial guess $x_0$ and iterate

$$
x_n=x_{n-1}-\frac{f(x_{n-1})}{f'(x_{n-1})}.
$$

For $\vec F(\vec x)=\vec 0$, choose $\vec x_0$ and use the Jacobian $J$ of $\vec F$.

$$
\vec x_n=\vec x_{n-1}-J(\vec x_{n-1})^{-1}\vec F(\vec x_{n-1}).
$$

Newton's method is itself a fixed-point iteration, so the stability test above applies to it. See [[Bisection, fixed-point, Newton, and secant iterations]].

##### Fibonacci sequence

Use $x_{n+1}=x_n+x_{n-1}$ with $x_0=x_1=1$. This indexing gives $1,1,2,3,5,8,\ldots$. See [[Divisibility primes and Fibonacci numbers]].

##### The Lorenz system

The agenda lists the Lorenz system, homework feedback, and an introduction to optimization. The notes date the Lorenz system to the 1960s and write it as

$$
\frac{dx}{dt}=\sigma(y-x),\qquad
\frac{dy}{dt}=x(\rho-z)-y,\qquad
\frac{dz}{dt}=xy-bz,
\qquad \sigma,b,\rho>0.
$$

The parameter $b$ is often written $\beta$. Here $b$ avoids a clash with the logistic parameter $\beta$.

##### Numerical optimization

The goal is to maximize $f(\vec x)$, sometimes with constraints on $\vec x$. Where $\nabla f$ is nonzero, it points in the direction of steepest increase. The simplest algorithm moves from a starting point in that direction. See [[Linear programming and gradient-search problems]].

![[Kyle Kabasares - Mathematical Modeling - First gradient ascent step inside the domain.png|**Fig. 85** A gradient step from $P_0=(x_0,y_0)$ toward $P_1$ in the domain $D$.]]

With step size $h$, the first update is $\vec P_1=\vec P_0+h\nabla f(x_0,y_0)$.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\beta$ | 1 | Logistic parameter | Growth parameter of the logistic map $x_{n+1}=\beta x_n(1-x_n)$. |
| $t$ | $\unit{yr}$ | Time | Time in the age-structured population model. |
| $\alpha$ | $\unit{yr^{-1}}$ | Population growth rate | Fractional rate of increase in the logistic differential equation, in the inverse of the chosen time unit. |
| $M$ | 1 | Carrying capacity | Maximum population in the age-structured model. |
| $d_2$, $d_3(t)$, $d_4$ | $\unit{yr^{-1}}$ | Death-rate coefficients | Per-capita loss coefficients for the three older groups. |
| $d_1(t)$, $I_i(t)$ | $\unit{yr^{-1}}$ | Population flows | Direct loss and external inflow terms in the equations as written, with population counted as a dimensionless number. |
| $\tau$ | 1 | Total population | Sum of the four age-group populations. |
| $T$, $t_0$ | $\unit{s}$ | Sampling period and phase | Time between successive measurements and the fixed time at which sampling starts. |
| $\lambda$ | $\unit{s^{-1}}$ | Lyapunov exponent | Exponential rate of growth or decay of a perturbation in time. |
| $\epsilon$ | 1 | Perturbation size | Small shift of the initial state in the oscillator example. |
| $\sigma$, $\rho$, $b$ | 1 | Lorenz parameters | Positive constant parameters of the Lorenz system. |

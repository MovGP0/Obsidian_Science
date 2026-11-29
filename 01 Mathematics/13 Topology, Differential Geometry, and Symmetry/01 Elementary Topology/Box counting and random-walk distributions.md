---
title: "Box counting and random-walk distributions"
---

> [!TLDR]
> Count the boxes that cover an object to estimate its dimension, and update a walker's probability density by convolution with the step distribution. Finite step moments give the heat equation; heavy-tailed steps such as Lévy flights do not.

This note continues the lecture material in [[Model error, random walks, and continuum limits]]. It has four parts:

1. Box counting gives a dimension that can be a fraction, for example for the Sierpiński triangle.
2. Random walkers in two dimensions are a model for dust particles.
3. A walker's density changes by convolution with the step distribution. In the limit of small steps, this gives the heat equation.
4. Heavy-tailed steps (Lévy flights) and maximum-likelihood estimation are introduced.

## Worked lecture material

### Box counting

**Idea.** Cover an object with a grid of cells of side $L$ and count the cells $N(L)$ that touch the object. When you make the cells smaller, $N(L)$ increases. The rate of this increase tells you the dimension:

- a curve needs about $1/L$ cells,
- a filled square needs about $1/L^2$ cells,
- a filled cube needs about $1/L^3$ cells.

![[Kyle Kabasares - Mathematical Modeling - Outline on a box-counting grid.png|**Fig. 24** A grid superimposed on an outline shows how to count the cells that meet the object.]]

A full square of side $M$ needs $N(L)=(M/L)^2$ square cells when the sizes divide exactly. A full cube needs $N(L)=(M/L)^3$ cubic cells.

![[Kyle Kabasares - Mathematical Modeling - Small cube covering a three-dimensional object.png|**Fig. 25** A small cubic cell at the corner of a larger cube.]]

For the cube,

$$
\log N(L)=3\log(M/L)=3\log M-3\log L.
$$

The exponent $3$ is the dimension. Take the logarithm to get the exponent as a slope: on a plot of $\log N$ against $\log(1/L)$, the points lie on a line with slope $3$. The constant $3\log M$ becomes unimportant as $L\to0$. In general, the box-counting dimension, when the limit exists, is

$$
d=\lim_{L\to0}\frac{-\log N(L)}{\log L}.
$$

Here $L$ is measured in fixed units. The choice of units changes only the constant term, so it does not change $d$.

##### Example. Sierpiński triangle

1. Start with an equilateral triangle of side $1$.
2. Split it into four smaller equilateral triangles.
3. Remove the central triangle.
4. Repeat steps 2 and 3 on each remaining triangle.

![[Kyle Kabasares - Mathematical Modeling - Sierpinski triangle after two subdivisions.png|**Fig. 26** The shaded triangles mark the central regions removed during the first two subdivisions.]]

##### Two-dimensional walkers

Modify the one-dimensional algorithm from the previous week for walkers that move in two dimensions with a uniformly random step length. Include $y$ in the location variables. For $n$ walkers, store a $2\times n$ position matrix with all $x$ coordinates in the first row and all $y$ coordinates in the second row. The one-dimensional count array becomes a matrix of size `nodes_x` by `nodes_y`.

The function takes the current locations and returns the updated `walker_count` and `walker_location`. For each walker:

1. Pick a step length $\ell$, uniformly on $[0,\text{max step length}]$.
2. Pick an angle $\theta=2\pi\,\operatorname{rand}()$.
3. Update the position:

$$
x_{\mathrm{new}}=x_{\mathrm{old}}+\ell\cos\theta,\qquad
y_{\mathrm{new}}=y_{\mathrm{old}}+\ell\sin\theta.
$$

4. Compute the cell indices with the ceiling function:

$$
i_x=\left\lceil\frac{x_{\mathrm{new}}-x_{\mathrm{start}}}{\mechanical{\Delta x}}\right\rceil,
\qquad
i_y=\left\lceil\frac{y_{\mathrm{new}}-y_{\mathrm{start}}}{\mechanical{\Delta y}}\right\rceil.
$$

5. Increment `walker_count` at $(i_x,i_y)$ by one.

##### Fractal dimension and dust-bunny formation

A filled planar region has box count proportional to $L^{-2}$. Its box-counting dimension is obtained from $-\log N(L)/\log L$ as $L\to0$.

![[Kyle Kabasares - Mathematical Modeling - Covering squares on a planar region.png|**Fig. 27** Small covering squares sketched on a planar region.]]

For the Sierpiński triangle, each iteration halves the side length and triples the number of remaining triangles. Use the remaining triangles as the covering cells.

![[Kyle Kabasares - Mathematical Modeling - Repeated subdivision in a Sierpinski triangle.png|**Fig. 28** The shaded triangles mark the portions removed at successive scales.]]

| Iteration | $0$ | $1$ | $2$ | $m$ |
| --- | --- | --- | --- | --- |
| Side length $L$ | $1$ | $1/2$ | $1/4$ | $2^{-m}$ |
| Number $N$ | $1$ | $3$ | $9$ | $3^m$ |

Thus

$$
d=\lim_{m\to\infty}\frac{-\log(3^m)}{\log((1/2)^m)}
=\frac{\log 3}{\log 2}\approx1.58.
$$

The value is between $1$ and $2$. The triangle is more than a curve, because the number of pieces grows faster than $1/L$. It is less than a filled area, because the removed holes stop the count from growing as fast as $1/L^2$.

```graph
bounds: [-0.75, 9.1, 5.9, -1.0]
height: 420
width: 560
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:2*x, 0, 4.0], att: {strokeColor: '#9a9a9a', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: [f:x, 0, 4.0], att: {strokeColor: '#9a9a9a', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: [f:1.58496*x, 0, 4.4], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [0.6931, 1.0986], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [1.3863, 2.1972], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [2.0794, 3.2958], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [2.7726, 4.3944], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [3.4657, 5.4931], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: point, def: [4.1589, 6.5917], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: text, def: [4.1, 8.0, 'slope 2 (area)'], att: {fixed: true, fontSize: 14, color: '#666666', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.5, 6.97, 'slope ≈ 1.585'], att: {fixed: true, fontSize: 14, color: '#2455e6', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.1, 4.0, 'slope 1 (curve)'], att: {fixed: true, fontSize: 14, color: '#666666', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.9, -0.6, 'log(1/L) = m log 2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.12, 8.8, 'log N'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 28a** Box counts of the Sierpiński triangle for the iterations $m=0,\ldots,6$ (red points, natural logarithms). The points lie on a line with slope $\log3/\log2\approx1.585$, between the slope $1$ of a curve and the slope $2$ of a filled area.

##### Dust-bunny model

The random walkers represent dust particles. Specify how they move and how they stick to each other. Their motion combines a random part, a gravity bias, and background flow. The flow can provide a position-dependent velocity bias, and motion can depend on particle size.

For implementation, store each particle's position in an array $d$ with one row per particle and two columns. For particle $3$, $d(3,1)$ is its $x$ coordinate and $d(3,2)$ its $y$ coordinate.

Choose a distribution for the steps. The page proposes normal distributions with a mean set by the air velocity in $x$, and by the air velocity with a downward gravity bias in $y$. Each distribution also has a variance.

![[Kyle Kabasares - Mathematical Modeling - Shifted distribution for particle steps.png|**Fig. 29** The sketch shows a step distribution with a mean to the left of zero.]]

The dust model still needs a velocity as a function of position and a rule for where particles stick.

##### Review of probability

For a continuous random variable $X$ with probability density $p$, the cumulative probability is the area under the density to the left of $x$:

$$
P(X\le x)=\int_{-\infty}^{x}p(t)\,dt.
$$

![[Kyle Kabasares - Mathematical Modeling - Probability density and cumulative area.png|**Fig. 30** The shaded area to the left of $x$ represents $P(X\le x)$. The sketch marks the mean $\mu$ and the spread $\sigma$.]]

For a normal distribution with mean $\mu$ and standard deviation $\sigma$,

$$
p(x)=\frac{e^{-(x-\mu)^2/(2\sigma^2)}}{\sqrt{2\pi\sigma^2}}.
$$

This is the normalized Gaussian also used in [[Model error, random walks, and continuum limits#The fundamental solution|the section on Heat equation, boundary effects, and extensions]].

```graph
bounds: [-4.6, 1.15, 4.6, -0.16]
height: 380
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[-4,0],[-4.0,0.0001],[-3.75,0.0004],[-3.5,0.0009],[-3.25,0.002],[-3.0,0.0044],[-2.75,0.0091],[-2.5,0.0175],[-2.25,0.0317],[-2.0,0.054],[-1.75,0.0863],[-1.5,0.1295],[-1.25,0.1826],[-1.0,0.242],[-0.75,0.3011],[-0.5,0.3521],[-0.25,0.3867],[0.0,0.3989],[0.25,0.3867],[0.5,0.3521],[0.75,0.3011],[1.0,0.242],[1,0]], att: {fillColor: '#2455e6', fillOpacity: 0.25, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: functiongraph, def: [f:exp(-(x**2)/2)/sqrt(2*PI), -4, 4], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: curve, def: [[-4.0,-3.8,-3.6,-3.4,-3.2,-3.0,-2.8,-2.6,-2.4,-2.2,-2.0,-1.8,-1.6,-1.4,-1.2,-1.0,-0.8,-0.6,-0.4,-0.2,0.0,0.2,0.4,0.6,0.8,1.0,1.2,1.4,1.6,1.8,2.0,2.2,2.4,2.6,2.8,3.0,3.2,3.4,3.6,3.8,4.0], [0.0,0.0001,0.0002,0.0003,0.0007,0.0013,0.0026,0.0047,0.0082,0.0139,0.0228,0.0359,0.0548,0.0808,0.1151,0.1587,0.2119,0.2743,0.3446,0.4207,0.5,0.5793,0.6554,0.7257,0.7881,0.8413,0.8849,0.9192,0.9452,0.9641,0.9772,0.9861,0.9918,0.9953,0.9974,0.9987,0.9993,0.9997,0.9998,0.9999,1.0]], att: {strokeColor: '#d62728', strokeWidth: 3}},
  {type: line, def: [[1, 0], [1, 0.8413]], att: {straightFirst: false, straightLast: false, strokeColor: '#666666', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line, def: [[-4.6, 0.8413], [1, 0.8413]], att: {straightFirst: false, straightLast: false, strokeColor: '#666666', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: point, def: [1, 0.8413], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: text, def: [1.15, 0.78, 'P(X ≤ 1) ≈ 0.841'], att: {fixed: true, fontSize: 15, color: '#d62728', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-0.7, 0.09, 'area 0.841'], att: {fixed: true, fontSize: 14, color: '#2455e6', anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2.3, 0.2, 'density p(x)'], att: {fixed: true, fontSize: 15, color: '#2455e6', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.3, 1.05, 'CDF P(X ≤ x)'], att: {fixed: true, fontSize: 15, color: '#d62728', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.45, -0.09, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 30a** Standard normal density $p(x)$ (blue) and its cumulative distribution $P(X\le x)$ (red). The shaded area under the density to the left of $x=1$ equals the height of the red curve at $x=1$, approximately $0.841$.

The mean is $\mu=E[X]=\int_{-\infty}^{\infty}t\,p(t)\,dt$, and the density satisfies $\int_{-\infty}^{\infty}p(t)\,dt=1$. Expand the squared deviation to calculate the variance.

$$
\begin{aligned}
\operatorname{Var}(X)
&=E[(X-\mu)^2]=\int_{-\infty}^{\infty}(t-\mu)^2p(t)\,dt\\
&=\int_{-\infty}^{\infty}t^2p(t)\,dt
-2\mu\int_{-\infty}^{\infty}t\,p(t)\,dt
+\mu^2\int_{-\infty}^{\infty}p(t)\,dt.
\end{aligned}
$$

Since $E[X]=\mu$ and the density integrates to one,

$$
\operatorname{Var}(X)=E[X^2]-2\mu E[X]+\mu^2
=E[X^2]-(E[X])^2.
$$

More generally, the $n$th moment is $E[X^n]=\int_{-\infty}^{\infty}t^n p(t)\,dt$ when it exists. In particular, $E[X^2]=\operatorname{Var}(X)+(E[X])^2$. The moments are important below: the mean step gives the drift, and the mean squared step gives the spreading.

##### Time evolution of a random walker's density

Let $C(x,t)$ be the probability density of the walker's position at fixed time $t$. Then the probability that the walker lies to the left of $x$ is $\int_{-\infty}^{x}C(x',t)\,dx'$ for a continuous position distribution.

Let $p(s)$ be the distribution of the signed step $s$. For a symmetric step of length $\mechanical{\Delta x}$, half the probability is at each of $-\mechanical{\Delta x}$ and $+\mechanical{\Delta x}$.

![[Kyle Kabasares - Mathematical Modeling - Two-point distribution of a signed walk step.png|**Fig. 31** The signed step takes one of two values, $-\Delta x$ or $+\Delta x$.]]

For $0<\varepsilon<2\mechanical{\Delta x}$,

$$
P(s<-\mechanical{\Delta x}+\varepsilon)=\tfrac12,\qquad
P(s<-\mechanical{\Delta x}-\varepsilon)=0.
$$

The cumulative probability jumps by $\tfrac12$ at $s=-\mechanical{\Delta x}$, so this point carries the probability $\tfrac12$. The same argument at $s=+\mechanical{\Delta x}$ gives the other half. A density that puts a finite probability at one point is a Dirac delta, so

$$
p(s)=\tfrac12\delta(s+\mechanical{\Delta x})+\tfrac12\delta(s-\mechanical{\Delta x}).
$$

More generally, the step can have another distribution, for example $s\sim\mathcal{N}(0,(\mechanical{\Delta x})^2)$.

##### Evolution with a general step distribution

![[Kyle Kabasares - Mathematical Modeling - Continuous step distribution centered at zero.png|**Fig. 32** A continuous step distribution with a characteristic width marked $\Delta x$.]]

If the signed step $Y$ is independent of the current position and has density $p(y)$, the exact update is

$$
C(x,t+\mechanical{\Delta t})
=\int_{-\infty}^{\infty}C(x-y,t)p(y)\,dy.
$$

**Why this formula.** To be at $x$ after the step, the walker must be at $x-y$ before the step and then take the step $y$. The first factor is the density for finding the walker at $x-y$. The second is the density for taking a step of size $y$. Independence lets you multiply the two densities, and the integral adds all possible steps $y$. This operation is a convolution, $C(\cdot,t+\mechanical{\Delta t})=C(\cdot,t)*p$.

Expand $C(x-y,t)$ about $x$ while holding $t$ fixed.

$$
C(x-y,t)=C(x,t)-yC_x(x,t)+\frac{y^2}{2}C_{xx}(x,t)+\cdots
+\frac{(-y)^n}{n!}\frac{\partial^n C}{\partial x^n}(x,t)+\cdots.
$$

The derivatives evaluated at $(x,t)$ are independent of the integration variable $y$. Each term integrates to a moment of the step: $\int y^n p(y)\,dy=E[Y^n]$. Integrating the terms formally against $p(y)$ gives

$$
C(x,t+\mechanical{\Delta t})
=C(x,t)-E[Y]C_x+\frac{E[Y^2]}{2}C_{xx}
+\cdots+\frac{(-1)^nE[Y^n]}{n!}\frac{\partial^n C}{\partial x^n}+\cdots.
$$

Subtract $C(x,t)$ and divide the entire update by $\mechanical{\Delta t}$. The second-order approximation is

$$
\frac{C(x,t+\mechanical{\Delta t})-C(x,t)}{\mechanical{\Delta t}}
+\frac{E[Y]}{\mechanical{\Delta t}}C_x
\approx\frac{E[Y^2]}{2\mechanical{\Delta t}}C_{xx}.
$$

For zero mean step, a finite limit of $E[Y^2]/\mechanical{\Delta t}$, and vanishing higher-order contributions, the limit is the heat equation.

**Limiting case.** For the symmetric two-point step, $E[Y]=0$ and $E[Y^2]=(\mechanical{\Delta x})^2$. Let $\mechanical{\Delta x}\to0$ and $\mechanical{\Delta t}\to0$ with $(\mechanical{\Delta x})^2/\mechanical{\Delta t}=\mechanical{D}$ fixed. Then $E[Y^4]/\mechanical{\Delta t}=(\mechanical{\Delta x})^2\mechanical{D}\to0$, and the update becomes $C_t=\tfrac12\mechanical{D}\,C_{xx}$.

##### Traffic model

![[Kyle Kabasares - Mathematical Modeling - Traffic model with queues and a looping road.png|**Fig. 33** Cars queue at an intersection and on the return leg of a looping road. An arrow indicates the direction of travel through the intersection.]]

The lecture introduces this model with a time step $\Delta t$ but does not complete its update rule.

##### Nonstandard random walks

The agenda lists Lévy flights and the start of parameter estimation by maximum likelihood.

Let $C(x,t)$ denote the position density of a random walker at time $t$. Recall the convolution update

$$
C(x,t+\mechanical{\Delta t})=\int_{-\infty}^{\infty}C(x-y,t)p(y)\,dy.
$$

Try a symmetric step distribution with equal point masses at $\pm\mechanical{\Delta x}$.

$$
p(y)=\tfrac12\delta(y-\mechanical{\Delta x})+\tfrac12\delta(y+\mechanical{\Delta x}).
$$

![[Kyle Kabasares - Mathematical Modeling - Equal point masses for a symmetric step.png|**Fig. 34** The two red marks represent equal point masses at $-\Delta x$ and $\Delta x$.]]

Start the walker at the origin, so $C(x,0)=\delta(x)$.

![[Kyle Kabasares - Mathematical Modeling - Point-source initial position of a walker.png|**Fig. 35** A single point mass at the origin represents the initial position.]]

The one-step integral is

$$
C(x,\mechanical{\Delta t})
=\int_{-\infty}^{\infty}\delta(x-y)
\left[\tfrac12\delta(y-\mechanical{\Delta x})+\tfrac12\delta(y+\mechanical{\Delta x})\right]\,dy.
$$

The two terms sample the shifted initial distribution at $y=\mechanical{\Delta x}$ and $y=-\mechanical{\Delta x}$.

##### One and two symmetric steps

The delta distribution has the sampling property $\int_{-\infty}^{\infty}\delta(s)f(s)\,ds=f(0)$.

![[Kyle Kabasares - Mathematical Modeling - Narrow pulse representing the Dirac delta.png|**Fig. 36** A narrow pulse illustrates the delta distribution as a limit with shrinking width and increasing height.]]

After one step from the origin,

$$
C(x,\mechanical{\Delta t})=\tfrac12\delta(x-\mechanical{\Delta x})
+\tfrac12\delta(x+\mechanical{\Delta x}).
$$

Convolving this result with the same step distribution gives four terms, each with weight $1/4$. The two mixed terms (one step left and one step right, in either order) return to the origin.

$$
C(x,2\mechanical{\Delta t})=\tfrac14\left[
\delta(x-2\mechanical{\Delta x})+2\delta(x)+\delta(x+2\mechanical{\Delta x})\right].
$$

**Pattern.** After $n$ steps, the walker is at $x=k\,\mechanical{\Delta x}$ with $k=-n,-n+2,\ldots,n$. The weight at $k$ is the binomial probability $\binom{n}{(n+k)/2}2^{-n}$, because $(n+k)/2$ of the $n$ steps go to the right. The variance after $n$ steps is $n(\mechanical{\Delta x})^2$. For large $n$, the binomial weights approach a Gaussian with this variance, which is the solution of the heat equation from a point source.

```manim
const { Axes, Rectangle, VGroup, MathTex, Text, Create, FadeIn, FadeOut } = manim;

const yLen = 4.2;
const axes = new Axes({
  xRange: [-16, 16, 4],
  yRange: [0, 1, 0.25],
  xLength: 11,
  yLength: yLen,
  tips: false,
}).shift([0, -0.9, 0]);
const ux = 11 / 32;

function binom(n, k) {
  let c = 1;
  for (let i = 1; i <= k; i++) c = c * (n - k + i) / i;
  return c;
}
function bars(n) {
  const g = new VGroup();
  for (let k = 0; k <= n; k++) {
    const p = binom(n, k) / 2 ** n;
    if (p < 0.003) continue;
    const r = new Rectangle({ width: 1.5 * ux, height: p * yLen, color: '#5b8def', fillOpacity: 0.6 });
    r.moveTo(axes.c2p(2 * k - n, p / 2));
    g.add(r);
  }
  return g;
}
async function label(tex) {
  const m = new MathTex({ latex: tex, fontSize: 36 });
  await m.waitForRender();
  m.moveTo([0, 2.6, 0]);
  return m;
}

const xl = new Text({ text: 'x / Δx', fontSize: 24 });
xl.moveTo(axes.c2p(14, -0.09));
await scene.play(new Create(axes), new FadeIn(xl));

const stages = [
  [0, String.raw`n=0:\ C(x,0)=\delta(x)`],
  [1, String.raw`n=1:\ \tfrac12\,\delta(x+\Delta x)+\tfrac12\,\delta(x-\Delta x)`],
  [2, String.raw`n=2:\ \text{weights } \tfrac14,\ \tfrac12,\ \tfrac14`],
  [4, String.raw`n=4:\ \text{binomial weights}`],
  [8, String.raw`n=8:\ \text{variance } 8\,(\Delta x)^2`],
  [16, String.raw`n=16:\ \text{close to a Gaussian}`],
];
let curBars = null;
let curLabel = null;
let curGauss = null;
for (const [n, tex] of stages) {
  const b = bars(n);
  const l = await label(tex);
  const anims = [new FadeIn(b, { duration: 0.8 }), new FadeIn(l, { duration: 0.8 })];
  if (curBars) anims.push(new FadeOut(curBars, { duration: 0.8 }), new FadeOut(curLabel, { duration: 0.8 }));
  if (curGauss) anims.push(new FadeOut(curGauss, { duration: 0.8 }));
  let g = null;
  if (n >= 4) {
    g = axes.plot((x) => 2 / Math.sqrt(2 * Math.PI * n) * Math.exp(-x * x / (2 * n)), { color: '#f2c94c', strokeWidth: 3 });
    anims.push(new Create(g, { duration: 0.8 }));
  }
  await scene.play(...anims);
  curBars = b;
  curLabel = l;
  curGauss = g;
  await scene.wait(n < 4 ? 1.2 : 0.8);
}
await scene.wait(1.5);
```

**Fig. 36a** Repeated convolution of the point source $C(x,0)=\delta(x)$ with the symmetric two-point step. The bars show the probability at each site after $n$ steps: $\tfrac12,\tfrac12$ after one step and $\tfrac14,\tfrac12,\tfrac14$ after two. From $n=4$, the yellow curve is the Gaussian with variance $n(\Delta x)^2$, scaled to the site spacing $2\Delta x$. The binomial bars approach it as $n$ increases.

##### Moment scaling and long jumps

With $X$ the signed step, the formal expansion after division by the time step is

$$
C_t+\frac{E[X]}{\mechanical{\Delta t}}C_x
=\frac{E[X^2]}{2\mechanical{\Delta t}}C_{xx}
-\frac{E[X^3]}{3!\,\mechanical{\Delta t}}C_{xxx}+\cdots.
$$

For an advection–diffusion limit, take $\mechanical{\Delta t}\to0$ with $E[X]/\mechanical{\Delta t}\to\mechanical{U}$ and $E[X^2]/\mechanical{\Delta t}\to\mechanical{D}$ and with higher-order contributions vanishing. This requires finite first and second moments at each time step.

The page gives the example $p(x)=x^{-2}$ for $x>1$ and zero elsewhere. Its mean is $+\infty$, because $\int_1^\infty x\cdot x^{-2}\,dx=\int_1^\infty dx/x$ diverges. It also gives

$$
p(x)=\frac{1}{\pi(1+x^2)}.
$$

This is the standard Cauchy density, which the page labels a Lévy distribution. Its symmetry gives a principal value of zero for the first moment, recorded as $E[X]=0$ in the handwriting. The ordinary expectation is undefined, because $\int_0^\infty x\,p(x)\,dx$ diverges. Also, $E[X^2]=+\infty$: the integrand $x^2p(x)=x^2/(\pi(1+x^2))$ approaches $1/\pi$ for large $|x|$, so its integral grows without limit.

```graph
bounds: [-8.6, 0.57, 8.6, -0.06]
height: 360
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
  {type: functiongraph, def: [f:exp(-(x**2)/2)/sqrt(2*PI), -8, 8], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:1/(PI*(1+x**2)), -8, 8], att: {strokeColor: '#d62728', strokeWidth: 3}},
  {type: functiongraph, def: [f:x**2*exp(-(x**2)/2)/sqrt(2*PI), -8, 8], att: {strokeColor: '#2455e6', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:x**2/(PI*(1+x**2)), -8, 8], att: {strokeColor: '#d62728', strokeWidth: 2, dash: 2}},
  {type: line, def: [[-8, 0.3183], [8, 0.3183]], att: {straightFirst: false, straightLast: false, strokeColor: '#9a9a9a', strokeWidth: 1, dash: 1, fixed: true}},
  {type: text, def: [7.9, 0.35, '1/π'], att: {fixed: true, fontSize: 14, color: '#666666', anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-8.3, 0.53, 'blue: normal, red: Cauchy'], att: {fixed: true, fontSize: 14, color: '#333333', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-8.3, 0.485, 'solid: p(x), dashed: x²p(x)'], att: {fixed: true, fontSize: 14, color: '#333333', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [8.4, -0.035, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 36b** Standard normal density (blue) and Cauchy density (red), solid. The dashed curves are the integrands $x^2p(x)$ of the second moment. For the normal density, the integrand decays fast and its area is $E[X^2]=1$. For the Cauchy density, the integrand approaches $1/\pi$, so the area is infinite and $E[X^2]=+\infty$.

The notes emphasize that long jumps depend on nonlocal probabilities, so the local advection–diffusion equation from the moment expansion does not describe these walks. A Lévy flight is suggested as a model for animal foraging.

![[Kyle Kabasares - Mathematical Modeling - Long jumps in a Levy flight.png|**Fig. 37** The sketch illustrates jumps between separated locations in a Lévy flight.]]

##### Parameter estimation by maximum likelihood

To model a phenomenon with a random process, first choose a distribution for the random component. This choice can draw on expertise about the phenomenon. Then use data to estimate the parameters that describe the distribution. A suitable view of the data can reveal a natural interpretation of the parameters.

The example uses heights measured in inches.

![[Kyle Kabasares - Mathematical Modeling - Heights plotted by individual name.png|**Fig. 38** Heights plotted against names A through E. The notes label this arrangement unhelpful for seeing the distribution.]]

Suppose height is normally distributed with mean $\mu$ and standard deviation $\sigma$. Its density is

$$
p(x\mid\mu,\sigma)=\frac{e^{-(x-\mu)^2/(2\sigma^2)}}{\sqrt{2\pi\sigma^2}}.
$$

Which values of $\mu$ and $\sigma$ best describe the observations? The notes suggest viewing the counts by height.

![[Kyle Kabasares - Mathematical Modeling - Histogram of height measurements.png|**Fig. 39** A histogram groups the observations by height to show the distribution of measurements.]]

> [!note]- Transcription remarks
> - Two-dimensional walkers: the page mentions a uniform step length, but the pseudocode line ends at `max_step_length`. A uniform draw on $[0,\text{max step length}]$ agrees with the stated goal. Only the $x$ update is handwritten; the $y$ lines use ditto marks.
> - Fractal dimension: a separate line records a theoretical dimension near $1.65$ and a simulation value of $1.65$. The theoretical entry appears to repeat $1.65$ on both sides of a tilde. The page does not label the object in that line, so the value is not used here.
> - Normal density: the denominator in the handwriting appears to lack the square on $\sigma$. The square is necessary for a normalized density.
> - Two-point step: the handwritten integral limits appear to use $\tfrac12\pm\varepsilon$, and the delta notation omits the step variable. The cutoffs and the sketch give the point masses used above.
> - One-step integral: the handwriting uses $\delta(0)$ as shorthand for a point mass at the origin and writes $0-y$ in the update. The argument $x-y$ keeps the position variable in the density.
> - Traffic model: the page marks a time step $\Delta t$ and starts an update with $P(t+\Delta t)=$. The right-hand side is blank.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\Delta x}$ | $\unit{m}$ | Step length and grid spacing in $x$ | Length of one symmetric walk step, and width of a spatial cell in the walker model. |
| $\mechanical{\Delta y}$ | $\unit{m}$ | Grid spacing in $y$ | Height of a spatial cell in the two-dimensional walker model. |
| $\mechanical{\Delta t}$ | $\unit{s}$ | Time step | Interval between two steps of the walker. |
| $\mechanical{D}$ | $\unit{m^2\,s^{-1}}$ | Variance growth rate | Limit of $E[X^2]/\mechanical{\Delta t}$, for example $(\mechanical{\Delta x})^2/\mechanical{\Delta t}$. It is twice the diffusion coefficient in $C_t=\tfrac12\mechanical{D}\,C_{xx}$. |
| $\mechanical{U}$ | $\unit{m\,s^{-1}}$ | Drift velocity | Limit of $E[X]/\mechanical{\Delta t}$; the advection velocity of the continuum model. |
| $L$ | $\unit{m}$ | Box size | Side length of one covering cell, measured in fixed units. |
| $M$ | $\unit{m}$ | Side length | Side length of the full square or cube that the cells cover. |
| $d$ | $1$ | Box-counting dimension | Growth exponent of the box count $N(L)$ as $L\to0$. |
| $x$, $y$ | $\unit{m}$ | Position | Coordinates of a walker. In the height example, $x$ is a height in inches. |
| $\ell$ | $\unit{m}$ | Step length | Length of one step of a two-dimensional walker. |
| $s$, $X$, $Y$ | $\unit{m}$ | Signed step | Displacement of a walker in one time step. |
| $t$ | $\unit{s}$ | Time | Time at which the position density is evaluated. |
| $C$ | $\unit{m^{-1}}$ | Position density | Probability per unit length of finding the walker at $x$ at time $t$. |
| $\mu$, $\sigma$ | $\unit{in}$ | Mean and standard deviation of height | Parameters of the normal model for the measured heights. |

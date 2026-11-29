---
title: "Model error, random walks, and continuum limits"
---

> [!TLDR]
> Measure model error with metrics, norms, and convergence rates. Then derive the advection, diffusion, and advection–diffusion equations as continuum limits of walkers that step on a grid, and measure the fractal dimension of diffusion-limited aggregates.

## What makes a good model

Models make predictions about complicated systems. A good model is reasonably accurate, relatively simple to use, and self-contained.

To develop a good model:

1. Identify which effects matter.
2. Choose a metric to measure the error.
3. Understand the real problem.

Recommended books are *Mathematical Modeling of Physical Systems* by D. Basmadjian and *Concepts of Mathematical Modeling*.

## Measuring model error

To compare a model with data, you need a number that says how far apart two lists of values are. Metrics and norms make this idea precise. The choice of metric decides which errors count most.

### Definition of a metric

A metric $d\colon X\times X\to[0,\infty)$ assigns a nonnegative real number to two elements of a set $X$. For all $x,y,z\in X$, it satisfies the following properties.

1. **Nonnegativity.** $d(x,y)\ge 0$.
2. **Identity of indiscernibles.** $d(x,y)=0$ if and only if $x=y$.
3. **Symmetry.** $d(x,y)=d(y,x)$.
4. **Triangle inequality.** $d(x,y)\le d(x,z)+d(z,y)$.

![[Kyle Kabasares - Mathematical Modeling - Triangle inequality for a metric.png|**Fig. 1** The direct distance from $x$ to $y$ is at most the sum of the distances through $z$.]]

Check all four properties when you define a metric.

### Norms

A norm $p\colon V\to[0,\infty)$ assigns a nonnegative real number, a "length", to a vector in a real vector space $V$. For vectors $\vec u,\vec v\in V$ and scalars $a\in\mathbb{R}$, the norm satisfies

1. $p(\vec v)\ge 0$.
2. $p(\vec v)=0$ if and only if $\vec v=\vec 0$.
3. $p(\vec u+\vec v)\le p(\vec u)+p(\vec v)$, the triangle inequality.
4. $p(a\vec v)=\lvert a\rvert p(\vec v)$.

### Connection between norms and metrics

If $p$ is a norm, then $d(\vec x,\vec y)=p(\vec x-\vec y)$ is a metric: the distance between two vectors is the length of their difference.

Not every metric comes from a norm. An example (labeled "discrete norm" in the notes) is the discrete metric

$$
d(x,y)=\begin{cases}
0,&x=y,\\
1,&x\ne y.
\end{cases}
$$

This metric distinguishes only two outcomes, equality or inequality.

### The $p$-norm

For $\vec x=\langle x_1,x_2,\ldots,x_n\rangle$ and $1\le p<\infty$, define

$$
\lVert\vec x\rVert_p=\left(\sum_{i=1}^{n}\lvert x_i\rvert^p\right)^{1/p}.
$$

The common case $p=2$ gives the Euclidean norm, $\lVert\vec x\rVert_2=\sqrt{\sum_{i=1}^n\lvert x_i\rvert^2}$. Its associated distance can compare positions. For $p=1$, $\lVert\vec x\rVert_1=\sum_{i=1}^n\lvert x_i\rvert$. This norm suits errors in predictions of prices or other counted quantities.

### The infinity norm

$$
\lVert\vec x\rVert_\infty=\lim_{p\to\infty}\lVert\vec x\rVert_p
=\lim_{p\to\infty}\left(\sum_{i=1}^n\lvert x_i\rvert^p\right)^{1/p}.
$$

Let $\lvert x_m\rvert=\max_{1\le i\le n}\lvert x_i\rvert$. If $\vec x\ne\vec 0$, factor $\lvert x_m\rvert^p$ out of the sum.

$$
\lVert\vec x\rVert_p=\lvert x_m\rvert
\left(\sum_{i=1}^n\left\lvert\frac{x_i}{x_m}\right\rvert^p\right)^{1/p}.
$$

Each ratio has magnitude at most $1$, and at least one has magnitude $1$. The sum therefore lies between $1$ and $n$, so its $p$th root tends to $1$ even if several entries share the maximum. Thus $\lVert\vec x\rVert_\infty=\max_i\lvert x_i\rvert$, which also holds for the zero vector.

For example, $\lVert\langle 1,-2,-5,6,3\rangle\rVert_\infty=6$. The infinity norm measures the worst component. The $1$- and $2$-norms can grow as more entries of comparable size are included, while the infinity norm is determined by the largest magnitude. When the entries have very different sizes, the $2$-norm is dominated by the large ones and can be misleading.

### Relative errors

![[Kyle Kabasares - Mathematical Modeling - Prediction curve and observed values.png|**Fig. 2** A model curve and scattered observations. The vertical arrow illustrates their difference at one input.]]

The $2$-norm depends on the magnitudes of the entries. Relative errors account for differences in scale. With predictions $x_i$ and nonzero observations $y_i$, a relative error sum is

$$
d(\vec x,\vec y)=\sum_{i=1}^n\frac{\lvert x_i-y_i\rvert}{\lvert y_i\rvert}.
$$

This expression uses the observations as the reference scale. For positive entries, a logarithmic comparison is also possible:

$$
\sum_{i=1}^n\lvert\log x_i-\log y_i\rvert.
$$

(The handwriting puts the bars around each logarithm separately, $\sum(\lvert\log x_i\rvert-\lvert\log y_i\rvert)$, which can be negative. The form above is a nonnegative absolute log error.)

**Example: two forecasting models.** A homework compares two ways to predict the weather on a given date. Model 1 averages the temperature and rainfall from that date and nearby dates in the three preceding years. Model 2 averages the values from the same calendar date in each of the preceding ten years. A metric from this section then decides which model predicts better.

### Convergence rates and big-O notation

For a sequence $s_n$, the limit as $n\to\infty$ can be finite, can be $+\infty$ or $-\infty$ in the extended sense, or can fail to exist even in that sense. If $s_n\to+\infty$, then $1/s_n\to0$.

Let $a_n\to\alpha$ and $b_n\to 0$. If there is a constant $K>0$ and an integer $N$ such that $\lvert a_n-\alpha\rvert\le K\lvert b_n\rvert$ for all $n>N$, then $a_n-\alpha=O(b_n)$. The error is eventually bounded by a constant multiple of $\lvert b_n\rvert$.

To find the rate from data, choose axes on which the comparison sequence is a straight line:

| Shape | Plot |
| --- | --- |
| $b_n=n^p$ | Logarithmic scale on both axes |
| $b_n=e^{kn}$ | Logarithmic scale on the vertical axis |
| $b_n=\log n$ | Logarithmic scale on the horizontal axis |

For convergence to zero, the power and exponential cases use negative exponents.

**Power law.** Take $s_n=(3n^2+2n)/(n^2+2)$, which tends to $3$. To test for power-law convergence, model the deviation as $\lvert s_n-3\rvert\approx A/n^p$ with $A>0$. Taking logarithms gives

$$
\log\lvert s_n-3\rvert\approx\log A-p\log n.
$$

Set $y_n=\log\lvert s_n-3\rvert$, $x_n=\log n$, and $a=\log A$. The model $y_n=a-px_n$ is a line with intercept $a$ and slope $-p$. Here the deviation is exact:

$$
s_n-3=\frac{2n-6}{n^2+2}\approx\frac2n\quad(n\to\infty),
$$

so $s_n-3=O(n^{-1})$, with $p=1$ and $A=2$. The notes infer this rate because the log-log plots of $\lvert s_n-3\rvert$ and $n^{-1}$ are parallel for large $n$ (Fig. 2a).

```graph
bounds: [-0.62, 0.75, 3.35, -3.45]
height: 380
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-0.08, -3.2], [3.15, -3.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#444444', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-0.08, -3.2], [-0.08, 0.55]], att: {straightFirst: false, straightLast: false, strokeColor: '#444444', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [0, -3.32, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [1, -3.32, '10'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [2, -3.32, '100'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [3, -3.32, '1000'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.13, 0, '1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.13, -1, '0.1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.13, -2, '0.01'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.13, -3, '0.001'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[1, -3.2], [1, 0.55]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[2, -3.2], [2, 0.55]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[3, -3.2], [3, 0.55]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[-0.08, -1], [3.15, -1]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[-0.08, -2], [3.15, -2]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[-0.08, 0], [3.15, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#dddddd', strokeWidth: 1, fixed: true}},
  {type: line, def: [[0, 0.301], [3, -2.699]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2, dash: 2, fixed: true}},
  {type: curve, def: [[0.0, 0.301], [0.1249, -0.4771]], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[0.6021, 0.699, 0.7782, 0.8451, 0.9031, 0.9542, 1.0, 1.0792, 1.1461, 1.2041, 1.2553, 1.301, 1.3979, 1.4771, 1.5441, 1.6021, 1.699, 1.7782, 1.8451, 1.9031, 1.9542, 2.0, 2.0792, 2.1761, 2.301, 2.3979, 2.4771, 2.6021, 2.699, 2.7782, 2.8451, 2.9031, 2.9542, 3.0], [-0.9542, -0.8293, -0.8016, -0.8045, -0.8195, -0.8399, -0.8625, -0.9091, -0.9542, -0.9966, -1.0361, -1.0727, -1.1538, -1.2228, -1.2827, -1.3354, -1.4252, -1.4996, -1.5633, -1.6188, -1.668, -1.7123, -1.7892, -1.8839, -2.0066, -2.1022, -2.1805, -2.3043, -2.4006, -2.4793, -2.5459, -2.6037, -2.6547, -2.7003]], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: text, def: [1.55, -0.55, 'reference 2/n (slope −1)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51'}},
  {type: text, def: [1.05, -1.5, '|sₙ − 3|'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [0.5, -2.45, 's₃ = 3 exactly: no point at n = 3'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [3.1, -3.05, 'n'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'bottom'}}
]
```

**Fig. 2a** Log-log plot of $\lvert s_n-3\rvert$ for $s_n=(3n^2+2n)/(n^2+2)$ and $n=1$ to $1000$, with the reference line $2/n$ of slope $-1$. The deviation is exactly zero at $n=3$, so the plot has a gap there. For large $n$ the data lie on a line parallel to the reference, which shows $s_n-3=O(n^{-1})$.

**Exponential model.** For $s_n=L+Ce^{-\beta n}$ with $C>0$ and $\beta>0$,

$$
\log\lvert s_n-L\rvert=\log C-\beta n.
$$

The semilog plot uses $y_n=\log\lvert s_n-L\rvert$ and $x_n=n$. Its intercept is $\log C$ and its slope is $-\beta$.

**Logarithmic model.** For $s_n=L+\log(kn)$ with $k>0$ and $kn\ge 1$, set $y_n=\lvert s_n-L\rvert$ and $x_n=\log n$. Then

$$
y_n=\log k+x_n.
$$

## From walkers to PDEs

The second idea of this note is to represent a phenomenon with a discrete number of walkers that follow simple rules. Counting the walkers in each cell and letting the grid become fine gives a PDE. Three rules give three equations:

| Walker rule | Continuum equation |
| --- | --- |
| Every walker steps right by the same amount | Advection $f_t+\mechanical{c}f_x=0$ |
| Each walker steps left or right with probability $\tfrac12$ | Diffusion $C_t=\tfrac{\mechanical{D}}2C_{xx}$ |
| Steps to the right are slightly more likely | Advection–diffusion $C_t+\mechanical{U}C_x=\tfrac{\mechanical{D}}2C_{xx}$ |

![[Kyle Kabasares - Mathematical Modeling - Discrete walkers in a Monte Carlo model.png|**Fig. 3** Four dots represent individual walkers in the model.]]

### Deterministic walkers and advection

Discretize space with grid spacing $\mechanical{\Delta x}$ and take snapshots every $\mechanical{\Delta t}$. The model prescribes rules for each walker, which can include randomness. In this example each walker moves $3\mechanical{\Delta x}$ to the right at every time step.

![[Kyle Kabasares - Mathematical Modeling - Walker displacement after one time step.png|**Fig. 4** The black dots show two walkers before the step. The red dots show their positions at $t=\Delta t$.]]

Let $f(x,t)$ be the number of walkers in the cell from $x-\mechanical{\Delta x}/2$ to $x+\mechanical{\Delta x}/2$ at time $t$. After one step, the walkers in this cell are those that occupied the cell centered at $x-3\mechanical{\Delta x}$ at the previous time.

$$
f(x,t+\mechanical{\Delta t})
=f(x-3\mechanical{\Delta x},t)
=f(x-6\mechanical{\Delta x},t-\mechanical{\Delta t})=\cdots.
$$

Which space-time points $(x,t)$ have the same walker count as $(x_0,t_0)$ by this rule? The red points in the sketch lie on one line.

![[Kyle Kabasares - Mathematical Modeling - Walker trajectories in space and time.png|**Fig. 5** Points connected by the update rule lie on a straight line in the space-time diagram.]]

After an integer number $a$ of steps,

$$
f(x,t+a\mechanical{\Delta t})=f(x-3a\mechanical{\Delta x},t),\qquad
\mechanical{c}=\frac{3\mechanical{\Delta x}}{\mechanical{\Delta t}}.
$$

The speed $\mechanical{c}$ has dimensions of length divided by time. The walker count is constant along the line through $(x_0,t_0)$ given by

$$
x-x_0=\mechanical{c}(t-t_0),\qquad
x-\mechanical{c}t=x_0-\mechanical{c}t_0.
$$

Thus $f(x,t)=f(x_0,t_0)$ on this line. At $t_0=0$, $x_0=x-\mechanical{c}t$, so $f(x,t)=g(x-\mechanical{c}t)$, where $g$ is the initial configuration.

![[Kyle Kabasares - Mathematical Modeling - Walker count as a function of position.png|**Fig. 6** A sample profile shows the number of walkers as a function of position.]]

To get a differential equation, subtract $f(x,t)$ from the one-step update and divide by $\mechanical{\Delta t}$.

$$
\begin{aligned}
\frac{f(x,t+\mechanical{\Delta t})-f(x,t)}{\mechanical{\Delta t}}
&=\frac{f(x-3\mechanical{\Delta x},t)-f(x,t)}{\mechanical{\Delta t}}\\
&=\frac{f(x-3\mechanical{\Delta x},t)-f(x,t)}{-3\mechanical{\Delta x}}
\left(-\frac{3\mechanical{\Delta x}}{\mechanical{\Delta t}}\right).
\end{aligned}
$$

Take $\mechanical{\Delta x}\to0$ and $\mechanical{\Delta t}\to0$ with $\mechanical{c}=3\mechanical{\Delta x}/\mechanical{\Delta t}$ fixed. The two difference quotients become $f_t$ and $f_x$. For a differentiable continuum profile this gives the advection equation.

$$
\boxed{\frac{\partial f}{\partial t}+\mechanical{c}\frac{\partial f}{\partial x}=0.}
$$

### Characteristics and inflow data

At every step, a walker moves right by $\mechanical{c}\mechanical{\Delta t}$.

![[Kyle Kabasares - Mathematical Modeling - Single walker displacement at constant speed.png|**Fig. 7** One walker moves a distance $c\Delta t$ to the right in one time step.]]

Any differentiable profile of the form $f(x,t)=g(x-\mechanical{c}t)$ solves $f_t+\mechanical{c}f_x=0$. The chain rule gives

$$
f_t=-\mechanical{c}g'(x-\mechanical{c}t),\qquad
f_x=g'(x-\mechanical{c}t),
$$

so $f_t+\mechanical{c}f_x=0$. The initial condition is $g(x)=f(x,0)$: the initial profile moves to the right without changing shape.

![[Kyle Kabasares - Mathematical Modeling - Initial profile translated by advection.png|**Fig. 8** A sample initial profile and translated profiles at $t=1$ and $t=2$. The sketch marks sample values $1.62$, $1.55$, and $1.78$.]]

In a simulation, the initial values can be represented by walkers of weight $1/100$. On a domain that starts at $x=0$, rightward advection carries walkers away from the left end, so a left boundary condition must supply new ones.

![[Kyle Kabasares - Mathematical Modeling - Advection characteristics and left boundary.png|**Fig. 9** The walker count is constant along each line $x-ct=K$. The slope in the space-time diagram is $1/c$.]]

For rightward speed $\mechanical{c}>0$, prescribe $f(x,0)=g(x)$ for $0\le x\le 1$ and $f(0,t)=h(t)$ for $t>0$. This boundary information propagates to the right along the characteristic lines $x-\mechanical{c}t=K$. Along the characteristic through $(x,t)$, the value of $x-\mechanical{c}t$ is constant:

- If $x-\mechanical{c}t\ge0$, the characteristic meets the initial line at $x_0=x-\mechanical{c}t$.
- If $x-\mechanical{c}t<0$, it meets the left boundary at the time $t_1=t-x/\mechanical{c}$.

The solution on the given interval is

$$
f(x,t)=\begin{cases}
g(x-\mechanical{c}t),&x-\mechanical{c}t\ge 0,\\
h(t-x/\mechanical{c}),&x-\mechanical{c}t<0.
\end{cases}
$$

### Random walkers and diffusion

Now choose the direction at random. At each step, a walker moves one cell left with probability $1/2$ or one cell right with probability $1/2$.

![[Kyle Kabasares - Mathematical Modeling - Left and right steps of random walkers.png|**Fig. 10** Random walkers can move in either direction on the spatial grid.]]

Let $C(x,t)$ be the expected number of walkers in the cell from $x-\mechanical{\Delta x}/2$ to $x+\mechanical{\Delta x}/2$. The walkers entering this cell come from its left and right neighbors.

$$
C(x,t+\mechanical{\Delta t})
=\frac12 C(x-\mechanical{\Delta x},t)+\frac12 C(x+\mechanical{\Delta x},t).
$$

The difference equation is

$$
C(x,t+\mechanical{\Delta t})-C(x,t)
=\frac12\bigl[C(x-\mechanical{\Delta x},t)-2C(x,t)+C(x+\mechanical{\Delta x},t)\bigr].
$$

The bracket is a centered second difference. Divide by $\mechanical{\Delta t}$. A finite limit needs $(\mechanical{\Delta x})^2$ and $\mechanical{\Delta t}$ to shrink at the same rate, so set $(\mechanical{\Delta x})^2=\mechanical{D}\mechanical{\Delta t}$ for a positive constant $\mechanical{D}$:

$$
\frac{C(x,t+\mechanical{\Delta t})-C(x,t)}{\mechanical{\Delta t}}
=\frac{\mechanical{D}}{2}
\frac{C(x-\mechanical{\Delta x},t)-2C(x,t)+C(x+\mechanical{\Delta x},t)}
{(\mechanical{\Delta x})^2}.
$$

Let $\mechanical{\Delta x}$ and $\mechanical{\Delta t}$ tend to zero with $\mechanical{D}$ fixed. The centered second difference tends to $C_{xx}$ for a smooth profile, giving the heat (diffusion) equation

$$
\boxed{C_t=\frac{\mechanical{D}}2C_{xx}.}
$$

The scaling $(\mechanical{\Delta x})^2\propto\mechanical{\Delta t}$ is the signature of diffusion: after $n$ random steps a walker is typically $\sqrt n\,\mechanical{\Delta x}$ from its start, not $n\,\mechanical{\Delta x}$.

### The fundamental solution

![[Kyle Kabasares - Mathematical Modeling - Symmetric random walk step.png|**Fig. 11** A walker steps by $\Delta x$ to either side with equal probability.]]

The fundamental solution for the diffusion equation on the line, which describes walkers that all start at $x=0$, is

$$
f(x,t)=\frac{e^{-x^2/(2\mechanical{D}t)}}{\sqrt{2\pi\mechanical{D}t}},\qquad t>0.
$$

This is a Gaussian with mean $\mu=0$ and variance $\sigma^2=\mechanical{D}t$. The general Gaussian density is

$$
G(x)=\frac{e^{-(x-\mu)^2/(2\sigma^2)}}{\sqrt{2\pi\sigma^2}}.
$$

![[Kyle Kabasares - Mathematical Modeling - Gaussian heat kernel and its width.png|**Fig. 12** A Gaussian profile with its mean $\mu$ and a width marked $\sigma$.]]

### Properties of the fundamental solution

1. It satisfies $f_t=(\mechanical{D}/2)f_{xx}$ for $t>0$.
2. For each $t>0$, $\lim_{\lvert x\rvert\to\infty}f(x,t)=0$.
3. For each $t>0$, $\int_{-\infty}^{\infty}f(x,t)\,dx=1$. The total amount of walkers over the full domain is constant.
4. As $t\to0^+$, $f(x,t)\to\delta(x)$ in the sense of distributions. Pointwise, the Gaussian tends to zero for $x\ne0$ and grows without bound at $x=0$.
5. The mean square displacement is

   $$
   \int_{-\infty}^{\infty}x^2f(x,t)\,dx=\mechanical{D}t.
   $$

   Its square root $\sqrt{\mechanical{D}t}$ is the root mean square distance from the origin, called the average distance in the notes.

For initial data $g(x)$, sum the contributions of fundamental solutions centered at each initial position $x_0$.

$$
M(x,t)=\int_{-\infty}^{\infty}g(x_0)
\frac{e^{-(x-x_0)^2/(2\mechanical{D}t)}}{\sqrt{2\pi\mechanical{D}t}}\,dx_0.
$$

The superposition uses the linearity of the diffusion equation. In the walker model this holds because the walkers move independently of each other.

### Boundary conditions

- **Type I.** Prescribe $N$ walkers at the boundary.
- **Type II.** Reflecting boundary. The walkers cannot leave through it, so the net flux is zero.
- **Type III.** Periodic boundary.

**Type II: zero flux at a reflecting boundary.** In the discrete representation at $x=L$, balance the expected number of walkers leaving and entering.

$$
\underbrace{\tfrac12 C(L-\mechanical{\Delta x}/2,t)}_{\text{expected count leaving}}
=\underbrace{\tfrac12 C(L+\mechanical{\Delta x}/2,t)}_{\text{expected count entering}}.
$$

The exterior value is the reflected value in this representation. In the continuum limit the difference of the two values divided by $\mechanical{\Delta x}$ becomes a derivative, and the balance gives

$$
\left.\frac{\partial C}{\partial x}\right|_{x=L}=0.
$$

With flux defined as positive in the $+x$ direction, the diffusive flux is $-(\mechanical{D}/2)C_x$, so this is the zero-flux condition. (The notes write the gradient term $(\mechanical{D}/2)C_x$; either sign convention gives the same condition.)

### Updating a walker array

A simulation stores the number of walkers at each node. One sample array starts with counts $[0,2,0,0]$. Keep separate counts for walkers assigned to move left or right.

![[Kyle Kabasares - Mathematical Modeling - Walker counts and direction arrays.png|**Fig. 13** A sample walker array and the scratch layout for recording movement directions.]]

For each node $i$, flip a coin for each walker to choose its direction. Record the outcome in the corresponding direction array. Then update node $i$ with the walkers arriving from its two neighbors.

$$
\operatorname{new}(i)=\operatorname{right}(i-1)+\operatorname{left}(i+1).
$$

The scratch arrays read left $[2,3,4,0,1]$, right $[1,2,1,3,0,1]$, and new $[1,4,2,1,1]$. The sketch preserves their original alignment.

![[Kyle Kabasares - Mathematical Modeling - Left right and updated walker counts.png|**Fig. 14** Scratch arrays labeled left, right, and new for the walker update.]]

### Biased random walkers and advection–diffusion

Introduce a bias $z>0$. The probability of moving right is $\tfrac12+z$ and the probability of moving left is $\tfrac12-z$, with $z\le\tfrac12$ so that both are valid probabilities.

![[Kyle Kabasares - Mathematical Modeling - Probabilities of biased random walk steps.png|**Fig. 15** The rightward step is more likely than the leftward step by $2z$.]]

![[Kyle Kabasares - Mathematical Modeling - Biased random walk with equal step lengths.png|**Fig. 16** The walker steps by the same distance in either direction, with a rightward bias $0<z<1/2$.]]

Track the expected count $C(x,t)$. Walkers entering from the left must move right, and those entering from the right must move left.

$$
C(x,t+\mechanical{\Delta t})
=\left(\tfrac12+z\right)C(x-\mechanical{\Delta x},t)
+\left(\tfrac12-z\right)C(x+\mechanical{\Delta x},t).
$$

(A scratch line swaps the two weights. The update above follows the stated step probabilities.) Subtract $C(x,t)$, divide by $\mechanical{\Delta t}$, and group the terms.

$$
\begin{aligned}
\frac{C(x,t+\mechanical{\Delta t})-C(x,t)}{\mechanical{\Delta t}}
&=\frac{C(x-\mechanical{\Delta x},t)-2C(x,t)+C(x+\mechanical{\Delta x},t)}
{2\mechanical{\Delta t}}\\
&\quad+z\frac{C(x-\mechanical{\Delta x},t)-C(x+\mechanical{\Delta x},t)}
{\mechanical{\Delta t}}.
\end{aligned}
$$

Set $\mechanical{D}\mechanical{\Delta t}=(\mechanical{\Delta x})^2$ for constant $\mechanical{D}$. In the continuum limit the first term tends to $(\mechanical{D}/2)C_{xx}$, as before. The second term takes the form

$$
\mechanical{D}z\frac{C(x-\mechanical{\Delta x},t)-C(x+\mechanical{\Delta x},t)}
{(\mechanical{\Delta x})^2}.
$$

To see how this term scales, expand $C(x+\mechanical{\Delta x},t)$ and $C(x-\mechanical{\Delta x},t)$ about $x$:

$$
C(x\pm\mechanical{\Delta x},t)
=C(x,t)\pm\mechanical{\Delta x}\,C_x(x,t)
+\frac{(\mechanical{\Delta x})^2}{2}C_{xx}(x,t)+O((\mechanical{\Delta x})^3).
$$

In the difference $C(x-\mechanical{\Delta x},t)-C(x+\mechanical{\Delta x},t)$ the constant and quadratic terms cancel. Multiplication by $\mechanical{D}z/(\mechanical{\Delta x})^2$ gives

$$
-\frac{2\mechanical{D}z}{\mechanical{\Delta x}}C_x
+\mechanical{D}z\,O(\mechanical{\Delta x}).
$$

A fixed bias $z$ would make this term blow up as $\mechanical{\Delta x}\to0$. To obtain a finite nonzero drift in the continuum limit, let the bias shrink with $\mechanical{\Delta x}$ and keep $2\mechanical{D}z/\mechanical{\Delta x}=\mechanical{U}$ constant. Equivalently,

$$
z=\frac{\mechanical{U}\mechanical{\Delta x}}{2\mechanical{D}}
=\frac{\mechanical{U}\sqrt{\mechanical{\Delta t}}}{2\sqrt{\mechanical{D}}}.
$$

The drift velocity has a simple meaning: the mean step per time step is $(\tfrac12+z)\mechanical{\Delta x}-(\tfrac12-z)\mechanical{\Delta x}=2z\mechanical{\Delta x}$, so the mean velocity is $2z\mechanical{\Delta x}/\mechanical{\Delta t}=2\mechanical{D}z/\mechanical{\Delta x}=\mechanical{U}$. The resulting advection–diffusion equation is

$$
\boxed{C_t+\mechanical{U}C_x=\frac{\mechanical{D}}2 C_{xx},}
$$

where $\mechanical{U}$ is a velocity. (The handwritten review calls the bias constant; the derivation above keeps the velocity constant as the bias shrinks.)

### Moving coordinate

Set $y=x-\mechanical{U}t$ and $\tau=t$, a coordinate that moves with the drift. Write $C(x,t)=\widetilde C(y,\tau)$ to distinguish the original and transformed profiles.

![[Kyle Kabasares - Mathematical Modeling - Chain rule dependencies for a moving coordinate.png|**Fig. 17** The chain-rule sketch connects the profile to the transformed coordinates and then to position and time.]]

By the chain rule,

$$
\begin{aligned}
C_t&=\widetilde C_y y_t+\widetilde C_\tau\tau_t
=-\mechanical{U}\widetilde C_y+\widetilde C_\tau,\\
C_x&=\widetilde C_y y_x+\widetilde C_\tau\tau_x=\widetilde C_y,\\
C_{xx}&=\widetilde C_{yy}.
\end{aligned}
$$

Substitution leaves $\widetilde C_\tau=(\mechanical{D}/2)\widetilde C_{yy}$: in the moving frame, only diffusion remains. Its fundamental solution and the corresponding solution in the original coordinates are

$$
\widetilde C(y,\tau)=\frac{e^{-y^2/(2\mechanical{D}\tau)}}{\sqrt{2\pi\mechanical{D}\tau}},
\qquad
C(x,t)=\frac{e^{-(x-\mechanical{U}t)^2/(2\mechanical{D}t)}}{\sqrt{2\pi\mechanical{D}t}}.
$$

The advection–diffusion kernel starts at $\delta(x)$ at $t=0$. Its center moves to $x=\mechanical{U}t$, and its peak height decreases in proportion to $1/\sqrt{t}$ as the profile spreads.

![[Kyle Kabasares - Mathematical Modeling - Gaussian profile spreading and drifting right.png|**Fig. 18** The initial point source and the spreading profiles at $t=1$ and $t=2$. The dotted curve marks the decrease in peak height.]]

```graph
bounds: [-2.4, 0.92, 6.3, -0.09]
height: 340
width: 680
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:exp(-((x-0.25)**2)/(2*0.25))/sqrt(2*PI*0.25), -2, 6], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:exp(-((x-1)**2)/2)/sqrt(2*PI), -2, 6], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:exp(-((x-2)**2)/4)/sqrt(4*PI), -2, 6], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:1/sqrt(2*PI*x), 0.2, 4.5], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2}},
  {type: text, def: [0.62, 0.84, 't = 0.25'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51'}},
  {type: text, def: [1.3, 0.42, 't = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [2.35, 0.3, 't = 2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [3.4, 0.6, 'dashed: peak height at x = Ut'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#666666'}},
  {type: text, def: [6.2, -0.02, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.1, 0.9, 'C'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 18a** The advection–diffusion kernel $C=e^{-(x-\mechanical{U}t)^2/(2\mechanical{D}t)}/\sqrt{2\pi\mechanical{D}t}$ for $\mechanical{U}=1$ and $\mechanical{D}=1$ at $t=0.25$, $1$, and $2$. The center moves with the drift to $x=\mechanical{U}t$, the width grows like $\sqrt{\mechanical{D}t}$, and the area stays $1$. The dashed curve through the peaks falls like $1/\sqrt t$.

```manim
const { Axes, Rectangle, Text, VGroup, FadeIn, Create, ValueTracker, linear } = manim;

// 300 walkers on a grid with dx = 1, dt = 1, so D = dx^2/dt = 1. Bins of width 2 (walkers have the parity of the step count).
let seed = 12345;
const rand = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const N = 300, nMax = 100;
const axes = new Axes({ xRange: [-40, 60, 10], yRange: [0, 80, 20], xLength: 11, yLength: 4.6,
  axisConfig: { includeNumbers: true, decimalPlaces: 0 } }).shift([0, -0.9, 0]);
scene.add(axes);

let pos = new Array(N).fill(0), steps = 0, z = 0;
const stepAll = () => { for (let i = 0; i < N; i++) pos[i] += rand() < 0.5 + z ? 1 : -1; steps++; };
const bars = () => {
  const counts = {};
  for (const p of pos) { const b = Math.floor((p + 1) / 2); counts[b] = (counts[b] || 0) + 1; }
  const rects = [];
  for (const k in counts) {
    const x0 = 2 * k - 1, h = Math.min(counts[k], 80);
    if (x0 < -40 || x0 + 2 > 60) continue;
    const p0 = axes.c2p(x0, 0), p1 = axes.c2p(x0 + 2, h);
    rects.push(new Rectangle({ width: (p1[0] - p0[0]) * 0.9, height: Math.max(p1[1] - p0[1], 0.01), color: '#58c4dd', fillOpacity: 0.6, strokeWidth: 1 })
      .moveTo([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]));
  }
  return new VGroup(...rects);
};
// Expected count per bin of width 2: N * 2 * Gaussian with mean U n = 2 z n and variance D n (1 - 4 z^2).
const gauss = () => {
  const n = Math.max(steps, 1), m = 2 * z * n, v = n * (1 - 4 * z * z);
  return axes.plot((x) => Math.min(2 * N * Math.exp(-((x - m) ** 2) / (2 * v)) / Math.sqrt(2 * Math.PI * v), 80),
    { xRange: [-40, 60], numSamples: 300, color: '#fc6255', strokeWidth: 3 });
};
const label = () => new Text({ text: (z === 0 ? 'unbiased walk' : 'biased walk, z = 0.1') + ':  n = ' + steps + ' steps', fontSize: 26 }).moveTo([0, 3.2, 0]);
const key = new Text({ text: 'bars: walkers per 2 cells    red: N·2·C(x, n) with D = Δx²/Δt, U = 2Dz/Δx', fontSize: 20 }).moveTo([0, 2.65, 0]);

let parts = [bars(), gauss(), label()];
scene.add(...parts);
await scene.play(new FadeIn(key));
const tr = new ValueTracker(0);
const redraw = () => {
  while (steps < Math.floor(tr.getValue())) stepAll();
  scene.remove(...parts);
  parts = [bars(), gauss(), label()];
  scene.add(...parts);
};
axes.addUpdater(redraw);
await scene.play(tr.animateTo(nMax, { duration: 7, rateFunc: linear }));
axes.clearUpdaters();
redraw();
await scene.wait(1);

// Restart with a bias: the cloud drifts by 2 z n and still spreads like sqrt(n).
pos = new Array(N).fill(0); steps = 0; z = 0.1;
tr.setValue(0);
redraw();
axes.addUpdater(redraw);
await scene.play(tr.animateTo(nMax, { duration: 7, rateFunc: linear }));
axes.clearUpdaters();
redraw();
await scene.wait(1);
```

**Fig. 18b** Simulation of $300$ walkers with $\mechanical{\Delta x}=\mechanical{\Delta t}=1$, so $\mechanical{D}=(\mechanical{\Delta x})^2/\mechanical{\Delta t}=1$. First each step goes left or right with probability $\tfrac12$: the histogram spreads like a Gaussian of variance $\mechanical{D}t$ (red). Then the walkers restart with bias $z=0.1$: the cloud also drifts with $\mechanical{U}=2\mechanical{D}z/\mechanical{\Delta x}=0.2$ cells per step, so its center reaches $x=20$ after $100$ steps. Bars that exceed the axis are cut at $80$.

### Possible extensions to random walks

- Let walkers stay in place.
- Let the bias depend on position or time.
- Use different types of walkers or allow motion in higher dimensions.
- Give walkers an orientation or another property, such as energy.
- Let walkers multiply, break up, or merge.
- Let walkers interact and slow down or speed up.
- Make step lengths and step frequencies random.
- Let walkers stick to each other or to a location.
- Use self-avoiding random walks.

## Diffusion-limited aggregates and fractal dimension

Diffusion-limited aggregation models the growth of an object from material that is also diffusing. Crystal growth and the formation of dust bunnies are examples. T. A. Witten and L. M. Sander introduced the model in 1981. (The notes give Witten and the year 1978.)

### Growth of a diffusion-limited aggregate

The first sketch shows a water droplet undergoing Brownian motion near a growing cluster. The dark square marks the starting seed of the cluster.

![[Kyle Kabasares - Mathematical Modeling - Brownian path toward an aggregate.png|**Fig. 19** A droplet follows a Brownian path toward the aggregate.]]

In the setup labeled "1D," pick a random horizontal coordinate $x$ and start a random walker there. The walker moves until it touches the cluster and then sticks. The seed lies on the lower line.

![[Kyle Kabasares - Mathematical Modeling - Random walker approaching a seed on a line.png|**Fig. 20** A walker starts above the line and reaches the seed.]]

The typical result is a branching cluster. Tips that stick out catch arriving walkers first, so they grow faster than the gaps between them.

![[Kyle Kabasares - Mathematical Modeling - Branching aggregate growing from a line.png|**Fig. 21** The aggregate grows outward in branches from its seed.]]

Diffusion-limited aggregates are self-similar fractal objects. The sketch shows a smaller branch resembling the larger branching pattern when magnified.

![[Kyle Kabasares - Mathematical Modeling - Self-similarity in a magnified aggregate branch.png|**Fig. 22** Magnification of part of a branch reveals a similar pattern at a smaller scale.]]

### Measuring dimension

Cover the object with regular shapes of size $L$, such as squares of side $L$, and count the number $N$ used. Study how $N$ depends on $L$ as $L\to0$.

![[Kyle Kabasares - Mathematical Modeling - Square cell for box counting.png|**Fig. 23** A square of side $L$ serves as one covering cell.]]

For ordinary objects the count grows like a power of $1/L$: a line segment needs $N\propto L^{-1}$ squares, and a filled region needs $N\propto L^{-2}$. The exponent is the dimension. For an object with $N\approx kL^{-d}$, the **box-counting dimension** is

$$
d=\lim_{L\to0}\frac{\log N(L)}{\log(1/L)}.
$$

In practice, plot $\log N$ against $\log(1/L)$ and read $d$ as the slope, as in the log-log fits above. A two-dimensional diffusion-limited aggregate has $d\approx1.71$: it is more than a curve ($d=1$) but does not fill the plane ($d=2$).

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $x$, $t$ | $\unit{m}$, $\unit{s}$ | Position and time | Independent variables of the walker counts and the continuum equations. |
| $\mechanical{\Delta x}$ | $\unit{m}$ | Grid spacing | Width of a spatial cell in the walker model. |
| $\mechanical{\Delta t}$ | $\unit{s}$ | Time step | Interval between snapshots of the walker model. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Advection speed | Displacement of a walker divided by the elapsed time. |
| $\mechanical{D}$ | $\unit{m^2\,s^{-1}}$ | Variance growth rate | The ratio $(\mechanical{\Delta x})^2/\mechanical{\Delta t}$ and twice the coefficient in the diffusion equation. |
| $\mechanical{U}$ | $\unit{m\,s^{-1}}$ | Drift velocity | Continuum advection velocity produced by the scaled random-walk bias. |
| $f$ | 1 | Walker count | Number of walkers in a cell, and the fundamental solution of the diffusion equation per unit length. |
| $g$, $h$ | 1 | Initial and inflow data | Walker count at $t=0$ and at the left boundary $x=0$. |
| $C$, $\widetilde C$ | 1 | Expected walker count | Expected number of walkers in a cell, in the original and in the moving coordinates. |
| $z$ | 1 | Bias | Excess probability of a step to the right. |
| $y$, $\tau$ | $\unit{m}$, $\unit{s}$ | Moving coordinates | Position $y=x-\mechanical{U}t$ relative to the drift and the time $\tau=t$. |
| $\mu$, $\sigma$ | $\unit{m}$ | Gaussian mean and width | Center and standard deviation of the Gaussian profile. |
| $L$, $N$ | $\unit{m}$, 1 | Box size and box count | Side of a covering cell and the number of cells used to measure the dimension. |
| $d$ | 1 | Box-counting dimension | Exponent in the power law $N\propto L^{-d}$. |

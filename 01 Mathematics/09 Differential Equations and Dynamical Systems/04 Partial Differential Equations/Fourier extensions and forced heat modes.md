---
title: "Fourier extensions and forced heat modes"
---

> [!TLDR]
> Extend a function on $[0,L]$ evenly or oddly to choose a cosine or sine Fourier basis, then solve heat problems by expanding in these modes. Each mode decays at its own rate, and a steady profile removes sources and nonzero end temperatures.

## Fourier series

Separation of variables for the heat equation gives one solution for each spatial eigenfunction. To match an arbitrary initial temperature, write the initial profile as a sum of these eigenfunctions. On $[-L,L]$ with periodic conditions, the eigenfunctions are cosines and sines, and the sum is a **Fourier series**:

$$
f(x)=a_0+\sum_{n=1}^{\infty}a_n\cos\left(\frac{n\pi x}{L}\right)
+\sum_{n=1}^{\infty}b_n\sin\left(\frac{n\pi x}{L}\right).
$$

This raises three questions. Does the series converge? If it converges, does it converge to $f$? Does the resulting infinite series for $u$ solve the PDE? The sections below answer them in this order.

### Piecewise smooth functions

A function is **piecewise smooth** when $f$ and $f'$ are continuous on each of finitely many pieces of its domain and have finite one-sided limits at the joins. The sketches show what can occur where the pieces meet.

![[Kyle Kabasares - Partial Differential Equations - Jump in a piecewise smooth function.png|**Fig. 13** The function approaches two different values on the two sides of $x_0$.]]

![[Kyle Kabasares - Partial Differential Equations - Piecewise smooth function with a kink.png|**Fig. 14** A kink at $x_1$ interrupts continuity of the slope. The sketch also shows jumps between other pieces.]]

For $f(x)=x^{1/3}$, the derivative is $f'(x)=\tfrac13 x^{-2/3}=1/(3x^{2/3})$ for $x\ne0$. It is unbounded at zero, so this example fails the piecewise-smooth condition on an interval containing zero.

![[Kyle Kabasares - Partial Differential Equations - Cube root with an unbounded derivative.png|**Fig. 15** The cube-root curve has a vertical tangent at the origin.]]

### Periodic extension and coefficients

Every term of the series has period $2L$, so the series is periodic with period $2L$. The original function need only be given on the base interval $[-L,L]$; the series then describes its **periodic extension**. For example, repeat $f(x)=\tfrac32 x$ from the interior of $[-L,L]$ to form a sawtooth with jumps at the joins.

![[Kyle Kabasares - Partial Differential Equations - Sawtooth periodic extension of a linear function.png|**Fig. 16** The line rises from $-3L/2$ to $3L/2$ on each period of length $2L$.]]

The Fourier coefficients on $[-L,L]$ follow from orthogonality: multiply the series by $1$, $\cos(m\pi x/L)$, or $\sin(m\pi x/L)$ and integrate over $[-L,L]$. Only one term survives each time:

$$
\begin{aligned}
a_0&=\frac{1}{2L}\int_{-L}^L f(x)\,dx,\\
a_n&=\frac1L\int_{-L}^L f(x)\cos(n\pi x/L)\,dx,\\
b_n&=\frac1L\int_{-L}^L f(x)\sin(n\pi x/L)\,dx,\qquad n\ge1.
\end{aligned}
$$

The coefficient $a_0$ is the mean value of $f$ over one period. It requires that $\int_{-L}^L f(x)\,dx$ exist and be finite.

As a short example, $f(x)=x^3$ on $[-1,1]$ is odd, so all $a_n$ vanish, and $b_n=2\int_0^1x^3\sin(n\pi x)\,dx=2(-1)^{n+1}(n^2\pi^2-6)/(n^3\pi^3)$.

### Fourier series convergence theorem

If $f$ is piecewise smooth on $[-L,L]$, its Fourier series converges to the value of its $2L$-periodic extension $f_{\mathrm{per}}$ wherever that extension is continuous. At a jump, it converges to the mean of the two one-sided limits,

$$
\frac{f_{\mathrm{per}}(x^+)+f_{\mathrm{per}}(x^-)}2.
$$

In the interior, the limit is $f(x)$ at continuity points. At either endpoint the two limits come from opposite ends of the base interval, giving $(f(-L^+)+f(L^-))/2$. (The handwritten endpoint line has a minus sign between the limits. The theorem uses their sum.)

To sketch the Fourier series limit:

1. Draw $f$ on the base interval.
2. Extend it periodically.
3. Mark the mean of the one-sided limits at each jump with a cross.

### Fourier series of a step

On $[-L,L]$, let $f(x)=0$ for $x\le L/2$ and $f(x)=1$ for $x>L/2$.

![[Kyle Kabasares - Partial Differential Equations - Step function on its base interval.png|**Fig. 17** The value is zero at $x=L/2$ and jumps to one immediately to its right.]]

![[Kyle Kabasares - Partial Differential Equations - Periodic extension of the step function.png|**Fig. 18** The nonzero segment repeats every $2L$. The sketch shows the next copy between $5L/2$ and $3L$.]]

By the convergence theorem, the Fourier series has the following limit on the base interval.

$$
\begin{cases}
\frac12 & x=-L,\\
0 & -L<x<L/2,\\
\frac12 & x=L/2,\\
1 & L/2<x<L,\\
\frac12 & x=L.
\end{cases}
$$

The coefficients need only integrals over $(L/2,L)$, where $f=1$:

$$
a_0=\frac{1}{2L}\cdot\frac L2=\frac14,\qquad
a_n=\frac1L\int_{L/2}^L\cos\frac{n\pi x}{L}\,dx=-\frac{\sin(n\pi/2)}{n\pi},\qquad
b_n=\frac1L\int_{L/2}^L\sin\frac{n\pi x}{L}\,dx=\frac{\cos(n\pi/2)-\cos(n\pi)}{n\pi}.
$$

The mean $a_0=\tfrac14$ is the fraction of the period on which $f=1$. Check at $x=L/2$: the series must give $\tfrac12$.

### Heat flow on a ring with this step

For $\partial_t\thermal{u}=\thermal{k}\partial_x^2\thermal{u}$ on $[-L,L]$, impose the periodic conditions $\thermal{u}(-L,t)=\thermal{u}(L,t)$ and $\partial_x\thermal{u}(-L,t)=\partial_x\thermal{u}(L,t)$ for $t>0$. These conditions describe a thin ring of circumference $2L$. Take the step above as the initial profile. Each Fourier mode decays independently:

$$
\thermal{u}(x,t)=a_0+\sum_{n=1}^{\infty}
e^{-\thermal{k}(n\pi/L)^2t}\bigl[a_n\cos(n\pi x/L)+b_n\sin(n\pi x/L)\bigr].
$$

The exponent is negative because the heat modes decay. (The handwritten exponent places the negative sign inside the square.) The coefficients are those of the step: $a_0=\tfrac14$, $a_n=-\sin(n\pi/2)/(n\pi)$, $b_n=(\cos(n\pi/2)-\cos n\pi)/(n\pi)$. As $t\to\infty$, the temperature tends to the mean $\tfrac14$: no heat leaves the ring, so it spreads evenly.

## Fourier sine series and odd extension

### Odd functions and sine coefficients

If $f$ is odd, $f(-x)=-f(x)$. Since $\sin(-x)=-\sin x$, the product $f(x)\sin(n\pi x/L)$ is even, and $f(x)\cos(n\pi x/L)$ is odd. Thus all $a_n$ vanish and

$$
b_n=\frac1L\int_{-L}^L f(x)\sin(n\pi x/L)\,dx
=\frac2L\int_0^L f(x)\sin(n\pi x/L)\,dx.
$$

### Odd extension of a function on $[0,L]$

For a function given only on $[0,L]$, form the **odd extension** by taking $-f(-x)$ on $(-L,0)$ and zero at the origin. If this extension is piecewise smooth, the Fourier theorem gives the sine series $f(x)\sim\sum_{n=1}^\infty B_n\sin(n\pi x/L)$ on $[0,L]$, with the one-sided average at jumps.

![[Kyle Kabasares - Partial Differential Equations - Odd extension by reflection through the origin.png|**Fig. 19** The dashed left half of the sketch is obtained from the right half by changing the signs of both coordinates.]]

To sketch the sine-series limit:

1. Draw $f$ on $[0,L]$.
2. Extend it oddly to $[-L,L]$.
3. Repeat with period $2L$.
4. Mark the average of the limits at each jump with a cross.

Every sine term is zero at $x=0$ and $x=L$. Thus the sine series is the natural basis for a rod whose ends are held at zero temperature.

### Example: the constant $100$

The example asks for the sine series of $f(x)=100$ on $[0,L]$. The sketching steps give the following.

![[Kyle Kabasares - Partial Differential Equations - Odd extension of the constant one hundred.png|**Fig. 20** The odd extension is $-100$ on $(-L,0)$ and $100$ on $(0,L)$.]]

![[Kyle Kabasares - Partial Differential Equations - Periodic square wave from the odd extension.png|**Fig. 21** The odd periodic extension alternates between $100$ and $-100$. At each jump, the crosses mark the sine series limit of zero.]]

The sine series is $100$ for $0<x<L$ and zero at $x=0,L$. Its coefficients are

$$
B_n=\frac{200}{L}\int_0^L\sin(n\pi x/L)\,dx
=\frac{200}{n\pi}\bigl(1-(-1)^n\bigr)
=\begin{cases}
0 & n\text{ even},\\
400/(n\pi) & n\text{ odd}.
\end{cases}
$$

(The middle handwritten expression keeps $200/L$. Evaluating the integral gives $200/(n\pi)$, which agrees with the final case split.)

```graph
bounds: [-1.2, 205, 2.2, -150]
height: 420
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
  {type: curve, def: [[-1, 0, 0, 1, 1, 2], [-100, -100, 100, 100, -100, -100]], att: {strokeColor: '#222222', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: [f:127.323954*sin(1*PI*x), -1, 2], att: {strokeColor: '#9bbcf0', strokeWidth: 2}},
  {type: functiongraph, def: [f:127.323954*sin(1*PI*x)+42.441318*sin(3*PI*x)+25.464791*sin(5*PI*x), -1, 2], att: {strokeColor: '#2a9d8f', strokeWidth: 2}},
  {type: functiongraph, def: [f:127.323954*sin(1*PI*x)+42.441318*sin(3*PI*x)+25.464791*sin(5*PI*x)+18.189136*sin(7*PI*x)+14.147106*sin(9*PI*x)+11.574905*sin(11*PI*x)+9.79415*sin(13*PI*x)+8.488264*sin(15*PI*x)+7.489644*sin(17*PI*x)+6.701261*sin(19*PI*x)+6.063045*sin(21*PI*x)+5.535824*sin(23*PI*x)+5.092958*sin(25*PI*x), -1, 2], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: point, def: [-1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [2, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: line, def: [[0.08, 190], [0.23, 190]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [0.26, 190, 'odd periodic extension of f = 100'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.08, 165], [0.23, 165]], att: {straightFirst: false, straightLast: false, strokeColor: '#9bbcf0', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.26, 165, 'N = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.6, 165], [0.75, 165]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.78, 165, 'N = 5'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[1.12, 165], [1.27, 165]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [1.3, 165, 'N = 25'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.5, -60, 'red dots: value 0 at jumps'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#d1495b'}},
  {type: text, def: [2.1, -12, 'x/L'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}}
]
```

**Fig. 21a** Partial sums $\sum_{n\ \mathrm{odd}\le N}\frac{400}{n\pi}\sin(n\pi x/L)$ for $N=1,5,25$ on $[-L,2L]$ with the odd square wave. Every partial sum is zero at the jumps $x=0,\pm L,2L$. Near each jump the sums overshoot by about $9\,\%$ of the jump height (here up to about $118$), and this overshoot does not shrink as $N$ grows (Gibbs phenomenon).

### Heat flow with zero end temperatures

For $\partial_t\thermal{u}=\thermal{k}\partial_x^2\thermal{u}$ with $\thermal{u}(0,t)=\thermal{u}(L,t)=0$ and initial profile $\thermal{f}(x)$, separation of variables gives

$$
\thermal{u}(x,t)=\sum_{n=1}^\infty B_n\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t},
\qquad
B_n=\frac2L\int_0^L\thermal{f}(x)\sin(n\pi x/L)\,dx.
\tag{1}
$$

The sine eigenfunctions satisfy the zero Dirichlet conditions, and the sine series reproduces the initial profile at interior continuity points. For $\thermal{f}=100$, insert $B_n=400/(n\pi)$ for odd $n$.

Mode $n$ decays with rate $\thermal{k}(n\pi/L)^2$, which grows like $n^2$. The third mode decays nine times faster than the first. Thus the Gibbs ripples of the initial square profile, which consist of high modes, vanish almost at once, and the profile soon looks like the single first mode $\frac{400}{\pi}e^{-\thermal{k}\pi^2t/L^2}\sin(\pi x/L)$.

```manim
const { Axes, Text, FadeIn, Create, ValueTracker, linear } = manim;

// u(x,t) = sum over odd n of (400/(n pi)) exp(-k (n pi)^2 t) sin(n pi x), with k = 1 and L = 1.
const axes = new Axes({
  xRange: [0, 1, 0.25], yRange: [0, 140, 20], xLength: 9, yLength: 5,
  axisConfig: { includeNumbers: true, decimalPlaces: 2 },
  yAxisConfig: { decimalPlaces: 0 },
}).shift([0, -0.4, 0]);
const u = (x, t) => {
  let s = 0;
  for (let n = 1; n <= 151; n += 2) s += 400 / (n * Math.PI) * Math.exp(-n * n * Math.PI * Math.PI * t) * Math.sin(n * Math.PI * x);
  return s;
};
const mode1 = (x, t) => 400 / Math.PI * Math.exp(-Math.PI * Math.PI * t) * Math.sin(Math.PI * x);
const tOf = (s) => 0.15 * s * s * s;   // slow start, so the fast early decay is visible

const xLab = new Text({ text: 'x / L', fontSize: 24 }).moveTo([4.9, -3.5, 0]);
const key1 = new Text({ text: 'blue: full series u(x, t)', fontSize: 22, color: '#58c4dd' }).moveTo([2.6, 3.3, 0]);
const key2 = new Text({ text: 'orange: first mode only', fontSize: 22, color: '#f59e0b' }).moveTo([2.6, 2.85, 0]);
scene.add(axes, xLab);

const tr = new ValueTracker(0);
const curve = axes.plot((x) => u(x, 0), { xRange: [0, 1], numSamples: 500, color: '#58c4dd', strokeWidth: 4 });
const first = axes.plot((x) => mode1(x, 0), { xRange: [0, 1], numSamples: 120, color: '#f59e0b', strokeWidth: 2 });
const makeLabel = (t) => new Text({ text: 'k t / L² = ' + t.toFixed(3), fontSize: 26 }).moveTo([-2.6, 3.3, 0]);
let label = makeLabel(0);

await scene.play(new Create(curve, { duration: 1.5 }), new FadeIn(label), new FadeIn(key1));
await scene.wait(1);
await scene.play(new Create(first, { duration: 1 }), new FadeIn(key2));

curve.addUpdater((m) => {
  const t = tOf(tr.getValue());
  m.become(axes.plot((x) => u(x, t), { xRange: [0, 1], numSamples: 500, color: '#58c4dd', strokeWidth: 4 }));
});
first.addUpdater((m) => {
  const t = tOf(tr.getValue());
  m.become(axes.plot((x) => mode1(x, t), { xRange: [0, 1], numSamples: 120, color: '#f59e0b', strokeWidth: 2 }));
  scene.remove(label);
  label = makeLabel(t);
  scene.add(label);
});
await scene.play(tr.animateTo(1, { duration: 10, rateFunc: linear }));
curve.clearUpdaters();
first.clearUpdaters();
scene.remove(label);
label = makeLabel(tOf(1));
scene.add(label);
await scene.wait(1);
```

**Fig. 21b** Heat solution (1) for $\thermal{f}=100$ on $(0,L)$ with $L=1$, $\thermal{k}=1$, and odd modes up to $n=151$. At $t=0$ the series shows the square profile with Gibbs ripples. The high modes decay first, and by $\thermal{k}t/L^2\approx0.05$ the full solution (blue) agrees with the first mode $\frac{400}{\pi}e^{-\thermal{k}\pi^2t}\sin(\pi x)$ (orange).

## Fourier cosine series and even extension

### Even functions and cosine coefficients

For an even function $f$, $f(-x)=f(x)$. The product $g(x)=f(x)\sin(n\pi x/L)$ is odd because $g(-x)=-g(x)$. Its integral on $[-L,L]$ vanishes, so $b_n=0$. The cosine integrands are even, giving

$$
a_0=\frac1L\int_0^L f(x)\,dx,\qquad
a_n=\frac2L\int_0^L f(x)\cos(n\pi x/L)\,dx,\quad n=1,2,\ldots.
$$

The cosine series can be written $a_0+\sum_{n=1}^{\infty}a_n\cos(n\pi x/L)$ or $\sum_{n=0}^{\infty}a_n\cos(n\pi x/L)$.

### Even extension of a function on $[0,L]$

For $f$ given on $[0,L]$, form the **even extension** on $[-L,L]$ by reflection, with value $f(-x)$ for $x<0$. If $f$ is piecewise smooth, so is the extension, and the Fourier convergence theorem applies. The coefficients are the integrals on $[0,L]$ above.

To sketch the cosine-series limit, draw $f$ on $[0,L]$, reflect it evenly, extend periodically, and mark the average of the one-sided limits at each jump.

Every cosine term has zero slope at $x=0$ and $x=L$. Thus the cosine series is the natural basis for a rod with insulated ends.

### Example: $f(x)=x$

For $f(x)=x$ on $[0,L]$, the even extension on $[-L,L]$ is $\lvert x\rvert$. Repeating it with period $2L$ gives a continuous triangular wave. The extension has no jumps, so the Fourier cosine series converges to $f(x)$ on the whole interval $[0,L]$.

![[Kyle Kabasares - Partial Differential Equations - Even reflection of the linear function.png|**Fig. 22** Reflecting the line $f(x)=x$ across the vertical axis produces $\lvert x\rvert$.]]

![[Kyle Kabasares - Partial Differential Equations - Triangular periodic extension of the linear function.png|**Fig. 23** The even extension repeats with period $2L$ and joins continuously at the endpoints.]]

The coefficients are

$$
a_0=\frac1L\int_0^L x\,dx=\frac L2,
\qquad
a_n=\frac2L\int_0^L x\cos(n\pi x/L)\,dx
=\frac{2L}{(n\pi)^2}(\cos(n\pi)-1).
$$

Thus $a_n=-4L/(n\pi)^2$ for odd $n$ and $a_n=0$ for even $n\ge2$. These coefficients decrease like $1/n^2$, faster than the $1/n$ of the square wave. The faster decay comes from the missing jumps.

```graph
bounds: [-1.2, 1.32, 2.3, -0.22]
height: 360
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
  {type: curve, def: [[-1, 0, 1, 2], [1, 0, 1, 0]], att: {strokeColor: '#222222', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: [f:0.5-0.405285*cos(1*PI*x), -1, 2], att: {strokeColor: '#e76f51', strokeWidth: 2}},
  {type: functiongraph, def: [f:0.5-0.405285*cos(1*PI*x)-0.045032*cos(3*PI*x)-0.016211*cos(5*PI*x), -1, 2], att: {strokeColor: '#2455e6', strokeWidth: 2}},
  {type: line, def: [[0.08, 1.24], [0.23, 1.24]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [0.26, 1.24, 'even periodic extension of f = x'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[1.35, 1.24], [1.5, 1.24]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2, fixed: true}},
  {type: text, def: [1.53, 1.24, 'n ≤ 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[1.78, 1.24], [1.93, 1.24]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2, fixed: true}},
  {type: text, def: [1.96, 1.24, 'n ≤ 5'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.1, -0.04, 'x/L'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}}
]
```

**Fig. 23a** Cosine series $\frac L2-\sum_{n\ \mathrm{odd}\le N}\frac{4L}{n^2\pi^2}\cos(n\pi x/L)$ of $f(x)=x$ ($L=1$) for $N=1$ and $N=5$, with the triangular wave. With only three terms the largest error is about $0.03L$, at the corners. The extension is continuous, so the series converges uniformly and shows no Gibbs overshoot.

### Insulated rod with this initial profile

For the heat equation with insulated ends, $\partial_x\thermal{u}(0,t)=\partial_x\thermal{u}(L,t)=0$, and the initial profile $x$,

$$
\thermal{u}(x,t)=\frac L2+
\sum_{n=1}^{\infty}\frac{2L(\cos(n\pi)-1)}{(n\pi)^2}
\cos(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}.
$$

The constant term $L/2$ does not decay. It is the mean of the initial profile, and the rod approaches it as $t\to\infty$ because no heat leaves through the insulated ends.

### Even and odd parts

On a symmetric domain, any function can be written as the sum of its even and odd parts.

$$
f(x)=\underbrace{\frac{f(x)+f(-x)}2}_{f_e(x)}
+\underbrace{\frac{f(x)-f(-x)}2}_{f_o(x)}.
$$

The Fourier series of $f$ is the sum of the cosine series of its even part and the sine series of its odd part.

### When is the limit continuous?

For piecewise smooth $f$ on $[-L,L]$, the Fourier series has a continuous limit equal to $f$ throughout the base interval if and only if $f$ is continuous and $f(-L)=f(L)$. The endpoint equality ensures that the periodic extension joins continuously.

For a piecewise smooth function on $[0,L]$, the sine series has a continuous limit equal to $f$ if and only if $f$ is continuous and $f(0)=f(L)=0$, since every sine term vanishes at both ends. The cosine series needs only continuity of $f$, because the even extension always joins continuously.

## Term-by-term differentiation

### Why differentiation needs care

Formally differentiating the sine-series solution (1) gives

$$
\begin{aligned}
\partial_t\thermal{u}
&=-\sum_{n=1}^\infty\thermal{k}(n\pi/L)^2 B_n\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t},\\
\partial_x^2\thermal{u}
&=-\sum_{n=1}^\infty(n\pi/L)^2 B_n\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}.
\end{aligned}
$$

These expressions verify the PDE if differentiating the series term by term is justified. In general, $(\sum_{n=1}^\infty c_nu_n)'$ need not equal $\sum_{n=1}^\infty c_nu_n'$. A counterexample is $f(x)=x$ on $(-L,L)$.

![[Kyle Kabasares - Partial Differential Equations - Linear branch of the sawtooth differentiation example.png|**Fig. 24** The graph of $f(x)=x$ on $(-L,L)$, with both endpoints open.]]

The Fourier series for $f(x)=x$ on $(-L,L)$ is

$$
f(x)\sim 2\sum_{n=1}^{\infty}\frac{L}{n\pi}(-1)^{n+1}\sin\left(\frac{n\pi x}{L}\right).
$$

The derivative is $f'(x)=1$ on $(-L,L)$. Differentiating the series formally gives

$$
2\sum_{n=1}^{\infty}(-1)^{n+1}\cos\left(\frac{n\pi x}{L}\right).
$$

At $x=0$ the terms alternate between $2$ and $-2$, so the differentiated series diverges there. The cause is the jump of the periodic extension of $f$ at the ends of the interval: differentiation multiplies $b_n$ by $n\pi/L$, and coefficients of size $1/n$ become coefficients of size $1$.

### Conditions for full and cosine series

When does differentiating a Fourier series term by term recover the derivative?

- **Full Fourier series.** Suppose $f$ is continuous on $[-L,L]$, $f(-L)=f(L)$, and $f'$ is piecewise smooth. The differentiated series converges to the derivative wherever the derivative of the periodic extension is continuous. At a jump of that derivative, the series converges to the average of its one-sided limits.
- **Fourier cosine series.** If $f$ is continuous on $[0,L]$ and $f'$ is piecewise smooth, use the even extension $f(-x)=f(x)$, which automatically matches the endpoint values at $-L$ and $L$. The same rule then applies to the differentiated series.

(The handwritten full-series condition calls $f$ piecewise smooth. The statement above uses the sufficient hypothesis that $f'$ is piecewise smooth, as in the cosine-series case.)

### Differentiation of a Fourier sine series

Let $f$ be continuous on $[0,L]$ with piecewise smooth derivative. If $f(0)=f(L)=0$, the Fourier sine series can be differentiated term by term to obtain the Fourier cosine series of $f'$.

Write the sine series of $f$ as

$$
f(x)\sim\sum_{n=1}^{\infty}B_n\sin\left(\frac{n\pi x}{L}\right),
\qquad
B_n=\frac{2}{L}\int_0^L f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
$$

Since $f'$ is piecewise smooth, its cosine series is

$$
f'(x)\sim A_0+\sum_{n=1}^{\infty}A_n\cos\left(\frac{n\pi x}{L}\right),
$$

where

$$
\begin{aligned}
A_0
&=\frac{1}{L}\int_0^L f'(x)\,dx
=\frac{f(L)-f(0)}{L},\\
A_n
&=\frac{2}{L}\int_0^L f'(x)\cos\left(\frac{n\pi x}{L}\right)\,dx.
\end{aligned}
$$

Integrate by parts with $u=\cos(n\pi x/L)$ and $dv=f'(x)\,dx$. Then $du=-(n\pi/L)\sin(n\pi x/L)\,dx$ and $v=f(x)$, so

$$
\begin{aligned}
A_n
&=\frac{2}{L}\left[f(x)\cos\left(\frac{n\pi x}{L}\right)\right]_0^L
+\frac{n\pi}{L}\frac{2}{L}\int_0^L f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{2}{L}\bigl[(-1)^n f(L)-f(0)\bigr]+\frac{n\pi}{L}B_n.
\end{aligned}
$$

Formal differentiation of the sine series gives the cosine coefficients $(n\pi/L)B_n$. They equal $A_n$ for every $n$ precisely when $(-1)^n f(L)-f(0)=0$ for both odd and even $n$, which gives $f(0)=f(L)=0$. These conditions also give $A_0=0$. Thus under the endpoint conditions,

$$
f'(x)\sim\sum_{n=1}^{\infty}\frac{n\pi}{L}B_n\cos\left(\frac{n\pi x}{L}\right).
$$

### Time differentiation of a Fourier series

For a continuous function $u(x,t)$, write its Fourier series in $x$ as

$$
u(x,t)\sim a_0(t)+\sum_{n=1}^{\infty}\left[
a_n(t)\cos\left(\frac{n\pi x}{L}\right)
+b_n(t)\sin\left(\frac{n\pi x}{L}\right)
\right].
$$

When differentiation under the coefficient integrals is valid and $\partial u/\partial t$ is piecewise smooth in $x$, the Fourier series of $\partial u/\partial t$ is

$$
\frac{\partial u}{\partial t}(x,t)\sim a_0'(t)+\sum_{n=1}^{\infty}\left[
a_n'(t)\cos\left(\frac{n\pi x}{L}\right)
+b_n'(t)\sin\left(\frac{n\pi x}{L}\right)
\right].
$$

(The handwritten statement lists only piecewise smoothness of $\partial u/\partial t$. The interchange with the coefficient integrals is stated explicitly here.)

## The method of eigenfunction expansion

The eigenfunction expansion gets the same solution (1) without assuming a product form. Instead, it expands the unknown temperature in the sine eigenfunctions with time-dependent coefficients. This approach also works when the equation has a source term, where pure separation fails.

Consider the heat equation with zero end temperatures and a prescribed initial temperature:

$$
\begin{cases}
\displaystyle\frac{\partial\thermal{u}}{\partial t}
=\thermal{k}\frac{\partial^2\thermal{u}}{\partial x^2},\\[4pt]
\thermal{u}(0,t)=\thermal{u}(L,t)=0,\\
\thermal{u}(x,0)=\thermal{f}(x).
\end{cases}
$$

**Step 1: expand.** Write

$$
\thermal{u}(x,t)=\sum_{n=1}^{\infty}B_n(t)\sin\left(\frac{n\pi x}{L}\right),
$$

where $B_n(t)$ are the Fourier sine coefficients of $\thermal{u}(\cdot,t)$. The condition $\thermal{u}(x,0)=\thermal{f}(x)$ requires

$$
\thermal{f}(x)\sim\sum_{n=1}^{\infty}B_n(0)\sin\left(\frac{n\pi x}{L}\right),
\qquad
B_n(0)=\frac{2}{L}\int_0^L\thermal{f}(x)\sin\left(\frac{n\pi x}{L}\right)\,dx.
$$

**Step 2: differentiate in $x$.** With $\thermal{u}(0,t)=\thermal{u}(L,t)=0$ and the regularity required for the sine-series differentiation rule, the first derivative has a cosine series. Applying the cosine-series differentiation rule then gives the second derivative as a sine series:

$$
\begin{aligned}
\frac{\partial\thermal{u}}{\partial x}
&\sim\sum_{n=1}^{\infty}\frac{n\pi}{L}B_n(t)\cos\left(\frac{n\pi x}{L}\right),\\
\frac{\partial^2\thermal{u}}{\partial x^2}
&\sim-\sum_{n=1}^{\infty}\left(\frac{n\pi}{L}\right)^2B_n(t)\sin\left(\frac{n\pi x}{L}\right).
\end{aligned}
$$

The zero end temperatures are essential here. Without them, the boundary terms of the integration by parts would add extra terms to the coefficients.

**Step 3: differentiate in $t$.** By the rule in [[#Time differentiation of a Fourier series|the section on time differentiation of a Fourier series]], which requires $\partial\thermal{u}/\partial t$ to be piecewise smooth,

$$
\frac{\partial\thermal{u}}{\partial t}
=\sum_{n=1}^{\infty}B_n'(t)\sin\left(\frac{n\pi x}{L}\right).
$$

**Step 4: match coefficients.** Substituting both differentiated series into the heat equation gives

$$
\sum_{n=1}^{\infty}\left[B_n'(t)+\thermal{k}\left(\frac{n\pi}{L}\right)^2B_n(t)\right]
\sin\left(\frac{n\pi x}{L}\right)=0.
$$

By orthogonality, each coefficient in brackets is zero. For each $n$ this is a first-order ODE:

$$
B_n'(t)=-\thermal{k}\left(\frac{n\pi}{L}\right)^2B_n(t),
\qquad
B_n(t)=B_n(0)e^{-\thermal{k}(n\pi/L)^2t}.
$$

Thus

$$
\thermal{u}(x,t)=\sum_{n=1}^{\infty}B_n(0)e^{-\thermal{k}(n\pi/L)^2t}
\sin\left(\frac{n\pi x}{L}\right),
$$

which is the separation-of-variables result (1).

## A steady source and fixed end temperatures

Now consider the forced heat equation on $[0,L]$ with fixed endpoint temperatures $\thermal{A},\thermal{B}\in\mathbb R$, a time-independent source $\thermal{q}(x)$, and initial profile $\thermal{f}(x)$:

$$
\partial_t\thermal{u}=\thermal{k}\partial_x^2\thermal{u}+\thermal{q}(x),
\qquad
\thermal{u}(0,t)=\thermal{A},
\qquad
\thermal{u}(L,t)=\thermal{B},
\qquad
\thermal{u}(x,0)=\thermal{f}(x).
$$

Here $\thermal{q}$ is the heat source divided by the volumetric heat capacity, so it has the unit of a temperature rate. (The source notes write it as $Q'(x)$; it is not a derivative.)

The sine modes cannot match nonzero end temperatures, and the source does not decay. The idea is to remove both with a steady profile. At equilibrium the time derivative is zero, so

$$
\thermal{k}\thermal{u}_E''=-\thermal{q}(x),\qquad \thermal{u}_E(0)=\thermal{A},\qquad \thermal{u}_E(L)=\thermal{B}.
$$

**Example.** Take $\thermal{q}=1$, $\thermal{A}=2$, $\thermal{B}=3$, and $L=1$. Integrating twice gives $\thermal{u}_E(x)=-x^2/(2\thermal{k})+c_1x+c_2$. The endpoints give $c_2=2$ and $c_1=1+1/(2\thermal{k})$, so

$$
\thermal{u}_E(x)=-\frac{x^2}{2\thermal{k}}
+\frac{2\thermal{k}+1}{2\thermal{k}}x+2.
$$

Check: $\thermal{u}_E(1)=-\tfrac1{2\thermal{k}}+1+\tfrac1{2\thermal{k}}+2=3$. Without the source the profile is the straight line $2+x$; the source bends it upward.

Set $\thermal{v}=\thermal{u}-\thermal{u}_E$. Then $\partial_t\thermal{u}=\partial_t\thermal{v}+\partial_t\thermal{u}_E$ and $\partial_x^2\thermal{u}=\partial_x^2\thermal{v}+\partial_x^2\thermal{u}_E$. In the example, $\partial_t\thermal{u}_E=0$ and $\thermal{u}_E''=-1/\thermal{k}$. Thus

$$
\partial_t\thermal{v}
=\thermal{k}\partial_x^2\thermal{v}+\thermal{k}(-1/\thermal{k})+1
=\thermal{k}\partial_x^2\thermal{v}.
$$

The boundary conditions become $\thermal{v}(0,t)=2-2=0$ and $\thermal{v}(1,t)=3-3=0$. The initial condition is $\thermal{v}(x,0)=\thermal{f}(x)-\thermal{u}_E(x)$. Solve for $\thermal{v}$ with the sine series (1), then recover $\thermal{u}=\thermal{v}+\thermal{u}_E$. Since every mode of $\thermal{v}$ decays, $\thermal{u}\to\thermal{u}_E$ as $t\to\infty$.

## Term-by-term integration of Fourier series

Integration is safer than differentiation: it divides the coefficients by $n$, so the integrated series converges better. Take $f(x)=1$ on $[0,L]$. Its sine coefficients follow from the projection formula:

$$
b_n=\frac{2}{L}\int_0^L\sin\left(\frac{n\pi x}{L}\right)\,dx
=\begin{cases}
\displaystyle\frac{4}{n\pi},&n\text{ odd},\\[4pt]
0,&n\text{ even}.
\end{cases}
$$

The resulting sine series is

$$
1\sim\sum_{\substack{n\ge 1\\ n\text{ odd}}}\frac{4}{n\pi}\sin\left(\frac{n\pi x}{L}\right)
=\frac{4}{\pi}\left[\sin\left(\frac{\pi x}{L}\right)
+\frac{1}{3}\sin\left(\frac{3\pi x}{L}\right)+\cdots\right].
$$

Integrate the sine series of $1$ from $0$ to $x$.

$$
\begin{aligned}
\int_0^x 1\,dt
&=\frac{4}{\pi}\left[
\int_0^x \sin\left(\frac{\pi t}{L}\right)\,dt+
\frac{1}{3}\int_0^x \sin\left(\frac{3\pi t}{L}\right)\,dt+\cdots\right],\\
x&=\frac{4L}{\pi^2}\left(1+\frac{1}{3^2}+\frac{1}{5^2}+\cdots\right)
-\frac{4L}{\pi^2}\sum_{\substack{n\ge 1\\ n\text{ odd}}}
\frac{\cos(n\pi x/L)}{n^2}.
\end{aligned}
$$

The sum over odd integers is the full sum minus its even terms.

$$
\sum_{\substack{n\ge 1\\ n\text{ odd}}}\frac{1}{n^2}
=\sum_{n=1}^{\infty}\frac{1}{n^2}
-\sum_{n=1}^{\infty}\frac{1}{(2n)^2}
=\frac{\pi^2}{6}-\frac{1}{4}\frac{\pi^2}{6}
=\frac{\pi^2}{8}.
$$

This gives the Fourier cosine series of $x$ on $[0,L]$, in agreement with the coefficients of Fig. 23a.

$$
x=\frac{L}{2}-\frac{4L}{\pi^2}
\left[\cos\left(\frac{\pi x}{L}\right)
+\frac{1}{3^2}\cos\left(\frac{3\pi x}{L}\right)+\cdots\right].
$$

Its constant coefficient also follows directly from the projection formula.

$$
A_0=\frac{1}{L}\int_0^L x\,dx
=\frac{1}{L}\left[\frac{x^2}{2}\right]_0^L=\frac{L}{2}.
$$

## Wave equation

The one-dimensional scalar wave equation and its vector form are

$$
\frac{\partial^2\mechanical{u}}{\partial t^2}
=\mechanical{c}^{\,2}\frac{\partial^2\mechanical{u}}{\partial x^2},
\qquad
\nabla^2\vec{A}=\frac{1}{\mechanical{v}^{\,2}}\frac{\partial^2\vec{A}}{\partial t^2}.
$$

The scalar function $\mechanical{u}(x,t)$ can describe the displacement of a wave. The constant $\mechanical{c}$ typically represents the wave speed.

The wave equation is a second-order, linear, homogeneous hyperbolic PDE. It models propagation, including water waves, sound and pressure waves, electromagnetic waves, and seismic waves. Applications include elasticity, seismology, quantum mechanics, and plasma physics, and also the evolution of surfaces.

### Derivation for an elastic string

The wave equation can be derived in several physical settings. A standard example is the transverse vibration of an elastic string. The displacement $\mechanical{u}$ is the height of the string relative to its equilibrium line.

![[Kyle Kabasares - Partial Differential Equations - Displacement of a vibrating elastic string.png|**Fig. 25** Two profiles of a vibrating string. The arrow measures the transverse displacement from the equilibrium line.]]

The string obeys Newton's laws under tension and any applied loads. Consider the short segment between $x$ and $x+\Delta x$. Its mass is approximately $\mechanical{\rho}_0(x)\Delta x$, where $\mechanical{\rho}_0(x)$ is the mass per unit length.

![[Kyle Kabasares - Partial Differential Equations - Short segment of the elastic string.png|**Fig. 26** The short segment of the string lies above the interval from $x$ to $x+\Delta x$.]]

The goal is to derive an equation for the change in $\mechanical{u}$ with time. Apply Newton's second law, $\mechanical{\vec F}=\mechanical{m}\mechanical{\vec a}$, to the segment. Body forces, such as gravity, act throughout the segment. Tension acts along the tangent to the string at each endpoint.

Let $\mechanical{\theta}(x,t)$ be the angle between the string and the horizontal. The slope is

$$
\frac{\partial\mechanical{u}}{\partial x}
=\tan\mechanical{\theta}
=\frac{\sin\mechanical{\theta}}{\cos\mechanical{\theta}}
\approx\sin\mechanical{\theta}
$$

for small $\mechanical{\theta}$.

![[Kyle Kabasares - Partial Differential Equations - Vertical component of the string tension.png|**Fig. 27** The vertical component of the tangential tension is $T\sin\theta$.]]

The vertical equation of motion for the short segment is

$$
\begin{aligned}
\mechanical{\rho}_0(x)\Delta x\frac{\partial^2\mechanical{u}}{\partial t^2}
&=-\mechanical{T}(x,t)\sin\mechanical{\theta}(x,t)\\
&\quad+\mechanical{T}(x+\Delta x,t)\sin\mechanical{\theta}(x+\Delta x,t)\\
&\quad+\mechanical{\rho}_0(x)\mechanical{Q}(x,t)\Delta x.
\end{aligned}
$$

Here $\mechanical{Q}$ is the vertical body force per unit mass, for example $-\mechanical{g}$ for gravity. The factor $\Delta x$ in the body-force term comes from the segment mass.

Divide by $\Delta x$ and let $\Delta x\to 0$.

$$
\mechanical{\rho}_0(x)\frac{\partial^2\mechanical{u}}{\partial t^2}
=\frac{\partial}{\partial x}\left[\mechanical{T}(x,t)\sin\mechanical{\theta}(x,t)\right]
+\mechanical{\rho}_0(x)\mechanical{Q}(x,t).
$$

The small-slope approximation replaces $\sin\mechanical{\theta}$ by $\partial\mechanical{u}/\partial x$. For the idealized elastic string, take the tension to be the constant $\mechanical{T}_0$. Then

$$
\boxed{\mechanical{\rho}_0(x)\frac{\partial^2\mechanical{u}}{\partial t^2}
=\mechanical{T}_0\frac{\partial^2\mechanical{u}}{\partial x^2}
+\mechanical{\rho}_0(x)\mechanical{Q}(x,t).}
$$

If the body force per unit length is negligible compared with the tension term and $\mechanical{\rho}_0$ is uniform, the equation becomes

$$
\frac{\partial^2\mechanical{u}}{\partial t^2}
=\frac{\mechanical{T}_0}{\mechanical{\rho}_0}
\frac{\partial^2\mechanical{u}}{\partial x^2},
\qquad
\mechanical{c}=\sqrt{\frac{\mechanical{T}_0}{\mechanical{\rho}_0}}.
$$

The ratio labeled $c^2$ in the sketch is the square of the wave speed. A tighter string (larger $\mechanical{T}_0$) or a lighter string (smaller $\mechanical{\rho}_0$) carries faster waves.

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{u}$ | $\unit{K}$ | Temperature | Temperature in the rod or ring as a function of position and time. |
| $\thermal{k}$ | $\unit{m^2/s}$ | Thermal diffusivity | Ratio of conductivity to volumetric heat capacity. |
| $\thermal{q}$ | $\unit{K/s}$ | Temperature source | Volumetric heat source divided by volumetric heat capacity. |
| $\thermal{f}(x)$ | $\unit{K}$ | Initial temperature | Prescribed temperature distribution at $t=0$. |
| $\thermal{A},\thermal{B}$ | $\unit{K}$ | Fixed boundary temperatures | Prescribed endpoint values in the nonhomogeneous Dirichlet problem. |
| $\thermal{u}_E$ | $\unit{K}$ | Equilibrium temperature | Time-independent temperature profile with the prescribed boundary values. |
| $\thermal{v}$ | $\unit{K}$ | Temperature difference | Temperature relative to the equilibrium profile. |
| $L$ | $\unit{m}$ | Half-period or rod length | Half-length of the interval $[-L,L]$ for the Fourier series and length of the rod $[0,L]$. |
| $\mechanical{u}(x,t)$ | $\unit{m}$ | Wave displacement | Scalar displacement at position $x$ and time $t$ in the one-dimensional wave model. |
| $\mechanical{c}$, $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Wave speed | Constant propagation speed in the scalar or vector wave equation. |
| $\mechanical{\vec F}$, $\mechanical{m}$, $\mechanical{\vec a}$ | $\unit{N}$, $\unit{kg}$, $\unit{m\,s^{-2}}$ | Force, mass, and acceleration | Quantities in Newton's second law applied to the string segment. |
| $\mechanical{\rho}_0(x)$ | $\unit{kg\,m^{-1}}$ | Linear mass density | Mass per unit length of the string near $x$. |
| $\mechanical{T}(x,t)$, $\mechanical{T}_0$ | $\unit{N}$ | String tension | Tangential force and its constant value in the idealized model. |
| $\mechanical{\theta}(x,t)$ | $\unit{rad}$ | Tangent angle | Angle between the tangent to the string and the horizontal. |
| $\mechanical{Q}(x,t)$ | $\unit{m\,s^{-2}}$ | Vertical body force per unit mass | Applied vertical acceleration, such as $-\mechanical{g}$ for gravity. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | Magnitude of the acceleration due to gravity. |

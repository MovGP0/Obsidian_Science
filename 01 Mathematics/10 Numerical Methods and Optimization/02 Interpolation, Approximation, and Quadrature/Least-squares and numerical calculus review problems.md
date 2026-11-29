---
title: "Least-squares and numerical calculus review problems"
---

> [!TLDR]
> Review problems fit a regression line to data and a least-squares line to $e^x$, derive the Newton–Cotes rules, and collect the finite-difference formulas.

## Worked lecture material

This review covers three topics: least-squares fitting, numerical integration, and numerical differentiation. The derivations for Richardson extrapolation and for the discrete line fit through three points are in other notes. This note links to them and adds worked examples.

##### Least-squares criterion

The sketch motivates a linear model for weight as a function of height. For vertical residuals $d_i$, choose the line that minimizes $D=d_1^2+\cdots+d_m^2$.

![[Kyle Kabasares - Numerical Analysis - Weight versus height regression.png|**Fig. 33** The fitted line is chosen by minimizing squared vertical deviations in the weight measurements.]]

The residuals are vertical because the model predicts $y$ from $x$. Squaring makes positive and negative residuals count equally and gives a smooth function of the coefficients, which is easy to minimize.

For general data $(x_i,y_i)$, $i=1,\ldots,m$, fit $f(x)=a_0+a_1x$ by minimizing

$$
E(a_0,a_1)=\sum_{i=1}^m\bigl[y_i-(a_0+a_1x_i)\bigr]^2.
$$

Setting both partial derivatives to zero gives $-2\sum_i[y_i-(a_0+a_1x_i)]=0$ and $-2\sum_i x_i[y_i-(a_0+a_1x_i)]=0$. Rearrange to obtain

$$
\begin{aligned}
ma_0+\left(\sum_{i=1}^m x_i\right)a_1&=\sum_{i=1}^m y_i,\\
\left(\sum_{i=1}^m x_i\right)a_0+\left(\sum_{i=1}^m x_i^2\right)a_1&=\sum_{i=1}^m x_i y_i.
\end{aligned}
$$

The matrix form of the linear normal equations is

$$
\begin{bmatrix}m&\sum_i x_i\\\sum_i x_i&\sum_i x_i^2\end{bmatrix}
\begin{bmatrix}a_0\\a_1\end{bmatrix}
=\begin{bmatrix}\sum_i y_i\\\sum_i x_i y_i\end{bmatrix}.
$$

Equivalently, solve $A^{\mathsf T}A\mathbf a=A^{\mathsf T}\mathbf y$, with $A$ formed from rows $(1,x_i)$ and $\mathbf a=(a_0,a_1)^{\mathsf T}$. The column of sums on the right side is $A^{\mathsf T}\mathbf y$, where $\mathbf y$ is the column of observations. A worked example with the three points $(0,6)$, $(1,0)$ and $(2,0)$, which gives $y=5-3x$, is in [[Chebyshev nodes and least-squares approximation#Linear least-squares approximation|Linear least-squares approximation]].

##### Example: regression line for height and weight

Fit weight as a function of height with $\mechanical{\widehat y}=b_0+b_1\mechanical{x}$, where $b_0$ is the intercept and $b_1$ is the slope. The data give no units. The values fit inches and pounds.

| Observation | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Height $\mechanical{x}$ | 65 | 65 | 62 | 67 | 69 | 65 | 61 | 67 |
| Weight $\mechanical{y}$ | 105 | 125 | 110 | 120 | 140 | 135 | 95 | 130 |

For $n$ observations, the generic formula for the slope is

$$
b_1=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}
=\frac{\sum_i x_i y_i-(\sum_i x_i)(\sum_i y_i)/n}
{\sum_i x_i^2-(\sum_i x_i)^2/n}.
$$

The intercept follows from the first normal equation, which says that the fitted line passes through the point of means: $b_0=\bar y-b_1\bar x$.

For the $n=8$ observations, the sums are

$$
\sum_i x_i=521,\qquad \sum_i y_i=960,\qquad \sum_i x_iy_i=62750,\qquad \sum_i x_i^2=33979.
$$

The means are $\bar x=521/8=65.125$ and $\bar y=960/8=120$. Then

$$
\begin{aligned}
b_1&=\frac{62750-521\cdot960/8}{33979-521^2/8}=\frac{62750-62520}{33979-33930.125}=\frac{230}{48.875}\approx4.706,\\
b_0&=\bar y-b_1\bar x=120-4.706\cdot65.125\approx-186.47.
\end{aligned}
$$

The regression line is $\mechanical{\widehat y}\approx-186.47+4.706\,\mechanical{x}$. Each additional unit of height adds about $4.7$ units of predicted weight. The intercept has no direct meaning, because a height of $0$ is far outside the data.

```graph
bounds: [58.6, 150, 71, 83]
height: 420
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[60, 90], [70.4, 90]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[60, 90], [60, 146]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[60, 90], [60, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [60, 88.04, '60'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[62, 90], [62, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [62, 88.04, '62'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[64, 90], [64, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [64, 88.04, '64'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[66, 90], [66, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [66, 88.04, '66'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[68, 90], [68, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [68, 88.04, '68'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[70, 90], [70, 90.84]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [70, 88.04, '70'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 90], [60.1248, 90]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 90, '90'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 100], [60.1248, 100]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 100, '100'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 110], [60.1248, 110]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 110, '110'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 120], [60.1248, 120]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 120, '120'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 130], [60.1248, 130]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 130, '130'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[60, 140], [60.1248, 140]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [59.8752, 140, '140'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [65.2, 86.5, 'height x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [60.1, 146.5, 'weight y'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: functiongraph, def: [f:-186.4706+4.705882*x, 60.5, 70], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[65, 105], [65, 119.4118]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[65, 125], [65, 119.4118]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[62, 110], [62, 105.2941]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[67, 120], [67, 128.8235]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[69, 140], [69, 138.2353]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[65, 135], [65, 119.4118]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[61, 95], [61, 100.5882]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: line, def: [[67, 130], [67, 128.8235]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [65, 105], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [65, 125], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [62, 110], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [67, 120], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [69, 140], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [65, 135], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [61, 95], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [67, 130], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [65.125, 120], att: {size: 4, face: 'x', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: text, def: [60.6, 140, 'ŷ = −186.47 + 4.706 x'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [60.6, 134, 'dashed: residuals yᵢ − ŷᵢ'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [65.3, 116.5, '(x̄, ȳ)'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'top', strokeColor: '#2455e6', useMathJax: false}}
]
```

**Fig. 33a** The height–weight data with the least-squares line $\widehat y=-186.47+4.706x$. The dashed segments are the residuals $y_i-\widehat y_i$, whose squares the line minimizes. The cross marks the point of means $(\bar x,\bar y)=(65.125,120)$, which lies on the line.

##### Polynomial least-squares approximation review

For $f\in C[a,b]$, seek $P_n(x)=\sum_{k=0}^n a_kx^k$ minimizing $E_2(a_0,\ldots,a_n)=\int_a^b[f(x)-P_n(x)]^2\,dx$. At a minimizer, $\partial E_2/\partial a_j=0$ for $j=0,\ldots,n$.

For $f(x)=e^x$ on $[-1,1]$ and $P_1(x)=a_0+a_1x$, expand the squared error and integrate.

$$
\begin{aligned}
E_2(a_0,a_1)
&=\int_{-1}^1(e^{2x}-2a_0e^x-2a_1xe^x+a_0^2+2a_0a_1x+a_1^2x^2)\,dx\\
&=\left[\tfrac12e^{2x}-2a_0e^x-2a_1(xe^x-e^x)+a_0^2x+a_0a_1x^2+\tfrac13a_1^2x^3\right]_{-1}^1.
\end{aligned}
$$

Alternatively, differentiate under the integral first.

$$
0=\frac{\partial E_2}{\partial a_0}
=-2\int_{-1}^1(e^x-a_0-a_1x)\,dx
=\left[-2e^x+2a_0x+a_1x^2\right]_{-1}^1.
$$

The second stationarity condition for fitting $e^x$ on $[-1,1]$ is

$$
\begin{aligned}
0=\frac{\partial E_2}{\partial a_1}
&=-2\int_{-1}^1(e^x-a_0-a_1x)x\,dx\\
&=2\int_{-1}^1(a_1x^2-xe^x)\,dx\\
&=2\left[\frac{a_1x^3}{3}-xe^x+e^x\right]_{-1}^1.
\end{aligned}
$$

The term $a_0x$ integrates to zero because it is odd. For the other term, integration by parts with $u=x$ and $dv=e^x\,dx$ gives $\int xe^x\,dx=xe^x-e^x+C$.

Now evaluate both conditions. The first gives $-2(e-e^{-1})+4a_0=0$. In the second, the bracket is $a_1/3$ at $x=1$ and $-a_1/3+2e^{-1}$ at $x=-1$, so $2a_1/3-2e^{-1}=0$. Thus

$$
a_0=\frac{e-e^{-1}}2=\sinh1\approx1.1752,\qquad a_1=\frac3e\approx1.1036.
$$

The least-squares line is $P_1(x)\approx1.1752+1.1036x$. Because the basis functions $1$ and $x$ are orthogonal on $[-1,1]$, the two conditions separate and each gives one coefficient directly.

```graph
bounds: [-1.25, 3, 1.3, -0.35]
height: 400
width: 600
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:exp(x), -1, 1], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:1.175201+1.103638*x, -1, 1], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: text, def: [0.55, 2.35, 'y = eˣ'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [0.2, 0.75, 'y = 1.1752 + 1.1036 x'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [1.22, 0.04, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}}
]
```

**Fig. 33b** The function $e^x$ and its continuous least-squares line $1.1752+1.1036x$ on $[-1,1]$. The line crosses the curve twice, so the error changes sign. The largest error, about $0.44$, occurs at $x=1$.

##### Numerical integration and differentiation review

Review integration from tabulated data, open and closed Newton–Cotes formulas, and the role of node spacing. Standard Newton–Cotes formulas use equally spaced data. The closed rules include both endpoints, and the open rules use interior nodes. The two-point closed rule is the trapezoidal rule, the three-point closed rule is Simpson's $1/3$ rule, and the four-point closed rule is Simpson's $3/8$ rule.

![[Kyle Kabasares - Numerical Analysis - Trapezoid and Simpson comparison.png|**Fig. 34** The review sketches the trapezoidal rule and Simpson's $1/3$ rule.]]

##### Trapezoid rule from the Lagrange interpolant

Approximate $\int_a^b f(x)\,dx$ by integrating the line $P_1$ through the endpoint data.

![[Kyle Kabasares - Numerical Analysis - Linear Lagrange quadrature sketch.png|**Fig. 35** The line through the nodes at $a$ and $b$ bounds the shaded trapezoid.]]

With $x_0=a$, $x_1=b$ and $y_i=f(x_i)$, the linear Lagrange interpolant is

$$
P_1(x)=\frac{x-x_1}{x_0-x_1}f(x_0)+\frac{x-x_0}{x_1-x_0}f(x_1).
$$

Integrate the linear formula term by term.

$$
\begin{aligned}
\int_{x_0}^{x_1}P_1(x)\,dx
={}&\frac{f(x_0)}{x_0-x_1}\left[\frac{x^2}{2}-xx_1\right]_{x_0}^{x_1}
+\frac{f(x_1)}{x_1-x_0}\left[\frac{x^2}{2}-xx_0\right]_{x_0}^{x_1}\\
={}&(x_1-x_0)\frac{f(x_0)+f(x_1)}2.
\end{aligned}
$$

This is the trapezoidal rule with $n=1$.

With three nodes $x_0,x_1,x_2$, the quadratic Lagrange formula is

$$
\begin{aligned}
P_2(x)={}&\frac{(x-x_1)(x-x_2)}{(x_0-x_1)(x_0-x_2)}y_0
+\frac{(x-x_0)(x-x_2)}{(x_1-x_0)(x_1-x_2)}y_1\\
&+\frac{(x-x_0)(x-x_1)}{(x_2-x_0)(x_2-x_1)}y_2.
\end{aligned}
$$

Integrating it over $[x_0,x_2]$ with equal spacing gives Simpson's $1/3$ rule with $h=(b-a)/2$:

$$
\frac h3[f(x_0)+4f(x_1)+f(x_2)]
=\frac{b-a}{6}[f(x_0)+4f(x_1)+f(x_2)].
$$

Simpson's $3/8$ rule with $h=(b-a)/3$ is

$$
\frac{3h}{8}[f(x_0)+3f(x_1)+3f(x_2)+f(x_3)]
=\frac{b-a}{8}[f(x_0)+3f(x_1)+3f(x_2)+f(x_3)].
$$

In each rule the weights add up to the interval length $b-a$. This makes the rule exact for constant functions.

##### Composite Newton–Cotes rules

![[Kyle Kabasares - Numerical Analysis - Composite Newton-Cotes sketch.png|**Fig. 36** The sketch subdivides the integration interval and marks sample points on the curve.]]

For equal spacing $h=(x_n-x_0)/n$, split the integral into $\sum_{i=1}^n\int_{x_{i-1}}^{x_i}f(x)\,dx$. Summing the trapezoids gives

$$
T_n[f]=\frac h2\left[f(x_0)+2\sum_{i=1}^{n-1}f(x_i)+f(x_n)\right].
$$

Summing Simpson panels, each with weights $1,4,1$, gives for even $n$

$$
S_n[f]=\frac h3\left[f(x_0)+4\sum_{j=1}^{n/2}f(x_{2j-1})
+2\sum_{j=1}^{n/2-1}f(x_{2j})+f(x_n)\right].
$$

The derivations and error terms of these rules are in [[Trapezoidal, Simpson, and Gaussian quadrature]].

##### Numerical differentiation review

The definition is $f'(x)=\lim_{\Delta x\to0}[f(x+\Delta x)-f(x)]/\Delta x$, with $h$ also used for $\Delta x$.

![[Kyle Kabasares - Numerical Analysis - Finite-difference neighboring nodes.png|**Fig. 37** For equally spaced data, $x_{i-1}$ and $x_{i+1}$ are one step from $x_i$.]]

Expand at $a=x_i$ and evaluate at $x=x_{i-1}=x_i-h$.

$$
f(x_{i-1})=f(x_i)-hf'(x_i)+\frac{h^2}{2!}f''(x_i)
-\frac{h^3}{3!}f^{(3)}(x_i)+\cdots.
$$

Solving for the derivative gives

$$
f'(x_i)=\frac{f(x_i)-f(x_{i-1})}h+\frac h{2!}f''(x_i)
-\frac{h^2}{3!}f^{(3)}(x_i)+\cdots.
$$

The review collects the forward, backward and centered formulas for $f'(x_0)$.

$$
\frac{f(x_0+h)-f(x_0)}h,\qquad
\frac{f(x_0)-f(x_0-h)}h,\qquad
\frac{f(x_0+h)-f(x_0-h)}{2h}.
$$

The first two have error $O(h)$ and the centered formula has error $O(h^2)$.

##### Richardson extrapolation review

The review repeats the two Richardson examples for $f(x)=e^{1.5x}$ at $x=1.2$: a forward step pair $h=0.1$ and $h/4=0.025$, and a pair on opposite sides with $h=0.1$ and $-h/2=-0.05$. A third sample at $x=1.4$ adds the step $2h$. The data table, the single rule $M\approx[rN(h/r)-N(h)]/(r-1)$ that covers all these cases, the Burden and Faires form $N_2(h)=2N_1(h/2)-N_1(h)$, and the exact errors are in [[Finite differences and Richardson calculations#Richardson extrapolation|the section on Richardson extrapolation]].

##### Another Richardson extrapolation example

The forward-difference estimates of $f'(0.8)$ are $0.95375$ for $h=0.2$ and $0.96851$ for $h=0.1$. Estimate $f'(0.8)$ more accurately. Model the signed truncation error, exact value minus approximation, by $Ch$ to first order.

$$
\begin{aligned}
f'(0.8)&\approx0.95375+C(0.2),\\
f'(0.8)&\approx0.96851+C(0.1).
\end{aligned}
$$

Take twice the second equation minus the first to eliminate $C$. The improved estimate is $2(0.96851)-0.95375=0.98327$. This is rule (R) of the linked section with $r=2$.

##### Numerical differentiation with unequally spaced data

Fit a polynomial to the data, using a piecewise fit where appropriate, and then differentiate the fit.

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{x}$ | $\unit{in}$ | Height | Predictor variable in the regression example. The data give no unit; the values fit inches. |
| $\mechanical{y}$, $\mechanical{\widehat y}$ | $\unit{lb}$ | Weight | Observed and fitted body weight in the regression example. The data give no unit; the values fit pounds. |

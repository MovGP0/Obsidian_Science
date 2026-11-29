---
title: "Polynomial and spline interpolation problems"
---

> [!TLDR]
> Construct interpolants from data, update divided differences, and impose spline continuity and endpoint conditions.

## Worked lecture material

This note builds polynomials that pass through given data points. It starts with the Lagrange form, bounds the interpolation error, builds the same polynomial step by step with Newton divided differences, and ends with cubic splines, which join low-degree pieces smoothly. The Taylor example $P_4$ for $e^x$ that opened this lecture is in [[Taylor error bounds and finite-digit arithmetic#Taylor polynomial example 1|Taylor polynomial example 1]], and the bisection example for $3x-e^x$ is in [[Bisection, fixed-point, Newton, and secant iterations#Intermediate value theorem and bisection|Intermediate value theorem and bisection]].

##### Interpolation and approximation

The chapter covers linear, quadratic and higher-order polynomial interpolation, Lagrange functions, Newton divided differences, interpolation error, Chebyshev polynomials and least-squares approximation.

##### Polynomial interpolation

Interpolation extends a function known only at discrete points, supplies an easy-to-evaluate approximation to an expensive function, and helps create smooth curves and surfaces in computer graphics.

##### Weierstrass approximation theorem

If $f\in C[a,b]$, then for each $\varepsilon>0$ there is a polynomial $P_n$ such that $|f(x)-P_n(x)|<\varepsilon$ for every $x\in[a,b]$.

![[Kyle Kabasares - Numerical Analysis - Weierstrass approximation.png|**Fig. 17** A polynomial $P_n$ and the function $f$ it approximates.]]

##### Linear interpolation

The interpolant through $(x_0,y_0)$ and $(x_1,y_1)$ with $x_0\ne x_1$ follows from the line equation. For distinct heights, write

$$
\frac{y-y_0}{y_1-y_0}=\frac{x-x_0}{x_1-x_0}.
$$

The resulting formula also works when the heights are equal.

$$
\begin{aligned}
P_1(x)&=\frac{x_1-x}{x_1-x_0}y_0+\frac{x-x_0}{x_1-x_0}y_1\\
&=\frac{x-x_1}{x_0-x_1}y_0+\frac{x-x_0}{x_1-x_0}y_1.
\end{aligned}
$$

![[Kyle Kabasares - Numerical Analysis - Linear interpolant.png|**Fig. 18** The straight line through the two data points defines the linear interpolant.]]

The linear interpolant matches the data at the nodes, $P_1(x_i)=y_i$ for $i=0,1$.

##### Quadratic interpolation

Given $(x_0,y_0)$, $(x_1,y_1)$ and $(x_2,y_2)$ with distinct nodes, form the Lagrange basis polynomials

$$
\begin{aligned}
L_0(x)&=\frac{(x-x_1)(x-x_2)}{(x_0-x_1)(x_0-x_2)},\\
L_1(x)&=\frac{(x-x_0)(x-x_2)}{(x_1-x_0)(x_1-x_2)},\\
L_2(x)&=\frac{(x-x_0)(x-x_1)}{(x_2-x_0)(x_2-x_1)}.
\end{aligned}
$$

Each basis polynomial is quadratic and satisfies the Kronecker delta property

$$
L_i(x_j)=\delta_{ij}=
\begin{cases}
1,&i=j,\\
0,&i\ne j.
\end{cases}
$$

The Lagrange formula $P_2(x)=L_0(x)y_0+L_1(x)y_1+L_2(x)y_2$ has degree at most two and satisfies $P_2(x_0)=y_0$, $P_2(x_1)=y_1$ and $P_2(x_2)=y_2$.

For an example, substitute the data $(0,-1)$, $(1,-1)$ and $(2,7)$ into the formula.

Substituting the three data points gives

$$
\begin{aligned}
P_2(x)
&=\frac{(x-1)(x-2)}{(0-1)(0-2)}(-1)
+\frac{(x-0)(x-2)}{(1-0)(1-2)}(-1)
+\frac{(x-0)(x-1)}{(2-0)(2-1)}(7)\\
&=4x^2-4x-1.
\end{aligned}
$$

In particular, $P_2(0)=-1$, $P_2(1)=-1$ and $P_2(2)=7$.

##### Higher-degree interpolation

For $n+1$ data points $(x_0,y_0),\ldots,(x_n,y_n)$ with distinct nodes, the Lagrange formulas are

$$
L_i(x)=\prod_{\substack{0\le j\le n\\j\ne i}}\frac{x-x_j}{x_i-x_j},
\qquad
P_n(x)=\sum_{i=0}^n L_i(x)y_i.
$$

Each $L_i$ still satisfies $L_i(x_j)=\delta_{ij}$. For instance, the last basis polynomial is $L_n(x)=\prod_{j=0}^{n-1}(x-x_j)/(x_n-x_j)$, with the ratio understood factor by factor.

##### Lagrange interpolation error

Let $x_0,\ldots,x_n$ be distinct nodes in $[a,b]$, and let $P_n$ interpolate $f$ at those nodes. For $f\in C^{n+1}[a,b]$ and an evaluation point $x$ distinct from the nodes, there is a point $\xi$ between the smallest and largest of $x,x_0,\ldots,x_n$ such that

$$
f(x)=P_n(x)+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)(x-x_1)\cdots(x-x_n).
$$

At a node, the error is zero.

The interpolation conditions are $\deg P_n\le n$ and $P_n(x_i)=y_i$. For $f(x)=1/x$, use the nodes $x_0=2$, $x_1=2.75$ and $x_2=4$ to construct $P_2$, then approximate $f(3)$ and determine the error.

$$
\begin{aligned}
P_2(x)
&=\frac{(x-2.75)(x-4)}{(2-2.75)(2-4)}\cdot\frac12\\
&\quad+\frac{(x-2)(x-4)}{(2.75-2)(2.75-4)}\cdot\frac1{2.75}\\
&\quad+\frac{(x-2)(x-2.75)}{(4-2)(4-2.75)}\cdot\frac14\\
&=\frac{x^2}{22}-\frac{35x}{88}+\frac{49}{44}.
\end{aligned}
$$

This gives $P_2(3)=29/88\approx0.32955$. The derivatives are $f'(x)=-x^{-2}$, $f''(x)=2x^{-3}$ and $f^{(3)}(x)=-6x^{-4}$. Substituting into the interpolation error formula gives

$$
f(x)-P_2(x)
=\frac{f^{(3)}(\xi)}{3!}(x-2)(x-2.75)(x-4)
=-\frac{(x-2)(x-2.75)(x-4)}{\xi^4},
$$

where $\xi\in(2,4)$ for an evaluation point $x\in[2,4]$ distinct from the nodes.

Since $2\le\xi\le4$ in the preceding example, $4^{-4}\le \xi^{-4}\le 2^{-4}$ and $|f(x)-P_2(x)|\le |k(x)|/16$, where $k(x)=(x-2)(x-2.75)(x-4)$. To maximize $|k|$ on $[2,4]$, examine the endpoints and the stationary points of $k$.

$$
k'(x)=3x^2-\frac{35}{2}x+\frac{49}{2}=\tfrac12(3x-7)(2x-7).
$$

The stationary points are $7/3$ and $7/2$. Their values are about $0.23$ and $-0.56$, respectively, and the endpoints give zero. The maximum absolute value is $9/16$ at $x=7/2$. Thus the uniform bound is $9/256\approx 0.03516$, of order $10^{-2}$.

At $x=3$ the actual error is

$$
f(3)-P_2(3)=\frac13-\frac{29}{88}=\frac{88-87}{264}=\frac1{264}\approx0.0038.
$$

This is about one ninth of the uniform bound. The bound is larger for two reasons. It uses the worst value $\xi=2$ in $\xi^{-4}$, and it uses the largest value of $|k|$ on the interval, while $|k(3)|=0.25$. With $|k(3)|=0.25$ and $2\le\xi\le4$, the error formula gives $0.25/256\le|f(3)-P_2(3)|\le0.25/16$, that is, $0.00098\le0.0038\le0.0156$. The exact error corresponds to $\xi^4=66$, or $\xi\approx2.85$.

```graph
bounds: [1.78, 0.046, 4.3, -0.05]
height: 400
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[2, 0], [4.12, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[2, -0.04], [2, 0.04]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[2, -0.04], [2, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [2, -0.0428, '2'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2.5, -0.04], [2.5, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [2.5, -0.0428, '2.5'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2.75, -0.04], [2.75, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [2.75, -0.0428, '2.75'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[3, -0.04], [3, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [3, -0.0428, '3'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[3.5, -0.04], [3.5, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [3.5, -0.0428, '3.5'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[4, -0.04], [4, -0.0388]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [4, -0.0428, '4'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, -0.04], [2.0254, -0.04]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.9746, -0.04, '-0.04'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, -0.02], [2.0254, -0.02]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.9746, -0.02, '-0.02'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, 0], [2.0254, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.9746, 0, '0'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, 0.02], [2.0254, 0.02]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.9746, 0.02, '0.02'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, 0.04], [2.0254, 0.04]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.9746, 0.04, '0.04'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [4.1, -0.043, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: curve, def: [[2, 2.01, 2.02, 2.03, 2.04, 2.05, 2.06, 2.07, 2.08, 2.09, 2.1, 2.11, 2.12, 2.13, 2.14, 2.15, 2.16, 2.17, 2.18, 2.19, 2.2, 2.21, 2.22, 2.23, 2.24, 2.25, 2.26, 2.27, 2.28, 2.29, 2.3, 2.31, 2.32, 2.33, 2.34, 2.35, 2.36, 2.37, 2.38, 2.39, 2.4, 2.41, 2.42, 2.43, 2.44, 2.45, 2.46, 2.47, 2.48, 2.49, 2.5, 2.51, 2.52, 2.53, 2.54, 2.55, 2.56, 2.57, 2.58, 2.59, 2.6, 2.61, 2.62, 2.63, 2.64, 2.65, 2.66, 2.67, 2.68, 2.69, 2.7, 2.71, 2.72, 2.73, 2.74, 2.75, 2.76, 2.77, 2.78, 2.79, 2.8, 2.81, 2.82, 2.83, 2.84, 2.85, 2.86, 2.87, 2.88, 2.89, 2.9, 2.91, 2.92, 2.93, 2.94, 2.95, 2.96, 2.97, 2.98, 2.99, 3, 3.01, 3.02, 3.03, 3.04, 3.05, 3.06, 3.07, 3.08, 3.09, 3.1, 3.11, 3.12, 3.13, 3.14, 3.15, 3.16, 3.17, 3.18, 3.19, 3.2, 3.21, 3.22, 3.23, 3.24, 3.25, 3.26, 3.27, 3.28, 3.29, 3.3, 3.31, 3.32, 3.33, 3.34, 3.35, 3.36, 3.37, 3.38, 3.39, 3.4, 3.41, 3.42, 3.43, 3.44, 3.45, 3.46, 3.47, 3.48, 3.49, 3.5, 3.51, 3.52, 3.53, 3.54, 3.55, 3.56, 3.57, 3.58, 3.59, 3.6, 3.61, 3.62, 3.63, 3.64, 3.65, 3.66, 3.67, 3.68, 3.69, 3.7, 3.71, 3.72, 3.73, 3.74, 3.75, 3.76, 3.77, 3.78, 3.79, 3.8, 3.81, 3.82, 3.83, 3.84, 3.85, 3.86, 3.87, 3.88, 3.89, 3.9, 3.91, 3.92, 3.93, 3.94, 3.95, 3.96, 3.97, 3.98, 3.99, 4], [0, 0.0009, 0.0018, 0.0027, 0.0035, 0.0043, 0.005, 0.0057, 0.0064, 0.0071, 0.0077, 0.0083, 0.0089, 0.0094, 0.0099, 0.0104, 0.0109, 0.0113, 0.0117, 0.012, 0.0124, 0.0127, 0.013, 0.0132, 0.0135, 0.0137, 0.0139, 0.014, 0.0141, 0.0143, 0.0143, 0.0144, 0.0144, 0.0145, 0.0145, 0.0144, 0.0144, 0.0143, 0.0142, 0.0141, 0.014, 0.0139, 0.0137, 0.0135, 0.0133, 0.0131, 0.0128, 0.0126, 0.0123, 0.012, 0.0117, 0.0114, 0.0111, 0.0107, 0.0103, 0.01, 0.0096, 0.0092, 0.0088, 0.0083, 0.0079, 0.0074, 0.007, 0.0065, 0.006, 0.0055, 0.005, 0.0045, 0.0039, 0.0034, 0.0028, 0.0023, 0.0017, 0.0012, 0.0006, 0, 0.0006, 0.0012, 0.0018, 0.0024, 0.003, 0.0036, 0.0042, 0.0049, 0.0055, 0.0061, 0.0067, 0.0074, 0.008, 0.0086, 0.0093, 0.0099, 0.0106, 0.0112, 0.0118, 0.0125, 0.0131, 0.0137, 0.0144, 0.015, 0.0156, 0.0162, 0.0169, 0.0175, 0.0181, 0.0187, 0.0193, 0.0199, 0.0205, 0.0211, 0.0217, 0.0222, 0.0228, 0.0233, 0.0239, 0.0244, 0.025, 0.0255, 0.026, 0.0265, 0.027, 0.0275, 0.028, 0.0284, 0.0289, 0.0293, 0.0297, 0.0301, 0.0305, 0.0309, 0.0313, 0.0316, 0.032, 0.0323, 0.0326, 0.0329, 0.0332, 0.0334, 0.0337, 0.0339, 0.0341, 0.0343, 0.0345, 0.0346, 0.0348, 0.0349, 0.035, 0.0351, 0.0351, 0.0351, 0.0352, 0.0351, 0.0351, 0.0351, 0.035, 0.0349, 0.0347, 0.0346, 0.0344, 0.0342, 0.034, 0.0337, 0.0335, 0.0332, 0.0328, 0.0325, 0.0321, 0.0317, 0.0312, 0.0308, 0.0303, 0.0298, 0.0292, 0.0286, 0.028, 0.0273, 0.0267, 0.026, 0.0252, 0.0244, 0.0236, 0.0228, 0.0219, 0.021, 0.0201, 0.0191, 0.0181, 0.017, 0.0159, 0.0148, 0.0137, 0.0125, 0.0112, 0.01, 0.0087, 0.0073, 0.0059, 0.0045, 0.003, 0.0015, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: [[2, 2.01, 2.02, 2.03, 2.04, 2.05, 2.06, 2.07, 2.08, 2.09, 2.1, 2.11, 2.12, 2.13, 2.14, 2.15, 2.16, 2.17, 2.18, 2.19, 2.2, 2.21, 2.22, 2.23, 2.24, 2.25, 2.26, 2.27, 2.28, 2.29, 2.3, 2.31, 2.32, 2.33, 2.34, 2.35, 2.36, 2.37, 2.38, 2.39, 2.4, 2.41, 2.42, 2.43, 2.44, 2.45, 2.46, 2.47, 2.48, 2.49, 2.5, 2.51, 2.52, 2.53, 2.54, 2.55, 2.56, 2.57, 2.58, 2.59, 2.6, 2.61, 2.62, 2.63, 2.64, 2.65, 2.66, 2.67, 2.68, 2.69, 2.7, 2.71, 2.72, 2.73, 2.74, 2.75, 2.76, 2.77, 2.78, 2.79, 2.8, 2.81, 2.82, 2.83, 2.84, 2.85, 2.86, 2.87, 2.88, 2.89, 2.9, 2.91, 2.92, 2.93, 2.94, 2.95, 2.96, 2.97, 2.98, 2.99, 3, 3.01, 3.02, 3.03, 3.04, 3.05, 3.06, 3.07, 3.08, 3.09, 3.1, 3.11, 3.12, 3.13, 3.14, 3.15, 3.16, 3.17, 3.18, 3.19, 3.2, 3.21, 3.22, 3.23, 3.24, 3.25, 3.26, 3.27, 3.28, 3.29, 3.3, 3.31, 3.32, 3.33, 3.34, 3.35, 3.36, 3.37, 3.38, 3.39, 3.4, 3.41, 3.42, 3.43, 3.44, 3.45, 3.46, 3.47, 3.48, 3.49, 3.5, 3.51, 3.52, 3.53, 3.54, 3.55, 3.56, 3.57, 3.58, 3.59, 3.6, 3.61, 3.62, 3.63, 3.64, 3.65, 3.66, 3.67, 3.68, 3.69, 3.7, 3.71, 3.72, 3.73, 3.74, 3.75, 3.76, 3.77, 3.78, 3.79, 3.8, 3.81, 3.82, 3.83, 3.84, 3.85, 3.86, 3.87, 3.88, 3.89, 3.9, 3.91, 3.92, 3.93, 3.94, 3.95, 3.96, 3.97, 3.98, 3.99, 4], [0, -0.0009, -0.0018, -0.0027, -0.0035, -0.0043, -0.005, -0.0057, -0.0064, -0.0071, -0.0077, -0.0083, -0.0089, -0.0094, -0.0099, -0.0104, -0.0109, -0.0113, -0.0117, -0.012, -0.0124, -0.0127, -0.013, -0.0132, -0.0135, -0.0137, -0.0139, -0.014, -0.0141, -0.0143, -0.0143, -0.0144, -0.0144, -0.0145, -0.0145, -0.0144, -0.0144, -0.0143, -0.0142, -0.0141, -0.014, -0.0139, -0.0137, -0.0135, -0.0133, -0.0131, -0.0128, -0.0126, -0.0123, -0.012, -0.0117, -0.0114, -0.0111, -0.0107, -0.0103, -0.01, -0.0096, -0.0092, -0.0088, -0.0083, -0.0079, -0.0074, -0.007, -0.0065, -0.006, -0.0055, -0.005, -0.0045, -0.0039, -0.0034, -0.0028, -0.0023, -0.0017, -0.0012, -0.0006, 0, -0.0006, -0.0012, -0.0018, -0.0024, -0.003, -0.0036, -0.0042, -0.0049, -0.0055, -0.0061, -0.0067, -0.0074, -0.008, -0.0086, -0.0093, -0.0099, -0.0106, -0.0112, -0.0118, -0.0125, -0.0131, -0.0137, -0.0144, -0.015, -0.0156, -0.0162, -0.0169, -0.0175, -0.0181, -0.0187, -0.0193, -0.0199, -0.0205, -0.0211, -0.0217, -0.0222, -0.0228, -0.0233, -0.0239, -0.0244, -0.025, -0.0255, -0.026, -0.0265, -0.027, -0.0275, -0.028, -0.0284, -0.0289, -0.0293, -0.0297, -0.0301, -0.0305, -0.0309, -0.0313, -0.0316, -0.032, -0.0323, -0.0326, -0.0329, -0.0332, -0.0334, -0.0337, -0.0339, -0.0341, -0.0343, -0.0345, -0.0346, -0.0348, -0.0349, -0.035, -0.0351, -0.0351, -0.0351, -0.0352, -0.0351, -0.0351, -0.0351, -0.035, -0.0349, -0.0347, -0.0346, -0.0344, -0.0342, -0.034, -0.0337, -0.0335, -0.0332, -0.0328, -0.0325, -0.0321, -0.0317, -0.0312, -0.0308, -0.0303, -0.0298, -0.0292, -0.0286, -0.028, -0.0273, -0.0267, -0.026, -0.0252, -0.0244, -0.0236, -0.0228, -0.0219, -0.021, -0.0201, -0.0191, -0.0181, -0.017, -0.0159, -0.0148, -0.0137, -0.0125, -0.0112, -0.01, -0.0087, -0.0073, -0.0059, -0.0045, -0.003, -0.0015, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: [[2, 2.01, 2.02, 2.03, 2.04, 2.05, 2.06, 2.07, 2.08, 2.09, 2.1, 2.11, 2.12, 2.13, 2.14, 2.15, 2.16, 2.17, 2.18, 2.19, 2.2, 2.21, 2.22, 2.23, 2.24, 2.25, 2.26, 2.27, 2.28, 2.29, 2.3, 2.31, 2.32, 2.33, 2.34, 2.35, 2.36, 2.37, 2.38, 2.39, 2.4, 2.41, 2.42, 2.43, 2.44, 2.45, 2.46, 2.47, 2.48, 2.49, 2.5, 2.51, 2.52, 2.53, 2.54, 2.55, 2.56, 2.57, 2.58, 2.59, 2.6, 2.61, 2.62, 2.63, 2.64, 2.65, 2.66, 2.67, 2.68, 2.69, 2.7, 2.71, 2.72, 2.73, 2.74, 2.75, 2.76, 2.77, 2.78, 2.79, 2.8, 2.81, 2.82, 2.83, 2.84, 2.85, 2.86, 2.87, 2.88, 2.89, 2.9, 2.91, 2.92, 2.93, 2.94, 2.95, 2.96, 2.97, 2.98, 2.99, 3, 3.01, 3.02, 3.03, 3.04, 3.05, 3.06, 3.07, 3.08, 3.09, 3.1, 3.11, 3.12, 3.13, 3.14, 3.15, 3.16, 3.17, 3.18, 3.19, 3.2, 3.21, 3.22, 3.23, 3.24, 3.25, 3.26, 3.27, 3.28, 3.29, 3.3, 3.31, 3.32, 3.33, 3.34, 3.35, 3.36, 3.37, 3.38, 3.39, 3.4, 3.41, 3.42, 3.43, 3.44, 3.45, 3.46, 3.47, 3.48, 3.49, 3.5, 3.51, 3.52, 3.53, 3.54, 3.55, 3.56, 3.57, 3.58, 3.59, 3.6, 3.61, 3.62, 3.63, 3.64, 3.65, 3.66, 3.67, 3.68, 3.69, 3.7, 3.71, 3.72, 3.73, 3.74, 3.75, 3.76, 3.77, 3.78, 3.79, 3.8, 3.81, 3.82, 3.83, 3.84, 3.85, 3.86, 3.87, 3.88, 3.89, 3.9, 3.91, 3.92, 3.93, 3.94, 3.95, 3.96, 3.97, 3.98, 3.99, 4], [0, -0.0003, -0.0007, -0.001, -0.0012, -0.0015, -0.0018, -0.002, -0.0022, -0.0025, -0.0027, -0.0029, -0.003, -0.0032, -0.0034, -0.0035, -0.0037, -0.0038, -0.0039, -0.004, -0.0041, -0.0042, -0.0042, -0.0043, -0.0044, -0.0044, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0045, -0.0044, -0.0044, -0.0044, -0.0043, -0.0042, -0.0042, -0.0041, -0.004, -0.004, -0.0039, -0.0038, -0.0037, -0.0036, -0.0035, -0.0034, -0.0033, -0.0032, -0.0031, -0.003, -0.0028, -0.0027, -0.0026, -0.0025, -0.0023, -0.0022, -0.0021, -0.0019, -0.0018, -0.0016, -0.0015, -0.0014, -0.0012, -0.0011, -0.0009, -0.0008, -0.0006, -0.0005, -0.0003, -0.0002, 0, 0.0002, 0.0003, 0.0005, 0.0006, 0.0008, 0.0009, 0.0011, 0.0012, 0.0014, 0.0016, 0.0017, 0.0019, 0.002, 0.0022, 0.0023, 0.0025, 0.0026, 0.0028, 0.0029, 0.0031, 0.0032, 0.0034, 0.0035, 0.0036, 0.0038, 0.0039, 0.0041, 0.0042, 0.0043, 0.0045, 0.0046, 0.0047, 0.0048, 0.005, 0.0051, 0.0052, 0.0053, 0.0054, 0.0055, 0.0056, 0.0057, 0.0058, 0.0059, 0.006, 0.0061, 0.0062, 0.0063, 0.0064, 0.0065, 0.0066, 0.0066, 0.0067, 0.0068, 0.0068, 0.0069, 0.007, 0.007, 0.0071, 0.0071, 0.0071, 0.0072, 0.0072, 0.0072, 0.0073, 0.0073, 0.0073, 0.0073, 0.0073, 0.0074, 0.0074, 0.0074, 0.0073, 0.0073, 0.0073, 0.0073, 0.0073, 0.0073, 0.0072, 0.0072, 0.0071, 0.0071, 0.007, 0.007, 0.0069, 0.0069, 0.0068, 0.0067, 0.0066, 0.0066, 0.0065, 0.0064, 0.0063, 0.0062, 0.0061, 0.006, 0.0058, 0.0057, 0.0056, 0.0054, 0.0053, 0.0052, 0.005, 0.0049, 0.0047, 0.0045, 0.0043, 0.0042, 0.004, 0.0038, 0.0036, 0.0034, 0.0032, 0.003, 0.0028, 0.0025, 0.0023, 0.0021, 0.0018, 0.0016, 0.0013, 0.0011, 0.0008, 0.0006, 0.0003, 0]], att: {strokeColor: '#d1495b', strokeWidth: 3}},
  {type: point, def: [2, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [2.75, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [4, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [3, 0.0038], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: text, def: [3.52, 0.0375, '±|k(x)|/16 (bound)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555', useMathJax: false}},
  {type: text, def: [3.25, -0.012, 'f(x) − P₂(x)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [2.98, 0.012, 'x = 3: error 1/264'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#111111', useMathJax: false}}
]
```

**Fig. 18a** Interpolation error $f-P_2$ for $f(x)=1/x$ with nodes $2$, $2.75$ and $4$ (solid), and the bound $\pm|k(x)|/16$ (dashed). The error is zero at the nodes and stays inside the bound. The bound is not sharp, because $\xi^{-4}\le2^{-4}$ is a worst case.

##### Divided differences

Divided differences let us build the interpolating polynomial by reusing previous calculations. The first-order difference at distinct nodes is

$$
f[x_0,x_1]=\frac{f(x_1)-f(x_0)}{x_1-x_0}.
$$

For continuous $f$ differentiable between the nodes, the mean value theorem gives $f[x_0,x_1]=f'(c)$ for some $c$ between them. With nearby nodes and a continuous derivative, $f'((x_0+x_1)/2)$ evaluated at the midpoint is an approximation to this slope. For three distinct nodes, the second-order divided difference is

$$
f[x_0,x_1,x_2]=\frac{f[x_1,x_2]-f[x_0,x_1]}{x_2-x_0}.
$$

For distinct nodes, higher-order divided differences are recursive.

$$
\begin{aligned}
f[x_0,x_1,x_2,x_3]&=\frac{f[x_1,x_2,x_3]-f[x_0,x_1,x_2]}{x_3-x_0},\\
f[x_0,\ldots,x_n]&=\frac{f[x_1,\ldots,x_n]-f[x_0,\ldots,x_{n-1}]}{x_n-x_0}.
\end{aligned}
$$

If $n\ge1$, $f$ has $n$ continuous derivatives on $[\alpha,\beta]$, and $x_0,\ldots,x_n$ are distinct points there, then

$$
f[x_0,\ldots,x_n]=\frac{f^{(n)}(c)}{n!}
$$

for some $c$ between the smallest and largest nodes.

For $f(x)=\cos x$ at $x_0=0.2$, $x_1=0.3$ and $x_2=0.4$,

$$
\begin{aligned}
f[x_1,x_2]&=\frac{\cos(0.4)-\cos(0.3)}{0.4-0.3}\approx-0.3427,\\
f[x_0,x_1]&\approx-0.2473,\\
f[x_0,x_1,x_2]&\approx-0.4772705.
\end{aligned}
$$

Using the midpoint for $c$ in $f''(c)/2!$ gives $-\cos(0.3)/2\approx-0.4776682$. The order of nodes within a divided difference does not affect its value, as illustrated by $f[x_1,x_0]=f[x_0,x_1]$.

##### Newton's divided difference interpolation formula

The interpolant $P_n$ has degree at most $n$ and satisfies $P_n(x_i)=f(x_i)$ for $i=0,\ldots,n$. The first two cases are

$$
\begin{aligned}
P_1(x)&=f(x_0)+(x-x_0)f[x_0,x_1],\\
P_2(x)&=P_1(x)+(x-x_0)(x-x_1)f[x_0,x_1,x_2].
\end{aligned}
$$

For $f(x)=e^x$ and five nodes $x_i$, $i=0,\ldots,4$, construct the interpolant using Newton divided differences.

$$
\begin{aligned}
P_4(x)={}&f(x_0)+f[x_0,x_1](x-x_0)\\
&+f[x_0,x_1,x_2](x-x_0)(x-x_1)\\
&+f[x_0,x_1,x_2,x_3](x-x_0)(x-x_1)(x-x_2)\\
&+f[x_0,x_1,x_2,x_3,x_4](x-x_0)(x-x_1)(x-x_2)(x-x_3).
\end{aligned}
$$

Start with $f[x_0,x_1]=(f(x_1)-f(x_0))/(x_1-x_0)$, and use neighboring entries from each column to build the next column. Each new entry is the difference of the two entries to its left, divided by the distance between the outermost nodes that it uses. The handwritten table in the notes does not match $e^{x_i}$, so the following table uses the nodes $0,0.5,1,1.5,2$ instead.

| $i$ | $x_i$ | $f(x_i)=e^{x_i}$ | First differences | Second differences | Third differences | Fourth difference |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0$ | $0$ | $1.000000$ | $1.297443$ | $0.841679$ | $0.364010$ | $0.118070$ |
| $1$ | $0.5$ | $1.648721$ | $2.139121$ | $1.387693$ | $0.600151$ | — |
| $2$ | $1$ | $2.718282$ | $3.526814$ | $2.287920$ | — | — |
| $3$ | $1.5$ | $4.481689$ | $5.814734$ | — | — | — |
| $4$ | $2$ | $7.389056$ | — | — | — | — |

Row $i$ holds the differences that start at $x_i$. For example,

$$
f[x_1,x_2]=\frac{2.718282-1.648721}{0.5}=2.139121,\qquad
f[x_0,x_1,x_2]=\frac{f[x_1,x_2]-f[x_0,x_1]}{x_2-x_0}=\frac{2.139121-1.297443}{1}=0.841679.
$$

The higher entries follow the same pattern, for example $f[x_1,x_2,x_3]=(f[x_2,x_3]-f[x_1,x_2])/(x_3-x_1)=1.387693$. The first row gives the Newton coefficients:

$$
\begin{aligned}
P_4(x)={}&1+1.297443\,x+0.841679\,x(x-0.5)+0.364010\,x(x-0.5)(x-1)\\
&+0.118070\,x(x-0.5)(x-1)(x-1.5).
\end{aligned}
$$

At $x=0.75$, this gives $P_4(0.75)\approx2.117985$, while $e^{0.75}\approx2.117000$. The error $-9.8\times10^{-4}$ is within the bound $|\psi_4(0.75)|e^2/5!\approx0.0027$ from the error theorem below. The fourth difference also agrees with the derivative property: $0.118070=e^c/4!$ gives $c\approx1.04$, a point inside $[0,2]$.

To add a sixth node, append one row to the table and compute one new entry in each column. The earlier coefficients do not change. This is the main advantage of the Newton form over the Lagrange form.

##### Existence and uniqueness

For $n\ge 0$, distinct nodes $x_0,\ldots,x_n$ and data values $y_0,\ldots,y_n$, there is exactly one polynomial $P_n$ of degree at most $n$ with $P_n(x_i)=y_i$ for each $i$. If $y_i=f(x_i)$, the Lagrange representation is $P_n(x)=\sum_{j=0}^n f(x_j)L_j(x)$.

##### Error theorem

If $f\in C^{n+1}[a,b]$ and $x_0,\ldots,x_n$ are distinct nodes in $[a,b]$, then for $x\in[a,b]$,

$$
f(x)-P_n(x)=\frac{\psi_n(x)}{(n+1)!}f^{(n+1)}(\xi),
\qquad
\psi_n(x)=\prod_{i=0}^n(x-x_i).
$$

The point $\xi$ lies between the minimum and maximum of $x_0,\ldots,x_n,x$.

To derive the error formula using Newton divided differences, construct $P_{n+1}$ interpolating $f$ at the $n+2$ nodes $x_0,\ldots,x_n,x_{n+1}$.

Newton's formula for one additional node is

$$
P_{n+1}(x)=P_n(x)+\left(\prod_{i=0}^n(x-x_i)\right) f[x_0,\ldots,x_n,x_{n+1}].
$$

Set the new node $x_{n+1}=t$, distinct from the existing nodes. Since $P_{n+1}(t)=f(t)$, the error is

$$
f(t)-P_n(t)=\left(\prod_{i=0}^n(t-x_i)\right)f[x_0,\ldots,x_n,t].
$$

Comparing with the derivative form of the error and canceling the nonzero product gives

$$
f[x_0,\ldots,x_n,t]=\frac{f^{(n+1)}(\xi)}{(n+1)!},
$$

where $\xi$ lies between the least and greatest of the nodes and $t$. With $m=n+1$ and $t=x_m$, this is $f[x_0,\ldots,x_m]=f^{(m)}(\xi)/m!$.

##### Spline interpolation

Suppose $n$ data points $(x_i,y_i)$ are given, with $x_1<\cdots<x_n$, $a=x_1$ and $b=x_n$. Seek $s$ on $[a,b]$ with $s(x_i)=y_i$ for $i=1,\ldots,n$. Require continuity of $s'$ and $s''$ for smoothness, and seek to minimize $\int_a^b[s''(x)]^2\,dx$.

The minimization problem has a unique solution, the **natural cubic spline** interpolating the data. It satisfies three properties.

1. On each $[x_{j-1},x_j]$ for $j=2,\ldots,n$, $s$ is a polynomial of degree at most three.
2. The functions $s$, $s'$ and $s''$ are continuous on $[a,b]$.
3. The endpoint second derivatives vanish, $s''(x_1)=s''(x_n)=0$.

##### Constructing the natural cubic spline

Let $M_i=s''(x_i)$ for $i=1,\ldots,n$. Express the spline in terms of these unknowns, then derive equations to solve for them.

On $[x_{j-1},x_j]$, the second derivative of the cubic piece is linear. Interpolate between $s''(x_{j-1})=M_{j-1}$ and $s''(x_j)=M_j$ to obtain

$$
s''(x)=\frac{(x_j-x)M_{j-1}+(x-x_{j-1})M_j}{x_j-x_{j-1}},
\qquad x_{j-1}\le x\le x_j.
$$

Integrate twice on this subinterval and impose the conditions $s(x_{j-1})=y_{j-1}$ and $s(x_j)=y_j$.

Integrating the second derivative twice and enforcing interpolation at the endpoints gives

$$
\begin{aligned}
s(x)
={}&\frac{(x_j-x)^3 M_{j-1}+(x-x_{j-1})^3 M_j}{6(x_j-x_{j-1})}\\
&+\frac{(x_j-x)y_{j-1}+(x-x_{j-1})y_j}{x_j-x_{j-1}}\\
&-\frac{x_j-x_{j-1}}{6}\bigl[(x_j-x)M_{j-1}+(x-x_{j-1})M_j\bigr].
\end{aligned}
$$

Matching the first derivatives at the interior knots gives, for $j=2,\ldots,n-1$,

$$
\begin{aligned}
&\frac{x_j-x_{j-1}}6 M_{j-1}
+\frac{x_{j+1}-x_{j-1}}3 M_j
+\frac{x_{j+1}-x_j}6 M_{j+1}\\
&\qquad=\frac{y_{j+1}-y_j}{x_{j+1}-x_j}
-\frac{y_j-y_{j-1}}{x_j-x_{j-1}}.
\end{aligned}
\tag{4.64}
$$

These $n-2$ equations and the natural conditions $M_1=M_n=0$ from (4.65) determine the $M_i$ and hence $s$.

For the data $(1,1)$, $(2,1/2)$, $(3,1/3)$ and $(4,1/4)$, all node spacings equal one. The system is

$$
\begin{aligned}
\tfrac16 M_1+\tfrac23 M_2+\tfrac16 M_3&=\tfrac13,\\
\tfrac16 M_2+\tfrac23 M_3+\tfrac16 M_4&=\tfrac1{12}.
\end{aligned}
$$

For example, at $j=2$ the right side is $(1/3-1/2)/(3-2)-(1/2-1)/(2-1)=1/3$.

With the natural conditions $M_1=M_4=0$, multiply both equations by $6$:

$$
4M_2+M_3=2,\qquad M_2+4M_3=\tfrac12.
$$

The second equation gives $M_2=\tfrac12-4M_3$. Substitution into the first gives $2-15M_3=2$, so $M_3=0$ and $M_2=1/2$.

On $[2,3]$, the spline formula with $M_2=1/2$, $M_3=0$, $y_2=1/2$ and $y_3=1/3$ gives at $x=2.5$

$$
s(2.5)=\frac{(0.5)^3\cdot\tfrac12}{6}+\left(0.5\cdot\tfrac12+0.5\cdot\tfrac13\right)-\frac16\left(0.5\cdot\tfrac12\right)
\approx0.0104+0.4167-0.0417=0.3854.
$$

The true value is $1/2.5=0.4$, so the error is about $0.015$. With clamped conditions $s'(1)=-1$ and $s'(4)=-1/16$, the same data give $s(2.5)\approx0.4036$, with error about $0.004$. Thus a large part of the natural-spline error comes from the natural end condition $s''(1)=0$, while the true value is $f''(1)=2$.

```graph
bounds: [0.45, 1.22, 4.45, -0.1]
height: 400
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0.8, 0], [4.25, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0.8, 0], [0.8, 1.12]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[1, 0], [1, 0.0168]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1, -0.0392, '1'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, 0], [2, 0.0168]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [2, -0.0392, '2'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[3, 0], [3, 0.0168]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [3, -0.0392, '3'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[4, 0], [4, 0.0168]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [4, -0.0392, '4'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.8, 0.25], [0.8414, 0.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.7586, 0.25, '0.25'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.8, 0.5], [0.8414, 0.5]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.7586, 0.5, '0.5'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.8, 0.75], [0.8414, 0.75]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.7586, 0.75, '0.75'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.8, 1], [0.8414, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.7586, 1, '1'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [4.2, -0.04, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [0.82, 1.13, 'y'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: functiongraph, def: [f:1/x, 0.95, 4.1], att: {strokeColor: '#2455e6', strokeWidth: 2.5, dash: 2}},
  {type: curve, def: [[1, 1.025, 1.05, 1.075, 1.1, 1.125, 1.15, 1.175, 1.2, 1.225, 1.25, 1.275, 1.3, 1.325, 1.35, 1.375, 1.4, 1.425, 1.45, 1.475, 1.5, 1.525, 1.55, 1.575, 1.6, 1.625, 1.65, 1.675, 1.7, 1.725, 1.75, 1.775, 1.8, 1.825, 1.85, 1.875, 1.9, 1.925, 1.95, 1.975, 2, 2.025, 2.05, 2.075, 2.1, 2.125, 2.15, 2.175, 2.2, 2.225, 2.25, 2.275, 2.3, 2.325, 2.35, 2.375, 2.4, 2.425, 2.45, 2.475, 2.5, 2.525, 2.55, 2.575, 2.6, 2.625, 2.65, 2.675, 2.7, 2.725, 2.75, 2.775, 2.8, 2.825, 2.85, 2.875, 2.9, 2.925, 2.95, 2.975, 3, 3.025, 3.05, 3.075, 3.1, 3.125, 3.15, 3.175, 3.2, 3.225, 3.25, 3.275, 3.3, 3.325, 3.35, 3.375, 3.4, 3.425, 3.45, 3.475, 3.5, 3.525, 3.55, 3.575, 3.6, 3.625, 3.65, 3.675, 3.7, 3.725, 3.75, 3.775, 3.8, 3.825, 3.85, 3.875, 3.9, 3.925, 3.95, 3.975, 4], [1, 0.9854, 0.9708, 0.9563, 0.9417, 0.9272, 0.9128, 0.8984, 0.884, 0.8697, 0.8555, 0.8413, 0.8272, 0.8133, 0.7994, 0.7856, 0.772, 0.7585, 0.7451, 0.7318, 0.7188, 0.7058, 0.693, 0.6804, 0.668, 0.6558, 0.6437, 0.6319, 0.6202, 0.6088, 0.5977, 0.5867, 0.576, 0.5655, 0.5553, 0.5454, 0.5358, 0.5264, 0.5173, 0.5085, 0.5, 0.4918, 0.4839, 0.4764, 0.4691, 0.4621, 0.4553, 0.4489, 0.4427, 0.4367, 0.431, 0.4255, 0.4203, 0.4152, 0.4104, 0.4058, 0.4013, 0.3971, 0.393, 0.3891, 0.3854, 0.3818, 0.3784, 0.3751, 0.372, 0.369, 0.3661, 0.3633, 0.3606, 0.358, 0.3555, 0.353, 0.3507, 0.3484, 0.3461, 0.3439, 0.3417, 0.3396, 0.3375, 0.3354, 0.3333, 0.3312, 0.3292, 0.3271, 0.325, 0.3229, 0.3208, 0.3187, 0.3167, 0.3146, 0.3125, 0.3104, 0.3083, 0.3062, 0.3042, 0.3021, 0.3, 0.2979, 0.2958, 0.2937, 0.2917, 0.2896, 0.2875, 0.2854, 0.2833, 0.2812, 0.2792, 0.2771, 0.275, 0.2729, 0.2708, 0.2687, 0.2667, 0.2646, 0.2625, 0.2604, 0.2583, 0.2562, 0.2542, 0.2521, 0.25]], att: {strokeColor: '#d1495b', strokeWidth: 3}},
  {type: point, def: [1, 1], att: {size: 3.5, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [2, 0.5], att: {size: 3.5, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [3, 0.3333], att: {size: 3.5, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [4, 0.25], att: {size: 3.5, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [2.5, 0.3854], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [1.25, 0.95, 'y = 1/x'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [2.55, 0.52, 'natural spline s(x)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [2.45, 0.33, 's(2.5) ≈ 0.385'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'top', strokeColor: '#d1495b', useMathJax: false}}
]
```

**Fig. 18b** Natural cubic spline through $(1,1)$, $(2,1/2)$, $(3,1/3)$ and $(4,1/4)$ (solid) compared with $y=1/x$ (dashed). The spline has $s''=0$ at both ends. On $[3,4]$ it is a straight line, because $M_3=M_4=0$.

##### Cubic spline interpolation

Here the nodes are indexed $x_0,\ldots,x_n$.

1. Each piece $s_j$ is a cubic polynomial on $[x_j,x_{j+1}]$ for $j=0,\ldots,n-1$.
2. The endpoints of each piece interpolate the data, $s_j(x_j)=f(x_j)$ and $s_j(x_{j+1})=f(x_{j+1})$.
3. At $x_{j+1}$ for $j=0,\ldots,n-2$, the adjacent pieces agree, $s_{j+1}(x_{j+1})=s_j(x_{j+1})$.
4. Their first derivatives agree, $s'_{j+1}(x_{j+1})=s'_j(x_{j+1})$.
5. Their second derivatives agree, $s''_{j+1}(x_{j+1})=s''_j(x_{j+1})$.
6. Natural boundary conditions are $s''(x_0)=s''(x_n)=0$. Clamped boundary conditions are $s'(x_0)=f'(x_0)$ and $s'(x_n)=f'(x_n)$.

##### Constructing a cubic spline in local powers

$$
\begin{aligned}
s_j(x)&=a_j+b_j(x-x_j)+c_j(x-x_j)^2+d_j(x-x_j)^3,\\
s_j'(x)&=b_j+2c_j(x-x_j)+3d_j(x-x_j)^2,\\
s_j''(x)&=2c_j+6d_j(x-x_j).
\end{aligned}
$$

Interpolation at $x_j$ gives $a_j=f(x_j)$. Set $h_j=x_{j+1}-x_j$ and define $a_n=f(x_n)$ as well. Interpolation at $x_{j+1}$ gives

$$
a_{j+1}=a_j+b_jh_j+c_jh_j^2+d_jh_j^3,\qquad j=0,\ldots,n-1.
$$

Matching first derivatives gives $b_{j+1}=b_j+2c_jh_j+3d_jh_j^2$ at each interior knot. The formula also holds for $j=n-1$ if $b_n$ is defined as the right endpoint derivative $s'(x_n)$.

For the second derivatives, $s_j''(x_j)=2c_j$. Define $s''(x_n)=2c_n$ at the right endpoint. Matching at $x_{j+1}$ gives

$$
2c_{j+1}=2c_j+6d_jh_j,\qquad
d_j=\frac{c_{j+1}-c_j}{3h_j},\qquad j=0,\ldots,n-1.
$$

Substituting into the interpolation equation yields

$$
a_{j+1}=a_j+b_jh_j+\frac{h_j^2}{3}(2c_j+c_{j+1}),\qquad
b_j=\frac{a_{j+1}-a_j}{h_j}-\frac{h_j}{3}(2c_j+c_{j+1}).
$$

With the formula for $d_{j-1}$, the first-derivative matching equation becomes $b_j=b_{j-1}+h_{j-1}(c_{j-1}+c_j)$. Substitute the expressions for $b_j$ and $b_{j-1}$ and collect coefficients. For $j=1,\ldots,n-1$,

$$
\begin{aligned}
h_{j-1}c_{j-1}+2(h_{j-1}+h_j)c_j+h_jc_{j+1}
&=\frac{3}{h_j}(a_{j+1}-a_j)-\frac{3}{h_{j-1}}(a_j-a_{j-1}).
\end{aligned}
$$

The natural conditions are $c_0=c_n=0$. The spacings $h_j$ and the values $a_j=f(x_j)$ are known. Solve the system $Ac=b$ for $c_j$, then recover $b_j$ and $d_j$ from their formulas.

##### Spline interpolation and error

Data at ordered nodes $a=x_0<x_1<\cdots<x_n=b$ determine a unique natural cubic spline interpolant, satisfying $s''(a)=s''(b)=0$. For sufficiently smooth $f$ and a uniform mesh with $h=x_i-x_{i-1}$, the notes give

$$
\max_{a\le x\le b}|f(x)-s(x)|\le Ch^2.
$$

The constant depends on the endpoint curvatures $f''(a)$ and $f''(b)$ and a bound for $|f^{(4)}|$ on the interval. The $h^2$ term comes from the natural end conditions. If $f''(a)=f''(b)=0$, or if clamped conditions with the exact end slopes are used, the error is $O(h^4)$.

##### Minimizing Lagrange interpolation error with Chebyshev polynomials

A **weight function** on an interval $I$ is integrable, nonnegative and nonzero on a set of positive measure in each nontrivial subinterval. It gives different parts of the interval different importance in an approximation.

![[Kyle Kabasares - Numerical Analysis - Chebyshev weight function.png|**Fig. 19** The weight $w(x)=1/\sqrt{1-x^2}$ increases toward both ends of $(-1,1)$.]]

A set $\{\phi_0,\phi_1,\ldots\}$ is orthogonal on $[a,b]$ with respect to $w$ if

$$
\int_a^b w(x)\phi_j(x)\phi_k(x)\,dx=
\begin{cases}
0,&j\ne k,\\
\alpha_j,&j=k,
\end{cases}
$$

where $\alpha_j>0$ is the squared norm. If every $\alpha_j=1$, the set is orthonormal.

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

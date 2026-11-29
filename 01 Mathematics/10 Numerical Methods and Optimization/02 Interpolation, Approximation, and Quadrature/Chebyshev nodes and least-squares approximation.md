---
title: "Chebyshev nodes and least-squares approximation"
---

> [!TLDR]
> Interpolation at the zeros of a Chebyshev polynomial makes the node factor of the error as small as possible. Least squares fits data or a function by making the sum or integral of squared residuals as small as possible.

## Worked lecture material

This note has two parts. The first part uses Chebyshev polynomials to choose good interpolation nodes. The second part fits a polynomial that does not pass through the data but makes the squared error small.

##### Chebyshev polynomials

The Chebyshev polynomials of the first kind are

$$
T_n(x)=\cos(n\arccos x),\qquad -1\le x\le1,\quad n\ge0.
$$

Under the change of variables $x=\cos\theta$, this becomes $T_n(\cos\theta)=\cos(n\theta)$. The first examples are $T_0(x)=1$, $T_1(x)=x$ and $T_2(x)=2x^2-1$. The polynomials are orthogonal with respect to the weight $w(x)=1/\sqrt{1-x^2}$ on $(-1,1)$.

$$
\int_{-1}^1\frac{T_j(x)T_k(x)}{\sqrt{1-x^2}}\,dx=
\begin{cases}
0,&j\ne k,\\
\alpha_j,&j=k,
\end{cases}
\qquad \alpha_0=\pi,\quad \alpha_j=\frac\pi2\ (j\ge1).
$$

The substitution $x=\cos\theta$ turns this integral into $\int_0^\pi\cos(j\theta)\cos(k\theta)\,d\theta$, which gives these values.

The recursion for $n\ge1$ is $T_{n+1}(x)=2xT_n(x)-T_{n-1}(x)$. For example, $T_3(x)=2x(2x^2-1)-x=4x^3-3x$ and $T_4(x)=2xT_3(x)-T_2(x)=8x^4-8x^2+1$. To derive it, use $\cos(u\pm v)=\cos u\cos v\mp\sin u\sin v$ with $u=n\theta$ and $v=\theta$.

$$
\begin{aligned}
T_{n+1}(x)&=\cos(n\theta)\cos\theta-\sin(n\theta)\sin\theta,\\
T_{n-1}(x)&=\cos(n\theta)\cos\theta+\sin(n\theta)\sin\theta.
\end{aligned}
$$

Adding gives $T_{n+1}(x)+T_{n-1}(x)=2xT_n(x)$.

For the minimum-size property, note that $|T_n(x)|\le1$ on $[-1,1]$ and that for $n\ge1$ the leading term is $2^{n-1}x^n$.

For $n\ge1$, the monic Chebyshev polynomial is $\widetilde T_n(x)=T_n(x)/2^{n-1}=x^n+\text{lower-degree terms}$. The leading term follows by induction from the recurrence. Its maximum absolute value on $[-1,1]$ is $1/2^{n-1}$, and no other monic polynomial of degree $n$ has a smaller maximum on this interval.

```graph
bounds: [-1.25, 1.3, 1.45, -1.3]
height: 400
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
  {type: functiongraph, def: [f:1+0*x, -1, 1], att: {strokeColor: '#555555', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x, -1, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:2*x**2-1, -1, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:4*x**3-3*x, -1, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:8*x**4-8*x**2+1, -1, 1], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: text, def: [1.06, 0.95, 'T₀ = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555', useMathJax: false}},
  {type: text, def: [1.06, 0.75, 'T₁ = x'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [1.06, 0.55, 'T₂'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [1.06, 0.35, 'T₃'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [1.06, 0.15, 'T₄'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [1.4, 0.04, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}}
]
```

**Fig. 19a** The Chebyshev polynomials $T_0,\ldots,T_4$ on $[-1,1]$. Each $T_n$ with $n\ge1$ oscillates between $-1$ and $1$ and touches these values $n+1$ times. Its $n$ zeros crowd toward the ends of the interval.

##### Corollary 8.11 (page 531)

If $f\in C^{n+1}[-1,1]$ and $P_n$ interpolates $f$ at the $n+1$ zeros of $T_{n+1}$, then

$$
\max_{-1\le x\le1}|f(x)-P_n(x)|\le
\frac{1}{2^n(n+1)!}\max_{-1\le x\le1}|f^{(n+1)}(x)|.
$$

The reason is the interpolation error formula $f(x)-P_n(x)=f^{(n+1)}(\xi)\prod_i(x-x_i)/(n+1)!$. The node factor $\prod_i(x-x_i)$ is a monic polynomial of degree $n+1$. At the zeros of $T_{n+1}$ it equals $\widetilde T_{n+1}(x)$, whose maximum $1/2^n$ is the smallest possible.

##### Chebyshev nodes on a general interval

To use the Chebyshev nodes on a general closed interval $[a,b]$, map them from $[-1,1]$ with the change of variables

$$
\widetilde x=\frac{(b-a)x+a+b}{2}.
$$

Under this map the node factor scales by $((b-a)/2)^{n+1}$. The corollary therefore becomes

$$
\max_{a\le\widetilde x\le b}|f(\widetilde x)-\widetilde P_n(\widetilde x)|\le
\frac{1}{2^n(n+1)!}\left(\frac{b-a}{2}\right)^{n+1}\max_{a\le\widetilde x\le b}|f^{(n+1)}(\widetilde x)|.
$$

For $f(x)=xe^x$ on $[0,1.5]$, compare the cubic Lagrange interpolant on four equally spaced nodes with the interpolant on the mapped zeros of $T_4$.

![[Kyle Kabasares - Numerical Analysis - Equally spaced interpolation nodes.png|**Fig. 20** The equally spaced nodes are $0$, $0.5$, $1$ and $1.5$.]]

For the equally spaced nodes, $f(0)=0$, $f(0.5)=\tfrac12e^{1/2}$, $f(1)=e$ and $f(1.5)=1.5e^{1.5}$. Consequently

$$
P_3(x)=L_1(x)\tfrac12e^{1/2}+L_2(x)e+L_3(x)(1.5e^{1.5}),
$$

where

$$
\begin{aligned}
L_1(x)&=\frac{x(x-1)(x-1.5)}{(0.5)(-0.5)(-1)}=4x^3-10x^2+6x,\\
L_2(x)&=\frac{x(x-0.5)(x-1.5)}{(1)(0.5)(-0.5)}=-4x^3+8x^2-3x,\\
L_3(x)&=\frac{x(x-0.5)(x-1)}{(1.5)(1)(0.5)}=\tfrac43 x^3-2x^2+\tfrac23 x.
\end{aligned}
$$

The notes substitute the equally spaced basis polynomials and report $P_3(x)\approx1.38x^3+0.05x^2+1.27x$ using rounded coefficients for $L_3$. With unrounded coefficients, $P_3(x)\approx1.3877x^3+0.0576x^2+1.2730x$.

The four zeros of $T_4$ are $x_j=\cos((2j+1)\pi/8)$, $j=0,1,2,3$. The transformation for $[0,1.5]$ is $\widetilde x=0.75x+0.75$.

| $j$ | $x_j$ | Approximate $x_j$ | Mapped node $\widetilde x_j$ | Value in the notes |
| ---: | --- | ---: | ---: | ---: |
| $0$ | $\cos(\pi/8)$ | $0.9239$ | $1.4429$ | $1.44$ |
| $1$ | $\cos(3\pi/8)$ | $0.3827$ | $1.0370$ | $1.035$ |
| $2$ | $\cos(5\pi/8)$ | $-0.3827$ | $0.4630$ | $0.46$ |
| $3$ | $\cos(7\pi/8)$ | $-0.9239$ | $0.0571$ | $0.05$ |

Using the mapped nodes for $f(x)=xe^x$, form $\widetilde P_3(x)=\sum_{i=0}^3 \widetilde L_i(x)f(\widetilde x_i)$. For instance,

$$
\widetilde L_0(x)=
\frac{(x-\widetilde x_1)(x-\widetilde x_2)(x-\widetilde x_3)}
{(\widetilde x_0-\widetilde x_1)(\widetilde x_0-\widetilde x_2)(\widetilde x_0-\widetilde x_3)}.
$$

The handwritten approximate expansions are

$$
\begin{aligned}
\widetilde L_0(x)&\approx 1.81x^3-2.52x^2+1.02x-0.01,\\
\widetilde L_1(x)&\approx-4.37x^3+8.59x^2-3.4x+0.16,\\
\widetilde L_2(x)&\approx 4.37x^3-11.11x^2+7.17x-0.37,\\
\widetilde L_3(x)&\approx-1.81x^3+5.33x^2-4.79x+1.25.
\end{aligned}
$$

The page reports $\widetilde P_3(x)\approx1.38x^3+0.04x^2+1.30x-0.01$.

**Result of the comparison.** The two cubics look almost the same, so compare their errors. On $[0,1.5]$, the maximum error is about $0.031$ for the equally spaced nodes, near $x\approx1.32$. It is about $0.021$ for the mapped Chebyshev nodes, at the endpoint $x=1.5$. Both values are below the Chebyshev bound with $n=3$ and $\max|f^{(4)}|=\max|(x+4)e^x|=5.5e^{1.5}$:

$$
\frac{(0.75)^4\,5.5e^{1.5}}{2^3\,4!}\approx0.041.
$$

The bound applies only to the Chebyshev nodes. The equally spaced nodes give a larger maximum error because their node factor is large near the ends of the interval.

```graph
bounds: [-0.2, 0.04, 1.75, -0.047]
height: 420
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, 0], [1.62, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0, -0.036], [0, 0.036]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0.25, -0.036], [0.25, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.25, -0.0385, '0.25'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.5, -0.036], [0.5, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.5, -0.0385, '0.5'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.75, -0.036], [0.75, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.75, -0.0385, '0.75'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[1, -0.036], [1, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1, -0.0385, '1'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[1.25, -0.036], [1.25, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.25, -0.0385, '1.25'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[1.5, -0.036], [1.5, -0.0349]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1.5, -0.0385, '1.5'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -0.03], [0.0194, -0.03]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, -0.03, '-0.03'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -0.02], [0.0194, -0.02]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, -0.02, '-0.02'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -0.01], [0.0194, -0.01]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, -0.01, '-0.01'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0], [0.0194, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, 0, '0'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.01], [0.0194, 0.01]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, 0.01, '0.01'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.02], [0.0194, 0.02]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, 0.02, '0.02'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.03], [0.0194, 0.03]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.0194, 0.03, '0.03'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [1.6, -0.039, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [0.02, 0.0365, 'error'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: curve, def: [[0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1, 1.01, 1.02, 1.03, 1.04, 1.05, 1.06, 1.07, 1.08, 1.09, 1.1, 1.11, 1.12, 1.13, 1.14, 1.15, 1.16, 1.17, 1.18, 1.19, 1.2, 1.21, 1.22, 1.23, 1.24, 1.25, 1.26, 1.27, 1.28, 1.29, 1.3, 1.31, 1.32, 1.33, 1.34, 1.35, 1.36, 1.37, 1.38, 1.39, 1.4, 1.41, 1.42, 1.43, 1.44, 1.45, 1.46, 1.47, 1.48, 1.49, 1.5], [0, -0.0026, -0.0051, -0.0074, -0.0095, -0.0114, -0.0132, -0.0148, -0.0163, -0.0176, -0.0187, -0.0198, -0.0207, -0.0215, -0.0221, -0.0227, -0.0231, -0.0234, -0.0236, -0.0237, -0.0237, -0.0236, -0.0235, -0.0232, -0.0229, -0.0225, -0.0221, -0.0215, -0.0209, -0.0203, -0.0196, -0.0188, -0.018, -0.0172, -0.0163, -0.0154, -0.0145, -0.0135, -0.0125, -0.0115, -0.0105, -0.0095, -0.0084, -0.0074, -0.0063, -0.0052, -0.0042, -0.0031, -0.0021, -0.001, 0, 0.001, 0.002, 0.003, 0.0039, 0.0048, 0.0057, 0.0066, 0.0074, 0.0082, 0.009, 0.0097, 0.0104, 0.0111, 0.0117, 0.0122, 0.0127, 0.0132, 0.0136, 0.014, 0.0143, 0.0146, 0.0148, 0.015, 0.0151, 0.0152, 0.0152, 0.0151, 0.015, 0.0149, 0.0147, 0.0144, 0.0141, 0.0137, 0.0133, 0.0128, 0.0123, 0.0117, 0.0111, 0.0104, 0.0097, 0.0089, 0.0081, 0.0072, 0.0063, 0.0053, 0.0043, 0.0033, 0.0022, 0.0011, 0, -0.0012, -0.0023, -0.0036, -0.0048, -0.006, -0.0073, -0.0086, -0.0099, -0.0111, -0.0124, -0.0137, -0.015, -0.0162, -0.0175, -0.0187, -0.0199, -0.0211, -0.0222, -0.0233, -0.0243, -0.0253, -0.0262, -0.0271, -0.0279, -0.0286, -0.0293, -0.0298, -0.0303, -0.0307, -0.0309, -0.031, -0.031, -0.0309, -0.0306, -0.0302, -0.0297, -0.0289, -0.028, -0.0269, -0.0256, -0.0241, -0.0224, -0.0205, -0.0184, -0.016, -0.0133, -0.0104, -0.0072, -0.0038, 0]], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.2, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27, 0.28, 0.29, 0.3, 0.31, 0.32, 0.33, 0.34, 0.35, 0.36, 0.37, 0.38, 0.39, 0.4, 0.41, 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.57, 0.58, 0.59, 0.6, 0.61, 0.62, 0.63, 0.64, 0.65, 0.66, 0.67, 0.68, 0.69, 0.7, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76, 0.77, 0.78, 0.79, 0.8, 0.81, 0.82, 0.83, 0.84, 0.85, 0.86, 0.87, 0.88, 0.89, 0.9, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1, 1.01, 1.02, 1.03, 1.04, 1.05, 1.06, 1.07, 1.08, 1.09, 1.1, 1.11, 1.12, 1.13, 1.14, 1.15, 1.16, 1.17, 1.18, 1.19, 1.2, 1.21, 1.22, 1.23, 1.24, 1.25, 1.26, 1.27, 1.28, 1.29, 1.3, 1.31, 1.32, 1.33, 1.34, 1.35, 1.36, 1.37, 1.38, 1.39, 1.4, 1.41, 1.42, 1.43, 1.44, 1.45, 1.46, 1.47, 1.48, 1.49, 1.5], [0.0144, 0.0114, 0.0087, 0.0061, 0.0037, 0.0015, -0.0006, -0.0025, -0.0042, -0.0058, -0.0073, -0.0086, -0.0097, -0.0108, -0.0117, -0.0125, -0.0132, -0.0137, -0.0142, -0.0146, -0.0148, -0.015, -0.0151, -0.015, -0.015, -0.0148, -0.0145, -0.0142, -0.0139, -0.0134, -0.0129, -0.0124, -0.0118, -0.0111, -0.0105, -0.0097, -0.009, -0.0082, -0.0074, -0.0065, -0.0057, -0.0048, -0.0039, -0.003, -0.0021, -0.0012, -0.0003, 0.0006, 0.0016, 0.0025, 0.0034, 0.0043, 0.0051, 0.006, 0.0068, 0.0077, 0.0085, 0.0092, 0.01, 0.0107, 0.0114, 0.012, 0.0127, 0.0132, 0.0138, 0.0143, 0.0148, 0.0152, 0.0156, 0.0159, 0.0162, 0.0165, 0.0167, 0.0168, 0.017, 0.017, 0.017, 0.017, 0.0169, 0.0168, 0.0166, 0.0164, 0.0161, 0.0158, 0.0154, 0.015, 0.0145, 0.014, 0.0135, 0.0129, 0.0122, 0.0115, 0.0108, 0.0101, 0.0093, 0.0084, 0.0076, 0.0067, 0.0057, 0.0048, 0.0038, 0.0028, 0.0018, 0.0007, -0.0003, -0.0014, -0.0024, -0.0035, -0.0046, -0.0057, -0.0067, -0.0078, -0.0088, -0.0098, -0.0108, -0.0118, -0.0127, -0.0136, -0.0145, -0.0153, -0.016, -0.0167, -0.0174, -0.0179, -0.0184, -0.0188, -0.0191, -0.0193, -0.0194, -0.0194, -0.0193, -0.0191, -0.0187, -0.0182, -0.0175, -0.0167, -0.0157, -0.0145, -0.0132, -0.0117, -0.0099, -0.008, -0.0058, -0.0034, -0.0008, 0.0021, 0.0052, 0.0086, 0.0123, 0.0163, 0.0206]], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: point, def: [0, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0.5, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [1, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [1.5, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [1.4429, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [1.037, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0.463, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0.0571, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: line, def: [[0, 0.031], [1.5, 0.031]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true, dash: 2}},
  {type: line, def: [[0, -0.031], [1.5, -0.031]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true, dash: 2}},
  {type: text, def: [0.03, 0.028, 'equally spaced nodes, max 0.031'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'bottom', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [0.62, 0.0215, 'Chebyshev nodes, max 0.021'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}}
]
```

**Fig. 20a** Interpolation errors $f-P_3$ (equally spaced nodes, dots) and $f-\widetilde P_3$ (mapped Chebyshev nodes, crosses) for $f(x)=xe^x$ on $[0,1.5]$. The Chebyshev error has more even peaks, and its largest peak is about one third smaller. The dashed lines mark $\pm0.031$.

The Chebyshev error does not equioscillate exactly, because the factor $f^{(4)}(\xi)$ also changes along the interval. The node factor $\prod_i(x-\widetilde x_i)$ does equioscillate.

##### Interpolation with Chebyshev polynomials

Discrete orthogonality at the Chebyshev nodes $x_0,\ldots,x_n$ gives an efficient formula. The constant term is weighted by one half.

$$
P_n(x)=\tfrac12 c_0T_0(x)+\sum_{i=1}^n c_iT_i(x),\qquad
c_i=\frac{2}{n+1}\sum_{k=0}^n f(x_k)T_i(x_k),\quad i=0,\ldots,n.
$$

##### Least-squares approximations

Interpolation forces the approximation through every data point. With many noisy data points, this is not useful. Least squares instead chooses a simple model, such as a line, and makes the total squared misfit as small as possible.

##### Discrete least-squares approximation

For data fitting, choose a polynomial $P_n$ that minimizes the sum of squared residuals $\sum_i(y_i-P_n(x_i))^2$.

![[Kyle Kabasares - Numerical Analysis - Least-squares line.png|**Fig. 21** A line fitted to scattered data points. The objective measures each residual in the data value at its given abscissa.]]

##### Linear least-squares approximation

Given $m$ data points $(x_i,y_i)$, find the line $P_1(x)=a_0+a_1x$ that minimizes the least-squares error

$$
E_2(a_0,a_1)=\frac12\sum_{i=1}^m\bigl(y_i-(a_0+a_1x_i)\bigr)^2.
\tag{1}
$$

Set the partial derivatives with respect to $a_0$ and $a_1$ to zero.

$$
\begin{aligned}
0=\frac{\partial E_2}{\partial a_0}&=-\sum_{i=1}^m(y_i-a_0-a_1x_i),\\
0=\frac{\partial E_2}{\partial a_1}&=-\sum_{i=1}^m x_i(y_i-a_0-a_1x_i).
\end{aligned}
$$

Collecting the coefficients gives the normal equations.

$$
\begin{bmatrix}
m & \sum_i x_i\\
\sum_i x_i & \sum_i x_i^2
\end{bmatrix}
\begin{bmatrix}a_0\\a_1\end{bmatrix}
=
\begin{bmatrix}\sum_i y_i\\ \sum_i x_iy_i\end{bmatrix}.
$$

The matrix on the left is $A^{\mathsf T}A$, where $A$ has rows $(1,x_i)$.

$$
A^{\mathsf T}A=
\begin{bmatrix}
1 & 1 & \cdots & 1\\
x_1 & x_2 & \cdots & x_m
\end{bmatrix}
\begin{bmatrix}
1 & x_1\\
1 & x_2\\
\vdots & \vdots\\
1 & x_m
\end{bmatrix}.
$$

Write the normal equations as $A^{\mathsf T}A\mathbf a=A^{\mathsf T}\mathbf y$, with $\mathbf a=(a_0,a_1)^{\mathsf T}$ and $\mathbf y=(y_1,\ldots,y_m)^{\mathsf T}$.

Find the least-squares line for $(0,6)$, $(1,0)$ and $(2,0)$. Then

$$
A=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix},\qquad
A^{\mathsf T}=\begin{bmatrix}1&1&1\\0&1&2\end{bmatrix},
\qquad
\mathbf y=\begin{bmatrix}6\\0\\0\end{bmatrix}.
$$

The products are $A^{\mathsf T}A=\begin{bmatrix}3&3\\3&5\end{bmatrix}$ and $A^{\mathsf T}\mathbf y=(6,0)^{\mathsf T}$. Thus

$$
\mathbf a=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf y
=\frac16\begin{bmatrix}5&-3\\-3&3\end{bmatrix}
\begin{bmatrix}6\\0\end{bmatrix}
=\frac16\begin{bmatrix}30\\-18\end{bmatrix}
=\begin{bmatrix}5\\-3\end{bmatrix}.
$$

The fitted line is $y=5-3x$. As a check, the residuals are $6-5=1$, $0-2=-2$ and $0-(-1)=1$. They sum to zero, and their sum weighted by $x_i$ is $0\cdot1+1\cdot(-2)+2\cdot1=0$, as the normal equations require.

##### Continuous least squares

For continuous least squares, approximate a function $f\in C[a,b]$ with $P_n(x)=\sum_{k=0}^n a_kx^k$. Choose the coefficients to minimize

$$
E_2(a_0,\ldots,a_n)=\int_a^b(f(x)-P_n(x))^2\,dx.
$$

A necessary condition at a minimum is $\partial E_2/\partial a_j=0$ for $j=0,\ldots,n$.

In the monomial basis, the $n+1$ normal equations for the $n+1$ coefficients are

$$
\sum_{k=0}^n a_k\int_a^b x^{j+k}\,dx=\int_a^b x^j f(x)\,dx,\qquad j=0,\ldots,n.
\tag{*}
$$

On $[0,1]$, the coefficient $\int_0^1 x^{j+k}\,dx=1/(j+k+1)$ is an entry of the Hilbert matrix, a classic example of an ill-conditioned matrix. This makes the normal equations difficult to solve numerically. The notes motivate using a basis of special polynomials, such as Chebyshev polynomials with their corresponding weight.

##### Linear independence of a polynomial basis

The functions $\phi_0,\ldots,\phi_n$ are **linearly independent** on $[a,b]$ if

$$
\sum_{j=0}^n c_j\phi_j(x)=0\quad\text{for all }x\in[a,b]
$$

implies $c_0=\cdots=c_n=0$. If a nontrivial combination vanishes, the functions are linearly dependent.

##### Theorem

If $\phi_j$ has degree exactly $j$ for each $j=0,\ldots,n$, then $\{\phi_0,\ldots,\phi_n\}$ is linearly independent on any interval $[a,b]$ with $a<b$. Write $\Pi_n$ for the space of polynomials of degree at most $n$.

If $\phi_0,\ldots,\phi_n$ are linearly independent polynomials in $\Pi_n$, they form a basis. Every $P_n\in\Pi_n$ can be written as $P_n(x)=\sum_{j=0}^n c_j\phi_j(x)$.

If $\phi_0,\ldots,\phi_n$ form an orthogonal set for the weight $w$ on $[a,b]$, the weighted least-squares approximation from their span is

$$
P_n(x)=\sum_{j=0}^n a_j\phi_j(x),\qquad
a_j=\frac{\displaystyle\int_a^b w(x)\phi_j(x)f(x)\,dx}
{\displaystyle\int_a^b w(x)\phi_j(x)^2\,dx}.
$$

With an orthogonal basis, the normal-equation matrix is diagonal. Each coefficient then comes from one integral, and no ill-conditioned system must be solved. For the Chebyshev basis with $w(x)=1/\sqrt{1-x^2}$, the denominators are $\alpha_0=\pi$ and $\alpha_j=\pi/2$.

## Course review list

- Linear interpolation uses a polynomial of degree at most one that agrees with the data at the nodes.
- Review quadratic interpolation with Lagrange polynomials, higher-degree interpolation, and first- and second-order Newton divided differences.
- For splines, review natural and clamped boundary conditions, the construction of a cubic spline interpolant, its properties, and its error.
- For Chebyshev polynomials, review their properties and orthogonality with respect to the weight, why their zeros matter for minimizing the interpolation error, and how to use the error formula. Know how to extend the construction to an arbitrary interval.

Recommended textbook examples include Example 1 on page 106, Example 2 on page 108, Examples 3 and 4 on page 111, Example 1 on page 124, an example on page 144 whose number was overwritten, Example 2 on page 148, and Example 1 on page 531.

| Section | Pages | Recommended exercises |
| --- | --- | --- |
| 3.2 | 113–114 | 1(a,b), 2(a), 3, 15 |
| 3.5 | 158–159 | 1, 3(a), 5(a), 11, 12 |
| 8.3 | 533–534 | 1, 3, 5(a) |

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

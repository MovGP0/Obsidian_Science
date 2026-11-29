---
title: "Bisection, fixed-point, Newton, and secant iterations"
---

> [!TLDR]
> Bisection, fixed-point iteration, Newton's method, and the secant method find roots of $f(x)=0$ with linear, linear, quadratic, and order-1.62 convergence. Faster methods need more information or a closer start.

## Worked lecture material

This note compares four iterative root solvers. Each method makes a sequence $x_0,x_1,x_2,\ldots$ that approaches a root $x^*$. The methods differ in what they need and in how fast the error decreases.

| Method | Information needed | Convergence | Main risk |
| --- | --- | --- | --- |
| Bisection | A bracket $[a,b]$ with $f(a)f(b)<0$ | Linear: the error bound halves at each step | Slow |
| Fixed-point iteration | A map $g$ with $g(x^*)=x^*$ and $\lvert g'\rvert<1$ near $x^*$ | Linear, with factor about $\lvert g'(x^*)\rvert$ | Diverges for a bad choice of $g$ |
| Newton's method | $f$ and $f'$, and a start close to $x^*$ | Quadratic for a simple root | Diverges from a bad start or where $f'\approx0$ |
| Secant method | $f$ and two starting values | Order $(1+\sqrt5)/2\approx1.62$ | Same as Newton |

The sections below derive each method, prove its convergence result, and then compare all four on one test equation.

##### Solutions of nonlinear equations in one variable

Find $x^*$ with $f(x^*)=0$ for continuous $f$ on $[a,b]$.

1. For $f(x)=x-1$ on $[0,2]$, the root is $x^*=1$.
2. For $f(x)=\sin x$ on $[0,2\pi]$, the roots are $0$, $\pi$ and $2\pi$.
3. For $f(x)=10\cosh(x/4)-x$ on $\mathbb R$, the graph stays above the axis and there are no real roots. Here $\cosh t=(e^t+e^{-t})/2$.

![[Kyle Kabasares - Numerical Analysis - Function without real roots.png|**Fig. 7** A curve lying entirely above the horizontal axis.]]
![[Kyle Kabasares - Numerical Analysis - Successive root estimates.png|**Fig. 8** Trial points $p_1,p_2,p_3,\ldots$ approaching a root between endpoints with opposite function signs.]]

An iterative method can stop when the change between approximations or the residual is sufficiently small. Common tests, used individually or together, are

$$
|p_{k+1}-p_k|<\mathrm{atol},\qquad
\frac{|p_{k+1}-p_k|}{|p_k|}<\mathrm{rtol}\quad(p_k\ne 0),\qquad
|f(p_{k+1})|<\mathrm{ftol}.
$$

A small step does not always mean a small error, and a small residual does not always mean that $p_{k+1}$ is near the root. For this reason, codes often use two of these tests together.

##### Intermediate value theorem and bisection

If $f$ is continuous on $[a,b]$ and $k$ lies between $f(a)$ and $f(b)$, some $c\in[a,b]$ satisfies $f(c)=k$. In particular, if $f(a)f(b)<0$, there is a root $c\in(a,b)$.

![[Kyle Kabasares - Numerical Analysis - Intermediate value theorem.png|**Fig. 9** A continuous curve with opposite signs at $a$ and $b$ crosses the horizontal axis.]]

Bisection uses this theorem again and again. Evaluate $f$ at the midpoint of the bracket. Keep the half in which the sign changes. The root stays inside the bracket, and the bracket length halves at each step.

For a continuous function with $f(a)f(b)<0$, bisection generates midpoint approximations $p_n$ to a root $p$ with

$$
|p_n-p|\le\frac{b-a}{2^n},\qquad n\ge1.
$$

If the initial midpoint is counted as step zero, the bound at step $n$ is $(b-a)/2^{n+1}$. Equating this bound to a tolerance gives $n=\log_2((b-a)/(2\,\mathrm{tol}))$, rounded upward for an integer step count.

For $f(x)=x^3+4x^2-10$, $f(1)=-5$ and $f(2)=14$, so there is a root in $[1,2]$. To reach $10^{-4}$, the notes write $\log_2(5000)$ and give a rough estimate of $15$ steps. The logarithm is about $12.29$, so the stated bound guarantees the tolerance by step $13$ with zero-based indexing, or by midpoint $14$ when counting from one. The textbook gives the method as Algorithm 2.1.

For a second example, take $f(x)=3x-e^x$ on $[1,2]$. Since $f(1)\approx0.28$ and $f(2)\approx-1.39$, the intermediate value theorem guarantees a root. The first three brackets and midpoints are as follows.

| $n$ | $a$ | $b$ | $p_n$ | $f(p_n)$ |
| ---: | ---: | ---: | ---: | ---: |
| $1$ | $1$ | $2$ | $3/2$ | $0.01831$ |
| $2$ | $3/2$ | $2$ | $7/4$ | $-0.50460$ |
| $3$ | $3/2$ | $7/4$ | $13/8$ | $-0.20342$ |

At each step, the new bracket is the half in which $f$ changes sign. After step $3$ the root lies in $[3/2,13/8]$.

##### Rates of convergence

Iterative methods produce sequences, so the speed of convergence is important. Definition 1.18 takes sequences $\beta_n\to 0$ and $\alpha_n\to\alpha$. If a constant $K>0$ satisfies $|\alpha_n-\alpha|\le K|\beta_n|$ for all sufficiently large $n$, then $\alpha_n$ converges to $\alpha$ at rate $O(\beta_n)$.

For a step size $h$, write $e_h=O(h^\ell)$ if there are constants $\ell,c>0$ such that $|e_h|\le ch^\ell$ for all sufficiently small $h>0$. In a discretization with $h=1/n$, the comparison sequence is $\beta_n=1/n^\ell=h^\ell$. For $e_h=\alpha_n-\alpha$, the rate condition becomes $|e_h|\le Kh^\ell$.

If $e_h\approx kh^\ell$ and $e_{2h}\approx k(2h)^\ell$, then $e_{2h}/e_h\approx2^\ell$. Estimate the order from two step sizes using

$$
\ell\approx\log_2\left(\frac{|e_{2h}|}{|e_h|}\right).
$$

If the exact solution $\alpha$ is unknown, use a very accurate reference solution or construct a test problem with a known solution.

##### Convergence orders

For sufficiently large $n$, the error in $\alpha_n\to\alpha$ may satisfy one of these bounds.

- **Linear convergence** has $|\alpha_{n+1}-\alpha|\le q|\alpha_n-\alpha|$ for a constant $0<q<1$.
- **Quadratic convergence** has $|\alpha_{n+1}-\alpha|\le M|\alpha_n-\alpha|^2$ for some constant $M>0$.
- **Superlinear convergence** has $|\alpha_{n+1}-\alpha|\le q_n|\alpha_n-\alpha|$ for a sequence $q_n\to0$.

A useful way to read these definitions is to count correct decimal digits. With linear convergence and $q=0.1$, each step adds about one digit. With quadratic convergence, the number of correct digits about doubles at each step once the error is small.

For bisection, the bound $|p_n-p|\le (b-a)/2^n$ is halved at each iteration. Bisection converges given a sign-changing bracket for a continuous function and allows the required number of iterations to be estimated analytically. It needs a starting bracket and is difficult to extend to more general settings.

Bisection's error bound $E_n=(b-a)/2^n$ has $E_{n+1}/E_n=1/2$, a linear rate. A faster method could aim for quadratic convergence, $|p_{n+1}-p|\le M|p_n-p|^2$. Bisection uses function signs on a bracket with $f(a)f(b)<0$. It can provide a starting value for a faster method that uses derivatives of $f$.

##### From roots to fixed points

Using derivative information may speed up root finding, although it can complicate the convergence analysis. One way to study such methods is to reformulate the equation as a fixed-point problem.

A **fixed point** of $g$ is a number $p$ such that $g(p)=p$. Given $f$, set $g(x)=x-f(x)$ so that $g(p)=p$ exactly when $f(p)=0$. Conversely, take $f(x)=x-g(x)$. More generally,

$$
g(x)=x-\omega(x)f(x).
$$

Where $\omega$ is nonzero, the fixed points are precisely the roots of $f$. Choosing $\omega(x)$ using derivatives of $f$ may make fixed-point iteration converge faster.

For $g(x)=e^{-x}$ on $[0.2,1.2]$, start at $x_0=1$. The first iterates are $x_1=g(x_0)=e^{-1}\approx0.368$ and $x_2=g(x_1)=e^{-e^{-1}}\approx0.692$.

![[Kyle Kabasares - Numerical Analysis - Exponential fixed-point iteration.png|**Fig. 10** The iterates for $g(x)=e^{-x}$ alternate around the intersection of $y=g(x)$ and $y=x$.]]

```graph
bounds: [-0.12, 1.35, 1.32, -0.12]
height: 480
width: 520
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, 0], [1.25, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0, 0], [0, 1.25]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0.2, 0], [0.2, 0.0187]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.2, -0.0438, '0.2'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.4, 0], [0.4, 0.0187]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.4, -0.0438, '0.4'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.6, 0], [0.6, 0.0187]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.6, -0.0438, '0.6'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0.8, 0], [0.8, 0.0187]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0.8, -0.0438, '0.8'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[1, 0], [1, 0.0187]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [1, -0.0438, '1'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.2], [0.015, 0.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 0.2, '0.2'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.4], [0.015, 0.4]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 0.4, '0.4'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.6], [0.015, 0.6]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 0.6, '0.6'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0.8], [0.015, 0.8]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 0.8, '0.8'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 1], [0.015, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 1, '1'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 1.2], [0.015, 1.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.015, 1.2, '1.2'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [1.26, -0.03, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [0.02, 1.26, 'y'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: functiongraph, def: [f:x, 0, 1.2], att: {strokeColor: '#555555', strokeWidth: 2}},
  {type: functiongraph, def: [f:exp(-x), 0, 1.2], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: curve, def: [[1, 1, 0.3679, 0.3679, 0.6922, 0.6922, 0.5005, 0.5005, 0.6062, 0.6062, 0.5454, 0.5454, 0.5796, 0.5796, 0.5601], [0, 0.3679, 0.3679, 0.6922, 0.6922, 0.5005, 0.5005, 0.6062, 0.6062, 0.5454, 0.5454, 0.5796, 0.5796, 0.5601, 0.5601]], att: {strokeColor: '#d1495b', strokeWidth: 1.8}},
  {type: point, def: [1, 0], att: {size: 2, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [1, 0.03, 'x₀'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}},
  {type: point, def: [0.3679, 0], att: {size: 2, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [0.3679, 0.03, 'x₁'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}},
  {type: point, def: [0.6922, 0], att: {size: 2, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [0.6922, 0.03, 'x₂'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}},
  {type: point, def: [0.5005, 0], att: {size: 2, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [0.5005, 0.03, 'x₃'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}},
  {type: point, def: [0.5671, 0.5671], att: {size: 4, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: text, def: [1.05, 1.13, 'y = x'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555', useMathJax: false}},
  {type: text, def: [0.08, 0.98, 'y = e⁻ˣ'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [0.72, 0.6, 'x* ≈ 0.567'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#111111', useMathJax: false}}
]
```

**Fig. 10a** Cobweb diagram for $x_{k+1}=e^{-x_k}$ from $x_0=1$. A vertical step goes to the curve $y=e^{-x}$, and a horizontal step goes back to $y=x$. The iterates spiral in to $x^*\approx0.567$.

The spiral has a simple reason. Near the fixed point, $x_{k+1}-x^*\approx g'(x^*)(x_k-x^*)$ with $g'(x^*)=-e^{-x^*}=-x^*\approx-0.567$. The negative sign makes the iterates alternate around $x^*$. Because $|g'(x^*)|<1$, each step multiplies the error by about $0.57$.

##### Fixed-point iteration algorithm

Given a scalar equation $f(x)=0$, choose $g$ such that $f(x)=0$ is equivalent to $g(x)=x$.

1. Start from an initial guess $x_0$.
2. For $k=0,1,2,\ldots$, compute $x_{k+1}=g(x_k)$ until the latest iterate satisfies the termination criterion.

The aim is to approximate a point $x^*$ satisfying $x^*=g(x^*)$. For the same initial guess, convergence can depend strongly on which $g$ is used. Possible choices include

$$
g(x)=x-f(x),\qquad g(x)=x+2f(x),\qquad g(x)=x-\frac{f(x)}{f'(x)}
$$

where the last expression is defined. They all have the general form $g(x)=x-\omega(x)f(x)$.

For continuous $g$ on $[a,b]$, the main questions are whether there is a fixed point in the interval, whether it is unique, whether the iterates converge to it, how fast they converge, and what failure to converge says about existence.

Textbook Example 1 takes $g(x)=x^2-2$. A fixed point satisfies $p=p^2-2$, hence $0=p^2-p-2=(p-2)(p+1)$. The fixed points are $2$ and $-1$.

![[Kyle Kabasares - Numerical Analysis - Quadratic fixed points.png|**Fig. 11** A fixed point occurs at each intersection of $y=x^2-2$ with $y=x$.]]

Here $g'(x)=2x$, so $|g'(2)|=4$ and $|g'(-1)|=2$. Both fixed points repel nearby iterates, so plain iteration with this $g$ converges to neither of them, except from starting points that land exactly on a fixed point.

##### Fixed-point theorem

If $g\in C[a,b]$ and $a\le g(x)\le b$ for every $x\in[a,b]$, then $g$ has a fixed point $x^*\in[a,b]$. If $g'$ also exists on $(a,b)$ and some constant $0\le q<1$ satisfies $|g'(x)|\le q$ throughout $(a,b)$, the fixed point is unique.

##### Proof of the fixed-point theorem

The proof has two parts. Existence uses the intermediate value theorem on $g(x)-x$. Uniqueness uses the mean value theorem and the bound $q<1$.

###### Existence

Since $g$ maps $[a,b]$ into itself, $g(a)\ge a$ and $g(b)\le b$. Equality at either endpoint gives a fixed point. Otherwise define $\phi(x)=g(x)-x$, so $\phi(a)>0$ and $\phi(b)<0$. The intermediate value theorem gives $x^*\in(a,b)$ with $\phi(x^*)=0$.

###### Uniqueness

Suppose $x^*$ and $y^*$ are distinct fixed points. By the mean value theorem, for some $c$ between them,

$$
|x^*-y^*|=|g(x^*)-g(y^*)|=|g'(c)||x^*-y^*|\le q|x^*-y^*|
$$

with $q<1$. Thus $|x^*-y^*|=0$, contradicting distinctness.

##### Convergence of fixed-point iteration

Take $x_0\in[a,b]$ and define $x_{k+1}=g(x_k)$ for $k\ge0$. The iterates stay in $[a,b]$. Applying the mean value theorem at each step gives

$$
|x_k-x^*|=|g(x_{k-1})-g(x^*)|\le q|x_{k-1}-x^*|
\le\cdots\le q^k|x_0-x^*|.
$$

Because $q^k\to0$, the iterates converge to $x^*$. The error satisfies the linear bound $e_{k+1}\le qe_k$, where $e_k=|x_k-x^*|$.

A local version of this result is often easier to use. If $g'$ is continuous and $|g'(x^*)|<1$, then $|g'|\le q<1$ on a small interval around $x^*$, and iteration from a start in that interval converges. If $|g'(x^*)|>1$, the iterates move away from $x^*$.

##### Introduction to simple fixed-point iteration

Write $f(x)=\operatorname{id}(x)-h(x)$ with the identity map $\operatorname{id}(x)=x$. The root equation becomes $\operatorname{id}(x)=h(x)$, or $x=h(x)$. This is an open method, so convergence depends on the map and the initial guess. Closed methods maintain a bracket. The notes encourage deriving the method from the intersection instead of memorizing the updates.

Start with $x_i$ on the line $y=x$. The sketch traces the values $v_1=\operatorname{id}(x_i)$, $v_2=h(v_1)$, $v_3=\operatorname{id}(v_2)$, $v_4=h(v_3)$, and so on. The identity map copies each new value to the input of the next application of $h$.

![[Kyle Kabasares - Numerical Analysis - Fixed-point cobweb.png|**Fig. 12** Successive vertical and horizontal steps between $y=h(x)$ and $y=x$ approach the intersection in the convergent case.]]

For a separate example, use $g(x)=x^2+3/16$. A fixed point obeys $p^2-p+3/16=0$. With $a=1$, $b=-1$ and $c=3/16$, the quadratic formula gives

$$
p=\frac{1\pm\sqrt{1-4(3/16)}}2=\frac{1\pm1/2}2.
$$

The fixed points are $p=1/4$ and $p=3/4$. The derivative $g'(x)=2x$ decides their type. At $p=1/4$, $g'(1/4)=1/2$, so this fixed point attracts nearby iterates and the error about halves at each step. At $p=3/4$, $g'(3/4)=3/2$, so this fixed point repels nearby iterates. For example, $x_0=0.5$ gives $x_1=0.4375$ and $x_2\approx0.379$, which move toward $1/4$.

Fixed-point iteration, also called Picard iteration here, is easy to implement and analyze, and each step can be cheap. The contraction condition provides a convergence guarantee on an invariant interval. Choosing a suitable $g$ can be difficult, and convergence is often linear.

The **order** is the exponent $p$ in an error bound $e_{n+1}\le Ce_n^p$. For the fixed-point iteration the mean value theorem gives $e_{n+1}=|g'(\xi)|e_n$ for some $\xi$ between $x_n$ and $x^*$. In the linear case, $p=1$ and the factor is controlled by $|g'(\xi)|$. If this is about $0.3$, the new error is about $3/10$ of the preceding one.

##### Newton's method

The fixed-point view also explains how to get faster convergence. If $g'(x^*)=0$, the linear term in the error disappears, and the error decreases faster than linearly. Newton's choice of $\omega$ gives exactly this property.

To seek faster convergence, use the fixed-point form $g(x)=x-\omega(x)f(x)$. Choosing $\omega(x)=1/f'(x)$ where $f'(x)\ne0$ gives Newton's method.

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)},\qquad k=0,1,2,\ldots.
$$

For this $g$, $g'(x)=f(x)f''(x)/f'(x)^2$, so $g'(x^*)=0$ at a simple root.

##### Deriving Newton's method

For $f\in C^2[a,b]$, Taylor's theorem at $x_k$ gives

$$
f(x)=f(x_k)+(x-x_k)f'(x_k)+\frac{(x-x_k)^2}{2!}f''(\xi_k),
$$

with $\xi_k$ between $x_k$ and $x$. For an affine function the remainder vanishes. Setting $f(x^*)=0$ then gives

$$
f'(x_k)(x^*-x_k)=-f(x_k),\qquad
x^*=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

For a nonlinear function, use the same equation to find the zero of the tangent-line approximation.

![[Kyle Kabasares - Numerical Analysis - Newton tangent construction.png|**Fig. 13** Newton's method takes the horizontal intercept of each tangent as the next iterate.]]

The tangent at $(x_0,f(x_0))$ has point-slope form $y-f(x_0)=f'(x_0)(x-x_0)$. At its intercept $x_1$, $0=f(x_0)+f'(x_0)(x_1-x_0)$, so $x_1=x_0-f(x_0)/f'(x_0)$. Repeating this construction gives $x_{k+1}=x_k-f(x_k)/f'(x_k)$. The next question is when these iterates converge.

##### Convergence of Newton's method

Assume $f\in C^2[a,b]$ and $x^*$ is a root with $f'(x^*)\ne0$. By continuity, $f'$ stays nonzero near $x^*$. Taylor's theorem at $x_k$ gives

$$
0=f(x^*)=f(x_k)+(x^*-x_k)f'(x_k)+\frac{(x^*-x_k)^2}{2}f''(\xi_k),
$$

where $\xi_k$ lies between $x_k$ and $x^*$. Divide by $f'(x_k)$ and use $f(x_k)/f'(x_k)=x_k-x_{k+1}$. With the signed error $e_k=x^*-x_k$,

$$
e_{k+1}=-\frac{f''(\xi_k)}{2f'(x_k)}e_k^2.
$$

Close to the root, the factor approaches $M=-f''(x^*)/(2f'(x^*))$, so the constant-coefficient model is $Me_{k+1}\approx(Me_k)^2$. Repeated squaring in that model drives $Me_k$ to zero if $|Me_0|<1$. For a local convergence bound, choose a positive constant that bounds the magnitude of the error coefficient in a neighborhood of $x^*$. A sufficiently close initial guess stays in that neighborhood.

Recall that $x^*-x_{n+1}\approx-[f''(x^*)/(2f'(x^*))](x^*-x_n)^2$. With a sufficiently close initial guess, a nonzero derivative at the root, and continuous derivatives through second order near it, Newton's method converges at least quadratically.

For a root $x^*$, the mean value theorem gives $f(x_n)=f(x_n)-f(x^*)=f'(\xi_n)(x_n-x^*)$ for $\xi_n$ between $x_n$ and $x^*$. Near a simple root, $f'(\xi_n)\approx f'(x_n)$, so the Newton step estimates the remaining signed error.

$$
x^*-x_n=-\frac{f(x_n)}{f'(\xi_n)}\approx-\frac{f(x_n)}{f'(x_n)}=x_{n+1}-x_n.
$$

Combining this estimate with the quadratic error formula gives a way to estimate the asymptotic constant using only iterates.

$$
\frac{|x_{n+2}-x_{n+1}|}{|x_{n+1}-x_n|^2}\approx
\left|\frac{f''(x^*)}{2f'(x^*)}\right|.
$$

For $f(x)=x^3+4x^2-10$, the root is $x^*\approx1.365230$, and $|f''(x^*)/(2f'(x^*))|\approx0.490$. From $x_0=1.5$, the errors are about $1.35\times10^{-1}$, $8.10\times10^{-3}$, $3.20\times10^{-5}$ and $5.0\times10^{-10}$. The ratio $3.20\times10^{-5}/(8.10\times10^{-3})^2\approx0.49$ agrees with the constant.

##### Order of convergence (Definition 2.7)

Let $x_n\to x^*$ with $x_n\ne x^*$ for all $n$. If there are positive constants $\alpha$ and $\lambda$ such that

$$
\lim_{n\to\infty}\frac{|x_{n+1}-x^*|}{|x_n-x^*|^\alpha}=\lambda,
$$

the order of convergence is $\alpha$ and the asymptotic error constant is $\lambda$. Convergence is linear when $\alpha=1$ and $\lambda<1$, and quadratic when $\alpha=2$. The notes compare ordinary fixed-point iteration with $g(x)=x-f(x)$ to Newton's choice $g(x)=x-f(x)/f'(x)$ as typical linear and quadratic cases, respectively.

![[Kyle Kabasares - Numerical Analysis - Linear and quadratic convergence.png|**Fig. 14** Sketch comparing how many iterations two convergence rates take to reach an error of $10^{-6}$.]]

##### The secant method

Newton's method needs $f'$. If the derivative is expensive or unknown, replace the tangent by a secant line through the last two iterates.

Start with two guesses $x_0$ and $x_1$. The secant passes through $(x_0,f(x_0))$ and $(x_1,f(x_1))$.

![[Kyle Kabasares - Numerical Analysis - Secant line construction.png|**Fig. 15** A secant through two points on the curve gives a new estimate at its horizontal intercept.]]

Equate the ratios on the secant and cross-multiply.

$$
\begin{aligned}
\frac{x-x_1}{x-x_0}&=\frac{y-f(x_1)}{y-f(x_0)},\\
(x-x_1)(y-f(x_0))&=(x-x_0)(y-f(x_1)),\\
y(x_0-x_1)&=(x-x_1)f(x_0)-(x-x_0)f(x_1).
\end{aligned}
$$

The right side can be grouped as $(x-x_1)(f(x_0)-f(x_1))+(x_0-x_1)f(x_1)$. Thus

$$
y=f(x_1)+(x-x_1)\frac{f(x_1)-f(x_0)}{x_1-x_0}.
$$

At the intercept $x_2$, set $y=0$ and solve to obtain

$$
x_2=x_1-\frac{f(x_1)}{[f(x_1)-f(x_0)]/(x_1-x_0)}.
$$

The divided difference in the denominator approximates the derivative when the two guesses are close.

The secant update for $n\ge1$ is

$$
x_{n+1}=x_n-\frac{f(x_n)}{[f(x_n)-f(x_{n-1})]/(x_n-x_{n-1})}.
$$

In the usual local convergence case of a simple root with $f''(x^*)\ne 0$, the order is $\alpha=(1+\sqrt5)/2\approx1.62$ and

$$
\lim_{n\to\infty}\frac{|x^*-x_{n+1}|}{|x^*-x_n|^\alpha}
=\left|\frac{f''(x^*)}{2f'(x^*)}\right|^{\alpha-1}=C.
$$

Thus the next error is asymptotically $C$ times the current error raised to $\alpha$.

The order is lower than Newton's order $2$, but each secant step needs only one new function value and no derivative. Two secant steps have an order of about $1.62^2\approx2.6$. Per unit of work, the secant method is therefore often faster than Newton's method.

##### Comparison on one equation

Apply all four methods to $f(x)=x^3+4x^2-10$, with root $x^*\approx1.3652300$. Bisection starts from $[1,2]$. Fixed-point iteration uses $g(x)=\sqrt{10/(x+4)}$ from $x_0=1.5$, with $|g'(x^*)|\approx0.127$. Newton's method starts from $x_0=1.5$. The secant method starts from $x_0=1$ and $x_1=2$.

```graph
bounds: [-2.6, 1.8, 26.5, -16.9]
height: 440
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, -15], [20.8, -15]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0, -15], [0, 0.6]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[0, -15], [0, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [0, -15.546, '0'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[2, -15], [2, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [2, -15.546, '2'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[4, -15], [4, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [4, -15.546, '4'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[6, -15], [6, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [6, -15.546, '6'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[8, -15], [8, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [8, -15.546, '8'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[10, -15], [10, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [10, -15.546, '10'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[12, -15], [12, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [12, -15.546, '12'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[14, -15], [14, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [14, -15.546, '14'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[16, -15], [16, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [16, -15.546, '16'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[18, -15], [18, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [18, -15.546, '18'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[20, -15], [20, -14.766]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [20, -15.546, '20'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -15], [0.2496, -15]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, -15, '10⁻¹⁵'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -12], [0.2496, -12]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, -12, '10⁻¹²'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -9], [0.2496, -9]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, -9, '10⁻⁹'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -6], [0.2496, -6]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, -6, '10⁻⁶'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, -3], [0.2496, -3]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, -3, '10⁻³'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[0, 0], [0.2496, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-0.2496, 0, '10⁰'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [10.4, -16.2, 'iteration k'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [0.1, 0.7, 'error |xₖ − x*|'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: curve, def: [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [-0.8704, -0.9384, -2.0101, -1.2779, -1.668, -2.2325, -2.7083, -2.7102, -5.3604, -3.0122, -3.3152, -3.6202, -3.9292, -4.2466, -4.5824, -4.9627, -5.4857, -6.2621, -5.8663, -6.3906]], att: {strokeColor: '#e76f51', strokeWidth: 2}},
  {type: point, def: [1, -0.8704], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [2, -0.9384], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [3, -2.0101], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [4, -1.2779], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [5, -1.668], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [6, -2.2325], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [7, -2.7083], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [8, -2.7102], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [9, -5.3604], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [10, -3.0122], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [11, -3.3152], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [12, -3.6202], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [13, -3.9292], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [14, -4.2466], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [15, -4.5824], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [16, -4.9627], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [17, -5.4857], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [18, -6.2621], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [19, -5.8663], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [20, -6.3906], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: curve, def: [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [-0.8704, -1.7739, -2.6683, -3.5638, -4.4592, -5.3547, -6.2501, -7.1455, -8.0409, -8.9363, -9.8317, -10.7271, -11.6226, -12.5178, -13.413, -14.2918]], att: {strokeColor: '#2a9d8f', strokeWidth: 2}},
  {type: point, def: [0, -0.8704], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [1, -1.7739], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [2, -2.6683], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [3, -3.5638], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [4, -4.4592], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [5, -5.3547], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [6, -6.2501], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [7, -7.1455], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [8, -8.0409], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [9, -8.9363], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [10, -9.8317], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [11, -10.7271], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [12, -11.6226], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [13, -12.5178], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [14, -13.413], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [15, -14.2918], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: curve, def: [[0, 1, 2, 3, 4, 5, 6, 7], [-0.4374, -0.1974, -0.9911, -1.5784, -2.8581, -4.7421, -7.91, -12.9616]], att: {strokeColor: '#7b3fa0', strokeWidth: 2}},
  {type: point, def: [0, -0.4374], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [1, -0.1974], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [2, -0.9911], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [3, -1.5784], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [4, -2.8581], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [5, -4.7421], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [6, -7.91], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [7, -12.9616], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: curve, def: [[0, 1, 2, 3], [-0.8704, -2.0913, -4.4948, -9.2993]], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: point, def: [0, -0.8704], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [1, -2.0913], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [2, -4.4948], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [3, -9.2993], att: {size: 2.5, face: 'o', fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: curve, def: [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [-0.301, -0.6021, -0.9031, -1.2041, -1.5051, -1.8062, -2.1072, -2.4082, -2.7093, -3.0103, -3.3113, -3.6124, -3.9134, -4.2144, -4.5154, -4.8165, -5.1175, -5.4185, -5.7196, -6.0206]], att: {strokeColor: '#e76f51', strokeWidth: 1.5, dash: 2}},
  {type: text, def: [14, -6.9, 'bound (b − a)/2ᵏ'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [15.2, -3.6, 'bisection (ratio about 1/2)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [9.6, -9, 'fixed point, g(x) = √(10/(x+4))'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [7.3, -13.6, 'secant'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#7b3fa0', useMathJax: false}},
  {type: text, def: [3.4, -9.8, 'Newton'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}}
]
```

**Fig. 15a** Error $|x_k-x^*|$ against the iteration number $k$ on a logarithmic scale for $x^3+4x^2-10=0$. A straight line means linear convergence. The dashed line is the bisection bound $(b-a)/2^k$. After three Newton steps the error is $5\times10^{-10}$, and the next iterate equals $x^*$ in double precision.

On this scale, linear convergence gives a straight line. Its slope is $\log_{10}$ of the error factor: about $-0.3$ per step for bisection ($1/2$) and about $-0.9$ per step for the fixed-point map ($0.127$). The actual bisection error is not monotone, but it stays below the bound. The Newton and secant curves bend downward because the number of correct digits grows by a factor at each step.

```manim
const { Axes, Text, Line, DashedLine, Dot, VGroup, Create, FadeIn, FadeOut, Transform } = manim;

// f(x) = x^3 + 4x^2 - 10 with root x* = 1.36523; Newton from x0 = 2, secant from x0 = 1, x1 = 2.
const f = (x) => x ** 3 + 4 * x ** 2 - 10;
const df = (x) => 3 * x ** 2 + 8 * x;
const root = 1.3652300134140969;
const axes = new Axes({ xRange: [0.9, 2.1, 0.1], yRange: [-8, 16, 4], xLength: 7, yLength: 6.2, tips: false }).shift([-3.1, -0.3, 0]);
const graph = axes.plot(f, { xRange: [0.9, 2.1], color: '#ffffff', strokeWidth: 3 });
const ticks = [1, 1.5, 2].map((x) => new Text({ text: String(x), fontSize: 22, color: '#bbbbbb' }).moveTo(axes.c2p(x, -1.3)));
const fLab = new Text({ text: 'f(x) = x³ + 4x² − 10', fontSize: 26, color: '#ffffff' }).moveTo(axes.c2p(1.3, 13));
scene.add(axes, ...ticks);
await scene.play(new Create(graph, { duration: 1 }), new FadeIn(fLab));

const sup = { '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' };
const sub = ['₀', '₁', '₂', '₃', '₄', '₅', '₆', '₇'];
const fmt = (e) => { const [m, p] = e.toExponential(1).split('e'); return m + ' × 10' + p.replace('+', '').split('').map((c) => sup[c]).join(''); };
const column = (title, color, x) => new Text({ text: title, fontSize: 30, color }).moveTo([x, 3.3, 0]);
const rows = (errs, color, x) => errs.map((e, k) => new Text({ text: 'e' + sub[k] + ' = ' + fmt(e), fontSize: 24, color }).moveTo([x, 2.65 - 0.55 * k, 0]));

// Newton: the next iterate is where the tangent meets the axis.
let title = new Text({ text: 'Newton: tangent line', fontSize: 30, color: '#fc6255' }).moveTo([-3.1, 3.6, 0]);
await scene.play(new FadeIn(title));
const nHead = column('Newton', '#fc6255', 2.6);
await scene.play(new FadeIn(nHead));
let x = 2; const nErr = [Math.abs(x - root)]; const nObjs = [];
let nRows = rows(nErr, '#fc6255', 2.6); await scene.play(new FadeIn(nRows[0]));
for (let k = 0; k < 4; k++) {
  const xn = x - f(x) / df(x); nErr.push(Math.abs(xn - root));
  const p = new Dot({ point: axes.c2p(x, f(x)), color: '#fc6255', radius: 0.06 });
  const v = new DashedLine({ start: axes.c2p(x, 0), end: axes.c2p(x, f(x)), color: '#888888' });
  const t = new Line({ start: axes.c2p(x, f(x)), end: axes.c2p(xn, 0), color: '#fc6255', strokeWidth: 3 });
  const q = new Dot({ point: axes.c2p(xn, 0), color: '#fc6255', radius: 0.05 });
  nObjs.push(p, v, t, q);
  const row = rows(nErr, '#fc6255', 2.6)[k + 1];
  await scene.play(new Create(v, { duration: 0.35 }), new FadeIn(p, { duration: 0.35 }));
  await scene.play(new Create(t, { duration: 0.6 }), new FadeIn(q, { duration: 0.6 }), new FadeIn(row, { duration: 0.6 }));
  nRows.push(row); x = xn;
}
await scene.wait(0.8);

// Secant: the next iterate is where the chord through the last two points meets the axis.
const nextTitle = new Text({ text: 'Secant: chord line', fontSize: 30, color: '#83c167' }).moveTo([-3.1, 3.6, 0]);
await scene.play(new FadeOut(new VGroup(...nObjs)), new Transform(title, nextTitle));
const sHead = column('Secant', '#83c167', 5.4);
await scene.play(new FadeIn(sHead));
let a = 1, b = 2; const sErr = [Math.abs(a - root), Math.abs(b - root)];
const sRows = rows(sErr, '#83c167', 5.4);
await scene.play(new FadeIn(sRows[0]), new FadeIn(sRows[1]));
const sObjs = [];
for (let k = 0; k < 5; k++) {
  const c = b - f(b) * (b - a) / (f(b) - f(a)); sErr.push(Math.abs(c - root));
  const pa = new Dot({ point: axes.c2p(a, f(a)), color: '#83c167', radius: 0.06 });
  const pb = new Dot({ point: axes.c2p(b, f(b)), color: '#83c167', radius: 0.06 });
  const far = Math.abs(a - c) > Math.abs(b - c) ? a : b;
  const chord = new Line({ start: axes.c2p(far, f(far)), end: axes.c2p(c, 0), color: '#83c167', strokeWidth: 3 });
  const q = new Dot({ point: axes.c2p(c, 0), color: '#83c167', radius: 0.05 });
  sObjs.push(pa, pb, chord, q);
  const row = rows(sErr, '#83c167', 5.4)[k + 2];
  await scene.play(new FadeIn(pa, { duration: 0.3 }), new FadeIn(pb, { duration: 0.3 }), new Create(chord, { duration: 0.7 }));
  await scene.play(new FadeIn(q, { duration: 0.4 }), new FadeIn(row, { duration: 0.4 }));
  a = b; b = c;
}
const note = new Text({ text: 'Correct digits: Newton doubles them, secant multiplies them by about 1.6.', fontSize: 24, color: '#ffffff' }).moveTo([0, -3.75, 0]);
await scene.play(new FadeIn(note));
await scene.wait(2);
```

**Fig. 15b** Newton tangents from $x_0=2$ and secant lines from $x_0=1$, $x_1=2$ on $x^3+4x^2-10$. The error lists show that the exponent about doubles at each Newton step and grows by a factor of about $1.6$ at each secant step.

##### Exercises on existence and Newton's hypotheses

A fixed-point exercise considers $g(x)=x^4+x^2+x+1$. The equation $g(x)=x$ reduces to $x^4+x^2+1=0$, which has no real solution.

The next questions list $|x|$ on $[-1,1]$, $e^x\sin x$ on $[10^6,10^8]$, and $|x|$ on $[1,100]$, with handwritten answers “no,” “yes,” and “yes.” These answers match the check $f\in C^2[a,b]$. The local Newton convergence theorem also needs a root with nonzero derivative and a sufficiently close starting point. In particular, $|x|$ has no root in $[1,100]$, and the quadratic convergence theorem does not apply at its cusp at $0$.

**Homework 4 review**

On $[-1,2]$, let

$$
f(x)=x^4-8x^3+24x^2-32x+16,\qquad
g(x)=x-\mu f(x),\qquad \mu=\frac1{100}.
$$

Check existence and uniqueness of a fixed point of $g$. To apply the interval form of the existence theorem, check that $g$ maps the interval into itself. Since this $g$ is increasing there, its extrema occur at the endpoints.

![[Kyle Kabasares - Numerical Analysis - Endpoint test for the iteration map.png|**Fig. 16** The sketch uses the endpoints to bound the range of the increasing iteration map.]]

For the uniqueness test, look for $k\in(0,1)$ such that $|g'(x)|\le k$. Differentiating the Homework 4 map gives

$$
|g'(x)|=\left|1-\frac1{100}(4x^3-24x^2+48x-32)\right|.
$$

The handwritten triangle-inequality estimate gives $k=0.92$ and concludes uniqueness. Factoring the polynomial gives $f(x)=(x-2)^4$, so $g'(x)=1-(x-2)^3/25>1$ on $[-1,2)$. The proposed contraction bound fails, and $g(-1)=-1.81$ is outside the interval. The fixed-point equation itself still gives the unique point $x=2$.

The Taylor-remainder examples and the chapter review list from the same lecture are in [[Taylor error bounds and finite-digit arithmetic]].

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

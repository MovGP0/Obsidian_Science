---
title: "Linearization, phase portraits, and nonlinear maps"
---

> [!TLDR]
> Near an equilibrium, replace a nonlinear system by its Jacobian; the eigenvalues then classify the equilibrium as a sink, source, saddle, spiral, or center. Discrete maps such as the logistic map can oscillate or cycle where the continuous equation does not.

A nonlinear system is usually hard to solve. Near an equilibrium, however, the deviations are small, and a small deviation obeys an approximately linear system. This note first shows how to get that linear system (the Jacobian), then classifies all linear 2D systems by their eigenvalues, applies both steps to a predator–prey model, and finally turns to difference equations, where time moves in steps.

## Linearization near an equilibrium

### Taylor approximation

In one variable, the quadratic Taylor approximation near $a$ is

$$
f(x)\approx f(a)+f'(a)(x-a)+\frac12 f''(a)(x-a)^2.
$$

For a function of two variables near $(x_0,y_0)$, the first-order Taylor approximation is the tangent plane,

$$
f(x,y)\approx f(x_0,y_0)+f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0).
$$

### The Jacobian

Consider $x'=f_1(x,y)$, $y'=f_2(x,y)$. At an equilibrium $(x_{\mathrm e},y_{\mathrm e})$, both right-hand sides vanish, so the constant term of each Taylor approximation is zero. Only the linear terms remain. For the deviations $u=x-x_{\mathrm e}$ and $v=y-y_{\mathrm e}$,

$$
\frac{d}{dt}\begin{pmatrix}u\\v\end{pmatrix}
\approx J\begin{pmatrix}u\\v\end{pmatrix},
\qquad
J=\left.
\begin{pmatrix}
\partial f_1/\partial x & \partial f_1/\partial y\\
\partial f_2/\partial x & \partial f_2/\partial y
\end{pmatrix}
\right|_{(x_{\mathrm e},y_{\mathrm e})}.
$$

The coefficient matrix is the Jacobian evaluated at the equilibrium. Each row holds the two partial derivatives of one right-hand side.

**When is the linear picture reliable?** If no eigenvalue of $J$ has zero real part (a hyperbolic equilibrium), the nonlinear system near the equilibrium has the same type as its linearization: a sink stays a sink, a saddle stays a saddle. If the eigenvalues are purely imaginary (a linear center), the small nonlinear terms can turn the closed orbits into slow spirals, and a separate argument is necessary. The predator–prey model below is an example of such an argument.

### Example A: a source

Find the type of the equilibrium $(0,0)$ of

$$
\frac{dx}{dt}=f_1(x,y)=3x-y^2,\qquad
\frac{dy}{dt}=f_2(x,y)=\sin y-x.
$$

Both right-hand sides are zero at $(0,0)$. The partial derivatives are

$$
f_{1x}=3,\quad f_{1y}=-2y,\qquad
f_{2x}=-1,\quad f_{2y}=\cos y.
$$

At the origin the linear approximations are $f_1\approx3x$ and $f_2\approx-x+y$. Thus

$$
J=\left.
\begin{pmatrix}f_{1x}&f_{1y}\\ f_{2x}&f_{2y}\end{pmatrix}
\right|_{(0,0)}
=\begin{pmatrix}3&0\\-1&1\end{pmatrix},
\qquad
\frac d{dt}\begin{pmatrix}x\\y\end{pmatrix}
\approx J\begin{pmatrix}x\\y\end{pmatrix}.
$$

The characteristic equation is $(3-\lambda)(1-\lambda)=0$, giving $\lambda_1=3$ and $\lambda_2=1$. Solving the corresponding homogeneous systems gives

$$
\begin{aligned}
J-3I&=\begin{pmatrix}0&0\\-1&-2\end{pmatrix},
& \vec v_1&=\begin{pmatrix}2\\-1\end{pmatrix},\\
J-I&=\begin{pmatrix}2&0\\-1&0\end{pmatrix},
& \vec v_2&=\begin{pmatrix}0\\1\end{pmatrix}.
\end{aligned}
$$

Near $(0,0)$ the dynamics are approximately

$$
\vec x(t)\approx c_1e^{3t}\begin{pmatrix}2\\-1\end{pmatrix}
+c_2e^t\begin{pmatrix}0\\1\end{pmatrix}.
$$

Both eigenvalues are positive, so the origin is a source.

### Example B: a saddle

Examine the behavior near $(0,0)$ for

$$
x'=f_1(x,y)=2x-y-x^2,\qquad
y'=f_2(x,y)=x-2y+y^2.
$$

The derivatives are $f_{1x}=2-2x$, $f_{1y}=-1$, $f_{2x}=1$, and $f_{2y}=-2+2y$. At the origin the first-order terms are $f_1\approx2x-y$ and $f_2\approx x-2y$:

$$
\frac d{dt}\begin{pmatrix}x\\y\end{pmatrix}
\approx\begin{pmatrix}2&-1\\1&-2\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

The characteristic equation is

$$
\begin{vmatrix}2-\lambda&-1\\1&-2-\lambda\end{vmatrix}
=(2-\lambda)(-2-\lambda)+1=\lambda^2-3=0,
$$

so $\lambda=\pm\sqrt3$. One eigenvalue is positive and one is negative, so the origin is a saddle. The unstable direction ($\lambda=\sqrt3$) is $\vec v=(1,\,2-\sqrt3)^{\mathsf T}\approx(1,\,0.27)^{\mathsf T}$, and the stable direction ($\lambda=-\sqrt3$) is $\vec v=(1,\,2+\sqrt3)^{\mathsf T}\approx(1,\,3.73)^{\mathsf T}$. The equilibrium is hyperbolic, so the nonlinear system also has a saddle at the origin.

## Linear 2D systems

### Solution by eigenvectors

For $\vec x\in\mathbb R^n$ with $d\vec x/dt=A\vec x$, the solution is $\vec x(t)=e^{At}\vec x(0)$ (see [[Linear systems and matrix exponential calculations]]). If $A$ is diagonalizable, write $A=PDP^{-1}$. The columns of $P$ are the eigenvectors $\vec v_1,\ldots,\vec v_n$, and the diagonal of $D$ holds the corresponding eigenvalues $\lambda_1,\ldots,\lambda_n$. The power series gives, here for $n=3$,

$$
\begin{aligned}
e^{At}
&=I+At+\frac{A^2t^2}{2!}+\cdots\\
&=P\left(I+Dt+\frac{D^2t^2}{2!}+\cdots\right)P^{-1}
=Pe^{Dt}P^{-1},\\
e^{Dt}
&=\begin{pmatrix}
e^{\lambda_1t}&0&0\\
0&e^{\lambda_2t}&0\\
0&0&e^{\lambda_3t}
\end{pmatrix}.
\end{aligned}
$$

For a two-dimensional system $\vec x'=A\vec x$, the origin $\vec x=(0,0)^{\mathsf T}$ is always an equilibrium. Use coordinates $x_1,x_2$ along the two eigenvectors. Then

$$
x_1(t)=c_1e^{\lambda_1t},\qquad x_2(t)=c_2e^{\lambda_2t},
$$

and the initial point determines the constants. Each eigenvalue tells what happens along its own eigenvector: a negative eigenvalue pulls toward the origin and a positive eigenvalue pushes away. The figures below use the simplest matrices of each type, so the eigenvectors are the coordinate axes.

### Classification

For real eigenvalues there are six cases:

1. $\lambda_1<0$ and $\lambda_2<0$: stable node (sink).
2. $\lambda_1<0<\lambda_2$ (or the reverse): saddle.
3. $\lambda_1>0$ and $\lambda_2>0$: unstable node (source).
4. $\lambda_1=0$ and $\lambda_2<0$: attracting line of equilibria.
5. $\lambda_1=0$ and $\lambda_2>0$: repelling line of equilibria.
6. $\lambda_1=0$ and $\lambda_2=0$: for $A=0$, every point is an equilibrium.

For a nonreal conjugate pair $\lambda_{1,2}=a\pm ib$ with $b\ne0$, the remaining cases are

7. $\operatorname{Re}(\lambda_1)<0$: stable spiral.
8. $\operatorname{Re}(\lambda_1)>0$: unstable spiral.
9. $\operatorname{Re}(\lambda_1)=0$: center.

A quick test uses $\operatorname{tr}A=\lambda_1+\lambda_2$ and $\det A=\lambda_1\lambda_2$. If $\det A<0$, the eigenvalues are real with opposite signs, so the origin is a saddle. If $\det A>0$, the sign of $\operatorname{tr}A$ gives stability ($\operatorname{tr}A<0$ stable, $\operatorname{tr}A>0$ unstable, $\operatorname{tr}A=0$ center), and $(\operatorname{tr}A)^2<4\det A$ gives spirals instead of nodes. Example B has $\det=-3<0$, so it is a saddle without any further calculation.

### Case 2: saddle

Trajectories approach the origin along the eigenvector with $\lambda<0$ and leave along the eigenvector with $\lambda>0$. Every other trajectory comes in from far away, passes near the origin, and leaves again.

![[Kyle Kabasares - Mathematical Modeling - Saddle portrait for a two dimensional linear system.png|**Fig. 59** A saddle with trajectories approaching the origin along the vertical axis and leaving it along the horizontal axis.]]

### Case 1: both eigenvalues negative

The origin is asymptotically stable. A nonzero trajectory approaches $(0,0)$ as $t\to\infty$ and reaches it only in the limit. For $A=\operatorname{diag}(-1,-2)$, the solutions $x_1=c_1e^{-t}$, $x_2=c_2e^{-2t}$ lie on the parabolas $x_2=(c_2/c_1^2)\,x_1^2$. The faster mode $e^{-2t}$ dies out first, so trajectories arrive tangent to the slow eigenvector (the $x_1$-axis).

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [f:1.932*exp(-x), f:0.518*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.232, 0.211], [1.043, 0.146]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.414*exp(-x), f:1.414*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.902, 0.575], [0.778, 0.418]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0.518*exp(-x), f:1.932*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.330, 0.785], [0.289, 0.590]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-0.518*exp(-x), f:1.932*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.330, 0.785], [-0.289, 0.590]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.414*exp(-x), f:1.414*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.902, 0.575], [-0.778, 0.418]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.932*exp(-x), f:0.518*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.232, 0.211], [-1.043, 0.146]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.932*exp(-x), f:-0.518*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.232, -0.211], [-1.043, -0.146]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.414*exp(-x), f:-1.414*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.902, -0.575], [-0.778, -0.418]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-0.518*exp(-x), f:-1.932*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.330, -0.785], [-0.289, -0.590]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0.518*exp(-x), f:-1.932*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.330, -0.785], [0.289, -0.590]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.414*exp(-x), f:-1.414*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.902, -0.575], [0.778, -0.418]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.932*exp(-x), f:-0.518*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.232, -0.211], [1.043, -0.146]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:2*exp(-x), f:0, -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.275, 0.000], [1.075, 0.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-2*exp(-x), f:0, -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.275, 0.000], [-1.075, 0.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0, f:2*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.000, 0.813], [0.000, 0.613]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0, f:-2*exp(-2*x), -0.6, 9], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.000, -0.813], [0.000, -0.613]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 60** Stable node of $A=\operatorname{diag}(-1,-2)$. All trajectories move toward the origin and arrive tangent to the $x_1$-axis.

### Case 3: both eigenvalues positive

The origin is an unstable source. This is Case 1 with time reversed: for $A=\operatorname{diag}(1,2)$ the trajectories are the same parabolas, but the arrows point outward.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [f:1.932*exp(x), f:0.518*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.232, 0.211], [1.421, 0.275]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.414*exp(x), f:1.414*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.902, 0.575], [1.025, 0.732]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0.518*exp(x), f:1.932*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.330, 0.785], [0.371, 0.981]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-0.518*exp(x), f:1.932*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.330, 0.785], [-0.371, 0.981]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.414*exp(x), f:1.414*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.902, 0.575], [-1.025, 0.732]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.932*exp(x), f:0.518*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.232, 0.211], [-1.421, 0.275]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.932*exp(x), f:-0.518*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.232, -0.211], [-1.421, -0.275]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-1.414*exp(x), f:-1.414*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.902, -0.575], [-1.025, -0.732]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-0.518*exp(x), f:-1.932*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.330, -0.785], [-0.371, -0.981]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0.518*exp(x), f:-1.932*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.330, -0.785], [0.371, -0.981]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.414*exp(x), f:-1.414*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.902, -0.575], [1.025, -0.732]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:1.932*exp(x), f:-0.518*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.232, -0.211], [1.421, -0.275]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:2*exp(x), f:0, -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.275, 0.000], [1.475, 0.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:-2*exp(x), f:0, -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.275, 0.000], [-1.475, 0.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0, f:2*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.000, 0.813], [0.000, 1.013]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [f:0, f:-2*exp(2*x), -9, 0.6], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.000, -0.813], [0.000, -1.013]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 61** Unstable node of $A=\operatorname{diag}(1,2)$. All trajectories leave the origin tangent to the $x_1$-axis.

### Case 4: $\lambda_1=0$ and $\lambda_2<0$

Here $x_1(t)=c_1$ and $x_2(t)=c_2e^{\lambda_2t}$. Every point of the $x_1$-axis is an equilibrium. Each trajectory moves parallel to the $x_2$-axis and approaches the point $(c_1,0)$ on the line of equilibria. Each equilibrium is stable but not asymptotically stable (marginally stable), because a small shift along the line does not decay.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[-2.2, 0], [2.2, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 3.5, fixed: true}},
  {type: line, def: [[-1.6, 0], [-1.6, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.600, 1.200], [-1.600, 1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.6, 0], [-1.6, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.600, -1.200], [-1.600, -1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.8, 0], [-0.8, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.800, 1.200], [-0.800, 1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.8, 0], [-0.8, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.800, -1.200], [-0.800, -1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.8, 0], [0.8, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.800, 1.200], [0.800, 1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.8, 0], [0.8, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.800, -1.200], [0.800, -1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.6, 0], [1.6, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.600, 1.200], [1.600, 1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.6, 0], [1.6, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.600, -1.200], [1.600, -1.000]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 62** Line of equilibria (red) for $A=\operatorname{diag}(0,-1)$. The flow above and below the line points toward it.

### Case 5: $\lambda_1=0$ and $\lambda_2>0$

The first coordinate is still constant, but a nonzero second coordinate grows in magnitude. The equilibrium line is unstable.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[-2.2, 0], [2.2, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 3.5, fixed: true}},
  {type: line, def: [[-1.6, 0], [-1.6, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.600, 1.200], [-1.600, 1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.6, 0], [-1.6, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.600, -1.200], [-1.600, -1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.8, 0], [-0.8, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.800, 1.200], [-0.800, 1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.8, 0], [-0.8, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.800, -1.200], [-0.800, -1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.8, 0], [0.8, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.800, 1.200], [0.800, 1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.8, 0], [0.8, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.800, -1.200], [0.800, -1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.6, 0], [1.6, 2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.600, 1.200], [1.600, 1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.6, 0], [1.6, -2.2]], att: {straightFirst: false, straightLast: false, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.600, -1.200], [1.600, -1.400]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 63** Line of equilibria (red) for $A=\operatorname{diag}(0,1)$. The flow above and below the line points away from it.

### Case 6: both eigenvalues zero

In the diagonalizable case $A=0$. The coordinates stay constant, $x_1(t)=c_1$ and $x_2(t)=c_2$, and both derivatives vanish. Every equilibrium is marginally stable. A nondiagonalizable matrix with two zero eigenvalues, such as $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, instead gives $x_1=c_1+c_2t$, a term linear in $t$.

![[Kyle Kabasares - Mathematical Modeling - Phase plane of the zero matrix.png|**Fig. 64** Every point is an equilibrium for $A=0$.]]

### Complex eigenvalues

For a conjugate pair $a\pm ib$ with $b\ne0$, the two complex modes have factors $e^{at}e^{ibt}$ and $e^{at}e^{-ibt}$. Euler's formula turns $e^{\pm ibt}$ into $\cos bt$ and $\sin bt$, which give rotation in the real phase plane with angular speed $b$. The factor $e^{at}$ determines whether the amplitude decays or grows. The standard example is

$$
A=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad
\vec x(t)=re^{at}\begin{pmatrix}\cos(bt+\varphi)\\\sin(bt+\varphi)\end{pmatrix}.
$$

### Case 7: $a<0$

The origin is a stable spiral.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [[2.486, 2.29, 2.033, 1.729, 1.389, 1.028, 0.659, 0.294, -0.055, -0.378, -0.667, -0.913, -1.113, -1.263, -1.362, -1.41, -1.408, -1.361, -1.273, -1.15, -0.999, -0.825, -0.637, -0.441, -0.244, -0.054, 0.126, 0.288, 0.431, 0.549, 0.641, 0.706, 0.744, 0.755, 0.74, 0.703, 0.646, 0.571, 0.483, 0.386, 0.283, 0.178, 0.074, -0.025, -0.116, -0.197, -0.266, -0.321, -0.363, -0.39, -0.402, -0.4, -0.386, -0.36, -0.324, -0.28, -0.23, -0.176, -0.12, -0.064, -0.01, 0.04, 0.086, 0.126, 0.159, 0.185, 0.202, 0.212, 0.215, 0.21, 0.199, 0.182, 0.16, 0.135, 0.107, 0.078, 0.048, 0.018, -0.01, -0.035, -0.058, -0.077, -0.093, -0.104, -0.111, -0.114, -0.114, -0.109, -0.101, -0.091, -0.078, -0.064, -0.049, -0.033, -0.017, -0.002, 0.013, 0.026, 0.037, 0.046, 0.053, 0.058, 0.061, 0.061, 0.06, 0.056, 0.051, 0.045, 0.038, 0.03, 0.021, 0.013, 0.004, -0.003, -0.011, -0.017, -0.022, -0.027, -0.03, -0.032, -0.033, -0.032, -0.031, -0.029, -0.026, -0.022, -0.018, -0.013, -0.009, -0.004, 0, 0.004, 0.008, 0.011, 0.013, 0.015, 0.017, 0.017, 0.017, 0.017, 0.016, 0.014, 0.013, 0.011, 0.008, 0.006, 0.003, 0.001, -0.001, -0.003, -0.005, -0.007, -0.008, -0.009, -0.009, -0.009, -0.009, -0.009, -0.008, -0.007, -0.006, -0.005, -0.004, -0.002, -0.001, 0], [0.401, 0.81, 1.164, 1.456, 1.681, 1.835, 1.919, 1.935, 1.887, 1.782, 1.625, 1.428, 1.197, 0.944, 0.678, 0.408, 0.144, -0.107, -0.337, -0.539, -0.711, -0.847, -0.946, -1.008, -1.033, -1.022, -0.98, -0.908, -0.812, -0.696, -0.566, -0.426, -0.283, -0.14, -0.002, 0.126, 0.241, 0.34, 0.421, 0.483, 0.525, 0.547, 0.55, 0.535, 0.503, 0.458, 0.401, 0.334, 0.262, 0.186, 0.109, 0.034, -0.037, -0.102, -0.158, -0.206, -0.244, -0.271, -0.288, -0.294, -0.29, -0.277, -0.256, -0.228, -0.195, -0.157, -0.118, -0.077, -0.036, 0.003, 0.039, 0.071, 0.099, 0.122, 0.139, 0.15, 0.156, 0.156, 0.152, 0.142, 0.129, 0.112, 0.093, 0.072, 0.051, 0.029, 0.008, -0.012, -0.031, -0.046, -0.06, -0.07, -0.078, -0.082, -0.084, -0.082, -0.078, -0.072, -0.064, -0.054, -0.044, -0.032, -0.021, -0.009, 0.002, 0.012, 0.021, 0.029, 0.035, 0.04, 0.043, 0.044, 0.044, 0.043, 0.04, 0.036, 0.031, 0.026, 0.02, 0.014, 0.008, 0.002, -0.004, -0.009, -0.014, -0.017, -0.02, -0.022, -0.023, -0.024, -0.023, -0.022, -0.02, -0.018, -0.015, -0.012, -0.009, -0.006, -0.002, 0.001, 0.004, 0.006, 0.008, 0.01, 0.011, 0.012, 0.013, 0.013, 0.012, 0.011, 0.01, 0.009, 0.007, 0.006, 0.004, 0.002, 0, -0.001, -0.003, -0.004, -0.005, -0.006, -0.006, -0.007, -0.007, -0.007]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-0.667, 1.625], [-0.833, 1.515]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [[-2.486, -2.29, -2.033, -1.729, -1.389, -1.028, -0.659, -0.294, 0.055, 0.378, 0.667, 0.913, 1.113, 1.263, 1.362, 1.41, 1.408, 1.361, 1.273, 1.15, 0.999, 0.825, 0.637, 0.441, 0.244, 0.054, -0.126, -0.288, -0.431, -0.549, -0.641, -0.706, -0.744, -0.755, -0.74, -0.703, -0.646, -0.571, -0.483, -0.386, -0.283, -0.178, -0.074, 0.025, 0.116, 0.197, 0.266, 0.321, 0.363, 0.39, 0.402, 0.4, 0.386, 0.36, 0.324, 0.28, 0.23, 0.176, 0.12, 0.064, 0.01, -0.04, -0.086, -0.126, -0.159, -0.185, -0.202, -0.212, -0.215, -0.21, -0.199, -0.182, -0.16, -0.135, -0.107, -0.078, -0.048, -0.018, 0.01, 0.035, 0.058, 0.077, 0.093, 0.104, 0.111, 0.114, 0.114, 0.109, 0.101, 0.091, 0.078, 0.064, 0.049, 0.033, 0.017, 0.002, -0.013, -0.026, -0.037, -0.046, -0.053, -0.058, -0.061, -0.061, -0.06, -0.056, -0.051, -0.045, -0.038, -0.03, -0.021, -0.013, -0.004, 0.003, 0.011, 0.017, 0.022, 0.027, 0.03, 0.032, 0.033, 0.032, 0.031, 0.029, 0.026, 0.022, 0.018, 0.013, 0.009, 0.004, 0, -0.004, -0.008, -0.011, -0.013, -0.015, -0.017, -0.017, -0.017, -0.017, -0.016, -0.014, -0.013, -0.011, -0.008, -0.006, -0.003, -0.001, 0.001, 0.003, 0.005, 0.007, 0.008, 0.009, 0.009, 0.009, 0.009, 0.009, 0.008, 0.007, 0.006, 0.005, 0.004, 0.002, 0.001, 0], [-0.401, -0.81, -1.164, -1.456, -1.681, -1.835, -1.919, -1.935, -1.887, -1.782, -1.625, -1.428, -1.197, -0.944, -0.678, -0.408, -0.144, 0.107, 0.337, 0.539, 0.711, 0.847, 0.946, 1.008, 1.033, 1.022, 0.98, 0.908, 0.812, 0.696, 0.566, 0.426, 0.283, 0.14, 0.002, -0.126, -0.241, -0.34, -0.421, -0.483, -0.525, -0.547, -0.55, -0.535, -0.503, -0.458, -0.401, -0.334, -0.262, -0.186, -0.109, -0.034, 0.037, 0.102, 0.158, 0.206, 0.244, 0.271, 0.288, 0.294, 0.29, 0.277, 0.256, 0.228, 0.195, 0.157, 0.118, 0.077, 0.036, -0.003, -0.039, -0.071, -0.099, -0.122, -0.139, -0.15, -0.156, -0.156, -0.152, -0.142, -0.129, -0.112, -0.093, -0.072, -0.051, -0.029, -0.008, 0.012, 0.031, 0.046, 0.06, 0.07, 0.078, 0.082, 0.084, 0.082, 0.078, 0.072, 0.064, 0.054, 0.044, 0.032, 0.021, 0.009, -0.002, -0.012, -0.021, -0.029, -0.035, -0.04, -0.043, -0.044, -0.044, -0.043, -0.04, -0.036, -0.031, -0.026, -0.02, -0.014, -0.008, -0.002, 0.004, 0.009, 0.014, 0.017, 0.02, 0.022, 0.023, 0.024, 0.023, 0.022, 0.02, 0.018, 0.015, 0.012, 0.009, 0.006, 0.002, -0.001, -0.004, -0.006, -0.008, -0.01, -0.011, -0.012, -0.013, -0.013, -0.012, -0.011, -0.01, -0.009, -0.007, -0.006, -0.004, -0.002, 0, 0.001, 0.003, 0.004, 0.005, 0.006, 0.006, 0.007, 0.007, 0.007]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.667, -1.625], [0.833, -1.515]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 65** Stable spiral of $A=\begin{pmatrix}-0.2&-1\\1&-0.2\end{pmatrix}$ ($\lambda=-0.2\pm i$). The trajectories turn counterclockwise and spiral inward as the oscillations decay.

### Case 8: $a>0$

The origin is an unstable spiral.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [[0.08, 0.081, 0.082, 0.081, 0.08, 0.078, 0.074, 0.07, 0.065, 0.06, 0.053, 0.045, 0.037, 0.028, 0.018, 0.008, -0.003, -0.014, -0.026, -0.038, -0.05, -0.061, -0.073, -0.084, -0.095, -0.106, -0.115, -0.124, -0.132, -0.139, -0.144, -0.149, -0.151, -0.153, -0.153, -0.151, -0.147, -0.142, -0.135, -0.127, -0.116, -0.104, -0.091, -0.076, -0.059, -0.041, -0.023, -0.003, 0.018, 0.04, 0.062, 0.084, 0.106, 0.128, 0.15, 0.17, 0.19, 0.209, 0.226, 0.241, 0.255, 0.266, 0.275, 0.282, 0.286, 0.287, 0.285, 0.279, 0.271, 0.259, 0.245, 0.227, 0.205, 0.181, 0.154, 0.124, 0.092, 0.057, 0.021, -0.018, -0.058, -0.098, -0.14, -0.181, -0.223, -0.264, -0.303, -0.341, -0.377, -0.411, -0.441, -0.468, -0.491, -0.51, -0.524, -0.533, -0.537, -0.536, -0.528, -0.515, -0.496, -0.471, -0.439, -0.402, -0.359, -0.311, -0.257, -0.198, -0.135, -0.068, 0.003, 0.077, 0.153, 0.23, 0.308, 0.386, 0.463, 0.538, 0.61, 0.679, 0.744, 0.804, 0.857, 0.903, 0.942, 0.972, 0.994, 1.005, 1.007, 0.998, 0.977, 0.946, 0.903, 0.849, 0.784, 0.708, 0.621, 0.525, 0.418, 0.303, 0.18, 0.05, -0.086, -0.226, -0.37, -0.516, -0.662, -0.807, -0.95, -1.088, -1.221, -1.346, -1.461, -1.566, -1.659, -1.738, -1.801, -1.848, -1.878, -1.888, -1.88, -1.85, -1.8, -1.729, -1.637, -1.524, -1.389, -1.235, -1.061, -0.869, -0.66, -0.435, -0.196], [0, 0.008, 0.017, 0.025, 0.034, 0.042, 0.051, 0.059, 0.067, 0.075, 0.082, 0.089, 0.095, 0.1, 0.104, 0.108, 0.11, 0.111, 0.112, 0.111, 0.109, 0.105, 0.1, 0.095, 0.087, 0.079, 0.069, 0.059, 0.047, 0.034, 0.021, 0.006, -0.009, -0.024, -0.04, -0.057, -0.073, -0.089, -0.105, -0.12, -0.135, -0.149, -0.162, -0.173, -0.184, -0.192, -0.199, -0.205, -0.208, -0.209, -0.209, -0.205, -0.2, -0.192, -0.182, -0.17, -0.155, -0.138, -0.119, -0.097, -0.074, -0.049, -0.023, 0.005, 0.034, 0.063, 0.093, 0.124, 0.154, 0.184, 0.213, 0.241, 0.268, 0.293, 0.316, 0.336, 0.354, 0.369, 0.38, 0.388, 0.392, 0.392, 0.388, 0.38, 0.367, 0.35, 0.328, 0.302, 0.272, 0.238, 0.199, 0.158, 0.112, 0.064, 0.013, -0.04, -0.095, -0.151, -0.208, -0.265, -0.322, -0.377, -0.431, -0.482, -0.53, -0.575, -0.615, -0.65, -0.68, -0.704, -0.722, -0.733, -0.736, -0.731, -0.719, -0.699, -0.67, -0.633, -0.588, -0.534, -0.473, -0.405, -0.329, -0.246, -0.158, -0.065, 0.033, 0.135, 0.24, 0.346, 0.453, 0.559, 0.664, 0.766, 0.864, 0.957, 1.043, 1.122, 1.193, 1.253, 1.303, 1.341, 1.367, 1.378, 1.376, 1.359, 1.327, 1.28, 1.217, 1.139, 1.045, 0.936, 0.813, 0.677, 0.528, 0.367, 0.195, 0.015, -0.173, -0.367, -0.565, -0.765, -0.965, -1.163, -1.357, -1.544, -1.722, -1.89, -2.044, -2.183, -2.305, -2.407, -2.487]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[-1.878, -0.173], [-1.899, -0.372]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [[-0.08, -0.081, -0.082, -0.081, -0.08, -0.078, -0.074, -0.07, -0.065, -0.06, -0.053, -0.045, -0.037, -0.028, -0.018, -0.008, 0.003, 0.014, 0.026, 0.038, 0.05, 0.061, 0.073, 0.084, 0.095, 0.106, 0.115, 0.124, 0.132, 0.139, 0.144, 0.149, 0.151, 0.153, 0.153, 0.151, 0.147, 0.142, 0.135, 0.127, 0.116, 0.104, 0.091, 0.076, 0.059, 0.041, 0.023, 0.003, -0.018, -0.04, -0.062, -0.084, -0.106, -0.128, -0.15, -0.17, -0.19, -0.209, -0.226, -0.241, -0.255, -0.266, -0.275, -0.282, -0.286, -0.287, -0.285, -0.279, -0.271, -0.259, -0.245, -0.227, -0.205, -0.181, -0.154, -0.124, -0.092, -0.057, -0.021, 0.018, 0.058, 0.098, 0.14, 0.181, 0.223, 0.264, 0.303, 0.341, 0.377, 0.411, 0.441, 0.468, 0.491, 0.51, 0.524, 0.533, 0.537, 0.536, 0.528, 0.515, 0.496, 0.471, 0.439, 0.402, 0.359, 0.311, 0.257, 0.198, 0.135, 0.068, -0.003, -0.077, -0.153, -0.23, -0.308, -0.386, -0.463, -0.538, -0.61, -0.679, -0.744, -0.804, -0.857, -0.903, -0.942, -0.972, -0.994, -1.005, -1.007, -0.998, -0.977, -0.946, -0.903, -0.849, -0.784, -0.708, -0.621, -0.525, -0.418, -0.303, -0.18, -0.05, 0.086, 0.226, 0.37, 0.516, 0.662, 0.807, 0.95, 1.088, 1.221, 1.346, 1.461, 1.566, 1.659, 1.738, 1.801, 1.848, 1.878, 1.888, 1.88, 1.85, 1.8, 1.729, 1.637, 1.524, 1.389, 1.235, 1.061, 0.869, 0.66, 0.435, 0.196], [0, -0.008, -0.017, -0.025, -0.034, -0.042, -0.051, -0.059, -0.067, -0.075, -0.082, -0.089, -0.095, -0.1, -0.104, -0.108, -0.11, -0.111, -0.112, -0.111, -0.109, -0.105, -0.1, -0.095, -0.087, -0.079, -0.069, -0.059, -0.047, -0.034, -0.021, -0.006, 0.009, 0.024, 0.04, 0.057, 0.073, 0.089, 0.105, 0.12, 0.135, 0.149, 0.162, 0.173, 0.184, 0.192, 0.199, 0.205, 0.208, 0.209, 0.209, 0.205, 0.2, 0.192, 0.182, 0.17, 0.155, 0.138, 0.119, 0.097, 0.074, 0.049, 0.023, -0.005, -0.034, -0.063, -0.093, -0.124, -0.154, -0.184, -0.213, -0.241, -0.268, -0.293, -0.316, -0.336, -0.354, -0.369, -0.38, -0.388, -0.392, -0.392, -0.388, -0.38, -0.367, -0.35, -0.328, -0.302, -0.272, -0.238, -0.199, -0.158, -0.112, -0.064, -0.013, 0.04, 0.095, 0.151, 0.208, 0.265, 0.322, 0.377, 0.431, 0.482, 0.53, 0.575, 0.615, 0.65, 0.68, 0.704, 0.722, 0.733, 0.736, 0.731, 0.719, 0.699, 0.67, 0.633, 0.588, 0.534, 0.473, 0.405, 0.329, 0.246, 0.158, 0.065, -0.033, -0.135, -0.24, -0.346, -0.453, -0.559, -0.664, -0.766, -0.864, -0.957, -1.043, -1.122, -1.193, -1.253, -1.303, -1.341, -1.367, -1.378, -1.376, -1.359, -1.327, -1.28, -1.217, -1.139, -1.045, -0.936, -0.813, -0.677, -0.528, -0.367, -0.195, -0.015, 0.173, 0.367, 0.565, 0.765, 0.965, 1.163, 1.357, 1.544, 1.722, 1.89, 2.044, 2.183, 2.305, 2.407, 2.487]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.878, 0.173], [1.899, 0.372]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 66** Unstable spiral of $A=\begin{pmatrix}0.2&-1\\1&0.2\end{pmatrix}$ ($\lambda=0.2\pm i$). The trajectories spiral outward as the oscillations grow.

### Case 9: $a=0$

The mode factors reduce to $e^{ibt}$ and $e^{-ibt}$. The linear system has a center: every trajectory is a closed curve, and the amplitude neither decays nor grows.

```graph
bounds: [-2.2, 2.2, 2.2, -2.2]
height: 320
width: 320
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [[0.5, 0.5, 0.498, 0.496, 0.494, 0.49, 0.486, 0.481, 0.475, 0.468, 0.461, 0.452, 0.443, 0.434, 0.424, 0.413, 0.401, 0.389, 0.376, 0.362, 0.348, 0.334, 0.319, 0.303, 0.287, 0.27, 0.253, 0.236, 0.218, 0.2, 0.181, 0.162, 0.143, 0.124, 0.105, 0.085, 0.065, 0.045, 0.025, 0.005, -0.015, -0.035, -0.054, -0.074, -0.094, -0.114, -0.133, -0.152, -0.171, -0.19, -0.208, -0.226, -0.244, -0.261, -0.278, -0.294, -0.31, -0.326, -0.341, -0.355, -0.369, -0.382, -0.395, -0.406, -0.418, -0.428, -0.438, -0.448, -0.456, -0.464, -0.471, -0.477, -0.483, -0.488, -0.492, -0.495, -0.497, -0.499, -0.5, -0.5, -0.499, -0.498, -0.495, -0.492, -0.488, -0.483, -0.478, -0.472, -0.465, -0.457, -0.448, -0.439, -0.429, -0.419, -0.407, -0.395, -0.383, -0.37, -0.356, -0.342, -0.327, -0.311, -0.296, -0.279, -0.262, -0.245, -0.228, -0.21, -0.191, -0.173, -0.154, -0.135, -0.115, -0.096, -0.076, -0.056, -0.036, -0.016, 0.004, 0.024, 0.044, 0.064, 0.083, 0.103, 0.123, 0.142, 0.161, 0.18, 0.198, 0.216, 0.234, 0.252, 0.269, 0.285, 0.302, 0.317, 0.333, 0.347, 0.361, 0.375, 0.388, 0.4, 0.412, 0.423, 0.433, 0.443, 0.452, 0.46, 0.467, 0.474, 0.48, 0.485, 0.49, 0.493, 0.496, 0.498, 0.5, 0.5, 0.5], [0, 0.02, 0.04, 0.06, 0.08, 0.099, 0.119, 0.138, 0.157, 0.176, 0.195, 0.213, 0.231, 0.248, 0.266, 0.282, 0.299, 0.314, 0.33, 0.344, 0.359, 0.372, 0.385, 0.398, 0.41, 0.421, 0.431, 0.441, 0.45, 0.458, 0.466, 0.473, 0.479, 0.484, 0.489, 0.493, 0.496, 0.498, 0.499, 0.5, 0.5, 0.499, 0.497, 0.494, 0.491, 0.487, 0.482, 0.476, 0.47, 0.463, 0.455, 0.446, 0.437, 0.426, 0.416, 0.404, 0.392, 0.379, 0.366, 0.352, 0.338, 0.323, 0.307, 0.291, 0.275, 0.258, 0.24, 0.223, 0.205, 0.186, 0.167, 0.149, 0.129, 0.11, 0.09, 0.071, 0.051, 0.031, 0.011, -0.009, -0.029, -0.049, -0.069, -0.089, -0.108, -0.128, -0.147, -0.166, -0.185, -0.203, -0.221, -0.239, -0.256, -0.273, -0.29, -0.306, -0.321, -0.337, -0.351, -0.365, -0.378, -0.391, -0.403, -0.415, -0.426, -0.436, -0.445, -0.454, -0.462, -0.469, -0.476, -0.482, -0.487, -0.491, -0.494, -0.497, -0.499, -0.5, -0.5, -0.499, -0.498, -0.496, -0.493, -0.489, -0.485, -0.479, -0.473, -0.467, -0.459, -0.451, -0.442, -0.432, -0.422, -0.411, -0.399, -0.386, -0.373, -0.36, -0.346, -0.331, -0.316, -0.3, -0.284, -0.267, -0.25, -0.232, -0.214, -0.196, -0.178, -0.159, -0.14, -0.12, -0.101, -0.081, -0.061, -0.042, -0.022, -0.002, 0.018]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.401, 0.299], [0.282, 0.459]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [[1, 0.999, 0.997, 0.993, 0.987, 0.98, 0.971, 0.961, 0.949, 0.936, 0.921, 0.905, 0.887, 0.868, 0.847, 0.825, 0.802, 0.778, 0.752, 0.725, 0.697, 0.667, 0.637, 0.606, 0.574, 0.54, 0.506, 0.471, 0.436, 0.399, 0.362, 0.325, 0.287, 0.248, 0.209, 0.17, 0.13, 0.091, 0.051, 0.011, -0.029, -0.069, -0.109, -0.149, -0.188, -0.227, -0.266, -0.304, -0.342, -0.379, -0.416, -0.452, -0.487, -0.522, -0.556, -0.589, -0.62, -0.651, -0.681, -0.71, -0.737, -0.764, -0.789, -0.813, -0.836, -0.857, -0.877, -0.895, -0.912, -0.928, -0.942, -0.955, -0.966, -0.976, -0.984, -0.99, -0.995, -0.998, -1, -1, -0.998, -0.995, -0.99, -0.984, -0.976, -0.967, -0.956, -0.943, -0.929, -0.914, -0.897, -0.878, -0.859, -0.837, -0.815, -0.791, -0.766, -0.74, -0.712, -0.683, -0.654, -0.623, -0.591, -0.558, -0.525, -0.49, -0.455, -0.419, -0.382, -0.345, -0.307, -0.269, -0.23, -0.191, -0.152, -0.112, -0.072, -0.032, 0.008, 0.048, 0.087, 0.127, 0.167, 0.206, 0.245, 0.284, 0.322, 0.359, 0.396, 0.433, 0.469, 0.503, 0.538, 0.571, 0.603, 0.635, 0.665, 0.694, 0.723, 0.75, 0.776, 0.8, 0.824, 0.846, 0.866, 0.886, 0.903, 0.92, 0.935, 0.948, 0.96, 0.971, 0.979, 0.987, 0.992, 0.997, 0.999, 1, 0.999], [0, 0.04, 0.08, 0.12, 0.159, 0.199, 0.238, 0.276, 0.315, 0.352, 0.389, 0.426, 0.462, 0.497, 0.531, 0.565, 0.597, 0.629, 0.659, 0.689, 0.717, 0.745, 0.771, 0.796, 0.819, 0.841, 0.862, 0.882, 0.9, 0.917, 0.932, 0.946, 0.958, 0.969, 0.978, 0.985, 0.991, 0.996, 0.999, 1, 1, 0.998, 0.994, 0.989, 0.982, 0.974, 0.964, 0.953, 0.94, 0.925, 0.909, 0.892, 0.873, 0.853, 0.831, 0.808, 0.784, 0.759, 0.732, 0.704, 0.675, 0.645, 0.614, 0.582, 0.549, 0.516, 0.481, 0.445, 0.409, 0.372, 0.335, 0.297, 0.259, 0.22, 0.181, 0.141, 0.101, 0.062, 0.022, -0.018, -0.058, -0.098, -0.138, -0.177, -0.217, -0.256, -0.294, -0.332, -0.369, -0.406, -0.443, -0.478, -0.513, -0.547, -0.58, -0.612, -0.643, -0.673, -0.702, -0.73, -0.757, -0.782, -0.807, -0.83, -0.851, -0.872, -0.89, -0.908, -0.924, -0.939, -0.952, -0.963, -0.973, -0.982, -0.988, -0.994, -0.997, -0.999, -1, -0.999, -0.996, -0.992, -0.986, -0.979, -0.97, -0.959, -0.947, -0.933, -0.918, -0.901, -0.883, -0.864, -0.843, -0.821, -0.798, -0.773, -0.747, -0.72, -0.691, -0.662, -0.631, -0.6, -0.567, -0.534, -0.5, -0.465, -0.429, -0.392, -0.355, -0.318, -0.279, -0.241, -0.202, -0.162, -0.123, -0.083, -0.043, -0.003, 0.037]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[0.802, 0.597], [0.683, 0.758]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [[1.5, 1.499, 1.495, 1.489, 1.481, 1.47, 1.457, 1.442, 1.424, 1.404, 1.382, 1.357, 1.33, 1.302, 1.271, 1.238, 1.203, 1.166, 1.128, 1.087, 1.045, 1.001, 0.956, 0.909, 0.86, 0.81, 0.759, 0.707, 0.654, 0.599, 0.544, 0.487, 0.43, 0.372, 0.314, 0.255, 0.196, 0.136, 0.076, 0.016, -0.044, -0.104, -0.163, -0.223, -0.282, -0.341, -0.399, -0.456, -0.513, -0.569, -0.624, -0.678, -0.731, -0.783, -0.834, -0.883, -0.931, -0.977, -1.022, -1.065, -1.106, -1.146, -1.184, -1.219, -1.253, -1.285, -1.315, -1.343, -1.369, -1.392, -1.413, -1.432, -1.449, -1.463, -1.475, -1.485, -1.492, -1.497, -1.5, -1.5, -1.497, -1.493, -1.486, -1.476, -1.464, -1.45, -1.434, -1.415, -1.394, -1.371, -1.345, -1.318, -1.288, -1.256, -1.222, -1.186, -1.149, -1.109, -1.068, -1.025, -0.98, -0.934, -0.887, -0.838, -0.787, -0.735, -0.683, -0.629, -0.574, -0.518, -0.461, -0.404, -0.345, -0.287, -0.228, -0.168, -0.108, -0.049, 0.011, 0.071, 0.131, 0.191, 0.25, 0.309, 0.368, 0.425, 0.483, 0.539, 0.595, 0.649, 0.703, 0.755, 0.806, 0.856, 0.905, 0.952, 0.998, 1.042, 1.084, 1.125, 1.163, 1.2, 1.235, 1.268, 1.299, 1.328, 1.355, 1.38, 1.402, 1.422, 1.44, 1.456, 1.469, 1.48, 1.489, 1.495, 1.499, 1.5, 1.499], [0, 0.06, 0.12, 0.18, 0.239, 0.298, 0.357, 0.415, 0.472, 0.528, 0.584, 0.639, 0.693, 0.745, 0.797, 0.847, 0.896, 0.943, 0.989, 1.033, 1.076, 1.117, 1.156, 1.193, 1.229, 1.262, 1.294, 1.323, 1.35, 1.375, 1.398, 1.419, 1.437, 1.453, 1.467, 1.478, 1.487, 1.494, 1.498, 1.5, 1.499, 1.496, 1.491, 1.483, 1.473, 1.461, 1.446, 1.429, 1.409, 1.388, 1.364, 1.338, 1.31, 1.279, 1.247, 1.213, 1.176, 1.138, 1.098, 1.057, 1.013, 0.968, 0.922, 0.873, 0.824, 0.773, 0.721, 0.668, 0.614, 0.559, 0.502, 0.446, 0.388, 0.33, 0.271, 0.212, 0.152, 0.092, 0.032, -0.028, -0.088, -0.147, -0.207, -0.266, -0.325, -0.383, -0.441, -0.498, -0.554, -0.609, -0.664, -0.717, -0.769, -0.82, -0.87, -0.918, -0.964, -1.01, -1.053, -1.095, -1.135, -1.174, -1.21, -1.244, -1.277, -1.307, -1.336, -1.362, -1.386, -1.408, -1.427, -1.445, -1.46, -1.472, -1.483, -1.491, -1.496, -1.499, -1.5, -1.498, -1.494, -1.488, -1.479, -1.468, -1.454, -1.438, -1.42, -1.4, -1.377, -1.352, -1.325, -1.296, -1.265, -1.232, -1.196, -1.159, -1.12, -1.079, -1.037, -0.993, -0.947, -0.9, -0.851, -0.801, -0.749, -0.697, -0.643, -0.589, -0.533, -0.476, -0.419, -0.361, -0.303, -0.244, -0.184, -0.125, -0.065, -0.005, 0.055]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.203, 0.896], [1.084, 1.056]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: curve, def: [[2, 1.998, 1.994, 1.986, 1.974, 1.96, 1.943, 1.922, 1.898, 1.872, 1.842, 1.81, 1.774, 1.736, 1.695, 1.651, 1.604, 1.555, 1.504, 1.45, 1.393, 1.335, 1.274, 1.212, 1.147, 1.081, 1.012, 0.943, 0.871, 0.799, 0.725, 0.65, 0.573, 0.496, 0.418, 0.34, 0.261, 0.181, 0.102, 0.022, -0.058, -0.138, -0.218, -0.297, -0.376, -0.454, -0.532, -0.609, -0.684, -0.759, -0.832, -0.904, -0.975, -1.044, -1.111, -1.177, -1.241, -1.302, -1.362, -1.42, -1.475, -1.528, -1.578, -1.626, -1.671, -1.714, -1.754, -1.791, -1.825, -1.856, -1.884, -1.91, -1.932, -1.951, -1.967, -1.98, -1.99, -1.996, -2, -2, -1.997, -1.99, -1.981, -1.968, -1.952, -1.934, -1.912, -1.887, -1.859, -1.827, -1.794, -1.757, -1.717, -1.675, -1.63, -1.582, -1.532, -1.479, -1.424, -1.367, -1.307, -1.246, -1.182, -1.117, -1.049, -0.981, -0.91, -0.838, -0.765, -0.69, -0.615, -0.538, -0.461, -0.382, -0.304, -0.224, -0.145, -0.065, 0.015, 0.095, 0.175, 0.255, 0.334, 0.412, 0.49, 0.567, 0.644, 0.719, 0.793, 0.866, 0.937, 1.007, 1.075, 1.142, 1.207, 1.269, 1.33, 1.389, 1.445, 1.499, 1.551, 1.6, 1.647, 1.691, 1.732, 1.771, 1.807, 1.84, 1.87, 1.896, 1.92, 1.941, 1.959, 1.973, 1.985, 1.993, 1.998, 2, 1.999], [0, 0.08, 0.16, 0.239, 0.319, 0.397, 0.475, 0.553, 0.629, 0.705, 0.779, 0.852, 0.924, 0.994, 1.062, 1.129, 1.194, 1.258, 1.319, 1.378, 1.435, 1.489, 1.541, 1.591, 1.638, 1.683, 1.725, 1.764, 1.8, 1.834, 1.864, 1.892, 1.916, 1.937, 1.956, 1.971, 1.983, 1.992, 1.997, 2, 1.999, 1.995, 1.988, 1.978, 1.964, 1.948, 1.928, 1.905, 1.879, 1.85, 1.819, 1.784, 1.746, 1.706, 1.663, 1.617, 1.569, 1.518, 1.464, 1.409, 1.351, 1.291, 1.229, 1.165, 1.099, 1.031, 0.962, 0.891, 0.818, 0.745, 0.67, 0.594, 0.517, 0.44, 0.361, 0.282, 0.203, 0.123, 0.043, -0.037, -0.117, -0.196, -0.276, -0.355, -0.433, -0.511, -0.588, -0.664, -0.739, -0.813, -0.885, -0.956, -1.026, -1.093, -1.159, -1.224, -1.286, -1.346, -1.404, -1.46, -1.514, -1.565, -1.613, -1.659, -1.703, -1.743, -1.781, -1.816, -1.848, -1.877, -1.903, -1.926, -1.946, -1.963, -1.977, -1.987, -1.995, -1.999, -2, -1.998, -1.992, -1.984, -1.972, -1.957, -1.939, -1.918, -1.894, -1.866, -1.836, -1.803, -1.767, -1.728, -1.686, -1.642, -1.595, -1.546, -1.494, -1.439, -1.382, -1.324, -1.263, -1.199, -1.135, -1.068, -0.999, -0.929, -0.858, -0.785, -0.711, -0.635, -0.559, -0.482, -0.404, -0.325, -0.246, -0.166, -0.086, -0.006, 0.074]], att: {strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: line, def: [[1.604, 1.194], [1.485, 1.355]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#5b6b82', strokeWidth: 1.8, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.05, -0.12, 'x₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.1, 2.05, 'x₂'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 67** Center of $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ ($\lambda=\pm i$). The trajectories are circles traversed counterclockwise.

### Global phase portraits

A nonlinear system can have several equilibria, each with its own local type. Solutions are unique, so distinct phase trajectories cannot cross. Trajectories can loop around an equilibrium or connect an equilibrium to infinity, meaning $x_1^2+x_2^2\to\infty$ along the unbounded end. A trajectory can also be unbounded in both time directions.

![[Kyle Kabasares - Mathematical Modeling - Trajectories near multiple equilibria.png|**Fig. 68** The sketch shows trajectories directed toward one location and a loop around another equilibrium.]]

Long-term behavior can differ between regions of the phase plane. The basin of attraction of an attracting equilibrium consists of the initial points whose trajectories converge to it. Separatrices divide regions with different behaviors. The axes in the saddle example are separatrices.

## Predator–prey model

### Model and equilibria

Let $R$ be the number of rabbits and $W$ the number of wolves. The model has four positive parameters $\alpha,\beta,\gamma,\delta$:

$$
\frac{dR}{dt}=f_1(R,W)=\alpha R(1-\beta W),
\qquad
\frac{dW}{dt}=f_2(R,W)=-\delta W(1-\gamma R).
$$

Without wolves, rabbits grow at the rate $\alpha$. Without rabbits, wolves die out at the rate $\delta$. Rabbit growth stops when $W=1/\beta$, and wolf decline stops when $R=1/\gamma$. The equilibria are $(0,0)$ and $(1/\gamma,1/\beta)$.

### Linearization

The Jacobian of the model is

$$
J(R,W)=
\begin{pmatrix}
\alpha(1-\beta W)&-\alpha\beta R\\
\delta\gamma W&-\delta(1-\gamma R)
\end{pmatrix}.
$$

At an equilibrium $(R_{\mathrm e},W_{\mathrm e})$, the linearized equations for the deviations are

$$
\begin{aligned}
\frac{d(R-R_{\mathrm e})}{dt}
&\approx\alpha(1-\beta W_{\mathrm e})(R-R_{\mathrm e})
-\beta\alpha R_{\mathrm e}(W-W_{\mathrm e}),\\
\frac{d(W-W_{\mathrm e})}{dt}
&\approx\delta\gamma W_{\mathrm e}(R-R_{\mathrm e})
+\delta(-1+\gamma R_{\mathrm e})(W-W_{\mathrm e}).
\end{aligned}
$$

### The origin: a saddle

At $(0,0)$ the linearized equations are

$$
\frac{d}{dt}\begin{pmatrix}R\\W\end{pmatrix}
=\begin{pmatrix}\alpha R\\-\delta W\end{pmatrix}
=\begin{pmatrix}\alpha&0\\0&-\delta\end{pmatrix}
\begin{pmatrix}R\\W\end{pmatrix},
$$

with the solution

$$
\begin{pmatrix}R(t)\\W(t)\end{pmatrix}
=\begin{pmatrix}e^{\alpha t}&0\\0&e^{-\delta t}\end{pmatrix}
\begin{pmatrix}R(0)\\W(0)\end{pmatrix}.
$$

The eigenvalues $\lambda_1=\alpha>0$ and $\lambda_2=-\delta<0$ make the origin an unstable saddle. A few rabbits without wolves multiply; a few wolves without rabbits die out.

![[Kyle Kabasares - Mathematical Modeling - Saddle at the predator prey origin.png|**Fig. 69** Near the origin the vertical axis is attracting and the horizontal axis is repelling.]]

### The coexistence equilibrium: a center

At $(R_{\mathrm e},W_{\mathrm e})=(1/\gamma,1/\beta)$, the diagonal entries of $J$ vanish because $1-\beta W_{\mathrm e}=0$ and $1-\gamma R_{\mathrm e}=0$:

$$
A=J(1/\gamma,1/\beta)=\begin{pmatrix}
0&-\alpha\beta/\gamma\\
\delta\gamma/\beta&0
\end{pmatrix},
\qquad
p(\lambda)=\det(A-\lambda I)=\lambda^2+\alpha\delta.
$$

Since $\alpha,\delta>0$, the eigenvalues are $\lambda_{1,2}=\pm i\sqrt{\alpha\delta}$, with two complex eigenvectors. Then $e^{At}=Pe^{Dt}P^{-1}$ with

$$
e^{Dt}=
\begin{pmatrix}
e^{i\sqrt{\alpha\delta}\,t}&0\\
0&e^{-i\sqrt{\alpha\delta}\,t}
\end{pmatrix}.
$$

The real solutions are oscillatory. The rabbit deviation has the form

$$
R-R_{\mathrm e}
=c_1\sin\bigl(\sqrt{\alpha\delta}\,t\bigr)
+c_2\cos\bigl(\sqrt{\alpha\delta}\,t\bigr),
$$

and the wolf deviation is a linear combination of the same sine and cosine. The linearized system has a center (Case 9), with closed trajectories and no decay of the oscillation amplitude. Small oscillations have the period $2\pi/\sqrt{\alpha\delta}$.

![[Kyle Kabasares - Mathematical Modeling - Oscillations near predator prey coexistence.png|**Fig. 70** Nested curves sketch oscillatory motion around the positive equilibrium at $(1/\gamma,1/\beta)$.]]

To find the direction of motion, take $R=1/\gamma$ and $W=1/\beta-w_0$, with $0<w_0<1/\beta$. Then $W'=0$ and $1-\beta W=\beta w_0>0$, so $R'>0$. The flow points to the right below the equilibrium, so the orbits run counterclockwise: rabbits increase, then wolves increase, then rabbits decrease, then wolves decrease.

![[Kyle Kabasares - Mathematical Modeling - Combined predator prey phase portrait.png|**Fig. 71** The phase-plane sketch combines the saddle at the origin with circulation around the positive equilibrium.]]

A center is the one case where the linearization alone is not conclusive. The conserved quantity in the next section proves that the nonlinear orbits are also closed.

### Reducing the number of parameters

Introduce relative populations $\bar R$ and $\bar W$ and a rescaled time $\bar t$. Use the nonzero equilibrium populations as the reference values:

$$
\bar R=\frac{R}{R_{\mathrm e}}=\gamma R,
\qquad
\bar W=\frac{W}{W_{\mathrm e}}=\beta W.
$$

Substituting the relative populations into the rabbit equation gives

$$
\frac{dR}{dt}
=\frac1\gamma\frac{d\bar R}{dt}
=\frac{\alpha\bar R}{\gamma}(1-\bar W).
$$

The interaction parameter $\beta$ is absorbed into $\bar W$, and the factors of $\gamma$ cancel when solving for $d\bar R/dt$. In the same way, the wolf equation gives

$$
\frac{dW}{dt}=\frac1\beta\frac{d\bar W}{dt}
=-\frac{\delta\bar W}{\beta}(1-\bar R).
$$

The factors of $\beta$ cancel, and the relative populations have a positive equilibrium at $(1,1)$.

![[Kyle Kabasares - Mathematical Modeling - Equilibrium in relative population coordinates.png|**Fig. 72** In relative coordinates the positive equilibrium is at $\bar R=\bar W=1$.]]

Set $\bar t=Ct$. By the chain rule, $d\bar R/d\bar t=(1/C)\,d\bar R/dt$. Choosing $C=\alpha$ removes the growth-rate coefficient from the first equation. The rescaled system is

$$
\frac{d\bar R}{d\bar t}=\bar R(1-\bar W),
\qquad
\frac{d\bar W}{d\bar t}=-\epsilon\bar W(1-\bar R),
\qquad
\epsilon=\frac{\delta}{\alpha}.
$$

The barred variables $\bar R$, $\bar W$, and $\bar t$ are dimensionless. The reduced equations have just one parameter, $\epsilon$. Four parameters only change the units of the populations and of time; the shape of the orbits depends only on the ratio of the two rates.

### Conserved quantity and closed orbits

Divide the two equations: $d\bar W/d\bar R=-\epsilon\bar W(1-\bar R)/\bigl(\bar R(1-\bar W)\bigr)$. The variables separate, and integration shows that

$$
H(\bar R,\bar W)=\epsilon(\bar R-\ln\bar R)+(\bar W-\ln\bar W)
$$

is constant along every solution. Direct check:

$$
\frac{dH}{d\bar t}
=\epsilon\Bigl(1-\frac1{\bar R}\Bigr)\bar R(1-\bar W)
+\Bigl(1-\frac1{\bar W}\Bigr)\bigl(-\epsilon\bar W(1-\bar R)\bigr)
=\epsilon(\bar R-1)(1-\bar W)-\epsilon(\bar W-1)(1-\bar R)=0.
$$

$H$ has its minimum at $(1,1)$ and grows in every direction, so its level curves are closed loops around the equilibrium. Each orbit stays on one level curve, so every orbit with $\bar R,\bar W>0$ is periodic. The orbits can be computed numerically, for example with the second-order Runge–Kutta method

$$
\begin{aligned}
\vec k_1&=\vec f(t_n,\vec x_n),\\
\vec k_2&=\vec f(t_n+h,\vec x_n+h\vec k_1),\\
\vec x_{n+1}&=\vec x_n+\frac h2(\vec k_1+\vec k_2),
\end{aligned}
$$

which estimates the slope at the current point and at the Euler predictor, then averages the two.

```graph
bounds: [-0.35, 3.25, 3.45, -0.35]
height: 440
width: 470
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: [[1, 1.009, 1.018, 1.027, 1.036, 1.046, 1.055, 1.064, 1.074, 1.083, 1.092, 1.102, 1.111, 1.12, 1.13, 1.139, 1.148, 1.157, 1.167, 1.175, 1.184, 1.193, 1.202, 1.21, 1.219, 1.227, 1.235, 1.242, 1.25, 1.257, 1.264, 1.271, 1.278, 1.284, 1.29, 1.296, 1.301, 1.306, 1.311, 1.315, 1.319, 1.323, 1.326, 1.328, 1.331, 1.333, 1.334, 1.335, 1.336, 1.336, 1.336, 1.335, 1.334, 1.332, 1.33, 1.327, 1.324, 1.321, 1.317, 1.312, 1.308, 1.302, 1.297, 1.291, 1.284, 1.278, 1.271, 1.263, 1.255, 1.247, 1.239, 1.23, 1.221, 1.212, 1.202, 1.193, 1.183, 1.173, 1.163, 1.152, 1.142, 1.131, 1.121, 1.11, 1.099, 1.089, 1.078, 1.067, 1.056, 1.046, 1.035, 1.024, 1.014, 1.003, 0.993, 0.983, 0.973, 0.963, 0.953, 0.943, 0.934, 0.925, 0.915, 0.906, 0.898, 0.889, 0.881, 0.873, 0.865, 0.857, 0.849, 0.842, 0.835, 0.828, 0.821, 0.815, 0.809, 0.803, 0.797, 0.792, 0.786, 0.781, 0.777, 0.772, 0.768, 0.763, 0.759, 0.756, 0.752, 0.749, 0.746, 0.743, 0.741, 0.738, 0.736, 0.734, 0.732, 0.731, 0.729, 0.728, 0.727, 0.727, 0.726, 0.726, 0.726, 0.726, 0.726, 0.727, 0.727, 0.728, 0.729, 0.731, 0.732, 0.734, 0.736, 0.738, 0.74, 0.742, 0.745, 0.748, 0.751, 0.754, 0.757, 0.76, 0.764, 0.768, 0.772, 0.776, 0.781, 0.785, 0.79, 0.795, 0.8, 0.805, 0.811, 0.816, 0.822, 0.828, 0.834, 0.84, 0.847, 0.853, 0.86, 0.867, 0.874, 0.881, 0.889, 0.896, 0.904, 0.911, 0.919, 0.927, 0.935, 0.944, 0.952, 0.961, 0.969, 0.978, 0.987, 0.996, 1], [0.8, 0.8, 0.8, 0.801, 0.801, 0.802, 0.803, 0.804, 0.805, 0.807, 0.808, 0.81, 0.812, 0.814, 0.816, 0.819, 0.821, 0.824, 0.827, 0.83, 0.834, 0.837, 0.841, 0.845, 0.849, 0.853, 0.858, 0.862, 0.867, 0.872, 0.877, 0.882, 0.888, 0.893, 0.899, 0.905, 0.911, 0.917, 0.924, 0.93, 0.937, 0.944, 0.95, 0.957, 0.965, 0.972, 0.979, 0.986, 0.994, 1.001, 1.009, 1.017, 1.024, 1.032, 1.04, 1.047, 1.055, 1.063, 1.07, 1.078, 1.085, 1.093, 1.1, 1.107, 1.114, 1.121, 1.128, 1.135, 1.142, 1.148, 1.154, 1.161, 1.166, 1.172, 1.178, 1.183, 1.188, 1.192, 1.197, 1.201, 1.205, 1.209, 1.212, 1.215, 1.218, 1.221, 1.223, 1.225, 1.227, 1.228, 1.229, 1.23, 1.231, 1.231, 1.231, 1.23, 1.23, 1.229, 1.228, 1.226, 1.225, 1.223, 1.221, 1.218, 1.215, 1.213, 1.209, 1.206, 1.203, 1.199, 1.195, 1.191, 1.186, 1.182, 1.177, 1.173, 1.168, 1.163, 1.157, 1.152, 1.147, 1.141, 1.135, 1.13, 1.124, 1.118, 1.112, 1.106, 1.1, 1.094, 1.088, 1.081, 1.075, 1.069, 1.063, 1.056, 1.05, 1.044, 1.038, 1.031, 1.025, 1.019, 1.012, 1.006, 1, 0.994, 0.988, 0.982, 0.976, 0.97, 0.964, 0.958, 0.953, 0.947, 0.941, 0.936, 0.93, 0.925, 0.92, 0.914, 0.909, 0.904, 0.899, 0.894, 0.89, 0.885, 0.88, 0.876, 0.872, 0.867, 0.863, 0.859, 0.855, 0.852, 0.848, 0.844, 0.841, 0.838, 0.835, 0.832, 0.829, 0.826, 0.823, 0.821, 0.818, 0.816, 0.814, 0.812, 0.81, 0.809, 0.807, 0.806, 0.804, 0.803, 0.802, 0.802, 0.801, 0.8, 0.8, 0.8, 0.8]], att: {strokeColor: '#2455e6', strokeWidth: 2.2, fixed: true}},
  {type: line, def: [[1.000, 0.800], [1.220, 0.800]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#2455e6', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[1, 1.018, 1.037, 1.056, 1.076, 1.096, 1.116, 1.136, 1.157, 1.177, 1.199, 1.22, 1.241, 1.263, 1.285, 1.307, 1.329, 1.351, 1.373, 1.396, 1.418, 1.44, 1.462, 1.484, 1.506, 1.527, 1.548, 1.569, 1.59, 1.61, 1.629, 1.648, 1.666, 1.684, 1.701, 1.717, 1.732, 1.746, 1.759, 1.771, 1.782, 1.792, 1.8, 1.807, 1.813, 1.817, 1.82, 1.821, 1.821, 1.819, 1.815, 1.81, 1.803, 1.795, 1.785, 1.773, 1.76, 1.745, 1.729, 1.711, 1.692, 1.672, 1.65, 1.628, 1.604, 1.579, 1.553, 1.527, 1.5, 1.472, 1.444, 1.415, 1.386, 1.357, 1.328, 1.298, 1.269, 1.24, 1.211, 1.182, 1.154, 1.126, 1.099, 1.072, 1.045, 1.02, 0.994, 0.97, 0.946, 0.923, 0.9, 0.878, 0.857, 0.836, 0.817, 0.798, 0.779, 0.761, 0.744, 0.728, 0.712, 0.697, 0.683, 0.669, 0.656, 0.643, 0.631, 0.62, 0.609, 0.599, 0.589, 0.579, 0.571, 0.562, 0.554, 0.547, 0.54, 0.533, 0.527, 0.521, 0.515, 0.51, 0.506, 0.501, 0.497, 0.494, 0.49, 0.487, 0.484, 0.482, 0.48, 0.478, 0.477, 0.475, 0.474, 0.474, 0.473, 0.473, 0.473, 0.473, 0.474, 0.475, 0.476, 0.477, 0.479, 0.481, 0.483, 0.485, 0.488, 0.491, 0.494, 0.497, 0.501, 0.505, 0.509, 0.513, 0.518, 0.522, 0.527, 0.533, 0.538, 0.544, 0.55, 0.557, 0.563, 0.57, 0.577, 0.585, 0.593, 0.601, 0.609, 0.618, 0.627, 0.636, 0.645, 0.655, 0.665, 0.676, 0.686, 0.698, 0.709, 0.721, 0.733, 0.745, 0.758, 0.771, 0.784, 0.798, 0.812, 0.827, 0.842, 0.857, 0.872, 0.888, 0.904, 0.921, 0.938, 0.955, 0.973, 0.991, 1], [0.6, 0.6, 0.601, 0.601, 0.602, 0.603, 0.605, 0.606, 0.608, 0.611, 0.613, 0.616, 0.62, 0.623, 0.627, 0.631, 0.636, 0.641, 0.646, 0.652, 0.658, 0.665, 0.672, 0.679, 0.687, 0.695, 0.703, 0.712, 0.722, 0.732, 0.742, 0.753, 0.765, 0.777, 0.789, 0.802, 0.815, 0.829, 0.844, 0.859, 0.874, 0.89, 0.906, 0.923, 0.94, 0.958, 0.976, 0.995, 1.014, 1.033, 1.052, 1.072, 1.092, 1.112, 1.133, 1.153, 1.173, 1.194, 1.214, 1.234, 1.254, 1.274, 1.293, 1.312, 1.331, 1.349, 1.367, 1.384, 1.4, 1.416, 1.431, 1.445, 1.458, 1.471, 1.482, 1.493, 1.503, 1.511, 1.519, 1.526, 1.532, 1.537, 1.541, 1.544, 1.546, 1.547, 1.547, 1.547, 1.545, 1.543, 1.54, 1.536, 1.531, 1.526, 1.52, 1.513, 1.506, 1.498, 1.489, 1.48, 1.471, 1.461, 1.451, 1.44, 1.429, 1.418, 1.406, 1.394, 1.382, 1.369, 1.356, 1.344, 1.331, 1.317, 1.304, 1.291, 1.277, 1.264, 1.25, 1.237, 1.223, 1.21, 1.196, 1.183, 1.169, 1.156, 1.142, 1.129, 1.116, 1.103, 1.09, 1.077, 1.064, 1.051, 1.039, 1.026, 1.014, 1.002, 0.99, 0.978, 0.966, 0.955, 0.943, 0.932, 0.921, 0.91, 0.899, 0.889, 0.878, 0.868, 0.858, 0.848, 0.839, 0.829, 0.82, 0.811, 0.802, 0.793, 0.784, 0.776, 0.768, 0.76, 0.752, 0.744, 0.737, 0.73, 0.723, 0.716, 0.709, 0.702, 0.696, 0.69, 0.684, 0.678, 0.673, 0.667, 0.662, 0.657, 0.652, 0.648, 0.643, 0.639, 0.635, 0.631, 0.628, 0.625, 0.621, 0.618, 0.616, 0.613, 0.611, 0.609, 0.607, 0.605, 0.604, 0.602, 0.602, 0.601, 0.6, 0.6, 0.6]], att: {strokeColor: '#2a9d8f', strokeWidth: 2.2, fixed: true}},
  {type: line, def: [[1.000, 0.600], [1.220, 0.600]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#2a9d8f', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[1, 1.026, 1.053, 1.081, 1.11, 1.139, 1.169, 1.199, 1.23, 1.262, 1.294, 1.327, 1.361, 1.395, 1.43, 1.466, 1.502, 1.538, 1.575, 1.612, 1.649, 1.687, 1.724, 1.762, 1.8, 1.838, 1.875, 1.912, 1.949, 1.985, 2.021, 2.055, 2.089, 2.121, 2.152, 2.182, 2.21, 2.236, 2.259, 2.281, 2.3, 2.316, 2.33, 2.34, 2.348, 2.352, 2.352, 2.349, 2.342, 2.332, 2.317, 2.299, 2.277, 2.251, 2.222, 2.189, 2.153, 2.114, 2.071, 2.026, 1.979, 1.93, 1.878, 1.826, 1.772, 1.717, 1.662, 1.606, 1.55, 1.495, 1.441, 1.387, 1.334, 1.282, 1.231, 1.182, 1.135, 1.089, 1.044, 1.002, 0.961, 0.922, 0.885, 0.849, 0.815, 0.783, 0.752, 0.723, 0.695, 0.669, 0.644, 0.621, 0.599, 0.578, 0.559, 0.54, 0.523, 0.506, 0.491, 0.476, 0.463, 0.45, 0.438, 0.426, 0.416, 0.406, 0.396, 0.388, 0.38, 0.372, 0.365, 0.358, 0.352, 0.347, 0.341, 0.337, 0.332, 0.328, 0.324, 0.321, 0.318, 0.315, 0.313, 0.311, 0.309, 0.307, 0.306, 0.305, 0.304, 0.303, 0.303, 0.303, 0.303, 0.304, 0.304, 0.305, 0.306, 0.308, 0.309, 0.311, 0.313, 0.315, 0.317, 0.32, 0.323, 0.326, 0.329, 0.333, 0.337, 0.341, 0.345, 0.349, 0.354, 0.359, 0.364, 0.37, 0.376, 0.382, 0.388, 0.394, 0.401, 0.408, 0.416, 0.424, 0.432, 0.44, 0.449, 0.458, 0.467, 0.477, 0.487, 0.498, 0.509, 0.52, 0.532, 0.544, 0.556, 0.569, 0.583, 0.596, 0.611, 0.626, 0.641, 0.657, 0.673, 0.69, 0.707, 0.725, 0.744, 0.763, 0.782, 0.802, 0.823, 0.845, 0.867, 0.89, 0.913, 0.937, 0.962, 0.987, 1], [0.45, 0.45, 0.451, 0.451, 0.452, 0.454, 0.455, 0.457, 0.46, 0.462, 0.465, 0.469, 0.473, 0.477, 0.482, 0.487, 0.492, 0.498, 0.505, 0.512, 0.52, 0.528, 0.537, 0.547, 0.557, 0.568, 0.579, 0.592, 0.605, 0.619, 0.634, 0.649, 0.666, 0.684, 0.702, 0.722, 0.743, 0.765, 0.788, 0.812, 0.837, 0.863, 0.891, 0.919, 0.949, 0.98, 1.012, 1.045, 1.078, 1.113, 1.149, 1.185, 1.221, 1.259, 1.296, 1.333, 1.371, 1.408, 1.445, 1.481, 1.517, 1.552, 1.585, 1.618, 1.649, 1.678, 1.705, 1.731, 1.755, 1.777, 1.797, 1.814, 1.83, 1.843, 1.855, 1.864, 1.871, 1.876, 1.879, 1.88, 1.879, 1.876, 1.872, 1.866, 1.858, 1.85, 1.839, 1.828, 1.815, 1.802, 1.787, 1.772, 1.756, 1.739, 1.721, 1.703, 1.684, 1.665, 1.645, 1.625, 1.605, 1.584, 1.563, 1.542, 1.521, 1.5, 1.479, 1.458, 1.437, 1.416, 1.395, 1.374, 1.353, 1.332, 1.312, 1.292, 1.271, 1.251, 1.232, 1.212, 1.193, 1.173, 1.155, 1.136, 1.117, 1.099, 1.081, 1.064, 1.046, 1.029, 1.012, 0.996, 0.98, 0.964, 0.948, 0.932, 0.917, 0.902, 0.888, 0.873, 0.859, 0.845, 0.832, 0.818, 0.805, 0.793, 0.78, 0.768, 0.756, 0.744, 0.733, 0.721, 0.71, 0.7, 0.689, 0.679, 0.669, 0.659, 0.65, 0.64, 0.631, 0.622, 0.614, 0.605, 0.597, 0.589, 0.582, 0.574, 0.567, 0.56, 0.553, 0.546, 0.54, 0.534, 0.528, 0.522, 0.517, 0.511, 0.506, 0.501, 0.497, 0.492, 0.488, 0.484, 0.48, 0.476, 0.473, 0.47, 0.467, 0.464, 0.462, 0.459, 0.457, 0.456, 0.454, 0.453, 0.452, 0.451, 0.45, 0.45, 0.45]], att: {strokeColor: '#e9a03b', strokeWidth: 2.2, fixed: true}},
  {type: line, def: [[1.000, 0.450], [1.220, 0.450]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#e9a03b', strokeWidth: 2.2, fixed: true}},
  {type: curve, def: [[1, 1.034, 1.069, 1.105, 1.142, 1.18, 1.22, 1.261, 1.303, 1.346, 1.39, 1.436, 1.483, 1.531, 1.58, 1.631, 1.682, 1.735, 1.789, 1.844, 1.899, 1.956, 2.013, 2.071, 2.129, 2.187, 2.246, 2.304, 2.362, 2.42, 2.476, 2.532, 2.586, 2.638, 2.688, 2.735, 2.779, 2.82, 2.856, 2.888, 2.915, 2.937, 2.952, 2.961, 2.964, 2.959, 2.946, 2.926, 2.898, 2.862, 2.819, 2.767, 2.709, 2.643, 2.572, 2.494, 2.412, 2.325, 2.235, 2.143, 2.049, 1.954, 1.859, 1.765, 1.673, 1.583, 1.495, 1.41, 1.329, 1.251, 1.177, 1.107, 1.041, 0.978, 0.92, 0.865, 0.813, 0.765, 0.721, 0.679, 0.641, 0.605, 0.572, 0.541, 0.512, 0.486, 0.462, 0.439, 0.418, 0.399, 0.381, 0.364, 0.349, 0.334, 0.321, 0.309, 0.298, 0.287, 0.278, 0.269, 0.26, 0.253, 0.246, 0.239, 0.233, 0.228, 0.223, 0.218, 0.214, 0.21, 0.206, 0.203, 0.2, 0.197, 0.195, 0.193, 0.191, 0.189, 0.188, 0.187, 0.186, 0.185, 0.184, 0.184, 0.184, 0.184, 0.184, 0.184, 0.185, 0.186, 0.187, 0.188, 0.189, 0.19, 0.192, 0.194, 0.196, 0.198, 0.2, 0.203, 0.205, 0.208, 0.211, 0.214, 0.218, 0.221, 0.225, 0.229, 0.233, 0.238, 0.242, 0.247, 0.252, 0.258, 0.263, 0.269, 0.275, 0.282, 0.288, 0.295, 0.303, 0.31, 0.318, 0.326, 0.335, 0.344, 0.353, 0.363, 0.373, 0.384, 0.395, 0.406, 0.418, 0.43, 0.443, 0.456, 0.47, 0.485, 0.5, 0.515, 0.531, 0.548, 0.565, 0.584, 0.602, 0.622, 0.642, 0.663, 0.685, 0.707, 0.731, 0.755, 0.78, 0.806, 0.833, 0.861, 0.89, 0.92, 0.951, 0.984, 1], [0.33, 0.33, 0.331, 0.331, 0.332, 0.334, 0.335, 0.337, 0.34, 0.342, 0.345, 0.349, 0.353, 0.357, 0.362, 0.368, 0.374, 0.381, 0.388, 0.396, 0.404, 0.414, 0.424, 0.435, 0.447, 0.46, 0.474, 0.489, 0.506, 0.524, 0.543, 0.563, 0.585, 0.609, 0.635, 0.662, 0.692, 0.723, 0.757, 0.793, 0.831, 0.872, 0.915, 0.961, 1.008, 1.059, 1.111, 1.166, 1.222, 1.281, 1.34, 1.401, 1.463, 1.525, 1.587, 1.648, 1.709, 1.768, 1.825, 1.879, 1.931, 1.979, 2.024, 2.066, 2.103, 2.136, 2.164, 2.189, 2.209, 2.225, 2.237, 2.244, 2.249, 2.249, 2.246, 2.24, 2.231, 2.22, 2.206, 2.189, 2.171, 2.151, 2.129, 2.105, 2.081, 2.055, 2.029, 2.001, 1.973, 1.944, 1.915, 1.886, 1.856, 1.826, 1.796, 1.765, 1.735, 1.705, 1.675, 1.645, 1.615, 1.586, 1.557, 1.528, 1.499, 1.471, 1.443, 1.415, 1.388, 1.361, 1.335, 1.309, 1.283, 1.258, 1.233, 1.209, 1.185, 1.161, 1.138, 1.115, 1.093, 1.071, 1.05, 1.029, 1.008, 0.988, 0.968, 0.949, 0.93, 0.911, 0.893, 0.875, 0.858, 0.841, 0.824, 0.808, 0.792, 0.776, 0.761, 0.746, 0.732, 0.717, 0.703, 0.69, 0.677, 0.664, 0.651, 0.639, 0.627, 0.615, 0.603, 0.592, 0.581, 0.571, 0.56, 0.55, 0.54, 0.531, 0.521, 0.512, 0.504, 0.495, 0.487, 0.479, 0.471, 0.463, 0.456, 0.448, 0.441, 0.435, 0.428, 0.422, 0.416, 0.41, 0.404, 0.399, 0.393, 0.388, 0.384, 0.379, 0.374, 0.37, 0.366, 0.362, 0.359, 0.355, 0.352, 0.349, 0.346, 0.344, 0.341, 0.339, 0.337, 0.335, 0.334, 0.333, 0.332, 0.331, 0.33, 0.33, 0.33]], att: {strokeColor: '#d1495b', strokeWidth: 2.2, fixed: true}},
  {type: line, def: [[1.000, 0.330], [1.220, 0.330]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#d1495b', strokeWidth: 2.2, fixed: true}},
  {type: point, def: [1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [3.35, -0.08, 'R̄'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.06, 3.12, 'W̄'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 73** Orbits of the dimensionless predator–prey system for $\epsilon=0.5$, computed numerically. They are level curves of $H$ and run counterclockwise around the equilibrium $(1,1)$. Small orbits are nearly ellipses with period close to $2\pi/\sqrt\epsilon\approx8.9$; large orbits are distorted, and the outermost one shown has period $9.9$.

## Difference equations

### Recurrences

A difference equation expresses the next term of a sequence in terms of earlier ones:

$$
y_n=f(y_{n-1},y_{n-2},\ldots,y_{n-k}),
\qquad
y_1=A_1,\quad y_2=A_2,\quad\ldots,\quad y_k=A_k.
$$

Together with the $k$ initial values, this recurrence defines the sequence. In a population model, $y_n$ can count individuals in generation $n$. Euler's method for the differential equation $dy/dt=f(y)$ gives the first-order recurrence

$$
y_n=y_{n-1}+\Delta t\,f(y_{n-1})=g(y_{n-1}).
$$

### Linear difference equations

For $y_n=\kappa y_{n-1}$ and $y_0=A$, the solution is $y_n=\kappa^nA$. The sequence grows if $|\kappa|>1$, decays if $|\kappa|<1$, and alternates in sign if $\kappa<0$. The Fibonacci sequence instead satisfies $x_n=x_{n-1}+x_{n-2}$, with $x_0=0$ and $x_1=1$. Its next terms are $x_2=1$, $x_3=2$, and $x_4=3$.

A general homogeneous recurrence of order $k$ is

$$
a_ny_n+a_{n-1}y_{n-1}+\cdots+a_{n-k}y_{n-k}=0.
$$

For the characteristic-root method, the coefficients at each lag are held fixed as $n$ varies. Try $y_n=cr^n$. Substitution and factoring give

$$
cr^{n-k}\bigl(a_nr^k+a_{n-1}r^{k-1}+\cdots+a_{n-k}\bigr)=0.
$$

For a nonzero mode with $c\ne0$ and $r\ne0$, the parenthesized factor is the characteristic polynomial of degree $k$. With $k$ distinct nonzero roots $r_j$, the general solution has the form $y_n=\sum_{j=1}^k c_jr_j^n$. Use the starting values to find the constants $c_j$. For Fibonacci, $r^2=r+1$ gives $r=(1\pm\sqrt5)/2$, and the starting values give $x_n=\bigl(r_+^n-r_-^n\bigr)/\sqrt5$.

This is the discrete version of a mode of $d\vec y/dt=A\vec y$: in eigenvector coordinates, $y_j=c_je^{\lambda_jt}=c_j(e^{\lambda_j})^t$. The number $r=e^{\lambda}$ plays the role of the growth factor per unit time. Stability now means $|r|<1$ instead of $\operatorname{Re}\lambda<0$.

### Nonlinear difference equations: the logistic map

Start with the logistic differential equation $dy/dt=\alpha y(1-y)$. For $0<y(0)<1$ its solution increases monotonically to $1$.

![[Kyle Kabasares - Mathematical Modeling - Logistic solution with sampled points.png|**Fig. 74** The continuous logistic curve with points marked at several times.]]

An Euler step gives

$$
\begin{aligned}
y_n
&=y_{n-1}+\alpha\Delta t\,y_{n-1}(1-y_{n-1})\\
&=(1+\alpha\Delta t)y_{n-1}
\left(1-\frac{\alpha\Delta t}{1+\alpha\Delta t}y_{n-1}\right).
\end{aligned}
$$

Let $\mu=1+\alpha\Delta t$ and $x_n=\alpha\Delta t\,y_n/(1+\alpha\Delta t)$. For a nonzero step and positive $\alpha$, substitution gives the logistic map

$$
x_n=\mu x_{n-1}(1-x_{n-1}).
$$

As an example, take $\mu=1$ and $x_0=1/2$. The first iterates are $x_1=1/4$, $x_2=3/16$, and $x_3=(3/16)(13/16)=39/256$.

![[Kyle Kabasares - Mathematical Modeling - Logistic map iterates at parameter one.png|**Fig. 75** The iterates decrease toward zero in the example with $\mu=1$.]]

If the sequence converges to $x^*$, continuity gives the fixed-point equation $x^*=\mu x^*(1-x^*)$. Its solutions are $x^*=0$ and $x^*=1-1/\mu$. The second one corresponds to $y=1$, the equilibrium of the continuous equation.

A fixed point is stable when the map shrinks small deviations, that is, when $|g'(x^*)|<1$ for $g(x)=\mu x(1-x)$. This is the discrete counterpart of a negative eigenvalue. With $g'(x)=\mu(1-2x)$:

- At $x^*=0$, $g'(0)=\mu$. For $\mu=1$ the factor is exactly $1$, so the decay to zero is very slow (not geometric).
- At $x^*=1-1/\mu$, $g'(x^*)=2-\mu$. The fixed point is stable for $1<\mu<3$. For $2<\mu<3$ the factor is negative, so the iterates overshoot and approach $x^*$ with alternating sign.
- For $\mu>3$, $|2-\mu|>1$ and the fixed point is unstable. The iterates settle on a two-cycle instead.

In terms of the Euler step, $\mu>3$ means $\alpha\Delta t>2$: a step that is too large makes the numerical population oscillate, although the continuous logistic curve approaches $1$ without any oscillation.

```manim
const { Axes, Line, Text, Dot, VGroup, Create, FadeIn, FadeOut, Transform } = manim;

// Cobweb diagram of the logistic map x_n = mu x_{n-1} (1 - x_{n-1}).
const axes = new Axes({
  xRange: [0, 1, 0.2], yRange: [0, 1, 0.2], xLength: 5.6, yLength: 5.6,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 },
}).shift([-2.6, -0.1, 0]);
const diag = axes.plot((x) => x, { xRange: [0, 1], color: '#aaaaaa', strokeWidth: 3 });
const xLab = new Text({ text: 'x(n-1)', fontSize: 22 }).moveTo(axes.c2p(0.5, -0.17));
const yLab = new Text({ text: 'x(n)', fontSize: 22 }).moveTo(axes.c2p(-0.17, 0.5));
const dLab = new Text({ text: 'x(n) = x(n-1)', fontSize: 20, color: '#aaaaaa' }).moveTo(axes.c2p(0.82, 1.02));
scene.add(axes, diag, xLab, yLab, dLab);

const f = (mu) => (x) => mu * x * (1 - x);
const parab = (mu) => axes.plot(f(mu), { xRange: [0, 1], color: '#58c4dd', strokeWidth: 4 });

const stages = [
  { mu: 1.0, x0: 0.5, n: 8, note: 'μ = 1: slow decay to 0' },
  { mu: 2.5, x0: 0.12, n: 9, note: 'μ = 2.5: fixed point 0.6' },
  { mu: 3.2, x0: 0.15, n: 12, note: 'μ = 3.2: two-cycle' },
];

let curve = null;
let web = null;
let label = null;
for (const st of stages) {
  const next = parab(st.mu);
  const nextLabel = new Text({ text: st.note, fontSize: 26, color: '#ffff00' }).moveTo([3.6, 2.2, 0]);
  if (curve === null) {
    curve = next;
    label = nextLabel;
    await scene.play(new Create(curve, { duration: 1 }), new FadeIn(label, { duration: 1 }));
  } else {
    await scene.play(new FadeOut(web, { duration: 0.5 }));
    await scene.play(new Transform(curve, next, { duration: 1 }), new Transform(label, nextLabel, { duration: 1 }));
  }
  // Build the cobweb: vertical step to the curve, horizontal step to the diagonal.
  const g = f(st.mu);
  const lines = [];
  let x = st.x0;
  const start = new Dot({ point: axes.c2p(x, 0), radius: 0.06, color: '#fc6255' });
  lines.push(new Line({ start: axes.c2p(x, 0), end: axes.c2p(x, g(x)), color: '#fc6255', strokeWidth: 3 }));
  for (let k = 0; k < st.n; k++) {
    const y = g(x);
    lines.push(new Line({ start: axes.c2p(x, y), end: axes.c2p(y, y), color: '#fc6255', strokeWidth: 3 }));
    lines.push(new Line({ start: axes.c2p(y, y), end: axes.c2p(y, g(y)), color: '#fc6255', strokeWidth: 3 }));
    x = y;
  }
  web = new VGroup(start, ...lines);
  await scene.play(new FadeIn(start, { duration: 0.2 }));
  const dt = st.n > 10 ? 0.11 : 0.15;
  for (const l of lines) {
    await scene.play(new Create(l, { duration: dt }));
  }
  await scene.wait(0.8);
}

// Mark the two-cycle of the last stage: x = 0.513 and x = 0.799.
const mu = 3.2;
const a = (mu + 1 - Math.sqrt((mu - 3) * (mu + 1))) / (2 * mu);
const b = (mu + 1 + Math.sqrt((mu - 3) * (mu + 1))) / (2 * mu);
const cyc = new VGroup(
  new Dot({ point: axes.c2p(a, b), radius: 0.08, color: '#83c167' }),
  new Dot({ point: axes.c2p(b, a), radius: 0.08, color: '#83c167' }),
);
const cycLab = new Text({ text: 'x alternates 0.513, 0.799', fontSize: 24, color: '#83c167' }).moveTo([3.6, 1.5, 0]);
await scene.play(new FadeIn(cyc, { duration: 0.6 }), new FadeIn(cycLab, { duration: 0.6 }));
await scene.wait(1.5);
```

**Fig. 76** Cobweb diagram of the logistic map. From $x_{n-1}$, go vertically to the parabola to get $x_n$, then horizontally to the diagonal to use $x_n$ as the next input. For $\mu=1$ the iterates creep toward $0$; for $\mu=2.5$ they spiral into the fixed point $0.6$; for $\mu=3.2$ they settle on a two-cycle that alternates between $0.513$ and $0.799$.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $R$, $R_{\mathrm e}$ | 1 | Rabbit population | Number of prey animals, and its value at an equilibrium. |
| $W$, $W_{\mathrm e}$ | 1 | Wolf population | Number of predators in the rabbit and wolf model, and its value at an equilibrium. |
| $t$ | $\unit{s}$ | Elapsed time | Time in the population models, expressed in the chosen time unit. |
| $\alpha$ | $\unit{s^{-1}}$ | Growth rate | Fractional rate of increase of the rabbits, and the rate in the logistic equation $dy/dt=\alpha y(1-y)$. |
| $\beta$ | 1 | Predator effect coefficient | Reciprocal of the wolf count at which the rabbit growth term vanishes. |
| $\gamma$ | 1 | Prey effect coefficient | Reciprocal of the rabbit count at which the wolf growth term vanishes. |
| $\delta$ | $\unit{s^{-1}}$ | Wolf decline rate | Fractional rate of decline in the absence of prey. |
| $\lambda$ | $\unit{s^{-1}}$ | Eigenvalue | Eigenvalue of the Jacobian or of the linear system, which gives the exponential rate of each mode. |
| $\bar R$, $\bar W$ | 1 | Relative populations | Rabbit and wolf populations divided by their respective nonzero equilibrium values. |
| $\bar t$ | 1 | Rescaled time | Elapsed time multiplied by the rabbit growth rate. |
| $\epsilon$ | 1 | Rate ratio | Ratio of the wolf decline rate to the rabbit growth rate. |
| $H$ | 1 | Conserved quantity | Function of the relative populations that is constant along each predator–prey orbit. |
| $h$, $\Delta t$ | $\unit{s}$ | Time step | Step size of the Runge–Kutta and Euler methods. |
| $y$, $y_n$ | 1 | Population | Population in the logistic equation, and the population in generation or step $n$. |
| $\kappa$ | 1 | Growth multiplier | Constant factor in the linear recurrence $y_n=\kappa y_{n-1}$. |
| $x_n$ | 1 | Scaled population | Rescaled variable of the logistic map. |
| $\mu$ | 1 | Logistic-map parameter | Multiplier $\mu=1+\alpha\Delta t$ in the logistic map. |

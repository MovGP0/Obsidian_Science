---
title: "Variational modeling of paths and surfaces"
---

> [!TLDR]
> Vary a function while its endpoint values stay fixed to get the Euler–Lagrange equation. The shortest path is a straight line, and the minimal surface of revolution is a catenoid, which exists only when the end circles are large enough.

## Worked lecture material

##### Functionals

A scalar function such as $f(x)=x^2$ takes a number as input and returns a number. A functional $L$ takes a function as input and returns a number.

The page gives five examples.

1. Evaluation at $a$, $L(f)=f(a)$.
2. The endpoint difference, $L(f)=f(b)-f(a)$.
3. The integral, $L(f)=\int_a^b f(t)\,dt$.
4. The integral of the square, $L(f)=\int_a^b(f(t))^2\,dt$.
5. A weighted integral, $L(f)=\int_a^b f(t)g(t)\,dt$, for a given kernel $g(t)$. The example kernel is $g(t)=1/(1+t^2)$.

The page diagrams a real scalar function as $x\mapsto f(x)$ from $\mathbb R$ into $\mathbb R$. It diagrams a functional as $f\mapsto L(f)$ from a space of functions into $\mathbb R$. The examples of function spaces are $L^1[a,b]$, with $\int_a^b|f(t)|\,dt$ finite, and $L^2[a,b]$, with $\int_a^b|f(t)|^2\,dt$ finite. The evaluation examples use a domain where point values are defined, such as continuous functions.

**6. Arc length.** The length of the graph of $f$ on $[a,b]$ is another functional.

$$
L(f)=\int_a^b\sqrt{1+f'(x)^2}\,dx.
$$

Consider functionals of the form $L(f)=\int_a^b h(f(t),f'(t))\,dt$. A variation is a small perturbation $\epsilon\eta(x)$, where $\epsilon\in\mathbb R$ and $\eta$ is chosen so the perturbed function is admissible. For fixed endpoint values, take $\eta(a)=\eta(b)=0$. Then $f+\epsilon\eta$ has the same endpoint values as $f$.

**Example.** On $[0,1]$ take $f(x)=x^2$, $\eta(x)=\sin(3\pi x)$, and $\epsilon=0.1$. Because $\sin0=\sin3\pi=0$, the perturbed curve $x^2+0.1\sin(3\pi x)$ starts at $(0,0)$ and ends at $(1,1)$, like the parabola.

![[Kyle Kabasares - Mathematical Modeling - Endpoint preserving variation of a parabola.png|**Fig. 102** The sketch compares the parabola with a perturbed curve that has the same endpoints.]]

The notes ask whether a functional can be optimized. They write $L(f)<L(f+\epsilon\eta)$ for positive $\epsilon$ and any variation $\eta$. This strict inequality describes a strict minimum when tested on nonzero admissible variations in the relevant neighborhood. Testing both $\eta$ and $-\eta$ covers either sign of the perturbation. The next example fixes $f(a)=f_a$ and $f(b)=f_b$.

Minimize the graph length $L(f)=\int_a^b\sqrt{1+(f'(t))^2}\,dt$ between fixed endpoints $(a,f_a)$ and $(b,f_b)$.

![[Kyle Kabasares - Mathematical Modeling - Fixed endpoints for the arc length problem.png|**Fig. 103** The two prescribed points set the boundary values of the curve.]]

One approach is to try a quadratic $f(x)=Ax^2+Bx+C$. More generally, discretize the problem so that only finitely many variables need to be determined. Use

$$
\Delta x=\frac{b-a}{N},
\qquad
x_i=a+i\Delta x,
\qquad
x_0=a,\quad x_N=b.
$$

With $f_i\approx f(x_i)$, the polygonal arc length is

$$
L(f_1,\ldots,f_{N-1})
=\sum_{i=1}^N\sqrt{(\Delta x)^2+(f_i-f_{i-1})^2}.
$$

The interior values $f_1,\ldots,f_{N-1}$ are the variables to optimize. The endpoint ordinates are fixed: $f_0=f_a$ and $f_N=f_b$. The infinite-dimensional problem thus becomes an ordinary minimization in $N-1$ variables.

For the functional $\int_a^b\sqrt{f^2+(f')^2}\,dx$, the analogous discretization is

$$
L\approx\sum_{i=1}^N \Delta x
\sqrt{f_i^2+\left(\frac{f_i-f_{i-1}}{\Delta x}\right)^2}.
$$

Another approach is to represent the function in a finite basis and solve for the coefficients. The trigonometric example reads

$$
f(x)=b_0+\sum_{k=1}^N\bigl(a_k\sin(kx)+b_k\cos(kx)\bigr).
$$

Both terms use the variable argument $kx$.

##### Euler–Lagrange equations

The lecture asks whether a functional is linear, how it can be linearized, and what happens at an optimal function. The goal is to find the function $f(t)$ that optimizes $J(f)$.

A functional is linear if

$$
J(af+bg)=aJ(f)+bJ(g)
\qquad\text{for }a,b\in\mathbb R.
$$

The ordinary integral $J(f)=\int_a^b f(t)\,dt$ is linear. The graph-length functional $J(f)=\int_a^b\sqrt{1+f'(t)^2}\,dt$ is nonlinear.

**Idea.** For an ordinary function, a minimum is a point where the derivative is zero. A functional has no single derivative, but we can reduce it to a function of one real variable. Fix a direction $\eta$ in function space and move along it by $\epsilon$. If $f$ is optimal, then no small step in any admissible direction can decrease $J$ to first order. Thus the one-variable derivative at $\epsilon=0$ must be zero for every $\eta$.

The notes recall the ordinary difference quotient $f'(a)=\lim_{h\to0}[f(a+h)-f(a)]/h$. They then try using the change $\epsilon\eta(x)$ as the denominator of a functional difference quotient and observe that it vanishes wherever $\eta(x)=0$. So divide by the real number $\epsilon$ instead. To vary the function while preserving its endpoints, choose $\eta(a)=\eta(b)=0$ and vary the small real parameter $\epsilon$. This gives a function of one variable,

$$
H(\epsilon)=J(f+\epsilon\eta).
$$

For the arc-length functional, varying $f$ along $\eta$ gives

$$
H(\epsilon)=\int_a^b\sqrt{1+\bigl(f'(t)+\epsilon\eta'(t)\bigr)^2}\,dt.
$$

Seek $f$ for which $\epsilon=0$ is a critical point of $H$ for every admissible choice of $\eta$.

Consider the more general functional

$$
J(f)=\int_a^b g(t,f(t),f'(t))\,dt,
$$

where $g(t,p,q)$ is twice differentiable. The letters $p$ and $q$ are placeholders for the values of $f$ and $f'$. For arc length, $g(t,p,q)=\sqrt{1+q^2}$. Write

$$
H(\epsilon)=\int_a^b
g\bigl(t,f(t)+\epsilon\eta(t),f'(t)+\epsilon\eta'(t)\bigr)\,dt.
$$

Differentiate under the integral sign. The chain rule gives zero for the derivative of the first argument with respect to $\epsilon$, $\eta(t)$ for the second, and $\eta'(t)$ for the third. Hence

$$
H'(\epsilon)=\int_a^b
\left(g_p\,\eta(t)+g_q\,\eta'(t)\right)\,dt,
$$

with $g_p$ and $g_q$ evaluated at the perturbed arguments. At a stationary function, $H'(0)=0$ for every admissible $\eta$.

The $\eta'$ term is inconvenient because it is not a multiple of $\eta$. Integration by parts moves the derivative from $\eta$ onto $g_q$. Take $u=g_q(t,f(t),f'(t))$ and $dv=\eta'(t)\,dt$, so $v=\eta(t)$. The boundary term $\left[g_q\eta\right]_a^b$ vanishes because $\eta(a)=\eta(b)=0$. The remaining variation is

$$
H'(0)=\int_a^b \eta(t)
\left[
g_p(t,f(t),f'(t))
-\frac{d}{dt}g_q(t,f(t),f'(t))
\right]dt.
$$

Here $d/dt$ is the total derivative along $f$, not a partial derivative. At an optimum the first variation vanishes for every admissible $\eta$. The bracket must then be zero everywhere: if it were positive near some point, a bump $\eta\ge0$ at that point would make the integral positive. This is the fundamental lemma of the calculus of variations, and it gives the Euler–Lagrange equation

$$
g_p(t,f(t),f'(t))-\frac{d}{dt}g_q(t,f(t),f'(t))=0.
$$

This generally gives a second-order ODE for $f$, with the prescribed values $f(a)=f_a$ and $f(b)=f_b$. The equation is a necessary condition. A solution is stationary, but it can be a minimum, a maximum, or neither. The catenoid example below shows a stationary surface that is not a minimum.

##### Arc length and surface area

The lecture lists two applications of the Euler–Lagrange equation, minimizing arc length and minimizing surface area.

The notes recall the functional $\int_a^b g(t,f(t),f'(t))\,dt$ and the stationarity equation $g_p-d(g_q)/dt=0$ with fixed endpoint values. The first example minimizes arc length between two points.

Minimize the arc length between $(a,f_a)$ and $(b,f_b)$.

![[Kyle Kabasares - Mathematical Modeling - Straight segment between arc length endpoints.png|**Fig. 104** A dashed straight segment joins the two prescribed points.]]

The functional is $J(f)=\int_a^b\sqrt{1+f'(t)^2}\,dt$, with $g(t,p,q)=\sqrt{1+q^2}$. Since

$$
g_p=0,\qquad
g_q=\frac{q}{\sqrt{1+q^2}},
$$

the Euler–Lagrange equation becomes

$$
\frac{d}{dt}\left(\frac{f'(t)}{\sqrt{1+f'(t)^2}}\right)=0.
$$

Absorb the overall sign into the integration constant and write $f'(t)/\sqrt{1+f'(t)^2}=A$. Squaring gives $(1-A^2)f'(t)^2=A^2$. The unsquared relation keeps the sign, so $f'(t)=A/\sqrt{1-A^2}=C$ for $|A|<1$. Therefore $f(t)=Ct+C_1$.

The slope is constant, so the graph is the straight segment through the two endpoints. The two endpoint conditions fix $C$ and $C_1$. This confirms the expected answer and checks the method on a known case.

##### Surface of revolution

Connect $(a,f(a))$ and $(b,f(b))$ by a graph whose revolution about the horizontal axis has minimum area. A physical model is a soap film stretched between two coaxial wire rings. Surface tension pulls the film to a shape of least area.

![[Kyle Kabasares - Mathematical Modeling - Surface of revolution with fixed boundary circles.png|**Fig. 105** Rotating the connecting profile gives a surface with prescribed boundary circles at $a$ and $b$.]]

If $f_a=f_b$, one candidate is a cylinder. Its lateral area is $2\pi f_a(b-a)$. A profile that curves in toward the axis is shorter in circumference near the middle, so it can have less area than the cylinder.

![[Kyle Kabasares - Mathematical Modeling - Equal radii and trial cylinder.png|**Fig. 106** A curved profile and a trial cylinder between boundary circles of equal radius.]]

A thin band of the surface at position $t$ has circumference $2\pi f(t)$ and slant width $\sqrt{1+f'(t)^2}\,dt$. For a positive profile $f$, the area functional and its integrand are therefore

$$
J(f)=\int_a^b 2\pi f(t)\sqrt{1+f'(t)^2}\,dt,
\qquad
g(t,p,q)=2\pi p\sqrt{1+q^2}.
$$

The partial derivatives are $g_p=2\pi\sqrt{1+q^2}$ and $g_q=2\pi pq/\sqrt{1+q^2}$. After canceling the common factor $2\pi$, the Euler–Lagrange equation reads

$$
\sqrt{1+f'(t)^2}
-\frac{d}{dt}\left(\frac{f(t)f'(t)}{\sqrt{1+f'(t)^2}}\right)=0.
$$

The integrand does not depend on $t$ explicitly. For such problems, multiplying the Euler–Lagrange equation by $f'$ turns it into an exact derivative, so it can be integrated once. The result is the derivative of an expression that must therefore be constant.

$$
\frac{d}{dt}\left(
f\sqrt{1+(f')^2}-\frac{f(f')^2}{\sqrt{1+(f')^2}}
\right)=0.
$$

Combining the terms over a common denominator gives

$$
\frac{f}{\sqrt{1+(f')^2}}=C,
\qquad
f=C\sqrt{1+(f')^2}.
$$

Using $1+\sinh^2 u=\cosh^2 u$, a positive catenary solution is

$$
f(t)=C\cosh\left(\frac{t+C_2}{C}\right),
\qquad
f'(t)=\sinh\left(\frac{t+C_2}{C}\right),
\qquad C>0.
$$

The constant $C$ is the smallest radius of the surface, the radius of its neck. The constant $C_2$ shifts the neck along the axis. The surface obtained by rotating a catenary is a **catenoid**.

**First trial: $(0,0)$ to $(1,1)$.** The notes point to $C=0$ when trying to impose $f(0)=0$. Every positive catenary in this family has $f(t)\ge C>0$, so no catenary reaches the axis, and the formula is undefined at $C=0$. The Euler–Lagrange equation has no smooth solution with these boundary values. The infimum of the area is then approached by a degenerate shape: the disc of radius 1 at $t=1$ joined to the point $t=0$ by a segment of the axis, with area $\pi$.

![[Kyle Kabasares - Mathematical Modeling - Boundary trial from the axis to unit radius.png|**Fig. 107** A sketch of the trial boundary values $f(0)=0$ and $f(1)=1$.]]

**Second trial: symmetric rings.** Take end circles of radius 2 at $t=-1$ and $t=1$, so $f(-1)=f(1)=2$. Symmetry gives $C_2=0$. Then

$$
2=C\cosh(1/C).
$$

This equation has **two** roots, which can be found numerically:

$$
C\approx1.697
\qquad\text{and}\qquad
C\approx0.470.
$$

The first root gives a shallow catenoid with a wide neck. The second gives a deep catenoid with a narrow neck.

```graph
bounds: [-1.4, 2.45, 1.4, -0.3]
height: 460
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
  {type: functiongraph, def: [f:1.697*cosh(x/1.697), -1, 1], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:0.4702*cosh(x/0.4702), -1, 1], att: {strokeColor: '#d1495b', strokeWidth: 3, dash: 2}},
  {type: point, def: [-1, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#333333', strokeColor: '#333333'}},
  {type: point, def: [1, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#333333', strokeColor: '#333333'}},
  {type: text, def: [1.06, 2.1, 'end circle, radius 2'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom'}},
  {type: text, def: [0.05, 1.6, 'C ≈ 1.697 (minimum)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top', color: '#2455e6'}},
  {type: text, def: [0.05, 0.36, 'C ≈ 0.470 (unstable)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top', color: '#d1495b'}},
  {type: text, def: [1.33, -0.14, 't'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.06, 2.38, 'f(t)'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 107a** The two catenary profiles $f(t)=C\cosh(t/C)$ through the end points $(\pm1,2)$. Rotation about the $t$-axis gives a shallow catenoid (solid) and a deep catenoid (dashed).

Both profiles solve the Euler–Lagrange equation, so compare their areas. For $f(t)=C\cosh(t/C)$ on $[-1,1]$, the identity $\cosh^2u=\tfrac12(1+\cosh2u)$ gives

$$
A(C)=2\pi\int_{-1}^{1}C\cosh^2\!\left(\frac tC\right)dt
=2\pi C\left(1+\frac C2\sinh\frac2C\right).
$$

| Candidate surface | $C$ | Area |
| --- | --- | --- |
| Shallow catenoid | $1.697$ | $\approx23.97$ |
| Deep catenoid | $0.470$ | $\approx27.38$ |
| Two flat discs of radius 2 (Goldschmidt solution) | — | $2\cdot\pi\cdot2^2=8\pi\approx25.13$ |

The shallow catenoid has the least area, so it is the minimizer. The deep catenoid is only stationary: its first variation is zero, but a small change of shape decreases its area. A soap film never takes the deep shape, because it is unstable.

**When does a catenoid exist?** Write the end condition as $R=C\cosh(1/C)$ for end radius $R$ and half-separation 1. The right side has a minimum: it is large for small $C$ (the $\cosh$ term grows fast) and for large $C$ (the factor $C$ grows). Numerically, the minimum is

$$
\min_{C>0}C\cosh(1/C)\approx1.509
\qquad\text{at}\qquad C\approx0.834.
$$

```graph
bounds: [-0.2, 4.6, 3.2, -0.4]
height: 420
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
  {type: functiongraph, def: [f:x*cosh(1/x), 0.3, 3], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[0, 2], [3, 2]], att: {straightFirst: false, straightLast: false, strokeColor: '#d1495b', strokeWidth: 2, fixed: true}},
  {type: line, def: [[0, 1.509], [3, 1.509]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#777777', strokeWidth: 1.5, fixed: true}},
  {type: point, def: [0.4702, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [1.6967, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0.8336, 1.5089], att: {size: 4, fixed: true, withLabel: false, fillColor: '#333333', strokeColor: '#333333'}},
  {type: text, def: [0.47, 2.12, 'C ≈ 0.470'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom'}},
  {type: text, def: [1.75, 1.9, 'C ≈ 1.697'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [3, 2.08, 'end radius 2'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom', color: '#d1495b'}},
  {type: text, def: [3, 1.42, 'minimum ≈ 1.509 at C ≈ 0.834'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.36, 4.1, 'C cosh(1/C)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [3.15, -0.2, 'C'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 107b** The end condition $C\cosh(1/C)=2$. The horizontal line at radius 2 cuts the curve twice, which gives the two catenoids. A line below the minimum $\approx1.509$ does not cut the curve, so no catenoid exists.

This gives three cases for rings of radius $R$ at $t=\pm1$:

- $R>1.509$: two catenoids exist. The one with larger $C$ is the stable one. It is the global minimizer only while its area is less than the disc area $2\pi R^2$.
- $R\approx1.509$: the two catenoids merge into one.
- $R<1.509$: no catenoid exists. If you pull the rings apart slowly, the soap film breaks. It then jumps to the **Goldschmidt solution**: two flat discs, connected by a segment of the axis that has no area.

The $(0,0)$–$(1,1)$ trial is an extreme case of the last situation, because one end radius is zero.

## Related project notes: finite-time Lyapunov estimate

The same lecture pages contain project notes on chaotic motion. They belong with [[Entropy and Lyapunov exponents]] and are kept here only as a record. The notes list testing different gravities, considering a rover's transfer between planets, discussing a second robotic example, asking whether a small nudge causes chaos, and deciding what constitutes a realistic rover arm.

The state vector and its initial value are

$$
\vec y(t)=\begin{pmatrix}
\mechanical{\theta}_1(t)\\
d\mechanical{\theta}_1/dt\\
\mechanical{\theta}_2(t)\\
d\mechanical{\theta}_2/dt
\end{pmatrix},
\qquad
\vec y_0=\begin{pmatrix}
\mechanical{\theta}_1(0)\\
(d\mechanical{\theta}_1/dt)(0)\\
\mechanical{\theta}_2(0)\\
(d\mechanical{\theta}_2/dt)(0)
\end{pmatrix}.
$$

The page sketches a perturbed initial state $\vec y_0+\Delta\vec y$, with the perturbation read as $\Delta\vec y=\epsilon(1,1,1,1)^T$ in the numerical coordinates.

For two nearby initial states, the notes use the approximate separation law

$$
\|F_i(\vec x_0)-F_i(\vec x_0+\Delta\vec x)\|
\approx e^{\lambda t}\|\Delta\vec x\|.
$$

Taking a logarithm gives the finite-time estimate

$$
\lambda\approx\frac1t\ln\left(
\frac{\|F_i(\vec x_0)-F_i(\vec x_0+\Delta\vec x)\|}{\|\Delta\vec x\|}
\right).
$$

The denominator is the size of the initial perturbation used in the numerator. For homework 5, the notes use $\Delta\vec x=(1,0,0)^T$, so $\|\Delta\vec x\|=1$ and the denominator drops out. The time $t$ in the estimate is the elapsed time between the initial state and the sampled state, not the step size `dt` of the MATLAB code.

The bottom of the page starts a table of the three coordinates $x,y,z$ at successive time indices, with $(x_1,y_1,z_1)$ in the first row.

The notes compare the $z$ coordinates from two runs that start at $\vec y_0$ and $\vec y_0+\Delta\vec y$. They write the separation model as

$$
\left|z(\vec y_0,t)-z(\vec y_0+\Delta\vec y,t)\right|
\approx e^{\lambda t}\|\Delta\vec y\|.
$$

Denote the two values by $A$ and $B$. With the initial perturbation normalized to $\|\Delta\vec y\|=1$, taking the logarithm gives $\ln|A-B|\approx\lambda t$, hence $\lambda\approx t^{-1}\ln|A-B|$.

A run with $n$ sampled states and three coordinates can be stored in an $n\times3$ matrix. The page sketches a MATLAB procedure that preallocates a column with `zeros(length(xout),1)` and stores the norm of the difference between the two runs at each row `i`. It labels `sum(A)/length(A)` as the Lyapunov exponent. With the array populated as written, that expression averages the distances. The estimate above uses their logarithmic growth relative to the initial separation and elapsed time.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $t$ | $\unit{s}$ | Elapsed time | Time between the initial state and the sampled state in the Lyapunov estimate. |
| $\epsilon$ | 1 | Variation parameter | Small real factor that scales the variation $\eta$ or the initial perturbation. |
| $\lambda$ | $\unit{s^{-1}}$ | Lyapunov exponent | Exponential rate of growth or decay of a perturbation in time. |
| $\mechanical{\theta}_1$, $\mechanical{\theta}_2$ | $\unit{rad}$ | Angular coordinates | The two angles in the rover-arm state. |

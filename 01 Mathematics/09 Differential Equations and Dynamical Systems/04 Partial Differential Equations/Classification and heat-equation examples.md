---
title: "Classification and heat-equation examples"
---

> [!TLDR]
> Classify linear second-order PDEs by the sign of a discriminant, derive the heat equation from an energy balance, and solve a rod problem by separation of variables and a sine series of the initial data.

## Introduction to PDEs

An ordinary differential equation such as $y''(t)+2y(t)=e^t$ uses a function of one independent variable. A partial differential equation uses a function of several independent variables. For example, the one-dimensional heat equation for the temperature $\thermal{u}(\mechanical{x},\signal{t})$ is

$$
\frac{\partial\thermal{u}}{\partial\signal{t}}
=\thermal{k}\frac{\partial^2\thermal{u}}{\partial\mechanical{x}^2}.
$$

The equation says: the temperature at a point rises when the profile curves upward there ($\thermal{u}_{xx}>0$, the point is colder than its neighbors) and falls when the profile curves downward.

### Partial differential equations and notation

A PDE is a relation involving partial derivatives of an unknown function $u$. In applications, $u$ can depend on spatial variables $x,y,z$ and a time variable $t$. The derivative notation on this page is

$$
\begin{aligned}
u_x&=\frac{\partial u}{\partial x},\\
u_{xx}&=\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\right)
=\frac{\partial^2u}{\partial x^2},\\
u_{xt}&=\frac{\partial}{\partial t}\left(\frac{\partial u}{\partial x}\right)
=\frac{\partial^2u}{\partial t\,\partial x}.
\end{aligned}
$$

The mixed partials $u_{xy}=\partial_y(\partial_xu)$ and $u_{yx}=\partial_x(\partial_yu)$ can differ without a regularity hypothesis. They agree if $u$ has continuous second partial derivatives in a neighborhood.

## Classification of linear second-order PDEs

### Linear second-order equations in two variables

For $u=u(x,y)$, the general form is

$$
A u_{xx}+B u_{xy}+C u_{yy}+D u_x+E u_y+F u=G. \tag{I}
$$

The coefficients and the forcing $G$ can be constant or depend on the independent variables $x,y$. They must not depend on the unknown $u$; otherwise the equation is not linear.

### The discriminant test

Laplace's equation is $u_{xx}+u_{yy}=0$. Its coefficients in (I) are $A=C=1$ and $B=D=E=F=G=0$. A second example is $u_{xx}+4u_{xy}+4u_{yy}+u=1$, with $A=1$, $B=4$, $C=4$.

Only the second-order part $Au_{xx}+Bu_{xy}+Cu_{yy}$ decides the type. Where this part is nonzero, use the discriminant $B^2-4AC$:

| Sign | Type | Example |
| --- | --- | --- |
| $B^2-4AC>0$ | Hyperbolic | Wave equation |
| $B^2-4AC=0$ | Parabolic | Heat equation |
| $B^2-4AC<0$ | Elliptic | Laplace equation |

For the two examples: Laplace's equation gives $0-4=-4<0$ (elliptic), and $u_{xx}+4u_{xy}+4u_{yy}+u=1$ gives $16-16=0$ (parabolic).

> [!note]
> [[Classification of second-order PDEs]] writes the mixed term as $2Bu_{xy}$ and uses $B^2-AC$. The two conventions agree: if the mixed coefficient here is $B=2B'$, then $B^2-4AC=4(B'^2-AC)$, which has the same sign.

### Why the names come from conics

The names parallel the classification of nondegenerate conics $ax^2+bxy+cy^2+dx+ey+f=0$. Replace $u_{xx}$ by $x^2$, $u_{xy}$ by $xy$, and $u_{yy}$ by $y^2$, and the second-order part of (I) becomes the quadratic part of a conic. With the mixed coefficient written as $b$, the determinant of the quadratic part is $ac-b^2/4$. A negative determinant gives a hyperbola, a positive determinant gives an ellipse. The source notes write $ac-b^2$, which corresponds to a mixed term written as $2bxy$. In both examples below the mixed coefficient is zero, so the two forms agree.

For the hyperbola $x^2-y^2=1$, $a=1$, $b=0$, $c=-1$, so the determinant is negative.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Hyperbola.png|**Fig. 9** The two branches of $x^2-y^2=1$ meet the horizontal axis at $x=-1$ and $x=1$.]]

For the ellipse $x^2/4+y^2=1$, the determinant is $(1/4)\cdot1=1/4>0$.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Ellipse.png|**Fig. 10** The ellipse has horizontal semiaxis $2$ and vertical semiaxis $1$.]]

### The wave and heat equations

The wave equation is

$$
\frac{\partial^2\mechanical{u}}{\partial\signal{t}^2}
=\mechanical{c}^2\frac{\partial^2\mechanical{u}}{\partial\mechanical{x}^2},
\qquad \mechanical{u}=\mechanical{u}(\mechanical{x},\signal{t}).
$$

Write it as $\mechanical{c}^2\mechanical{u}_{xx}-\mechanical{u}_{tt}=0$ with $(\mechanical{x},\signal{t})$ in the roles of $(x,y)$. The coefficients are $A=\mechanical{c}^2$, $B=0$, and $C=-1$, so $B^2-4AC=4\mechanical{c}^2>0$ for nonzero wave speed. The wave equation is hyperbolic.

For the heat equation $\thermal{k}\thermal{u}_{xx}-\thermal{u}_t=0$ with $\thermal{k}>0$, the coefficients are $A=\thermal{k}$, $B=C=0$, and $E=-1$. Thus $B^2-4AC=0$ and the equation is parabolic. The time derivative is only first order, so it does not enter the discriminant.

## Separation of variables: a first example

The method of **separation of variables** seeks a product $u(x,y)=X(x)Y(y)$ for equation (I). The goal is to replace one PDE by two ODEs for the single-variable factors.

Try this on $u_x=u_y$. Set $u(x,y)=X(x)Y(y)$, so $u_x=X'(x)Y(y)$ and $u_y=X(x)Y'(y)$. For a nonzero product, divide by $XY$:

$$
\frac{X'(x)}{X(x)}=\frac{Y'(y)}{Y(y)}=-\lambda.
$$

The left side depends only on $x$ and the right side only on $y$. If you change $x$ and keep $y$ fixed, the right side does not change, so the left side must also stay the same. Thus the common value is a constant. This gives $X'+\lambda X=0$ and $Y'+\lambda Y=0$, with $X(x)=C_1e^{-\lambda x}$ and $Y(y)=C_2e^{-\lambda y}$. The separated solution is

$$
u(x,y)=C_1C_2e^{-\lambda(x+y)}.
$$

Check: $u_x=u_y=-\lambda u$. Every separated solution is a function of $x+y$. The general solution of $u_x=u_y$ is $u=g(x+y)$ for any differentiable $g$, so separation finds only the exponential members of this family.

## Deriving the heat equation

### Conservation of energy in a solid

Let $\Omega$ be a region occupied by a solid. The unknown $\thermal{u}(\mechanical{x},\mechanical{y},\mechanical{z},\signal{t})$ gives the temperature at position $(\mechanical{x},\mechanical{y},\mechanical{z})$ and time $\signal{t}$.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Solid region for heat conduction.png|**Fig. 11** The solid region $\Omega$ is shown in three spatial coordinates, with an arrow pointing into the region.]]

Heat flows from higher temperature to lower temperature. For any part of the solid:

$$
\text{rate of change of thermal energy}=\text{heat rate in}-\text{heat rate out}+\text{heat generated inside per unit time}.
$$

### Energy balance in a thin conducting rod

Take a thin circular rod of cross-sectional area $\mechanical{A}$ with insulated sides and no internal heat generation. Consider a slice from $\mechanical{x}$ to $\mechanical{x}+\Delta\mechanical{x}$. Heat crosses only its two end faces, by conduction.

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Thin conducting rod.png|**Fig. 12** A slice in the conducting rod extends from $\mechanical{x}$ to $\mechanical{x}+\Delta\mechanical{x}$.]]

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Rod slice.png|**Fig. 13** The slice volume is $\mechanical{A}\Delta\mechanical{x}$.]]

**Stored energy.** Let $\mechanical{\rho}$ be the material density and $\thermal{c}$ its specific heat capacity. The slice has mass $\mechanical{m}=\mechanical{\rho}\mechanical{A}\Delta\mechanical{x}$. Approximate the slice temperature by $\thermal{u}(\mechanical{x},\signal{t})$. Its thermal energy relative to the chosen reference is then

$$
\thermal{Q}\approx\thermal{c}\mechanical{m}\thermal{u}(\mechanical{x},\signal{t}),\qquad
\thermal{Q}_t\approx\thermal{c}\mechanical{\rho}\mechanical{A}\Delta\mechanical{x}\,
\thermal{u}_t(\mechanical{x},\signal{t}).
$$

Here $\mechanical{m}$ is the mass of the slice. The sketch in the source uses $m$ for the mass per unit length instead.

**Heat flow through the faces.** Fourier's law says that the heat flux is proportional to the negative temperature gradient. With conductivity $\thermal{K}$, the heat rates in the positive $\mechanical{x}$ direction across the left and right faces are $-\thermal{K}\mechanical{A}\thermal{u}_x(\mechanical{x},\signal{t})$ and $-\thermal{K}\mechanical{A}\thermal{u}_x(\mechanical{x}+\Delta\mechanical{x},\signal{t})$. Heat in at the left minus heat out at the right gives the slice balance

$$
\thermal{c}\mechanical{\rho}\mechanical{A}\Delta\mechanical{x}\,\thermal{u}_t
\approx \thermal{K}\mechanical{A}
\bigl[\thermal{u}_x(\mechanical{x}+\Delta\mechanical{x},\signal{t})
-\thermal{u}_x(\mechanical{x},\signal{t})\bigr].
$$

### The one-dimensional heat equation

Divide the slice balance by $\thermal{c}\mechanical{\rho}\mechanical{A}\Delta\mechanical{x}$ to obtain the difference quotient

$$
\thermal{u}_t\approx
\frac{\thermal{K}}{\thermal{c}\mechanical{\rho}}
\frac{\thermal{u}_x(\mechanical{x}+\Delta\mechanical{x},\signal{t})
-\thermal{u}_x(\mechanical{x},\signal{t})}{\Delta\mechanical{x}}.
$$

As $\Delta\mechanical{x}\to0$, the quotient becomes $\thermal{u}_{xx}$, and this gives the heat equation

$$
\thermal{u}_t=\frac{\thermal{K}}{\thermal{c}\mechanical{\rho}}\thermal{u}_{xx}
=\thermal{k}\thermal{u}_{xx}.
$$

The thermal diffusivity $\thermal{k}=\thermal{K}/(\thermal{c}\mechanical{\rho})$ is large for a material that conducts heat well but stores little of it.

For a rod of length $\mechanical{L}$, a complete problem also needs the initial temperature $\thermal{u}(\mechanical{x},0)=\thermal{f}(\mechanical{x})$ and boundary conditions, for example $\thermal{u}(0,\signal{t})=\thermal{u}(\mechanical{L},\signal{t})=0$ (both ends held at the reference temperature).

### Laplace's equation as steady heat conduction

In two dimensions, the heat equation is $\thermal{u}_t=\thermal{k}(\thermal{u}_{xx}+\thermal{u}_{yy})$. If the temperature on a plate is time independent, $\thermal{u}_t=0$. With $\thermal{k}>0$, this gives

$$
\Delta\thermal{u}=\thermal{u}_{xx}+\thermal{u}_{yy}=0.
$$

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Hot plate.png|**Fig. 14** A plate motivates the two-dimensional steady-temperature model.]]

Thus a steady temperature is a solution of the elliptic Laplace equation, and the time-dependent problem is parabolic.

## Solving the heat equation on a rod

### Practice final, problem 5

The specific problem, in numerical coordinates, is

$$
\begin{cases}
u_t=3u_{xx},&0<x<4,\quad t>0,\\
u(x,0)=\sin x,&0<x<4,\\
u(0,t)=u(4,t)=0,&t>0.
\end{cases}
$$

The equation holds in the interior, and the endpoint values hold for positive time. The initial profile has $\sin 4\approx-0.757\ne0$, so the initial data do not match the boundary value at $x=4$. A solution with these data cannot be continuous at the corner $(4,0)$. This does not prevent a solution for $t>0$; the mismatch only shows up in the series at $t=0$ (Fig. 15).

The plan has three steps: find separated solutions that satisfy the boundary conditions, add them, and choose the coefficients to match the initial data. First do this for a general rod $0<\mechanical{x}<\mechanical{L}$ with $\thermal{u}_t=\thermal{k}\thermal{u}_{xx}$ and $\thermal{u}(\mechanical{x},0)=\thermal{f}(\mechanical{x})$.

### Step 1: separated solutions

Set $\thermal{u}(\mechanical{x},\signal{t})=X(\mechanical{x})T(\signal{t})$. Then $\thermal{u}_t=X(\mechanical{x})T'(\signal{t})$ and $\thermal{u}_{xx}=X''(\mechanical{x})T(\signal{t})$, so

$$
X(\mechanical{x})T'(\signal{t})=\thermal{k}X''(\mechanical{x})T(\signal{t}).
$$

Dividing by $\thermal{k}XT$ gives

$$
\frac{X''(\mechanical{x})}{X(\mechanical{x})}=\frac{T'(\signal{t})}{\thermal{k}T(\signal{t})}=-\lambda.
$$

The left side is independent of $\signal{t}$ and the right side independent of $\mechanical{x}$, so their common value is constant. Therefore

$$
X''+\lambda X=0,\qquad T'+\thermal{k}\lambda T=0.
$$

For a nonzero time factor, the boundary conditions $\thermal{u}(0,\signal{t})=\thermal{u}(\mechanical{L},\signal{t})=0$ require $X(0)=X(\mechanical{L})=0$.

- For $\lambda=0$, $X=C_1+C_2\mechanical{x}$, and both end conditions give $C_1=C_2=0$.
- For $\lambda=-\beta^2<0$, $X=C_1\cosh(\beta\mechanical{x})+C_2\sinh(\beta\mechanical{x})$. Then $X(0)=0$ gives $C_1=0$, and $\sinh(\beta\mechanical{L})\ne0$ gives $C_2=0$.
- For $\lambda=\alpha^2>0$, $X(\mechanical{x})=C_1\cos(\alpha \mechanical{x})+C_2\sin(\alpha \mechanical{x})$. Then $X(0)=0$ gives $C_1=0$, and $X(\mechanical{L})=C_2\sin(\alpha\mechanical{L})=0$ with $C_2\ne0$ gives $\alpha=n\pi/\mechanical{L}$.

Thus only positive eigenvalues remain:

$$
\lambda_n=\left(\frac{n\pi}{\mechanical{L}}\right)^2,\qquad
X_n(\mechanical{x})=\sin\left(\frac{n\pi \mechanical{x}}{\mechanical{L}}\right),\qquad n\ge1.
$$

The time factor is a multiple of $T_n(\signal{t})=e^{-\thermal{k}(n\pi/\mechanical{L})^2\signal{t}}$.

### Step 2: superposition

The equation and the boundary conditions are linear and homogeneous, so any sum of separated solutions is again a solution:

$$
\thermal{u}_n(\mechanical{x},\signal{t})=e^{-\thermal{k}(n\pi/\mechanical{L})^2\signal{t}}\sin\left(\frac{n\pi \mechanical{x}}{\mechanical{L}}\right),\qquad
\thermal{u}(\mechanical{x},\signal{t})=\sum_{n=1}^\infty A_n\thermal{u}_n(\mechanical{x},\signal{t}).
$$

Mode $n$ has $n-1$ interior zeros and decays with rate $\thermal{k}(n\pi/\mechanical{L})^2$. Wiggly modes decay fastest, so the profile becomes smoother with time.

### Step 3: matching the initial temperature

At $\signal{t}=0$ the exponential factors are one, so the initial data require

$$
\thermal{f}(\mechanical{x})=\sum_{n=1}^\infty A_n\sin\left(\frac{n\pi \mechanical{x}}{\mechanical{L}}\right).
$$

The sines are orthogonal on $[0,\mechanical{L}]$: $\int_0^{\mechanical{L}}\sin(n\pi\mechanical{x}/\mechanical{L})\sin(m\pi\mechanical{x}/\mechanical{L})\,d\mechanical{x}=0$ for $m\ne n$ and $\mechanical{L}/2$ for $m=n$. Multiply both sides by $\sin(m\pi\mechanical{x}/\mechanical{L})$ and integrate; only the term $n=m$ survives. In the numerical coordinates of the example, $L=4$ and $f(x)=\sin x$, so

$$
\begin{aligned}
A_n
&=\frac{2}{\mechanical{L}}\int_0^\mechanical{L} \thermal{f}(\mechanical{x})\sin\left(\frac{n\pi \mechanical{x}}{\mechanical{L}}\right)\,d\mechanical{x}\\
&=\frac24\int_0^4\sin x\sin\left(\frac{n\pi x}{4}\right)\,dx\\
&=\frac14\left[
\int_0^4\cos\left(\left(1-\frac{n\pi}{4}\right)x\right)\,dx
-\int_0^4\cos\left(\left(1+\frac{n\pi}{4}\right)x\right)\,dx
\right].
\end{aligned}
$$

The last line uses the product-to-sum identity $\sin a\sin b=\tfrac12[\cos(a-b)-\cos(a+b)]$. Since $1\pm n\pi/4\ne0$ for every integer $n$, both integrals are elementary. With $\sin(4\mp n\pi)=(-1)^n\sin 4$,

$$
A_n=\frac{(-1)^n\sin 4}{4}\left[\frac{1}{1-\frac{n\pi}{4}}-\frac{1}{1+\frac{n\pi}{4}}\right]
=\frac{(-1)^n\,2n\pi\sin 4}{16-n^2\pi^2}.
$$

The first values are $A_1\approx0.776$, $A_2\approx0.405$, $A_3\approx-0.196$, and $A_4\approx0.134$. They decrease only like $1/n$, because the odd extension of $\sin x$ has a jump at $x=4$. With $\thermal{k}=3$ and $\mechanical{L}=4$, the solution is

$$
u(x,t)=\sum_{n=1}^\infty \frac{(-1)^n\,2n\pi\sin 4}{16-n^2\pi^2}\,e^{-3(n\pi/4)^2t}\sin\left(\frac{n\pi x}{4}\right).
$$

For $t>0$ the factors $e^{-3(n\pi/4)^2t}$ make the series converge rapidly. For example, at $t=0.5$ the second mode already has the factor $e^{-3\pi^2/8}\approx0.025$ relative to $e^{-3\pi^2/32}\approx0.40$ for the first mode.

```graph
bounds: [-0.35, 1.3, 4.35, -1.15]
height: 420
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
  {type: functiongraph, def: [f:0.775665*sin(1*PI*x/4), 0, 4], att: {strokeColor: '#9bbcf0', strokeWidth: 2}},
  {type: functiongraph, def: [f:0.775665*sin(1*PI*x/4)+0.405064*sin(2*PI*x/4)-0.195882*sin(3*PI*x/4), 0, 4], att: {strokeColor: '#2a9d8f', strokeWidth: 2}},
  {type: functiongraph, def: [f:0.775665*sin(1*PI*x/4)+0.405064*sin(2*PI*x/4)-0.195882*sin(3*PI*x/4)+0.134029*sin(4*PI*x/4)-0.103041*sin(5*PI*x/4)+0.084086*sin(6*PI*x/4)-0.071183*sin(7*PI*x/4)+0.06179*sin(8*PI*x/4)-0.054626*sin(9*PI*x/4)+0.048973*sin(10*PI*x/4), 0, 4], att: {strokeColor: '#e76f51', strokeWidth: 2}},
  {type: functiongraph, def: [f:0.775665*sin(1*PI*x/4)+0.405064*sin(2*PI*x/4)-0.195882*sin(3*PI*x/4)+0.134029*sin(4*PI*x/4)-0.103041*sin(5*PI*x/4)+0.084086*sin(6*PI*x/4)-0.071183*sin(7*PI*x/4)+0.06179*sin(8*PI*x/4)-0.054626*sin(9*PI*x/4)+0.048973*sin(10*PI*x/4)-0.044394*sin(11*PI*x/4)+0.040607*sin(12*PI*x/4)-0.03742*sin(13*PI*x/4)+0.034701*sin(14*PI*x/4)-0.032353*sin(15*PI*x/4)+0.030304*sin(16*PI*x/4)-0.028501*sin(17*PI*x/4)+0.026901*sin(18*PI*x/4)-0.025472*sin(19*PI*x/4)+0.024188*sin(20*PI*x/4)-0.023027*sin(21*PI*x/4)+0.021973*sin(22*PI*x/4)-0.021012*sin(23*PI*x/4)+0.020131*sin(24*PI*x/4)-0.019322*sin(25*PI*x/4)+0.018575*sin(26*PI*x/4)-0.017884*sin(27*PI*x/4)+0.017243*sin(28*PI*x/4)-0.016646*sin(29*PI*x/4)+0.016089*sin(30*PI*x/4)-0.015568*sin(31*PI*x/4)+0.01508*sin(32*PI*x/4)-0.014622*sin(33*PI*x/4)+0.01419*sin(34*PI*x/4)-0.013784*sin(35*PI*x/4)+0.0134*sin(36*PI*x/4)-0.013037*sin(37*PI*x/4)+0.012693*sin(38*PI*x/4)-0.012367*sin(39*PI*x/4)+0.012057*sin(40*PI*x/4), 0, 4], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:sin(x), 0, 4], att: {strokeColor: '#222222', strokeWidth: 2, dash: 2}},
  {type: line, def: [[0.15, -0.38], [0.45, -0.38]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2, dash: 2, fixed: true}},
  {type: text, def: [0.52, -0.38, 'sin x (initial data)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.15, -0.53], [0.45, -0.53]], att: {straightFirst: false, straightLast: false, strokeColor: '#9bbcf0', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.52, -0.53, 'N = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.15, -0.68], [0.45, -0.68]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.52, -0.68, 'N = 3'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.15, -0.83], [0.45, -0.83]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.52, -0.83, 'N = 10'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.15, -0.98], [0.45, -0.98]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.52, -0.98, 'N = 40'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [3.55, -1.0, 'overshoot near x = 4'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [4.25, -0.08, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.06, 1.22, 'u(x, 0)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 15** Partial sums $\sum_{n=1}^{N}A_n\sin(n\pi x/4)$ for $N=1,3,10,40$ against the initial data $\sin x$ on $[0,4]$. In the interior the sums approach $\sin x$. At $x=4$ every partial sum is zero while $\sin 4\approx-0.757$, so the sums overshoot below $\sin 4$ near the end (Gibbs phenomenon).

## Laplace-transform examples from the same lectures

The source lectures also contain the following ordinary-differential-equation examples. They use the Laplace transform, not PDE methods. For the general method, see [[Solve equations with Laplace transforms]] and [[Invert Laplace transforms]].

### Changing the forcing at one point

Consider $y''+4y=f(t)$ with

$$
f(t)=\begin{cases}
1,&0<t<1,\\
-1,&t=1,\\
1,&t>1.
\end{cases}
$$

![[Kyle Kabasares - Intermediate Ordinary Differential Equations - Forcing with one exceptional value.png|**Fig. 16** The forcing is one except for the value $-1$ at $t=1$.]]

For $s>0$, a change at the single point $t=1$ does not affect the integral:

$$
\mathcal L\{f\}(s)=\int_0^1 e^{-st}\,dt+\int_1^\infty e^{-st}\,dt=\frac1s.
$$

Both the constant $1$ and the piecewise $f$ give $1/s$. Thus the inverse transform determines a piecewise continuous function only up to its values at isolated points.

The calculation takes $y(0)=y'(0)=0$. Then

$$
(s^2+4)Y(s)=\frac1s,\qquad
Y(s)=\frac1{s(s^2+4)}=\frac1{4s}-\frac{s}{4(s^2+4)}.
$$

The inverse is $y(t)=\frac14-\frac14\cos(2t)$. It satisfies the equation on each open interval on either side of $t=1$. The single exceptional value of the forcing has no effect on the solution.

### Uniqueness of the inverse Laplace transform

If $f$ and $g$ are continuous and their Laplace transforms exist and agree for all $s>a$, then $f(t)=g(t)$ for all $t>0$. This is the continuous-function case of uniqueness.

For $F(s)=\frac1{s-3}-\frac{16}{s^2+9}$, use linearity and rewrite $16/(s^2+9)$ as $(16/3)\cdot3/(s^2+9)$. This gives

$$
\mathcal L^{-1}\{F\}(t)=e^{3t}-\frac{16}{3}\sin(3t).
$$

### Example 1: a repeated root

Solve $y''-2y'+y=3e^t$ with $y(0)=y'(0)=1$. Set $Y(s)=\mathcal L\{y\}(s)$. The formulas used are

$$
\mathcal L\{y'\}=sY-y(0),\qquad
\mathcal L\{y''\}=s^2Y-sy(0)-y'(0),\qquad
\mathcal L\{e^{at}\}=\frac1{s-a}\quad(s>a).
$$

Apply the transform and insert the initial values:

$$
\begin{aligned}
(s^2Y-s-1)-2(sY-1)+Y&=\frac3{s-1},\\
(s^2-2s+1)Y&=\frac3{s-1}+s-1
=\frac{s^2-2s+4}{s-1}.
\end{aligned}
$$

Therefore

$$
Y(s)=\frac{s^2-2s+4}{(s^2-2s+1)(s-1)}=\frac{(s-1)^2+3}{(s-1)^3}=\frac1{s-1}+\frac{3}{(s-1)^3}.
$$

With $\mathcal L\{t^2e^t\}=2/(s-1)^3$, the inverse transform is

$$
y(t)=e^t\left(1+\tfrac32t^2\right).
$$

Check: $y(0)=1$, and $y'=e^t(1+3t+\tfrac32t^2)$ gives $y'(0)=1$.

### Practice problem 4. Laplace transform of $t\cos t$

Consider $y''-2y'+y=t\cos t$ with $y(0)=y'(0)=0$. The forcing transform can be computed by integration by parts or by differentiating the transform of $\cos t$. For real $s>0$, use $\frac{\partial}{\partial s}e^{-st}=-te^{-st}$:

$$
\begin{aligned}
\mathcal L\{t\cos t\}(s)
&=\int_0^\infty t\cos(t)e^{-st}\,dt\\
&=-\frac{d}{ds}\int_0^\infty\cos(t)e^{-st}\,dt
=-\frac{d}{ds}\left(\frac{s}{s^2+1}\right)
=\frac{s^2-1}{(s^2+1)^2}.
\end{aligned}
$$

The zero initial data give $(s^2-2s+1)Y(s)=(s^2-1)/(s^2+1)^2$. Factoring and canceling one $s-1$ gives

$$
Y(s)=\frac{s^2-1}{(s^2+1)^2(s^2-2s+1)}
=\frac{s+1}{(s^2+1)^2(s-1)}.
$$

Partial fractions give

$$
Y(s)=\frac{1}{2(s-1)}-\frac{s+1}{2(s^2+1)}-\frac{s}{(s^2+1)^2}.
$$

With $\mathcal L\{t\sin t\}=2s/(s^2+1)^2$, the solution is

$$
y(t)=\frac12e^t-\frac12\cos t-\frac12\sin t-\frac12t\sin t.
$$

Check: $y(0)=\tfrac12-\tfrac12=0$ and $y'(0)=\tfrac12-\tfrac12=0$.

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of a slice of the conducting rod. |
| $\mechanical{x}$ | $\unit{m}$ | Spatial coordinate | Distance along the wave and heat models. |
| $\signal{t}$ | $\unit{s}$ | Time | Independent variable in the wave and heat models. |
| $\thermal{k}$ | $\unit{m^2\,s^{-1}}$ | Thermal diffusivity | Coefficient of the second spatial derivative in the heat equation. |
| $\mechanical{u}$ | $\unit{m}$ | Wave displacement | Dependent variable in the one-dimensional mechanical wave model. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Wave speed | Coefficient whose square multiplies the second spatial derivative in the wave equation. |
| $\thermal{u}$ | $\unit{K}$ | Temperature field | Temperature in the solid as a function of position and time. |
| $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Transverse spatial coordinates | The two remaining coordinates alongside $\mechanical{x}$ in the three-dimensional heat equation. |
| $\mechanical{A}$ | $\unit{m^2}$ | Cross-sectional area | Area of either end face of a rod slice. |
| $\Delta\mechanical{x}$ | $\unit{m}$ | Slice length | Distance between the end faces used in the energy balance. |
| $\mechanical{\rho}$ | $\unit{kg\,m^{-3}}$ | Mass density | Mass per volume of rod material. |
| $\thermal{c}$ | $\unit{J\,kg^{-1}\,K^{-1}}$ | Specific heat capacity | Energy per unit mass per temperature increment. |
| $\thermal{Q}$ | $\unit{J}$ | Thermal energy | Energy of the slice relative to a chosen temperature reference. |
| $\thermal{K}$ | $\unit{W\,m^{-1}\,K^{-1}}$ | Thermal conductivity | Proportionality between temperature gradient and conductive heat flux. |
| $\mechanical{L}$ | $\unit{m}$ | Rod length | Distance between the endpoints used in the heat equation. |
| $\thermal{f}$ | $\unit{K}$ | Initial temperature profile | Temperature as a function of position at the initial time. |

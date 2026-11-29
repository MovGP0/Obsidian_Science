---
title: "Insulated, periodic, and forced heat problems"
---

> [!TLDR]
> Insulated (Neumann) and periodic (ring) conditions add a constant mode, which is the conserved mean temperature. For nonzero end temperatures or sources, subtract a steady or interpolating profile and solve the remaining homogeneous problem with modes.

## Review: fixed end temperatures

This note uses three ideas: insulated ends, a ring, and subtracting a profile. It starts from the Dirichlet result. In the positive case of Exercise 2.3.3, the left condition gives $X(0)=k_1=0$. The right condition is $k_2\sin(\sqrt{\lambda}L)=0$. For a nontrivial solution $\sqrt{\lambda}L=n\pi$, so $\lambda_n=(n\pi/L)^2$ and $X_n(x)=k_2\sin(n\pi x/L)$ for $n=1,2,\ldots$. Combining with the time factors and superposing gives

$$
\thermal{u}(x,t)=\sum_{n=1}^{\infty}B_n\sin(n\pi x/L)e^{-n^2\pi^2\thermal{k}t/L^2}.
$$

To impose $\thermal{u}(x,0)=6\sin(9\pi x/L)$, choose $B_9=6$ and $B_n=0$ for $n\ne9$. Then

$$
\thermal{u}(x,t)=6\sin(9\pi x/L)e^{-81\pi^2\thermal{k}t/L^2}.
$$

## Insulated ends: the Neumann problem

Use separation of variables to solve the heat equation with zero heat flux at both ends.

$$
\begin{aligned}
\partial_t\thermal{u}&=\thermal{k}\partial_x^2\thermal{u},
&&0<x<L,\quad t>0,\\
\partial_x\thermal{u}(0,t)&=\partial_x\thermal{u}(L,t)=0,
&&t>0,\\
\thermal{u}(x,0)&=\thermal{f}(x),
&&0\le x\le L.
\end{aligned}
$$

The two derivative conditions are homogeneous Neumann conditions. By Fourier's law, a zero temperature gradient means that no heat crosses the ends.

The ansatz $\thermal{u}(x,t)=X(x)T(t)$ gives $T'=-\lambda\thermal{k}T$ with solution $T(t)=Ce^{-\lambda\thermal{k}t}$. The spatial problem is

$$
X''=-\lambda X,\qquad X'(0)=X'(L)=0.
$$

### Positive eigenvalues

For $\lambda>0$, let $X(x)=c_1\cos(\sqrt{\lambda}x)+c_2\sin(\sqrt{\lambda}x)$. Its derivative is

$$
X'(x)=\sqrt{\lambda}\bigl(-c_1\sin(\sqrt{\lambda}x)
+c_2\cos(\sqrt{\lambda}x)\bigr).
$$

The condition $X'(0)=0$ gives $\sqrt{\lambda}c_2=0$ and hence $c_2=0$. For a nonzero eigenfunction the condition $X'(L)=0$ then gives $\sin(\sqrt{\lambda}L)=0$. Thus $\sqrt{\lambda}L=n\pi$ and

$$
\lambda_n=\left(\frac{n\pi}{L}\right)^2,\qquad
X_n(x)=c_1\cos\left(\frac{n\pi x}{L}\right),\qquad n=1,2,\ldots.
$$

The eigenvalues are the same as for fixed ends, but the eigenfunctions are cosines, which have zero slope at both ends. The product mode is $A\cos(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}$.

### Zero eigenvalue

For $\lambda=0$, $X(x)=c_3x+c_4$. The condition $X'(0)=0$ gives $c_3=0$. A constant $X=c_4$ also satisfies $X'(L)=0$ for any $c_4$. Since $T$ is constant for $\lambda=0$, the corresponding product solution is a constant $A_0$. Thus, unlike the Dirichlet problem, the zero eigenvalue has a nontrivial constant eigenfunction.

### Negative eigenvalues

For $\lambda=-s<0$, $X(x)=c_5\cosh(\sqrt{s}x)+c_6\sinh(\sqrt{s}x)$ and $X'(x)=\sqrt{s}\bigl(c_5\sinh(\sqrt{s}x)+c_6\cosh(\sqrt{s}x)\bigr)$. The condition $X'(0)=0$ gives $c_6=0$, and $X'(L)=\sqrt{s}c_5\sinh(\sqrt{s}L)=0$ gives $c_5=0$ because $\sinh(\sqrt{s}L)\ne0$. There are no negative eigenvalues. (The source refers this case to homework problem 2.4.4.)

### Superposition and coefficients

Superposition gives

$$
\begin{aligned}
\thermal{u}(x,t)
&=A_0+\sum_{n=1}^{\infty}A_n\cos(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}\\
&=\sum_{n=0}^{\infty}A_n\cos(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}.
\end{aligned}
\tag{1}
$$

The initial condition requires $\thermal{f}(x)=A_0+\sum_{n=1}^{\infty}A_n\cos(n\pi x/L)$. Use cosine orthogonality for nonnegative integers $m,n$.

$$
\int_0^L\cos(n\pi x/L)\cos(m\pi x/L)\,dx
=\begin{cases}
0 & n\ne m,\\
L/2 & n=m\ne0,\\
L & n=m=0.
\end{cases}
$$

Multiplying the initial series by $\cos(m\pi x/L)$ and integrating gives

$$
\begin{aligned}
\int_0^L\thermal{f}(x)\cos(m\pi x/L)\,dx
&=A_0\int_0^L\cos(m\pi x/L)\,dx\\
&\quad+\sum_{n=1}^\infty A_n
\int_0^L\cos(n\pi x/L)\cos(m\pi x/L)\,dx.
\end{aligned}
$$

For $m=0$, $\cos(m\pi x/L)=1$: the integrals of all nonconstant cosine modes vanish, and the constant term contributes $A_0L$. For $m\ge1$, the constant term vanishes, and orthogonality selects $A_mL/2$. The coefficients of the solution (1) are

$$
A_0=\frac1L\int_0^L\thermal{f}(x)\,dx,
\qquad
A_m=\frac2L\int_0^L\thermal{f}(x)\cos(m\pi x/L)\,dx,
\qquad m=1,2,\ldots.
$$

### The constant mode is the conserved mean temperature

The coefficient $A_0=\frac1L\int_0^L\thermal{f}\,dx$ is the average initial temperature. It never decays, while every other term in (1) does. Thus $\thermal{u}(x,t)\to A_0$ as $t\to\infty$.

This has a physical reason. The total heat in the rod is proportional to $\int_0^L\thermal{u}\,dx$, and

$$
\frac{d}{dt}\int_0^L\thermal{u}\,dx=\thermal{k}\int_0^L\partial_x^2\thermal{u}\,dx=\thermal{k}\bigl[\partial_x\thermal{u}(L,t)-\partial_x\thermal{u}(0,t)\bigr]=0.
$$

No heat leaves through the insulated ends, so the average temperature stays the same. The heat only spreads out until the temperature is uniform.

**Example.** For $\thermal{f}(x)=x$ on $[0,1]$ with $\thermal{k}=1$, $A_0=\tfrac12$ and $A_n=2((-1)^n-1)/(n\pi)^2$, so

$$
\thermal{u}(x,t)=\frac12-\sum_{n\ \mathrm{odd}}\frac{4}{n^2\pi^2}\cos(n\pi x)e^{-n^2\pi^2t}.
$$

The rod relaxes to the mean $\tfrac12$ (Fig. 12a).

## Heat flow on a ring: periodic conditions

### The ring problem

A thin wire of length $2L$ with insulated lateral surfaces is bent into a circle. The temperature $\thermal{u}(x,t)$ is constant across each cross section, and there is no thermal source.

![[Kyle Kabasares - Partial Differential Equations - Circular wire and identified endpoints.png|**Fig. 10** The coordinates $x=-L$ and $x=L$ identify the same point on the ring.]]

Assume perfect thermal contact where the ends meet, so $\thermal{u}(-L,t)=\thermal{u}(L,t)$. The heat flux must also be continuous at the joint.

$$
-\thermal{k}_0\partial_x\thermal{u}(-L,t)
=-\thermal{k}_0\partial_x\thermal{u}(L,t).
$$

For uniform conductivity, this gives $\partial_x\thermal{u}(-L,t)=\partial_x\thermal{u}(L,t)$. The ring problem is

$$
\begin{aligned}
\partial_t\thermal{u}&=\thermal{k}\partial_x^2\thermal{u},
&&-L<x<L,\quad t>0,\\
\thermal{u}(-L,t)&=\thermal{u}(L,t),&
\partial_x\thermal{u}(-L,t)&=\partial_x\thermal{u}(L,t),\\
\thermal{u}(x,0)&=\thermal{f}(x),
&&-L\le x\le L.
\end{aligned}
$$

The two matching conditions express periodicity of the value and the first derivative across the joint. (The handwriting calls them mixed.)

### Eigenvalues on the ring

As before, $\thermal{u}=X(x)T(t)$ gives $T(t)=Ce^{-\lambda\thermal{k}t}$ and

$$
X''=-\lambda X,\qquad X(-L)=X(L),\qquad X'(-L)=X'(L).
$$

**Case $\lambda>0$.** Set $q=\sqrt{\lambda}$ and $X(x)=c_1\cos(qx)+c_2\sin(qx)$. Since cosine is even and sine is odd, $X(-L)=X(L)$ gives

$$
c_1\cos(qL)-c_2\sin(qL)=c_1\cos(qL)+c_2\sin(qL),
\qquad 2c_2\sin(qL)=0.
$$

For the derivative condition, compute $X'(x)=q[-c_1\sin(qx)+c_2\cos(qx)]$ and set $X'(-L)$ equal to $X'(L)$:

$$
c_1\sin(qL)+c_2\cos(qL)=-c_1\sin(qL)+c_2\cos(qL),
\qquad 2c_1\sin(qL)=0.
$$

Together, these force $c_1=c_2=0$ unless $\sin(qL)=0$. The positive eigenvalues are $\lambda_n=(n\pi/L)^2$, $n=1,2,\ldots$. Each has **two** independent eigenfunctions, $\cos(n\pi x/L)$ and $\sin(n\pi x/L)$: on a ring, a temperature wave can sit at any angle, so both phases are allowed. Multiplying these by the time factor gives the two modes

$$
a\cos(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t},
\qquad
b\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}.
$$

**Case $\lambda=0$.** $X=c_3x+c_4$, and $X(-L)=X(L)$ forces $c_3=0$. The periodic eigenfunction is the constant $X=c_4$, and the separated solution is a constant $\thermal{u}(x,t)=a_0$.

**Case $\lambda<0$.** Set $s=-\lambda>0$ and write

$$
X(x)=c_5\cosh(\sqrt{s}x)+c_6\sinh(\sqrt{s}x).
$$

Recall that $\cosh z=(e^z+e^{-z})/2$ is even and $\sinh z=(e^z-e^{-z})/2$ is odd. Their derivatives are $\sinh z$ and $\cosh z$, respectively. The condition $X(-L)=X(L)$ gives $2c_6\sinh(\sqrt{s}L)=0$. The derivative condition gives $2c_5\sinh(\sqrt{s}L)=0$ after canceling a nonzero common factor. Since $\sinh(\sqrt{s}L)\ne0$, both coefficients vanish.

The page also shows how to translate the coordinate interval from $0\le x\le2\pi$ to $-\pi\le y\le\pi$. With $y=x-\pi$, the chain rule gives $dX/dx=(dX/dy)(dy/dx)=dX/dy$, and the equation keeps the form $d^2X/dy^2=-\lambda X$. Thus the choice of origin on the ring does not matter.

![[Kyle Kabasares - Partial Differential Equations - Shift of a periodic coordinate interval.png|**Fig. 11** Two intervals of length $2\pi$ use different coordinate origins.]]

### Superposition on the ring

The constant and the positive modes combine to give

$$
\thermal{u}(x,t)=a_0+\sum_{n=1}^\infty
\left[a_n\cos(n\pi x/L)+b_n\sin(n\pi x/L)\right]
e^{-\thermal{k}(n\pi/L)^2t}.
$$

At $t=0$ all exponential factors are one, so the initial profile must be the Fourier series

$$
\thermal{f}(x)=a_0+\sum_{n=1}^{\infty}a_n\cos(n\pi x/L)
+\sum_{n=1}^{\infty}b_n\sin(n\pi x/L).
$$

The orthogonality relations on $[-L,L]$ are, for nonnegative indices,

$$
\int_{-L}^L\cos(n\pi x/L)\cos(m\pi x/L)\,dx
=\begin{cases}
0 & n\ne m,\\
L & n=m\ne0,\\
2L & n=m=0,
\end{cases}
$$

and for positive indices $\int_{-L}^L\sin(n\pi x/L)\sin(m\pi x/L)\,dx$ is zero if $n\ne m$ and $L$ if $n=m$. Sine and cosine are mutually orthogonal because their product is odd:

$$
\int_{-L}^L\sin(n\pi x/L)\cos(m\pi x/L)\,dx=0.
$$

Multiply the initial series by $\sin(m\pi x/L)$ and integrate: the cosine terms, including the constant, vanish, and only the sine term with $n=m$ survives, giving $Lb_m$. Multiplication by $\cos(m\pi x/L)$ likewise gives $La_m$ for $m\ge1$ and $2La_0$ for $m=0$. The coefficients are

$$
\begin{aligned}
a_0&=\frac1{2L}\int_{-L}^L\thermal{f}(x)\,dx,\\
a_m&=\frac1L\int_{-L}^L\thermal{f}(x)\cos(m\pi x/L)\,dx,
&&m=1,2,\ldots,\\
b_m&=\frac1L\int_{-L}^L\thermal{f}(x)\sin(m\pi x/L)\,dx,
&&m=1,2,\ldots.
\end{aligned}
$$

As for the insulated rod, $a_0$ is the mean initial temperature, and no heat leaves the ring, so $\thermal{u}\to a_0$ as $t\to\infty$.

### Example: $f(x)=x$ on the ring

Take $\thermal{f}(x)=x$ on $[-L,L]$. The function is odd, so $a_0=0$ and $a_m=0$ for all $m\ge1$. For the sine coefficient, integrate by parts with $u=x$, $du=dx$, $dv=\sin(n\pi x/L)\,dx$, and $v=-(L/(n\pi))\cos(n\pi x/L)$. (The margin gives the mnemonic LIATE for choosing the factor to differentiate.)

$$
\begin{aligned}
b_n
&=\frac1L\int_{-L}^L x\sin(n\pi x/L)\,dx\\
&=-\frac1{n\pi}\left[x\cos(n\pi x/L)\right]_{-L}^L
+\frac{L}{(n\pi)^2}\left[\sin(n\pi x/L)\right]_{-L}^L\\
&=-\frac{2L}{n\pi}(-1)^n=\frac{2L}{n\pi}(-1)^{n+1}.
\end{aligned}
$$

The boundary terms do not cancel: the cosine values at the two ends agree, but the factor $x$ changes sign, so those terms add. The sine terms vanish at both endpoints. Thus

$$
\thermal{u}(x,t)=\sum_{n=1}^\infty\frac{2L(-1)^{n+1}}{n\pi}\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t},
$$

which decays to the mean value $0$.

### Periodic conditions on $[0,L]$

The notes also prescribe $\thermal{u}(0,t)=\thermal{u}(L,t)$ and $\partial_x\thermal{u}(0,t)=\partial_x\thermal{u}(L,t)$ on $[0,L]$, a ring of circumference $L$. With $\thermal{u}=XT$, the heat equation gives $T'/(\thermal{k}T)=X''/X=-\lambda$. For $\lambda=0$, the spatial solution is $X=c_1x+c_2$. Matching its values at $0$ and $L$ forces $c_1=0$, leaving $X=c_2$. For $\lambda>0$, $X=c_1\cos(\sqrt{\lambda}x)+c_2\sin(\sqrt{\lambda}x)$ and $X'=\sqrt{\lambda}[-c_1\sin(\sqrt{\lambda}x)+c_2\cos(\sqrt{\lambda}x)]$.

Matching values and derivatives at $0$ and $L$ requires a period of $L$, not $2L$. The positive frequencies are therefore $2\pi n/L$. (The Fourier sum at the bottom of the page uses $\cos(n\pi x/L)$ and $\sin(n\pi x/L)$, which are the modes for $[-L,L]$.) The solution is

$$
\thermal{u}(x,t)=A_0+\sum_{n=1}^\infty
\left[A_n\cos(2\pi nx/L)+B_n\sin(2\pi nx/L)\right]
e^{-\thermal{k}(2\pi n/L)^2t},
$$

with $A_0=\frac1L\int_0^L\thermal{f}\,dx$, $A_n=\frac2L\int_0^L\thermal{f}(x)\cos(2\pi nx/L)\,dx$, and $B_n=\frac2L\int_0^L\thermal{f}(x)\sin(2\pi nx/L)\,dx$. This is the ring result with $2L$ replaced by $L$.

## Nonhomogeneous problems: subtract a profile

Separation needs homogeneous boundary conditions. When the ends are held at nonzero temperatures, or a source heats the rod, first subtract a known profile that takes care of these data. The remainder then satisfies a problem that the modes can solve.

### Case 1. Constant end temperatures

First consider the homogeneous heat equation with nonhomogeneous boundary conditions.

$$
\begin{aligned}
\partial_t\thermal{u}&=\thermal{k}\partial_x^2\thermal{u},
&&0<x<L,\quad t>0,\\
\thermal{u}(0,t)&=\thermal{A},&
\thermal{u}(L,t)&=\thermal{B},\qquad t>0,\\
\thermal{u}(x,0)&=\thermal{f}(x).
\end{aligned}
$$

Find a time-independent equilibrium $\thermal{u}_E$. Its second derivative is zero, so $\thermal{u}_E(x)=c_1+c_2x$. From $\thermal{u}_E(0)=\thermal{A}$ and $\thermal{u}_E(L)=\thermal{B}$, obtain $c_1=\thermal{A}$ and $c_2=(\thermal{B}-\thermal{A})/L$. Hence

$$
\thermal{u}_E(x)=\thermal{A}+\frac{\thermal{B}-\thermal{A}}{L}x.
$$

![[Kyle Kabasares - Partial Differential Equations - Equilibrium line between fixed temperatures.png|**Fig. 12** The equilibrium profile joins the boundary values $A$ at $0$ and $B$ at $L$.]]

Define $\thermal{v}(x,t)=\thermal{u}(x,t)-\thermal{u}_E(x)$. The boundary differences are $\thermal{v}(0,t)=\thermal{A}-\thermal{A}=0$ and $\thermal{v}(L,t)=\thermal{B}-\thermal{B}=0$. The equilibrium $\thermal{u}_E(x)$ is independent of time and has zero second spatial derivative. Thus $\partial_t\thermal{v}=\partial_t\thermal{u}$ and $\partial_x^2\thermal{v}=\partial_x^2\thermal{u}$, so $\thermal{v}$ satisfies the same heat equation.

The reduced problem is $\partial_t\thermal{v}=\thermal{k}\partial_x^2\thermal{v}$ with $\thermal{v}(0,t)=\thermal{v}(L,t)=0$ and initial data $g(x)=\thermal{f}(x)-\thermal{u}_E(x)$. The sine-series solution is

$$
\thermal{v}(x,t)=\sum_{n=1}^{\infty}a_n\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t},
\qquad
a_n=\frac2L\int_0^L g(x)\sin(n\pi x/L)\,dx.
$$

Adding the equilibrium back gives

$$
\thermal{u}(x,t)=\thermal{A}+\frac{\thermal{B}-\thermal{A}}Lx
+\sum_{n=1}^\infty a_n\sin(n\pi x/L)e^{-\thermal{k}(n\pi/L)^2t}.
$$

**Example.** Take $L=1$, $\thermal{k}=1$, $\thermal{A}=0$, $\thermal{B}=1$, and an initially cold rod, $\thermal{f}=0$. Then $\thermal{u}_E=x$, $g=-x$, and $a_n=2(-1)^n/(n\pi)$, so

$$
\thermal{u}(x,t)=x+\sum_{n=1}^\infty\frac{2(-1)^n}{n\pi}\sin(n\pi x)e^{-n^2\pi^2t}.
$$

### Two kinds of long-time behavior

The insulated rod and the rod with fixed end temperatures relax in different ways:

- With insulated ends, heat cannot leave. The area under the profile (the total heat) stays the same, and the profile flattens to the mean (Fig. 12a).
- With fixed end temperatures, heat flows through the ends. The total heat changes, and the profile approaches the line $\thermal{u}_E$ that the boundary values set (Fig. 12b). In the example, the heat content $\int_0^1\thermal{u}\,dx$ grows from $0$ to $\tfrac12$.

```graph
bounds: [-0.07, 1.12, 1.07, -0.09]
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
  {type: functiongraph, def: [f:x, 0, 1], att: {strokeColor: '#222222', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:0.5-0.367195*cos(1*PI*x)-0.018525*cos(3*PI*x)-0.001375*cos(5*PI*x)-0.000066*cos(7*PI*x)-0.000002*cos(9*PI*x), 0, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0.5-0.247426*cos(1*PI*x)-0.00053*cos(3*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0.5-0.056299*cos(1*PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:0.5, 0, 1], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 1}},
  {type: line, def: [[0.03, 1.04], [0.09, 1.04]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2, dash: 2, fixed: true}},
  {type: text, def: [0.1, 1.04, 't = 0: f(x) = x'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.96], [0.09, 0.96]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.96, 't = 0.01'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.88], [0.09, 0.88]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.88, 't = 0.05'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.8], [0.09, 0.8]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.8, 't = 0.2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.98, 0.45, 'mean 1/2'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top', strokeColor: '#666666'}},
  {type: text, def: [1.05, -0.03, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.01, 1.11, 'u'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 12a** Insulated rod with $\thermal{f}(x)=x$, $L=1$, $\thermal{k}=1$: the solution $\thermal{u}=\tfrac12-\sum_{n\ \mathrm{odd}}\frac{4}{n^2\pi^2}\cos(n\pi x)e^{-n^2\pi^2t}$ (20 terms) at $t=0.01$, $0.05$, $0.2$. The profiles have zero slope at both ends, rotate about the middle, and flatten to the mean $\tfrac12$. The area under every profile is $\tfrac12$.

```graph
bounds: [-0.07, 1.12, 1.07, -0.09]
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
  {type: functiongraph, def: [f:x, 0, 1], att: {strokeColor: '#222222', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:x-0.576789*sin(1*PI*x)+0.214485*sin(2*PI*x)-0.087295*sin(3*PI*x)+0.03281*sin(4*PI*x)-0.010798*sin(5*PI*x)+0.003038*sin(6*PI*x)-0.000722*sin(7*PI*x)+0.000144*sin(8*PI*x)-0.000024*sin(9*PI*x)+0.000003*sin(10*PI*x), 0, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x-0.388655*sin(1*PI*x)+0.044217*sin(2*PI*x)-0.0025*sin(3*PI*x)+0.000059*sin(4*PI*x)-0.000001*sin(5*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x-0.088434*sin(1*PI*x)+0.000119*sin(2*PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[0.03, 1.04], [0.09, 1.04]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2, dash: 2, fixed: true}},
  {type: text, def: [0.1, 1.04, 'equilibrium u_E = x'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.96], [0.09, 0.96]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.96, 't = 0.01'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.88], [0.09, 0.88]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.88, 't = 0.05'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.03, 0.8], [0.09, 0.8]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.1, 0.8, 't = 0.2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.03, 0.7, 'initial rod: u = 0'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.05, -0.03, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.01, 1.11, 'u'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 12b** Rod with ends held at $\thermal{u}(0,t)=0$ and $\thermal{u}(1,t)=1$, initially at $\thermal{u}=0$, with $\thermal{k}=1$: the solution $x+\sum\frac{2(-1)^n}{n\pi}\sin(n\pi x)e^{-n^2\pi^2t}$ (40 terms) at $t=0.01$, $0.05$, $0.2$. Heat enters through the hot end, and the profile approaches the equilibrium line $\thermal{u}_E=x$. The heat content $\int_0^1\thermal{u}\,dx$ is $0.11$, $0.25$, and $0.44$ at these times.

```manim
const { Axes, Text, DashedLine, FadeIn, FadeOut, Create, ValueTracker, linear } = manim;

// Insulated rod: u = 1/2 - sum_{n odd} 4/(n pi)^2 cos(n pi x) e^{-n^2 pi^2 t}.
// Fixed ends u(0) = 0, u(1) = 1, initial u = 0: u = x + sum_n 2(-1)^n/(n pi) sin(n pi x) e^{-n^2 pi^2 t}.
const axes = new Axes({
  xRange: [0, 1, 0.25], yRange: [0, 1, 0.25], xLength: 8, yLength: 4.8,
  axisConfig: { includeNumbers: true, decimalPlaces: 2 },
}).shift([0, -0.5, 0]);
const neu = (x, t) => {
  let s = 0.5;
  for (let n = 1; n <= 61; n += 2) s -= 4 / (n * n * Math.PI * Math.PI) * Math.cos(n * Math.PI * x) * Math.exp(-n * n * Math.PI * Math.PI * t);
  return s;
};
const dir = (x, t) => {
  let s = x;
  for (let n = 1; n <= 150; n++) s += 2 * (n % 2 === 0 ? 1 : -1) / (n * Math.PI) * Math.sin(n * Math.PI * x) * Math.exp(-n * n * Math.PI * Math.PI * t);
  return s;
};
const heat = (fn, t) => { let s = 0; const N = 200; for (let i = 0; i < N; i++) s += fn((i + 0.5) / N, t) / N; return s; };
const tOf = (s) => 0.25 * s * s;

const title = new Text({ text: 'insulated ends: no heat leaves', fontSize: 28 }).moveTo([0, 3.4, 0]);
const meanLine = new DashedLine({ start: axes.c2p(0, 0.5), end: axes.c2p(1, 0.5), color: '#999999' });
scene.add(axes);
await scene.play(new FadeIn(title), new Create(meanLine));

const tr = new ValueTracker(0);
let fn = neu, color = '#58c4dd';
const draw = (t) => {
  const g = axes.plot((x) => fn(x, t), { xRange: [0, 1], numSamples: 300, color: color, strokeWidth: 4 });
  const a = axes.getArea(g, [0, 1], { color: color, opacity: 0.3 });
  const lab = new Text({ text: 't = ' + t.toFixed(3) + '    heat = area = ' + heat(fn, t).toFixed(3), fontSize: 24 }).moveTo([0, 2.8, 0]);
  return [a, g, lab];
};
let parts = draw(0.0001);
scene.add(...parts);
await scene.wait(1);
const redraw = () => { scene.remove(...parts); parts = draw(Math.max(tOf(tr.getValue()), 0.0001)); scene.add(...parts); };
meanLine.addUpdater(redraw);
await scene.play(tr.animateTo(1, { duration: 7, rateFunc: linear }));
meanLine.clearUpdaters();
redraw();
await scene.wait(1.5);

// Second part: fixed end temperatures, the heat content grows to 1/2.
const title2 = new Text({ text: 'fixed ends u(0) = 0, u(1) = 1: heat enters', fontSize: 28 }).moveTo([0, 3.4, 0]);
const eqLine = new DashedLine({ start: axes.c2p(0, 0), end: axes.c2p(1, 1), color: '#f59e0b' });
scene.remove(...parts);
fn = dir; color = '#fc6255';
tr.setValue(0);
parts = draw(0.0001);
scene.add(...parts);
await scene.play(new FadeOut(title), new FadeOut(meanLine), new FadeIn(title2), new Create(eqLine));
eqLine.addUpdater(redraw);
await scene.play(tr.animateTo(1, { duration: 7, rateFunc: linear }));
eqLine.clearUpdaters();
redraw();
await scene.wait(1.5);
```

**Fig. 12c** First, the insulated rod with $\thermal{f}(x)=x$ flattens to its mean $\tfrac12$ (dashed), and the shaded area, which is proportional to the total heat, stays $0.500$. Then a cold rod with ends held at $0$ and $1$ relaxes to the equilibrium line $\thermal{u}_E=x$ (dashed), and its heat content grows from $0$ to $\tfrac12$ because heat enters through the hot end.

### Case 2. Nonhomogeneous equation and boundary conditions

The second problem adds a time-independent source $\thermal{q}(x)$. It is the heat source per unit volume divided by the volumetric heat capacity, so it has the unit of a temperature rate. (The page writes it as $Q(x)$; earlier notes write $Q'$, which is not a derivative.)

$$
\begin{aligned}
\partial_t\thermal{u}&=\thermal{k}\partial_x^2\thermal{u}+\thermal{q}(x),
&&0<x<L,\quad t>0,\\
\thermal{u}(0,t)&=\thermal{A},&
\thermal{u}(L,t)&=\thermal{B},\qquad t>0,\\
\thermal{u}(x,0)&=\thermal{f}(x),
&&0\le x\le L.
\end{aligned}
$$

For the time-independent source, the equilibrium $\thermal{u}_E$ satisfies $\thermal{k}\thermal{u}_E''+\thermal{q}(x)=0$ with the prescribed endpoint temperatures. Define $\thermal{v}=\thermal{u}-\thermal{u}_E$. Then $\partial_t\thermal{v}=\partial_t\thermal{u}$ and $\partial_x^2\thermal{v}=\partial_x^2\thermal{u}-\thermal{u}_E''$. Substituting into the forced equation gives

$$
\begin{aligned}
\partial_t\thermal{v}
&=\thermal{k}(\partial_x^2\thermal{v}+\thermal{u}_E'')+\thermal{q}(x)\\
&=\thermal{k}\partial_x^2\thermal{v}.
\end{aligned}
$$

The last step uses the equilibrium equation. The boundary values of $\thermal{v}$ are zero, so $\thermal{v}$ again has a decaying sine series, and $\thermal{u}\to\thermal{u}_E$.

### Case 3. Time-dependent source and boundary values

$$
\begin{aligned}
\partial_t\thermal{u}&=\thermal{k}\partial_x^2\thermal{u}+\thermal{q}(x,t),
&&0<x<L,\quad t>0,\\
\thermal{u}(0,t)&=\thermal{A}(t),&
\thermal{u}(L,t)&=\thermal{B}(t),\qquad t>0,\\
\thermal{u}(x,0)&=\thermal{f}(x),
&&0\le x\le L.
\end{aligned}
$$

Now no equilibrium exists in general, because the data change with time. It is still enough to remove the boundary values. Set $\thermal{v}(x,t)=\thermal{u}(x,t)-\thermal{r}(x,t)$ and choose $\thermal{r}$ so that $\thermal{v}$ vanishes at both ends. This requires $\thermal{r}(0,t)=\thermal{A}(t)$ and $\thermal{r}(L,t)=\thermal{B}(t)$. A linear interpolation in $x$ is

$$
\thermal{r}(x,t)=\thermal{A}(t)+\frac{\thermal{B}(t)-\thermal{A}(t)}Lx.
$$

At the endpoints, $\thermal{v}(0,t)=\thermal{A}(t)-\thermal{A}(t)=0$ and $\thermal{v}(L,t)=\thermal{B}(t)-\thermal{B}(t)=0$. The initial difference is

$$
g(x)=\thermal{v}(x,0)=\thermal{f}(x)-
\left[\thermal{A}(0)+\frac{\thermal{B}(0)-\thermal{A}(0)}Lx\right].
$$

Since $\thermal{r}$ is linear in $x$, $\partial_x^2\thermal{u}=\partial_x^2\thermal{v}$. Also $\partial_t\thermal{u}=\partial_t\thermal{v}+\partial_t\thermal{r}$. Substitution gives

$$
\begin{aligned}
\partial_t\thermal{v}&=\thermal{k}\partial_x^2\thermal{v}
+\underbrace{\thermal{q}(x,t)-\partial_t\thermal{r}(x,t)}_{\thermal{\bar q}(x,t)},\\
\thermal{v}(0,t)&=\thermal{v}(L,t)=0,\\
\thermal{v}(x,0)&=g(x).
\end{aligned}
$$

The price of removing time-dependent boundary values is a new source term $-\partial_t\thermal{r}$. Solve this forced equation with homogeneous boundary conditions by the eigenfunction expansion below, then recover $\thermal{u}=\thermal{v}+\thermal{r}$. (A minus sign in the final handwritten margin contradicts this recovery formula. The notes point to Section 8.3 for other methods for this type of problem.)

## Eigenfunction expansion for a forced problem

Consider the heat equation with a source $\thermal{q}(x,t)$ and zero endpoint temperatures, for example the problem for $\thermal{v}$ in Case 3.

$$
\frac{\partial\thermal{u}}{\partial t}
=\thermal{k}\frac{\partial^2\thermal{u}}{\partial x^2}+\thermal{q}(x,t),
\qquad
\thermal{u}(0,t)=\thermal{u}(L,t)=0.
$$

A product $X(x)T(t)$ cannot satisfy this equation, because the source mixes $x$ and $t$. Instead, assume a sine series with time-dependent coefficients:

$$
\thermal{u}(x,t)=\sum_{n=1}^{\infty}b_n(t)\sin\left(\frac{n\pi x}{L}\right).
$$

What ODE does $b_n(t)$ satisfy? Differentiate term by term.

$$
\begin{aligned}
\frac{\partial\thermal{u}}{\partial t}
&=\sum_{n=1}^{\infty}b_n'(t)\sin\left(\frac{n\pi x}{L}\right),\\
\frac{\partial^2\thermal{u}}{\partial x^2}
&=-\sum_{n=1}^{\infty}\left(\frac{n\pi}{L}\right)^2
 b_n(t)\sin\left(\frac{n\pi x}{L}\right).
\end{aligned}
$$

The equation then gives

$$
\sum_{n=1}^{\infty}\left[b_n'(t)+\thermal{k}\left(\frac{n\pi}{L}\right)^2b_n(t)\right]
\sin\left(\frac{n\pi x}{L}\right)=\thermal{q}(x,t).
$$

One option is to expand $\thermal{q}$ in a sine series and compare coefficients. Another is to multiply both sides by $\sin(m\pi x/L)$ and integrate in $x$. The orthogonality relation on $[0,L]$ is

$$
\int_0^L\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi x}{L}\right)\,dx
=\begin{cases}
0,&n\ne m,\\
L/2,&n=m.
\end{cases}
$$

(The lower limit appears as $-L$ in the handwriting. The value $L/2$ and the domain of the problem give the lower limit $0$.)

Orthogonality leaves the term with $n=m$. The page does this projection with the odd extension $\thermal{q}_{\mathrm{odd}}$ of the source to $[-L,L]$. Since the integral of the squared sine on that interval is $L$, the modal equation is

$$
\begin{aligned}
\left[b_n'(t)+\thermal{k}\left(\frac{n\pi}{L}\right)^2b_n(t)\right]
\int_{-L}^L\sin^2\left(\frac{n\pi x}{L}\right)\,dx
&=\int_{-L}^L\thermal{q}_{\mathrm{odd}}(x,t)\sin\left(\frac{n\pi x}{L}\right)\,dx,\\
b_n'(t)+\thermal{k}\left(\frac{n\pi}{L}\right)^2b_n(t)
&=\frac{1}{L}\int_{-L}^L\thermal{q}_{\mathrm{odd}}(x,t)\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac{2}{L}\int_0^L\thermal{q}(x,t)\sin\left(\frac{n\pi x}{L}\right)\,dx\equiv q_n(t).
\end{aligned}
$$

(The odd extension is inferred from the full interval and the normalization in the handwritten calculation. Both forms give the same $q_n$.)

Each mode is now a first-order linear ODE, a decaying mode driven by its share $q_n(t)$ of the source. With an integrating factor, its solution is

$$
b_n(t)=b_n(0)e^{-\thermal{k}(n\pi/L)^2t}+\int_0^t e^{-\thermal{k}(n\pi/L)^2(t-s)}q_n(s)\,ds,
$$

where $b_n(0)$ are the sine coefficients of the initial data. For $\thermal{q}=0$ this gives back the decaying modes of the homogeneous problem.

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{u}$ | $\unit{K}$ | Temperature | Temperature in the rod or ring as a function of position and time. |
| $\thermal{k}_0$ | $\unit{W/(m\,K)}$ | Thermal conductivity | Material coefficient in Fourier's law. |
| $\thermal{k}$ | $\unit{m^2/s}$ | Thermal diffusivity | Ratio of conductivity to volumetric heat capacity. |
| $\thermal{q}$ | $\unit{K/s}$ | Temperature source | Volumetric heat source divided by volumetric heat capacity. |
| $\thermal{q}_{\mathrm{odd}}$ | $\unit{K/s}$ | Extended temperature source | Odd extension of the source to $[-L,L]$ used for the projection. |
| $\thermal{f}(x)$ | $\unit{K}$ | Initial temperature | Prescribed temperature distribution at $t=0$. |
| $\thermal{u}_E$ | $\unit{K}$ | Equilibrium temperature | Time-independent temperature profile with the prescribed boundary values. |
| $\thermal{v}$ | $\unit{K}$ | Temperature difference | Temperature relative to the equilibrium or interpolating profile. |
| $\thermal{r}$ | $\unit{K}$ | Boundary interpolation | Temperature profile that interpolates between the time-dependent endpoint values. |
| $\thermal{\bar q}$ | $\unit{K/s}$ | Effective temperature source | Temperature source minus the time derivative of the boundary interpolation. |
| $\thermal{A}$, $\thermal{B}$ | $\unit{K}$ | Endpoint temperatures | Prescribed temperatures at $x=0$ and $x=L$, constant or time dependent. |
| $g(x)$ | $\unit{K}$ | Reduced initial temperature | Initial data of the problem for $\thermal{v}$. |
| $L$ | $\unit{m}$ | Rod length or half ring length | Length of the rod on $[0,L]$, and half the length $2L$ of the circular wire on $[-L,L]$. |

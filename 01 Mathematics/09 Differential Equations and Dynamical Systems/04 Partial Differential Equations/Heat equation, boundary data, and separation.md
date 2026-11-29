---
title: "Heat equation, boundary data, and separation"
---

> [!TLDR]
> Derive one-dimensional heat conduction from an energy balance and Fourier's law, state the boundary and initial data, find steady temperature profiles, and separate the fixed-temperature rod into decaying sine modes.

## Introduction to partial differential equations

### Two motivating examples

PDEs describe fields that depend on position, and often on time. Two examples with boundary conditions on a domain $\Omega\subset\mathbb R^d$ are the following.

The first is a divergence-form equation:

$$
-\nabla\cdot(a\nabla\mechanical{u})=f.
$$

Here $f$ is a given source function, $a$ is a material coefficient such as a permeability or permittivity, and $\mechanical{u}$ is the unknown, for example a pressure.

The second is a wave equation for scattering, with a wave speed $s(x)$ that can change with position:

$$
u_{tt}-\frac{1}{s(x)^2}\Delta u=0.
$$

### Definition and classification

A partial differential equation involves an unknown function of several independent variables and its partial derivatives. For example,

$$
\frac{\partial u}{\partial t}(x,t)+a\frac{\partial u}{\partial x}(x,t)=f(x,t),
$$

where $u$ depends on the spatial variable $x$ and time $t$, and $a$ is a known coefficient.

Differential equations are classified by three properties:

- **Number of independent variables.** One gives an ordinary differential equation. Two or more give a partial differential equation.
- **Order.** The highest derivative determines the order. The examples below are first, second, and third order, respectively.
- **Linearity.** A linear equation has $u$ and its derivatives only to the first power, with coefficients that can depend on the independent variables.

$$
u_x+u_t=0,\qquad
u_{xx}+u_t=0,\qquad
\mu u_{xx}+4u_{xxt}+u=0.
$$

The mixed derivative $u_{xxt}$ denotes $\partial^3u/(\partial t\,\partial x^2)$.

### Three standard examples

$$
\begin{aligned}
u_{xx}+u_{yy}&=f &&\text{(Poisson equation)},\\
u_t-ku_{xx}&=f &&\text{(heat equation)},\\
u_{tt}-ku_{xx}&=f &&\text{(wave equation)}.
\end{aligned}
$$

## Linear operators and the three types

Write $u_{xx}-u_t=Q(x)$ as $L(u)=Q(x)$, where $L=\partial^2/\partial x^2-\partial/\partial t$ is a differential operator. In this notation $u_{xx}=\partial^2u/\partial x^2$ and $u_t=\partial u/\partial t$. The operator is linear, so

$$
L(\alpha_1u_1+\alpha_2u_2)=\alpha_1L(u_1)+\alpha_2L(u_2).
$$

A general linear second-order PDE in two independent variables has the form

$$
a u_{tt}+b u_{tx}+c u_{xx}+d u_t+e u_x+f u=g.
$$

The functions $a,b,c,d,e,f$ are the coefficients and $g$ is the source term. The independent variables are position $x$ and time $t$. The mixed derivative can be written $u_{tx}=\partial_t(\partial_x u)$. A term in divergence form, such as $\partial_x(c(x)\partial_x u)$, can also occur.

The discriminant $b^2-4ac$ of the second-order part determines the type.

| Discriminant | Type |
| --- | --- |
| $b^2-4ac<0$ | Elliptic |
| $b^2-4ac=0$ | Parabolic |
| $b^2-4ac>0$ | Hyperbolic |

To see where the discriminant comes from, compare the coefficients of the second derivatives with those in a conic equation. For $a\ne0$, complete the square.

$$
\begin{aligned}
ax^2+bxy+cy^2+dx+ey+f
&=a\left(x^2+\frac ba xy+\frac ca y^2\right)+dx+ey+f\\
&=a\left(x+\frac{by}{2a}\right)^2
+\left(c-\frac{b^2}{4a}\right)y^2+dx+ey+f
=g.
\end{aligned}
$$

The two squared terms have the same sign when $4ac-b^2>0$ and opposite signs when $4ac-b^2<0$. For nondegenerate real conics, $4ac-b^2>0$ gives an ellipse, $4ac-b^2<0$ gives a hyperbola, and $4ac-b^2=0$ gives a parabola. This parallels the elliptic, hyperbolic, and parabolic PDE types. If $a=0$, the discriminant is $b^2$, which vanishes only if $b=0$.

### Classification examples

1. **Heat equation.** For $u_t-u_{xx}=0$, the coefficients in the preceding $(t,x)$ ordering are $d=1$, $c=-1$, and $a=b=0$. The discriminant vanishes, so the equation is parabolic.
2. **Wave equation.** For $u_{tt}-u_{xx}=0$, $a=1$, $b=0$, and $c=-1$. Thus $b^2-4ac=4>0$, so the equation is hyperbolic.
3. **Mixed derivative example.** For $u_{xx}+4u_{xy}+3u_{yy}+3u_x-u_y+2u=0$, the coefficients in $(x,y)$ order are $a=1$, $b=4$, $c=3$, $d=3$, $e=-1$, $f=2$, and $g=0$. Since $b^2-4ac=16-12=4$, the equation is hyperbolic.
4. **Laplace's equation.** For $u_{xx}+u_{yy}=0$, $a=c=1$ and $b=0$. Thus $b^2-4ac=-4<0$, and the equation is elliptic.

## Deriving the heat equation

The goal is the one-dimensional heat equation

$$
\thermal{c}\mechanical{\rho}\frac{\partial\thermal{u}}{\partial t}
=\frac{\partial}{\partial x}\left(\thermal{k}_0(x)\frac{\partial\thermal{u}}{\partial x}\right)
+\thermal{Q}(x,t).
\tag{1}
$$

The temperature $\thermal{u}$ depends on position and time. The specific heat $\thermal{c}$, mass density $\mechanical{\rho}$, and thermal conductivity $\thermal{k}_0$ depend on the material and can vary with $x$. The term $\thermal{Q}$ is a heat source per unit volume. The derivation has two ingredients: conservation of thermal energy and Fourier's law of heat conduction.

![[Kyle Kabasares - Partial Differential Equations - Rod and cross sectional area.png|**Fig. 1** A rod extends along the $x$-axis. The sketch marks the cross-sectional area and a segment from $x$ to $x+\Delta x$.]]

### Conservation of thermal energy

Write $\energy{e}(x,t)$ for the thermal energy per unit volume. Take a rod with constant cross-sectional area $\mechanical{A}$ and insulated sides. For small $\Delta x$, the thermal energy in the segment $[x,x+\Delta x]$ is approximately $\energy{e}(x,t)\mechanical{A}\Delta x$.

![[Kyle Kabasares - Partial Differential Equations - Insulated rod segment and axial coordinate.png|**Fig. 2** The rod extends to $x=L$. The sketch marks its cross-sectional area and the ends of a short segment.]]

The signed heat flux $\thermal{\phi}(x,t)$ is the heat flow per unit area through the section at $x$. Positive flux means heat flows in the positive $x$ direction; if $\thermal{\phi}(x,t)<0$, heat flows to the left. The energy in the segment changes because of the net heat flow through the two end faces and the heat generated inside:

$$
\frac{\partial}{\partial t}\bigl(\energy{e}(x,t)\mechanical{A}\Delta x\bigr)
\approx\mechanical{A}\bigl(\thermal{\phi}(x,t)-\thermal{\phi}(x+\Delta x,t)\bigr)
+\thermal{Q}(x,t)\mechanical{A}\Delta x.
$$

Divide by $\mechanical{A}\Delta x$ and take $\Delta x\to0$ to obtain

$$
\frac{\partial\energy{e}}{\partial t}=-\frac{\partial\thermal{\phi}}{\partial x}+\thermal{Q}(x,t).
$$

Energy in a segment rises when more heat enters on one side than leaves on the other, that is, where the flux decreases with $x$.

### Fourier's law

A reasonable heat-flux law must satisfy four requirements.

1. The flux is zero when the temperature is spatially constant.
2. Heat flows from hot to cold regions.
3. A larger temperature difference across the same distance causes more heat to flow.
4. The flux depends on the material.

Fourier's law of heat conduction satisfies these requirements:

$$
\thermal{\phi}(x,t)=-\thermal{k}_0\frac{\partial\thermal{u}}{\partial x},
\qquad \thermal{k}_0>0.
$$

Here $\thermal{k}_0$ is the material's thermal conductivity. The negative sign makes the flux point in the direction of decreasing temperature.

### Energy density and temperature

In a short segment, the thermal energy is $\energy{e}(x,t)\mechanical{A}\Delta x\approx\thermal{c}(x)\thermal{u}(x,t)\mechanical{\rho}(x)\mechanical{A}\Delta x$, with energy measured relative to the temperature reference. Therefore $\energy{e}=\thermal{c}(x)\mechanical{\rho}(x)\thermal{u}(x,t)$. Substituting Fourier's law into the conservation law gives the heat equation (1) for the temperature in the rod:

$$
\thermal{c}(x)\mechanical{\rho}(x)\frac{\partial\thermal{u}}{\partial t}
=\frac{\partial}{\partial x}
\left(\thermal{k}_0\frac{\partial\thermal{u}}{\partial x}\right)+\thermal{Q}(x,t),
\qquad 0<x<L,\quad t>0.
$$

For constant material properties, define the thermal diffusivity $\thermal{k}=\thermal{k}_0/(\thermal{c}\mechanical{\rho})$. Dividing by $\thermal{c}\mechanical{\rho}$ gives

$$
\frac{\partial\thermal{u}}{\partial t}
=\thermal{k}\frac{\partial^2\thermal{u}}{\partial x^2}+\thermal{q},
\qquad
\thermal{q}=\frac{\thermal{Q}}{\thermal{c}\mechanical{\rho}}.
$$

The scaled source $\thermal{q}$ has the unit of a temperature rate. (The source notes write it as $Q'$; it is not a derivative.)

## Boundary and initial conditions

The heat equation alone does not fix the temperature. You must also state what happens at the two ends and what the temperature is at the start.

- **Insulated ends (homogeneous Neumann).** No heat crosses the ends:

  $$
  -\thermal{k}_0(0)\frac{\partial\thermal{u}}{\partial x}(0,t)
  =-\thermal{k}_0(L)\frac{\partial\thermal{u}}{\partial x}(L,t)=0,
  \qquad t>0.
  $$

- **Prescribed end temperatures (Dirichlet).** For ends held at the reference temperature, $\thermal{u}(0,t)=\thermal{u}(L,t)=0$ for $t>0$. These conditions are homogeneous.
- **Newton's law of cooling (Robin).** An end exchanges heat with surroundings at temperature $\thermal{u}_B(t)$, at a rate proportional to the temperature difference. At the left endpoint,

  $$
  -\thermal{k}_0(0)\frac{\partial\thermal{u}}{\partial x}(0,t)
  +\thermal{H}\thermal{u}(0,t)=\thermal{H}\thermal{u}_B(t),
  \qquad t>0,
  $$

  where $\thermal{H}$ is the heat transfer coefficient. As $\thermal{H}\to0$ this becomes an insulated end, and as $\thermal{H}\to\infty$ it forces $\thermal{u}(0,t)=\thermal{u}_B(t)$.

The initial condition prescribes $\thermal{u}(x,t_0)=\thermal{\psi}(x)$ for $0<x<L$. The heat equation together with this profile and boundary conditions, for example $\thermal{u}(0,t)=\thermal{u}(L,t)=0$, forms an **initial–boundary value problem**.

## Steady-state heat equation

At steady state $\thermal{u}=\thermal{u}(x)$ and $\partial\thermal{u}/\partial t=0$. With a time-independent source, the Dirichlet problem becomes the Poisson problem

$$
-\frac{d}{dx}\left(\thermal{k}_0(x)\frac{d\thermal{u}}{dx}\right)=\thermal{Q}(x),
\qquad 0<x<L,
\qquad \thermal{u}(0)=\thermal{u}_0,\quad \thermal{u}(L)=\thermal{u}_L.
$$

The left side is the net heat flow out of a slice per unit volume, so the equation says that at steady state the outflow balances the source. For constant coefficients scaled to one, this is $-\thermal{u}''=\thermal{Q}(x)$. (The abbreviated handwritten equation drops the minus sign.)

### Constant conductivity

In the first example the conductivity is constant and the source is zero, giving $-1.5\,d^2\thermal{u}/dx^2=0$. With $x$ in centimeters, the prescribed endpoint temperatures are $\thermal{u}(0)=20$ and $\thermal{u}(100)=30$. The conductivity unit is then $\unit{W/(cm\,K)}$.

![[Kyle Kabasares - Partial Differential Equations - Rod from zero to one hundred centimeters.png|**Fig. 3** The interval for the rod runs from 0 to 100 centimeters.]]

![[Kyle Kabasares - Partial Differential Equations - Temperature profiles with prescribed endpoints.png|**Fig. 4** The endpoint values are fixed at 20 and 30. The straight line is the profile that also satisfies the steady-state equation in this example.]]

Integrating $\thermal{u}''=0$ gives $\thermal{u}'=c_1$ and $\thermal{u}(x)=c_1x+c_2$. The two boundary values determine the constants: $\thermal{u}(0)=c_2=20$ and $\thermal{u}(100)=100c_1+20=30$. Thus $c_1=1/10$ and

$$
\thermal{u}(x)=20+\frac{x}{10}.
$$

### Variable conductivity

In the second example, the conductivity increases along the rod.

$$
-\frac{d}{dx}\left[(1.5+0.0025x)\frac{d\thermal{u}}{dx}\right]=0,
\qquad \thermal{u}(0)=20,\qquad \thermal{u}(100)=30.
$$

Without a source, the flux $-\thermal{k}_0\thermal{u}'$ is the same constant at every $x$. Where the conductivity is larger, the same flux needs a smaller temperature gradient. Integrating once gives $(1.5+0.0025x)\thermal{u}'=C$, and integrating again with $1.5/0.0025=600$ gives

$$
\thermal{u}(x)=20+10\frac{\ln(1+x/600)}{\ln(7/6)}.
$$

(The page gives $20+10\ln(1+x/560)/\ln(33/28)$. That profile has the prescribed endpoint values but corresponds to an intercept of $1.4$ in the conductivity, not the written $1.5$.)

```graph
bounds: [-9, 11.4, 108, -1.4]
height: 360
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
  {type: functiongraph, def: [f:x/10, 0, 100], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:10*log(1+x/600)/log(7/6), 0, 100], att: {strokeColor: '#e76f51', strokeWidth: 2.5, dash: 2}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [100, 10], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: line, def: [[4, 10.4], [12, 10.4]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [13.5, 10.4, 'constant conductivity: u = 20 + x/10'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[4, 9.4], [12, 9.4]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: text, def: [13.5, 9.4, 'conductivity 1.5 + 0.0025x: logarithmic profile'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [60, 2.6, 'largest difference 0.19 near x = 49 cm'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [107, 0.5, 'x (cm)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'bottom'}},
  {type: text, def: [2, 11.3, 'u − 20'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 4a** Steady temperature profiles of the 100 cm rod with ends at $20$ and $30$, plotted as $\thermal{u}-20$. With constant conductivity the profile is the straight line $20+x/10$. With the conductivity $1.5+0.0025x$ it is $20+10\ln(1+x/600)/\ln(7/6)$: it is slightly steeper on the left, where the conductivity is smaller, and lies above the line by at most $0.19$.

## Separation of variables

### The general problem and what separation needs

On the interval $0<x<L$, the heat equation with a source and prescribed end temperatures is

$$
\begin{aligned}
\frac{\partial\thermal{u}}{\partial t}
&=\thermal{k}\frac{\partial^2\thermal{u}}{\partial x^2}+f(x,t),
&&0<x<L,\quad t>0,\\
\thermal{u}(x,0)&=\thermal{\psi}(x),\\
\thermal{u}(0,t)&=\thermal{T}_1(t),&
\thermal{u}(L,t)&=\thermal{T}_2(t),\qquad t>0.
\end{aligned}
$$

![[Kyle Kabasares - Partial Differential Equations - Rod endpoints for separation of variables.png|**Fig. 5** The rod is modeled on the interval from $0$ to $L$.]]

The heat equation is homogeneous if $f(x,t)=0$. Its Dirichlet conditions are homogeneous if $\thermal{T}_1(t)=\thermal{T}_2(t)=0$ for all $t$. Separation of variables needs a linear homogeneous PDE and homogeneous boundary conditions, because only then is a sum of solutions again a solution. A later section shows how to reduce a problem with constant end temperatures and a steady source to this case.

### Checking linearity

Define the heat operator $L=\partial/\partial t-\thermal{k}\partial^2/\partial x^2$. For constants $c_1,c_2$,

$$
\begin{aligned}
L(c_1\thermal{u}_1+c_2\thermal{u}_2)
&=\partial_t(c_1\thermal{u}_1+c_2\thermal{u}_2)
-\thermal{k}\partial_x^2(c_1\thermal{u}_1+c_2\thermal{u}_2)\\
&=c_1\partial_t\thermal{u}_1+c_2\partial_t\thermal{u}_2
-\thermal{k}\left(c_1\partial_x^2\thermal{u}_1+c_2\partial_x^2\thermal{u}_2\right)\\
&=c_1L(\thermal{u}_1)+c_2L(\thermal{u}_2).
\end{aligned}
$$

This proves that $L$ is linear. For the following calculations, take $f(x,t)=0$ everywhere and $\thermal{T}_1(t)=\thermal{T}_2(t)=0$ for all $t$. The zero function is the trivial solution of the linear homogeneous PDE. It also satisfies the homogeneous boundary conditions and corresponds to zero initial data.

### Principle of superposition

If $u_1$ and $u_2$ solve a linear homogeneous equation $L(u)=0$, then any linear combination $c_1u_1+c_2u_2$ also solves it. Indeed,

$$
L(c_1u_1+c_2u_2)=c_1L(u_1)+c_2L(u_2)=0.
$$

### Separating the variables

Consider the homogeneous initial–boundary value problem

$$
\begin{aligned}
\frac{\partial\thermal{u}}{\partial t}
&=\thermal{k}\frac{\partial^2\thermal{u}}{\partial x^2},
&&0<x<L,\quad t>0,\\
\thermal{u}(x,0)&=\thermal{\psi}(x),
&&0<x<L,\\
\thermal{u}(0,t)&=\thermal{u}(L,t)=0,
&&t>0.
\end{aligned}
\tag{2}
$$

(The first handwritten line has $k^2$, while the substitution and the definition of thermal diffusivity use $k$. The derivation here uses $k$.)

![[Kyle Kabasares - Partial Differential Equations - Interval for the homogeneous heat problem.png|**Fig. 6** The two endpoints of the interval are at $0$ and $L$.]]

Seek a product $\thermal{u}(x,t)=X(x)T(t)$. Substitution gives $X(x)T'(t)=\thermal{k}T(t)X''(x)$. Where both factors are nonzero, division gives

$$
\frac{T'(t)}{\thermal{k}T(t)}=\frac{X''(x)}{X(x)}=-\lambda.
$$

The left side depends only on $t$ and the right side only on $x$, so both must equal a constant. To see this, write $h(t)=T'(t)/(\thermal{k}T(t))=X''(x)/X(x)$ and differentiate with respect to $x$. Since $h(t)$ is independent of $x$, $dh(t)/dx=0=d(X''/X)/dx$, so $X''/X$ is constant. Setting the common value to $-\lambda$ gives the time equation and the spatial boundary value problem.

$$
T'=-\lambda\thermal{k}T,\qquad X''=-\lambda X,\qquad X(0)=X(L)=0.
$$

The boundary conditions move to $X$: $\thermal{u}(0,t)=X(0)T(t)=0$ for all $t>0$, and for a nontrivial separated solution $T$ is not identically zero, so $X(0)=0$. The same argument gives $X(L)=0$.

For the time equation, substituting $T(t)=e^{rt}$ gives $r=-\lambda\thermal{k}$. The general solution is

$$
T(t)=Ce^{-\lambda\thermal{k}t}.
$$

For $\lambda>0$, $T(t)$ decays exponentially. For $\lambda<0$, its magnitude grows exponentially when $C\ne0$. If $\lambda=0$, $T(t)=C$ is constant. A cooling rod with ends at zero should not heat up without limit, so you can expect only $\lambda>0$ to survive. The next section confirms this.

### The spatial eigenvalue problem

Find the values of $\lambda$ for which

$$
X''=-\lambda X,\qquad X(0)=X(L)=0
$$

has a nontrivial solution. Such a $\lambda$ is an **eigenvalue**, and the solution $X$ is an **eigenfunction**. The sketches show the shape of an eigenfunction with zero values at both ends and with a mixed condition $X'(0)=0$, $X(L)=0$ (on $0\le x\le1$).

![[Kyle Kabasares - Partial Differential Equations - Eigenfunction with two zero endpoint values.png|**Fig. 7** The function vanishes at both endpoints.]]

![[Kyle Kabasares - Partial Differential Equations - Eigenfunction with mixed endpoint conditions.png|**Fig. 8** The sketch for a prescribed slope at the left endpoint and zero value at the right endpoint.]]

Substituting $X(x)=e^{rx}$ gives the characteristic equation $r^2=-\lambda$. Its roots determine the form of the general solution:

$$
X(x)=
\begin{cases}
c_1+c_2x & \lambda=0,\\
c_3\cosh(\sqrt{-\lambda}\,x)+c_4\sinh(\sqrt{-\lambda}\,x) & \lambda<0,\\
c_1\cos(\sqrt{\lambda}\,x)+c_2\sin(\sqrt{\lambda}\,x) & \lambda>0.
\end{cases}
$$

Complex $\lambda$ can be set aside; the eigenvalues of this problem are real. Check each real case against the boundary conditions.

**Case $\lambda>0$.** The roots are $\pm i\sqrt{\lambda}$. Euler's formula gives $e^{\pm i\sqrt{\lambda}x}=\cos(\sqrt{\lambda}x)\pm i\sin(\sqrt{\lambda}x)$, and superposition gives the real solutions $\cos(\sqrt{\lambda}x)$ and $\sin(\sqrt{\lambda}x)$. At the left endpoint $X(0)=c_1=0$. At the right endpoint $X(L)=c_2\sin(\sqrt{\lambda}L)=0$. If $c_2=0$, the solution is trivial. Otherwise $\sqrt{\lambda}L$ must be a positive zero of sine.

![[Kyle Kabasares - Partial Differential Equations - Sine zeros for the spatial eigenvalues.png|**Fig. 9** The sine curve crosses the axis at integer multiples of $\pi$.]]

With $\sqrt{\lambda}L=n\pi$, the positive eigenvalues and corresponding eigenfunctions are

$$
\lambda_n=\left(\frac{n\pi}{L}\right)^2,
\qquad
X_n(x)=c_2\sin\left(\frac{n\pi x}{L}\right),
\qquad n=1,2,3,\ldots,\quad c_2\ne0.
$$

Mode $n$ fits exactly $n$ half-waves into the rod.

**Case $\lambda=0$.** The equation is $X''=0$, so $X'=c_1$ and $X(x)=c_1x+c_2$. The left boundary condition gives $c_2=0$. The right boundary condition gives $c_1L=0$, so $c_1=0$. Only the trivial solution exists.

**Case $\lambda<0$.** Set $s=-\lambda>0$. The roots of $r^2=s$ are $r=\pm\sqrt{s}$. In place of $e^{\sqrt{s}x}$ and $e^{-\sqrt{s}x}$, use the hyperbolic functions

$$
\cosh z=\frac{e^z+e^{-z}}2,\qquad
\sinh z=\frac{e^z-e^{-z}}2.
$$

They satisfy $\cosh 0=1$, $\sinh 0=0$, $(\cosh z)'=\sinh z$, and $(\sinh z)'=\cosh z$, which makes the boundary condition at $x=0$ easy to apply. The general solution is

$$
X(x)=c_3\cosh(\sqrt{s}x)+c_4\sinh(\sqrt{s}x).
$$

The left condition gives $c_3=0$. At the right endpoint, $c_4\sinh(\sqrt{s}L)=0$. The equation $\sinh(\sqrt{s}L)=0$ would give $e^{\sqrt{s}L}=e^{-\sqrt{s}L}$, which requires $\sqrt{s}L=0$. Since $s>0$ and $L>0$, it follows that $c_4=0$. The negative case also yields only the trivial solution.

For these Dirichlet conditions there are no negative eigenvalues, although other boundary value problems can have them.

### Product solutions

Combining $X_n$ with $T_n(t)=Ce^{-\lambda_n\thermal{k}t}$ gives

$$
\thermal{u}_n(x,t)=B e^{-\thermal{k}(n\pi/L)^2t}
\sin\left(\frac{n\pi x}{L}\right),
\qquad B=Cc_2,\qquad n=1,2,3,\ldots.
$$

As $t\to\infty$, $\thermal{u}_n(x,t)\to0$. At $t=0$, the temperature is $B\sin(n\pi x/L)$. Different $n$ give different solutions. For instance, $n=1$ gives $Be^{-\thermal{k}(\pi/L)^2t}\sin(\pi x/L)$.

**Example.** For problem (2) with initial profile $\thermal{u}(x,0)=4\sin(3\pi x/L)$, choose $B=4$ and $n=3$. The solution is

$$
\thermal{u}(x,t)=4e^{-\thermal{k}(3\pi/L)^2t}\sin\left(\frac{3\pi x}{L}\right).
$$

### Superposition of modes

For the initial data $\thermal{\psi}(x)=4\sin(3\pi x/L)+7\sin(8\pi x/L)$, superpose the two modes.

$$
\thermal{u}(x,t)=4e^{-\thermal{k}(3\pi/L)^2t}\sin(3\pi x/L)
+7e^{-\thermal{k}(8\pi/L)^2t}\sin(8\pi x/L).
$$

At $t=0$ the exponentials are one, so the sum equals $\thermal{\psi}(x)$. At $x=0$ and $x=L$ both sines vanish, so the boundary conditions hold. The $n=8$ term decays $64/9\approx7$ times faster than the $n=3$ term. More generally, a finite superposition is

$$
\thermal{u}(x,t)=\sum_{n=1}^{M} B_n e^{-\thermal{k}(n\pi/L)^2t}\sin(n\pi x/L),
$$

where $B_n$ is the amplitude of mode $n$. The finite sum solves the initial–boundary value problem when $\thermal{\psi}(x)=\sum_{n=1}^M B_n\sin(n\pi x/L)$. For a general profile, approximate $\thermal{\psi}$ by such finite sums and increase $M$. Fourier theory gives convergence under appropriate conditions on $\thermal{\psi}$.

### Orthogonality of the sine functions

For positive integers $m,n$,

$$
\int_0^L\sin\left(\frac{n\pi x}{L}\right)
\sin\left(\frac{m\pi x}{L}\right)\,dx
=\begin{cases}
0 & n\ne m,\\
L/2 & n=m.
\end{cases}
$$

Suppose $\thermal{\psi}(x)=\sum_{n=1}^{\infty}B_n\sin(n\pi x/L)$. Multiply by $\sin(m\pi x/L)$ and integrate from $0$ to $L$. The interchange of the integral and the sum is immediate for finite sums and assumed here for the series.

$$
\begin{aligned}
\int_0^L \thermal{\psi}(x)\sin(m\pi x/L)\,dx
&=\int_0^L\sum_{n=1}^{\infty}B_n\sin(n\pi x/L)\sin(m\pi x/L)\,dx\\
&=\sum_{n=1}^{\infty}B_n\int_0^L\sin(n\pi x/L)\sin(m\pi x/L)\,dx\\
&=\frac{L}{2}B_m.
\end{aligned}
$$

Orthogonality leaves only the term with $n=m$, which contributes $B_m L/2$. Thus the Fourier sine coefficients and the corresponding heat solution are

$$
B_m=\frac2L\int_0^L\thermal{\psi}(x)\sin\left(\frac{m\pi x}{L}\right)\,dx,
\qquad m=1,2,3,\ldots,
$$

$$
\thermal{u}(x,t)=\sum_{n=1}^\infty B_n
e^{-\thermal{k}(n\pi/L)^2t}\sin\left(\frac{n\pi x}{L}\right).
\tag{3}
$$

### Example with a uniform initial temperature

Solve problem (2) with $\thermal{u}(x,0)=100$ in the interior $0<x<L$. The initial temperature and the boundary values meet with a jump at each endpoint. The sine coefficients are

$$
\begin{aligned}
B_n&=\frac{200}{L}\int_0^L\sin\left(\frac{n\pi x}{L}\right)\,dx\\
&=-\frac{200}{n\pi}\left[\cos\left(\frac{n\pi x}{L}\right)\right]_0^L
=\frac{200}{n\pi}\bigl(1-(-1)^n\bigr).
\end{aligned}
$$

Here $\cos(n\pi)=1$ for even $n$ and $-1$ for odd $n$. Thus $B_n=0$ for even $n$ and $B_n=400/(n\pi)$ for odd $n$. The first three nonzero terms are

$$
\begin{aligned}
\thermal{u}(x,t)
&=\frac{400}{\pi}e^{-\thermal{k}(\pi/L)^2t}\sin(\pi x/L)\\
&\quad+\frac{400}{3\pi}e^{-\thermal{k}(3\pi/L)^2t}\sin(3\pi x/L)\\
&\quad+\frac{400}{5\pi}e^{-\thermal{k}(5\pi/L)^2t}\sin(5\pi x/L)+\cdots.
\end{aligned}
$$

For $\thermal{k}t(\pi/L)^2=0.5$, the ratio of the third mode's exponential factor to the first mode's is

$$
\frac{e^{-\thermal{k}(3\pi/L)^2t}}{e^{-\thermal{k}(\pi/L)^2t}}
=e^{-8\thermal{k}(\pi/L)^2t}=e^{-4}\approx0.018.
$$

The third mode also starts three times smaller, so at this time it is only about $0.6\,\%$ of the first mode. From then on, one term describes the temperature well.

```graph
bounds: [-0.07, 150, 1.07, -14]
height: 380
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
  {type: functiongraph, def: [f:127.323954*sin(1*PI*x)+42.441318*sin(3*PI*x)+25.464791*sin(5*PI*x)+18.189136*sin(7*PI*x)+14.147106*sin(9*PI*x)+11.574905*sin(11*PI*x)+9.79415*sin(13*PI*x)+8.488264*sin(15*PI*x)+7.489644*sin(17*PI*x)+6.701261*sin(19*PI*x)+6.063045*sin(21*PI*x)+5.535824*sin(23*PI*x)+5.092958*sin(25*PI*x)+4.715702*sin(27*PI*x)+4.390481*sin(29*PI*x)+4.107224*sin(31*PI*x)+3.858302*sin(33*PI*x)+3.637827*sin(35*PI*x)+3.441188*sin(37*PI*x)+3.264717*sin(39*PI*x)+3.105462*sin(41*PI*x)+2.961022*sin(43*PI*x)+2.829421*sin(45*PI*x)+2.70902*sin(47*PI*x)+2.598448*sin(49*PI*x)+2.496548*sin(51*PI*x)+2.402339*sin(53*PI*x)+2.314981*sin(55*PI*x)+2.233754*sin(57*PI*x)+2.158033*sin(59*PI*x)+2.087278*sin(61*PI*x)+2.021015*sin(63*PI*x)+1.95883*sin(65*PI*x)+1.900358*sin(67*PI*x)+1.845275*sin(69*PI*x)+1.793295*sin(71*PI*x)+1.744164*sin(73*PI*x)+1.697653*sin(75*PI*x)+1.653558*sin(77*PI*x)+1.611696*sin(79*PI*x)+1.571901*sin(81*PI*x)+1.534024*sin(83*PI*x)+1.497929*sin(85*PI*x)+1.463494*sin(87*PI*x)+1.430606*sin(89*PI*x)+1.399164*sin(91*PI*x)+1.369075*sin(93*PI*x)+1.340252*sin(95*PI*x)+1.312618*sin(97*PI*x)+1.286101*sin(99*PI*x), 0, 1], att: {strokeColor: '#9bbcf0', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:121.114292*sin(1*PI*x)+27.061779*sin(3*PI*x)+7.295785*sin(5*PI*x)+1.569606*sin(7*PI*x)+0.246476*sin(9*PI*x)+0.027292*sin(11*PI*x)+0.002095*sin(13*PI*x)+0.00011*sin(15*PI*x)+0.000004*sin(17*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:77.225882*sin(1*PI*x)+0.47148*sin(3*PI*x)+0.000095*sin(5*PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[0.33, 141], [0.39, 141]], att: {straightFirst: false, straightLast: false, strokeColor: '#9bbcf0', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.4, 141, 'τ = 0 (Gibbs ripples)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.33, 131], [0.39, 131]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.4, 131, 'τ = 0.05'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[0.33, 121], [0.39, 121]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0.4, 121, 'τ = 0.5 (almost one mode)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.05, -4, 'x/L'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.01, 147, 'u'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 9a** The series (3) for $\thermal{u}(x,0)=100$, summed over odd $n\le99$, at the scaled times $\tau=\thermal{k}(\pi/L)^2t=0$, $0.05$, and $0.5$. At $\tau=0$ the partial sum shows the flat profile with Gibbs ripples at the jumps. At $\tau=0.05$ the ripples are gone but the center is still near $100$. At $\tau=0.5$ the profile is almost the single mode $\frac{400}{\pi}e^{-\tau}\sin(\pi x/L)$.

```manim
const { Axes, Rectangle, Text, Line, FadeIn, Create, ValueTracker, linear } = manim;

// u = sum over odd n of (400/(n pi)) exp(-n^2 tau) sin(n pi x), tau = k (pi/L)^2 t, L = 1.
const axes = new Axes({
  xRange: [0, 1, 0.5], yRange: [0, 140, 20], xLength: 5.2, yLength: 4.6,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 },
  yAxisConfig: { decimalPlaces: 0 },
}).moveTo([-3.2, -0.3, 0]);
const u = (x, tau) => {
  let s = 0;
  for (let n = 1; n <= 121; n += 2) s += 400 / (n * Math.PI) * Math.exp(-n * n * tau) * Math.sin(n * Math.PI * x);
  return s;
};
const tauOf = (s) => 0.8 * s * s;
const plotAt = (tau) => axes.plot((x) => u(x, tau), { xRange: [0, 1], numSamples: 400, color: '#58c4dd', strokeWidth: 4 });

// Bar chart of mode amplitudes 400/(n pi) exp(-n^2 tau) for n = 1, 3, 5, 7.
const ns = [1, 3, 5, 7];
const base = -2.6, scaleY = 4.6 / 140, x0 = 1.6, dx = 1.15;
const baseLine = new Line({ start: [x0 - 0.6, base, 0], end: [x0 + 3 * dx + 0.6, base, 0], color: '#bbbbbb', strokeWidth: 2 });
const nLabels = ns.map((n, i) => new Text({ text: 'n = ' + n, fontSize: 22 }).moveTo([x0 + i * dx, base - 0.35, 0]));
const barTitle = new Text({ text: 'mode amplitudes', fontSize: 24 }).moveTo([x0 + 1.5 * dx, 2.6, 0]);
const makeBars = (tau) => ns.map((n, i) => {
  const h = Math.max(400 / (n * Math.PI) * Math.exp(-n * n * tau) * scaleY, 0.01);
  return new Rectangle({ width: 0.7, height: h, color: '#f59e0b', fillOpacity: 0.7, strokeWidth: 1 }).moveTo([x0 + i * dx, base + h / 2, 0]);
});
const makeLabel = (tau) => new Text({ text: 'τ = k(π/L)² t = ' + tau.toFixed(2), fontSize: 26 }).moveTo([0, 3.4, 0]);

const tr = new ValueTracker(0);
let curve = plotAt(0);
let bars = makeBars(0);
let label = makeLabel(0);
scene.add(axes, baseLine, ...nLabels, barTitle);
await scene.play(new Create(curve, { duration: 1.5 }), ...bars.map((b) => new FadeIn(b)), new FadeIn(label));
await scene.wait(1);

const redraw = () => {
  const tau = tauOf(tr.getValue());
  scene.remove(curve, label, ...bars);
  curve = plotAt(tau);
  bars = makeBars(tau);
  label = makeLabel(tau);
  scene.add(curve, label, ...bars);
};
baseLine.addUpdater(redraw);
await scene.play(tr.animateTo(1, { duration: 11, rateFunc: linear }));
baseLine.clearUpdaters();
redraw();
await scene.wait(1);
```

**Fig. 9b** The solution for $\thermal{u}(x,0)=100$ (left) and the amplitudes $\frac{400}{n\pi}e^{-\thermal{k}(n\pi/L)^2t}$ of the modes $n=1,3,5,7$ (right) as the scaled time $\tau=\thermal{k}(\pi/L)^2t$ grows from $0$ to $0.8$. The amplitude of mode $n$ decays like $e^{-n^2\tau}$. Once $\tau\gtrsim0.5$, only the first bar is visible, and the profile is a single decaying sine arch.

## Nonzero end temperatures and a source

Separation needs homogeneous boundary conditions. A problem with constant end temperatures and a time-independent source reduces to problem (2) by subtracting the steady state. The idea is the same as for the ODE $u'(x)+u(x)=f(x)$: the general solution is a particular solution $y_p$ of the forced equation plus the general solution $y_h$ of the homogeneous equation $u'+u=0$.

Take the heat equation with a constant scaled source $\thermal{q}$, an initial profile $\thermal{f}$, and constant boundary temperatures $\thermal{\alpha}$ and $\thermal{\beta}$:

$$
\partial_t\thermal{u}=\thermal{k}\partial_x^2\thermal{u}+\thermal{q},
\qquad
\thermal{u}(x,0)=\thermal{f}(x),
\qquad
\thermal{u}(0,t)=\thermal{\alpha},
\qquad
\thermal{u}(L,t)=\thermal{\beta}.
$$

(The source notes scale the diffusivity to one but keep $\thermal{k}$ in the time factor. Here $\thermal{k}$ is kept throughout; set $\thermal{k}=1$ for the scaled form.)

**Steady state.** The time-independent solution satisfies $\thermal{k}\thermal{u}_E''=-\thermal{q}$, $\thermal{u}_E(0)=\thermal{\alpha}$, $\thermal{u}_E(L)=\thermal{\beta}$. Integrating twice gives

$$
\thermal{u}_E(x)=\thermal{\alpha}+(\thermal{\beta}-\thermal{\alpha})\frac{x}{L}+\frac{\thermal{q}}{2\thermal{k}}x(L-x).
$$

Without a source this is the straight line between the end temperatures. A positive source adds a parabola that is highest in the middle.

**Transient.** Set $\thermal{v}=\thermal{u}-\thermal{u}_E$. Then $\partial_t\thermal{v}=\thermal{k}\partial_x^2\thermal{v}$ with $\thermal{v}(0,t)=\thermal{v}(L,t)=0$ and $\thermal{v}(x,0)=\thermal{f}(x)-\thermal{u}_E(x)$. This is problem (2), so the separation above applies: the spatial factors are $\sin(n\pi x/L)$ with $\lambda_n=(n\pi/L)^2$, and the time factors are $Ce^{-\lambda_n\thermal{k}t}$. Thus

$$
\thermal{u}(x,t)=\thermal{u}_E(x)+\sum_{n=1}^\infty B_n e^{-\thermal{k}(n\pi/L)^2t}\sin\left(\frac{n\pi x}{L}\right),
\qquad
B_n=\frac2L\int_0^L\bigl(\thermal{f}(x)-\thermal{u}_E(x)\bigr)\sin\left(\frac{n\pi x}{L}\right)dx,
$$

and $\thermal{u}\to\thermal{u}_E$ as $t\to\infty$.

## Separation of variables procedure

1. Check that the PDE and boundary conditions are linear and homogeneous. If they are not, subtract a steady state first.
2. Set the initial conditions aside temporarily.
3. Write $\thermal{u}(x,t)=X(x)T(t)$ and introduce a separation constant.
4. Solve the resulting differential equations. The boundary conditions select the eigenvalues.
5. Use superposition to form a linear combination of the product solutions.
6. Apply the initial conditions.
7. Use the orthogonality of the eigenfunctions $\sin(n\pi x/L)$ to determine the coefficients $B_n$.

## Exercises on separation

Exercise 2.3.1 asks for the ordinary differential equations implied by separation of variables.

### Exercise 2.3.1 (b): advection and diffusion

For $u_t=ku_{xx}-\mechanical{v}_0u_x$, write $u(x,t)=X(x)T(t)$. Differentiating gives

$$
X(x)T'(t)=kT(t)X''(x)-\mechanical{v}_0T(t)X'(x)
=T(t)\bigl(kX''(x)-\mechanical{v}_0X'(x)\bigr).
$$

Divide by $X(x)T(t)$ and set the resulting common value to $-\lambda$.

$$
\frac{T'}T=\frac{kX''-\mechanical{v}_0X'}X=-\lambda,
\qquad
T'=-\lambda T,\qquad X''-\frac{\mechanical{v}_0}{k}X'=-\frac{\lambda}{k}X.
$$

### Exercise 2.3.1 (d): radial heat flow

The radial equation is $u_t=(k/r^2)\partial_r(r^2u_r)$. Write $u(r,t)=R(r)T(t)$. Substitution and the product rule give

$$
R(r)T'(t)=\frac{k}{r^2}T(t)\frac{d}{dr}(r^2R'(r))
=\frac{kT(t)}{r^2}\bigl(2rR'(r)+r^2R''(r)\bigr).
$$

Dividing by $RT$ and introducing the separation constant gives

$$
\frac{T'}{T}=\frac{k}{Rr^2}(2rR'+r^2R'')=-\lambda.
$$

The resulting equations are $T'=-\lambda T$ and $kR''+(2k/r)R'=-\lambda R$.

### Exercise 2.3.3

This exercise repeats the Dirichlet separation above. For $\partial_t\thermal{u}=\thermal{k}\partial_x^2\thermal{u}$, write $\thermal{u}(x,t)=X(x)T(t)$. Then $XT'=\thermal{k}TX''$ and $T'/(\thermal{k}T)=X''/X=-\lambda$. The time solution is $T(t)=c_1e^{-\lambda\thermal{k}t}$, and the spatial equation is $X''=-\lambda X$ with characteristic equation $r^2=-\lambda$.

When $\lambda=0$, $X(x)=k_1x+k_2$. The conditions $X(0)=X(L)=0$ give $k_2=0$ and $k_1L=0$, hence $X\equiv0$. When $\lambda>0$, the roots are $\pm i\sqrt{\lambda}$, so $X(x)=k_1\cos(\sqrt{\lambda}x)+k_2\sin(\sqrt{\lambda}x)$, and the boundary conditions give the eigenfunctions $\sin(n\pi x/L)$ as before.

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{u}$ | $\unit{Pa}$ | Pressure | Unknown pressure in the divergence-form example. |
| $\thermal{u}$ | $\unit{K}$ | Temperature | Temperature in the rod as a function of position and time. |
| $\thermal{c}$ | $\unit{J/(kg\,K)}$ | Specific heat capacity | Thermal energy per unit mass per unit temperature rise. |
| $\mechanical{\rho}$ | $\unit{kg/m^3}$ | Mass density | Mass per unit volume of the rod. |
| $\thermal{k}_0$ | $\unit{W/(m\,K)}$ | Thermal conductivity | Material coefficient in Fourier's law. |
| $\thermal{k}$ | $\unit{m^2/s}$ | Thermal diffusivity | Ratio of conductivity to volumetric heat capacity. |
| $\thermal{Q}$ | $\unit{W/m^3}$ | Volumetric heat source | Thermal energy supplied per unit time and volume. |
| $\thermal{q}$ | $\unit{K/s}$ | Temperature source | Volumetric heat source divided by volumetric heat capacity. |
| $\energy{e}$ | $\unit{J/m^3}$ | Thermal energy density | Thermal energy per unit volume of the rod. |
| $\mechanical{A}$ | $\unit{m^2}$ | Cross-sectional area | Area of a face perpendicular to the rod axis. |
| $\thermal{\phi}$ | $\unit{W/m^2}$ | Heat flux | Rate of heat flow in the positive axial direction per unit area. |
| $\thermal{H}$ | $\unit{W/(m^2\,K)}$ | Heat transfer coefficient | Proportionality coefficient in Newton's law of cooling. |
| $\thermal{u}_B$ | $\unit{K}$ | Surrounding temperature | Temperature of the environment in the Robin condition. |
| $\thermal{u}_0,\thermal{u}_L$ | $\unit{K}$ | Steady end temperatures | Prescribed end values in the steady-state Poisson problem. |
| $\thermal{\psi}$ | $\unit{K}$ | Initial temperature | Prescribed temperature profile at the initial time in the separation-of-variables sections. |
| $\thermal{f}(x)$ | $\unit{K}$ | Initial temperature | Prescribed initial temperature in the problem with nonzero end temperatures. |
| $\thermal{u}_E$ | $\unit{K}$ | Equilibrium temperature | Time-independent temperature profile with the prescribed end values and source. |
| $\thermal{v}$ | $\unit{K}$ | Transient temperature | Difference between the temperature and the equilibrium profile. |
| $\mechanical{v}_0$ | $\unit{m/s}$ | Advection velocity | Constant coefficient of transport in the advection–diffusion example. |
| $L$ | $\unit{m}$ | Rod length | Length of the rod on the interval $0<x<L$. |
| $r$ | $\unit{m}$ | Radial distance | Distance from the center in the radial heat equation of Exercise 2.3.1. |
| $\thermal{T}_1,\thermal{T}_2$ | $\unit{K}$ | Boundary temperatures | Temperatures prescribed at the left and right endpoints of the rod. |
| $\thermal{\alpha},\thermal{\beta}$ | $\unit{K}$ | Endpoint temperatures | Constant temperatures at the left and right ends of the rod in the problem with a source. |

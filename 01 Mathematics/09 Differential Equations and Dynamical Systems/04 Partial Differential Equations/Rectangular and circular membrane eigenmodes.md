---
title: "Rectangular and circular membrane eigenmodes"
---

> [!TLDR]
> Separation of variables gives products of sines on a rectangular membrane and Bessel functions times $\cos m\theta$ or $\sin m\theta$ on a circular membrane. Orthogonality sets the coefficients from the initial data, and the Bessel zeros give the drum's inharmonic frequencies.

## Higher-dimensional PDEs

### Gradient and Laplacian

For a scalar function $u\colon\mathbb{R}^3\to\mathbb{R}$, the gradient is

$$
\nabla u=\begin{bmatrix}\partial u/\partial x\\ \partial u/\partial y\\ \partial u/\partial z\end{bmatrix}
=\begin{bmatrix}u_x\\u_y\\u_z\end{bmatrix}.
$$

The divergence of the gradient is the Laplacian.

$$
\begin{aligned}
\nabla\cdot\nabla u
&=\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\right)
+\frac{\partial}{\partial y}\left(\frac{\partial u}{\partial y}\right)
+\frac{\partial}{\partial z}\left(\frac{\partial u}{\partial z}\right),\\
\nabla^2u
&=\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}
+\frac{\partial^2u}{\partial z^2}.
\end{aligned}
$$

The Laplacian compares the value of $u$ at a point with its average over a small neighborhood. It replaces $u_{xx}$ in the one-dimensional equations.

### Heat equation with constant thermal properties

The equation is $\thermal{u}_t=\thermal{k}\nabla^2\thermal{u}$ in each dimension. In Cartesian coordinates this gives

$$
\begin{aligned}
\text{1D:}\qquad \thermal{u}_t&=\thermal{k}\thermal{u}_{xx},\\
\text{2D:}\qquad \thermal{u}_t&=\thermal{k}(\thermal{u}_{xx}+\thermal{u}_{yy}),\\
\text{3D:}\qquad \thermal{u}_t&=\thermal{k}(\thermal{u}_{xx}+\thermal{u}_{yy}+\thermal{u}_{zz}).
\end{aligned}
$$

At steady state $\partial\thermal{u}/\partial t=0$. With constant thermal properties and no source, the three-dimensional heat equation reduces to Laplace's equation

$$
\nabla^2\thermal{u}
=\thermal{u}_{xx}+\thermal{u}_{yy}+\thermal{u}_{zz}=0.
$$

With a source, the steady state satisfies the Poisson equation, written $-\nabla^2u=f(x,y,z)$ in the convention of the notes.

### Wave equation

The two-dimensional wave equation models the small transverse motion of a membrane under uniform tension.

$$
\frac{\partial^2\mechanical{u}}{\partial t^2}
=\mechanical{c}^{\,2}\left(
\frac{\partial^2\mechanical{u}}{\partial x^2}+
\frac{\partial^2\mechanical{u}}{\partial y^2}\right).
$$

The method below has the same steps for any shape: separate time from space, solve a spatial eigenvalue problem, superpose the modes, and fit the initial data with orthogonality. Only the eigenfunctions change with the shape.

## Vibrating rectangular membrane

### The problem

The membrane occupies $\Omega=[0,L]\times[0,H]$, and all four edges are fixed.

![[Kyle Kabasares - Partial Differential Equations - Rectangular membrane with fixed edges.png|**Fig. 32** Rectangular membrane with the left, right, bottom, and top edges marked.]]

![[Kyle Kabasares - Partial Differential Equations - Rectangular membrane in the final exam review.png|**Fig. 33** The review sketch marks $x=0$, $x=L$, $y=0$, and $y=H$ on the membrane boundary.]]

The PDE and the boundary and initial conditions are

$$
\begin{aligned}
\mechanical{u}_{tt}
&=\mechanical{c}^{\,2}(\mechanical{u}_{xx}+\mechanical{u}_{yy}),&&\text{(R1)}\\
\mechanical{u}(0,y,t)&=\mechanical{u}(L,y,t)=0,&&\text{(R2)}\\
\mechanical{u}(x,0,t)&=\mechanical{u}(x,H,t)=0,&&\text{(R3)}\\
\mechanical{u}(x,y,0)&=\mechanical{\alpha}(x,y),&&\text{(R4)}\\
\mechanical{u}_t(x,y,0)&=\mechanical{\beta}(x,y).&&\text{(R5)}
\end{aligned}
$$

The boundary conditions hold for $t>0$. The initial data are prescribed on the rectangle.

### Separating time from space

Start with $\mechanical{u}(x,y,t)=h(t)\phi(x,y)$ and substitute it into (R1):

$$
\phi h''=\mechanical{c}^{\,2}(\phi_{xx}+\phi_{yy})h.
$$

Divide by $\mechanical{c}^{\,2}h\phi$ and set the two sides equal to the separation constant $-\lambda$.

$$
\frac{h''}{\mechanical{c}^{\,2}h}=\frac{\phi_{xx}+\phi_{yy}}{\phi}=-\lambda.
$$

The time equation is $h''=-\mechanical{c}^{\,2}\lambda h$. Its characteristic roots are $r=\pm i\mechanical{c}\sqrt{\lambda}$, so for $\lambda>0$

$$
h(t)=C_1\cos(\mechanical{c}\sqrt{\lambda}\,t)
+C_2\sin(\mechanical{c}\sqrt{\lambda}\,t).
$$

The two-dimensional spatial eigenvalue problem is

$$
\begin{aligned}
\phi_{xx}+\phi_{yy}&=-\lambda\phi,\\
\phi(0,y)=\phi(L,y)&=0,\qquad 0\le y\le H,\\
\phi(x,0)=\phi(x,H)&=0,\qquad 0\le x\le L.
\end{aligned}
$$

### Separating $x$ from $y$

Separate the spatial variables by writing $\phi(x,y)=X(x)Y(y)$, so that $\mechanical{u}=X(x)Y(y)h(t)$. Substitution gives $X''Y+XY''=-\lambda XY$. Divide by $XY$:

$$
\frac{X''}{X}+\frac{Y''}{Y}=-\lambda,\qquad
\frac{X''}{X}=-\frac{Y''}{Y}-\lambda=-\mu.
$$

The left side depends only on $x$ and the middle only on $y$, so both equal a second constant $-\mu$. The homogeneous edge conditions give two one-dimensional problems:

$$
\begin{aligned}
X''&=-\mu X, & X(0)&=X(L)=0,\\
Y''&=-(\lambda-\mu)Y, & Y(0)&=Y(H)=0.
\end{aligned}
$$

For the $x$ problem with $\mu>0$, $X=C_1\cos(\sqrt{\mu}\,x)+C_2\sin(\sqrt{\mu}\,x)$. The condition $X(0)=0$ gives $C_1=0$, and a nonzero mode needs $\sin(\sqrt{\mu}\,L)=0$. Hence

$$
\mu_n=\left(\frac{n\pi}{L}\right)^2,\qquad
X_n(x)=\sin\left(\frac{n\pi x}{L}\right),\qquad n=1,2,\ldots.
$$

For each $n$, the $y$ problem is again a fixed-end problem with infinitely many eigenvalues. Use a second index $m$:

$$
\lambda_{nm}-\mu_n=\left(\frac{m\pi}{H}\right)^2,\qquad
Y_{m}(y)=\sin\left(\frac{m\pi y}{H}\right),\qquad m=1,2,\ldots.
$$

(The factor is $\sin\bigl(\sqrt{\lambda_{nm}-\mu_n}\,y\bigr)=\sin(m\pi y/H)$; the terms with $(n\pi/L)^2$ cancel inside the square root.) The combined eigenvalues and eigenfunctions are

$$
\lambda_{nm}=\left(\frac{n\pi}{L}\right)^2+\left(\frac{m\pi}{H}\right)^2,\qquad
\phi_{nm}(x,y)=\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi y}{H}\right).
$$

Mode $(n,m)$ vibrates with angular frequency $\mechanical{c}\sqrt{\lambda_{nm}}=\mechanical{c}\sqrt{(n\pi/L)^2+(m\pi/H)^2}$. It has $n-1$ interior nodal lines parallel to the $y$ axis and $m-1$ parallel to the $x$ axis. (The handwritten intermediate time formula drops $\mechanical{c}$ and uses $L$ in both denominators. The spatial eigenvalues give the frequency above.)

```graph3d
bounds: [-6, 5, 6, -5]
bounds3d: [[0, 1], [0, 1], [-1, 1]]
height: 380
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.45, visible: false}}
elements: [
  {type: functiongraph3d, def: ['f(x,y):0.45*sin(2*PI*x)*sin(PI*y)', [0, 1], [0, 1]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 24, stepsV: 16, fixed: true}},
  {type: line3d, def: [[0.5, 0, 0], [0.5, 1, 0]], att: {strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [1, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line3d, def: [[1, 0, 0], [1, 1, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line3d, def: [[1, 1, 0], [0, 1, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line3d, def: [[0, 1, 0], [0, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: text3d, def: [[1.08, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'left', anchorY: 'middle'}},
  {type: text3d, def: [[0, 1.08, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'left', anchorY: 'middle'}},
  {type: text3d, def: [[0.5, 0.5, 0.62], 'nodal line x = 1/2'], att: {fontSize: 14, fixed: true, color: '#d1495b', anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 33a** The mode $(n,m)=(2,1)$ of the square membrane with $L=H=1$: $\phi_{21}=\sin(2\pi x)\sin(\pi y)$ at one instant. The line $x=\tfrac12$ (red) stays at rest while the two halves move in opposite directions. Its frequency is $\mechanical{c}\pi\sqrt5$.

### Superposition

Superpose the separated solutions to obtain the general solution of (R1)–(R3):

$$
\begin{aligned}
\mechanical{u}(x,y,t)
&=\sum_{m=1}^{\infty}\sum_{n=1}^{\infty}
\left[A_{nm}\cos\left(\mechanical{c}\sqrt{\lambda_{nm}}\,t\right)
+B_{nm}\sin\left(\mechanical{c}\sqrt{\lambda_{nm}}\,t\right)\right]\\
&\qquad{}\times\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi y}{H}\right).
\end{aligned}
$$

The initial conditions (R4) and (R5) determine $A_{nm}$ and $B_{nm}$. The first index belongs to $x$ and the second to $y$.

### Coefficients from the initial displacement

At $t=0$,

$$
\mechanical{\alpha}(x,y)=\mechanical{u}(x,y,0)
=\sum_{m=1}^{\infty}\sum_{n=1}^{\infty}A_{nm}
\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi y}{H}\right).
$$

The double series is a sine series in $y$ whose coefficients are sine series in $x$. Project one variable at a time. For each $m$, let $g_m(x)=\sum_{n=1}^{\infty}A_{nm}\sin(n\pi x/L)$. Then $\mechanical{\alpha}(x,y)=\sum_{m=1}^{\infty}g_m(x)\sin(m\pi y/H)$. For fixed $x$, project in $y$ using

$$
\int_0^H\sin\left(\frac{m\pi y}{H}\right)\sin\left(\frac{j\pi y}{H}\right)\,dy
=\begin{cases}H/2,&m=j,\\0,&m\ne j.\end{cases}
$$

It follows that

$$
\sum_{n=1}^{\infty}A_{nm}\sin\left(\frac{n\pi x}{L}\right)
=g_m(x)=\frac{2}{H}\int_0^H\mechanical{\alpha}(x,y)\sin\left(\frac{m\pi y}{H}\right)\,dy.
$$

Now project $g_m(x)$ onto $\sin(n\pi x/L)$ on $[0,L]$: the integral gives $\tfrac L2A_{nm}$, so multiply by $2/L$. This yields

$$
\boxed{A_{nm}=\frac{4}{LH}\int_0^L\int_0^H
\mechanical{\alpha}(x,y)\sin\left(\frac{m\pi y}{H}\right)
\sin\left(\frac{n\pi x}{L}\right)\,dy\,dx.}
$$

The factor $4/(LH)$ is the product of the two one-dimensional normalizations $2/L$ and $2/H$.

### Coefficients from the initial velocity

Differentiate the double series in time. At $t=0$ the terms proportional to $A_{nm}$ vanish and the cosine in each term proportional to $B_{nm}$ is $1$. Thus

$$
\mechanical{\beta}(x,y)=\mechanical{u}_t(x,y,0)
=\sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{nm}\mechanical{c}\sqrt{\lambda_{nm}}\,
\sin\left(\frac{n\pi x}{L}\right)\sin\left(\frac{m\pi y}{H}\right).
$$

This is the same double sine series with coefficients $B_{nm}\mechanical{c}\sqrt{\lambda_{nm}}$. The same two projections give

$$
\boxed{B_{nm}=\frac{4}{LH\mechanical{c}\sqrt{\lambda_{nm}}}
\int_0^L\int_0^H\mechanical{\beta}(x,y)
\sin\left(\frac{m\pi y}{H}\right)\sin\left(\frac{n\pi x}{L}\right)\,dy\,dx.}
$$

## Vibrating circular membrane

### The Laplacian in polar coordinates

The circular geometry suggests polar coordinates $(r,\theta)$, where $x=r\cos\theta$ and $y=r\sin\theta$. In these coordinates the rim is the simple curve $r=a$.

![[Kyle Kabasares - Partial Differential Equations - Polar radius and its Cartesian components.png|**Fig. 34** The radial segment and its Cartesian components $r\cos\theta$ and $r\sin\theta$.]]

To transform the Cartesian Laplacian $\nabla^2u=u_{xx}+u_{yy}$, apply the chain rule to $u$ as a function of $r$ and $\theta$:

$$
\frac{\partial u}{\partial x}
=\frac{\partial u}{\partial r}\frac{\partial r}{\partial x}
+\frac{\partial u}{\partial\theta}\frac{\partial\theta}{\partial x}.
$$

One ingredient is $\partial r/\partial x$. From $r^2=x^2+y^2$, differentiate at fixed $y$:

$$
\frac{\partial}{\partial x}(r^2)
=2r\frac{\partial r}{\partial x}
=2x=2r\cos\theta,
$$

so $\partial r/\partial x=\cos\theta$ for $r>0$. The full derivation is a homework problem (Section 1.5). The polar result for $r>0$ is

$$
\nabla^2u=\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)
+\frac{1}{r^2}\frac{\partial^2u}{\partial\theta^2}
=\frac{\partial^2u}{\partial r^2}+\frac{1}{r}\frac{\partial u}{\partial r}
+\frac{1}{r^2}\frac{\partial^2u}{\partial\theta^2}.
$$

### The problem

The circular membrane obeys $\mechanical{u}_{tt}=\mechanical{c}^{\,2}\nabla^2\mechanical{u}$ for $0\le r<a$ and $-\pi\le\theta\le\pi$:

$$
\mechanical{u}_{tt}=\mechanical{c}^{\,2}\left[
\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial\mechanical{u}}{\partial r}\right)
+\frac{1}{r^2}\frac{\partial^2\mechanical{u}}{\partial\theta^2}\right].
$$

![[Kyle Kabasares - Partial Differential Equations - Circular membrane and rim radius.png|**Fig. 35** The circular membrane extends from the origin to the fixed rim at $r=a$.]]

The rim is fixed, the solution stays bounded at the origin, and its angular dependence is periodic:

$$
\mechanical{u}(a,\theta,t)=0,\qquad
\lvert\mechanical{u}(0,\theta,t)\rvert<\infty.
$$

The initial displacement and velocity are

$$
\mechanical{u}(r,\theta,0)=\mechanical{\alpha}(r,\theta),\qquad
\mechanical{u}_t(r,\theta,0)=\mechanical{\beta}(r,\theta).
$$

The conditions at $r=0$ and in $\theta$ do not come from a physical edge. They express that the polar coordinates describe a smooth disk: the solution must be finite at the center and must take the same value at $\theta=-\pi$ and $\theta=\pi$.

### Separation of variables

Set $\mechanical{u}(r,\theta,t)=\phi(r,\theta)h(t)$. Substitution gives $\phi h''=\mechanical{c}^{\,2}h\nabla^2\phi$. Divide by $\mechanical{c}^{\,2}h\phi$:

$$
\frac{h''}{\mechanical{c}^{\,2}h}=\frac{\nabla^2\phi}{\phi}=-\lambda.
$$

The time equation and its solution for $\lambda>0$ are

$$
h''=-\lambda\mechanical{c}^{\,2}h,\qquad
h(t)=C_1\cos(\mechanical{c}\sqrt{\lambda}\,t)+C_2\sin(\mechanical{c}\sqrt{\lambda}\,t).
$$

The spatial eigenvalue problem is

$$
\nabla^2\phi+\lambda\phi=0,\qquad \phi(a,\theta)=0,
$$

with boundedness at $r=0$ and periodicity in $\theta$. Set $\phi(r,\theta)=f(r)g(\theta)$ on $0<r<a$, $-\pi<\theta<\pi$. The polar Laplacian gives

$$
\frac{g}{r}\frac{d}{dr}(rf')+\frac{f}{r^2}g''+\lambda fg=0.
$$

Divide by $fg$ and multiply by $r^2$:

$$
\frac{r}{f}\frac{d}{dr}(rf')+\frac{g''}{g}+\lambda r^2=0,\qquad
\frac{r}{f}\frac{d}{dr}(rf')+\lambda r^2=-\frac{g''}{g}=\mu.
$$

The derivatives in $r$ are ordinary derivatives because $f$ depends only on $r$. The three ordinary differential equations are

$$
\begin{aligned}
h''&=-\lambda\mechanical{c}^{\,2}h, &&\text{(time)}\\
g''&=-\mu g, &&\text{(angle)}\\
r(rf')'+(\lambda r^2-\mu)f&=0. &&\text{(radius)}
\end{aligned}
$$

The angular conditions are $g(-\pi)=g(\pi)$ and $g'(-\pi)=g'(\pi)$. The rim condition $\phi(a,\theta)=0$ gives $f(a)=0$ for a nonzero angular factor, and $\lvert f(0)\rvert<\infty$ imposes boundedness at the origin.

### The angular problem

For $\mu>0$ the characteristic roots of $g''=-\mu g$ are $\pm i\sqrt{\mu}$, so

$$
g(\theta)=D_1e^{i\sqrt{\mu}\,\theta}+D_2e^{-i\sqrt{\mu}\,\theta}
=C_3\cos(\sqrt{\mu}\,\theta)+C_4\sin(\sqrt{\mu}\,\theta).
$$

This is the ring problem of the heat equation with $L=\pi$. The periodic conditions give $\sqrt{\mu}=m$:

$$
\mu_m=m^2,\qquad g(\theta)=C_3\cos(m\theta)+C_4\sin(m\theta),\qquad m=0,1,2,\ldots.
$$

For $m=0$ only the constant term remains. Each $m\ge1$ has two angular factors, $\cos(m\theta)$ and $\sin(m\theta)$, which differ only by a rotation of the disk.

### The radial problem as a singular Sturm–Liouville problem

For each $m$, the radial problem is

$$
r(rf')'+(\lambda r^2-m^2)f=0,\qquad
f(a)=0,\qquad \lvert f(0)\rvert<\infty.
$$

Divide by $r$ for $0<r\le a$ to obtain the Sturm–Liouville form $(rf')'+\bigl(\lambda r-\tfrac{m^2}{r}\bigr)f=0$, that is, $\mathcal{L}(f)+\lambda\sigma f=0$ with

$$
\mathcal{L}(f)=(rf')'-\frac{m^2}{r}f,\qquad
p(r)=r,\quad q(r)=-\frac{m^2}{r},\quad \sigma(r)=r.
$$

(The compact operator equation on the page keeps $r^2$ in the eigenvalue term. The weight $\sigma=r$ follows from the division by $r$.)

The endpoint $r=0$ is singular: both $p$ and $\sigma$ vanish there, and for $m>0$ the coefficient $q(r)=-m^2/r\to-\infty$ as $r\to0^+$. Boundedness at $r=0$ replaces a regular boundary condition. (The handwritten limit for $q$ omits the negative sign.)

For fixed $m$, the radial eigenfunctions are orthogonal with weight $r$:

$$
\int_0^a f_{mn_1}(r)f_{mn_2}(r)\,r\,dr=0
\qquad\text{for }n_1\ne n_2.
$$

The weight $r$ comes from the area element $dA=r\,dr\,d\theta$: rings at larger radius contain more of the membrane.

### Reduction to Bessel's equation

Expand the radial derivative:

$$
r^2 f''+r f'+(\lambda r^2-m^2)f=0.
$$

The eigenvalue $\lambda$ only sets a length scale, so remove it with $z=\sqrt{\lambda}\,r$ for $\lambda>0$. Then $r=z/\sqrt{\lambda}$ and $dr/dz=1/\sqrt{\lambda}$. Write $F(z)=f(z/\sqrt{\lambda})$ to distinguish the transformed function. The chain rule gives

$$
\frac{dF}{dz}=\frac{df}{dr}\frac{dr}{dz}=\frac{1}{\sqrt{\lambda}}\frac{df}{dr},
\qquad
\frac{d^2F}{dz^2}
=\frac{d^2f}{dr^2}\left(\frac{dr}{dz}\right)^2+\frac{df}{dr}\frac{d^2r}{dz^2}
=\frac{1}{\lambda}\frac{d^2f}{dr^2},
$$

since $r(z)$ is linear. After substitution the radial equation becomes

$$
\frac{z^2}{\lambda}\lambda F''+\frac{z}{\sqrt{\lambda}}\sqrt{\lambda}\,F'
+\left(\lambda\frac{z^2}{\lambda}-m^2\right)F=0.
$$

Canceling the factors of $\lambda$ gives Bessel's differential equation.

$$
\boxed{z^2F''+zF'+(z^2-m^2)F=0.}
$$

In the standard form $F''+a(z)F'+b(z)F=0$, an ordinary point is a point where both coefficients are analytic. A point where a coefficient fails to be analytic is singular. For Bessel's equation,

$$
a(z)=\frac{1}{z},\qquad b(z)=1-\frac{m^2}{z^2},
$$

so $z=0$ is singular for every $m$.

### Bessel functions

Bessel's equation has two standard solutions for each nonnegative integer order $m$. The Bessel function of the first kind, $J_m(z)$, is bounded near $z=0$. The Bessel function of the second kind, $Y_m(z)$, is singular there. The general solution is

$$
F(z)=C_1J_m(z)+C_2Y_m(z).
$$

![[Kyle Kabasares - Partial Differential Equations - First-kind Bessel functions of orders zero and one.png|**Fig. 36** The sketch compares $J_0(z)$, which starts at one, with $J_1(z)$, which starts at zero.]]

![[Kyle Kabasares - Partial Differential Equations - Second-kind Bessel functions of orders zero and one.png|**Fig. 37** The sketch compares the singular behavior near zero and the oscillations of $Y_0(z)$ and $Y_1(z)$.]]

For nonnegative integer $m$ as $z\to 0^+$, the leading behavior is

$$
J_m(z)\sim\begin{cases}
1,&m=0,\\[2pt]
\displaystyle\frac{z^m}{2^m m!},&m>0,
\end{cases}
\qquad
Y_m(z)\sim\begin{cases}
\displaystyle\frac{2}{\pi}\ln z,&m=0,\\[4pt]
\displaystyle-\frac{2^m(m-1)!}{\pi}z^{-m},&m>0.
\end{cases}
$$

For the first orders this gives

$$
\begin{aligned}
J_0(z)&\sim 1, & Y_0(z)&\sim \frac{2}{\pi}\ln z,\\
J_1(z)&\sim \frac{z}{2}, & Y_1(z)&\sim -\frac{2}{\pi}z^{-1},\\
J_2(z)&\sim \frac{z^2}{8}, & Y_2(z)&\sim -\frac{4}{\pi}z^{-2}.
\end{aligned}
$$

Thus $Y_m(z)\to-\infty$ as $z\to0^+$. (The handwritten note marks the divergence with $\pm\infty$.)

For large positive $z$, the leading oscillatory term of $J_m$ is

$$
J_m(z)=\sqrt{\frac{2}{\pi z}}\cos\left(z-\frac{\pi}{4}-\frac{m\pi}{2}\right)
+O(z^{-3/2}).
$$

So $J_m$ behaves like a cosine whose amplitude decays like $z^{-1/2}$, and its zeros become almost evenly spaced by $\pi$.

```graph
bounds: [-0.8, 1.15, 15.6, -0.52]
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
  {type: curve, def: [[0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4,4.5,4.6,4.7,4.8,4.9,5,5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5,7.6,7.7,7.8,7.9,8,8.1,8.2,8.3,8.4,8.5,8.6,8.7,8.8,8.9,9,9.1,9.2,9.3,9.4,9.5,9.6,9.7,9.8,9.9,10,10.1,10.2,10.3,10.4,10.5,10.6,10.7,10.8,10.9,11,11.1,11.2,11.3,11.4,11.5,11.6,11.7,11.8,11.9,12,12.1,12.2,12.3,12.4,12.5,12.6,12.7,12.8,12.9,13,13.1,13.2,13.3,13.4,13.5,13.6,13.7,13.8,13.9,14,14.1,14.2,14.3,14.4,14.5,14.6,14.7,14.8,14.9,15], [1.0000,0.9975,0.9900,0.9776,0.9604,0.9385,0.9120,0.8812,0.8463,0.8075,0.7652,0.7196,0.6711,0.6201,0.5669,0.5118,0.4554,0.3980,0.3400,0.2818,0.2239,0.1666,0.1104,0.0555,0.0025,-0.0484,-0.0968,-0.1424,-0.1850,-0.2243,-0.2601,-0.2921,-0.3202,-0.3443,-0.3643,-0.3801,-0.3918,-0.3992,-0.4026,-0.4018,-0.3971,-0.3887,-0.3766,-0.3610,-0.3423,-0.3205,-0.2961,-0.2693,-0.2404,-0.2097,-0.1776,-0.1443,-0.1103,-0.0758,-0.0412,-0.0068,0.0270,0.0599,0.0917,0.1220,0.1506,0.1773,0.2017,0.2238,0.2433,0.2601,0.2740,0.2851,0.2931,0.2981,0.3001,0.2991,0.2951,0.2882,0.2786,0.2663,0.2516,0.2346,0.2154,0.1944,0.1717,0.1475,0.1222,0.0960,0.0692,0.0419,0.0146,-0.0125,-0.0392,-0.0653,-0.0903,-0.1142,-0.1367,-0.1577,-0.1768,-0.1939,-0.2090,-0.2218,-0.2323,-0.2403,-0.2459,-0.2490,-0.2496,-0.2477,-0.2434,-0.2366,-0.2276,-0.2164,-0.2032,-0.1881,-0.1712,-0.1528,-0.1330,-0.1121,-0.0902,-0.0677,-0.0446,-0.0213,0.0020,0.0250,0.0477,0.0697,0.0908,0.1108,0.1296,0.1469,0.1626,0.1766,0.1887,0.1988,0.2069,0.2129,0.2167,0.2183,0.2177,0.2150,0.2101,0.2032,0.1943,0.1836,0.1711,0.1570,0.1414,0.1245,0.1065,0.0875,0.0679,0.0476,0.0271,0.0064,-0.0142]], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4,4.5,4.6,4.7,4.8,4.9,5,5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5,7.6,7.7,7.8,7.9,8,8.1,8.2,8.3,8.4,8.5,8.6,8.7,8.8,8.9,9,9.1,9.2,9.3,9.4,9.5,9.6,9.7,9.8,9.9,10,10.1,10.2,10.3,10.4,10.5,10.6,10.7,10.8,10.9,11,11.1,11.2,11.3,11.4,11.5,11.6,11.7,11.8,11.9,12,12.1,12.2,12.3,12.4,12.5,12.6,12.7,12.8,12.9,13,13.1,13.2,13.3,13.4,13.5,13.6,13.7,13.8,13.9,14,14.1,14.2,14.3,14.4,14.5,14.6,14.7,14.8,14.9,15], [0.0000,0.0499,0.0995,0.1483,0.1960,0.2423,0.2867,0.3290,0.3688,0.4059,0.4401,0.4709,0.4983,0.5220,0.5419,0.5579,0.5699,0.5778,0.5815,0.5812,0.5767,0.5683,0.5560,0.5399,0.5202,0.4971,0.4708,0.4416,0.4097,0.3754,0.3391,0.3009,0.2613,0.2207,0.1792,0.1374,0.0955,0.0538,0.0128,-0.0272,-0.0660,-0.1033,-0.1386,-0.1719,-0.2028,-0.2311,-0.2566,-0.2791,-0.2985,-0.3147,-0.3276,-0.3371,-0.3432,-0.3460,-0.3453,-0.3414,-0.3343,-0.3241,-0.3110,-0.2951,-0.2767,-0.2559,-0.2329,-0.2081,-0.1816,-0.1538,-0.1250,-0.0953,-0.0652,-0.0349,-0.0047,0.0252,0.0543,0.0826,0.1096,0.1352,0.1592,0.1813,0.2014,0.2192,0.2346,0.2476,0.2580,0.2657,0.2708,0.2731,0.2728,0.2697,0.2641,0.2559,0.2453,0.2324,0.2174,0.2004,0.1816,0.1613,0.1395,0.1166,0.0928,0.0684,0.0435,0.0184,-0.0066,-0.0313,-0.0555,-0.0789,-0.1012,-0.1224,-0.1422,-0.1603,-0.1768,-0.1913,-0.2039,-0.2143,-0.2225,-0.2284,-0.2320,-0.2333,-0.2323,-0.2290,-0.2234,-0.2157,-0.2060,-0.1943,-0.1807,-0.1655,-0.1487,-0.1307,-0.1114,-0.0912,-0.0703,-0.0489,-0.0271,-0.0052,0.0166,0.0380,0.0590,0.0791,0.0984,0.1165,0.1334,0.1488,0.1626,0.1747,0.1850,0.1934,0.1999,0.2043,0.2066,0.2069,0.2051]], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: curve, def: [[0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4,4.5,4.6,4.7,4.8,4.9,5,5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5,7.6,7.7,7.8,7.9,8,8.1,8.2,8.3,8.4,8.5,8.6,8.7,8.8,8.9,9,9.1,9.2,9.3,9.4,9.5,9.6,9.7,9.8,9.9,10,10.1,10.2,10.3,10.4,10.5,10.6,10.7,10.8,10.9,11,11.1,11.2,11.3,11.4,11.5,11.6,11.7,11.8,11.9,12,12.1,12.2,12.3,12.4,12.5,12.6,12.7,12.8,12.9,13,13.1,13.2,13.3,13.4,13.5,13.6,13.7,13.8,13.9,14,14.1,14.2,14.3,14.4,14.5,14.6,14.7,14.8,14.9,15], [0.0000,0.0012,0.0050,0.0112,0.0197,0.0306,0.0437,0.0588,0.0758,0.0946,0.1149,0.1366,0.1593,0.1830,0.2074,0.2321,0.2570,0.2817,0.3061,0.3299,0.3528,0.3746,0.3951,0.4139,0.4310,0.4461,0.4590,0.4696,0.4777,0.4832,0.4861,0.4862,0.4835,0.4780,0.4697,0.4586,0.4448,0.4283,0.4093,0.3879,0.3641,0.3383,0.3105,0.2811,0.2501,0.2178,0.1846,0.1506,0.1161,0.0813,0.0466,0.0121,-0.0217,-0.0547,-0.0867,-0.1173,-0.1464,-0.1737,-0.1990,-0.2221,-0.2429,-0.2612,-0.2769,-0.2899,-0.3001,-0.3074,-0.3119,-0.3135,-0.3123,-0.3082,-0.3014,-0.2920,-0.2800,-0.2656,-0.2490,-0.2303,-0.2097,-0.1875,-0.1638,-0.1389,-0.1130,-0.0864,-0.0593,-0.0320,-0.0047,0.0223,0.0488,0.0745,0.0993,0.1228,0.1448,0.1653,0.1840,0.2008,0.2154,0.2279,0.2380,0.2458,0.2512,0.2542,0.2546,0.2527,0.2483,0.2416,0.2327,0.2216,0.2085,0.1936,0.1769,0.1586,0.1390,0.1183,0.0966,0.0741,0.0512,0.0279,0.0046,-0.0185,-0.0413,-0.0635,-0.0849,-0.1053,-0.1245,-0.1424,-0.1587,-0.1734,-0.1862,-0.1972,-0.2061,-0.2130,-0.2177,-0.2203,-0.2208,-0.2191,-0.2152,-0.2094,-0.2015,-0.1917,-0.1801,-0.1668,-0.1520,-0.1358,-0.1185,-0.1001,-0.0808,-0.0609,-0.0405,-0.0199,0.0008,0.0214,0.0416]], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: point, def: [2.4048, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [5.5201, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [3.8317, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: text, def: [9, 0.95, 'blue dots: z₀₁ ≈ 2.405, z₀₂ ≈ 5.520'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [9, 0.83, 'orange dot: z₁₁ ≈ 3.832'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51'}},
  {type: text, def: [0.3, 1.03, 'J₀'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [1.9, 0.66, 'J₁'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#e76f51'}},
  {type: text, def: [3.05, 0.53, 'J₂'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#2a9d8f'}},
  {type: text, def: [15.3, -0.04, 'z'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}}
]
```

**Fig. 37a** The Bessel functions $J_0$, $J_1$, and $J_2$ on $0\le z\le15$. Only $J_0$ is nonzero at the origin. The marked zeros $z_{01}\approx2.405$, $z_{11}\approx3.832$, and $z_{02}\approx5.520$ set the three lowest drum frequencies (Fig. 37b). The oscillations decay like $z^{-1/2}$.

### Eigenvalues from the Bessel zeros

Returning to $z=\sqrt{\lambda}\,r$, the radial solution is

$$
f(r)=C_1J_m(\sqrt{\lambda}\,r)+C_2Y_m(\sqrt{\lambda}\,r).
$$

Boundedness at the origin requires $C_2=0$, because $Y_m$ diverges there. The fixed rim then gives

$$
C_1J_m(\sqrt{\lambda}\,a)=0.
$$

The choice $C_1=0$ gives the zero function. A nonzero eigenfunction therefore requires $\sqrt{\lambda}\,a$ to be a positive zero of $J_m$. Let $z_{mn}$ be the $n$th positive zero of $J_m$. There are infinitely many eigenvalues for each $m$:

$$
\boxed{\lambda_{mn}=\left(\frac{z_{mn}}{a}\right)^2,\qquad
f_{mn}(r)=J_m(\sqrt{\lambda_{mn}}\,r)=J_m\left(\frac{z_{mn}r}{a}\right),}
\qquad m=0,1,2,\ldots,\quad n=1,2,\ldots.
$$

For example, $z_{01}\approx 2.405$, so when $a=1$, $\lambda_{01}\approx (2.405)^2\approx5.78$. Tables of the zeros are in the handbook by Abramowitz and Stegun.

The radial factor $J_m(z_{mn}r/a)$ has $n-1$ zeros inside the disk. Mode $(m,n)$ therefore has $n-1$ nodal circles and $m$ nodal diameters.

### Fourier–Bessel series

For fixed $m$, the functions $J_m(\sqrt{\lambda_{mn}}\,r)$ are orthogonal with weight $r$:

$$
\int_0^a J_m(\sqrt{\lambda_{mp}}\,r)J_m(\sqrt{\lambda_{mq}}\,r)\,r\,dr
=0,\qquad p\ne q.
$$

They form a complete set for the radial expansion at fixed $m$. The generalized Fourier expansion of a radial function $\alpha(r)$ is called a Fourier–Bessel series:

$$
\alpha(r)=\sum_{n=1}^{\infty}a_nJ_m(\sqrt{\lambda_{mn}}\,r).
$$

(The final handwritten formula appears to use $J_n$. The fixed order gives $J_m$.) To find $a_n$, multiply the expansion by $J_m(\sqrt{\lambda_{mp}}\,r)$ and integrate with weight $r$:

$$
\int_0^a\alpha(r)J_m(\sqrt{\lambda_{mp}}\,r)\,r\,dr
=\sum_{n=1}^{\infty}a_n\int_0^a
J_m(\sqrt{\lambda_{mn}}\,r)J_m(\sqrt{\lambda_{mp}}\,r)\,r\,dr.
$$

Orthogonality makes the integrals with $n\ne p$ zero. Relabel the surviving index as $n$ and divide by the squared norm:

$$
\boxed{a_n=\frac{\displaystyle\int_0^a\alpha(r)J_m(\sqrt{\lambda_{mn}}\,r)\,r\,dr}
{\displaystyle\int_0^a J_m^2(\sqrt{\lambda_{mn}}\,r)\,r\,dr}.}
$$

The squared norm has a closed form:

$$
\int_0^aJ_m^2\left(\frac{z_{mn}r}{a}\right)r\,dr=\frac{a^2}{2}J_{m+1}^2(z_{mn}).
$$

### Solution for a membrane released from rest

The separated solutions combine one factor from each group:

$$
J_m(\sqrt{\lambda_{mn}}\,r),\qquad
\{\cos(m\theta),\sin(m\theta)\},\qquad
\{\cos(\mechanical{c}\sqrt{\lambda_{mn}}\,t),
\ \sin(\mechanical{c}\sqrt{\lambda_{mn}}\,t)\}.
$$

For simplicity set $\mechanical{\beta}(r,\theta)=\mechanical{u}_t(r,\theta,0)=0$. Each time factor then satisfies $h'(0)=0$. In $h(t)=C_1\cos(\mechanical{c}\sqrt{\lambda}\,t)+C_2\sin(\mechanical{c}\sqrt{\lambda}\,t)$ the initial derivative is $h'(0)=C_2\mechanical{c}\sqrt{\lambda}$, so $C_2=0$. Superposition gives

$$
\begin{aligned}
\mechanical{u}(r,\theta,t)
&=\sum_{m=0}^{\infty}\sum_{n=1}^{\infty}A_{mn}
J_m(\sqrt{\lambda_{mn}}\,r)\cos(m\theta)\cos(\mechanical{c}\sqrt{\lambda_{mn}}\,t)\\
&\quad+\sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{mn}
J_m(\sqrt{\lambda_{mn}}\,r)\sin(m\theta)\cos(\mechanical{c}\sqrt{\lambda_{mn}}\,t).
\end{aligned}
\tag{C1}
$$

The sine sum starts at $m=1$, because $\sin(0\cdot\theta)=0$. (The handwritten sine sum starts at $m=0$.)

**General statement.** The eigenfunctions of $\nabla^2\phi+\lambda\phi=0$ with $\phi(a,\theta)=0$ can be chosen to form a complete orthogonal set on the disk $D$. Write $\phi_\lambda$ for a basis eigenfunction with eigenvalue $\lambda$; if an eigenvalue has more than one basis function, include each separately. Then

$$
\mechanical{\alpha}(r,\theta)=\sum_\lambda A_\lambda\phi_\lambda(r,\theta),
\qquad
A_\lambda=\frac{\displaystyle\iint_D\mechanical{\alpha}(r,\theta)\phi_\lambda(r,\theta)\,dA}
{\displaystyle\iint_D\phi_\lambda^2(r,\theta)\,dA},
\qquad
\mechanical{u}(r,\theta,t)
=\sum_\lambda A_\lambda\cos(\mechanical{c}\sqrt{\lambda}\,t)\phi_\lambda(r,\theta),
$$

with $dA=r\,dr\,d\theta$, $0\le r\le a$, and $-\pi\le\theta\le\pi$.

### Coefficients: angular projection, then radial projection

At $t=0$, group (C1) by angular mode:

$$
\mechanical{\alpha}(r,\theta)
=\sum_{m=0}^{\infty}k_m(r)\cos(m\theta)
+\sum_{m=1}^{\infty}h_m(r)\sin(m\theta),
$$

where

$$
k_m(r)=\sum_{n=1}^{\infty}A_{mn}J_m(\sqrt{\lambda_{mn}}\,r),\qquad
h_m(r)=\sum_{n=1}^{\infty}B_{mn}J_m(\sqrt{\lambda_{mn}}\,r).
$$

**Angular projection.** Multiply by $\sin(q\theta)$ and integrate over $[-\pi,\pi]$, for an integer $q\ge 1$. All cosine terms vanish by parity, and only the sine term with $m=q$ survives. The squared sine has integral

$$
\int_{-\pi}^{\pi}\sin^2(m\theta)\,d\theta
=\int_0^\pi(1-\cos(2m\theta))\,d\theta
=\left[\theta-\frac{\sin(2m\theta)}{2m}\right]_0^\pi=\pi
$$

for integer $m\ge 1$. Hence

$$
\sum_{n=1}^{\infty}B_{mn}J_m(\sqrt{\lambda_{mn}}\,r)=h_m(r)=\frac{1}{\pi}\int_{-\pi}^{\pi}\mechanical{\alpha}(r,\theta)\sin(m\theta)\,d\theta.
$$

Angular projection fixes $m$ and leaves a Fourier–Bessel series in $n$. In the same way, $k_m(r)=\frac1\pi\int_{-\pi}^{\pi}\mechanical{\alpha}\cos(m\theta)\,d\theta$ for $m\ge1$, and $k_0(r)=\frac1{2\pi}\int_{-\pi}^{\pi}\mechanical{\alpha}\,d\theta$, because $\int_{-\pi}^{\pi}1\,d\theta=2\pi$.

**Radial projection.** Apply the Fourier–Bessel formula to $k_m$ and $h_m$. Combining both projections gives the full coefficients:

$$
\begin{aligned}
A_{0n}&=\frac{\displaystyle\iint_D\mechanical{\alpha}\,J_0(\sqrt{\lambda_{0n}}\,r)\,dA}{\displaystyle2\pi\int_0^aJ_0^2(\sqrt{\lambda_{0n}}\,r)\,r\,dr},\\
A_{mn}&=\frac{\displaystyle\iint_D\mechanical{\alpha}\,J_m(\sqrt{\lambda_{mn}}\,r)\cos(m\theta)\,dA}{\displaystyle\pi\int_0^aJ_m^2(\sqrt{\lambda_{mn}}\,r)\,r\,dr},\qquad m\ge1,\\
B_{mn}&=\frac{\displaystyle\iint_D\mechanical{\alpha}\,J_m(\sqrt{\lambda_{mn}}\,r)\sin(m\theta)\,dA}{\displaystyle\pi\int_0^aJ_m^2(\sqrt{\lambda_{mn}}\,r)\,r\,dr},\qquad m\ge1,
\end{aligned}
$$

with $\int_0^aJ_m^2(\sqrt{\lambda_{mn}}\,r)\,r\,dr=\tfrac{a^2}{2}J_{m+1}^2(z_{mn})$. Each denominator is the squared norm $\iint_D\phi_\lambda^2\,dA$ of the general statement. If the initial velocity is not zero, add the terms with $\sin(\mechanical{c}\sqrt{\lambda_{mn}}\,t)$; their coefficients follow from $\mechanical{\beta}$ in the same way, divided by $\mechanical{c}\sqrt{\lambda_{mn}}$.

### Why a drum sounds different from a string

Mode $(m,n)$ vibrates with angular frequency $\mechanical{\omega}_{mn}=\mechanical{c}\sqrt{\lambda_{mn}}=\mechanical{c}z_{mn}/a$. The frequency ratios to the fundamental are the ratios of Bessel zeros:

| Mode $(m,n)$ | $(0,1)$ | $(1,1)$ | $(2,1)$ | $(0,2)$ | $(3,1)$ | $(1,2)$ |
| --- | --- | --- | --- | --- | --- | --- |
| $z_{mn}$ | $2.405$ | $3.832$ | $5.136$ | $5.520$ | $6.380$ | $7.016$ |
| $\mechanical{\omega}_{mn}/\mechanical{\omega}_{01}$ | $1$ | $1.59$ | $2.14$ | $2.30$ | $2.65$ | $2.92$ |

For a string the ratios are the integers $1,2,3,\ldots$, so all overtones repeat with the period of the fundamental and the sound has a clear pitch. The drum's ratios are not integers, so the overtones do not fit one common period. This is why a drum sounds inharmonic.

```graph3d
bounds: [-9, 3.75, 9, -3.75]
bounds3d: [[-3.6, 3.6], [-1.2, 1.2], [-0.7, 0.7]]
height: 300
width: 720
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 3.1416, visible: false}}
  el: {slider: {start: 0.5, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):-2.5+u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):0.5*(1.000000000+u*u*(-1.445797023+u*u*(0.522582258+u*u*(-0.083949764+u*u*(0.007585895+u*u*(-0.000438707+u*u*(0.000017619+u*u*(-0.000000520+u*u*(0.000000012+u*u*(-0.000000000+u*u*(0.000000000+u*u*(-0.000000000+u*u*(0.000000000+u*u*(-0.000000000000))))))))))))))', [0, 1], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 8, stepsV: 24, fixed: true}},
  {type: parametricsurface3d, def: ['f(u,v):0+u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):0.5*u*(1.915853000+u*u*(-3.516062242+u*u*(2.150946809+u*u*(-0.657919550+u*u*(0.120744446+u*u*(-0.014773054+u*u*(0.001291057+u*u*(-0.000084622+u*u*(0.000004314+u*u*(-0.000000176+u*u*(0.000000006+u*u*(-0.000000000+u*u*(0.000000000+u*u*(-0.000000000000))))))))))))))*cos(v)', [0, 1], [0, 6.2832]], att: {strokeColor: '#e76f51', strokeWidth: 0.8, stepsU: 8, stepsV: 24, fixed: true}},
  {type: parametricsurface3d, def: ['f(u,v):2.5+u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):0.5*(1.000000000+u*u*(-7.617815282+u*u*(14.507777416+u*u*(-12.279729833+u*u*(5.846544599+u*u*(-1.781515871+u*u*(0.376979412+u*u*(-0.058607337+u*u*(0.006975935+u*u*(-0.000656067+u*u*(0.000049978+u*u*(-0.000003146+u*u*(0.000000166+u*u*(-0.000000007503))))))))))))))', [0, 1], [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 0.8, stepsU: 8, stepsV: 24, fixed: true}},
  {type: line3d, def: [[0, -1, 0], [0, 1, 0]], att: {strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):2.5+0.43566*cos(t)', 'f(t):0.43566*sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: curve3d, def: ['f(t):-2.5+cos(t)', 'f(t):sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: curve3d, def: ['f(t):0+cos(t)', 'f(t):sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: curve3d, def: ['f(t):2.5+cos(t)', 'f(t):sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: text3d, def: [[-2.5, 0, 0.75], '(0,1)'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: text3d, def: [[0, 0, 0.75], '(1,1)'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: text3d, def: [[2.5, 0, 0.75], '(0,2)'], att: {fontSize: 15, fixed: true, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 37b** The three lowest modes of a circular membrane with $a=1$ at one instant: $(0,1)$ with $J_0(2.405r)$, $(1,1)$ with $J_1(3.832r)\cos\theta$, and $(0,2)$ with $J_0(5.520r)$. Red lines are nodal lines: the diameter $\theta=\pm\pi/2$ of mode $(1,1)$ and the circle $r=z_{01}/z_{02}\approx0.436$ of mode $(0,2)$.

```manim
const { Text, ParametricFunction, FadeIn, Create, ValueTracker, linear } = manim;

// Disk modes u = J_m(z r) cos(m theta) cos(z t) with a = c = 1, drawn as oblique wireframes.
const J = (m, x) => {
  let s = 0, term = Math.pow(x / 2, m);
  for (let k = 1; k <= m; k++) term /= k;
  for (let k = 0; k < 30; k++) { s += term; term *= -(x * x / 4) / ((k + 1) * (k + 1 + m)); }
  return s;
};
const modes = [
  { m: 0, z: 2.404826, cx: -4.4, name: '(0,1)   ω = 2.405 c/a' },
  { m: 1, z: 3.831706, cx: 0, name: '(1,1)   ω = 3.832 c/a' },
  { m: 0, z: 5.520078, cx: 4.4, name: '(0,2)   ω = 5.520 c/a' },
];
const R = 1.9, cy = -0.6, tilt = 0.38, amp = 0.9;
const P = (md, r, th, ph) => {
  const w = J(md.m, md.z * r) * Math.cos(md.m * th) * Math.cos(ph);
  return [md.cx + R * r * Math.cos(th), cy + tilt * R * r * Math.sin(th) + amp * w, 0];
};
const wire = (md, ph) => {
  const curves = [];
  for (let i = 1; i <= 6; i++) {
    const r = i / 6;
    curves.push(new ParametricFunction({ func: (th) => P(md, r, th, ph), tRange: [0, 2 * Math.PI], numSamples: 48, color: i === 6 ? '#bbbbbb' : '#58c4dd', strokeWidth: i === 6 ? 2.5 : 1.5 }));
  }
  for (let j = 0; j < 12; j++) {
    const th = (2 * Math.PI * j) / 12;
    curves.push(new ParametricFunction({ func: (r) => P(md, r, th, ph), tRange: [0, 1], numSamples: 20, color: '#58c4dd', strokeWidth: 1.5 }));
  }
  return curves;
};
// Nodal sets stay at rest: the diameter theta = +-pi/2 of (1,1) and the circle r = 2.405/5.520 of (0,2).
const nodal = [
  new ParametricFunction({ func: (s) => [0, cy + tilt * R * s, 0], tRange: [-1, 1], numSamples: 2, color: '#fc6255', strokeWidth: 4 }),
  new ParametricFunction({ func: (th) => [4.4 + R * 0.43566 * Math.cos(th), cy + tilt * R * 0.43566 * Math.sin(th), 0], tRange: [0, 2 * Math.PI], numSamples: 48, color: '#fc6255', strokeWidth: 4 }),
];
const labels = modes.map((md) => new Text({ text: md.name, fontSize: 22 }).moveTo([md.cx, 2.2, 0]));
const title = new Text({ text: 'circular membrane modes   (red: nodal lines at rest)', fontSize: 26 }).moveTo([0, 3.3, 0]);

const tr = new ValueTracker(0);
let parts = modes.flatMap((md) => wire(md, 0));
scene.add(...parts);
await scene.play(new FadeIn(title), ...labels.map((l) => new FadeIn(l)), ...nodal.map((n) => new Create(n)));
const redraw = () => {
  const t = tr.getValue();
  scene.remove(...parts);
  parts = modes.flatMap((md) => wire(md, md.z * t));
  scene.add(...parts);
  scene.remove(...nodal);
  scene.add(...nodal);
};
title.addUpdater(redraw);
await scene.play(tr.animateTo(2 * Math.PI * 2 / 2.404826, { duration: 14, rateFunc: linear }));
title.clearUpdaters();
await scene.wait(1);
```

**Fig. 37c** The modes $(0,1)$, $(1,1)$, and $(0,2)$ of a circular membrane with $a=\mechanical{c}=1$, each oscillating as $J_m(z_{mn}r)\cos(m\theta)\cos(z_{mn}t)$ for two periods of the fundamental. The red nodal diameter of $(1,1)$ and nodal circle of $(0,2)$ stay at rest. The three modes run at the non-integer frequency ratios $1:1.59:2.30$, so they get out of step.

## Quarter membrane

![[Kyle Kabasares - Partial Differential Equations - Quarter membrane with fixed radial edges.png|**Fig. 38** A quarter disk bounded by the rim $r=a$ and radial edges at $\theta=0$ and $\theta=\pi/2$.]]

For a quarter disk with fixed radial edges, the angular conditions are no longer periodic. They are $g(0)=0$ and $g(\pi/2)=0$. The angular equation $g''=-\mu g$ is then a fixed-end problem on an interval of length $\pi/2$:

- $g(0)=0$ removes the cosine, so $g=\sin(\sqrt{\mu}\,\theta)$.
- $g(\pi/2)=0$ requires $\sqrt{\mu}\,\pi/2=k\pi$, so $\sqrt{\mu}=2k$ for $k=1,2,\ldots$.

Thus

$$
g_k(\theta)=\sin(2k\theta),\qquad \mu_k=(2k)^2,\qquad k=1,2,\ldots.
$$

The radial problem is unchanged except that the order is now $2k$. The radial factor is $J_{2k}(z_{2k,n}r/a)$, with eigenvalue $\lambda=(z_{2k,n}/a)^2$. The lowest mode of the quarter disk uses $J_2$, and its frequency is $\mechanical{c}z_{21}/a\approx5.136\,\mechanical{c}/a$, more than twice the fundamental of the full disk.

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{u}$ | $\unit{m}$ | Membrane displacement | Transverse displacement of the membrane as a function of position and time. |
| $\thermal{u}$ | $\unit{K}$ | Temperature | Temperature in the multidimensional heat equation. |
| $\thermal{k}$ | $\unit{m^2/s}$ | Thermal diffusivity | Ratio of conductivity to volumetric heat capacity. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Wave speed | Constant propagation speed in the membrane wave equation. |
| $L$, $H$ | $\unit{m}$ | Rectangular membrane dimensions | Length in the $x$ direction and height in the $y$ direction. |
| $\mechanical{\alpha}$ | $\unit{m}$ | Initial membrane displacement | Transverse displacement of the membrane at $t=0$. |
| $\mechanical{\beta}$ | $\unit{m\,s^{-1}}$ | Initial membrane velocity | Transverse velocity of the membrane at $t=0$. |
| $r$, $a$ | $\unit{m}$ | Radial distance and membrane radius | Distance from the center and its value at the fixed rim. |
| $\mechanical{\omega}_{mn}$ | $\unit{rad\,s^{-1}}$ | Mode angular frequency | Angular frequency $\mechanical{c}z_{mn}/a$ of the circular membrane mode $(m,n)$. |

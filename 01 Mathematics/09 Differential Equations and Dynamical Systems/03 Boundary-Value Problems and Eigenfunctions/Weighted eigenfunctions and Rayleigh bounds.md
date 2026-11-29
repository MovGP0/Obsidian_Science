---
title: "Weighted eigenfunctions and Rayleigh bounds"
---

> [!TLDR]
> Nonuniform strings and rods lead to Sturm–Liouville problems whose eigenfunctions are orthogonal with a weight. The Rayleigh quotient gives each eigenvalue from its eigenfunction, and any trial function gives an upper bound for the lowest eigenvalue.

A uniform string has sine modes and eigenvalues $(n\pi/L)^2$ that can be written down exactly. A string with variable density, or a rod with variable conductivity, usually has no closed-form modes. This note shows what can still be said: the modes are orthogonal with a weight, all the general properties of the uniform case remain true, and the lowest eigenvalue (the fundamental frequency) can be bounded from above and below without solving the equation. The key tool is the Rayleigh quotient, an energy ratio that is smallest for the true lowest mode.

## The regular Sturm–Liouville problem

The regular Sturm–Liouville problem on $[a,b]$ is

$$
\frac{d}{dx}\left[p(x)\frac{d\phi}{dx}\right]+q(x)\phi+\lambda\sigma(x)\phi=0,
\tag{1a}
$$

with the separated boundary conditions

$$
\begin{aligned}
\beta_1\phi(a)+\beta_2\phi'(a)&=0, &&\text{(1b)}\\
\beta_3\phi(b)+\beta_4\phi'(b)&=0. &&\text{(1c)}
\end{aligned}
$$

The $\beta_i$ are real coefficients (not both zero at each end). The functions $p$, $q$, and $\sigma$ are real and continuous, and $p(x)>0$ and $\sigma(x)>0$ for all $x\in[a,b]$, including the endpoints. The function $\sigma$ is the weight. The same problem is also treated in [[The wave equation on a line and a finite string#Sturm–Liouville eigenvalue problems|the wave-equation note]] and, with $r$ for the weight, in [[Fourier convergence and Sturm–Liouville examples]].

### Examples

- **Uniform string or rod.** The simplest case is $\phi''+\lambda\phi=0$, with $p=1$, $q=0$, and $\sigma=1$.
- **Heat flow in a nonuniform rod.** The spatial equation is

  $$
  (\thermal{k}_0\phi')'+\alpha\phi+\lambda\thermal{c}\mechanical{\rho}\phi=0,
  $$

  so $p=\thermal{k}_0$, $q=\alpha$, and $\sigma=\thermal{c}\mechanical{\rho}$. The heat capacity per volume is the weight.
- **Nonuniform string with a load.** A string with tension $\mechanical{T}_0$, density $\mechanical{\rho}_0(x)$, and a load per unit length $\mechanical{Q}=\alpha(x)\mechanical{u}$ proportional to its displacement (Exercise 4.4.2) obeys

  $$
  \mechanical{\rho}_0(x)\mechanical{u}_{tt}
  =\mechanical{T}_0\mechanical{u}_{xx}+\alpha(x)\mechanical{u}.
  $$

  Set $\mechanical{u}(x,t)=X(x)h(t)$ and divide by $\mechanical{\rho}_0(x)X(x)h(t)$:

  $$
  \frac{h''(t)}{h(t)}
  =\frac{\mechanical{T}_0}{\mechanical{\rho}_0(x)}\frac{X''(x)}{X(x)}+\frac{\alpha(x)}{\mechanical{\rho}_0(x)}
  =-\lambda.
  $$

  The left side depends only on $t$ and the middle only on $x$, so both equal a constant $-\lambda$. The temporal equation is $h''=-\lambda h$. Multiplying the spatial equation by $\mechanical{\rho}_0(x)X(x)$ gives

  $$
  \mechanical{T}_0 X''+\alpha(x)X
  +\lambda\mechanical{\rho}_0(x)X=0,
  $$

  a Sturm–Liouville equation with $p=\mechanical{T}_0$, $q=\alpha(x)$, and $\sigma=\mechanical{\rho}_0(x)$. The density is the weight.

## Self-adjointness and orthogonality

### The operator

Define the linear differential operator

$$
\mathcal{L}(y)=\frac{d}{dx}\left(p(x)\frac{dy}{dx}\right)+q(x)y(x).
\tag{2}
$$

With this notation, Eq. (1a) becomes

$$
\mathcal{L}(\phi)+\lambda\sigma(x)\phi=0,\qquad a\le x\le b,
\tag{3}
$$

where $\lambda$ is the eigenvalue and $\phi(x)$ is the associated eigenfunction. The operator is linear: $\mathcal{L}(C_1\phi_1+C_2\phi_2)=C_1\mathcal{L}(\phi_1)+C_2\mathcal{L}(\phi_2)$.

### Lagrange's identity and Green's formula

For sufficiently smooth functions $u$ and $v$,

$$
u\mathcal{L}(v)-v\mathcal{L}(u)
=\frac{d}{dx}\left[p(x)\left(u\frac{dv}{dx}-v\frac{du}{dx}\right)\right].
$$

**Derivation.** In $u\mathcal{L}(v)-v\mathcal{L}(u)$ the two terms with $q$ cancel. The product rule gives

$$
(upv')'=u'pv'+u(pv')',\qquad
(vpu')'=v'pu'+v(pu')'.
$$

Then

$$
\begin{aligned}
u\mathcal{L}(v)-v\mathcal{L}(u)
&=u(pv')'-v(pu')'\\
&=(upv')'-u'pv'-(vpu')'+v'pu'\\
&=\frac{d}{dx}\bigl[p(x)(uv'-vu')\bigr].
\end{aligned}
$$

The terms $u'pv'$ and $v'pu'$ cancel. This is the reason for writing the equation in the form $(p\phi')'$.

Integrate the identity over $[a,b]$ (for $u,v$ with continuous first derivatives) to get **Green's formula**:

$$
\int_a^b\bigl[u\mathcal{L}(v)-v\mathcal{L}(u)\bigr]\,dx
=\bigl[p(x)(uv'-vu')\bigr]_a^b.
$$

For $p=1$ and $q=0$, $\mathcal{L}(u)=u''$ and

$$
\int_a^b(uv''-vu'')\,dx=[uv'-vu']_a^b.
$$

### Self-adjointness

If $u$ and $v$ satisfy the same homogeneous separated boundary conditions, the boundary term vanishes and

$$
\boxed{\int_a^b\bigl[u\mathcal{L}(v)-v\mathcal{L}(u)\bigr]\,dx=0.}
\tag{6}
$$

An operator with this property is called self-adjoint. It is the function analogue of a symmetric matrix, for which $\mathbf u\cdot A\mathbf v=\mathbf v\cdot A\mathbf u$.

**Example.** Take a Dirichlet condition at $a$ and a Robin condition at $b$:

$$
\begin{aligned}
u(a)&=0, & v(a)&=0,\\
u'(b)+\beta u(b)&=0, & v'(b)+\beta v(b)&=0.
\end{aligned}
$$

By Green's formula,

$$
\begin{aligned}
\int_a^b\bigl[u\mathcal{L}(v)-v\mathcal{L}(u)\bigr]\,dx
&=[p(uv'-vu')]_a^b\\
&=p(b)\bigl[u(b)v'(b)-v(b)u'(b)\bigr]\\
&\quad-p(a)\bigl[u(a)v'(a)-v(a)u'(a)\bigr].
\end{aligned}
$$

The contribution at $a$ vanishes since $u(a)=v(a)=0$. At $b$, substitute $u'(b)=-\beta u(b)$ and $v'(b)=-\beta v(b)$:

$$
p(b)\bigl[-\beta u(b)v(b)+\beta v(b)u(b)\bigr]=0.
$$

### Orthogonal eigenfunctions

Eigenfunctions $\phi_n$ and $\phi_m$ for distinct eigenvalues $\lambda_n\ne\lambda_m$ are orthogonal with weight $\sigma(x)$. Both satisfy the same homogeneous boundary conditions, and

$$
\begin{aligned}
\mathcal{L}(\phi_n)+\lambda_n\sigma(x)\phi_n&=0, &&\text{(7)}\\
\mathcal{L}(\phi_m)+\lambda_m\sigma(x)\phi_m&=0. &&\text{(8)}
\end{aligned}
$$

Put $u=\phi_n$ and $v=\phi_m$ in Eq. (6). Replace $\mathcal{L}(\phi_m)=-\lambda_m\sigma\phi_m$ and $\mathcal{L}(\phi_n)=-\lambda_n\sigma\phi_n$:

$$
0=\int_a^b\bigl[\phi_n\mathcal{L}(\phi_m)-\phi_m\mathcal{L}(\phi_n)\bigr]\,dx
=(\lambda_n-\lambda_m)\int_a^b \sigma(x)\phi_n(x)\phi_m(x)\,dx.
$$

Since $\lambda_n\ne\lambda_m$,

$$
\int_a^b\phi_n(x)\phi_m(x)\sigma(x)\,dx=0.
$$

The weight appears because the eigenvalue multiplies $\sigma\phi$ in the equation.

### A fourth-order operator

The same idea works for higher-order operators. For $\mathcal{L}=d^4/dx^4$ (the beam operator), the fourth-order Lagrange identity is

$$
u\mathcal{L}(v)-v\mathcal{L}(u)
=uv^{(4)}-vu^{(4)}
=\frac{d}{dx}\bigl[uv^{(3)}-vu^{(3)}-u'v''+v'u''\bigr].
$$

The product rule verifies the equality:

$$
\begin{aligned}
\frac{d}{dx}\bigl[uv^{(3)}-vu^{(3)}-u'v''+v'u''\bigr]
&=u'v^{(3)}+uv^{(4)}-v'u^{(3)}-vu^{(4)}\\
&\quad-u''v''-u'v^{(3)}+v''u''+v'u^{(3)}\\
&=uv^{(4)}-vu^{(4)}.
\end{aligned}
$$

## Theorems for regular Sturm–Liouville problems

For a regular Sturm–Liouville problem with separated boundary conditions, the following hold. The Dirichlet problem $\phi''+\lambda\phi=0$, $\phi(0)=\phi(L)=0$, illustrates each one.

1. **Real eigenvalues.** All eigenvalues $\lambda$ are real.
2. **Ordering.** There are infinitely many eigenvalues, $\lambda_1<\lambda_2<\cdots$, with no largest one. In the example,

   $$
   \lambda_1=\left(\frac{\pi}{L}\right)^2
   <\lambda_2=\left(\frac{2\pi}{L}\right)^2
   <\cdots<\lambda_n=\left(\frac{n\pi}{L}\right)^2<\cdots.
   $$

3. **Zeros of eigenfunctions.** The eigenfunction $\phi_n$ is unique up to a nonzero constant factor and has exactly $n-1$ zeros in $a<x<b$. In the example, $\phi_2(x)=\sin(2\pi x/L)$ has one interior zero at $x=L/2$.

   ![[Kyle Kabasares - Partial Differential Equations - Interior zero of the second Dirichlet eigenfunction.png|**Fig. 30** The second Dirichlet eigenfunction crosses the axis at the midpoint and vanishes at both endpoints.]]

4. **Completeness and convergence.** A piecewise smooth $f$ has the generalized Fourier expansion $f(x)\sim\sum_{n=1}^{\infty}a_n\phi_n(x)$. With the coefficients below, the series converges to $\bigl[f(x^+)+f(x^-)\bigr]/2$ at each interior point $a<x<b$, and to $f(x)$ at points of continuity. In the example,

   $$
   \sum_{n=1}^{\infty}a_n\sin\left(\frac{n\pi x}{L}\right)
   =\frac{f(x^+)+f(x^-)}{2},
   \qquad 0<x<L.
   $$

5. **Orthogonality.** Eigenfunctions for different eigenvalues are orthogonal with weight $\sigma(x)$:

   $$
   \int_a^b\phi_n(x)\phi_m(x)\sigma(x)\,dx=0,\qquad \lambda_n\ne\lambda_m.
   $$

   In the example, $\sigma=1$, $a=0$, $b=L$, and

   $$
   \int_0^L\sin\left(\frac{n\pi x}{L}\right)
   \sin\left(\frac{m\pi x}{L}\right)\,dx
   =\begin{cases}0,&n\ne m,\\ L/2,&n=m.\end{cases}
   $$

   To find the coefficients of $f=\sum a_n\phi_n$, multiply by $\phi_m\sigma$ and integrate. The terms with $n\ne m$ vanish:

   $$
   \int_a^b f\phi_m\sigma\,dx
   =\sum_{n=1}^{\infty}a_n\int_a^b\phi_n\phi_m\sigma\,dx
   =a_m\int_a^b\phi_m^2\sigma\,dx,
   \qquad
   a_n=\frac{\displaystyle\int_a^b f(x)\phi_n(x)\sigma(x)\,dx}
   {\displaystyle\int_a^b\phi_n^2(x)\sigma(x)\,dx}.
   $$

6. **Rayleigh quotient.** Each eigenvalue is related to its eigenfunction by

   $$
   \lambda=\frac{\displaystyle-[p\phi\phi']_a^b
   +\int_a^b\bigl[p(\phi')^2-q\phi^2\bigr]\,dx}
   {\displaystyle\int_a^b\phi^2\sigma\,dx}.
   $$

   In the example, $p=1$, $q=0$, $\sigma=1$, and the endpoint term vanishes, leaving $\lambda=\int_0^L(\phi')^2\,dx\big/\int_0^L\phi^2\,dx$. The numerator is nonnegative, and it vanishes only for constant $\phi$. A constant that vanishes at the ends is zero, so every eigenvalue is positive.

## The Rayleigh quotient

### Derivation

Multiply Eq. (1a) by $\phi$ and integrate over $[a,b]$:

$$
\int_a^b\bigl[(p\phi')'\phi+q\phi^2\bigr]\,dx
+\lambda\int_a^b\phi^2\sigma\,dx=0.
$$

The last integral is strictly positive, since $\sigma>0$ and $\phi$ is a nonzero eigenfunction. So we can solve for $\lambda$. First integrate the term with $(p\phi')'$ by parts, with $u=\phi$ and $dv=(p\phi')'\,dx$:

$$
\int_a^b(p\phi')'\phi\,dx
=[p\phi'\phi]_a^b-\int_a^b p(\phi')^2\,dx.
$$

Substitution gives the Rayleigh quotient

$$
\boxed{\lambda=
\frac{\displaystyle-[p\phi'\phi]_a^b+
\int_a^b\bigl[p(\phi')^2-q\phi^2\bigr]\,dx}
{\displaystyle\int_a^b\sigma\phi^2\,dx}.}
\tag{2'}
$$

For a string, $\int p(\phi')^2\,dx$ is proportional to the potential (stretching) energy of the mode shape and $\int\sigma\phi^2\,dx$ to its kinetic energy factor. The quotient is their ratio, which is the squared frequency.

### Nonnegative eigenvalues

Since $p$ and $\sigma$ are positive, Eq. (2') gives $\lambda\ge0$ when $-[p\phi'\phi]_a^b\ge0$ and $q(x)\le0$ throughout $[a,b]$. The boundary term is zero for the common conditions:

- For $\phi(a)=\phi(b)=0$ (Dirichlet), each endpoint term vanishes.
- For $\phi(a)=0$ and $\phi'(b)=0$ (Dirichlet at $a$, Neumann at $b$), each endpoint term also vanishes.
- For periodic conditions $\phi(a)=\phi(b)$ and $\phi'(a)=\phi'(b)$, the boundary term is

  $$
  -[p\phi'\phi]_a^b=-\bigl[p(b)\phi'(b)\phi(b)-p(a)\phi'(a)\phi(a)\bigr],
  $$

  which is zero when $p(a)=p(b)$, in particular for constant $p$.

## Minimization principle

### Statement

For a nonzero admissible function $u$, that is, a function with the regularity needed for the integrals and the same boundary conditions as $\phi$, define

$$
R[u]=
\frac{\displaystyle-[puu']_a^b+
\int_a^b\bigl[p(u')^2-qu^2\bigr]\,dx}
{\displaystyle\int_a^b u^2\sigma\,dx}.
$$

The smallest eigenvalue is the minimum of this quotient:

$$
\lambda_1=\min_u R[u]. \tag{3'}
$$

The minimum occurs at $u=\phi_1$ and at its nonzero multiples, because $R[cu]=R[u]$ for every constant $c\ne0$. Hence any admissible trial function $u_T$ gives an upper bound

$$
\lambda_1\le R[u_T].
$$

Why does the minimum occur at $\phi_1$? Expand $u=\sum c_n\phi_n$ in eigenfunctions. Orthogonality turns the quotient into a weighted average of the eigenvalues, $R[u]=\sum\lambda_nc_n^2\|\phi_n\|_\sigma^2\big/\sum c_n^2\|\phi_n\|_\sigma^2$, and an average is never below the smallest value $\lambda_1$. A trial function close to $\phi_1$ has small coefficients for the higher modes and therefore a quotient close to $\lambda_1$.

### Example: trial functions for the Dirichlet problem

Consider

$$
\phi''+\lambda\phi=0,\qquad 0\le x\le 1,\qquad \phi(0)=\phi(1)=0.
$$

Its eigenvalues and eigenfunctions are $\lambda_n=(n\pi)^2$ and $\phi_n(x)=\sin(n\pi x)$. In particular, $\lambda_1=\pi^2\approx 9.87$ and $\phi_1(x)=\sin(\pi x)$.

An admissible $u_T$ satisfies $u_T(0)=u_T(1)=0$. With $p=\sigma=1$ and $q=0$, the boundary terms vanish and

$$
\lambda_1\le R[u_T]
=\frac{\displaystyle\int_0^1(u_T')^2\,dx}{\displaystyle\int_0^1u_T^2\,dx}.
$$

The first trial function is the tent-shaped profile

$$
u_{T1}(x)=\begin{cases}
2x,&0\le x\le \tfrac12,\\
2-2x,&\tfrac12<x\le 1.
\end{cases}
$$

![[Kyle Kabasares - Partial Differential Equations - Triangular Rayleigh trial function and exact sine mode.png|**Fig. 31** The triangular trial function and $\sin(\pi x)$ share the endpoint zeros and midpoint peak.]]

The tent with peak $1/2$, $u_{T2}$ below, gives $\int_0^1(u_{T2}')^2\,dx=1$ and $\int_0^1u_{T2}^2\,dx=2\int_0^{1/2}x^2\,dx=1/12$, so $R[u_{T2}]=12$. Since $u_{T1}=2u_{T2}$ and the quotient does not change under scaling, also $R[u_{T1}]=12$. For the parabola, $\int_0^1(1-2x)^2\,dx=1/3$ and $\int_0^1x^2(1-x)^2\,dx=1/30$, so $R=10$:

$$
\begin{aligned}
u_{T2}(x)&=\begin{cases}
x,&0\le x\le \tfrac12,\\
1-x,&\tfrac12<x\le 1,
\end{cases}
& R[u_{T2}]&=12,\\
u_{T3}(x)&=x-x^2=x(1-x),
& R[u_{T3}]&=10,\\
u_{T4}(x)&=\phi_1(x)=\sin(\pi x),
& R[u_{T4}]&=\pi^2=\lambda_1.
\end{aligned}
$$

All three values are upper bounds for $\lambda_1=\pi^2$. The smooth parabola is already within $1.3\%$; the tent, with its corner, is $22\%$ too high.

```graph
bounds: [-0.08, 2.05, 1.12, -0.22]
height: 360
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
  {type: functiongraph, def: [f:sqrt(12)*(0.5-abs(x-0.5)), 0, 1], att: {strokeColor: '#e9a03b', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:sqrt(30)*x*(1-x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:sqrt(2)*sin(PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: text, def: [0.6, 1.93, 'tent: R = 12'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#e9a03b'}},
  {type: text, def: [0.6, 1.78, 'x(1 − x): R = 10'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [0.6, 1.63, 'sin(πx): R = π² ≈ 9.87 = λ₁'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [1.08, -0.04, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'top'}}
]
```

**Fig. 32** The trial functions normalized to $\int_0^1u^2\,dx=1$: the tent, the parabola $x(1-x)$, and the exact mode $\sin(\pi x)$, with their Rayleigh quotients. The closer the trial function is to the true mode, the lower and tighter its upper bound for $\lambda_1=\pi^2$.

### Example with mixed boundary conditions

Consider

$$
\phi''+(\lambda-1)\phi=0,\qquad
\phi(0)=0,\qquad \phi'(1)=0.
$$

The Sturm–Liouville coefficients are $p=1$, $q=-1$, and $\sigma=1$.

**Exact eigenvalues.** If $\lambda-1\le0$, only the zero solution remains: for $\lambda=1$, $\phi=Ax$ and $\phi'(1)=A=0$; for $\lambda<1$, $\phi=A\sinh(\mu x)$ with $\mu=\sqrt{1-\lambda}$, and $\phi'(1)=A\mu\cosh\mu\ne0$ unless $A=0$. If $\lambda-1=\mu^2>0$, then $\phi(0)=0$ gives $\phi=\sin(\mu x)$, and $\phi'(1)=\mu\cos\mu=0$ gives $\mu=(n+\tfrac12)\pi$. Hence

$$
\lambda_n=1+\left(n+\tfrac12\right)^2\pi^2,\qquad
\phi_n(x)=\sin\left(\left(n+\tfrac12\right)\pi x\right),\qquad n=0,1,2,\ldots,
$$

and the lowest eigenvalue is $\lambda=1+\pi^2/4\approx3.47$.

**Rayleigh check.** The boundary term $-[uu']_0^1$ vanishes, and $-q=1$, so

$$
R[u]=\frac{\int_0^1\bigl[(u')^2+u^2\bigr]\,dx}{\int_0^1u^2\,dx}=1+\frac{\int_0^1(u')^2\,dx}{\int_0^1u^2\,dx}.
$$

The trial function $u_T=x(2-x)$ satisfies $u_T(0)=0$ and $u_T'(1)=0$. With $\int_0^1(2-2x)^2\,dx=4/3$ and $\int_0^1x^2(2-x)^2\,dx=8/15$, $R[u_T]=1+5/2=3.5$. This is an upper bound only $1\%$ above the exact value $3.47$.

## Vibrations of a nonuniform string

### Separation of variables

For linear mass density $\mechanical{\rho}(x)$ and constant tension $\mechanical{T}_0$, the problem on $0\le x\le L$, $t>0$ is

$$
\begin{cases}
\mechanical{\rho}(x)\mechanical{u}_{tt}=\mechanical{T}_0\mechanical{u}_{xx},\\
\mechanical{u}(0,t)=\mechanical{u}(L,t)=0,\\
\mechanical{u}(x,0)=\mechanical{f}(x),\\
\mechanical{u}_t(x,0)=\mechanical{g}(x).
\end{cases}
$$

Set $\mechanical{u}(x,t)=\phi(x)h(t)$. The separated problems are

$$
h''=-\lambda h,\qquad
\mechanical{T}_0\phi''+\lambda\mechanical{\rho}(x)\phi=0,
\qquad \phi(0)=\phi(L)=0.
$$

This is a Sturm–Liouville problem with $p=\mechanical{T}_0$, $q=0$, and $\sigma=\mechanical{\rho}(x)$. For a positive eigenvalue $\lambda_n$, the time factor is

$$
h(t)=C_1\cos(\sqrt{\lambda_n}\,t)+C_2\sin(\sqrt{\lambda_n}\,t),
$$

so $\signal{\omega}_n=\sqrt{\lambda_n}$ is the natural angular frequency of mode $n$.

### Bounds for the lowest frequency

The fixed endpoints make the boundary term zero, so

$$
\lambda=
\frac{\displaystyle\mechanical{T}_0\int_0^L(\phi')^2\,dx}
{\displaystyle\int_0^L\phi^2\mechanical{\rho}(x)\,dx}>0.
$$

The denominator is positive for a nonzero eigenfunction and positive density. The numerator is positive, since a nonzero function that vanishes at both endpoints cannot be constant. The lowest eigenvalue is

$$
\lambda_1=\min_u
\frac{\displaystyle\mechanical{T}_0\int_0^L(u')^2\,dx}
{\displaystyle\int_0^L u^2\mechanical{\rho}(x)\,dx}.
$$

Assume $0<\mechanical{\rho}_{\min}\le\mechanical{\rho}(x)\le\mechanical{\rho}_{\max}$ on $[0,L]$. Then

$$
\mechanical{\rho}_{\min}\int_0^L u^2\,dx
\le\int_0^L u^2\mechanical{\rho}(x)\,dx
\le\mechanical{\rho}_{\max}\int_0^L u^2\,dx,
$$

which gives, for every admissible $u$,

$$
\frac{\mechanical{T}_0}{\mechanical{\rho}_{\max}}
\frac{\displaystyle\int_0^L(u')^2\,dx}{\displaystyle\int_0^L u^2\,dx}
\le
\frac{\displaystyle\mechanical{T}_0\int_0^L(u')^2\,dx}
{\displaystyle\int_0^L u^2\mechanical{\rho}(x)\,dx}
\le
\frac{\mechanical{T}_0}{\mechanical{\rho}_{\min}}
\frac{\displaystyle\int_0^L(u')^2\,dx}{\displaystyle\int_0^L u^2\,dx}.
$$

Take the minimum of each quotient over admissible $u$. For the unweighted quotient the minimum is $(\pi/L)^2$, the first eigenvalue of the uniform Dirichlet problem on $[0,L]$. Hence

$$
\boxed{\frac{\mechanical{T}_0}{\mechanical{\rho}_{\max}}
\left(\frac{\pi}{L}\right)^2
\le\lambda_1\le
\frac{\mechanical{T}_0}{\mechanical{\rho}_{\min}}
\left(\frac{\pi}{L}\right)^2,}
\qquad
\frac{\pi}{L}\sqrt{\frac{\mechanical{T}_0}{\mechanical{\rho}_{\max}}}
\le\signal{\omega}_1\le
\frac{\pi}{L}\sqrt{\frac{\mechanical{T}_0}{\mechanical{\rho}_{\min}}}.
$$

The nonuniform string vibrates between a uniform string made entirely of its heaviest part and one made entirely of its lightest part. This is the intuitive result, and the Rayleigh quotient turns it into a proof.

### Exercise: a given wave speed

Find upper and lower bounds for the lowest natural angular frequency of a nonuniform string fixed at $x=0$ and $x=1$, with

$$
\mechanical{c}^{\,2}(x)=1+4x^2\left(x-\tfrac12\right)^2.
$$

The wave equation $\mechanical{u}_{tt}=\mechanical{c}^{\,2}\mechanical{u}_{xx}$ has the form $\mechanical{\rho}(x)\mechanical{u}_{tt}=\mechanical{T}_0\mechanical{u}_{xx}$ with $\mechanical{T}_0=1$ and $\mechanical{\rho}(x)=1/\mechanical{c}^{\,2}(x)$ in normalized units, and $L=1$.

On $[0,1]$, the function $x(x-\tfrac12)$ takes values between $-1/16$ (at $x=1/4$) and $1/2$ (at $x=1$), so $0\le x^2(x-\tfrac12)^2\le\tfrac14$. Hence

$$
1\le\mechanical{c}^{\,2}(x)\le2,\qquad
\frac12\le\mechanical{\rho}(x)\le1.
$$

With $\mechanical{\rho}_{\max}=1$ and $\mechanical{\rho}_{\min}=1/2$,

$$
\pi\le\sqrt{\lambda_1}\le\sqrt2\,\pi,
\qquad\text{that is,}\qquad
3.14\le\signal{\omega}_1\le4.44.
$$

## Source

Kyle Kabasares, *Partial Differential Equations (Math 126, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{c}$ | $\unit{J/(kg\,K)}$ | Specific heat capacity | Thermal energy per unit mass per unit temperature rise in the nonuniform rod. |
| $\mechanical{\rho}$ | $\unit{kg/m^3}$ | Mass density | Mass per unit volume of the rod. |
| $\thermal{k}_0$ | $\unit{W/(m\,K)}$ | Thermal conductivity | Material coefficient in Fourier's law. |
| $\alpha$ | $\unit{N\,m^{-2}}$ | Load coefficient | Coefficient $q$ of the displacement-proportional load in the string equation of Exercise 4.4.2. |
| $\alpha$ | $\unit{W/(m^3\,K)}$ | Heat-source coefficient | Coefficient $q$ in the heat equation for the nonuniform rod. |
| $\mechanical{u}(x,t)$ | $\unit{m}$ | Wave displacement | Scalar displacement at position $x$ and time $t$ in the one-dimensional wave model. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Wave speed | Local propagation speed in the wave equation of the nonuniform string. |
| $\mechanical{\rho}_0(x)$ | $\unit{kg\,m^{-1}}$ | Linear mass density | Mass per unit length of the loaded string near $x$. |
| $\mechanical{T}_0$ | $\unit{N}$ | String tension | Constant tension in the idealized model. |
| $\mechanical{f}(x)$ | $\unit{m}$ | Initial string displacement | Transverse displacement at $t=0$. |
| $\mechanical{g}(x)$ | $\unit{m\,s^{-1}}$ | Initial string velocity | Transverse velocity at $t=0$. |
| $\mechanical{\rho}(x)$, $\mechanical{\rho}_{\min}$, $\mechanical{\rho}_{\max}$ | $\unit{kg\,m^{-1}}$ | Nonuniform string density and its bounds | Mass per unit length and the lower and upper bounds used in the Rayleigh quotient. |
| $\mechanical{Q}$ | $\unit{N\,m^{-1}}$ | Load per unit length | Displacement-proportional load added to the string equation in Exercise 4.4.2. |
| $\signal{\omega}_n$, $\signal{\omega}_1$ | $\unit{rad\,s^{-1}}$ | Natural angular frequency | Angular frequency $\sqrt{\lambda_n}$ of mode $n$ of the string, and its lowest value. |
| $L$ | $\unit{m}$ | String length | Length of the interval $0\le x\le L$ between the fixed ends. |

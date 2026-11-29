---
title: "Endpoint eigenvalues and Fourier orthogonality"
---

> [!TLDR]
> Conditions at two endpoints allow nonzero solutions of $y''+\lambda y=0$ only for special eigenvalues, such as $\lambda_n=(n\pi/L)^2$. The eigenfunctions are orthogonal, so the coefficients of a Fourier series follow from one integral each.

An initial-value problem for a linear second-order equation always has exactly one solution. A boundary-value problem does not: it can have none, one, or infinitely many. This note uses that fact. For $y''+\lambda y=0$ with zero endpoint values, nonzero solutions exist only for special values of $\lambda$, the eigenvalues. Their eigenfunctions are orthogonal, like perpendicular vectors, and this makes them a convenient basis for expanding other functions in Fourier series.

## Initial-value and boundary-value problems

For a second-order equation, initial conditions specify $y(a)$ and $y'(a)$ at one point. Boundary conditions specify conditions at two different points, for example $y(a)$ and $y(b)$, or a combination of values and derivatives at the two endpoints.

**Example.** For $y''+25y=\cos t$, compare the initial conditions $y(0)=1$, $y'(0)=5$ with the mixed boundary conditions $y(\pi/2)=1$, $y'(0)=5$.

The characteristic equation $\lambda^2+25=0$ has roots $\pm5i$, giving

$$
y_h=C_1\cos(5t)+C_2\sin(5t).
$$

For a particular solution, try $A\cos t+B\sin t$. Substitution gives $24A\cos t+24B\sin t=\cos t$, so $A=1/24$, $B=0$, and

$$
y=C_1\cos(5t)+C_2\sin(5t)+\frac{\cos t}{24},\qquad
y'=-5C_1\sin(5t)+5C_2\cos(5t)-\frac{\sin t}{24}.
$$

- **Initial conditions.** $y(0)=C_1+1/24=1$ gives $C_1=23/24$, and $y'(0)=5C_2=5$ gives $C_2=1$. The solution is unique.
- **Boundary conditions.** At $t=\pi/2$, $\cos(5\pi/2)=0$, $\sin(5\pi/2)=1$, and $\cos(\pi/2)=0$, so $y(\pi/2)=C_2=1$. The condition $y'(0)=5C_2=5$ gives $C_2=1$ again. Both conditions fix only $C_2$, and $C_1$ stays arbitrary: there are infinitely many solutions.

The two boundary conditions are not independent here, because the term $\cos(5t)$ and its derivative both vanish at the two chosen points. This degenerate situation is exactly what the eigenvalue problems below look for.

## Eigenvalue problems

### Four test equations

Compare these four equations, each with $y(0)=y(\pi/2)=0$:

1. $y''+9y=0$. The general solution is $C_1\cos(3x)+C_2\sin(3x)$. The condition at $0$ gives $C_1=0$, and $\sin(3\pi/2)=-1\ne0$ gives $C_2=0$.
2. $y''+4y=0$. The condition at $0$ gives $C_1=0$, and $\sin(\pi)=0$ leaves $C_2$ free. The solutions are $y(x)=C_2\sin(2x)$ with $C_2$ arbitrary.
3. $y''-y=0$. For $y=C_1e^x+C_2e^{-x}$, $y(0)=0$ gives $C_1+C_2=0$. The condition at $\pi/2$ then gives $C_1(e^{\pi/2}-e^{-\pi/2})=0$, so both coefficients vanish.
4. $y''=0$. The general solution $C_1x+C_2$ must vanish at both endpoints, so both constants are zero.

Only the second problem has nontrivial solutions. The sine $\sin(2x)$ "fits" the interval: it is zero at both ends.

### Definition

Consider

$$
\begin{cases}
y''+\lambda y=0,\qquad 0<x<L,\\
y(0)=y(L)=0.
\end{cases} \tag{*}
$$

The zero function always solves this problem. The **eigenvalues** are the values of $\lambda$ for which a nonzero solution exists. A corresponding nonzero solution $y_\lambda$ is an **eigenfunction**. Among the four values tested above for $L=\pi/2$, $\lambda=4$ is the only eigenvalue, with eigenfunction $\sin(2x)$.

### Matrix analogy

For an $n\times n$ matrix $A$, the eigenvalue problem is $A\mathbf{x}=\lambda\mathbf{x}$ with $\mathbf{x}\ne\mathbf{0}$, and the eigenvalues solve $\det(A-\lambda I)=0$. For example, the system $x'=3x+y$, $y'=7x-3y$ with $\mathbf x(0)=(3,2)^{\mathsf T}$ has

$$
A=\begin{bmatrix}3&1\\7&-3\end{bmatrix},\qquad
\det(A-\lambda I)=(3-\lambda)(-3-\lambda)-7=\lambda^2-16.
$$

The eigenvalues are $\pm4$, with eigenvectors $(1,1)^{\mathsf T}$ for $\lambda=4$ and $(1,-7)^{\mathsf T}$ for $\lambda=-4$. Writing $(3,2)^{\mathsf T}=\frac{23}{8}(1,1)^{\mathsf T}+\frac18(1,-7)^{\mathsf T}$ gives

$$
\mathbf x(t)=\frac{23}{8}\begin{bmatrix}1\\1\end{bmatrix}e^{4t}+\frac18\begin{bmatrix}1\\-7\end{bmatrix}e^{-4t}.
$$

For the differential equation, define the operator $Dy=d^2y/dx^2$ and include the endpoint conditions in its domain. Then $y''+\lambda y=0$ becomes $Dy=-\lambda y$. The eigenvalues are selected by the requirement that a nonzero solution satisfies the endpoint conditions. This plays the role of $\det(A-\lambda I)=0$.

### Zero values at both endpoints

Find the real values of $\lambda$ for which $y''+\lambda y=0$, $y(0)=y(L)=0$, with $L>0$, has a nonzero solution. The form of the general solution depends on the sign of $\lambda$, so there are three cases.

**Case 1: $\lambda=0$.** The solution of $y''=0$ has the form $y=C_1x+C_2$. The condition at zero gives $C_2=0$, and the condition at $L$ gives $C_1L=0$. Thus $y=0$, and $0$ is not an eigenvalue.

**Case 2: $\lambda<0$.** Write $\lambda=-\alpha^2$ with $\alpha>0$; for instance, $-8=-(2\sqrt2)^2$. The characteristic roots of $y''-\alpha^2y=0$ are $\pm\alpha$, so $y=C_1e^{\alpha x}+C_2e^{-\alpha x}$. The boundary conditions give

$$
C_1+C_2=0,\qquad
C_1e^{\alpha L}+C_2e^{-\alpha L}=0.
$$

Substituting $C_2=-C_1$ gives $C_1(e^{\alpha L}-e^{-\alpha L})=0$. Because $e^{\alpha L}\ne e^{-\alpha L}$, both coefficients vanish. Exponentials cannot return to zero after they leave it.

**Case 3: $\lambda>0$.** Write $\lambda=\alpha^2$ with $\alpha>0$. The characteristic roots are $\pm i\alpha$ and

$$
y(x)=C_1\cos(\alpha x)+C_2\sin(\alpha x).
$$

The first boundary condition gives $C_1=0$. The second gives $C_2\sin(\alpha L)=0$. For a nonzero solution, $\sin(\alpha L)=0$, so $\alpha L=n\pi$ and $\alpha=n\pi/L$. Therefore

$$
\lambda_n=\left(\frac{n\pi}{L}\right)^2,\qquad
y_n(x)=C_2\sin\left(\frac{n\pi x}{L}\right),\qquad n=1,2,\ldots,\quad C_2\ne0.
$$

The $n$th eigenfunction fits exactly $n$ half-waves into the interval. This is the same mathematics as a vibrating string fixed at both ends, or a quantum particle in a box.

```graph
bounds: [-0.1, 1.35, 1.12, -1.35]
height: 300
width: 560
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:sin(1*PI*x), 0, 1], att: {strokeColor: '#2455e6', strokeWidth: 3.5, fixed: true}},
  {type: functiongraph, def: [f:sin(2*PI*x), 0, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2, fixed: true}},
  {type: functiongraph, def: [f:sin(3*PI*x), 0, 1], att: {strokeColor: '#e9a03b', strokeWidth: 2, fixed: true}},
  {type: text, def: [0.5, 1.12, 'n = 1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#2455e6'}},
  {type: text, def: [0.75, -1.12, 'n = 2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', strokeColor: '#2a9d8f'}},
  {type: text, def: [0.5, -1.12, 'n = 3'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', strokeColor: '#e9a03b'}},
  {type: text, def: [1.0, -0.08, 'L'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [1.1, -0.08, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'top'}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}}
]
```

**Fig. 1** The first three eigenfunctions $\sin(n\pi x/L)$ of $y''+\lambda y=0$, $y(0)=y(L)=0$, drawn for $L=1$. Each one vanishes at both ends; mode $n$ has $n-1$ zeros inside the interval.

For $L=\pi/2$, the eigenvalues are $(2n)^2$. Thus $\lambda=9$ gives only the zero solution, and $\lambda=4$ gives a multiple of $\sin(2x)$, as found above. For $y''+2016y=0$ with $y(0)=y(\pi)=0$, a nonzero solution would require $2016=n^2$ for some positive integer $n$. Since $44^2=1936$ and $45^2=2025$, there is no such integer.

### Zero derivative at both endpoints

Find the eigenvalues and eigenfunctions of $y''+\lambda y=0$ with $y'(0)=y'(L)=0$.

**Case 1: $\lambda=0$.** The general solution $y=C_1x+C_2$ has $y'=C_1$, so the conditions give $C_1=0$. The nonzero constants $y_0(x)=C_2$ are eigenfunctions. Thus $\lambda_0=0$ is an eigenvalue.

**Case 2: $\lambda=-\alpha^2<0$.** For $y=C_1e^{\alpha x}+C_2e^{-\alpha x}$, $y'(0)=\alpha(C_1-C_2)=0$ gives $C_2=C_1$, and $y'(L)=\alpha C_1(e^{\alpha L}-e^{-\alpha L})=0$ gives $C_1=0$. Only the zero solution remains.

**Case 3: $\lambda=\alpha^2>0$.** For $y=C_1\cos(\alpha x)+C_2\sin(\alpha x)$, $y'(0)=\alpha C_2=0$ gives $C_2=0$. Then $y'(L)=-\alpha C_1\sin(\alpha L)=0$ requires $\sin(\alpha L)=0$, so $\alpha=n\pi/L$:

$$
\lambda_n=\left(\frac{n\pi}{L}\right)^2,\qquad
y_n(x)=\cos\left(\frac{n\pi x}{L}\right),\qquad n=0,1,2,\ldots
$$

The eigenvalues are the same as for zero values, but the eigenfunctions are cosines, and $n=0$ (the constant) is now included.

## Orthogonality

### Inner product and norm

For real functions on $[a,b]$, define the inner product

$$
\langle f_1,f_2\rangle=\int_a^b f_1(x)f_2(x)\,dx.
$$

Two real-valued functions $f_1$ and $f_2$ are **orthogonal** on $[a,b]$ if $\langle f_1,f_2\rangle=0$. This is the analogue of the dot product $\mathbf u\cdot\mathbf v=\sum u_iv_i$: the sum over components becomes an integral over $x$.

For example, $f_1(x)=x$ and $f_2(x)=1$ on $[0,1]$ have inner product $\int_0^1 x\,dx=1/2$, so they are not orthogonal.

For the eigenfunctions of the problem with $y(0)=y(L)=0$, let $L=\pi$. The eigenfunctions $\sin(n\pi x/L)$ become $\sin(nx)$ for $n=1,2,\ldots$. With $\sin a\sin b=\frac12[\cos(a-b)-\cos(a+b)]$, for distinct positive integers $m\ne n$,

$$
\int_0^\pi\sin(mx)\sin(nx)\,dx
=\frac12\int_0^\pi\bigl[\cos((m-n)x)-\cos((m+n)x)\bigr]\,dx=0,
$$

because each cosine with a nonzero integer frequency integrates to zero over $[0,\pi]$. In particular, $\langle\sin x,\sin(2x)\rangle=\int_0^\pi\sin x\sin(2x)\,dx=0$.

Spaces of continuous functions are infinite dimensional, and the integral inner product can also be used on the space of square-integrable functions. The corresponding norm is

$$
\|f\|=\sqrt{\langle f,f\rangle}
=\sqrt{\int_a^b f(x)^2\,dx}.
$$

Compare it with the Euclidean norm of $\mathbf{u}=(1,2)$, which is $\|\mathbf{u}\|=\sqrt{1^2+2^2}=\sqrt5$.

### Norms of sine and cosine modes

For $f(x)=\sin(nx)$ on $[0,\pi]$, with $n$ a positive integer,

$$
\|f\|
=\sqrt{\int_0^\pi\sin^2(nx)\,dx}
=\sqrt{\frac12\int_0^\pi(1-\cos(2nx))\,dx}
=\sqrt{\frac{\pi}{2}}.
$$

Let $y_n(x)=\cos(n\pi x/L)$ on $[-L,L]$. For $n\ge1$, put $\alpha=2n\pi/L$. The double-angle identity gives

$$
\begin{aligned}
\|y_n\|^2
&=\int_{-L}^L\cos^2\left(\frac{n\pi x}{L}\right)\,dx\\
&=\frac12\int_{-L}^L(1+\cos(\alpha x))\,dx\\
&=L+\frac{\sin(L\alpha)-\sin(-L\alpha)}{2\alpha}
=L,
\end{aligned}
$$

because $\sin(L\alpha)=\sin(2n\pi)=0$. Thus $\|y_n\|=\sqrt{L}$. The sine modes $\sin(n\pi x/L)$ on $[-L,L]$ have the same norm. The constant mode $n=0$ has norm $\sqrt{2L}$.

### Orthogonal sets

A set of real-valued functions $\{\phi_0,\phi_1,\ldots\}$ is **orthogonal** on $[a,b]$ if

$$
\langle\phi_m,\phi_n\rangle=\int_a^b\phi_m(x)\phi_n(x)\,dx=0
\qquad\text{for all }m\ne n.
$$

With the Kronecker delta

$$
\delta_{mn}=\begin{cases}
1,&m=n,\\
0,&m\ne n,
\end{cases}
$$

this reads $\langle\phi_m,\phi_n\rangle=\|\phi_n\|^2\delta_{mn}$.

**Example 4.** The constant, cosine, and sine modes

$$
1,\qquad \cos\left(\frac{n\pi x}{L}\right),\qquad
\sin\left(\frac{n\pi x}{L}\right),\qquad n=1,2,\ldots,
$$

are orthogonal on $[-L,L]$. These modes solve $y''+\lambda y=0$ for their respective eigenvalues with periodic endpoint conditions. Set $C_n(x)=\cos(n\pi x/L)$ and $S_n(x)=\sin(n\pi x/L)$. The checks are

$$
\begin{aligned}
\langle 1,C_n\rangle&=0,\\
\langle 1,S_m\rangle&=0,\\
\langle S_m,C_n\rangle&=0,\\
\langle C_m,C_n\rangle&=0\quad(m\ne n),\\
\langle S_m,S_n\rangle&=0\quad(m\ne n).
\end{aligned}
$$

The first two follow because $C_n$ and $S_m$ integrate to zero over whole periods. The third follows because $S_mC_n$ is odd. The last two follow from the product-to-sum identities, as for $\sin(mx)\sin(nx)$ above.

### Coefficients of an orthogonal expansion

Let $\{\phi_0,\phi_1,\phi_2,\ldots\}$ be nonzero orthogonal functions on $[a,b]$. If $f=\sum_{m=0}^\infty c_m\phi_m$ with convergence in the inner-product norm, take the inner product with $\phi_n$:

$$
\langle f,\phi_n\rangle
=\sum_{m=0}^\infty c_m\langle\phi_m,\phi_n\rangle
=c_n\|\phi_n\|^2.
$$

Orthogonality removes every term except $m=n$. Thus

$$
c_n=\frac{\langle f,\phi_n\rangle}{\|\phi_n\|^2}
=\frac{\int_a^b f(x)\phi_n(x)\,dx}{\|\phi_n\|^2}.
$$

This is the same as finding the components of a vector in an orthogonal basis: project onto each basis vector and divide by its squared length. No linear system has to be solved.

## Fourier series

### Which boundary conditions give which series

For $y''+\lambda y=0$ on $[0,L]$:

- Zero values, $y(0)=y(L)=0$, give the sine modes $\sin(n\pi x/L)$ for $n\ge1$ and the expansion $\sum_{n=1}^\infty b_n\sin(n\pi x/L)$.
- Zero derivatives, $y'(0)=y'(L)=0$, give the cosine modes $\cos(n\pi x/L)$ for $n\ge1$ and the constant mode at $\lambda=0$, with the expansion $a_0/2+\sum_{n=1}^\infty a_n\cos(n\pi x/L)$.
- Periodic conditions on $[-L,L]$, $y(-L)=y(L)$ and $y'(-L)=y'(L)$, give all of $1$, $\cos(n\pi x/L)$, and $\sin(n\pi x/L)$. For each $\lambda_n=(n\pi/L)^2$ with $n\ge1$, the eigenspace has dimension two (one cosine and one sine).

### Expansion and periodicity

The Fourier series of a function $f$ on $[-L,L]$ is

$$
f(x)\sim\frac{a_0}{2}
+\sum_{n=1}^\infty
\left[
a_n\cos\left(\frac{n\pi x}{L}\right)
+b_n\sin\left(\frac{n\pi x}{L}\right)
\right].
$$

Here $a_0/2$ is the constant term. The symbol $\sim$ means "has the Fourier series"; when the series equals $f$ is the question of convergence below.

A function is **periodic** with period $T>0$ if $f(x+T)=f(x)$ for all $x$. For example, $\sin(x+2\pi)=\sin x$ and $\cos(x+2\pi)=\cos x$. Hence

$$
\sin\left(\frac{n\pi}{L}x\right)
=\sin\left(\frac{n\pi}{L}\left(x+\frac{2L}{n}\right)\right).
$$

The fundamental period of the $n$th mode is $2L/n$, so every mode, and therefore the whole series, has period $2L$. Outside $[-L,L]$ the series repeats $f$: it represents the **periodic extension** of $f$.

A function given on another interval $[a,b]$ can be expressed in a coordinate $t$ on $[-L,L]$ with

$$
t=-L+\frac{x-a}{b-a}\,2L,
$$

which sends $x=a$ to $t=-L$ and $x=b$ to $t=L$.

### Fourier coefficients

"Fourier's trick" is the coefficient formula above: multiply by one mode and integrate, and orthogonality removes the other modes. The constant mode has squared norm $2L$, and each sine and cosine mode with $n\ge1$ has squared norm $L$. Hence

$$
\begin{aligned}
a_0&=\frac1L\int_{-L}^L f(x)\,dx,\\
a_n&=\frac1L\int_{-L}^L f(x)\cos\left(\frac{n\pi x}{L}\right)\,dx,\quad n\ge1,\\
b_n&=\frac1L\int_{-L}^L f(x)\sin\left(\frac{n\pi x}{L}\right)\,dx,\quad n\ge1.
\end{aligned}
$$

The constant term is $a_0/2=\langle f,1\rangle/\|1\|^2=\frac{1}{2L}\int_{-L}^Lf(x)\,dx$, the mean value of $f$. Writing it as $a_0/2$ lets one formula cover $a_0$ and $a_n$.

### Example: $f(x)=x$ on $[-1,1]$

Here $L=1$. Since $x$ and $x\cos(n\pi x)$ are odd, $a_0=a_n=0$. Integration by parts gives the sine coefficient:

$$
b_n=\int_{-1}^1 x\sin(n\pi x)\,dx
=2\left[-\frac{x\cos(n\pi x)}{n\pi}+\frac{\sin(n\pi x)}{(n\pi)^2}\right]_0^1
=-\frac{2(-1)^n}{n\pi}=\frac{2(-1)^{n+1}}{n\pi}.
$$

The resulting series is

$$
x=\sum_{n=1}^\infty\frac{2(-1)^{n+1}}{n\pi}\sin(n\pi x),\qquad -1<x<1.
$$

The first two terms give the approximation

$$
x\approx\frac{2}{\pi}\sin(\pi x)-\frac{1}{\pi}\sin(2\pi x).
$$

```graph
bounds: [-3.4, 1.65, 3.4, -1.65]
height: 380
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[-3, -1], [-1, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[-1, -1], [1, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[1, -1], [3, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:0.636620*sin(1*PI*x)-0.318310*sin(2*PI*x), -3, 3], att: {strokeColor: '#2a9d8f', strokeWidth: 2, fixed: true}},
  {type: functiongraph, def: [f:0.636620*sin(1*PI*x)-0.318310*sin(2*PI*x)+0.212207*sin(3*PI*x)-0.159155*sin(4*PI*x)+0.127324*sin(5*PI*x)-0.106103*sin(6*PI*x)+0.090946*sin(7*PI*x)-0.079577*sin(8*PI*x)+0.070736*sin(9*PI*x)-0.063662*sin(10*PI*x), -3, 3], att: {strokeColor: '#d1495b', strokeWidth: 2, fixed: true}},
  {type: point, def: [-3, 0], att: {size: 3.5, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [-1, 0], att: {size: 3.5, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [1, 0], att: {size: 3.5, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [3, 0], att: {size: 3.5, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [-3, -1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#ffffff', strokeColor: '#222222'}},
  {type: point, def: [-1, 1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#ffffff', strokeColor: '#222222'}},
  {type: point, def: [1, -1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#ffffff', strokeColor: '#222222'}},
  {type: point, def: [3, 1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#ffffff', strokeColor: '#222222'}},
  {type: text, def: [-3.3, 1.5, 'f(x) = x, periodic extension'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#222222'}},
  {type: text, def: [-3.3, 1.3, 'N = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [-2.6, 1.3, 'N = 10'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b'}},
  {type: text, def: [-1.6, 1.3, 'value 0 at the jumps'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [3.3, -0.12, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'top'}}
]
```

**Fig. 2** The periodic extension of $f(x)=x$ from $(-1,1)$ (black sawtooth) and the Fourier partial sums with $N=2$ and $N=10$ terms. Inside $(-1,1)$ the partial sums approach $x$ as $N$ grows. At the jumps $x=\pm1,\pm3$ every partial sum equals $0$, the midpoint of the jump.

At the endpoints the periodic extension jumps from $1$ to $-1$. Every term $\sin(n\pi x)$ vanishes at $x=\pm1$, so the series takes the midpoint value $0$ there and not the value $f(1)=1$.

### Pointwise convergence

The series converges at a point $x$ if the following limit exists as a finite number:

$$
\lim_{N\to\infty}
\left[
\frac{a_0}{2}
+\sum_{n=1}^{N}
\left(
a_n\cos\left(\frac{n\pi x}{L}\right)
+b_n\sin\left(\frac{n\pi x}{L}\right)
\right)
\right].
$$

For a piecewise smooth $f$, the standard convergence theorem says that the limit is $f(x)$ wherever the periodic extension is continuous, and the average $\frac12\bigl[f(x^+)+f(x^-)\bigr]$ of the one-sided limits at a jump. The example $f(x)=x$ shows both cases. Further examples are in [[Fourier convergence and Sturm–Liouville examples]].

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

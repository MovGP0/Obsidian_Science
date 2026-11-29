---
title: "Power-series solutions and forcing methods"
---

> [!TLDR]
> Near an ordinary point, write the solution as a power series, shift indices, and set each coefficient to zero to get a recurrence; the series converges at least up to the nearest (possibly complex) singular point. For forced equations, use undetermined coefficients (constant coefficients, simple forcing) or variation of parameters (any linear equation).

Equations with constant coefficients have exponential solutions. An equation such as $y''+xy=0$ has a variable coefficient, and $e^{\lambda x}$ does not work. The idea of this note is to let the equation build its own solution as a power series, one coefficient at a time. The second part treats forced equations $Ly=g$. For the theory of independent solutions and the Wronskian, see [[Higher-order equations and initial-value data]].

## Series solutions

### Power series and Taylor series

A **power series** centered at $a$ is an infinite series of the form

$$
\sum_{n=0}^\infty c_n(x-a)^n
=c_0+c_1(x-a)+c_2(x-a)^2+c_3(x-a)^3+\cdots.
$$

An example is the sine series

$$
\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots
=\sum_{n=0}^\infty\frac{(-1)^n x^{2n+1}}{(2n+1)!}.
$$

The Taylor series of $f$ about $a$ is

$$
f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\cdots
=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n.
$$

Where the Taylor series represents $f$, this sum equals $f(x)$. The factorial rule $(n+1)!=(n+1)n!$ gives $4!=4\cdot 3!$ and, more generally, $n!/n=(n-1)!$ for $n\ge1$. With $n=1$, it gives $0!=1!/1=1$.

**Taylor examples.** For $f(x)=e^x$, all derivatives at zero equal $e^0=1$. Thus the Taylor coefficients are $f^{(n)}(0)/n!=1/n!$, and

$$
e^x=\sum_{n=0}^\infty\frac{x^n}{n!}.
$$

For $f(x)=\cos x$ centered at zero, $c_0=f(0)=1$ and $c_1=f'(0)/1!=-\sin(0)=0$. The derivatives repeat every four steps. The addition formula $\cos(a+b)=\cos a\cos b-\sin a\sin b$ gives

$$
\begin{aligned}
f'(x)&=-\sin x=\cos(x+\pi/2),\\
f''(x)&=-\cos x=\cos(x+\pi),\\
f'''(x)&=\sin x=\cos(x+3\pi/2),\\
f^{(4)}(x)&=\cos x.
\end{aligned}
$$

So the derivatives at zero are $1,0,-1,0,1,\ldots$, and only even powers appear in the cosine series.

### Ordinary and singular points

We seek series solutions of

$$
a_2(x)y''+a_1(x)y'+a_0(x)y=0,
$$

where at least one coefficient varies with $x$. Divide by $a_2$ to get the standard form $y''+p(x)y'+q(x)y=0$ with

$$
p(x)=\frac{a_1(x)}{a_2(x)},\qquad
q(x)=\frac{a_0(x)}{a_2(x)}.
$$

The point $x_0$ is an **ordinary point** if both $p$ and $q$ are analytic at $x_0$, that is, each is represented by its Taylor series in a neighborhood of $x_0$. A point where $p$ or $q$ is not analytic is a **singular point**.

For polynomial coefficients, every $x_0$ with $a_2(x_0)\ne0$ is an ordinary point. Before you call a zero of $a_2$ singular, cancel any common factors in $a_1/a_2$ and $a_0/a_2$. Singular points can be complex, so look for all roots of $a_2$, not only the real ones.

1. For $y''+y=0$, the leading coefficient is $a_2(x)=1$. Every real or complex point is ordinary.
2. For $(x^2-1)y''-4xy'+6y=0$, the leading coefficient vanishes at $x=\pm1$. These points are singular. Every $x_0\ne\pm1$ is ordinary.
3. For $(x^2+1)y''-4xy'+6y=0$, $x^2+1=0$ gives $x=\pm i$. The equation has no real singular point, but it has the two complex singular points $\pm i$.

### The radius guarantee

**Theorem.** If $x_0$ is an ordinary point, the equation has two independent solutions of the form

$$
y(x)=\sum_{n=0}^\infty c_n(x-x_0)^n,
$$

and each series converges at least for $|x-x_0|<r$, where $r$ is the distance from $x_0$ to the nearest singular point in the complex plane. If there is no singular point, $r=\infty$.

The distance is measured in the complex plane because a power series converges in a disk, not only on an interval. A singular point off the real axis still limits that disk.

- In example 2, the singular points $\pm1$ are at distance $1$ from $0$. A series about $0$ converges at least for $|x|<1$.
- In example 3, there is no problem on the real line, but the singular points $\pm i$ are also at distance $1$ from $0$. A series about $0$ is again guaranteed only for $|x|<1$. About $x_0=1$, the distance to $\pm i$ is $\sqrt2$, so the guarantee is $|x-1|<\sqrt2$.
- In example 1, $r=\infty$.

The theorem gives a lower bound. A particular series can converge on a larger disk.

### Method

1. Substitute $y=\sum c_nx^n$ and the termwise derivatives into the equation.
2. Shift the indices so that every sum contains the same power $x^k$.
3. Set the coefficient of each $x^k$ to zero. This gives a recurrence for the $c_n$.
4. Leave the free coefficients (for order two, $c_0=y(0)$ and $c_1=y'(0)$) arbitrary and solve the recurrence.

### Example: $y'+y=0$

The solution is known to be $y(x)=Ce^{-x}$. To recover it by a series, write $y(x)=\sum_{n=0}^\infty c_n x^n$. Termwise differentiation and substitution give

$$
\sum_{n=1}^\infty n c_n x^{n-1}+\sum_{n=0}^\infty c_nx^n=0.
$$

Set $k=n-1$ in the derivative series and use $k$ as the index in the original series. Then

$$
\sum_{k=0}^\infty(k+1)c_{k+1}x^k+\sum_{k=0}^\infty c_kx^k
=\sum_{k=0}^\infty\bigl((k+1)c_{k+1}+c_k\bigr)x^k=0.
$$

A power series is zero only if every coefficient is zero, so $(k+1)c_{k+1}+c_k=0$, or

$$
c_{k+1}=-\frac{c_k}{k+1}
=\frac{c_{k-1}}{k(k+1)}\quad(k\ge1),
$$

where the second form applies the recurrence once more at $k-1$. Therefore $c_n=(-1)^n c_0/n!$ and

$$
y(x)=c_0\sum_{n=0}^\infty\frac{(-x)^n}{n!}=c_0e^{-x}.
$$

### Example: $y''+y=0$

The equation has no singular points, so the series about $x_0=0$ has radius of convergence $r=\infty$.

Take $y=\sum_{n=0}^\infty c_n x^n$ and reindex $y''$ with $k=n-2$:

$$
y''=\sum_{n=2}^\infty n(n-1)c_nx^{n-2}
=\sum_{k=0}^\infty(k+2)(k+1)c_{k+2}x^k.
$$

Then $(k+2)(k+1)c_{k+2}+c_k=0$, or, with $n=k+2$,

$$
c_n=-\frac{c_{n-2}}{n(n-1)}\qquad(n\ge2).
$$

The coefficients $c_0$ and $c_1$ are arbitrary. The recurrence connects only indices with the same parity: $c_2=-c_0/2$, $c_3=-c_1/6$, and in general

$$
c_{2k}=\frac{(-1)^k}{(2k)!}c_0,\qquad
c_{2k+1}=\frac{(-1)^k}{(2k+1)!}c_1.
$$

The two series give

$$
y(x)=c_0\sum_{k=0}^\infty\frac{(-1)^k x^{2k}}{(2k)!}
+c_1\sum_{k=0}^\infty\frac{(-1)^k x^{2k+1}}{(2k+1)!}
=c_0\cos x+c_1\sin x.
$$

The even powers form the cosine and the odd powers form the sine.

### Example: Airy-type equation $y''+xy=0$

This is Airy's equation with the argument reversed (the standard form is $y''-xy=0$). The coefficient $x$ is a polynomial and $a_2=1$, so every point is ordinary and the series about $0$ converges for all $x$.

Take $y=\sum_{n=0}^\infty c_nx^n$. Then

$$
y''=\sum_{n=2}^\infty n(n-1)c_nx^{n-2},\qquad
xy=\sum_{n=0}^\infty c_nx^{n+1}=\sum_{k=1}^\infty c_{k-1}x^k.
$$

Reindex with $k=n-2$ in $y''$ and $k=n+1$ in $xy$. The second sum starts at $k=1$, so separate the $k=0$ term of the first sum:

$$
\begin{aligned}
0
&=\sum_{k=0}^\infty(k+2)(k+1)c_{k+2}x^k
+\sum_{k=1}^\infty c_{k-1}x^k\\
&=2c_2+\sum_{k=1}^\infty\bigl((k+2)(k+1)c_{k+2}+c_{k-1}\bigr)x^k.
\end{aligned}
$$

Thus

$$
c_2=0,\qquad c_{k+2}=-\frac{c_{k-1}}{(k+2)(k+1)}\quad(k\ge1).
$$

The recurrence steps by three, so the coefficients separate by their index modulo three. The coefficients $c_0$ and $c_1$ are arbitrary. The first few steps give

$$
c_3=-\frac{c_0}{3\cdot2},\qquad
c_4=-\frac{c_1}{4\cdot3},\qquad
c_5=-\frac{c_2}{5\cdot4}=0,\qquad
c_6=\frac{c_0}{(6\cdot5)(3\cdot2)}.
$$

In particular, $c_2=c_5=c_8=c_{11}=\cdots=0$. For $k\ge1$ the remaining coefficients are

$$
c_{3k}=\frac{(-1)^k c_0}{\prod_{\ell=1}^k(3\ell-1)(3\ell)},\qquad
c_{3k+1}=\frac{(-1)^k c_1}{\prod_{\ell=1}^k(3\ell)(3\ell+1)}.
$$

Consequently $y(x)=c_0y_1(x)+c_1y_2(x)$, where

$$
\begin{aligned}
y_1(x)&=1+\sum_{k=1}^\infty
\frac{(-1)^k x^{3k}}{\prod_{\ell=1}^k(3\ell-1)(3\ell)},\\
y_2(x)&=x+\sum_{k=1}^\infty
\frac{(-1)^k x^{3k+1}}{\prod_{\ell=1}^k(3\ell)(3\ell+1)}.
\end{aligned}
$$

Here $y_1(0)=1$, $y_1'(0)=0$ and $y_2(0)=0$, $y_2'(0)=1$, so the two solutions are independent (their Wronskian at $0$ is $1$).

```graph
bounds: [-3.5, 3.6, 6.6, -3.6]
height: 420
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
  {type: curve, def: [[-2.1, -2, -1.9, -1.8, -1.7, -1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6], [3.086, 2.731, 2.431, 2.177, 1.962, 1.781, 1.629, 1.501, 1.394, 1.305, 1.232, 1.172, 1.124, 1.087, 1.058, 1.036, 1.021, 1.011, 1.005, 1.001, 1.000, 1.000, 1.000, 0.999, 0.996, 0.989, 0.979, 0.964, 0.943, 0.916, 0.881, 0.839, 0.788, 0.728, 0.660, 0.583, 0.498, 0.405, 0.306, 0.202, 0.095, -0.015, -0.124, -0.231, -0.332, -0.426, -0.510, -0.581, -0.637, -0.675, -0.695, -0.695, -0.674, -0.632, -0.570, -0.489, -0.392, -0.281, -0.159, -0.033, 0.096, 0.220, 0.336, 0.437, 0.521, 0.582, 0.618, 0.626, 0.605, 0.556, 0.481, 0.381, 0.263, 0.132, -0.006, -0.144, -0.274, -0.389, -0.482, -0.548, -0.583, -0.583]], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [[-1.9, -1.8, -1.7, -1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6], [-3.177, -2.804, -2.482, -2.202, -1.957, -1.742, -1.551, -1.380, -1.226, -1.085, -0.956, -0.835, -0.720, -0.611, -0.505, -0.402, -0.301, -0.200, -0.100, 0.000, 0.100, 0.200, 0.299, 0.398, 0.495, 0.589, 0.680, 0.766, 0.846, 0.919, 0.982, 1.034, 1.074, 1.100, 1.111, 1.105, 1.081, 1.039, 0.978, 0.899, 0.802, 0.688, 0.559, 0.417, 0.265, 0.107, -0.054, -0.214, -0.368, -0.511, -0.638, -0.746, -0.830, -0.887, -0.914, -0.909, -0.871, -0.801, -0.701, -0.573, -0.423, -0.255, -0.077, 0.104, 0.281, 0.445, 0.589, 0.706, 0.788, 0.832, 0.835, 0.795, 0.714, 0.595, 0.445, 0.270, 0.080, -0.115, -0.302, -0.472]], att: {strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: text, def: [6.45, -0.35, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.2, 3.35, 'y'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.6, 2.9, 'y₁: y(0) = 1, y′(0) = 0'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [2.6, 2.35, 'y₂: y(0) = 0, y′(0) = 1'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b'}},
  {type: text, def: [-3.3, 0.45, 'x < 0: no oscillation'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555'}},
  {type: text, def: [3.2, -1.6, 'x > 0: oscillation'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555'}}
]
```

**Fig. 1** The solutions $y_1$ and $y_2$ of $y''+xy=0$, computed numerically and equal to the series above. For $x>0$ the equation acts like an oscillator with growing stiffness $x$, so the solutions oscillate faster and with smaller amplitude. For $x<0$ the term $xy$ pushes $y$ away from zero, so the solutions grow without oscillation and leave the frame.

The graph shows what the series hides. Read $y''=-xy$ as "acceleration $=-(\text{stiffness})\cdot y$". For $x>0$ the stiffness is positive and grows, so the solution swings back to zero more and more often. For $x<0$ the sign changes, the force points away from zero, and the solution grows rapidly.

## Forced equations

### Undetermined coefficients

Consider the nonhomogeneous equation

$$
ay''+by'+cy=g(x). \tag{1}
$$

If $y_1$ and $y_2$ are independent homogeneous solutions and $y_p$ is one particular solution, then the general solution is $y=C_1y_1+C_2y_2+y_p$.

Undetermined coefficients is a method for **constant coefficients** $a,b,c$ and a forcing $g$ that is an exponential, a polynomial, a sine or cosine, or a sum or product of these. These functions have the useful property that their derivatives have the same form. So a trial function of that form, with unknown constants, is mapped to the same form, and only the constants remain to be found.

1. Solve the homogeneous equation $ay''+by'+cy=0$.
2. Choose a trial form for $y_p$ with undetermined coefficients. If a term of the trial form already solves the homogeneous equation, multiply the trial form by $x$.
3. Substitute it into equation (1), match the coefficients, and add the resulting $y_p$ to the homogeneous solution.

For other equations, use variation of parameters below.

### Review: homogeneous constant-coefficient equations

The general linear form is $P(x)y''+Q(x)y'+R(x)y=G(x)$. For a homogeneous equation with constant coefficients, $ay''+by'+cy=0$, solve $ar^2+br+c=0$.

| Roots | General solution |
| --- | --- |
| Two distinct real roots $r_1,r_2$ | $C_1e^{r_1x}+C_2e^{r_2x}$ |
| One repeated real root $r$ | $C_1e^{rx}+C_2xe^{rx}$ |
| Complex conjugates $\alpha\pm i\beta$ | $e^{\alpha x}\bigl(C_1\cos(\beta x)+C_2\sin(\beta x)\bigr)$ |

For example, $y''+y'-6y=0$ gives $\lambda^2+\lambda-6=(\lambda+3)(\lambda-2)=0$. Hence $y(x)=C_1e^{2x}+C_2e^{-3x}$.

For $y''-8y'+16y=0$, the characteristic equation is $(\lambda-4)^2=0$. The repeated root gives $y_h(x)=C_1e^{4x}+C_2xe^{4x}$.

### Exponential forcing

Find the general solution of $y''-3y'-10y=2e^{3x}$. The characteristic equation is

$$
r^2-3r-10=(r-5)(r+2)=0,
$$

with roots $r_1=5$ and $r_2=-2$. Thus $y_c=C_1e^{5x}+C_2e^{-2x}$.

The number $3$ is not a root, so try $y_p=Ae^{3x}$. Its first two derivatives are $3Ae^{3x}$ and $9Ae^{3x}$. Substitution gives

$$
9Ae^{3x}-3(3Ae^{3x})-10Ae^{3x}
=-10Ae^{3x}=2e^{3x}.
$$

So $A=-1/5$ and

$$
y(x)=C_1e^{5x}+C_2e^{-2x}-\frac15e^{3x}.
$$

### Sinusoidal forcing

Find a particular solution of $y''+y'-y=\sin(2x)$. The first derivative turns a sine into a cosine, so the trial form must contain both: $y_p=A\sin(2x)+B\cos(2x)$. Then

$$
\begin{aligned}
y_p'&=2A\cos(2x)-2B\sin(2x),\\
y_p''&=-4A\sin(2x)-4B\cos(2x).
\end{aligned}
$$

Substitution into the equation gives

$$
(2A-5B)\cos(2x)+(-5A-2B)\sin(2x)
=0\cos(2x)+\sin(2x).
$$

Hence $2A-5B=0$ and $-5A-2B=1$. Eliminate $A$ with the row operation $R_2\leftarrow R_2+\frac52R_1$:

$$
\left[\begin{array}{rr|r}2&-5&0\\-5&-2&1\end{array}\right]
\longrightarrow
\left[\begin{array}{rr|r}2&-5&0\\0&-\frac{29}{2}&1\end{array}\right].
$$

This gives $B=-2/29$, $A=-5/29$, and

$$
y_p(x)=-\frac5{29}\sin(2x)-\frac2{29}\cos(2x).
$$

### Polynomial forcing

Solve $y''+3y'+2y=x^2$. The characteristic polynomial is $\lambda^2+3\lambda+2=(\lambda+1)(\lambda+2)$. The roots $-1$ and $-2$ give $y_c=C_1e^{-x}+C_2e^{-2x}$.

A polynomial of degree two needs a full trial polynomial of degree two: $y_p=Ax^2+Bx+C$. Then $y_p'=2Ax+B$ and $y_p''=2A$. Substitution gives

$$
2A+3(2Ax+B)+2(Ax^2+Bx+C)
=2Ax^2+(6A+2B)x+(2A+3B+2C).
$$

Match coefficients with $x^2+0x+0$. From $2A=1$ we get $A=1/2$. Then $6A+2B=0$ gives $B=-3/2$. Finally $2A+3B+2C=0$ gives $1-9/2+2C=0$, so $C=7/4$. The complete solution is

$$
y(x)=\frac12 x^2-\frac32x+\frac74+C_1e^{-x}+C_2e^{-2x}.
$$

### Variation of parameters

This method works for every linear equation $y''+p(x)y'+q(x)y=f(x)$ in standard form, also with variable coefficients and any continuous forcing. It needs a known fundamental set of the homogeneous equation.

1. Find a fundamental set $\{y_1,y_2\}$ of the associated homogeneous equation.
2. Solve the system for $v_1'$ and $v_2'$,

   $$
   \begin{aligned}
   v_1'y_1+v_2'y_2&=0,\\
   v_1'y_1'+v_2'y_2'&=f.
   \end{aligned}
   $$

3. Integrate to obtain $v_1,v_2$ and form $y_p=v_1y_1+v_2y_2$.

**Example: variable coefficients.** Given $\{x,x^3\}$ as a fundamental set of solutions of $x^2y''-3xy'+3y=0$, solve $x^2y''-3xy'+3y=4x^7$. Undetermined coefficients does not apply, because the coefficients are not constant. Divide by $x^2$ on an interval excluding zero:

$$
y''-\frac3x y'+\frac3{x^2}y=4x^5.
$$

Using $y_1=x$ and $y_2=x^3$ gives

$$
\begin{aligned}
xv_1'+x^3v_2'&=0,\\
v_1'+3x^2v_2'&=4x^5.
\end{aligned}
$$

The first equation gives $v_1'=-x^2v_2'$. Substituting in the second yields

$$
-x^2v_2'+3x^2v_2'=4x^5,\qquad
v_2'=\frac{4x^5}{2x^2}=2x^3.
$$

Thus $v_2=\int 2x^3\,dx=x^4/2$, and $v_1'=-2x^5$ gives $v_1=-x^6/3$. Constants of integration can be absorbed into the homogeneous solution. The particular solution is

$$
y_p=v_1y_1+v_2y_2
=-\frac{x^7}{3}+\frac{x^7}{2}
=\frac{x^7}{6}.
$$

The complete solution is $y=x^7/6+C_1x+C_2x^3$ on an interval excluding zero.

## Rewriting a forced equation as a system

Every second-order equation can also be written as a first-order system. For $u''+11u'+24u=t^2$, put $x_1=u$ and $x_2=u'$. Then $x_1'=x_2$ and $x_2'=-24x_1-11x_2+t^2$, or

$$
\mathbf{x}'(t)
=\begin{bmatrix}0&1\\-24&-11\end{bmatrix}\mathbf{x}(t)
+\begin{bmatrix}0\\t^2\end{bmatrix}.
$$

The forcing becomes the vector $(0,t^2)^{\mathsf T}$. Methods for such systems are in [[Linear systems and matrix exponential calculations]].

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

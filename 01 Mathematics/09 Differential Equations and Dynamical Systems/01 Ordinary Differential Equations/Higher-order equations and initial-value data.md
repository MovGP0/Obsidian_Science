---
title: "Higher-order equations and initial-value data"
---

> [!TLDR]
> An order-$n$ linear equation needs $n$ data values: initial data at one point give a unique solution when the coefficients are continuous and $a_n\ne0$, but boundary data at two points can give zero, one, or infinitely many solutions. Find $n$ independent homogeneous solutions, then add a particular solution from variation of parameters.

This note collects the basic language for equations of order $n\ge2$: what data fix a solution, when the solution is unique, how to test a set of solutions for independence, and how to find a particular solution of a forced equation. The constant-coefficient methods are treated in more detail in [[14.04 Constant-coefficient equations]], and order reduction and the Wronskian also appear in [[Linear equations and order reduction]].

## Classifying differential equations

In $y''+y'+1000=t$, the unknown is the function $y$ of the independent variable $t$. Both $y'$ and $\dot y(t)$ denote $dy/dt$. A general differential equation has the form $F(t,y,y',y'',\ldots)=0$.

An ordinary differential equation has one independent variable, as in $y'+y=1$. A partial differential equation can involve several independent variables. For example, $y=y(t,x)$ can satisfy $\partial y/\partial t=\partial^2y/\partial x^2$.

The order is the highest derivative order. The examples $y''+5(y')^3+y=t^2$ and $\partial^2y/\partial x^2-\partial y/\partial t+\partial^3y/\partial x^3=\sin x$ have orders two and three, respectively.

A linear equation of order $n$ has the form

$$
a_n(t)y^{(n)}+a_{n-1}(t)y^{(n-1)}+\cdots+a_0(t)y=f(t).
$$

The unknown and its derivatives appear only to the first power and are multiplied only by functions of $t$. Thus $y''+5(y')^3+y=t^2$ is nonlinear because of $(y')^3$. Standard first-order methods include integrating factors (linear case) and separation of variables (case $y'=F(t)G(y)$, for example $y'=ty$). For order two and higher, the main tools are undetermined coefficients and variation of parameters.

## Initial-value problems

### Data at one point

An initial-value problem (IVP) for an equation of order $n$ specifies $n$ values at the same point $t_0$:

$$
y(t_0)=y_0,\quad y'(t_0)=y_1,\quad \ldots,\quad y^{(n-1)}(t_0)=y_{n-1}.
$$

Why $n$ values? Solve the equation for $y^{(n)}$. Then the data give $y^{(n)}(t_0)$, and the equation lets the solution "step forward" from $t_0$. Lower-order data are free; the equation fixes the rest. The solution is a curve that starts at $(t_0,y(t_0))$ with the given slope and higher derivatives.

**Example 1.** For $y''+y'+ty=t^2$ with $y(0)=1$ and $y'(0)=2$, the two data values are the initial position and the initial velocity. Harmonic oscillators and electric circuits are standard second-order examples of this type.

### Existence and uniqueness

The first two theorems are for first-order equations.

**Linear first-order theorem.** Consider $y'+a(x)y=g(x)$ with $y(x_0)=y_0$. If $a,g$ are continuous on an open interval $(\alpha,\beta)$ that contains $x_0$, then the IVP has a unique solution on all of $(\alpha,\beta)$.

**Nonlinear first-order theorem.** Consider $y'=f(t,y)$ with $y(t_0)=y_0$. If $f$ and $\partial f/\partial y$ are continuous in an open rectangle $a<t<b$, $c<y<d$ that contains $(t_0,y_0)$, then there is a unique solution on some interval $(t_0-h,t_0+h)\subset(a,b)$.

The difference is important: the linear theorem gives the whole interval where the coefficients are continuous. The nonlinear theorem gives only a small interval of length $2h$, because a nonlinear solution can blow up before it reaches the edge of the rectangle.

**Linear theorem of order $n$.** Consider

$$
a_n(t)y^{(n)}+\cdots+a_1(t)y'+a_0(t)y=f(t)
$$

with the $n$ initial values above. If $a_n,\ldots,a_0$ and $f$ are continuous on an interval $I$ that contains $t_0$, and $a_n(t)\ne0$ on all of $I$, then the IVP has exactly one solution on $I$. For a second-order equation $a_2y''+a_1y'+a_0y=f$, the two conditions are $y(t_0)=y_0$ and $y'(t_0)=y_1$.

**Example 2.** For $y^{(5)}+y^{(4)}-y'''+y''+9y'-10y=-10$, take $y(1)=1$ and set the derivatives of orders one through four to zero at $1$. The constant function $y(t)=1$ satisfies the equation, because $-10\cdot1=-10$, and it satisfies all five initial values. The coefficients are constant and $a_5=1\ne0$, so the theorem says that $y(t)=1$ is the only solution.

**Example 3 (the condition $a_n\ne0$ is necessary).** Consider

$$
\frac{t^2}{2}y''-ty'+y=2015,\qquad y(0)=2015,\qquad y'(0)=2016.
$$

The leading coefficient $t^2/2$ is zero at the initial point, so the theorem does not apply. In fact the solution is not unique. For every constant $c$, $y(t)=ct^2+2016t+2015$ satisfies both conditions, and

$$
\frac{t^2}{2}(2c)-t(2ct+2016)+ct^2+2016t+2015=2015.
$$

## Boundary-value problems

A boundary-value problem (BVP) specifies conditions at different points. On $a<t<b$, an IVP for a second-order equation can prescribe $y(a)=y_0$ and $y'(a)=y_1$. A BVP can prescribe $y(a)=y_0$ and $y(b)=y_1$, so the solution curve must pass through the two points $(a,y_0)$ and $(b,y_1)$.

The existence theorem above does not cover boundary data. A BVP can have zero, one, or infinitely many solutions. One equation shows all three cases.

For $y''+4y=0$, substitute $y=e^{\lambda t}$ to get $\lambda^2+4=0$. The roots are $\lambda=\pm2i$. The real general solution is

$$
y(t)=c_1\cos(2t)+c_2\sin(2t).
$$

The condition at $t=0$ always gives $c_1=y(0)$. The result depends on the second endpoint.

- **Unique solution.** Take $y(0)=-2$ and $y(\pi/4)=10$. At $\pi/4$, $\cos(\pi/2)=0$ and $\sin(\pi/2)=1$, so $c_2=10$. The only solution is $y=-2\cos(2t)+10\sin(2t)$.
- **Infinitely many solutions.** Take $y(0)=-2$ and $y(2\pi)=-2$. At $2\pi$, $\cos(4\pi)=1$ and $\sin(4\pi)=0$, so the second condition gives $c_1=-2$ again and says nothing about $c_2$. Every $y=-2\cos(2t)+c_2\sin(2t)$ is a solution.
- **No solution.** Take $y(0)=-2$ and $y(2\pi)=3$. The first condition gives $c_1=-2$, but the second requires $c_1=3$. No choice of constants satisfies both.

The reason is that every solution has period $\pi$. At $t=2\pi$ the solution has completed two full periods and must return to its value at $t=0$. The second condition is then either automatic or impossible. At $t=\pi/4$ the sine term is not zero, so the second condition fixes $c_2$.

## Homogeneous and nonhomogeneous problems

An IVP is called homogeneous when its differential equation has zero forcing $f(t)$, regardless of the initial values. A BVP is called homogeneous only when both $f(t)$ and the prescribed boundary values are zero. For $ty''+y'-y=0$:

- $y(0)=1$, $y'(0)=2$ is an IVP for a homogeneous equation;
- $y(0)=1$, $y(2)=3$ is a nonhomogeneous BVP, because the boundary values are not zero.

## Independent solutions and the Wronskian

### Linear independence

The functions $y_1,\ldots,y_n$ are linearly independent on an interval if

$$
c_1y_1(x)+\cdots+c_ny_n(x)=0\quad\text{for all }x\text{ in the interval}
$$

forces $c_1=\cdots=c_n=0$. If a relation with at least one nonzero coefficient exists, the functions are linearly dependent: one of them is a combination of the others.

### Wronskian test

The Wronskian is the determinant whose rows are the functions and their derivatives through order $n-1$:

$$
W(y_1,\ldots,y_n)=\begin{vmatrix}
y_1&\cdots&y_n\\
y_1'&\cdots&y_n'\\
\vdots&&\vdots\\
y_1^{(n-1)}&\cdots&y_n^{(n-1)}
\end{vmatrix}.
$$

If $W$ is nonzero at some point of the interval, the functions are independent. The reason: a dependence relation $\sum c_iy_i=0$ can be differentiated $n-1$ times. This gives a linear system for $(c_1,\ldots,c_n)$ with the Wronskian matrix as coefficient matrix, and a nonzero determinant permits only the zero solution.

### Fundamental set

For a regular homogeneous linear equation $Ly=0$ of order $n$ on $I$ (continuous coefficients, $a_n\ne0$), a fundamental set consists of $n$ linearly independent solutions on $I$. Every solution is then a combination

$$
y_h=c_1y_1+\cdots+c_ny_n.
$$

**Example 4.** For $y^{(4)}+y''=0$, substitute $e^{\lambda t}$. The characteristic equation is $\lambda^4+\lambda^2=\lambda^2(\lambda^2+1)=0$. The double root zero gives $1,t$. The conjugate pair $\pm i$ gives $\cos t,\sin t$. Expand the Wronskian along the first column, then along the new first column:

$$
W=\begin{vmatrix}
1&t&\cos t&\sin t\\
0&1&-\sin t&\cos t\\
0&0&-\cos t&-\sin t\\
0&0&\sin t&-\cos t
\end{vmatrix}=\cos^2t+\sin^2t=1.
$$

Since $W\ne0$, the four functions form a fundamental set, and

$$
y_h=c_1+c_2t+c_3\cos t+c_4\sin t.
$$

## Constant coefficients and differential operators

This section gives the operator view of the characteristic equation. For the full catalogue of root cases, see [[14.04 Constant-coefficient equations]].

### Factoring the operator

Let $D=d/dx$. Then $Dy=y'$ and $D^2y=y''$. Expressions such as $D+1$ and $D^2+5D+4$ are differential operators, with the constants understood as multiples of the identity. For $y''+5y'+4y=0$,

$$
(D^2+5D+4)y=(D+4)(D+1)y=0.
$$

The factors have constant coefficients, so they commute. Thus every solution of $(D+4)y=0$ and every solution of $(D+1)y=0$ also solves the full equation. Separation gives $dy/y=-4\,dx$, so $y=e^{-4x}$, and $dy/y=-dx$, so $y=e^{-x}$ (each up to a multiplier). The general solution is

$$
y=c_1e^{-4x}+c_2e^{-x},
$$

which matches the roots $-4,-1$ of the auxiliary equation $\lambda^2+5\lambda+4=0$.

### Repeated roots

For $(D-a)^2y=0$, one solution is $e^{ax}$. To find a second one, set $u=(D-a)y$. Then $(D-a)u=0$, so $u=Ae^{ax}$. It remains to solve the first-order equation

$$
y'-ay=Ae^{ax}.
$$

Multiply by the integrating factor $e^{-ax}$: $(e^{-ax}y)'=A$, so $e^{-ax}y=Ax+B$. Hence a repeated root $a$ gives

$$
y=(Ax+B)e^{ax}.
$$

The extra factor $x$ is the new independent solution.

### Complex roots

For complex conjugate roots $\alpha\pm i\beta$,

$$
y=Ae^{(\alpha+i\beta)x}+Be^{(\alpha-i\beta)x}
=e^{\alpha x}(Ae^{i\beta x}+Be^{-i\beta x}).
$$

Euler's formula $e^{\pm i\beta x}=\cos\beta x\pm i\sin\beta x$ turns this into the real form

$$
y=e^{\alpha x}(c_1\sin\beta x+c_2\cos\beta x).
$$

## Forced linear equations

### Superposition

For $Ly=f$ with nonzero forcing, the difference of two solutions solves $Ly=0$. So find the general homogeneous solution $y_h$ and one particular solution $y_p$ of the forced equation. The general solution is

$$
y=y_h+y_p.
$$

### Integrating factor (first order)

For a first-order linear equation $y'+P(x)y=Q(x)$, multiply by $I(x)=e^{\int P(x)\,dx}$. The left side becomes $(Iy)'$, which can be integrated directly.

For $y'-2xy=x$, take $I=e^{-x^2}$. With the substitution $u=-x^2$, $du=-2x\,dx$:

$$
\begin{aligned}
(e^{-x^2}y)'&=xe^{-x^2},\\
e^{-x^2}y&=\int xe^{-x^2}\,dx=-\tfrac12 e^{-x^2}+C,\\
y&=-\tfrac12+Ce^{x^2}.
\end{aligned}
$$

For $y'+\frac{2x}{1+x^2}y=\frac{4}{(1+x^2)^2}$, the substitution $u=1+x^2$ gives $\int 2x/(1+x^2)\,dx=\ln(1+x^2)$, so the factor is $1+x^2$. Thus

$$
\bigl[(1+x^2)y\bigr]'=\frac{4}{1+x^2},
\qquad
y=\frac{4\arctan x+C}{1+x^2}.
$$

### Variation of parameters

This method finds a particular solution of $y''+py'+qy=f$ from a fundamental set $\{y_1,y_2\}$ of the homogeneous equation $y''+py'+qy=0$. The coefficients $p,q$ do not have to be constant. The equation must be in standard form, with leading coefficient $1$.

The idea: replace the constants in $c_1y_1+c_2y_2$ by functions and try $y_p=v_1y_1+v_2y_2$. One free condition, $v_1'y_1+v_2'y_2=0$, keeps second derivatives of $v_1,v_2$ out of $y_p''$. Substituting into the equation then gives the second condition. Solve

$$
v_1'y_1+v_2'y_2=0,\qquad
v_1'y_1'+v_2'y_2'=f
$$

for $v_1',v_2'$, integrate, and form $y_p=v_1y_1+v_2y_2$. Cramer's rule with $W=y_1y_2'-y_2y_1'$ gives the closed formula, written here for $y''+q(t)y'+r(t)y=g(t)$:

$$
y_p(t)=-y_1(t)\int\frac{y_2(t)g(t)}{W(t)}\,dt
+y_2(t)\int\frac{y_1(t)g(t)}{W(t)}\,dt.
$$

**Example 5.** Solve $x^2y''-3xy'+3y=4x^7$ for $x>0$. The set $\{x,x^3\}$ is a fundamental set of the homogeneous equation $x^2y''-3xy'+3y=0$ on any interval away from zero. First divide by $x^2$ to get standard form:

$$
y''-\frac3x y'+\frac3{x^2}y=4x^5,\qquad f(x)=4x^5.
$$

The system for the parameters is

$$
xv_1'+x^3v_2'=0,\qquad v_1'+3x^2v_2'=4x^5.
$$

The Wronskian is $W=x\cdot3x^2-x^3\cdot1=2x^3$. Then

$$
v_1'=-\frac{y_2f}{W}=-\frac{x^3\cdot4x^5}{2x^3}=-2x^5,\qquad
v_2'=\frac{y_1f}{W}=\frac{x\cdot4x^5}{2x^3}=2x^3.
$$

Integration gives $v_1=-x^6/3$ and $v_2=x^4/2$ (the constants can be set to zero, because they only add homogeneous terms). Hence

$$
y_p=-\frac{x^6}{3}\,x+\frac{x^4}{2}\,x^3=\frac{x^7}{6},
\qquad
y=\frac{x^7}{6}+C_1x+C_2x^3.
$$

Check: with $y_p=x^7/6$, $x^2y_p''-3xy_p'+3y_p=(42-21+3)x^7/6=4x^7$. The same example is also solved in [[Power-series solutions and forcing methods]].

## First-order systems

A system of $n$ first-order equations for $x_1(t),\ldots,x_n(t)$ is

$$
x_i'(t)=g_i(t,x_1,\ldots,x_n),\qquad i=1,\ldots,n. \tag{I}
$$

The functions $g_i$ can be nonlinear. In a linear system they have the form $g_i=\sum_{j=1}^n a_{ij}(t)x_j+f_i(t)$, that is, $\mathbf x'=A(t)\mathbf x+\mathbf f(t)$. For example, $x'=2x-3y+t$ and $y'=x+2y+e^t$ give

$$
A=\begin{pmatrix}2&-3\\1&2\end{pmatrix},
\qquad
\mathbf f(t)=\begin{pmatrix}t\\e^t\end{pmatrix}.
$$

Every equation of order $n$ is a special system of this type. For $y''+py'+qy=f$, set $x_1=y$ and $x_2=y'$. Then $x_1'=x_2$ and $x_2'=-qx_1-px_2+f$. The two initial values $y(t_0)$, $y'(t_0)$ become the initial vector $\mathbf x(t_0)$. The solution of constant-coefficient systems with the matrix exponential is treated in [[Linear systems and matrix exponential calculations]].

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

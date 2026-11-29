---
title: "Complex arithmetic and polar form problems"
---

> [!TLDR]
> Use conjugation, modulus, and argument to compute complex quotients, powers, and roots. Worked exercises show each rule in Cartesian and in polar form.

## Why complex variables?

A complex number $z=a+ib$ is a point in the plane. The real part $a$ is the horizontal coordinate and the imaginary part $b$ is the vertical coordinate.

![[Kyle Kabasares - Complex Variables - Real and imaginary coordinates of a complex number.png|**Fig. 1** The point $z=a+ib$ has real coordinate $a$ and imaginary coordinate $b$.]]

Complex analysis gives tools for real problems. Harmonic functions $u(x,y)$ solve Laplace's equation,

$$
\nabla^2u=\frac{\partial^2u}{\partial x^2}
+\frac{\partial^2u}{\partial y^2}=0.
$$

Laplace's equation describes steady heat flow and ideal fluid flow. In the metal example, $\thermal{u}$ is the temperature.

![[Kyle Kabasares - Complex Variables - Temperature in a piece of metal.png|**Fig. 2** A piece of metal illustrates the temperature application of Laplace's equation.]]

Flow through pipes and around obstacles is a second application. Later topics are power series and residue theory, which evaluates real integrals of the form $\int_{-\infty}^{+\infty} f(x)\,dx$.

![[Kyle Kabasares - Complex Variables - Fluid flowing past an obstacle.png|**Fig. 3** Arrows illustrate fluid flowing past an obstacle.]]

## Complex numbers and their arithmetic

### Definition and the complex plane

Write $i=\sqrt{-1}$, so $i^2=-1$. A complex number is $z=x+iy$ with $x,y\in\mathbb R$. Equivalently, it is the ordered pair $z=(x,y)$, with $x=\operatorname{Re}z$ and $y=\operatorname{Im}z$. The set of all complex numbers is

$$
\mathbb C=\{z=x+iy\mid x,y\in\mathbb R\}.
$$

![[Kyle Kabasares - Complex Variables - Complex number as a vector.png|**Fig. 4** The point $z=x+iy$ has Cartesian coordinates $(x,y)$.]]

A real number $x$ is the complex number $x+i0$. Thus the real numbers form a subset of the complex numbers.

![[Kyle Kabasares - Complex Variables - Real numbers as a subset of complex numbers.png|**Fig. 5** The inner region represents $\mathbb R$ inside $\mathbb C$.]]

### Sum and product

For $z_1=x_1+iy_1$ and $z_2=x_2+iy_2$, add the real parts and the imaginary parts separately:

$$
z_1+z_2=(x_1+x_2)+i(y_1+y_2).
$$

If $z_1,z_2\in\mathbb R$, then $\operatorname{Im}(z_1+z_2)=0+0=0$, so the sum is real.

For the product, expand the brackets as for real numbers and then replace $i^2$ by $-1$:

$$
\begin{aligned}
z_1z_2
&=(x_1+iy_1)(x_2+iy_2)\\
&=x_1x_2+ix_1y_2+iy_1x_2+i^2y_1y_2\\
&=(x_1x_2-y_1y_2)+i(x_1y_2+y_1x_2).
\end{aligned}
$$

**Example.** Do the multiplication step by step:

$$
(1+2i)(-2+i)=-2+i-4i+2i^2=-4-3i.
$$

In pair notation, $(1,2)(-2,1)=(-4,-3)$.

**Exercises**

1. Expand $(\sqrt2-i)-i(1-\sqrt2\,i)$. This gives $\sqrt2-i-i+\sqrt2\,i^2=\sqrt2-2i-\sqrt2=-2i$.
2. Compute $(2,-3)(-2,1)$. In complex notation $(2-3i)(-2+i)=-4+2i+6i-3i^2=-1+8i$, which is the pair $(-1,8)$.
3. Show that $\operatorname{Re}(iz)=-\operatorname{Im}z$ and $\operatorname{Im}(iz)=\operatorname{Re}z$. For $z=x+iy$, multiplication gives $iz=ix+i^2y=-y+ix$. Thus the real part is $-y$ and the imaginary part is $x$. Geometrically, multiplication by $i$ turns the point $(x,y)$ by $90^\circ$ to $(-y,x)$.

### Powers of $i$ and polynomial roots

The imaginary unit is $i=0+1i=(0,1)$. Its first four positive powers are $i$, $-1$, $-i$, and $1$. After that, the powers repeat with period 4.

The equation $z^2=1$ factors as $(z-1)(z+1)=0$. For $z^4=1$, factor further over the complex numbers:

$$
z^4-1=(z^2-1)(z^2+1)=(z-1)(z+1)(z-i)(z+i).
$$

The four solutions are $1,-1,i,-i$.

This is a special case of a general fact: $\mathbb C$ is algebraically complete. A polynomial $P_n(z)=a_0+a_1z+\cdots+a_nz^n$ of degree $n$ (so $a_n\ne0$) factors completely over $\mathbb C$:

$$
P_n(z)=a_n\prod_{j=1}^n(z-z_j).
$$

Here the roots $z_j$ are counted with multiplicity. For example, $(z-2i)^2$ has a double root at $2i$.

### Algebraic properties

Addition and multiplication are commutative: $z_1+z_2=z_2+z_1$ and $z_1z_2=z_2z_1$. The product formula shows this directly, because swapping the two factors does not change either part. Multiplication distributes over addition, $z(z_1+z_2)=zz_1+zz_2$, and both operations are associative.

A proof is a written argument that starts from known facts and establishes a given statement. As an example, prove that addition is associative. Take $z_j=x_j+iy_j$ with $x_j,y_j\in\mathbb R$ for $j=1,2,3$. Use the definition of addition, then associativity in $\mathbb R$:

$$
\begin{aligned}
(z_1+z_2)+z_3
&=\bigl((x_1+x_2)+x_3\bigr)
+i\bigl((y_1+y_2)+y_3\bigr)\\
&=\bigl(x_1+(x_2+x_3)\bigr)
+i\bigl(y_1+(y_2+y_3)\bigr)\\
&=(x_1+iy_1)+\bigl((x_2+x_3)+i(y_2+y_3)\bigr)\\
&=z_1+(z_2+z_3).
\end{aligned}
$$

The key idea: each complex rule reduces to the same rule for the real and imaginary parts.

### Additive and multiplicative inverses

The real examples $5+(-5)=0$ and $5\cdot\frac15=1$ show the additive identity 0 and the multiplicative identity 1. For $z=x+iy$, the additive inverse is $-z=-x+i(-y)$, because $z+(-z)=(x-x)+i(y-y)=0$.

For the multiplicative inverse of $z\ne0$, write $z^{-1}=s+it$ and require $zz^{-1}=1+i0$. Expand the product and compare the real and imaginary parts with those of 1:

$$
(x+iy)(s+it)=(xs-yt)+i(xt+ys)=1,
\qquad
xs-yt=1,\quad xt+ys=0.
$$

This is a linear system for $s$ and $t$. Multiply the first equation by $x$ and the second by $y$, then add. This gives $(x^2+y^2)s=x$. Multiply the first equation by $-y$ and the second by $x$, then add. This gives $(x^2+y^2)t=-y$. Because $z\ne0$, $x^2+y^2>0$, and

$$
s=\frac{x}{x^2+y^2},
\qquad
t=-\frac{y}{x^2+y^2},
\qquad
z^{-1}=\frac{x-iy}{x^2+y^2}.
$$

This method does not divide by $x$, $y$, $s$, or $t$, so it also works when one of them is zero. The section on division below gives the same result in one line with the conjugate.

## Conjugate

The conjugate of $z=a+ib$ is $\bar z=a-ib$, also written $z^*$. Geometrically, conjugation reflects the point across the real axis.

![[Kyle Kabasares - Complex Variables - Conjugation reflects across the real axis.png|**Fig. 6** The points $z$ and $\bar z$ have the same real part, opposite imaginary parts, and the same distance from the origin.]]

**Real and imaginary parts.** For $z=a+bi$, the sum and difference with the conjugate isolate the two parts:

$$
z+\bar z=2a=2\operatorname{Re}z,
\qquad
\frac{z-\bar z}{2i}
=\frac{(a+bi)-(a-bi)}{2i}
=\frac{2bi}{2i}=b=\operatorname{Im}z.
$$

In particular, $z-\bar z=2bi$ is purely imaginary (Exercise 3(b)).

**Conjugate of a sum.** Set $z_1=a_1+ib_1$ and $z_2=a_2+ib_2$. Then

$$
\begin{aligned}
\overline{z_1+z_2}
&=(a_1+a_2)-i(b_1+b_2)\\
&=(a_1-ib_1)+(a_2-ib_2)=\bar z_1+\bar z_2.
\end{aligned}
$$

**Exercise 4.** Check the sum rule for $2-5i$ and $3+2i$:

$$
\overline{2-5i}+\overline{3+2i}
-\overline{(2-5i)+(3+2i)}
=(2+5i)+(3-2i)-\overline{5-3i}=(5+3i)-(5+3i)=0.
$$

**Conjugate of a product.** For two factors, $\overline{z_1z_2}=\bar z_1\bar z_2$; expand both sides with the product formula to check it. Extend this to $n$ factors by induction. The base case $n=2$ is the two-factor rule. Assume $\overline{z_1\cdots z_k}=\bar z_1\cdots\bar z_k$. Treat $z_1\cdots z_k$ as one factor and use the two-factor rule, then the hypothesis:

$$
\overline{z_1\cdots z_kz_{k+1}}
=\overline{(z_1\cdots z_k)}\;\bar z_{k+1}
=\bar z_1\cdots\bar z_k\,\bar z_{k+1}.
$$

Also, $\overline{\bar z}=z$: two reflections across the real axis return the point to its start.

## Modulus

The modulus $|z|$ is the length of the vector from the origin to $z$. For $z=x+iy$, multiplication by the conjugate gives

$$
|z|^2=z\bar z=(x+iy)(x-iy)=x^2-i^2y^2=x^2+y^2,
\qquad
|z|=\sqrt{x^2+y^2}.
$$

For complex $z,z_1,z_2$ and real $\alpha$:

1. $|z|\ge0$, with $|z|=0$ if and only if $z=0$.
2. $|\alpha z|=|\alpha||z|$.
3. $|z_1+z_2|\le |z_1|+|z_2|$, the triangle inequality.

### Proof of the triangle inequality

Both sides are nonnegative, so it is sufficient to compare their squares. Expand $|z_1+z_2|^2$ with the conjugate of a sum:

$$
\begin{aligned}
|z_1+z_2|^2
&=(z_1+z_2)\overline{(z_1+z_2)}\\
&=(z_1+z_2)(\bar z_1+\bar z_2)\\
&=|z_1|^2+z_1\bar z_2+z_2\bar z_1+|z_2|^2.
\end{aligned}
$$

By the conjugation rules, $z_2\bar z_1=\overline{z_1\bar z_2}$. A number plus its conjugate is twice its real part, so the two middle terms sum to $2\operatorname{Re}(z_1\bar z_2)$.

The real part of a number is at most its length: $\operatorname{Re}z\le|z|$ (Fig. 7). Thus $\operatorname{Re}(z_1\bar z_2)\le|z_1\bar z_2|=|z_1||z_2|$, and

$$
|z_1+z_2|^2\le |z_1|^2+2|z_1||z_2|+|z_2|^2
=(|z_1|+|z_2|)^2.
$$

Take the nonnegative square root of both sides to get the triangle inequality. Equality holds when $z_1\bar z_2$ is real and nonnegative, that is, when $z_1$ and $z_2$ point in the same direction.

![[Kyle Kabasares - Complex Variables - Modulus and the real projection.png|**Fig. 7** The real projection is bounded by the length of the vector representing $z$.]]

### Division with the conjugate

For $z_2\ne0$, multiply the numerator and the denominator by $\bar z_2$. This makes the denominator the real number $|z_2|^2$:

$$
\frac{z_1}{z_2}
=\frac{z_1}{z_2}\frac{\bar z_2}{\bar z_2}
=\frac{z_1\bar z_2}{|z_2|^2},
\qquad
z^{-1}=\frac{\bar z}{|z|^2}\quad(z\ne0).
$$

For $z=x+iy$ this is $z^{-1}=(x-iy)/(x^2+y^2)$, the same result as the linear system above.

The set $|z|=1$ contains all points at distance 1 from the origin.

![[Kyle Kabasares - Complex Variables - Unit circle in the complex plane.png|**Fig. 8** The set $|z|=1$ is the unit circle in the complex plane.]]

## Polar form

### Polar coordinates and the argument

For a point $(x,y)$, the polar coordinates $r,\theta$ satisfy

$$
x=r\cos\theta,\qquad y=r\sin\theta,\qquad r^2=x^2+y^2.
$$

![[Kyle Kabasares - Complex Variables - Cartesian and polar coordinates.png|**Fig. 9** The point $(x,y)$ is a distance $r$ from the origin at an angle $\theta$ to the positive real axis.]]

When $x\ne0$, $\tan\theta=y/x$. The formula $\theta=\tan^{-1}(y/x)$ gives the correct angle only in the right half plane ($x>0$), because $\tan^{-1}$ returns values in $(-\pi/2,\pi/2)$. In the other quadrants, use the signs of both coordinates to select the angle. For example, $(-1,-1)$ and $(1,1)$ have the same ratio $y/x=1$, but their angles differ by $\pi$. Adding $2\pi$ to $\theta$ does not change the point.

For $z=x+iy\ne0$, the lowercase $\arg z$ is the set of all angles of $z$. The uppercase $\operatorname{Arg}z$ is the principal argument, the unique angle with $-\pi<\operatorname{Arg}z\le\pi$:

$$
\arg z=\{\operatorname{Arg}z+2\pi k\mid k\in\mathbb Z\}.
$$

$\operatorname{Arg}z$ is defined on $\mathbb C\setminus\{0\}$ and is discontinuous on the negative real axis.

![[Kyle Kabasares - Complex Variables - Principal argument and negative real axis.png|**Fig. 10** Near the negative real axis the principal angle approaches $\pi$ from above the axis and $-\pi$ from below.]]

### Euler's formula

In polar form, $z=r\cos\theta+ir\sin\theta$. To write this more compactly, define the complex exponential by $e^z=e^{x+iy}=e^xe^{iy}$, and find $e^{iy}$ from the exponential series $e^x=\sum_{n=0}^\infty x^n/n!$.

Put $iy$ into the series and split it into even and odd powers. The powers of $i$ follow the pattern $i^{2n}=(-1)^n$ and $i^{2n+1}=i(-1)^n$:

$$
\begin{aligned}
e^{iy}
&=\sum_{n=0}^\infty\frac{(iy)^{2n}}{(2n)!}
+\sum_{n=0}^\infty\frac{(iy)^{2n+1}}{(2n+1)!}\\
&=\sum_{n=0}^\infty\frac{(-1)^n y^{2n}}{(2n)!}
+i\sum_{n=0}^\infty\frac{(-1)^n y^{2n+1}}{(2n+1)!}\\
&=\cos y+i\sin y.
\end{aligned}
$$

The last step identifies the Taylor series of cosine and sine. At $y=\pi$, Euler's formula gives $e^{i\pi}=-1$, or $e^{i\pi}+1=0$.

> [!note]
> The split into even and odd powers is valid because the exponential series converges absolutely. Without absolute convergence, splitting a series can fail. For example, $\sum_{n=0}^\infty(1+(-1))=0$ term by term, but the two separate series $\sum_{n=0}^\infty 1$ and $\sum_{n=0}^\infty(-1)$ both diverge.

### Products in exponential form

Write $z=x+iy=r(\cos\theta+i\sin\theta)=re^{i\theta}$. If $z_1=r_1e^{i\theta_1}$ and $z_2=r_2e^{i\theta_2}$, then

$$
z_1z_2=r_1r_2e^{i(\theta_1+\theta_2)}
=(x_1x_2-y_1y_2)+i(x_2y_1+x_1y_2).
$$

So multiplication multiplies the lengths and adds the angles.

**Check that both forms give the same modulus.** In polar form, the radii are nonnegative real numbers, so $|z_1z_2|=r_1r_2\,|e^{i(\theta_1+\theta_2)}|$. For every real $\theta$, $|e^{i\theta}|=|\cos\theta+i\sin\theta|=\sqrt{\cos^2\theta+\sin^2\theta}=1$. Thus $|z_1z_2|=r_1r_2$.

In Cartesian form, expand the two squares. The mixed terms $\mp2x_1x_2y_1y_2$ cancel:

$$
\begin{aligned}
|z_1z_2|^2
&=(x_1x_2-y_1y_2)^2+(x_2y_1+x_1y_2)^2\\
&=(x_1^2+y_1^2)(x_2^2+y_2^2)
=r_1^2r_2^2.
\end{aligned}
$$

The nonnegative square root gives $|z_1z_2|=r_1r_2$ again.

### Conjugate, inverse, quotient, and powers

The conjugate reverses the angle: $\bar z=re^{-i\theta}$. For nonzero $z=re^{i\theta}$, the inverse is

$$
\begin{aligned}
z^{-1}
&=(re^{i\theta})^{-1}=\frac1r e^{-i\theta}\\
&=\frac1r\bigl(\cos(-\theta)+i\sin(-\theta)\bigr)\\
&=\frac1r(\cos\theta-i\sin\theta)
=\frac{\bar z}{r^2}=\frac{\bar z}{|z|^2}.
\end{aligned}
$$

The third line uses that cosine is even and sine is odd. The result agrees with the Cartesian inverse.

Quotients and integer powers follow from the product rule:

$$
\frac{z_1}{z_2}=\frac{r_1}{r_2}e^{i(\theta_1-\theta_2)}
\quad(z_2\ne0),
\qquad
z^n=(re^{i\theta})^n=r^ne^{in\theta}
\quad(z\ne0,\ n\in\mathbb Z).
$$

### De Moivre's formula

With $r=1$, the power rule becomes De Moivre's formula:

$$
(\cos\theta+i\sin\theta)^n=\cos(n\theta)+i\sin(n\theta).
$$

To compute a power of a Cartesian number, use three steps: find the modulus, find an angle in the correct quadrant, then apply $r^ne^{in\theta}$.

**Example.** Evaluate $z^{-6}$ for $z=-\sqrt3-i$. The modulus is $\sqrt{(-\sqrt3)^2+(-1)^2}=2$. The point is in the third quadrant, so $\tan^{-1}$ of the ratio alone gives the wrong angle. The angles $7\pi/6$ and $-5\pi/6$ both describe the correct ray, and $-5\pi/6$ is the principal argument.

![[Kyle Kabasares - Complex Variables - Third quadrant arguments for minus square root of three minus i.png|**Fig. 11** The two labeled angles represent the same ray, and $-5\pi/6$ lies in the principal interval $(-\pi,\pi]$.]]

With the principal angle,

$$
(-\sqrt3-i)^{-6}=(2e^{-5\pi i/6})^{-6}
=2^{-6}e^{5\pi i}=-\frac1{64}.
$$

A first-quadrant angle such as $\pi/3$ would give $e^{-2\pi i}/64=1/64$, with the wrong sign. The quadrant check is necessary.

**Exercise (c).** For $z=(\sqrt3-i)^6$, the base has modulus $\sqrt{3+1}=2$. It lies in the fourth quadrant, so its angle is $\arctan(-1/\sqrt3)=-\pi/6$. Hence $z=(2e^{-i\pi/6})^6=2^6e^{-i\pi}=-64$. The principal interval $(-\pi,\pi]$ excludes $-\pi$, so $\operatorname{Arg}z=\pi$.

**Exercise 2.** For $1-i$, the modulus is $\sqrt{1^2+(-1)^2}=\sqrt2$ and the angle is $\arctan(-1)=-\pi/4$. Then

$$
(1-i)^6=(\sqrt2e^{-i\pi/4})^6
=8\bigl(\cos(-3\pi/2)+i\sin(-3\pi/2)\bigr)=8i.
$$

**Exercise 3.** Show that $e^{i\theta_1}e^{i\theta_2}\cdots e^{i\theta_n}=e^{i(\theta_1+\theta_2+\cdots+\theta_n)}$. For two factors, multiply in trigonometric form and use the addition formulas:

$$
\begin{aligned}
e^{i\theta_1}e^{i\theta_2}
&=(\cos\theta_1\cos\theta_2-\sin\theta_1\sin\theta_2)
+i(\sin\theta_1\cos\theta_2+\cos\theta_1\sin\theta_2)\\
&=\cos(\theta_1+\theta_2)+i\sin(\theta_1+\theta_2)=e^{i(\theta_1+\theta_2)}.
\end{aligned}
$$

For $n$ factors, use induction. If the rule holds for $k$ factors, combine the first $k$ factors into $e^{i(\theta_1+\cdots+\theta_k)}$ and apply the two-factor rule once more.

## Regions in the complex plane

Many theorems use small disks around a point. Fix a point $z_0\in\mathbb C$.

![[Kyle Kabasares - Complex Variables - Point in the real imaginary plane.png|**Fig. 12** The point $z_0$ is marked relative to the real and imaginary axes.]]

For real $\epsilon>0$, the $\epsilon$-neighborhood of $z_0$ is

$$
N_\epsilon(z_0)=\{z\in\mathbb C\mid |z-z_0|<\epsilon\}.
$$

It is the open disk of radius $\epsilon$ about $z_0$. The strict inequality excludes the boundary circle.

![[Kyle Kabasares - Complex Variables - Open epsilon neighborhood.png|**Fig. 13** The dotted circumference is at distance $\epsilon$ from the center $z_0$.]]

## Background: numbers, limits, and induction

This section collects the prerequisites that the course reviews before complex analysis.

### Sets of numbers

- The natural numbers are $\mathbb N=\{1,2,3,\ldots\}$.
- The integers $\mathbb Z=\{\ldots,-1,0,1,\ldots\}$ contain $\mathbb N$.
- The rational numbers are $\mathbb Q=\{p/q\mid p,q\in\mathbb Z,\ q\ne0\}$.
- The irrational numbers include $\sqrt2$, the diagonal of the unit square.

![[Kyle Kabasares - Complex Variables - Unit square with diagonal square root of two.png|**Fig. 14** A unit square has diagonal length $\sqrt2$.]]

**Proof that $\sqrt2$ is irrational.** Use contradiction. Assume $\sqrt2=p/q$ with integers $p,q$, $q\ne0$, and the fraction in lowest terms. Then $p^2=2q^2$, so $p^2$ is even and therefore $p$ is even. Write $p=2m$. Then $4m^2=2q^2$, so $q^2=2m^2$ and $q$ is also even. This contradicts lowest terms.

The real numbers $\mathbb R$ are the rational numbers together with their accumulation points, the limits of rational approximations. The complex numbers $\mathbb C=\{a+ib\mid a,b\in\mathbb R\}$ are the algebraic completion of the reals.

### Limits of sequences

Let $\{a_n\}$ be a sequence in a set $X$ with a distance. The sequence converges to $L$ if for every $\epsilon>0$ there is an $N>0$ such that $|a_n-L|<\epsilon$ for every $n>N$. Here the absolute difference is the distance.

![[Kyle Kabasares - Complex Variables - Sequence values and reference limit.png|**Fig. 15** The sketch marks early sequence terms, the index $N$, and the horizontal reference level $L$.]]

The limit does not always belong to $X$. For example, $a_n=(1+1/n)^n$ is a sequence of rational numbers, but its limit $e$ is irrational.

### Proof by induction

Induction proves a statement for every $n\ge1$ in two steps: prove it for $n=1$, then prove that the case $k$ implies the case $k+1$.

**Sum of odd numbers.** Show $1+3+5+\cdots+(2n-1)=n^2$ for every $n\ge1$.

1. For $n=1$, the sum is $1=1^2$.
2. Let $a_k=1+3+\cdots+(2k-1)$ and suppose $a_k=k^2$. The next odd number is $2(k+1)-1=2k+1$, so

$$
a_{k+1}=a_k+2(k+1)-1=k^2+2k+1=(k+1)^2.
$$

**Factorial bound.** Prove $n!\le n^n$ for every integer $n\ge1$. At $n=1$, $1!=1^1$. For the inductive step, assume $k!\le k^k$ for some integer $k\ge1$. Then, because $k<k+1$,

$$
(k+1)!=k!(k+1)\le k^k(k+1)
\le(k+1)^k(k+1)=(k+1)^{k+1}.
$$

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{u}$ | $\unit{K}$ | Temperature | Field in the steady heat example. |

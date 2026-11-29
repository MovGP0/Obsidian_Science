---
title: "Residues and real integrals by contour deformation"
---

> [!TLDR]
> Extract residues at isolated singularities and handle real integrals using large arcs and, where required, a small indentation. The residue theorem reduces a closed contour integral to the coefficients of $1/(z-z_k)$ in the Laurent series.

## Overview

The Cauchy integral formula handles one singular point of a special form. Laurent series handle every isolated singular point. Only one coefficient of the series, the residue, survives in a closed contour integral. This gives the residue theorem, which also evaluates many real integrals.

The note uses this order:

1. Laurent series and how to find them;
2. isolated singular points and their classification;
3. the residue and the residue theorem;
4. practical formulas for residues;
5. real integrals of rational functions, and principal values with a pole on the real axis.

## Laurent series

### The theorem

> [!note]
> **Laurent's theorem.** Suppose $f$ is analytic throughout the annulus $R_1<|z-z_0|<R_2$. Let $C$ be a positively oriented simple closed contour around $z_0$ in that annulus. Then at every point of the annulus
>
> $$
> f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n+
> \sum_{n=1}^{\infty}\frac{b_n}{(z-z_0)^n},
> \tag{1}
> $$
>
> with the coefficients
>
> $$
> \begin{aligned}
> a_n&=\frac1{2\pi i}\int_C\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}\,d\zeta,
> &&n=0,1,2,\ldots,\\
> b_n&=\frac1{2\pi i}\int_C\frac{f(\zeta)}{(\zeta-z_0)^{1-n}}\,d\zeta,
> &&n=1,2,\ldots.
> \end{aligned}
> $$

A Laurent series is a Taylor series that also has negative powers. The negative powers are necessary because $f$ need not be analytic inside the inner circle $|z-z_0|=R_1$.

Replace $n$ by $-n$ in the second sum of (1). It becomes $\sum_{n=-\infty}^{-1}b_{-n}(z-z_0)^n$, where $b_{-n}=(2\pi i)^{-1}\int_C f(\zeta)/(\zeta-z_0)^{n+1}\,d\zeta$ for $n=-1,-2,\ldots$. Define

$$
c_n=
\begin{cases}
b_{-n},&n\le-1,\\
a_n,&n\ge0.
\end{cases}
$$

This gives the equivalent, shorter form

$$
f(z)=\sum_{n=-\infty}^{\infty}c_n(z-z_0)^n,\qquad
c_n=\frac1{2\pi i}\int_C\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}\,d\zeta,\qquad n\in\mathbb Z.
\tag{4}
$$

Both (1) and (4) are Laurent series representations. The **principal part** of a Laurent series is the sum of its negative-power terms.

### Finding Laurent series

In practice we rarely use the coefficient integrals to find a series. Instead we change known series (geometric, exponential, sine). Because the Laurent series on a given annulus is unique, any correct method gives the same series. Then the integral formula works the other way: a known coefficient gives the value of an integral.

**Example 1.** For $e^{1/z}$, substitute $1/z$ into $e^z=1+z+z^2/2!+z^3/3!+\cdots$:

$$
e^{1/z}
=\sum_{n=0}^{\infty}\frac1{z^n n!}
=1+\frac1z+\frac1{2!z^2}+\frac1{3!z^3}+\cdots,\qquad 0<|z|<\infty.
$$

The coefficient of $1/z$ is $b_1=1$. For a positively oriented simple closed contour $\Gamma$ around the origin, the coefficient formula gives

$$
1=b_1=\frac{1}{2\pi i}\int_\Gamma e^{1/z}\,dz,
\qquad
\int_\Gamma e^{1/z}\,dz=2\pi i.
$$

For $e^{1/z^2}=1+1/z^2+1/(2!z^4)+\cdots$, there is no $1/z$ term, so $b_1=0$ and the integral is zero.

**Example 2.** The function $f(z)=1/(z-i)^2$ is already a Laurent series centered at $i$ for $0<|z-i|<\infty$. Its only nonzero coefficient is $c_{-2}=1$. To check with the coefficient formula, take the positively oriented circle $C$ given by $|z-i|=R$:

$$
c_n=\frac1{2\pi i}\int_C\frac{dz}{(z-i)^{n+3}},\qquad
\int_C\frac{dz}{(z-i)^{n+3}}=
\begin{cases}
0,&n\ne-2,\\
2\pi i,&n=-2.
\end{cases}
$$

The integral is nonzero only when the exponent $n+3$ equals $1$, that is, for $n=-2$.

**Example 3.** Find the series in powers of $z$ for

$$
f(z)=-\frac1{(z-1)(z-2)}=\frac1{z-1}-\frac1{z-2}.
$$

The singular points $1$ and $2$ divide the plane into three regions centered at $0$: $D_1:|z|<1$, $D_2:1<|z|<2$, and $D_3:2<|z|<\infty$. Each region has its own series. In each, use the geometric series $1/(1-w)=\sum_{n=0}^{\infty}w^n$ with a ratio $w$ of modulus less than 1.

![[Kyle Kabasares - Complex Variables - Disk D1 and annulus D2 in the final review.png|**Fig. 135** The circles of radii $1$ and $2$ bound the disk $D_1$ and annulus $D_2$.]]

In $D_1$, $|z|<1$ and $|z/2|<1$, so expand both partial fractions in nonnegative powers:

$$
\begin{aligned}
\frac1{z-1}&=-\sum_{n=0}^{\infty}z^n,\\
-\frac1{z-2}&=\frac1{2-z}=\frac12\sum_{n=0}^{\infty}\frac{z^n}{2^n},\\
f(z)&=\sum_{n=0}^{\infty}\left(\frac1{2^{n+1}}-1\right)z^n,\qquad |z|<1.
\end{aligned}
$$

In $D_2$, $1<|z|<2$, the ratios $1/z$ and $z/2$ both have modulus less than $1$:

$$
\begin{aligned}
f(z)
&=\frac1z\frac1{1-1/z}+\frac12\frac1{1-z/2}\\
&=\sum_{n=0}^{\infty}\frac1{z^{n+1}}+\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}
=\sum_{n=1}^{\infty}\frac1{z^n}+\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}.
\end{aligned}
$$

In $D_3$, $2<|z|<\infty$, both $2/z$ and $1/z$ have modulus less than $1$. Expand both partial fractions in inverse powers:

$$
\begin{aligned}
f(z)
&=\frac1z\frac1{1-1/z}-\frac1z\frac1{1-2/z}\\
&=\sum_{n=0}^{\infty}\frac1{z^{n+1}}-\sum_{n=0}^{\infty}\frac{2^n}{z^{n+1}}
=\sum_{n=1}^{\infty}\frac{1-2^{n-1}}{z^n}.
\end{aligned}
$$

**Example 4.** Expand $f(z)=z^2\sin(1/z^2)$ with the exponential form of sine:

$$
\begin{aligned}
f(z)
&=\frac{z^2}{2i}\left(e^{iz^{-2}}-e^{-iz^{-2}}\right)\\
&=\frac{z^2}{2i}\sum_{n=0}^{\infty}
\frac{i^n z^{-2n}}{n!}\bigl(1-(-1)^n\bigr).
\end{aligned}
$$

Only odd indices remain. Replace $n$ by $2k+1$, so $1-(-1)^{2k+1}=2$ and $i^{2k+1}/i=(-1)^k$. Then

$$
f(z)=\sum_{k=0}^{\infty}\frac{(-1)^k z^{-4k}}{(2k+1)!}
=1+\sum_{k=1}^{\infty}\frac{(-1)^k}{(2k+1)!\,z^{4k}},
\qquad 0<|z|<\infty.
$$

The substitution $w=1/z^2$ in $\sin w=\sum(-1)^kw^{2k+1}/(2k+1)!$ gives the same series directly.

**Example 5.** Find the Laurent series for $e^z/(z+1)^2$ about $z_0=-1$, valid for $0<|z+1|<\infty$. Start with the Taylor series of $e^z$ at $-1$. All derivatives have the value $e^{-1}$ there, so

$$
e^z=\frac1e\sum_{n=0}^{\infty}\frac{(z+1)^n}{n!}.
$$

Divide by $(z+1)^2$:

$$
\frac{e^z}{(z+1)^2}=\frac1e\sum_{n=0}^{\infty}\frac{(z+1)^{n-2}}{n!}.
$$

The terms $n=0$ and $n=1$ give the two negative powers. Reindex the other terms with $n\to n+2$:

$$
\frac{e^z}{(z+1)^2}
=\frac1e\left(
\frac1{(z+1)^2}+\frac1{z+1}+
\sum_{n=0}^{\infty}\frac{(z+1)^n}{(n+2)!}\right).
$$

## Isolated singular points

### Definition and classification

A point $z_0$ is an **isolated singularity** of $f$ if $f$ is analytic in a punctured disk $0<|z-z_0|<r$ for some $r>0$, but not at $z_0$.

![[Kyle Kabasares - Complex Variables - Punctured disk about an isolated singularity.png|**Fig. 136** The dashed circle of radius $r$ surrounds the excluded point $z_0$.]]

Not every singular point is isolated. For example, $1/\sin(\pi/z)$ has singular points at $z=1/n$ for every nonzero integer $n$. For any $\delta>0$, choose $n$ with $1/n<\delta$. This puts a singular point inside every punctured disk around $0$, so $0$ is not isolated.

On the punctured disk, Laurent's theorem gives

$$
f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n+
\underbrace{\left(\frac{b_1}{z-z_0}+\frac{b_2}{(z-z_0)^2}+\cdots\right)}_{\text{principal part}}.
$$

The principal part decides the type of singularity:

1. If every $b_j=0$, then $z_0$ is a **removable singularity**.
2. If $b_m\ne0$ and $b_j=0$ for all $j>m$, then $z_0$ is a **pole of order $m$**. A pole of order $1$ is a **simple pole**.
3. If infinitely many $b_j$ are nonzero, then $z_0$ is an **essential singularity**.

For example, $e^{1/z}$ and $z^2\sin(1/z^2)$ have essential singularities at $0$, and $e^z/(z+1)^2$ has a pole of order $2$ at $-1$.

**Example.** Classify the singularity at $z=0$ of $f(z)=(e^z-1)/z$. Expand $e^z$; the constant terms in the numerator cancel:

$$
f(z)=\frac{1}{z}\left(z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots\right)
=1+\frac{z}{2!}+\frac{z^2}{3!}+\cdots.
$$

All negative-power coefficients are zero, so $0$ is a removable singularity. Remove it by defining

$$
f(z)=
\begin{cases}
(e^z-1)/z,&z\ne0,\\
1,&z=0.
\end{cases}
$$

### Removable singularities: the boundedness test

> [!note]
> If $f$ is analytic on $0<|z-z_0|<r$ and $|f(z)|$ stays bounded as $z\to z_0$, then $z_0$ is a removable singularity.

**Proof.** The idea: multiply by $(z-z_0)^2$ to get a function that is analytic at $z_0$ too, then divide again. Define

$$
g(z)=
\begin{cases}
(z-z_0)^2 f(z),&0<|z-z_0|<r,\\
0,&z=z_0.
\end{cases}
$$

The function $g$ is analytic on the punctured disk. It is also differentiable at $z_0$, because $f$ is bounded:

$$
\lim_{z\to z_0}\frac{g(z)-g(z_0)}{z-z_0}
=\lim_{z\to z_0}(z-z_0)f(z)=0.
$$

So $g$ is analytic on $|z-z_0|<r$ and has a Taylor series $g(z)=g_0+g_1(z-z_0)+g_2(z-z_0)^2+\cdots$. Since $g(z_0)=g'(z_0)=0$, the first two coefficients are zero:

$$
g(z)=g_2(z-z_0)^2+g_3(z-z_0)^3+\cdots.
$$

On the punctured disk,

$$
f(z)=\frac{g(z)}{(z-z_0)^2}=g_2+g_3(z-z_0)+\cdots.
$$

Define $f(z_0)=g_2$. The power series then gives an analytic extension to $|z-z_0|<r$, so the singularity is removable.

### Poles: the infinite-limit test

> [!note]
> If $\lim_{z\to z_0}|f(z)|=\infty$, then $z_0$ is a pole: $f(z)=H(z)/(z-z_0)^m$ with $H$ analytic and $H(z_0)\ne0$.

**Proof.** Choose $r>0$ so small that $|f(z)|>1$ on $0<|z-z_0|<r$.

![[Kyle Kabasares - Complex Variables - Approaching a pole from the punctured disk.png|**Fig. 137** Arrows from several directions point toward the isolated point $z_0$.]]

Then $g=1/f$ is analytic there and $|g|<1$. By the boundedness test, $g$ extends analytically to $z_0$, with $g(z_0)=0$ because $|f(z)|\to\infty$. Let $m$ be the order of this zero. (For example, if $f(z)=1/(z-z_0)^3$, then $g(z)=(z-z_0)^3$ and $m=3$.)

Write $g(z)=(z-z_0)^m h(z)$ with $h$ analytic on the disk and $h(z_0)\ne0$. The function $g=1/f$ is not zero on the punctured disk, so $h$ is not zero anywhere on the disk. Thus $H=1/h$ is analytic on the disk with $H(z_0)\ne0$, and

$$
f(z)=\frac1{g(z)}=\frac1{(z-z_0)^m h(z)}
=\frac{H(z)}{(z-z_0)^m}.
$$

Expanding $H$ in its Taylor series shows that the principal part ends at the term $H(z_0)/(z-z_0)^m$. So $f$ has a pole of order $m$.

### Poles and zeros

An isolated singularity $z_0$ is a pole of order $m$ if and only if

$$
f(z)=\frac{g(z)}{(z-z_0)^m}
$$

near $z_0$, with $g$ analytic near $z_0$ and $g(z_0)\ne0$.

A **zero of order $m$** at $z_0$ means $f(z_0)=f'(z_0)=\cdots=f^{(m-1)}(z_0)=0$ and $f^{(m)}(z_0)\ne0$. Then $f(z)=(z-z_0)^mg(z)$ with $g(z_0)\ne0$. For example, $(z-z_0)^m$ has a zero of order $m$, and its reciprocal has a pole of order $m$. The function $(1+z)^3$ has a zero of order $3$ at $z=-1$.

> [!note]
> **Theorem.** If $p$ and $q$ are analytic at $z_0$, $p(z_0)\ne0$, and $q$ has a zero of order $m$ at $z_0$, then $p/q$ has a pole of order $m$ there.

**Proof.** Write $q(z)=(z-z_0)^m g(z)$, where $g$ is analytic and nonzero at $z_0$. Then

$$
\frac{p(z)}{q(z)}=\frac{p(z)/g(z)}{(z-z_0)^m},
$$

and $p/g$ is analytic and nonzero at $z_0$.

For example, $(z-2)^2$ has first derivative $2(z-2)$ and second derivative $2$. So its zero at $2$ has order $2$, and $1/(z-2)^2$ has a pole of order $2$.

## The residue theorem

### The residue

If $z_0$ is an isolated singularity of $f$, the coefficient $b_1$ of $1/(z-z_0)$ in the Laurent series on a punctured disk about $z_0$ is the **residue** of $f$ at $z_0$, written $\operatorname{Res}_{z=z_0} f(z)$. By Laurent's theorem, for a positively oriented contour $C$ in the punctured disk around $z_0$,

$$
\operatorname{Res}_{z=z_0}f(z)=b_1=\frac1{2\pi i}\int_C f(z)\,dz.
$$

**Why only $b_1$ survives.** Integrate each term of the Laurent series over a circle $|z-z_0|=s$, $z=z_0+se^{i\theta}$, $0\le\theta\le2\pi$. For an integer $j\ne-1$,

$$
\begin{aligned}
\frac1{2\pi i}\int_{|z-z_0|=s}(z-z_0)^j\,dz
&=\frac{s^{j+1}}{2\pi}\int_0^{2\pi}e^{i(j+1)\theta}\,d\theta\\
&=\frac{s^{j+1}}{2\pi}
\frac{e^{2\pi i(j+1)}-1}{i(j+1)}=0.
\end{aligned}
$$

For $j=-1$, the same parametrization gives $(2\pi)^{-1}\int_0^{2\pi}d\theta=1$. So integration around $z_0$ removes every term except $b_1/(z-z_0)$. This is the origin of the name "residue": it is what remains.

### The theorem and its proof

> [!note]
> **Cauchy's residue theorem.** Let $C$ be a positively oriented simple closed contour. If $f$ is analytic on and inside $C$ except for finitely many points $z_1,\ldots,z_n$ inside $C$, then
>
> $$
> \int_C f(z)\,dz=2\pi i\sum_{k=1}^n\operatorname{Res}_{z=z_k}f(z).
> $$

Singular points outside $C$ do not contribute. The contour must not pass through a singular point.

**Proof.** Draw disjoint small circles $C_k$ about the singularities inside $C$, all positively oriented. Let $\Omega$ be the region inside $C$ and outside the small disks.

![[Kyle Kabasares - Complex Variables - Small residue contours inside C.png|**Fig. 138** Each small contour encloses one singularity $z_k$ inside the outer contour $C$.]]

![[Kyle Kabasares - Complex Variables - Punctured region Omega inside gamma.png|**Fig. 139** The region $\Omega$ lies between $\gamma$ and the small circles. A singularity drawn outside $\gamma$ contributes no residue.]]

The function $f$ is analytic on $\Omega$ and its boundary, so by the Cauchy–Goursat theorem for multiply connected regions, the integral over the boundary of $\Omega$ is zero. As parts of this boundary, the inner circles have the opposite (clockwise) orientation:

$$
\int_C f(z)\,dz-\sum_{k=1}^n\int_{C_k}f(z)\,dz=0.
$$

This is contour deformation: the outer contour can shrink onto the small circles. On each small circle, the residue formula gives $\int_{C_k}f(z)\,dz=2\pi i\operatorname{Res}_{z=z_k}f(z)$. Thus

$$
\int_C f(z)\,dz
=\sum_{k=1}^n\int_{C_k}f(z)\,dz
=2\pi i\sum_{k=1}^n\operatorname{Res}_{z=z_k}f(z).
$$

## Computing residues

You do not need the full Laurent series to find a residue. At a pole, the following formulas are faster.

### Pole of order $m$

> [!note]
> If $f(z)=H(z)/(z-z_0)^m$ with $H$ analytic at $z_0$ and $H(z_0)\ne0$, then
>
> $$
> \operatorname{Res}_{z=z_0}f(z)=\frac{H^{(m-1)}(z_0)}{(m-1)!}
> =\frac1{(m-1)!}\lim_{z\to z_0}
> \frac{d^{m-1}}{dz^{m-1}}\bigl[(z-z_0)^m f(z)\bigr].
> $$
>
> For a simple pole ($m=1$), $\operatorname{Res}_{z=z_0}f(z)=H(z_0)=\lim_{z\to z_0}(z-z_0)f(z)$.

**Proof.** Expand $H$ in its Taylor series, $H(z)=\sum_{k=0}^{\infty}h_k(z-z_0)^k$ for $|z-z_0|<r$. Divide by $(z-z_0)^m$:

$$
f(z)=\frac{h_0}{(z-z_0)^m}+\cdots+\frac{h_{m-1}}{z-z_0}
+h_m+h_{m+1}(z-z_0)+\cdots
$$

for $0<|z-z_0|<r$. The coefficient of $1/(z-z_0)$ is $h_{m-1}$. Differentiate the Taylor series of $H$ $m-1$ times and evaluate at $z_0$: only $(m-1)!\,h_{m-1}$ remains. Therefore

$$
\operatorname{Res}_{z=z_0}f(z)=h_{m-1}=\frac{H^{(m-1)}(z_0)}{(m-1)!}.
$$

The limit form says the same thing. For $m=1$, multiply the Laurent series by $z-z_0$. This gives $b_1+\sum_{n=0}^{\infty}a_n(z-z_0)^{n+1}$, whose limit at $z_0$ is $b_1$. For $m=2$, multiply by $(z-z_0)^2$:

$$
(z-z_0)^2 f(z)=b_2+b_1(z-z_0)+\sum_{n=0}^{\infty}a_n(z-z_0)^{n+2}.
$$

Differentiate once and let $z\to z_0$. Only $b_1$ remains.

### Simple pole of a quotient

> [!note]
> Let $p$ and $q$ be analytic at $z_0$, with $p(z_0)\ne0$, $q(z_0)=0$, and $q'(z_0)\ne0$. Then $p/q$ has a simple pole at $z_0$ and
>
> $$
> \operatorname{Res}_{z=z_0}\frac{p(z)}{q(z)}=\frac{p(z_0)}{q'(z_0)}.
> $$

**Proof.** The condition $q'(z_0)\ne0$ means that the zero of $q$ is simple. From the Taylor series of $q$ at its simple zero, write $q(z)=(z-z_0)P(z)$ with $P$ analytic. Then

$$
P(z_0)=\lim_{z\to z_0}\frac{q(z)}{z-z_0}
=\lim_{z\to z_0}\frac{q(z)-q(z_0)}{z-z_0}=q'(z_0)\ne0.
$$

Now $p/q=(p/P)/(z-z_0)$, so the residue is $p(z_0)/P(z_0)=p(z_0)/q'(z_0)$.

The same idea is L'Hôpital's rule for analytic functions: if $f$ and $g$ are analytic at $\alpha$, $f(\alpha)=g(\alpha)=0$, and $g'(\alpha)\ne0$, then $\lim_{z\to\alpha}f(z)/g(z)=f'(\alpha)/g'(\alpha)$. Indeed, $\lim_{z\to z_0}(z-z_0)p(z)/q(z)=p(z_0)/q'(z_0)$.

### Examples

**Example.** Find the residue of $e^z/(z-1)^3$ at $z_0=1$. Here $H(z)=e^z$ and $m=3$, so the residue is $H''(1)/2!=e/2$. As a check, use $e^z=e\,e^{z-1}=e\sum_{n=0}^{\infty}(z-1)^n/n!$:

$$
\frac{e^z}{(z-1)^3}
=\frac{e}{(z-1)^3}+\frac{e}{(z-1)^2}
+\frac{e}{2!(z-1)}+\frac{e}{3!}+\cdots.
$$

The coefficient of $1/(z-1)$ is $e/2$.

**Example.** Find the residue of $f(z)=\sin z/(z^2+4)^2$ at $z_0=-2i$. Factor the denominator:

$$
f(z)=\frac{g(z)}{(z+2i)^2},\qquad
g(z)=\frac{\sin z}{(z-2i)^2}.
$$

Since $g$ is analytic and nonzero at $-2i$, the pole has order $2$, and the residue is $g'(-2i)$:

$$
g'(z)=\frac{(z-2i)\cos z-2\sin z}{(z-2i)^3}.
$$

At $z=-2i$: $z-2i=-4i$, $(-4i)^3=64i$, $\cos(-2i)=\cosh2$, and $\sin(-2i)=-i\sinh2$. Thus

$$
\operatorname{Res}_{z=-2i}f(z)=\frac{-4i\cosh2+2i\sinh2}{64i}
=\frac{\sinh2-2\cosh2}{32}\approx-0.1218.
$$

**Example 1.** For $f(z)=1/[z^2(1+z)]$, the isolated singularities are $0$ and $-1$. For $0<|z|<1$, use the geometric series:

$$
f(z)=\frac1{z^2}\sum_{n=0}^{\infty}(-1)^n z^n
=\frac1{z^2}-\frac1z+1-z+\cdots.
$$

There is a pole of order $2$ at $0$ with residue $-1$. At $-1$ the pole is simple, with residue $1/(-1)^2=1$. For a contour around both poles, the integral is $2\pi i(-1+1)=0$.

**More examples.** The table uses positively oriented contours around the listed poles. For $(z+1)/(z-1)$, the numerator is analytic and nonzero at $1$, so $z=1$ is a simple pole with residue $1+1=2$. The second function factors as $1/(z+z^2)=1/[z(1+z)]$.

| $f(z)$ | Singular points | Type | Residues | $\int_C f(z)\,dz$ |
| --- | --- | --- | --- | --- |
| $(z+1)/(z-1)$ | $1$ | Simple pole | $2$ | $4\pi i$ |
| $1/[z(1+z)]$ | $0,-1$ | Two simple poles | $1$ at $0$, $-1$ at $-1$ | $0$ |
| $e^{-z}/z^2$ | $0$ | Pole of order $2$ | $-1$ | $-2\pi i$ |

**Example.** On the positively oriented unit circle, evaluate $\int_C e^z/(e^z-1)\,dz$. Take $p(z)=e^z$, $q(z)=e^z-1$, and $q'(z)=e^z$. The zeros of $q$ are $2\pi ni$, $n\in\mathbb Z$, and only $0$ is inside the unit circle. Thus

$$
\int_C\frac{e^z}{e^z-1}\,dz
=2\pi i\operatorname{Res}_{z=0}\frac{e^z}{e^z-1}
=2\pi i\left.\frac{e^z}{e^z}\right|_{z=0}
=2\pi i.
$$

**7(b).** Evaluate $\int_C e^z/(z^2+1)\,dz$ on the positively oriented circle of radius 2 in Fig. 140.

![[Kyle Kabasares - Complex Variables - Outer circle and small loops around plus and minus i.png|**Fig. 140** The radius-$2$ circle encloses both poles. A small loop surrounds each of $i$ and $-i$.]]

Factor $z^2+1=(z+i)(z-i)$. Both simple poles are inside $C$. The contribution from $i$ is $2\pi i\,e^i/(2i)=\pi e^i$. The contribution from $-i$ is $2\pi i\,e^{-i}/(-2i)=-\pi e^{-i}$. Thus

$$
\int_C\frac{e^z}{z^2+1}\,dz=\pi e^i-\pi e^{-i}=\pi(e^i-e^{-i})=2\pi i\sin1.
$$

**7(c).** Evaluate $\int_C\sin z/(z+i)^4\,dz$ for a positively oriented contour around $-i$. The pole has order $4$ with $H(z)=\sin z$, and $H'''(z)=-\cos z$. With $\cos(-i)=(e+e^{-1})/2=\cosh1$,

$$
\int_C\frac{\sin z}{(z+i)^4}\,dz
=\frac{2\pi i}{3!}(-\cos(-i))
=-\frac{\pi i}{3}\cosh1.
$$

## Real integrals

### Integrals of rational functions

Let $p(z)=a_nz^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0$ be a polynomial of degree $n$, with $a_n\ne0$.

**Polynomial facts.** If $p(\alpha)=0$, then $p(z)=(z-\alpha)q(z)$ with $q$ of degree $n-1$. So a polynomial of degree $n$ has at most $n$ distinct roots. For large $|z|$, the leading term dominates:

$$
\lim_{|z|\to\infty}\left|\frac{p(z)}{z^n}\right|
=\lim_{|z|\to\infty}\left|a_n+\frac{a_{n-1}}z+\cdots+\frac{a_0}{z^n}\right|
=|a_n|.
$$

Hence on $|z|=R$ for sufficiently large $R$,

$$
\tfrac12|a_n|R^n\le |p(z)|\le 2|a_n|R^n.
$$

**The method.** Suppose $P$ and $Q$ are polynomials that are real on the real axis, $Q(x)\ne0$ for all real $x$, and $\deg Q\ge\deg P+2$. To find $\int_{-\infty}^{\infty}P(x)/Q(x)\,dx$, close the interval $[-R,R]$ with the upper semicircle $\gamma_R$.

![[Kyle Kabasares - Complex Variables - Upper contour for a rational real integral.png|**Fig. 141** The contour follows the real interval from $-R$ to $R$ and returns on the upper arc.]]

Write $n=\deg P$ and $m=\deg Q$, with leading coefficients $a_n$ and $b_m$. For large enough $R$, the arc avoids the zeros of $Q$, and the polynomial bounds give

$$
\left|\frac{P(z)}{Q(z)}\right|
\le\frac{2|a_n|R^n}{\frac12|b_m|R^m}
\le 4\left|\frac{a_n}{b_m}\right|R^{-2}.
$$

The ML inequality bounds the arc integral by a constant times $\pi R/R^2$, which tends to zero. In the limit, the contour integral is the real integral, and the residue theorem gives

$$
\int_{-\infty}^{\infty}\frac{P(x)}{Q(x)}\,dx
=2\pi i\sum_{\operatorname{Im}z_k>0}\operatorname{Res}_{z=z_k}(P/Q).
$$

The condition $\deg Q\ge\deg P+2$ is what makes the arc vanish: the integrand decays like $R^{-2}$, faster than the arc length $\pi R$ grows.

**Example.** Evaluate $\int_{-\infty}^{\infty}x^2/[(1+x^2)(4+x^2)]\,dx$. Use $P(z)=z^2$ and $Q(z)=(1+z^2)(4+z^2)$. The denominator has degree $4$ and the numerator has degree $2$, so the degree condition holds. Here

$$
Q'(z)=2z(4+z^2)+(1+z^2)2z.
$$

The zeros of $Q$ are $\pm i,\pm2i$. Only $i$ and $2i$ are in the upper half plane, and both are simple. With the quotient rule:

$$
\begin{aligned}
\operatorname{Res}_{z=i}(P/Q)&=\frac{P(i)}{Q'(i)}=\frac{-1}{3(2i)}=-\frac1{6i},\\
\operatorname{Res}_{z=2i}(P/Q)&=\frac{P(2i)}{Q'(2i)}=\frac{-4}{(-3)(4i)}=\frac1{3i}.
\end{aligned}
$$

Thus

$$
\int_{-\infty}^{\infty}\frac{x^2}{(1+x^2)(4+x^2)}\,dx
=2\pi i\left(-\frac1{6i}+\frac1{3i}\right)
=\frac{\pi}{3}.
$$

**Example.** Evaluate $\int_0^\infty dx/(x^2+1)^2$. The integrand is even, so the integral is half the integral over the full real axis. Set

$$
f(z)=\frac1{(z^2+1)^2}=\frac1{(z+i)^2(z-i)^2}.
$$

![[Kyle Kabasares - Complex Variables - Upper semicircle enclosing the double pole at i.png|**Fig. 142** The upper contour encloses $i$ and leaves $-i$ below the real axis.]]

For the upper pole, write $f(z)=\phi(z)/(z-i)^2$ with $\phi(z)=1/(z+i)^2$. The pole has order 2, so the residue at $i$ is $\phi'(i)$. Then

$$
\begin{aligned}
\int_0^\infty\frac{dx}{(x^2+1)^2}
&=\frac12\cdot2\pi i\,\phi'(i)
=\frac12(2\pi i)\left.\frac{-2}{(z+i)^3}\right|_{z=i}\\
&=\frac12(2\pi i)\frac{-2}{-8i}=\frac\pi4.
\end{aligned}
$$

### A pole on the real axis

If $f$ has a pole on the real axis, the real integral does not converge in the usual sense. We use the **principal value**: remove a symmetric interval $(x_0-\rho,x_0+\rho)$ around the pole and let $\rho\to0$. In the contour, replace that interval by a small half circle.

Suppose $f$ has a simple pole at $z=x_0$ with residue $B_0$, and Laurent series on $0<|z-x_0|<R_0$. Let $C_\rho$ be the upper half of the circle $|z-x_0|=\rho$, $0<\rho<R_0$, traversed clockwise.

> [!note]
> **Lemma.** For the clockwise upper half circle $C_\rho$ centered at the simple pole $x_0$,
>
> $$
> \lim_{\rho\to0^+}\int_{C_\rho} f(z)\,dz=-\pi i B_0.
> $$

**Intuition.** A full small circle around the pole picks up $2\pi i B_0$. A half circle picks up half of this, $\pi i B_0$. The clockwise direction gives the minus sign. This is why a pole on the axis counts with $\pi i$, not $2\pi i$, in the principal-value rule below.

![[Kyle Kabasares - Complex Variables - Upper semicircle centered on a real pole.png|**Fig. 143** The small upper semicircle has radius $\rho$ and center $z_0=x_0$ on the real axis.]]

**Proof.** Write $f(z)=g(z)+B_0/(z-x_0)$ on the punctured disk, with $g$ analytic on the full disk. Then

$$
\int_{C_\rho} f(z)\,dz
=\int_{C_\rho}g(z)\,dz+B_0\int_{C_\rho}\frac{dz}{z-x_0}.
$$

For a fixed small $\rho_0$, choose $M\ge0$ with $|g(z)|\le M$ for $|z-x_0|\le\rho_0$. If $0<\rho<\rho_0$, the ML inequality gives $\left|\int_{C_\rho}g(z)\,dz\right|\le M\pi\rho$, which tends to zero.

![[Kyle Kabasares - Complex Variables - Clockwise arc used in the ML estimate.png|**Fig. 144** The arc has length $\pi\rho$ and is traversed from left to right.]]

For the pole term, put $z=x_0+\rho e^{i\theta}$ and let $\theta$ decrease from $\pi$ to $0$.

![[Kyle Kabasares - Complex Variables - Clockwise arc from argument pi to zero.png|**Fig. 145** The arc starts at angle $\pi$ and ends at angle $0$ relative to $x_0$.]]

$$
B_0\int_{C_\rho}\frac{dz}{z-x_0}
=B_0\int_\pi^0\frac{i\rho e^{i\theta}}{\rho e^{i\theta}}\,d\theta
=-B_0\int_0^\pi i\,d\theta
=-B_0\pi i.
$$

This term does not depend on $\rho$, so the limit is $-\pi iB_0$.

### Principal value example

Evaluate $\operatorname{PV}\int_{-\infty}^{\infty}x/(x^3-8)\,dx$. The integrand has a simple pole at $x=2$ on the real axis.

Near $x=2$, $x/(x^3-8)\approx1/(6(x-2))$. The graph has a large negative spike to the left of $2$ and a large positive spike to the right. Each spike alone gives a divergent integral, because $\int dx/(x-2)$ diverges at $2$. If we remove a symmetric interval $[2-\rho,2+\rho]$, the two spikes cancel to leading order, and the limit exists.

```graph
bounds: [-6.8, 3.4, 10.8, -3.4]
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
  {type: polygon, def: [[1.6, -3.3], [2.4, -3.3], [2.4, 3.3], [1.6, 3.3]], att: {fillColor: '#bbbbbb', fillOpacity: 0.35, borders: {strokeColor: '#999999', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: functiongraph, def: [f:x/(x**3-8), -6, 1.945], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:x/(x**3-8), 2.055, 10], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[2, -3.3], [2, 3.3]], att: {straightFirst: false, straightLast: false, strokeColor: '#c0392b', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [2.5, 2.7, 'removed interval [2 − ρ, 2 + ρ]'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.5, -2.7, 'x = 2'], att: {fixed: true, fontSize: 14, color: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [5, 0.75, 'y = x/(x³ − 8)'], att: {fixed: true, fontSize: 15, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [10.6, -0.35, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 145a** Graph of $x/(x^3-8)$ with the vertical asymptote at $x=2$ (dashed), clipped to $|y|\le3$. The principal value removes the symmetric interval $[2-\rho,2+\rho]$ (gray, here $\rho=0.4$). The negative spike on the left and the positive spike on the right cancel to leading order as $\rho\to0$.

Set $f(z)=z/(z^3-8)$. The denominator factors as $(z-2)(z^2+2z+4)$, with roots $2$, $z_+=-1+i\sqrt3$, and $z_-=-1-i\sqrt3$. Close the real axis with a large upper arc $C_R$ and go around the pole $2$ on the small clockwise half circle $C_\rho$.

![[Kyle Kabasares - Complex Variables - Large semicircle with an indentation at two.png|**Fig. 146** The upper contour includes the straight portions of $[-R,R]$, the clockwise indentation $C_\rho$ around $2$, and the outer arc $C_R$. Only the upper pole $z_+$ is enclosed.]]

![[Kyle Kabasares - Complex Variables - Orientation of the principal value contour.png|**Fig. 147** The outer arc runs from $R$ back to $-R$. The real segments and the small clockwise arc run from left to right.]]

**Step 1: residue theorem.** For large $R$ and small $\rho$, only $z_+$ is inside the contour $C$:

$$
\int_C f(z)\,dz=2\pi i\operatorname{Res}_{z=z_+}f(z).
$$

Factor out $z-z_+$ and evaluate the other factors at $z_+$. With $z_+-2=-3+i\sqrt3$ and $z_+-z_-=2i\sqrt3$,

$$
\operatorname{Res}_{z=z_+}f(z)
=\left.\frac{z}{(z-2)(z-z_-)}\right|_{z=z_+}
=\frac{-1+i\sqrt3}{(-3+i\sqrt3)(2i\sqrt3)}
=\frac{-1-i\sqrt3}{12}.
$$

**Step 2: split the contour.** Let $I_{R,\rho}=[-R,2-\rho]\cup[2+\rho,R]$ with increasing real orientation. Then

$$
\int_C f(z)\,dz
=\int_{I_{R,\rho}}\frac{x}{x^3-8}\,dx
+\int_{C_R} f(z)\,dz+\int_{C_\rho} f(z)\,dz.
$$

**Step 3: the large arc vanishes.** For $R>2$, the reverse triangle inequality gives $|f(z)|\le R/(R^3-8)$ on $C_R$. Its length is $\pi R$, so

$$
\left|\int_{C_R} f(z)\,dz\right|
\le\frac{\pi R^2}{R^3-8}\longrightarrow0
\qquad\text{as }R\to\infty.
$$

**Step 4: the small arc.** By the lemma, $\lim_{\rho\to0^+}\int_{C_\rho}f(z)\,dz=-\pi i\operatorname{Res}_{z=2}f(z)$, with $\operatorname{Res}_{z=2}f(z)=2/(z^2+2z+4)|_{z=2}=2/12=1/6$.

```manim
const { Axes, Polygon, Dot, MathTex, Create, FadeIn, FadeOut, Transform, Write } = manim;

const ax = new Axes({ xRange: [-7, 7, 1], yRange: [-1.5, 7, 1], xLength: 7, yLength: 4.25, tips: false }).shift([-3.2, -0.6, 0]);
const contourPts = (R, r) => {
  const pts = [];
  const N = 60;
  pts.push(ax.c2p(-R, 0));
  pts.push(ax.c2p(2 - r, 0));
  for (let k = 1; k < N; k++) {
    const th = Math.PI - Math.PI * k / N;
    pts.push(ax.c2p(2 + r * Math.cos(th), r * Math.sin(th)));
  }
  pts.push(ax.c2p(2 + r, 0));
  pts.push(ax.c2p(R, 0));
  for (let k = 1; k < 2 * N; k++) {
    const th = Math.PI * k / (2 * N);
    pts.push(ax.c2p(R * Math.cos(th), R * Math.sin(th)));
  }
  return pts;
};
const steps = [[3, 0.6, '0.675', '-0.524\\,i'], [4.5, 0.3, '0.445', '-0.524\\,i'], [6.5, 0.1, '0.308', '-0.524\\,i']];
await scene.play(new Create(ax));
const pole2 = new Dot({ point: ax.c2p(2, 0), color: '#e74c3c' });
const zp = new Dot({ point: ax.c2p(-1, Math.sqrt(3)), color: '#f2c94c' });
const zpLabel = new MathTex({ latex: String.raw`z_+`, fontSize: 30, color: '#f2c94c' });
await zpLabel.waitForRender();
zpLabel.moveTo(ax.c2p(-1.9, Math.sqrt(3) + 0.4));
scene.add(pole2, zp, zpLabel);

let contour = new Polygon({ vertices: contourPts(steps[0][0], steps[0][1]), color: '#5b8def', fillOpacity: 0.08 });
await scene.play(new Create(contour));

const title = new MathTex({ latex: String.raw`f(z)=\frac{z}{z^3-8}`, fontSize: 36 });
await title.waitForRender();
title.moveTo([4.2, 3.0, 0]);
await scene.play(new Write(title));

const makeLabels = async (R, r, a, b) => {
  const l1 = new MathTex({ latex: `R=${R},\\ \\rho=${r}`, fontSize: 30 });
  const l2 = new MathTex({ latex: `\\int_{C_R} f\\,dz\\approx ${a}`, fontSize: 30, color: '#5b8def' });
  const l3 = new MathTex({ latex: `\\int_{C_\\rho} f\\,dz\\approx ${b}`, fontSize: 30, color: '#e74c3c' });
  await l1.waitForRender(); await l2.waitForRender(); await l3.waitForRender();
  l1.moveTo([4.2, 1.7, 0]); l2.moveTo([4.2, 0.8, 0]); l3.moveTo([4.2, -0.1, 0]);
  return [l1, l2, l3];
};
let labels = await makeLabels(...steps[0]);
await scene.play(...labels.map((m) => new FadeIn(m)));
await scene.wait(1);
for (let s = 1; s < steps.length; s++) {
  const next = new Polygon({ vertices: contourPts(steps[s][0], steps[s][1]), color: '#5b8def', fillOpacity: 0.08 });
  const nl = await makeLabels(...steps[s]);
  await scene.play(new Transform(contour, next, { duration: 1.8 }), ...labels.map((m) => new FadeOut(m, { duration: 0.6 })));
  await scene.play(...nl.map((m) => new FadeIn(m, { duration: 0.6 })));
  labels = nl;
  await scene.wait(0.8);
}
const lim1 = new MathTex({ latex: String.raw`\int_{C_R} f\,dz\to0`, fontSize: 30, color: '#5b8def' });
const lim2 = new MathTex({ latex: String.raw`\int_{C_\rho} f\,dz\to-\pi i\cdot\tfrac16`, fontSize: 30, color: '#e74c3c' });
const pv = new MathTex({ latex: String.raw`\mathrm{PV}\!\int_{-\infty}^{\infty}\frac{x\,dx}{x^3-8}=\frac{\pi}{2\sqrt3}`, fontSize: 32 });
await lim1.waitForRender(); await lim2.waitForRender(); await pv.waitForRender();
lim1.moveTo([4.2, -1.1, 0]); lim2.moveTo([4.2, -1.9, 0]); pv.moveTo([4.2, -3.0, 0]);
await scene.play(new FadeIn(lim1), new FadeIn(lim2));
await scene.play(new Write(pv));
await scene.wait(2);
```

**Fig. 147a** The principal-value contour for $f(z)=z/(z^3-8)$ with growing $R$ and shrinking $\rho$. Only the upper pole $z_+=-1+i\sqrt3$ (yellow) is inside. The large-arc integral (blue values) tends to $0$. The indentation integral (red values) is already close to its limit $-\pi i\operatorname{Res}_{z=2}f=-\pi i/6\approx-0.524i$. The arc values are computed numerically.

**Step 5: combine.** Let $R\to\infty$ and $\rho\to0$. The integral over $I_{R,\rho}$ becomes the principal value, and

$$
\operatorname{PV}\int_{-\infty}^{\infty}\frac{x}{x^3-8}\,dx
=2\pi i\operatorname{Res}_{z=z_+}f(z)+\pi i\operatorname{Res}_{z=2}f(z).
$$

> [!note]
> **Principal-value rule.** When the large arc vanishes and each simple pole on the real axis is bypassed by a small half circle above it,
>
> $$
> \operatorname{PV}\int_{-\infty}^{\infty}f(x)\,dx
> =2\pi i\sum_{\operatorname{Im}z_k>0}\operatorname{Res}_{z=z_k}f
> +\pi i\sum_{\text{real poles }x_j}\operatorname{Res}_{z=x_j}f.
> $$

Substitute the residues:

$$
\operatorname{PV}\int_{-\infty}^{\infty}\frac{x}{x^3-8}\,dx
=2\pi i\cdot\frac{-1-i\sqrt3}{12}+\pi i\cdot\frac16
=\frac{-2\pi i+2\sqrt3\,\pi+2\pi i}{12}
=\frac{\pi}{2\sqrt3}\approx0.907.
$$

The imaginary parts cancel, as they must for a real integral. A direct numerical principal value gives the same result.

## Source

Kyle Kabasares, *Complex Variables and Applications (Math 122, UC Merced 2016)*.

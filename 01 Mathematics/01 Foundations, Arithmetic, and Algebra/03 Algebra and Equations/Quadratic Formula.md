---
title: "Quadratic formula"
---

> [!TLDR]
> The quadratic formula gives both roots of $ax^2+bx+c=0$. An equivalent second form prevents loss of digits when one root is much smaller than the other.

## The formula

Let $a\neq0$. The quadratic equation

$$
ax^2+bx+c=0
$$

has the roots

$$
x_{1,2}=\frac{-b\pm\sqrt{b^2-4ac}}{2a}. \tag{1}
$$

The **discriminant** $D=b^2-4ac$ tells which kind of roots occur when $a,b,c$ are real:

- $D>0$: two different real roots.
- $D=0$: one double real root $x=-b/(2a)$.
- $D<0$: two complex conjugate roots.

For example, $x^2-5x+6=0$ has $D=25-24=1$. Equation (1) gives $x=(5\pm1)/2$, so $x_1=3$ and $x_2=2$. Substitution confirms both roots.

Equation (1) comes from completing the square. The full derivation is in [[02.07 Completing the square]]. For the wider context of linear and quadratic equations, see [[Linear and quadratic equations]].

## An equivalent second form

Multiply the numerator and the denominator of Eq. (1) by $-b\mp\sqrt{D}$. The numerator becomes $(-b)^2-D=4ac$, so

$$
x_{1,2}=\frac{-b\pm\sqrt{b^2-4ac}}{2a}=\frac{2c}{-b\mp\sqrt{b^2-4ac}}\qquad(c\neq0). \tag{2}
$$

The upper signs on both sides give the same root, and the lower signs give the other root. The condition $c\neq0$ is necessary: if $c=0$, one root is $x=0$, and one of the denominators in the second form is zero.

## Why the second form is useful

Eq. (1) and Eq. (2) are equal in exact arithmetic. On a computer with a fixed number of digits, they can give different results.

Suppose $b^2\gg|4ac|$. Then $\sqrt{D}\approx|b|$. For one choice of sign, the numerator $-b\pm\sqrt{D}$ subtracts two almost equal numbers. Most leading digits cancel, and the small root loses accuracy. The other sign adds two numbers of the same sign, so no cancellation occurs.

For real coefficients with $D\ge0$, use the sign that adds. Define

$$
q=-\frac{b+\operatorname{sgn}(b)\sqrt{b^2-4ac}}{2},
$$

with $\operatorname{sgn}(0)=1$. Then

$$
x_1=\frac{q}{a},\qquad x_2=\frac{c}{q}.
$$

The first root is Eq. (1) with the adding sign. The second root is Eq. (2) with the same adding sign in its denominator.

**Example.** For $x^2+10^8x+1=0$, the roots are approximately $-10^8$ and $-10^{-8}$. In double-precision arithmetic, Eq. (1) with the plus sign gives about $-7.45\times10^{-9}$ for the small root, an error of about $25\,\%$. The stable form gives $q=-10^8$ and $x_2=c/q=-10^{-8}$, which is correct to full precision.

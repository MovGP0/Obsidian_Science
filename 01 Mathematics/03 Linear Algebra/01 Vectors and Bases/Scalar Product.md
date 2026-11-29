---
title: "Scalar Product a·b"
aliases:
  - Dot Product
---

> [!TLDR]
> The scalar product $a\cdot b$ multiplies two vectors and gives a number. It equals $|a|\,|b|\cos\gamma$, so it measures how much the two vectors point in the same direction.

The scalar product (dot product) combines two vectors into one scalar. It is the tool to measure lengths, angles, and projections. For the derivation and the projection formula, refer to [[05.05 Dot products]].

## Component form

In an orthonormal basis, multiply the matching components and add the products:

$$ c = a\cdot b $$
$$ c = a_i\,b_i = \sum_i a_i\,b_i $$

The result is one number. It is not the component-wise (Hadamard) product, which gives a vector with the components $a_i b_i$.

## Magnitude and angle

For $a,b\in\mathbb{R}^n$ with components in an orthonormal basis:

$$ \forall a,b\in\mathbb{R}^n: a\cdot b = |a|\,|b|\,\cos\gamma $$
$$ \cos\gamma = \frac{a\cdot b}{|a|\,|b|}, \quad a,b\neq0 $$

Here $\gamma$ is the angle between $a$ and $b$. The sign of $a\cdot b$ shows the type of angle:

- $a\cdot b>0$: the angle is acute ($\gamma<90^\circ$).
- $a\cdot b=0$: the vectors are orthogonal ($\gamma=90^\circ$), or one vector is zero.
- $a\cdot b<0$: the angle is obtuse ($\gamma>90^\circ$).

The scalar product of a vector with itself gives the squared length: $a\cdot a=|a|^2$.

> [!example]
> For $a=(3,4)$ and $b=(4,0)$:
> $$a\cdot b = 3\cdot4 + 4\cdot0 = 12, \qquad |a|=5, \qquad |b|=4,$$
> $$\cos\gamma = \frac{12}{5\cdot4} = 0.6, \qquad \gamma\approx 53.1^\circ .$$
> The value $a\cdot b/|b| = 3$ is the length of the projection of $a$ onto the direction of $b$.

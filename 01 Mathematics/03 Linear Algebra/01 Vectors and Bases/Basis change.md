---
title: "Basis change"
---

> [!TLDR]
> When the basis vectors change with a matrix $B$, the vector components change with $B^{-1}$. The vector itself and the value $\alpha(v)$ of a covector do not change.

A vector $v$ is a geometric object. Its components $v^j$ are only the numbers that describe $v$ in one chosen basis. If you change the basis, the components must change in the opposite way, so that $v$ itself stays the same. This note gives the transformation rules for vectors, covectors, and their bases. For the full treatment, refer to [[05.03 Components and bases]], [[11.06 Basis changes]], and [[18.01 Dual spaces]].

## Index conventions

- $e_j$ (lower index) are the **basis vectors** of the old basis. $e'_j$ are the basis vectors of the new basis.
- $e^j$ (upper index) are the **dual basis covectors**. They are defined by $e^j(e_k)=\delta^j_k$, so $e^j$ reads off the $j$-th component of a vector: $e^j(v)=v^j$.
- A vector has upper-index components: $v=v^j e_j$.
- A covector (linear form) has lower-index components: $\alpha=\alpha_j e^j$.
- A repeated upper and lower index is summed (Einstein summation convention).

## Definition of the matrix $B$

The matrix $B$ expresses the **new basis vectors in the old basis**:

$$
e'_j = B^i_j\, e_i .
$$

Thus column $j$ of $B$ contains the old components of the new basis vector $e'_j$. The upper index $i$ is the row index and the lower index $j$ is the column index.

## Covariant quantities: basis vectors and covector components

Basis vectors and covector components transform with $B$. They are called **covariant**.

### Basis change

$${e'}_j = B^i_j\ e_i$$
$${\alpha'}_j = B^i_j\ \alpha_i$$

### Inverse basis change

$$e_j = (B^{-1})^i_j\ {e'}_i$$
$$\alpha_j = (B^{-1})^i_j\ {\alpha'}_i$$

## Contravariant quantities: dual basis and vector components

Dual basis covectors and vector components transform with $B^{-1}$. They are called **contravariant**.

### Basis change

$${e'}^j = (B^{-1})^j_i\ e^i$$
$$v'^j = (B^{-1})^j_i\ v^i$$

### Inverse basis change

$$e^j = B^j_i\ {e'}^i$$
$$v^j = B^j_i\ {v'}^i$$

## Why the two rules are opposite

Insert the new basis into $v=v'^i e'_i$:

$$
v = v'^i\, e'_i = v'^i\, B^j_i\, e_j = \left(B^j_i\, v'^i\right) e_j .
$$

The old components are therefore $v^j=B^j_i\,v'^i$, and the new components are $v'^j=(B^{-1})^j_i\,v^i$. The factor $B$ in the basis vectors and the factor $B^{-1}$ in the components cancel. In the same way, the value

$$
\alpha(v) = \alpha_j\, v^j = \alpha'_j\, v'^j
$$

is the same number in every basis, because $\alpha'$ contains one factor $B$ and $v'$ contains one factor $B^{-1}$.

## Example in two dimensions

Let the new basis be

$$
e'_1 = 2e_1, \qquad e'_2 = e_1 + e_2 .
$$

The columns of $B$ are the old components of $e'_1$ and $e'_2$:

$$
B = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}, \qquad
B^{-1} = \begin{bmatrix} \tfrac12 & -\tfrac12 \\ 0 & 1 \end{bmatrix}.
$$

**Vector components.** Take $v = 3e_1 + 2e_2$, so $(v^1,v^2)=(3,2)$. The new components are

$$
\begin{bmatrix} v'^1 \\ v'^2 \end{bmatrix}
= B^{-1}\begin{bmatrix} 3 \\ 2 \end{bmatrix}
= \begin{bmatrix} \tfrac12 \\ 2 \end{bmatrix}.
$$

Check: $\tfrac12 e'_1 + 2e'_2 = e_1 + 2e_1 + 2e_2 = 3e_1 + 2e_2$. The vector $v^j e_j = v'^j e'_j$ does not change. The first basis vector became longer, so its component became smaller.

**Covector components.** Take $\alpha = e^1 + e^2$, so $(\alpha_1,\alpha_2)=(1,1)$. With $\alpha'_j = B^i_j\,\alpha_i$:

$$
\alpha'_1 = 2\cdot1 + 0\cdot1 = 2, \qquad \alpha'_2 = 1\cdot1 + 1\cdot1 = 2 .
$$

Check: $\alpha_j v^j = 3+2 = 5$ and $\alpha'_j v'^j = 2\cdot\tfrac12 + 2\cdot2 = 5$.

**Dual basis.** With ${e'}^j = (B^{-1})^j_i\,e^i$:

$$
{e'}^1 = \tfrac12 e^1 - \tfrac12 e^2, \qquad {e'}^2 = e^2 .
$$

Check: ${e'}^1(e'_1) = \tfrac12\cdot2 = 1$, ${e'}^1(e'_2) = \tfrac12 - \tfrac12 = 0$, ${e'}^2(e'_1)=0$, and ${e'}^2(e'_2)=1$.

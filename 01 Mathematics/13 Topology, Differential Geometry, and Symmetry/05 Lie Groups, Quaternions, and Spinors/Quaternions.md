---
title: "ℍ Quaternions"
---

> [!TLDR]
> Quaternions $\mathbb H$ are four-component numbers $q=a+bi+cj+dk$ with an associative but noncommutative product. This hub note gives the basic rules and links to the detailed notes.

## What a quaternion is

A quaternion is a linear combination of the four basis elements $(1, i, j, k)$ with real coefficients:

$$
q = a + b\,i + c\,j + d\,k,\qquad a,b,c,d\in\mathbb R.
$$

The three imaginary units obey one compact rule (Hamilton's rule):

$$
i^2 = j^2 = k^2 = ijk = -1.
$$

All other products follow from this rule and associativity. Two examples: multiply $ijk=-1$ on the right by $k$ to get $ij(k^2)=-k$, thus $ij=k$. The product $(ji)(ij)=j(i^2)j=-j^2=1$ shows that $ji$ is the inverse of $ij=k$, thus $ji=k^{-1}=-k$. The products of two different units are cyclic and change sign when the order changes:

$$
ij = k,\quad jk = i,\quad ki = j,\qquad ji = -k,\quad kj = -i,\quad ik = -j.
$$

A memory aid: go around the cycle $i\to j\to k\to i$. In the forward direction the product is the next unit; in the backward direction it gets a minus sign. The full table, the conjugate, the norm, and the inverse are in [[Quaternion algebra]].

## Where to continue

- [[Quaternion algebra]]: the multiplication table, the scalar-vector form $q=(a,\mathbf u)$, conjugation, norm, and inverse.
- [[Rotation conventions and quaternions]]: how unit quaternions rotate vectors in three dimensions, and the sign and order conventions.
- [[Quaternion interpolation and applications]]: smooth interpolation between orientations (slerp) and practical uses.
- [[Dual quaternions and rigid transformations]]: rotation and translation together in one algebraic object.

## Relation to the Pauli matrices

Pauli matrices are $2\times2$ Hermitian matrices. Quantum mechanics uses them to represent spin operators:

$$
\sigma_0 = \begin{pmatrix} 1 & 0 \ 0 & 1 \end{pmatrix},\quad
\sigma_1 = \begin{pmatrix} 0 & 1 \ 1 & 0 \end{pmatrix},\quad
\sigma_2 = \begin{pmatrix} 0 & -i \ i & 0 \end{pmatrix},\quad
\sigma_3 = \begin{pmatrix} 1 & 0 \ 0 & -1 \end{pmatrix}.
$$

They square to the identity, $\sigma_a^2 = \sigma_0$, so they cannot replace $i, j, k$ directly. Multiply each by $-i$ (here $i$ is the complex unit):

$$
i \mapsto -i\sigma_1,\qquad j \mapsto -i\sigma_2,\qquad k \mapsto -i\sigma_3.
$$

Check: $(-i\sigma_1)^2=-\sigma_1^2=-\sigma_0$, and with $\sigma_1\sigma_2=i\sigma_3$ the product is $(-i\sigma_1)(-i\sigma_2)=-i\sigma_3$, which is the image of $k$. Thus these matrices satisfy $i^2 = j^2 = k^2 = ijk = -1$, and they give a representation of the quaternions by complex $2\times2$ matrices. This link connects unit quaternions with the spinors in [[Spinors]].

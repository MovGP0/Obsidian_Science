---
title: "Hermitian conjugate"
aliases:
  - Hermitian Conjugate
  - Conjugate transpose
---

> [!TLDR]
> The Hermitian conjugate $J^\dagger=(J^T)^*$ transposes a complex vector or matrix and takes the complex conjugate of each entry. With it, $J^\dagger J$ gives the correct squared norm of a complex vector.

For a real vector, the squared length is $x^Tx=\sum_i x_i^2$. For a complex vector, this rule fails, because the square of a complex number is not its squared magnitude. The fix is to multiply each entry by its complex conjugate: $z^*z=|z|^2\ge0$. The Hermitian conjugate builds this step into the transpose. For the general adjoint and complex inner products, refer to [[10.09 Real and complex matrices]] and [[11.09 Complex inner products]].

Assuming we have a [[Jones Vectors|Jones Vector]] $J \in \mathbb{C}^n$, where the entries of the vector are [[Complex Numbers]].

In this case we can't simply get the squared norm of the vector using the transpose method, because $J^T J$ can be zero or complex for a nonzero $J$ (for example $J = (1, i)^T$ gives $J^T J = 1 + i^2 = 0$):

$$\|J\|^2 \ne J^T J$$

Instead we need to use the complex conjugate of the transposed vector:

$$\|J\|^2 = \left(J^T\right)^* J = \sum_k J_k^*\,J_k = \sum_k |J_k|^2$$

This operation is called the **Hermitian conjugate** (also conjugate transpose or Hermitian adjoint):

$$J^{\dagger} = \left(J^T\right)^* = \left(J^*\right)^T$$

thus we can write

$$\|J\|^2 = J^{\dagger} J$$

The order of transposing and conjugating does not matter. For real entries, the conjugation does nothing, and $J^\dagger=J^T$.

The reversed product $J J^{\dagger}$ is an $n \times n$ matrix, not a scalar. When $\|J\| = 1$, it is the projector onto $J$.

## Properties

For complex matrices $A$ and $B$ of matching size and a complex number $c$:

- $(A^\dagger)^\dagger = A$
- $(AB)^\dagger = B^\dagger A^\dagger$ (the order reverses, as for the transpose)
- $(cA)^\dagger = c^*A^\dagger$
- $A$ is **Hermitian** when $A^\dagger=A$ and **unitary** when $A^\dagger A=I$.

## Examples

> [!example]
> Using the Jones Vector
> $$J_1 = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
> we apply the *Hermitian conjugate*
> $$J_1^\dagger = \frac{1}{\sqrt{2}} \begin{bmatrix} 1^* & (-1)^* \end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & -1 \end{bmatrix}$$
> by inserting
> $$J_1^\dagger J_1 = \frac{1}{2} (1^2 + (-1)^2) = \frac{1}{2}(1 + 1) = 1$$
> we get
> $$J_1^\dagger J_1 = 1$$
> ✅ The vector is normalized.

> [!example]
> Using the Jones Vector
> $$J_2 = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ i \end{bmatrix}$$
> we apply the *Hermitian conjugate*
> $$J_2^\dagger = \frac{1}{\sqrt{2}} \begin{bmatrix} 1^* & i^* \end{bmatrix} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & -i \end{bmatrix}$$
> by inserting
> $$J_2^\dagger J_2 = \frac{1}{2} (1 \cdot 1 + (-i) \cdot i) = \frac{1}{2}(1 + 1) = 1$$
> we get
> $$J_2^\dagger J_2 = 1$$
> ✅ The vector is normalized. The plain transpose would give $J_2^TJ_2=\tfrac12(1+i^2)=0$.

> [!example]
> Using the Jones Vector
> $$J_3 = \begin{bmatrix} i \cos \theta \\ i \sin \theta \end{bmatrix}$$
> we apply the *Hermitian conjugate*
> $$J_3^\dagger = \begin{bmatrix} (i \cos\theta)^* & (i \sin\theta)^* \end{bmatrix} = \begin{bmatrix} -i\cos\theta & -i\sin\theta \end{bmatrix}$$
> by inserting
> $$J_3^\dagger J_3 = (-i\cos\theta)(i\cos\theta) + (-i\sin\theta)(i\sin\theta) = \cos^2\theta + \sin^2\theta = 1$$
> we get $$J_3^\dagger J_3 = 1$$
> ✅ The vector is normalized.

> [!note]
> A rotation matrix $U$ (or any unitary matrix, $U^\dagger U=I$) does not change the norm of a Jones vector:
> $$(UJ)^\dagger(UJ) = J^\dagger U^\dagger U J = J^\dagger J .$$
> Thus a normalized Jones vector stays normalized after a rotation.

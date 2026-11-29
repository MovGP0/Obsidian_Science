---
title: "Determinant of a matrix"
---

> [!TLDR]
> The determinant of a square matrix is the signed factor by which the linear map changes areas or volumes. Its sign shows whether the map keeps or reverses the orientation, and $\det A=0$ shows that the map collapses a dimension.

The **Determinant** describes how a linear map scales space when the matrix is applied. Apply the matrix to the unit square (or unit cube): the image has the area (or volume) $|\det A|$. This note is a short summary. For proofs and properties, refer to [[10.06 Determinants and trace]] and [[Determinants and oriented area]].

> [!note]
> The determinant gives only the signed volume factor of the map.
> - $\det{A} = 1$ indicates that the area or volume and the orientation do not change. Examples are **rotations**, **shears**, and $\operatorname{diag}(2, 1/2)$.
> - $\det{A} = -1$ indicates that the area or volume does not change, but the orientation is reversed. An example is a **reflection**.
> - $\det{A} \notin \{0, 1, -1\}$ indicates that the area or volume changes by the factor $|\det A|$. A negative sign also reverses the orientation.
> - $\det{A} = 0$ indicates a collapse in dimension: the image has zero area or volume, and $A$ is not invertible.

> [!note]
> An orthogonal matrix $R$ ($R^TR=I$) always has $\det R = \pm1$.
> - $\det R = +1$ indicates proper rotations (orientation-preserving). $R∈SO(n)$
> - $\det R = -1$ indicates reflections or rotoreflections (orientation-reversing). $R∈O(n)\setminus SO(n)$
>
> A matrix with $\det R \notin \{ 1, -1 \}$ is therefore not orthogonal. It cannot be a rotation or a reflection.

## Determinant of an 2x2 Matrix

$$\det(A) = \det\begin{bmatrix}
a&b \\
c&d
\end{bmatrix} = \left(a\cdot d - b\cdot c\right)$$

The columns $(a,c)$ and $(b,d)$ are the images of the two basis vectors. The value $ad-bc$ is the signed area of the parallelogram that these two columns span.

> [!example]
> For
> $$A=\begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$$
> the determinant is $2\cdot3 - 1\cdot1 = 5$. The map sends the unit square to a parallelogram with the area 5. The sign is positive, so the orientation does not change.

## Determinant of an 3x3 Matrix

$$\det(A) = \det\begin{bmatrix}
a&b&c \\
d&e&f \\
g&h&i
\end{bmatrix} = aei + bfg + cdh - ceg - bdi - afh$$

The three positive terms are the products along the diagonals from top left to bottom right (with wrap-around). The three negative terms are the products along the other diagonals (rule of Sarrus). This rule applies only to $3\times3$ matrices.

## Determinants of larger matrices

For larger matrices, you use the Laplace expansion by minors.

The determinant is calculated using (expansion along the first row):

$$\det(A) = \sum_{j=1}^{n} (-1)^{1+j}\, a_{1j}\, \det(M_{1j})$$

where $M_{ij}$ is the $(n-1)\times(n-1)$ submatrix that remains when you delete row $i$ and column $j$ of $A$. Its determinant $\det(M_{ij})$ is the minor of the entry $a_{ij}$. The expansion works along any row or column. Choose the one with the most zeros. For large matrices, Gaussian elimination is faster: the determinant of a triangular matrix is the product of its diagonal entries.

## Volume spanned by vectors

The volume of the parallelepiped that is spanned by $n$ vectors $a,b,c,\dots\inℝ^n$ is given by the absolute value of the determinant of the $n\times n$ matrix of their components:

$$V = \left|\det\begin{bmatrix}
a_1 & a_2 & a_3 & \dots & a_{n} \\
b_1 & b_2 & b_3 & \dots & b_{n} \\
c_1 & c_2 & c_3 & \dots & c_{n} \\
\vdots & \vdots & \vdots & \ddots & \vdots
\end{bmatrix}\right|$$

- A **nonzero determinant** indicates that the vectors are linearly independent: they span a parallelepiped with a nonzero volume.
- A **zero determinant** indicates that the vectors are linearly dependent: the parallelepiped is flat and has zero volume.
- The **absolute value** of the determinant gives the **volume**. The sign can be used to compare the **orientation** of the vectors with the reference basis.

### Orientation of a Vector Space

The **orientation** of a basis $(\mathbf{v}_1, \dots, \mathbf{v}_n)$ of an n-dimensional vector space is the sign of the determinant of the $n \times n$ matrix of its components relative to a reference basis $(\mathbf{e}_1, \dots, \mathbf{e}_n)$:

$$\text{Orientation} = \operatorname{sgn}\det\begin{bmatrix}
\mathbf{v}_1 & \mathbf{v}_2 & \cdots & \mathbf{v}_n
\end{bmatrix}$$

A positive sign means the same orientation as the reference basis. A negative sign means the opposite orientation.

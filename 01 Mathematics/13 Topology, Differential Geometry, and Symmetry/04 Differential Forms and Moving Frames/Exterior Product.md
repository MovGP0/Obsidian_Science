---
aliases:
  - wedge product
title: "Exterior product a∧b"
---

> [!TLDR]
> The exterior product $a\wedge b$ of two vectors is a bivector: an oriented plane element with the area of the parallelogram spanned by $a$ and $b$. In 3D its Hodge dual is the cross product $a\times b$.

The exterior (wedge) product exists in every dimension. It takes two vectors and returns a **bivector**. A bivector describes an oriented piece of a plane: it has a plane, an area, and a sense of circulation. For the general theory of wedge products of forms, refer to [[23.02 Wedge products]].

$$
c = a \wedge b
$$

**Properties.** The product is linear in each factor and antisymmetric:

$$
b\wedge a=-\,a\wedge b,\qquad a\wedge a=0.
$$

Swapping the factors reverses the circulation sense. Parallel vectors span no area, so their wedge product is zero.

## Components

Write $a=\sum_j a_j e_j$ and $b=\sum_k b_k e_k$. The components of the bivector are

$$
(a\wedge b)_{jk} = a_j b_k - a_k b_j .
$$

They form an antisymmetric array: $(a\wedge b)_{kj}=-(a\wedge b)_{jk}$ and $(a\wedge b)_{jj}=0$. Expand the product with the basis bivectors $e_j\wedge e_k$:

$$
a\wedge b=\sum_{j<k}(a_j b_k - a_k b_j)\, e_j\wedge e_k
=\tfrac12\sum_{j,k}(a_j b_k - a_k b_j)\, e_j \wedge e_k .
$$

The factor $\tfrac12$ in the second form is necessary because the full double sum counts each plane twice: the terms with $(j,k)$ and $(k,j)$ are equal, since both the coefficient and $e_j\wedge e_k$ change sign. In this convention, the coefficient of $e_j\wedge e_k$ for $j<k$ is exactly the component $(a\wedge b)_{jk}$. This agrees with the normalization $(a\wedge b)(u,v)=a(u)b(v)-a(v)b(u)$ in [[23.02 Wedge products]].

### Example in 3D

In three dimensions, there are three basis planes: $e_y\wedge e_z$, $e_z\wedge e_x$, and $e_x\wedge e_y$. For $a=(a_x,a_y,a_z)$ and $b=(b_x,b_y,b_z)$,

$$
\begin{aligned}
a\wedge b = {}&(a_y b_z - a_z b_y)\, e_y\wedge e_z\\
&+ (a_z b_x - a_x b_z)\, e_z\wedge e_x\\
&+ (a_x b_y - a_y b_x)\, e_x\wedge e_y .
\end{aligned}
$$

The three coefficients are the components of the [[Cross product]] $a\times b$. The Hodge dual maps each basis plane to its normal vector: $e_y\wedge e_z\mapsto e_x$, $e_z\wedge e_x\mapsto e_y$, $e_x\wedge e_y\mapsto e_z$. Thus, in 3D,

$$
(a\times b)_i = \sum_{j,k}\varepsilon_{ijk}\, a_j\, b_k .
$$

The cross product exists only in 3D, because only there does each plane have exactly one normal direction. The wedge product needs no normal, so it works in every dimension.

**Numerical check.** For $a=(1,0,0)$ and $b=(0,1,0)$, only the last coefficient is not zero: $a\wedge b=1\cdot e_x\wedge e_y$. Its dual is $e_z=a\times b$.

## 2D exterior product

The bivector has one component, a multiple of the unit bivector $e_x\wedge e_y$. Its coefficient equals the z-component of the cross product when all z-coordinates are 0.

$$
a\wedge b
= \det\begin{pmatrix} a_x & b_x \\ a_y & b_y \end{pmatrix} e_x\wedge e_y
= (a_x b_y - a_y b_x)\, e_x\wedge e_y
$$

The coefficient is the signed area of the parallelogram spanned by $a$ and $b$. It is positive when the turn from $a$ to $b$ is counterclockwise, and negative when it is clockwise.

```graph
bounds: [-0.8, 3.7, 4.9, -0.9]
height: 460
width: 570
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, 0], [3, 1], [4, 3], [1, 2]], att: {fillColor: '#e0a030', fillOpacity: 0.3, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[3, 1], [4, 3]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#b07a10', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line, def: [[4, 3], [1, 2]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#b07a10', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line, def: [[1, 2], [0, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#b07a10', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line, def: [[0, 0], [3, 1]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 4, fixed: true}},
  {type: line, def: [[0, 0], [1, 2]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d62728', strokeWidth: 4, fixed: true}},
  {type: curve, def: [f:2+0.45*cos(x), f:1.5+0.45*sin(x), 0.3, 5.6], att: {strokeColor: '#555555', strokeWidth: 2, lastArrow: true}},
  {type: text, def: [3.1, 0.75, 'a = (3, 1)'], att: {fixed: true, fontSize: 16, color: '#2455e6', anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.9, 2.25, 'b = (1, 2)'], att: {fixed: true, fontSize: 16, color: '#d62728', anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [2, 3.35, 'signed area 3·2 − 1·1 = 5'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 1** The vectors $a=(3,1)$ and $b=(1,2)$ span a parallelogram with the signed area $a_xb_y-a_yb_x=5$. The boundary is traversed along $a$, then along $b$, then back: this is counterclockwise, so the sign is positive. For $b\wedge a$, the circulation and the sign reverse.

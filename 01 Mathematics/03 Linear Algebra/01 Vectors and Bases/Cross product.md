---
title: "Cross product a×b"
---

> [!TLDR]
> The cross product $a\times b$ of two vectors in $\mathbb{R}^3$ is a vector that is orthogonal to both inputs. Its length $|a|\,|b|\sin\theta$ is the area of the parallelogram that $a$ and $b$ span, and the right-hand rule gives its direction.

The cross product answers a geometric question: which direction is perpendicular to two given vectors, and how large is the area between them? It exists only in three dimensions. For the full treatment, refer to [[Vector calculations and geometric products]].

## Geometric properties

For $a,b\in\mathbb{R}^3$ with the angle $\theta$ between them, the vector $c=a\times b$ has these properties:

- **Magnitude:** $|a\times b| = |a|\,|b|\sin\theta$. This is the area of the parallelogram with the sides $a$ and $b$.
- **Orthogonality:** $(a\times b)\cdot a = 0$ and $(a\times b)\cdot b = 0$.
- **Direction (right-hand rule):** Point the fingers of the right hand along $a$ and curl them toward $b$. The thumb then points along $a\times b$.
- **Anticommutativity:** $b\times a = -(a\times b)$. In particular, $a\times a = 0$.
- **Parallel vectors:** $a\times b=0$ exactly when $a$ and $b$ are parallel or one of them is zero.

The result is a **pseudovector** (axial vector). Under a point reflection $x\mapsto -x$, the vectors $a$ and $b$ change sign, but $a\times b=(-a)\times(-b)$ does not. The right-hand rule depends on the orientation of space.

## Component form

The components are the $2\times2$ minors of $a$ and $b$. A memory aid is the formal determinant with the rows $(e_x, e_y, e_z)$, $a$, and $b$:

$$
a\times b = \det\begin{bmatrix}
e_x & e_y & e_z \\
a_x & a_y & a_z \\
b_x & b_y & b_z
\end{bmatrix}
=
\begin{bmatrix}
a_y b_z - a_z b_y \\
a_z b_x - a_x b_z \\
a_x b_y - a_y b_x
\end{bmatrix}
$$

With the Levi-Civita symbol $\varepsilon_{ijk}$ and summation over repeated indices, where the indices $1,2,3$ stand for $x,y,z$:

$$ c_i = \varepsilon_{ijk} \, a_j \, b_k $$

Here $\varepsilon_{123}=\varepsilon_{231}=\varepsilon_{312}=1$, $\varepsilon_{132}=\varepsilon_{213}=\varepsilon_{321}=-1$, and all other entries are zero.

## Matrix form

The operation $a \times b$ can also be described as $(a \times) b = [a]_\times b$. The matrix $[a]_\times$ is skew-symmetric:

$$a \times b = [a]_\times b = \begin{bmatrix}
0 & -a_z & a_y \\
a_z & 0 & -a_x \\
-a_y & a_x & 0
\end{bmatrix}
\begin{bmatrix}
b_x \\ b_y \\ b_z
\end{bmatrix}$$

This form is useful when $a$ is fixed, because "cross with $a$" then becomes an ordinary linear map.

## Example

Take $a=(2,0,0)$ and $b=(1,2,0)$. Both vectors lie in the $xy$-plane.

$$
a\times b =
\begin{bmatrix}
0\cdot0 - 0\cdot2 \\
0\cdot1 - 2\cdot0 \\
2\cdot2 - 0\cdot1
\end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 4 \end{bmatrix}.
$$

The result points along $+z$, orthogonal to the plane of $a$ and $b$. Its length 4 equals the parallelogram area: base $|a|=2$ times height $2$ (the $y$-component of $b$).

```graph3d
bounds: [-5, 5, 5, -3.2]
bounds3d: [[-0.5, 4.5], [-0.5, 4.5], [-0.5, 4.5]]
height: 460
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.45, visible: false}}
elements: [
  {type: line3d, def: [[0, 0, 0], [3.4, 0, 0]], att: {strokeColor: '#9a9a9a', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 2.6, 0]], att: {strokeColor: '#9a9a9a', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 4.4]], att: {strokeColor: '#9a9a9a', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: text3d, def: [[3.55, 0, 0], 'x'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 2.75, 0], 'y'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 0.3, 4.35], 'z'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: line3d, def: [[0.2, 0.4, 0], [2.2, 0.4, 0]], att: {strokeColor: '#e0a030', strokeWidth: 1, fixed: true}},
  {type: line3d, def: [[0.4, 0.8, 0], [2.4, 0.8, 0]], att: {strokeColor: '#e0a030', strokeWidth: 1, fixed: true}},
  {type: line3d, def: [[0.6, 1.2, 0], [2.6, 1.2, 0]], att: {strokeColor: '#e0a030', strokeWidth: 1, fixed: true}},
  {type: line3d, def: [[0.8, 1.6, 0], [2.8, 1.6, 0]], att: {strokeColor: '#e0a030', strokeWidth: 1, fixed: true}},
  {type: line3d, def: [[2, 0, 0], [3, 2, 0]], att: {strokeColor: '#e0a030', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line3d, def: [[1, 2, 0], [3, 2, 0]], att: {strokeColor: '#e0a030', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [2, 0, 0]], att: {strokeColor: '#2455e6', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [1, 2, 0]], att: {strokeColor: '#d62728', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 4]], att: {strokeColor: '#2a9d4b', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: text3d, def: [[2.0, -0.35, 0], 'a'], att: {fontSize: 18, fixed: true, color: '#2455e6', anchorX: 'right'}},
  {type: text3d, def: [[1.05, 2.05, 0], 'b'], att: {fontSize: 18, fixed: true, color: '#d62728', anchorX: 'left'}},
  {type: text3d, def: [[0, 0.35, 2.6], 'a × b'], att: {fontSize: 18, fixed: true, color: '#2a9d4b', anchorX: 'left'}},
  {type: text3d, def: [[1.6, 1.0, 0], 'area 4'], att: {fontSize: 15, fixed: true, color: '#9a5a00', anchorX: 'middle'}}
]
```

**Fig. 1** The vectors $a=(2,0,0)$ and $b=(1,2,0)$ span a parallelogram (hatched) with the area 4. Their cross product $a\times b=(0,0,4)$ is orthogonal to the parallelogram, and its length equals the area.

> [!note]
> The [[Exterior Product]] (wedge product) is the higher order version of the cross product.

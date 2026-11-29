---
title: "Scaling matrices"
---

> [!TLDR]
> A scaling matrix is a diagonal matrix that multiplies each coordinate by its own scale factor. A negative factor also reflects the space along that axis.

**Scaling matrices** are used to resize objects by multiplying their coordinates with scale factors along different axes.

The scale transformation is **uniform** when all axes are scaled by the same factor and **non-uniform** when different axes are scaled by different factors.

## Definition

A **scaling matrix** is a diagonal matrix $S=\operatorname{diag}(s_x, s_y, \ldots)$. Each diagonal entry is the scale factor along one axis. The matrix does not mix the axes: the new $x$-coordinate depends only on the old $x$-coordinate, and so on.

The absolute value of its [[Determinant of a Matrix|Determinant]], $|\det S| = |s_x\,s_y\cdots|$, is the volume factor. The determinant alone does not identify a scaling matrix: $\operatorname{diag}(2, 1/2)$ scales both axes and has determinant 1.

The sign of each factor has a meaning:

- $s_i>1$ stretches the space along axis $i$.
- $0<s_i<1$ compresses the space along axis $i$.
- $s_i<0$ also **reflects** (mirrors) the space along axis $i$. For example, $\operatorname{diag}(-1, 1)$ is the reflection at the $y$-axis.
- $s_i=0$ collapses axis $i$. The matrix is then not invertible.

When the determinant is negative, the matrix reflects the space: an odd number of factors is negative. Two negative factors cancel in the orientation. For example, $\operatorname{diag}(-1,-1)$ is a rotation by $180^\circ$ and has the determinant $+1$.

Figure 1 shows a non-uniform scaling and a reflection of the unit square.

```graph
bounds: [-1.6, 1.6, 2.6, -0.5]
height: 350
width: 700
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[-1, 0], [0, 0], [0, 1], [-1, 1]], att: {fillColor: '#d62728', fillOpacity: 0.25, borders: {strokeColor: '#d62728', strokeWidth: 2}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[0, 0], [2, 0], [2, 0.5], [0, 0.5]], att: {fillColor: '#2455e6', fillOpacity: 0.25, borders: {strokeColor: '#2455e6', strokeWidth: 2}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[0, 0], [1, 0], [1, 1], [0, 1]], att: {fillColor: '#888888', fillOpacity: 0.12, borders: {strokeColor: '#555555', strokeWidth: 2, dash: 2}, vertices: {visible: false}, fixed: true}},
  {type: point, def: [1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#555555', strokeColor: '#555555'}},
  {type: point, def: [2, 0.5], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [-1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d62728', strokeColor: '#d62728'}},
  {type: text, def: [1.06, 1.12, '(1, 1)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#555555'}},
  {type: text, def: [2.06, 0.62, '(2, 0.5)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [-1.06, 1.12, '(−1, 1)'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', color: '#d62728'}},
  {type: text, def: [0.5, 1.4, 'unit square'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', color: '#555555'}},
  {type: text, def: [1.5, 0.25, 'diag(2, 0.5)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [-0.5, 0.5, 'diag(−1, 1)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', color: '#d62728'}}
]
```

**Fig. 1** The unit square (gray, dashed) and its images. The matrix $\operatorname{diag}(2, 0.5)$ (blue) doubles the width and halves the height, so the area stays 1. The matrix $\operatorname{diag}(-1, 1)$ (red) mirrors the square at the $y$-axis: the corner $(1,1)$ goes to $(-1,1)$ and the orientation reverses.

## Scaling Matrix in $ℝ^2$

A **2D scaling transformation** scales an object along the x-axis and y-axis. The linear transformation matrix is:

$$S = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}$$

> [!example]
> With $S=\operatorname{diag}(2, 0.5)$, the point $(1,1)$ goes to $(2\cdot1,\ 0.5\cdot1)=(2, 0.5)$. The determinant is $2\cdot0.5=1$, so areas do not change, although the shape changes.

In homogeneous coordinates, the matrix is $3\times3$:

$$S_{2D} = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

- $s_x$ → Scale factor along the x-axis.
- $s_y$ → Scale factor along the y-axis.
- The last row ensures that the transformation works in **homogeneous coordinates** (used in computer graphics).

Homogeneous coordinates add one extra coordinate with the value 1. A translation is not a linear map, but in this form it also becomes a matrix product. Scaling, rotation, and translation can then be combined into one matrix. For the pure linear map, the $2\times2$ matrix $S$ is sufficient.

**Applying the 2D Scaling Matrix**

For a point $P(x, y)$, the new coordinates after scaling are:

$$P' = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} s_x \cdot x \\ s_y \cdot y \\ 1 \end{bmatrix}$$

## Scaling Matrix in $ℝ^3$

A **3D scaling transformation** extends the 2D scaling to include the z-axis. The linear matrix is $\operatorname{diag}(s_x, s_y, s_z)$. In homogeneous coordinates, the matrix is $4\times4$:

$$S_{3D} = \begin{bmatrix} s_x & 0 & 0 & 0 \\ 0 & s_y & 0 & 0 \\ 0 & 0 & s_z & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

- $s_x$ → Scale factor along the x-axis.
- $s_y$ → Scale factor along the y-axis.
- $s_z$ → Scale factor along the z-axis.

**Applying the 3D Scaling Matrix**

For a point $P(x, y, z)$, the new coordinates after scaling are:

$$P' = \begin{bmatrix} s_x & 0 & 0 & 0 \\ 0 & s_y & 0 & 0 \\ 0 & 0 & s_z & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} = \begin{bmatrix} s_x \cdot x \\ s_y \cdot y \\ s_z \cdot z \\ 1 \end{bmatrix}$$

## Scaling Matrix in $ℝ^4$

The same pattern extends to **4D space** and to any dimension $n$: the linear scaling matrix is an $n\times n$ diagonal matrix, and the homogeneous form adds one row and one column.

The linear **4D scaling transformation** matrix is $\operatorname{diag}(s_x, s_y, s_z, s_w)$. In homogeneous coordinates, the matrix is $5\times5$:

$$S_{4D} = \begin{bmatrix} s_x & 0 & 0 & 0 & 0 \\ 0 & s_y & 0 & 0 & 0 \\ 0 & 0 & s_z & 0 & 0 \\ 0 & 0 & 0 & s_w & 0 \\ 0 & 0 & 0 & 0 & 1 \end{bmatrix}$$

- $s_x$ → Scale factor along the x-axis.
- $s_y$ → Scale factor along the y-axis.
- $s_z$ → Scale factor along the z-axis.
- $s_w$ → Scale factor along the w-axis.

**Applying the 4D Scaling Matrix**

For a point $P(x, y, z, w)$, the new coordinates after scaling are:

$$P' = \begin{bmatrix} s_x & 0 & 0 & 0 & 0 \\ 0 & s_y & 0 & 0 & 0 \\ 0 & 0 & s_z & 0 & 0 \\ 0 & 0 & 0 & s_w & 0 \\ 0 & 0 & 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \\ w \\ 1 \end{bmatrix} = \begin{bmatrix} s_x \cdot x \\ s_y \cdot y \\ s_z \cdot z \\ s_w \cdot w \\ 1 \end{bmatrix}$$

## Related transformations

A scaling matrix changes lengths along the coordinate axes only. A [[Skewing Matrices|skewing (shear) matrix]] instead shifts one coordinate in proportion to another and keeps the area.

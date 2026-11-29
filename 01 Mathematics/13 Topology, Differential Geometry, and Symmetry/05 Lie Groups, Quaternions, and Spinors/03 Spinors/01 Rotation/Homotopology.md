---
aliases:
  - homotopic
title: "Homotopy"
---

> [!TLDR]
> Two loops are homotopic when one can be deformed continuously into the other inside the space. The classes of homotopic loops form the fundamental group, which detects holes: around one hole the class is the winding number, and in $SO(3)$ there are only two classes.

## Homotopic

Two curves are **homotopic** if one can be continuously deformed into the other without cutting or gluing, and without leaving the space. The last condition is important: a hole in the space is a region that the deformation is not allowed to cross.

> [!Note]
> Two curves $\gamma_0,\gamma_1:[0,1]\to X$ in a space $X$ are called **homotopic** when a continuous map $H:[0,1]\times[0,1]\to X$ exists with $H(\cdot,0)=\gamma_0$ and $H(\cdot,1)=\gamma_1$. For curves, the endpoints stay fixed during the deformation. For loops, the deformation can also be free: each intermediate curve $H(\cdot,s)$ must be a loop, but its base point can move.

Read $H(\cdot,s)$ as a film: for each time $s$, it is one curve in $X$. At $s=0$ the film shows $\gamma_0$, at $s=1$ it shows $\gamma_1$, and continuity means that the curve never jumps.

## Simple-connectedness

A space is **simply connected** if it is connected and every loop in it can be contracted to a point inside the space. Examples are the plane, a filled disk, a solid ball, and the sphere surface $S^2$.

The surface of a cylinder is *not* simply connected. The cylinder surface can be deformed (deformation-retracted) onto one of its circles, and this deformation keeps all homotopy information. A loop that goes once around the cylinder corresponds to a loop that goes once around the circle. That loop cannot be contracted without leaving the space. The same is true for a plane with a hole and for an annulus.

## Homotopic classes

A **homotopy class** is a set of loops that are homotopic to each other. The classes of loops in a space $X$ form the fundamental group $\pi_1(X)$.

For spaces with $\pi_1(X)=\mathbb Z$ (circle, annulus, cylinder surface), the class is given by the **winding number**: the signed number of times the loop goes around the hole. Counterclockwise turns count as positive and clockwise turns as negative. The winding number applies only to spaces of this type. Other spaces have other fundamental groups. For example, $\pi_1(SO(3))=\mathbb Z_2$ has only two classes, and a loop has only a parity, not an integer count; refer to [[Homotopology classes in the Axis-Angle Space]].

| Winding number | Loop in an annulus |
| --- | --- |
| 0 | The loop does not go around the hole. It can be contracted to a point. |
| 1 | The loop goes around the hole once, counterclockwise. |
| 2 | The loop goes around the hole twice, counterclockwise. |

- All loops with the same winding number are *homotopic*.
- Loops with different winding numbers are *not homotopic*.

```graph
bounds: [-7.6, 2.9, 7.6, -2.6]
height: 275
width: 760
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: polygon, def: [[-3.0, 0.0], [-3.04, 0.39], [-3.15, 0.77], [-3.34, 1.11], [-3.59, 1.41], [-3.89, 1.66], [-4.23, 1.85], [-4.61, 1.96], [-5.0, 2.0], [-5.39, 1.96], [-5.77, 1.85], [-6.11, 1.66], [-6.41, 1.41], [-6.66, 1.11], [-6.85, 0.77], [-6.96, 0.39], [-7.0, 0.0], [-6.96, -0.39], [-6.85, -0.77], [-6.66, -1.11], [-6.41, -1.41], [-6.11, -1.66], [-5.77, -1.85], [-5.39, -1.96], [-5.0, -2.0], [-4.61, -1.96], [-4.23, -1.85], [-3.89, -1.66], [-3.59, -1.41], [-3.34, -1.11], [-3.15, -0.77], [-3.04, -0.39], [-3.0, 0.0], [-4.0, 0.0], [-4.02, -0.2], [-4.08, -0.38], [-4.17, -0.56], [-4.29, -0.71], [-4.44, -0.83], [-4.62, -0.92], [-4.8, -0.98], [-5.0, -1.0], [-5.2, -0.98], [-5.38, -0.92], [-5.56, -0.83], [-5.71, -0.71], [-5.83, -0.56], [-5.92, -0.38], [-5.98, -0.2], [-6.0, 0.0], [-5.98, 0.2], [-5.92, 0.38], [-5.83, 0.56], [-5.71, 0.71], [-5.56, 0.83], [-5.38, 0.92], [-5.2, 0.98], [-5.0, 1.0], [-4.8, 0.98], [-4.62, 0.92], [-4.44, 0.83], [-4.29, 0.71], [-4.17, 0.56], [-4.08, 0.38], [-4.02, 0.2], [-4.0, 0.0]], att: {fillColor: '#9aa5b1', fillOpacity: 0.3, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[2.0, 0.0], [1.96, 0.39], [1.85, 0.77], [1.66, 1.11], [1.41, 1.41], [1.11, 1.66], [0.77, 1.85], [0.39, 1.96], [0.0, 2.0], [-0.39, 1.96], [-0.77, 1.85], [-1.11, 1.66], [-1.41, 1.41], [-1.66, 1.11], [-1.85, 0.77], [-1.96, 0.39], [-2.0, 0.0], [-1.96, -0.39], [-1.85, -0.77], [-1.66, -1.11], [-1.41, -1.41], [-1.11, -1.66], [-0.77, -1.85], [-0.39, -1.96], [0.0, -2.0], [0.39, -1.96], [0.77, -1.85], [1.11, -1.66], [1.41, -1.41], [1.66, -1.11], [1.85, -0.77], [1.96, -0.39], [2.0, 0.0], [1.0, 0.0], [0.98, -0.2], [0.92, -0.38], [0.83, -0.56], [0.71, -0.71], [0.56, -0.83], [0.38, -0.92], [0.2, -0.98], [0.0, -1.0], [-0.2, -0.98], [-0.38, -0.92], [-0.56, -0.83], [-0.71, -0.71], [-0.83, -0.56], [-0.92, -0.38], [-0.98, -0.2], [-1.0, 0.0], [-0.98, 0.2], [-0.92, 0.38], [-0.83, 0.56], [-0.71, 0.71], [-0.56, 0.83], [-0.38, 0.92], [-0.2, 0.98], [0.0, 1.0], [0.2, 0.98], [0.38, 0.92], [0.56, 0.83], [0.71, 0.71], [0.83, 0.56], [0.92, 0.38], [0.98, 0.2], [1.0, 0.0]], att: {fillColor: '#9aa5b1', fillOpacity: 0.3, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[7.0, 0.0], [6.96, 0.39], [6.85, 0.77], [6.66, 1.11], [6.41, 1.41], [6.11, 1.66], [5.77, 1.85], [5.39, 1.96], [5.0, 2.0], [4.61, 1.96], [4.23, 1.85], [3.89, 1.66], [3.59, 1.41], [3.34, 1.11], [3.15, 0.77], [3.04, 0.39], [3.0, 0.0], [3.04, -0.39], [3.15, -0.77], [3.34, -1.11], [3.59, -1.41], [3.89, -1.66], [4.23, -1.85], [4.61, -1.96], [5.0, -2.0], [5.39, -1.96], [5.77, -1.85], [6.11, -1.66], [6.41, -1.41], [6.66, -1.11], [6.85, -0.77], [6.96, -0.39], [7.0, 0.0], [6.0, 0.0], [5.98, -0.2], [5.92, -0.38], [5.83, -0.56], [5.71, -0.71], [5.56, -0.83], [5.38, -0.92], [5.2, -0.98], [5.0, -1.0], [4.8, -0.98], [4.62, -0.92], [4.44, -0.83], [4.29, -0.71], [4.17, -0.56], [4.08, -0.38], [4.02, -0.2], [4.0, 0.0], [4.02, 0.2], [4.08, 0.38], [4.17, 0.56], [4.29, 0.71], [4.44, 0.83], [4.62, 0.92], [4.8, 0.98], [5.0, 1.0], [5.2, 0.98], [5.38, 0.92], [5.56, 0.83], [5.71, 0.71], [5.83, 0.56], [5.92, 0.38], [5.98, 0.2], [6.0, 0.0]], att: {fillColor: '#9aa5b1', fillOpacity: 0.3, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: circle, def: [[-5, 0], 2], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: circle, def: [[-5, 0], 1], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: circle, def: [[0, 0], 2], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: circle, def: [[0, 0], 1], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: circle, def: [[5, 0], 2], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: circle, def: [[5, 0], 1], att: {fixed: true, strokeColor: '#555555', strokeWidth: 1.5, fillOpacity: 0}},
  {type: curve, def: [f:-5+0.35*cos(x), f:1.5+0.35*sin(x), -1.0, 4.4], att: {strokeColor: '#2a9d4b', strokeWidth: 3, lastArrow: true}},
  {type: curve, def: [f:1.5*cos(x), f:1.5*sin(x), -1.3, 4.6], att: {strokeColor: '#2455e6', strokeWidth: 3, lastArrow: true}},
  {type: curve, def: [f:5+(1.5+0.35*cos(x/2))*cos(x), f:(1.5+0.35*cos(x/2))*sin(x), 0, 12.0], att: {strokeColor: '#d62728', strokeWidth: 3, lastArrow: true}},
  {type: text, def: [-5, -2.35, 'winding number 0'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0, -2.35, 'winding number 1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [5, -2.35, 'winding number 2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 1** Three loops in the annulus $1\le r\le2$ (gray). The green loop does not go around the hole and can shrink to a point. The blue loop goes around the hole once, and the red loop goes around it twice. No deformation inside the annulus changes one of these loops into another.

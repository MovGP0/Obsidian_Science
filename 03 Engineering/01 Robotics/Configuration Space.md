---
title: "Configuration Space (C-space)"
---

> [!TLDR]
> The configuration space is the set of all configurations of a robot. Its dimension is the count of degrees of freedom, and its shape (topology) tells which coordinates wrap around.

A **configuration** is a complete specification of the position of every point of a robot. For a planar arm with two revolute joints, the two joint angles $\mechanical{\varphi_1}$ and $\mechanical{\varphi_2}$ are sufficient: when you know them, you know where every link is.

- The configuration space (C-space) is the set (manifold) of all possible configurations of a system.
- The dimension of the configuration space is equal to the [[Degrees of Freedom]] of the system.

## Configuration Space Topology

The coordinates that describe the system can be bounded, unbounded, or periodic. This property gives the C-space its **topology** (its shape, independent of the selected coordinates). For example, a joint angle of $360°$ is the same configuration as $0°$, so a revolute joint gives a circle $S^1$, not a line segment.

| Example                                    | Topology                  | Intuitive Meaning                                  |
| ------------------------------------------ | ------------------------- | -------------------------------------------------- |
| $x ∈ ℝ$                                    | Line                      | 1D unbounded translation                           |
| $φ ∈ S^1$                                  | Circle (S¹)               | 1D periodic rotation                               |
| $(x, y) ∈ ℝ²$                              | Plane                     | 2D translation                                     |
| $(x, y, z) ∈ ℝ³$                           | 3D Space                  | 3D translation                                     |
| $θ ∈ [0,π],\ φ ∈ S^1$ (poles singular)     | Sphere (S²)               | Orientation of a direction vector                  |
| $x ∈ ℝ, φ ∈ S^1$                           | Cylinder (ℝ × S¹)         | Translation + rotation (prismatic + revolute)      |
| $(φ₁, φ₂) ∈ S^1 × S^1$                     | Torus (T² = S¹ × S¹)      | Two independent rotations                          |
| $(x, y, φ) ∈ ℝ² × S^1$                     | ℝ² × S¹ (3D)              | Planar position + heading (mobile robot)           |
| $(φ₁, φ₂, φ₃) ∈ S^1 × S^1 × S^1$           | 3-Torus (T³ = S¹ × S¹ × S¹) | Three independent shaft rotations                |
| $SO(2)$                                    | Rotation Group 2D (same shape as S¹) | All planar rotations                    |
| $SO(3)$                                    | Rotation Group 3D         | All 3D rigid body orientations                     |
| $ℝ³ × SO(3)$                               | Rigid Body Pose (SE(3))   | Full 6-DOF spatial motion                          |
| $(x, y)$ with $x² + y² ≤ r²$               | Disk                      | Constrained planar workspace                       |
| $(x, y, z)$ with $x² + y² + z² = r²$       | Sphere Surface (S²)       | Point on a sphere of constant radius (implicit S²) |
| $(x, y, z, φ) ∈ ℝ³ × S^1$                  | ℝ³ × S¹                   | 3D translation + rotation about one axis           |

> [!note]
> The circle $S^1$ describes a full rotation:
> $S^1 = [0,2π]$ with the end points $0$ and $2π$ identified (they are the same angle). In degrees, $0°$ and $360°$ are identified.

> [!note]
> Two topologies are equivalent, when one can be transformed into the other **without cutting or gluing**.

### Example: the torus of a 2R arm

A planar arm with two revolute joints (2R arm) has the configuration $(\mechanical{\varphi_1}, \mechanical{\varphi_2}) \in S^1 \times S^1$. You can draw this C-space in two ways:

- As a **flat square** $[0, 2\pi) \times [0, 2\pi)$. The left edge and the right edge are the same set of configurations ($\mechanical{\varphi_1} = 0$ and $\mechanical{\varphi_1} = 2\pi$). The bottom edge and the top edge are also the same ($\mechanical{\varphi_2} = 0$ and $\mechanical{\varphi_2} = 2\pi$).
- As a **torus**. Glue the left edge to the right edge to get a cylinder. Then glue the two end circles of the cylinder to get a torus. On the torus, no edges remain.

A motion that turns joint 1 past $360°$ leaves the square at the right edge and comes back at the left edge. On the torus, the same motion is one continuous curve. Fig. 1 and Fig. 2 show the same path $\mechanical{\varphi_1} = 4.8 + 3s$, $\mechanical{\varphi_2} = 0.8 + 4s$ for $s \in [0, 1]$.

```graph
bounds: [-1.3, 7.5, 7.6, -1.1]
height: 420
width: 440
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: polygon, def: [[0, 0], [6.2832, 0], [6.2832, 6.2832], [0, 6.2832]], att: {fillColor: '#dfe7fb', fillOpacity: 0.5, borders: {strokeColor: '#777777', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[2.6, 0], [3.7, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[2.6, 6.2832], [3.7, 6.2832]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, 2.5], [0, 3.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, 3.0], [0, 3.9]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: line, def: [[6.2832, 2.5], [6.2832, 3.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: line, def: [[6.2832, 3.0], [6.2832, 3.9]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2a9d8f', strokeWidth: 3, fixed: true}},
  {type: curve, def: ['f(t):4.8+3*t', 'f(t):0.8+4*t', 0, 0.49440], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: curve, def: ['f(t):4.8+3*t-2*PI', 'f(t):0.8+4*t', 0.49440, 1], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: point, def: [4.8, 0.8], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [1.5168, 4.8], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d62828', strokeColor: '#d62828'}},
  {type: text, def: [4.95, 0.55, 'start'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.65, 5.05, 'end'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [3.14, -0.55, 'φ₁ (rad)'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.75, 3.14, 'φ₂ (rad)'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle', rotate: 90}},
  {type: text, def: [0, -0.3, '0'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [6.2832, -0.3, '2π'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.25, 6.2832, '2π'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 1** C-space of a 2R arm drawn as a flat square. Edges with the same arrow marks are the same configurations. The red path leaves the square at φ₁ = 2π and continues at φ₁ = 0.

```graph3d
bounds: [-8, 6, 8, -6]
bounds3d: [[-3, 3], [-3, 3], [-1.5, 1.5]]
height: 420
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
  az: {slider: {start: 0.9, visible: false}}
  el: {slider: {start: 0.7, visible: false}}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):(2+0.7*cos(v))*cos(u)', 'f(u,v):(2+0.7*cos(v))*sin(u)', 'f(u,v):0.7*sin(v)', [0, 6.2832], [0, 6.2832]], att: {strokeColor: '#8aa4e8', strokeWidth: 0.6, stepsU: 36, stepsV: 14, fixed: true}},
  {type: curve3d, def: ['f(t):2+0.7*cos(t)', 'f(t):0', 'f(t):0.7*sin(t)', [0, 6.2832]], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: curve3d, def: ['f(t):2.7*cos(t)', 'f(t):2.7*sin(t)', 'f(t):0', [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: curve3d, def: ['f(t):(2+0.7*cos(0.8+4*t))*cos(4.8+3*t)', 'f(t):(2+0.7*cos(0.8+4*t))*sin(4.8+3*t)', 'f(t):0.7*sin(0.8+4*t)', [0, 1]], att: {strokeColor: '#d62828', strokeWidth: 4, fixed: true}},
  {type: point3d, def: [0.2177, -2.4782, 0.5021], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point3d, def: [0.1112, 2.0582, -0.6973], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d62828', strokeColor: '#d62828'}},
  {type: text3d, def: [[0.3, -2.9, 0.9], 'start'], att: {fontSize: 14, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0.1, 2.4, -1.1], 'end'], att: {fontSize: 14, fixed: true, color: '#d62828', anchorX: 'left'}},
  {type: text3d, def: [[2.2, 0, -1.0], 'φ₁ = 0'], att: {fontSize: 14, fixed: true, color: '#2a9d8f', anchorX: 'right'}},
  {type: text3d, def: [[-2.0, -2.9, 0], 'φ₂ = 0'], att: {fontSize: 14, fixed: true, color: '#2455e6', anchorX: 'left'}}
]
```

**Fig. 2** The same C-space as a torus with R = 2 and r = 0.7. φ₁ is the angle around the large circle and φ₂ is the angle around the tube. The dashed circles are the glued edges of Fig. 1, and the red path is now one continuous curve.

## Configuration Space Representation

The **Configuration Space** can be described using **explicit** or **implicit** representations.
- The **Explicit Representation** minimizes the count of numbers used to describe the configuration space
- The **Implicit Representation** embeds the space/topology into a higher-dimensional space/topology

> [!example] Position on a sphere
> **Explicit Representation** using $(θ, φ)$ coordinates (polar angle and longitude)
> - easy to work with
> - has a coordinate singularity at the poles: at a pole, all longitudes give the same point, so the longitude is not defined there, and a small motion near the pole can need a large change of longitude
> - the problem comes from the coordinates (the chart), not from the sphere. It is analogous to [gimbal lock](https://en.wikipedia.org/wiki/Gimbal_lock) of Euler angles on $SO(3)$
>
> **Implicit Representation** using $(x, y, z)$ coordinates with $x²+y²+z²=1$
> - can be more complex to work with (three numbers and one constraint for two degrees of freedom)
> - no issues at the poles

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $x, y, z$ | $\mathrm{m}$ | Position coordinates | Cartesian coordinates of a body or of a point on a sphere. |
| $r$ | $\mathrm{m}$ | Radius | Radius of the disk or sphere in the table. |
| $φ$, $\mechanical{\varphi_1}, \mechanical{\varphi_2}, φ_3$ | $\mathrm{rad}$ | Rotation angle | Joint angle, heading, or longitude. It is periodic with period $2\pi$. |
| $θ$ | $\mathrm{rad}$ | Polar angle | Angle from the pole of the sphere, $θ \in [0, \pi]$. |

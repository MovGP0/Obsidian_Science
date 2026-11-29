---
title: "Spacetime interval"
---

> [!TLDR]
> The spacetime interval $\mathrm d\mechanical{s}^2=-\mechanical{c}^2\mathrm dt^2+\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2$ is the separation of two events that all inertial observers agree on. Its sign tells whether the events are timelike, null, or spacelike, and so whether one event can cause the other.

The **spacetime interval** $\mathrm d\mechanical{s}^2$ measures the separation between two events in spacetime. Observers in relative motion disagree about the distance and about the time between two events, but they all get the same $\mathrm d\mechanical{s}^2$. See [[Spacetime Coordinates]] for the coordinates and the metric notation.

## Minkowski interval

In flat spacetime (special relativity) and in an inertial frame, the interval is

$$
\mathrm d\mechanical{s}^2=-\mechanical{c}^2\mathrm dt^2+\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2 .
$$

This note uses the signature $(-,+,+,+)$. Some books use the opposite signature $(+,-,-,-)$; then all signs of $\mathrm d\mechanical{s}^2$ below change.

**Example.** Event 1 is at the origin. Event 2 is at $t=2\,\unit{s}$ and $\mechanical{x}=3\times10^8\,\unit{m}$, which is one light-second. Then $\mathrm d\mechanical{s}^2=-(2\,\unit{light\text{-}s})^2+(1\,\unit{light\text{-}s})^2=-3\,(\unit{light\text{-}s})^2<0$. The interval is timelike: a signal at half the speed of light can go from event 1 to event 2.

### Interpretation of the spacetime interval

The quantity $\mathrm d\mechanical{s}^2$ encodes the nature of the separation between two events. Its sign tells whether signals or matter can travel between the events, and thus how the events fit into each other's causal structure (Fig. 1):

- **Timelike interval ($\mathrm d\mechanical{s}^2<0$)**:
    The events are separated in such a way that one could be the cause of the other.
    A massive particle, which travels at less than the speed of light, can move from one event to the other.
    In a suitable reference frame, the two events occur at the same spatial location and differ only in time. The time in that frame is the proper time $\mathrm d\tau=\sqrt{-\mathrm d\mechanical{s}^2}/\mechanical{c}$.

- **Spacelike interval ($\mathrm d\mechanical{s}^2>0$)**:
    The events are so far apart in space and so close together in time that no signal, not even light, can travel from one to the other. They are causally disconnected.
    In a suitable reference frame, these events occur simultaneously, but at different points in space. The distance in that frame is the proper distance $\sqrt{\mathrm d\mechanical{s}^2}$.

- **Null (lightlike) interval ($\mathrm d\mechanical{s}^2=0$)**:
    A light ray can travel from one event to the other.
    The events lie exactly on each other's light cones.
    Light (or anything that travels at the speed of light) can move from one event to the other, but no slower-than-light particle can do so directly.

Because all inertial observers agree on $\mathrm d\mechanical{s}^2$, they also agree on this classification. Thus a Lorentz transformation cannot change the time order of two timelike-separated events, and cause stays before effect for all observers. For two spacelike-separated events, different observers can disagree about which event happens first.

```graph
bounds: [-2.5, 2.5, 2.5, -2.5]
height: 520
width: 520
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: polygon, def: [[0, 0], [2.3, 2.3], [-2.3, 2.3]], att: {fixed: true, fillColor: '#f2c94c', fillOpacity: 0.22, borders: {strokeWidth: 0}, vertices: {visible: false}}},
  {type: polygon, def: [[0, 0], [2.3, -2.3], [-2.3, -2.3]], att: {fixed: true, fillColor: '#56a3d9', fillOpacity: 0.18, borders: {strokeWidth: 0}, vertices: {visible: false}}},
  {type: line, def: [[-2.4, 0], [2.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -2.4], [0, 2.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[-2.3, -2.3], [2.3, 2.3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#d97706', strokeWidth: 2}},
  {type: line, def: [[-2.3, 2.3], [2.3, -2.3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#d97706', strokeWidth: 2}},
  {type: curve, def: [[-2.1, -1.827, -1.582, -1.362, -1.162, -0.981, -0.814, -0.66, -0.516, -0.381, -0.25, -0.124, 0.0, 0.124, 0.25, 0.381, 0.516, 0.66, 0.814, 0.981, 1.162, 1.362, 1.582, 1.827, 2.1], [2.326, 2.083, 1.872, 1.69, 1.533, 1.401, 1.29, 1.198, 1.125, 1.07, 1.031, 1.008, 1.0, 1.008, 1.031, 1.07, 1.125, 1.198, 1.29, 1.401, 1.533, 1.69, 1.872, 2.083, 2.326]], att: {fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: [[-2.1, -1.827, -1.582, -1.362, -1.162, -0.981, -0.814, -0.66, -0.516, -0.381, -0.25, -0.124, 0.0, 0.124, 0.25, 0.381, 0.516, 0.66, 0.814, 0.981, 1.162, 1.362, 1.582, 1.827, 2.1], [-2.326, -2.083, -1.872, -1.69, -1.533, -1.401, -1.29, -1.198, -1.125, -1.07, -1.031, -1.008, -1.0, -1.008, -1.031, -1.07, -1.125, -1.198, -1.29, -1.401, -1.533, -1.69, -1.872, -2.083, -2.326]], att: {fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: [[2.326, 2.083, 1.872, 1.69, 1.533, 1.401, 1.29, 1.198, 1.125, 1.07, 1.031, 1.008, 1.0, 1.008, 1.031, 1.07, 1.125, 1.198, 1.29, 1.401, 1.533, 1.69, 1.872, 2.083, 2.326], [-2.1, -1.827, -1.582, -1.362, -1.162, -0.981, -0.814, -0.66, -0.516, -0.381, -0.25, -0.124, 0.0, 0.124, 0.25, 0.381, 0.516, 0.66, 0.814, 0.981, 1.162, 1.362, 1.582, 1.827, 2.1]], att: {fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: [[-2.326, -2.083, -1.872, -1.69, -1.533, -1.401, -1.29, -1.198, -1.125, -1.07, -1.031, -1.008, -1.0, -1.008, -1.031, -1.07, -1.125, -1.198, -1.29, -1.401, -1.533, -1.69, -1.872, -2.083, -2.326], [-2.1, -1.827, -1.582, -1.362, -1.162, -0.981, -0.814, -0.66, -0.516, -0.381, -0.25, -0.124, 0.0, 0.124, 0.25, 0.381, 0.516, 0.66, 0.814, 0.981, 1.162, 1.362, 1.582, 1.827, 2.1]], att: {fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 0], [0.4, 1.7]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: line, def: [[0, 0], [1.2, 1.2]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#a16207', strokeWidth: 3}},
  {type: line, def: [[0, 0], [1.7, 0.6]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#a22836', strokeWidth: 2.5}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: point, def: [0.4, 1.7], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [1.2, 1.2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#a16207', strokeColor: '#a16207'}},
  {type: point, def: [1.7, 0.6], att: {size: 4, fixed: true, withLabel: false, fillColor: '#a22836', strokeColor: '#a22836'}},
  {type: text, def: [0.1, 2.38, 'ct'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.38, 0.14, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.12, -0.16, 'O'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.52, 1.74, 'A'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.32, 1.1, 'B'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.82, 0.6, 'C'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-0.95, 2.2, 'Future'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.0, -2.2, 'Past'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-1.95, -0.35, 'Elsewhere'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1.6, -2.05, 'light cone'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#b45309'}}
]
```

**Fig. 1** Light cone of the event O in the $(\mechanical{x},\mechanical{c}t)$ plane, with both axes in the same length unit. Event A is timelike to O ($\mechanical{s}^2<0$), event B is null ($\mechanical{s}^2=0$, on the light cone), and event C is spacelike ($\mechanical{s}^2>0$). The dashed hyperbolae are the events with $\mechanical{s}^2=-1$ (inside the cone) and $\mechanical{s}^2=+1$ (outside the cone); a Lorentz boost moves an event along its hyperbola but never across the light cone.

## Expanding universe: the FLRW interval

> [!note] Scope
> This section leaves special relativity. It uses the interval of an expanding universe, which belongs to cosmology and general relativity, and it prepares the Galilean-coordinate exercise below. The physics of the expansion itself is not treated here.

For an observer at rest relative to the mean matter of a spatially flat expanding universe, the interval has the Friedmann–Lemaître–Robertson–Walker (FLRW) form

$$
\mathrm d\mechanical{s}^2=-\mechanical{c}^2\,\mathrm dt^2+a(t)^2\left(\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2\right),
$$

where $a(t)$ is the scale factor for the expansion (or contraction) of the universe. When $a$ is constant, a change of spatial units gives back the Minkowski interval.

Expand the scale factor to first order about the present time $t_0$:

$$
a(t)\approx a_0\left[1+H_0\,(t-t_0)\right],\qquad a_0=a(t_0)=1,
$$

with the Hubble constant $H_0$. Then, to first order in $H_0(t-t_0)$,

$$
\mathrm d\mechanical{s}^2\approx-\mechanical{c}^2\,\mathrm dt^2+\left[1+2H_0\,(t-t_0)\right]\left(\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2\right).
$$

## Interval in Galilean coordinates of a moving observer

### The transformation

Let $(t,\mechanical{x})$ be the coordinates of the observer at rest relative to the mean matter. A second observer moves uniformly with the velocity $\mechanical{v}$ along $\mechanical{x}$. Instead of a Lorentz transformation, use the Galilean transformation

$$
\mechanical{x}'=\mechanical{x}-\mechanical{v}t,\qquad t'=t,
\qquad\Longrightarrow\qquad
\mathrm d\mechanical{x}=\mathrm d\mechanical{x}'+\mechanical{v}\,\mathrm dt'.
$$

This is only a relabelling of the same events. It does not change the geometry: the interval between two given events stays the same number. Substitute $\mathrm d\mechanical{x}$ and $t=t'$ into the first-order interval (with $\mathrm d\mechanical{y}=\mathrm d\mechanical{z}=0$):

$$
\begin{aligned}
\mathrm d\mechanical{s}^2
&\approx-\mechanical{c}^2\,\mathrm dt'^2+\left[1+2H_0\,(t'-t_0)\right]\left(\mathrm d\mechanical{x}'+\mechanical{v}\,\mathrm dt'\right)^2\\
&=-\mechanical{c}^2\,\mathrm dt'^2+\left[1+2H_0\,(t'-t_0)\right]\left(\mathrm d\mechanical{x}'^2+2\mechanical{v}\,\mathrm d\mechanical{x}'\,\mathrm dt'+\mechanical{v}^2\,\mathrm dt'^2\right).
\end{aligned}
$$

### Generalization to three spatial dimensions

With

$$
\begin{aligned}
\mathrm d\mechanical{\mathbf x}'^2&=\mathrm d\mechanical{x}'^2+\mathrm d\mechanical{y}'^2+\mathrm d\mechanical{z}'^2,\\
\mechanical{\mathbf v}&=(\mechanical{v}_x,\mechanical{v}_y,\mechanical{v}_z),\\
\mechanical{\mathbf v}\cdot\mathrm d\mechanical{\mathbf x}'&=\mechanical{v}_x\,\mathrm d\mechanical{x}'+\mechanical{v}_y\,\mathrm d\mechanical{y}'+\mechanical{v}_z\,\mathrm d\mechanical{z}',
\end{aligned}
$$

and $\mechanical{\mathbf x}'=\mechanical{\mathbf x}-\mechanical{\mathbf v}t$, we get

$$
\mathrm d\mechanical{s}^2\approx-\mechanical{c}^2\,\mathrm dt'^2+\left[1+2H_0\,(t'-t_0)\right]\left(\mathrm d\mechanical{\mathbf x}'^2+2(\mechanical{\mathbf v}\cdot\mathrm d\mechanical{\mathbf x}')\,\mathrm dt'+\mechanical{v}^2\,\mathrm dt'^2\right).
$$

### Time dilation

On human time scales, the term $H_0\,(t-t_0)$ is negligible, because $1/H_0$ is of the order of the age of the universe. Thus, in one spatial dimension,

$$
\mathrm d\mechanical{s}^2=-\mechanical{c}^2\left(1-\frac{\mechanical{v}^2}{\mechanical{c}^2}\right)\mathrm dt'^2+2\mechanical{v}\,\mathrm d\mechanical{x}'\,\mathrm dt'+\mathrm d\mechanical{x}'^2 .
$$

The Galilean transformation $GT(\mechanical{v})$ changes the metric of the [[Metric Tensor of the Universe|universe]] in the coordinates $(t,\mechanical{x})$ as follows:

$$
g=\begin{pmatrix}
-\mechanical{c}^2 & 0\\
0 & 1
\end{pmatrix}
\ \xrightarrow{GT(\mechanical{v})}\
g'=\begin{pmatrix}
-\mechanical{c}^2\left(1-\frac{\mechanical{v}^2}{\mechanical{c}^2}\right) & \mechanical{v}\\
\mechanical{v} & 1
\end{pmatrix}.
$$

In the coordinates $(\mechanical{c}t',\mechanical{x}')$, the same metric has the dimensionless components $g'_{00}=-\left(1-\frac{\mechanical{v}^2}{\mechanical{c}^2}\right)$ and $g'_{01}=g'_{10}=\frac{\mechanical{v}}{\mechanical{c}}$.

Two checks show what this metric means:

- **Clock of the moving observer.** The clock stays at $\mathrm d\mechanical{x}'=0$. Its proper time is $\mathrm d\tau=\sqrt{-\mathrm d\mechanical{s}^2}/\mechanical{c}=\sqrt{1-\mechanical{v}^2/\mechanical{c}^2}\,\mathrm dt'$. Because $t'=t$, this is exactly the special-relativistic time dilation of a clock that moves with $\mechanical{v}$ relative to the original frame.
- **Light.** Set $\mathrm d\mechanical{s}^2=0$. The solutions are $\mathrm d\mechanical{x}'/\mathrm dt'=\mechanical{c}-\mechanical{v}$ and $-(\mechanical{c}+\mechanical{v})$. The coordinate speed of light is different in the two directions, because $t'=t$ keeps the simultaneity of the original frame.

> [!note]
> This is a Galilean-coordinate exercise. A Galilean relabelling of flat spacetime leaves the curvature zero. It reproduces the special-relativistic time dilation relative to the original frame, because it only re-uses that frame's time. A Lorentz boost keeps the metric equal to $\eta$; in standard relativity, the off-diagonal term is an artifact of the non-Lorentz coordinates (a choice of simultaneity), not a new field. The interpretation as a gravitomagnetic potential below belongs to the Machian framework of [[01.05 The Cosmic Gravitational Metric and the Potentials]].
>
> Sign convention: the substitution above gives $g'_{01}=+\mechanical{v}/\mechanical{c}$ for $\mechanical{x}'=\mechanical{x}-\mechanical{v}t$. That source writes $-\mechanical{v}/\mechanical{c}$, because it substitutes in the opposite direction; this is the same metric for a frame that moves with $-\mechanical{v}$.

### Machian interpretation

In the Machian framework, the components of $g'$ get these meanings:

- The metric factor $g'_{00}=-\left(1-\frac{\mechanical{v}^2}{\mechanical{c}^2}\right)$ (in coordinates $(\mechanical{c}t',\mechanical{x}')$) determines the behavior of moving clocks.
- The **gravitomagnetic potential**, which is the term $g'_{01}=g'_{10}$ (in coordinates $(\mechanical{c}t',\mechanical{x}')$), is said to determine the laws of motion, the origin of inertia, and the inertial forces, as well as effects that involve the [[Spin Angular Momentum]].

In rotating frames, the framework attributes the inertial effects to the curl of this potential, which acts as a cosmic gravitomagnetic field:

$$
\mechanical{\mathbf B}_{gU}=-\nabla\times\mechanical{\mathbf v}=-2\mechanical{\boldsymbol\Omega},
$$

where $\mechanical{\boldsymbol\Omega}$ is the angular velocity of a reference frame that rotates in the matter-filled universe.

This is similar to the magnetic field in electromagnetism, which is the curl of the vector potential, $\nabla\times\magnetic{\mathbf A}=\magnetic{\mathbf B}$. With the framework's dimensionless potential

$$
\mechanical{\mathbf A}_g=-\frac{\mechanical{\mathbf v}}{\mechanical{c}},
$$

we get

$$
\nabla\times\mechanical{\mathbf A}_g=\mechanical{\mathbf B}_g=-\frac{2\mechanical{\boldsymbol\Omega}}{\mechanical{c}} .
$$

The [[Gravitational potential]] of the universe $\mechanical{\Phi}_U$ changes in a moving frame to

$$
\mechanical{\Phi}_U'=\gamma\,\mechanical{\Phi}_U=\frac{\mechanical{\Phi}_U}{\sqrt{1-\frac{\mechanical{v}^2}{\mechanical{c}^2}}} .
$$

This relation belongs to the Machian framework. It is not a standard result of special or general relativity, and this note gives no source for it.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{s}$ | $\unit{m}$ | Spacetime interval | Invariant separation of two events; $\mathrm d\mechanical{s}^2$ can be negative. |
| $t,t'$ | $\unit{s}$ | Coordinate time | Time of an event in the rest frame and in the moving Galilean frame. |
| $t_0$ | $\unit{s}$ | Present time | Time about which the scale factor is expanded. |
| $\tau$ | $\unit{s}$ | Proper time | Time that a clock measures along its path. |
| $\mechanical{x},\mechanical{y},\mechanical{z},\mechanical{x}',\mechanical{y}',\mechanical{z}'$ | $\unit{m}$ | Spatial coordinates | Position of an event in the rest frame and in the moving frame. |
| $\mechanical{\mathbf x}'$ | $\unit{m}$ | Position vector | Spatial position in the moving frame. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |
| $\mechanical{v},\mechanical{\mathbf v}$ | $\unit{m\,s^{-1}}$ | Velocity | Velocity of the moving observer relative to the mean matter. |
| $a(t),a_0$ | $1$ | Scale factor | Relative size of the universe, normalized to $1$ at $t_0$. |
| $H_0$ | $\unit{s^{-1}}$ | Hubble constant | Present expansion rate of the universe. |
| $g,g'$ | — | Metric | Metric matrix in $(t,\mechanical{x})$ coordinates before and after the Galilean transformation. |
| $g'_{00},g'_{01},g'_{10}$ | $1$ | Metric components | Dimensionless components in $(\mechanical{c}t',\mechanical{x}')$ coordinates. |
| $\gamma$ | $1$ | Lorentz factor | $1/\sqrt{1-\mechanical{v}^2/\mechanical{c}^2}$. |
| $\mechanical{\mathbf B}_{gU},\mechanical{\mathbf B}_g$ | $\unit{s^{-1}}$, $\unit{m^{-1}}$ | Cosmic gravitomagnetic field | Curl of the frame velocity or of the dimensionless potential, in the Machian framework. |
| $\mechanical{\boldsymbol\Omega}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | Rotation of a frame relative to the matter of the universe. |
| $\mechanical{\mathbf A}_g$ | $1$ | Gravitomagnetic potential | Dimensionless potential $-\mechanical{\mathbf v}/\mechanical{c}$ of the Machian framework. |
| $\mechanical{\Phi}_U,\mechanical{\Phi}_U'$ | $\unit{m^2\,s^{-2}}$ | Gravitational potential of the universe | Potential in the rest frame and in the moving frame. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Electromagnetic potential used in the analogy. |
| $\magnetic{\mathbf B}$ | $\unit{T}$ | Magnetic flux density | Curl of the magnetic vector potential. |

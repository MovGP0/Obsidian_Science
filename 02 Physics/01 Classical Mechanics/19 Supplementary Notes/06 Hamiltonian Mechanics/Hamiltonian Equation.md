---
title: "Hamiltonian Equation"
---

> [!TLDR]
> The Hamiltonian $\energy{H}(q,p,t)$ describes a system by coordinates and momenta. Hamilton's equations $\dot q_k=\partial\energy{H}/\partial p_k$ and $\dot p_k=-\partial\energy{H}/\partial q_k$ give its motion, and under common conditions $\energy{H}=\energy{T}+\energy{V}$.

## Definition

The Lagrangian $\energy{L}(q,\dot q,t)$ uses coordinates $q_k$ and velocities $\dot q_k$. The Hamiltonian uses coordinates $q_k$ and momenta $p_k$ instead. The momentum that belongs to the coordinate $q_k$ is

$$
p_k = \frac{\partial \energy{L}}{\partial \dot q_k}. \tag{1}
$$

The Hamiltonian is

$$ \energy{H} = \sum_k p_k \dot{q}_k - \energy{L} \tag{2} $$

In Eq. (2), write every velocity $\dot q_k$ as a function of the coordinates and momenta. Then $\energy{H}=\energy{H}(q,p,t)$. This change of variables is the [[Legendre transformation]] of $\energy{L}$ with respect to the velocities.

## Hamilton's equations

The Euler–Lagrange equations are $n$ second-order equations for $n$ coordinates. Hamilton's equations replace them with $2n$ first-order equations:

$$
\dot q_k = \frac{\partial \energy{H}}{\partial p_k}, \qquad
\dot p_k = -\frac{\partial \energy{H}}{\partial q_k}. \tag{3}
$$

The first equation gives the velocity from the momentum. The second equation is Newton's second law in generalized form: the force $-\partial\energy{H}/\partial q_k$ changes the momentum. If $\energy{H}$ does not depend explicitly on time, then $d\energy{H}/dt=\partial\energy{H}/\partial t=0$, and $\energy{H}$ is conserved. For the derivation of Eq. (3), see [[12.03 Canonical Variables and Hamilton's Equations]].

## When is H the total energy?

If $\energy{T}$ is quadratic in the velocities and the constraints and the potential do not depend on time, then:

$$ \energy{H} = \energy{T} + \energy{V} \tag{4} $$

$\energy{T}$ = Kinetic Energy of the system
$\energy{V}$ = Potential Energy of the system

The conditions in detail:

- The constraints do not depend on time. Then $\energy{T}$ is a homogeneous quadratic function of the velocities, $\energy{T}=\frac12\sum_{j,k}a_{jk}(q)\,\dot q_j\dot q_k$.
- The potential $\energy{V}(q)$ does not depend on the velocities. Then $p_k=\partial\energy{T}/\partial\dot q_k$.

For a homogeneous quadratic function, Euler's theorem gives $\sum_k\dot q_k\,\partial\energy{T}/\partial\dot q_k=2\energy{T}$. Thus

$$
\energy{H} = 2\energy{T} - (\energy{T}-\energy{V}) = \energy{T}+\energy{V}.
$$

If a condition is not true, for example for a bead on a rotating wire or a charge in a magnetic field, $\energy{H}$ can differ from $\energy{T}+\energy{V}$. Then Eq. (2) remains the definition. See also [[12.04 Energy and the Hamiltonian]].

## Example: harmonic oscillator

A mass $\mechanical{m}$ moves on a spring with spring constant $\mechanical{k}$. The Lagrangian is $\energy{L}=\frac12\mechanical{m}\dot{\mechanical{x}}^2-\frac12\mechanical{k}\mechanical{x}^2$.

**Step 1.** Momentum from Eq. (1): $\mechanical{p}=\mechanical{m}\dot{\mechanical{x}}$, thus $\dot{\mechanical{x}}=\mechanical{p}/\mechanical{m}$.

**Step 2.** Hamiltonian from Eq. (2):

$$
\energy{H} = \mechanical{p}\,\frac{\mechanical{p}}{\mechanical{m}} - \left(\frac{\mechanical{p}^2}{2\mechanical{m}} - \frac12\mechanical{k}\mechanical{x}^2\right)
= \frac{\mechanical{p}^2}{2\mechanical{m}} + \frac12\mechanical{k}\mechanical{x}^2 . \tag{5}
$$

This is $\energy{T}+\energy{V}$, as Eq. (4) predicts.

**Step 3.** Hamilton's equations from Eq. (3):

$$
\dot{\mechanical{x}} = \frac{\partial\energy{H}}{\partial\mechanical{p}} = \frac{\mechanical{p}}{\mechanical{m}}, \qquad
\dot{\mechanical{p}} = -\frac{\partial\energy{H}}{\partial\mechanical{x}} = -\mechanical{k}\mechanical{x}.
$$

**Step 4.** Combine them: $\mechanical{m}\ddot{\mechanical{x}}=-\mechanical{k}\mechanical{x}$. The solution oscillates with $\signal{\omega}=\sqrt{\mechanical{k}/\mechanical{m}}$.

**Phase space.** The energy $\energy{H}=\energy{E}$ is constant. Thus the state $(\mechanical{x},\mechanical{p})$ stays on the curve $\mechanical{p}^2/(2\mechanical{m})+\frac12\mechanical{k}\mechanical{x}^2=\energy{E}$. This curve is an ellipse with semi-axes $\mechanical{x}_{\max}=\sqrt{2\energy{E}/\mechanical{k}}$ and $\mechanical{p}_{\max}=\sqrt{2\mechanical{m}\energy{E}}$. The vector $(\dot{\mechanical{x}},\dot{\mechanical{p}})=(\partial\energy{H}/\partial\mechanical{p},\,-\partial\energy{H}/\partial\mechanical{x})$ is tangent to the ellipse. Thus Hamilton's equations move the state along a curve of constant energy.

**Numbers.** For $\mechanical{m}=\quantity{1}{kg}$, $\mechanical{k}=\quantity{4}{N\,m^{-1}}$ and $\energy{E}=\quantity{2}{J}$: $\mechanical{x}_{\max}=\quantity{1}{m}$, $\mechanical{p}_{\max}=\quantity{2}{kg\,m\,s^{-1}}$, and $\signal{\omega}=\quantity{2}{rad\,s^{-1}}$. One cycle around the ellipse takes $\signal{T}=2\pi/\signal{\omega}\approx\quantity{3.14}{s}$.

```graph
bounds: [-2.3, 4.2, 2.3, -4.2]
height: 480
width: 560
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[-1.440, -3.120], [-1.560, -2.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.452, -2.143], [-1.548, -1.857]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.473, -1.165], [-1.527, -0.835]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.500, -0.175], [-1.500, 0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.527, 0.835], [-1.473, 1.165]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.548, 1.857], [-1.452, 2.143]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.560, 2.880], [-1.440, 3.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.930, -3.093], [-1.070, -2.907]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.940, -2.120], [-1.060, -1.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.961, -1.154], [-1.039, -0.846]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.000, -0.175], [-1.000, 0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.039, 0.846], [-0.961, 1.154]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.060, 1.880], [-0.940, 2.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-1.070, 2.907], [-0.930, 3.093]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.422, -3.052], [-0.578, -2.948]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.426, -2.074], [-0.574, -1.926]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.440, -1.120], [-0.560, -0.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.500, -0.175], [-0.500, 0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.560, 0.880], [-0.440, 1.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.574, 1.926], [-0.426, 2.074]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.578, 2.948], [-0.422, 3.052]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.082, -3.000], [-0.082, -3.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.082, -2.000], [-0.082, -2.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.082, -1.000], [-0.082, -1.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.082, 1.000], [0.082, 1.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.082, 2.000], [0.082, 2.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[-0.082, 3.000], [0.082, 3.000]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.578, -2.948], [0.422, -3.052]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.574, -1.926], [0.426, -2.074]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.560, -0.880], [0.440, -1.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.500, 0.175], [0.500, -0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.440, 1.120], [0.560, 0.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.426, 2.074], [0.574, 1.926]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.422, 3.052], [0.578, 2.948]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.070, -2.907], [0.930, -3.093]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.060, -1.880], [0.940, -2.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.039, -0.846], [0.961, -1.154]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.000, 0.175], [1.000, -0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.961, 1.154], [1.039, 0.846]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.940, 2.120], [1.060, 1.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[0.930, 3.093], [1.070, 2.907]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.560, -2.880], [1.440, -3.120]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.548, -1.857], [1.452, -2.143]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.527, -0.835], [1.473, -1.165]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.500, 0.175], [1.500, -0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.473, 1.165], [1.527, 0.835]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.452, 2.143], [1.548, 1.857]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: line, def: [[1.440, 3.120], [1.560, 2.880]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#999999', strokeWidth: 1.5, fixed: true, highlight: false}},
  {type: curve, def: ['f(t):0.5*cos(t)', 'f(t):1*sin(t)', 0, 6.2832], att: {strokeColor: '#16a085', strokeWidth: 3, fixed: true, highlight: false}},
  {type: curve, def: ['f(t):1*cos(t)', 'f(t):2*sin(t)', 0, 6.2832], att: {strokeColor: '#1f4e8c', strokeWidth: 3, fixed: true, highlight: false}},
  {type: curve, def: ['f(t):1.5*cos(t)', 'f(t):3*sin(t)', 0, 6.2832], att: {strokeColor: '#8e44ad', strokeWidth: 3, fixed: true, highlight: false}},
  {type: text, def: [1.68, 3.9, 'E = 4.5 J'], att: {fixed: true, fontSize: 14, strokeColor: '#8e44ad', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.68, 3.5, 'E = 2 J'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.68, 3.1, 'E = 0.5 J'], att: {fixed: true, fontSize: 14, strokeColor: '#16a085', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.25, -0.3, 'x (m)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, 4.0, 'p (kg·m/s)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Phase space of the harmonic oscillator with $\mechanical{m}=\quantity{1}{kg}$ and $\mechanical{k}=\quantity{4}{N\,m^{-1}}$. The colored ellipses are the level sets $\energy{H}=\energy{E}$. The gray arrows show the direction of the Hamiltonian vector field $(\partial\energy{H}/\partial\mechanical{p},\,-\partial\energy{H}/\partial\mechanical{x})$. The state moves clockwise along its ellipse.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Function of coordinates, momenta and time that generates the motion. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | Kinetic energy minus potential energy. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | Energy of motion of the system. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | Energy of position of the system. |
| $\energy{E}$ | $\unit{J}$ | Total energy | Constant value of $\energy{H}$ on one phase-space curve. |
| $q_k,\dot q_k$ | — | Generalized coordinates and velocities | Coordinates of the system and their time derivatives. |
| $p_k$ | — | Generalized momenta | Momenta conjugate to the coordinates $q_k$. |
| $\mechanical{x}$ | $\unit{m}$ | Displacement | Position of the oscillator mass from equilibrium. |
| $\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum of the oscillator mass. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the oscillator. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Stiffness of the spring. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Oscillation rate of the oscillator. |
| $\signal{T}$ | $\unit{s}$ | Period | Time for one cycle around the ellipse. |
| $t$ | $\unit{s}$ | Time | Independent variable of the motion. |

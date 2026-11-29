---
title: "Double pendulum"
---

> [!TLDR]
> A double pendulum is a pendulum that hangs from the bob of another pendulum. The Lagrangian method gives two coupled nonlinear equations of motion: for small angles they reduce to two normal modes, and for large angles the motion is chaotic.

A double pendulum is one of the simplest mechanical systems with chaotic motion. It has only two degrees of freedom, and its equations are fully deterministic. But for large swings, a tiny change in the starting angle gives a completely different motion after a few seconds. This note derives the equations of motion with the [[Lagrange Equation|Lagrangian method]] and then shows the two limits: regular small oscillations and chaos.

**System and assumptions.** A mass $\mechanical{m}_1$ hangs on a rod of length $\mechanical{l}_1$ from a fixed pivot. A second mass $\mechanical{m}_2$ hangs on a rod of length $\mechanical{l}_2$ from $\mechanical{m}_1$. The rods are rigid and massless, the masses are point masses, and the motion stays in one vertical plane. There is no friction. The angles $\mechanical{\theta}_1$ and $\mechanical{\theta}_2$ are measured from the downward vertical. They are the two generalized coordinates. The $\mechanical{y}$-axis points up, with the pivot at the origin.

**Determine the Position of Each Mass**

The position of $\mechanical{m}_1$ is:

$$
\mechanical{x}_1 = \mechanical{l}_1 \sin(\mechanical{\theta}_1)
$$

$$
\mechanical{y}_1 = -\mechanical{l}_1 \cos(\mechanical{\theta}_1)
$$

The position of $\mechanical{m}_2$ relative to $\mechanical{m}_1$ is:

$$
\mechanical{x}_2 = \mechanical{x}_1 + \mechanical{l}_2 \sin(\mechanical{\theta}_2)
$$

$$
\mechanical{y}_2 = \mechanical{y}_1 - \mechanical{l}_2 \cos(\mechanical{\theta}_2)
$$

**Determine the Velocities of Each Mass**

$$
\mechanical{\dot{x}}_1 = \mechanical{l}_1 \cos(\mechanical{\theta}_1) \mechanical{\dot{\theta}}_1
$$

$$
\mechanical{\dot{y}}_1 = \mechanical{l}_1 \sin(\mechanical{\theta}_1) \mechanical{\dot{\theta}}_1
$$

$$
\mechanical{\dot{x}}_2 = \mechanical{\dot{x}}_1 + \mechanical{l}_2 \cos(\mechanical{\theta}_2) \mechanical{\dot{\theta}}_2
$$

$$
\mechanical{\dot{y}}_2 = \mechanical{\dot{y}}_1 + \mechanical{l}_2 \sin(\mechanical{\theta}_2) \mechanical{\dot{\theta}}_2
$$

**Determine the Kinetic Energy**

$$
\energy{T} = \frac{1}{2} \mechanical{m}_1 (\mechanical{\dot{x}}_1^2 + \mechanical{\dot{y}}_1^2) + \frac{1}{2} \mechanical{m}_2 (\mechanical{\dot{x}}_2^2 + \mechanical{\dot{y}}_2^2)
$$

For the first mass, $\mechanical{\dot x}_1^2+\mechanical{\dot y}_1^2=\mechanical{l}_1^2\mechanical{\dot\theta}_1^2$. For the second mass, expand the squares and use $\cos\mechanical{\theta}_1\cos\mechanical{\theta}_2+\sin\mechanical{\theta}_1\sin\mechanical{\theta}_2=\cos(\mechanical{\theta}_1-\mechanical{\theta}_2)$:

$$
\mechanical{\dot x}_2^2+\mechanical{\dot y}_2^2
=\mechanical{l}_1^2\mechanical{\dot\theta}_1^2+\mechanical{l}_2^2\mechanical{\dot\theta}_2^2
+2\mechanical{l}_1\mechanical{l}_2\mechanical{\dot\theta}_1\mechanical{\dot\theta}_2\cos(\mechanical{\theta}_1-\mechanical{\theta}_2).
$$

Thus the kinetic energy in the generalized coordinates is

$$
\energy{T} = \frac12(\mechanical{m}_1+\mechanical{m}_2)\mechanical{l}_1^2\mechanical{\dot\theta}_1^2
+\frac12\mechanical{m}_2\mechanical{l}_2^2\mechanical{\dot\theta}_2^2
+\mechanical{m}_2\mechanical{l}_1\mechanical{l}_2\mechanical{\dot\theta}_1\mechanical{\dot\theta}_2\cos(\mechanical{\theta}_1-\mechanical{\theta}_2).
$$

The last term couples the two angles. It is largest when the two rods are parallel.

**Determine the Potential Energy** (under gravity)

$$
\energy{U} = \mechanical{m}_1 \mechanical{g} \mechanical{y}_1 + \mechanical{m}_2 \mechanical{g} \mechanical{y}_2
= -(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}\mechanical{l}_1\cos(\mechanical{\theta}_1)-\mechanical{m}_2\mechanical{g}\mechanical{l}_2\cos(\mechanical{\theta}_2)
$$

**Apply the Lagrangian equation**

$$
\energy{L} = \energy{T} - \energy{U}
$$

In the mixed form, with $\mechanical{\dot x}_1$ and $\mechanical{\dot y}_1$ still present:

$$
\energy{L} = \frac{1}{2} \mechanical{m}_1 \mechanical{l}_1^2 \mechanical{\dot{\theta}}_1^2 + \frac{1}{2} \mechanical{m}_2 \left[(\mechanical{\dot{x}}_1 + \mechanical{l}_2 \cos(\mechanical{\theta}_2) \mechanical{\dot{\theta}}_2)^2 + (\mechanical{\dot{y}}_1 + \mechanical{l}_2 \sin(\mechanical{\theta}_2) \mechanical{\dot{\theta}}_2)^2\right] + \mechanical{m}_1 \mechanical{g} \mechanical{l}_1 \cos(\mechanical{\theta}_1) + \mechanical{m}_2 \mechanical{g} (\mechanical{l}_1 \cos(\mechanical{\theta}_1) + \mechanical{l}_2 \cos(\mechanical{\theta}_2))
$$

Fully in the generalized coordinates:

$$
\energy{L} = \frac12(\mechanical{m}_1+\mechanical{m}_2)\mechanical{l}_1^2\mechanical{\dot\theta}_1^2
+\frac12\mechanical{m}_2\mechanical{l}_2^2\mechanical{\dot\theta}_2^2
+\mechanical{m}_2\mechanical{l}_1\mechanical{l}_2\mechanical{\dot\theta}_1\mechanical{\dot\theta}_2\cos(\mechanical{\theta}_1-\mechanical{\theta}_2)
+(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}\mechanical{l}_1\cos(\mechanical{\theta}_1)
+\mechanical{m}_2\mechanical{g}\mechanical{l}_2\cos(\mechanical{\theta}_2)
$$

**Apply the [[Euler-Lagrange equation]]**

$$
\frac{d}{dt} \left( \frac{\partial \energy{L}}{\partial \dot{q}_i} \right) - \frac{\partial \energy{L}}{\partial q_i} = 0
$$

**Compute the terms**

| | $${\mechanical{\theta}}_1$$ | $${\mechanical{\theta}}_2$$ |
|--|--|--|
| $$\frac{\partial \energy{L}}{\partial \mechanical{\dot{\theta}}_i}$$ | $$ (\mechanical{m}_1 + \mechanical{m}_2) \mechanical{l}_1^2 \mechanical{\dot{\theta}}_1 + \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_2 \cos(\mechanical{\theta}_1 - \mechanical{\theta}_2) $$ | $$\mechanical{m}_2 \mechanical{l}_2^2 \mechanical{\dot{\theta}}_2 + \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_1 \cos(\mechanical{\theta}_1 - \mechanical{\theta}_2)$$ |
| $$ \frac{\partial \energy{L}}{\partial \mechanical{\theta}_i}$$ | $$ -\mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_1 \mechanical{\dot{\theta}}_2 \sin(\mechanical{\theta}_1 - \mechanical{\theta}_2) - (\mechanical{m}_1 + \mechanical{m}_2) \mechanical{g} \mechanical{l}_1 \sin(\mechanical{\theta}_1) $$ | $$\mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_1 \mechanical{\dot{\theta}}_2 \sin(\mechanical{\theta}_1 - \mechanical{\theta}_2) - \mechanical{m}_2 \mechanical{g} \mechanical{l}_2 \sin(\mechanical{\theta}_2)$$ |
| $$ \frac{d}{dt} \left( \frac{\partial \energy{L}}{\partial \mechanical{\dot{\theta}}_i} \right)$$ | $$(\mechanical{m}_1 + \mechanical{m}_2) \mechanical{l}_1^2 \mechanical{\ddot{\theta}}_1 + \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\ddot{\theta}}_2 \cos(\mechanical{\theta}_1 - \mechanical{\theta}_2) - \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_2 (\mechanical{\dot{\theta}}_1 - \mechanical{\dot{\theta}}_2) \sin(\mechanical{\theta}_1 - \mechanical{\theta}_2) $$ | $$\mechanical{m}_2 \mechanical{l}_2^2 \mechanical{\ddot{\theta}}_2 + \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\ddot{\theta}}_1 \cos(\mechanical{\theta}_1 - \mechanical{\theta}_2) - \mechanical{m}_2 \mechanical{l}_1 \mechanical{l}_2 \mechanical{\dot{\theta}}_1 (\mechanical{\dot{\theta}}_1 - \mechanical{\dot{\theta}}_2) \sin(\mechanical{\theta}_1 - \mechanical{\theta}_2)$$ |

## Equations of motion

Insert the table entries into the Euler–Lagrange equation. In the first equation, the two velocity terms combine to $\mechanical{m}_2\mechanical{l}_1\mechanical{l}_2\mechanical{\dot\theta}_2^2\sin(\mechanical{\theta}_1-\mechanical{\theta}_2)$; divide by $\mechanical{l}_1$. In the second equation, they combine to $-\mechanical{m}_2\mechanical{l}_1\mechanical{l}_2\mechanical{\dot\theta}_1^2\sin(\mechanical{\theta}_1-\mechanical{\theta}_2)$; divide by $\mechanical{m}_2\mechanical{l}_2$. The result is

$$
(\mechanical{m}_1+\mechanical{m}_2)\mechanical{l}_1\mechanical{\ddot\theta}_1
+\mechanical{m}_2\mechanical{l}_2\mechanical{\ddot\theta}_2\cos(\mechanical{\theta}_1-\mechanical{\theta}_2)
+\mechanical{m}_2\mechanical{l}_2\mechanical{\dot\theta}_2^2\sin(\mechanical{\theta}_1-\mechanical{\theta}_2)
+(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}\sin(\mechanical{\theta}_1)=0
\tag{1}
$$

$$
\mechanical{l}_2\mechanical{\ddot\theta}_2
+\mechanical{l}_1\mechanical{\ddot\theta}_1\cos(\mechanical{\theta}_1-\mechanical{\theta}_2)
-\mechanical{l}_1\mechanical{\dot\theta}_1^2\sin(\mechanical{\theta}_1-\mechanical{\theta}_2)
+\mechanical{g}\sin(\mechanical{\theta}_2)=0
\tag{2}
$$

The two equations are coupled: each contains both angular accelerations. They are also nonlinear, because the angles occur inside sine and cosine and the angular velocities occur squared. There is no closed-form solution in general, so the motion is calculated numerically.

**Checks.**

- If $\mechanical{m}_2\to0$, Eq. (1) becomes $\mechanical{l}_1\mechanical{\ddot\theta}_1+\mechanical{g}\sin\mechanical{\theta}_1=0$, the simple pendulum.
- The energy $\energy{T}+\energy{U}$ is conserved, because $\energy{L}$ does not depend explicitly on time.

## Small oscillations: normal modes

For small angles, use $\sin\mechanical{\theta}\approx\mechanical{\theta}$ and $\cos(\mechanical{\theta}_1-\mechanical{\theta}_2)\approx1$, and drop the products of small quantities such as $\mechanical{\dot\theta}^2\mechanical{\theta}$. Eqs. (1) and (2) become linear:

$$
(\mechanical{m}_1+\mechanical{m}_2)\mechanical{l}_1\mechanical{\ddot\theta}_1+\mechanical{m}_2\mechanical{l}_2\mechanical{\ddot\theta}_2+(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}\mechanical{\theta}_1=0,
\qquad
\mechanical{l}_1\mechanical{\ddot\theta}_1+\mechanical{l}_2\mechanical{\ddot\theta}_2+\mechanical{g}\mechanical{\theta}_2=0 .
$$

Take the symmetric case $\mechanical{m}_1=\mechanical{m}_2=\mechanical{m}$ and $\mechanical{l}_1=\mechanical{l}_2=\mechanical{l}$, and try a solution in which both angles oscillate with the same angular frequency $\signal{\omega}$: $\mechanical{\theta}_k=A_k\cos(\signal{\omega} t)$. With $\lambda=\signal{\omega}^2\mechanical{l}/\mechanical{g}$:

$$
\begin{pmatrix} 2-2\lambda & -\lambda\\ -\lambda & 1-\lambda\end{pmatrix}
\begin{pmatrix} A_1\\ A_2\end{pmatrix}=0 .
$$

A non-zero solution needs a zero determinant, $2(1-\lambda)^2-\lambda^2=0$, so $\lambda=2\mp\sqrt2$. The two **normal modes** are

$$
\signal{\omega}_{1}=\sqrt{(2-\sqrt2)\,\frac{\mechanical{g}}{\mechanical{l}}}\approx0.765\sqrt{\frac{\mechanical{g}}{\mechanical{l}}},
\quad A_2=\sqrt2\,A_1
\qquad\text{(in phase)},
$$

$$
\signal{\omega}_{2}=\sqrt{(2+\sqrt2)\,\frac{\mechanical{g}}{\mechanical{l}}}\approx1.848\sqrt{\frac{\mechanical{g}}{\mechanical{l}}},
\quad A_2=-\sqrt2\,A_1
\qquad\text{(opposite phase)}.
$$

In the slow mode, both rods swing to the same side; the lower rod swings further. In the fast mode, they swing to opposite sides. Every small motion is a sum of these two modes. The frequency ratio $\signal{\omega}_2/\signal{\omega}_1=\sqrt{(2+\sqrt2)/(2-\sqrt2)}=1+\sqrt2$ is irrational, so the sum never repeats exactly: the small-angle motion is regular but only quasi-periodic. See also [[14.06 Small Oscillations of a Double Pendulum]].

```graph
bounds: [-1.7, 0.215, 21.6, -0.19]
height: 330
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [20.8, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -0.17], [0, 0.175]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: functiongraph, def: [f:0.05*cos(2.3972*x)+0.05*cos(5.7874*x), 0, 20], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2, numberPointsHigh: 2000}},
  {type: functiongraph, def: [f:0.0707107*(cos(2.3972*x)-cos(5.7874*x)), 0, 20], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2, numberPointsHigh: 2000}},
  {type: text, def: [21.2, -0.012, 't (s)'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.3, 0.175, 'θ (rad)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [10, -0.012, '10'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [20, -0.012, '20'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.3, 0.1, '0.1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.3, -0.1, '−0.1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-0.1, 0.1], [0.1, 0.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[-0.1, -0.1], [0.1, -0.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[13.0, 0.19], [14.2, 0.19]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 2}},
  {type: line, def: [[17.0, 0.19], [18.2, 0.19]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: text, def: [14.4, 0.19, 'θ₁(t)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [18.4, 0.19, 'θ₂(t)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 1** Small oscillations of a double pendulum with $\mechanical{l}_1=\mechanical{l}_2=\quantity{1}{m}$, $\mechanical{m}_1=\mechanical{m}_2=\quantity{1}{kg}$, and $\mechanical{g}=\quantity{9.81}{m\,s^{-2}}$, released at rest from $\mechanical{\theta}_1=\quantity{0.1}{rad}$, $\mechanical{\theta}_2=0$. The curves show the linearized (normal-mode) solution, a superposition of the two modes with $\signal{\omega}_1\approx\quantity{2.40}{rad\,s^{-1}}$ and $\signal{\omega}_2\approx\quantity{5.79}{rad\,s^{-1}}$. The motion is regular: the pattern nearly repeats, and a small change of the start gives a small change of the curves.

## Large oscillations: chaos

For large angles, the nonlinear terms in Eqs. (1) and (2) are important. The normal modes no longer exist, and the motion becomes **chaotic**: the difference between two motions with almost the same start grows approximately exponentially in time. After some time, the motion is unpredictable in practice, although the equations are deterministic. The reason is the strong nonlinear coupling: energy moves between the two rods in an irregular way, and the lower rod can flip over the top.

```graph
bounds: [-1.7, 2.35, 21.6, -2.25]
height: 380
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [20.8, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -2.1], [0, 2.15]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: curve, def: [[0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9, 1.95, 2, 2.05, 2.1, 2.15, 2.2, 2.25, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.65, 2.7, 2.75, 2.8, 2.85, 2.9, 2.95, 3, 3.05, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35, 3.4, 3.45, 3.5, 3.55, 3.6, 3.65, 3.7, 3.75, 3.8, 3.85, 3.9, 3.95, 4, 4.05, 4.1, 4.15, 4.2, 4.25, 4.3, 4.35, 4.4, 4.45, 4.5, 4.55, 4.6, 4.65, 4.7, 4.75, 4.8, 4.85, 4.9, 4.95, 5, 5.05, 5.1, 5.15, 5.2, 5.25, 5.3, 5.35, 5.4, 5.45, 5.5, 5.55, 5.6, 5.65, 5.7, 5.75, 5.8, 5.85, 5.9, 5.95, 6, 6.05, 6.1, 6.15, 6.2, 6.25, 6.3, 6.35, 6.4, 6.45, 6.5, 6.55, 6.6, 6.65, 6.7, 6.75, 6.8, 6.85, 6.9, 6.95, 7, 7.05, 7.1, 7.15, 7.2, 7.25, 7.3, 7.35, 7.4, 7.45, 7.5, 7.55, 7.6, 7.65, 7.7, 7.75, 7.8, 7.85, 7.9, 7.95, 8, 8.05, 8.1, 8.15, 8.2, 8.25, 8.3, 8.35, 8.4, 8.45, 8.5, 8.55, 8.6, 8.65, 8.7, 8.75, 8.8, 8.85, 8.9, 8.95, 9, 9.05, 9.1, 9.15, 9.2, 9.25, 9.3, 9.35, 9.4, 9.45, 9.5, 9.55, 9.6, 9.65, 9.7, 9.75, 9.8, 9.85, 9.9, 9.95, 10, 10.05, 10.1, 10.15, 10.2, 10.25, 10.3, 10.35, 10.4, 10.45, 10.5, 10.55, 10.6, 10.65, 10.7, 10.75, 10.8, 10.85, 10.9, 10.95, 11, 11.05, 11.1, 11.15, 11.2, 11.25, 11.3, 11.35, 11.4, 11.45, 11.5, 11.55, 11.6, 11.65, 11.7, 11.75, 11.8, 11.85, 11.9, 11.95, 12, 12.05, 12.1, 12.15, 12.2, 12.25, 12.3, 12.35, 12.4, 12.45, 12.5, 12.55, 12.6, 12.65, 12.7, 12.75, 12.8, 12.85, 12.9, 12.95, 13, 13.05, 13.1, 13.15, 13.2, 13.25, 13.3, 13.35, 13.4, 13.45, 13.5, 13.55, 13.6, 13.65, 13.7, 13.75, 13.8, 13.85, 13.9, 13.95, 14, 14.05, 14.1, 14.15, 14.2, 14.25, 14.3, 14.35, 14.4, 14.45, 14.5, 14.55, 14.6, 14.65, 14.7, 14.75, 14.8, 14.85, 14.9, 14.95, 15, 15.05, 15.1, 15.15, 15.2, 15.25, 15.3, 15.35, 15.4, 15.45, 15.5, 15.55, 15.6, 15.65, 15.7, 15.75, 15.8, 15.85, 15.9, 15.95, 16, 16.05, 16.1, 16.15, 16.2, 16.25, 16.3, 16.35, 16.4, 16.45, 16.5, 16.55, 16.6, 16.65, 16.7, 16.75, 16.8, 16.85, 16.9, 16.95, 17, 17.05, 17.1, 17.15, 17.2, 17.25, 17.3, 17.35, 17.4, 17.45, 17.5, 17.55, 17.6, 17.65, 17.7, 17.75, 17.8, 17.85, 17.9, 17.95, 18, 18.05, 18.1, 18.15, 18.2, 18.25, 18.3, 18.35, 18.4, 18.45, 18.5, 18.55, 18.6, 18.65, 18.7, 18.75, 18.8, 18.85, 18.9, 18.95, 19, 19.05, 19.1, 19.15, 19.2, 19.25, 19.3, 19.35, 19.4, 19.45, 19.5, 19.55, 19.6, 19.65, 19.7, 19.75, 19.8, 19.85, 19.9, 19.95, 20], [1.5, 1.49, 1.45, 1.39, 1.31, 1.2, 1.08, 0.95, 0.8, 0.66, 0.52, 0.4, 0.29, 0.21, 0.14, 0.08, -0.01, -0.13, -0.28, -0.44, -0.62, -0.81, -0.99, -1.15, -1.29, -1.41, -1.49, -1.55, -1.59, -1.6, -1.58, -1.54, -1.48, -1.38, -1.27, -1.14, -0.99, -0.84, -0.68, -0.52, -0.38, -0.25, -0.15, -0.09, -0.07, -0.04, 0.02, 0.11, 0.25, 0.4, 0.57, 0.75, 0.93, 1.11, 1.26, 1.4, 1.51, 1.59, 1.64, 1.67, 1.68, 1.66, 1.62, 1.55, 1.46, 1.34, 1.18, 1, 0.8, 0.6, 0.4, 0.21, 0.05, -0.08, -0.17, -0.22, -0.25, -0.3, -0.37, -0.47, -0.59, -0.72, -0.85, -0.97, -1.09, -1.19, -1.28, -1.34, -1.39, -1.41, -1.41, -1.39, -1.34, -1.27, -1.19, -1.08, -0.97, -0.84, -0.71, -0.59, -0.47, -0.37, -0.28, -0.19, -0.09, 0.03, 0.17, 0.33, 0.51, 0.7, 0.87, 1.04, 1.18, 1.3, 1.39, 1.45, 1.49, 1.5, 1.48, 1.44, 1.38, 1.3, 1.2, 1.09, 0.96, 0.82, 0.68, 0.53, 0.39, 0.26, 0.16, 0.09, 0.08, 0.1, 0.12, 0.08, -0.01, -0.14, -0.29, -0.46, -0.64, -0.82, -1, -1.18, -1.34, -1.47, -1.58, -1.66, -1.71, -1.73, -1.73, -1.7, -1.65, -1.57, -1.46, -1.32, -1.15, -0.93, -0.68, -0.41, -0.15, 0.08, 0.28, 0.44, 0.57, 0.63, 0.64, 0.61, 0.59, 0.6, 0.63, 0.68, 0.74, 0.79, 0.85, 0.89, 0.92, 0.93, 0.93, 0.9, 0.86, 0.79, 0.7, 0.59, 0.46, 0.31, 0.14, -0.03, -0.2, -0.35, -0.46, -0.53, -0.54, -0.48, -0.34, -0.11, 0.07, 0.16, 0.2, 0.18, 0.12, 0.03, -0.08, -0.21, -0.34, -0.46, -0.59, -0.7, -0.8, -0.87, -0.92, -0.94, -0.93, -0.88, -0.79, -0.66, -0.47, -0.18, 0.14, 0.36, 0.53, 0.65, 0.74, 0.81, 0.85, 0.87, 0.87, 0.85, 0.81, 0.76, 0.69, 0.6, 0.51, 0.41, 0.31, 0.22, 0.14, 0.09, 0.07, 0.09, 0.16, 0.32, 0.5, 0.59, 0.6, 0.54, 0.43, 0.28, 0.1, -0.09, -0.27, -0.45, -0.61, -0.77, -0.93, -1.09, -1.25, -1.4, -1.51, -1.58, -1.61, -1.61, -1.56, -1.48, -1.37, -1.22, -1.03, -0.82, -0.56, -0.26, 0.07, 0.38, 0.63, 0.85, 1.04, 1.2, 1.31, 1.38, 1.41, 1.38, 1.31, 1.18, 1.04, 0.92, 0.8, 0.68, 0.57, 0.44, 0.3, 0.14, -0.04, -0.23, -0.43, -0.63, -0.81, -0.96, -1.07, -1.13, -1.14, -1.09, -0.98, -0.79, -0.51, -0.27, -0.1, 0.05, 0.17, 0.28, 0.39, 0.49, 0.59, 0.68, 0.75, 0.81, 0.85, 0.87, 0.86, 0.84, 0.79, 0.73, 0.65, 0.56, 0.46, 0.36, 0.26, 0.18, 0.12, 0.09, 0.11, 0.2, 0.36, 0.49, 0.54, 0.51, 0.42, 0.28, 0.11, -0.07, -0.25, -0.44, -0.61, -0.78, -0.95, -1.12, -1.29, -1.44, -1.55, -1.62, -1.66, -1.66, -1.62, -1.55, -1.44, -1.3, -1.13, -0.93, -0.69, -0.41, -0.08, 0.24, 0.52, 0.75, 0.96, 1.13, 1.27, 1.36, 1.41, 1.42, 1.37, 1.27, 1.13, 0.99, 0.86, 0.74, 0.62, 0.49, 0.36, 0.2, 0.03, -0.15, -0.35, -0.55, -0.74, -0.91, -1.03, -1.11, -1.14, -1.11, -1.02, -0.86, -0.6, -0.34, -0.15, -0, 0.12, 0.23, 0.34, 0.44, 0.54, 0.63, 0.71]], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2}},
  {type: curve, def: [[0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9, 1.95, 2, 2.05, 2.1, 2.15, 2.2, 2.25, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.65, 2.7, 2.75, 2.8, 2.85, 2.9, 2.95, 3, 3.05, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35, 3.4, 3.45, 3.5, 3.55, 3.6, 3.65, 3.7, 3.75, 3.8, 3.85, 3.9, 3.95, 4, 4.05, 4.1, 4.15, 4.2, 4.25, 4.3, 4.35, 4.4, 4.45, 4.5, 4.55, 4.6, 4.65, 4.7, 4.75, 4.8, 4.85, 4.9, 4.95, 5, 5.05, 5.1, 5.15, 5.2, 5.25, 5.3, 5.35, 5.4, 5.45, 5.5, 5.55, 5.6, 5.65, 5.7, 5.75, 5.8, 5.85, 5.9, 5.95, 6, 6.05, 6.1, 6.15, 6.2, 6.25, 6.3, 6.35, 6.4, 6.45, 6.5, 6.55, 6.6, 6.65, 6.7, 6.75, 6.8, 6.85, 6.9, 6.95, 7, 7.05, 7.1, 7.15, 7.2, 7.25, 7.3, 7.35, 7.4, 7.45, 7.5, 7.55, 7.6, 7.65, 7.7, 7.75, 7.8, 7.85, 7.9, 7.95, 8, 8.05, 8.1, 8.15, 8.2, 8.25, 8.3, 8.35, 8.4, 8.45, 8.5, 8.55, 8.6, 8.65, 8.7, 8.75, 8.8, 8.85, 8.9, 8.95, 9, 9.05, 9.1, 9.15, 9.2, 9.25, 9.3, 9.35, 9.4, 9.45, 9.5, 9.55, 9.6, 9.65, 9.7, 9.75, 9.8, 9.85, 9.9, 9.95, 10, 10.05, 10.1, 10.15, 10.2, 10.25, 10.3, 10.35, 10.4, 10.45, 10.5, 10.55, 10.6, 10.65, 10.7, 10.75, 10.8, 10.85, 10.9, 10.95, 11, 11.05, 11.1, 11.15, 11.2, 11.25, 11.3, 11.35, 11.4, 11.45, 11.5, 11.55, 11.6, 11.65, 11.7, 11.75, 11.8, 11.85, 11.9, 11.95, 12, 12.05, 12.1, 12.15, 12.2, 12.25, 12.3, 12.35, 12.4, 12.45, 12.5, 12.55, 12.6, 12.65, 12.7, 12.75, 12.8, 12.85, 12.9, 12.95, 13, 13.05, 13.1, 13.15, 13.2, 13.25, 13.3, 13.35, 13.4, 13.45, 13.5, 13.55, 13.6, 13.65, 13.7, 13.75, 13.8, 13.85, 13.9, 13.95, 14, 14.05, 14.1, 14.15, 14.2, 14.25, 14.3, 14.35, 14.4, 14.45, 14.5, 14.55, 14.6, 14.65, 14.7, 14.75, 14.8, 14.85, 14.9, 14.95, 15, 15.05, 15.1, 15.15, 15.2, 15.25, 15.3, 15.35, 15.4, 15.45, 15.5, 15.55, 15.6, 15.65, 15.7, 15.75, 15.8, 15.85, 15.9, 15.95, 16, 16.05, 16.1, 16.15, 16.2, 16.25, 16.3, 16.35, 16.4, 16.45, 16.5, 16.55, 16.6, 16.65, 16.7, 16.75, 16.8, 16.85, 16.9, 16.95, 17, 17.05, 17.1, 17.15, 17.2, 17.25, 17.3, 17.35, 17.4, 17.45, 17.5, 17.55, 17.6, 17.65, 17.7, 17.75, 17.8, 17.85, 17.9, 17.95, 18, 18.05, 18.1, 18.15, 18.2, 18.25, 18.3, 18.35, 18.4, 18.45, 18.5, 18.55, 18.6, 18.65, 18.7, 18.75, 18.8, 18.85, 18.9, 18.95, 19, 19.05, 19.1, 19.15, 19.2, 19.25, 19.3, 19.35, 19.4, 19.45, 19.5, 19.55, 19.6, 19.65, 19.7, 19.75, 19.8, 19.85, 19.9, 19.95, 20], [1.5, 1.49, 1.45, 1.39, 1.31, 1.2, 1.08, 0.95, 0.8, 0.66, 0.52, 0.4, 0.29, 0.21, 0.14, 0.08, -0.01, -0.13, -0.28, -0.44, -0.62, -0.81, -0.99, -1.15, -1.29, -1.41, -1.49, -1.55, -1.59, -1.6, -1.58, -1.54, -1.48, -1.39, -1.27, -1.14, -0.99, -0.84, -0.68, -0.53, -0.38, -0.25, -0.15, -0.09, -0.07, -0.04, 0.02, 0.11, 0.25, 0.4, 0.57, 0.75, 0.93, 1.11, 1.26, 1.4, 1.51, 1.59, 1.64, 1.67, 1.68, 1.66, 1.62, 1.56, 1.46, 1.34, 1.19, 1, 0.8, 0.6, 0.4, 0.22, 0.05, -0.08, -0.17, -0.22, -0.25, -0.3, -0.37, -0.47, -0.59, -0.72, -0.85, -0.97, -1.09, -1.19, -1.28, -1.34, -1.39, -1.41, -1.41, -1.39, -1.34, -1.28, -1.19, -1.09, -0.97, -0.84, -0.71, -0.59, -0.47, -0.37, -0.28, -0.19, -0.09, 0.02, 0.17, 0.33, 0.51, 0.69, 0.87, 1.04, 1.18, 1.3, 1.39, 1.45, 1.49, 1.5, 1.48, 1.45, 1.39, 1.3, 1.2, 1.09, 0.96, 0.82, 0.68, 0.53, 0.39, 0.26, 0.16, 0.09, 0.08, 0.1, 0.12, 0.08, -0, -0.13, -0.29, -0.46, -0.64, -0.82, -1, -1.18, -1.34, -1.47, -1.58, -1.66, -1.71, -1.73, -1.73, -1.7, -1.65, -1.57, -1.46, -1.32, -1.15, -0.94, -0.68, -0.41, -0.16, 0.07, 0.27, 0.44, 0.56, 0.63, 0.64, 0.61, 0.59, 0.6, 0.63, 0.68, 0.73, 0.79, 0.84, 0.89, 0.92, 0.93, 0.93, 0.9, 0.86, 0.79, 0.71, 0.6, 0.47, 0.31, 0.15, -0.03, -0.2, -0.35, -0.46, -0.53, -0.55, -0.49, -0.35, -0.12, 0.06, 0.16, 0.19, 0.18, 0.13, 0.04, -0.07, -0.2, -0.33, -0.45, -0.58, -0.69, -0.79, -0.86, -0.92, -0.93, -0.92, -0.86, -0.77, -0.63, -0.43, -0.14, 0.17, 0.38, 0.54, 0.66, 0.75, 0.81, 0.85, 0.86, 0.85, 0.83, 0.78, 0.72, 0.65, 0.57, 0.48, 0.38, 0.29, 0.2, 0.14, 0.1, 0.1, 0.14, 0.25, 0.43, 0.57, 0.62, 0.6, 0.51, 0.38, 0.21, 0.03, -0.16, -0.35, -0.52, -0.69, -0.86, -1.03, -1.2, -1.37, -1.5, -1.59, -1.63, -1.64, -1.62, -1.55, -1.45, -1.32, -1.15, -0.96, -0.73, -0.46, -0.14, 0.2, 0.49, 0.74, 0.96, 1.15, 1.3, 1.42, 1.5, 1.54, 1.53, 1.48, 1.38, 1.24, 1.08, 0.92, 0.77, 0.63, 0.48, 0.32, 0.14, -0.05, -0.24, -0.44, -0.61, -0.75, -0.84, -0.88, -0.85, -0.74, -0.53, -0.3, -0.16, -0.06, -0.01, 0.02, 0.02, 0.01, -0.02, -0.05, -0.09, -0.13, -0.15, -0.16, -0.15, -0.12, -0.06, 0.04, 0.19, 0.43, 0.67, 0.81, 0.87, 0.86, 0.8, 0.68, 0.52, 0.34, 0.15, -0.04, -0.22, -0.38, -0.52, -0.64, -0.74, -0.84, -0.92, -0.99, -1.06, -1.13, -1.2, -1.26, -1.29, -1.28, -1.22, -1.13, -0.99, -0.81, -0.59, -0.33, -0.04, 0.24, 0.48, 0.69, 0.86, 0.98, 1.05, 1.08, 1.06, 1.01, 0.97, 0.93, 0.9, 0.87, 0.84, 0.81, 0.76, 0.7, 0.62, 0.52, 0.41, 0.26, 0.1, -0.08, -0.28, -0.47, -0.67, -0.85, -1.01, -1.14, -1.22, -1.27, -1.26, -1.21, -1.11, -0.95, -0.71, -0.41, -0.15, 0.05, 0.22, 0.38, 0.53, 0.69, 0.84, 0.99, 1.13, 1.25, 1.35, 1.43, 1.49, 1.52]], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: text, def: [21.2, -0.12, 't (s)'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.3, 2.15, 'θ₁ (rad)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [10, -0.12, '10'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [20, -0.12, '20'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.3, 1.5, '1.5'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.3, -1.5, '−1.5'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-0.1, 1.5], [0.1, 1.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[-0.1, -1.5], [0.1, -1.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[9.2, 2.15], [10.4, 2.15]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 2}},
  {type: line, def: [[14.6, 2.15], [15.8, 2.15]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: text, def: [10.6, 2.15, 'θ₁(0) = 1.500 rad'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [16.0, 2.15, 'θ₁(0) = 1.501 rad'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 2** Numerical solution of Eqs. (1) and (2) for large angles, with the same parameters as in Fig. 1. Both runs start at rest with $\mechanical{\theta}_2(0)=\quantity{1.5}{rad}$; the start angles $\mechanical{\theta}_1(0)$ differ by only $\quantity{0.001}{rad}$. The curves of $\mechanical{\theta}_1(t)$ agree to within $\quantity{0.05}{rad}$ until $t\approx\quantity{12}{s}$ and then separate completely. The lower rod flips over the top several times in this motion.

```manim
const { Line, Dot, Text, ParametricFunction, DecimalNumber, ValueTracker, FadeIn, linear } = manim;

// Double pendulum, m1 = m2 = 1 kg, l1 = l2 = 1 m, g = 9.81 m/s^2, solved with RK4 (dt = 1 ms).
const g = 9.81, T = 12, dt = 0.001, every = 10, h = dt * every;
const f = (s) => {
  const a1 = s[0], a2 = s[1], w1 = s[2], w2 = s[3], D = a1 - a2, c = Math.cos(D), sn = Math.sin(D);
  const b1 = -w2 * w2 * sn - 2 * g * Math.sin(a1), b2 = w1 * w1 * sn - g * Math.sin(a2);
  const det = 2 - c * c;
  return [w1, w2, (b1 - c * b2) / det, (2 * b2 - c * b1) / det];
};
const solve = (s0) => {
  let s = s0.slice();
  const A1 = [s[0]], A2 = [s[1]];
  const n = Math.round(T / dt);
  for (let k = 1; k <= n; k++) {
    const k1 = f(s), k2 = f(s.map((v, i) => v + dt / 2 * k1[i]));
    const k3 = f(s.map((v, i) => v + dt / 2 * k2[i])), k4 = f(s.map((v, i) => v + dt * k3[i]));
    s = s.map((v, i) => v + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
    if (k % every === 0) { A1.push(s[0]); A2.push(s[1]); }
  }
  return [A1, A2];
};
const runs = [solve([2.0, 2.0, 0, 0]), solve([2.001, 2.0, 0, 0])];
const at = (arr, t) => { const i = Math.min(arr.length - 2, Math.floor(t / h)); const u = t / h - i; return arr[i] * (1 - u) + arr[i + 1] * u; };

const S = 1.3, cxs = [-3.5, 3.5], py = 0.5;
const joints = (p, t) => {
  const a1 = at(runs[p][0], t), a2 = at(runs[p][1], t), cx = cxs[p];
  const j1 = [cx + S * Math.sin(a1), py - S * Math.cos(a1), 0];
  return [j1, [j1[0] + S * Math.sin(a2), j1[1] - S * Math.cos(a2), 0]];
};
const tracker = new ValueTracker(0);
const colors = ['#58c4dd', '#fc6255'];
const parts = [];
[0, 1].forEach((p) => {
  const piv = [cxs[p], py, 0];
  const j = joints(p, 0);
  const rod1 = new Line({ start: piv, end: j[0], color: '#dddddd', strokeWidth: 4 });
  const rod2 = new Line({ start: j[0], end: j[1], color: '#dddddd', strokeWidth: 4 });
  const bob1 = new Dot({ point: j[0], radius: 0.12, color: '#ffffff' });
  const bob2 = new Dot({ point: j[1], radius: 0.14, color: colors[p] });
  const trail = new ParametricFunction({ func: (t) => joints(p, t)[1], tRange: [0, 0.01], numSamples: 2, color: colors[p], strokeWidth: 2 });
  rod1.addUpdater((m) => { m.become(new Line({ start: piv, end: joints(p, tracker.getValue())[0], color: '#dddddd', strokeWidth: 4 })); });
  rod2.addUpdater((m) => { const q = joints(p, tracker.getValue()); m.become(new Line({ start: q[0], end: q[1], color: '#dddddd', strokeWidth: 4 })); });
  bob1.addUpdater((m) => { m.moveTo(joints(p, tracker.getValue())[0]); });
  bob2.addUpdater((m) => { m.moveTo(joints(p, tracker.getValue())[1]); });
  trail.addUpdater((m) => {
    const t = tracker.getValue(), t0 = Math.max(0, t - 1.5);
    m.become(new ParametricFunction({ func: (s) => joints(p, s)[1], tRange: [t0, Math.max(t, t0 + 0.01)], numSamples: 90, color: colors[p], strokeWidth: 2 }));
  });
  const title = new Text({ text: p === 0 ? 'θ₁(0) = 2.000 rad' : 'θ₁(0) = 2.001 rad', fontSize: 26, color: colors[p] }).moveTo([cxs[p], 3.5, 0]);
  const pivDot = new Dot({ point: piv, radius: 0.06, color: '#aaaaaa' });
  parts.push({ show: [title, pivDot, trail, rod1, rod2, bob1, bob2], movers: [trail, rod1, rod2, bob1, bob2] });
});
const dLabel = new Text({ text: '|Δθ₁| =', fontSize: 26, color: '#ffffff' }).moveTo([-0.9, -3.3, 0]);
const dNum = new DecimalNumber({ value: 0.001, numDecimalPlaces: 3, fontSize: 30, color: '#ffff00' }).moveTo([0.6, -3.3, 0]);
dNum.addUpdater((m) => { const t = tracker.getValue(); m.setValue(Math.abs(at(runs[0][0], t) - at(runs[1][0], t))); });
const unit = new Text({ text: 'rad', fontSize: 26, color: '#ffffff' }).moveTo([1.75, -3.3, 0]);

await scene.play(...parts.flatMap((q) => q.show.map((m) => new FadeIn(m, { duration: 0.8 }))),
  new FadeIn(dLabel, { duration: 0.8 }), new FadeIn(dNum, { duration: 0.8 }), new FadeIn(unit, { duration: 0.8 }));
await scene.play(tracker.animateTo(T, { duration: T, rateFunc: linear }));
for (const q of parts) for (const m of q.movers) m.clearUpdaters();
dNum.clearUpdaters();
scene.remove(dNum);
scene.add(new DecimalNumber({ value: Math.abs(at(runs[0][0], T) - at(runs[1][0], T)), numDecimalPlaces: 3, fontSize: 30, color: '#ffff00' }).moveTo([0.6, -3.3, 0]));
await scene.wait(2);
```

**Fig. 3** Two double pendulums ($\mechanical{l}_1=\mechanical{l}_2=\quantity{1}{m}$, $\mechanical{m}_1=\mechanical{m}_2=\quantity{1}{kg}$) released at rest from $\mechanical{\theta}_2=\quantity{2.0}{rad}$ and $\mechanical{\theta}_1=\quantity{2.000}{rad}$ (left) or $\quantity{2.001}{rad}$ (right), shown in real time for $\quantity{12}{s}$. The colored tail shows the last $\quantity{1.5}{s}$ of the path of the lower bob. The two pendulums move together at first; the readout $\lvert\Delta\mechanical{\theta}_1\rvert$ grows from $\quantity{0.001}{rad}$ to about $\quantity{0.1}{rad}$ near $t\approx\quantity{5}{s}$, and after about $\quantity{7}{s}$ the motions are completely different. This sensitive dependence on the initial values is deterministic chaos.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}_1,\mechanical{m}_2,\mechanical{m}$ | $\unit{kg}$ | Mass | The masses of the upper and lower bob. |
| $\mechanical{l}_1,\mechanical{l}_2,\mechanical{l}$ | $\unit{m}$ | Rod length | The lengths of the upper and lower rod. |
| $\mechanical{\theta}_1,\mechanical{\theta}_2$ | $\unit{rad}$ | Angle | The angles of the two rods from the downward vertical. |
| $\mechanical{\dot\theta}_1,\mechanical{\dot\theta}_2$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The time derivatives of the two angles. |
| $\mechanical{\ddot\theta}_1,\mechanical{\ddot\theta}_2$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | The second time derivatives of the two angles. |
| $\Delta\mechanical{\theta}_1$ | $\unit{rad}$ | Angle difference | The difference of $\mechanical{\theta}_1$ between two runs. |
| $\mechanical{x}_1,\mechanical{y}_1,\mechanical{x}_2,\mechanical{y}_2$ | $\unit{m}$ | Position | The Cartesian coordinates of the two bobs, with the pivot at the origin. |
| $\mechanical{\dot x}_1,\mechanical{\dot y}_1,\mechanical{\dot x}_2,\mechanical{\dot y}_2$ | $\unit{m\,s^{-1}}$ | Velocity | The Cartesian velocity components of the two bobs. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The free-fall acceleration near the Earth's surface. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The kinetic energy of the two bobs. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | The gravitational potential energy of the two bobs. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | The difference of kinetic and potential energy. |
| $q_i,\dot q_i$ | — | Generalized coordinate and velocity | A general coordinate in the Euler–Lagrange equation and its time derivative. |
| $A_1,A_2$ | $\unit{rad}$ | Mode amplitude | The amplitudes of the two angles in a normal mode. |
| $\lambda$ | $1$ | Frequency parameter | The dimensionless value $\signal{\omega}^2\mechanical{l}/\mechanical{g}$. |
| $\signal{\omega},\signal{\omega}_1,\signal{\omega}_2$ | $\unit{rad\,s^{-1}}$ | Angular frequency | The angular frequency of a normal mode. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

---
title: "Holonomic and Pfaffian constraints"
---

> [!TLDR]
> A holonomic constraint limits the configuration $\theta$, and a Pfaffian constraint $A(\theta)\,\dot\theta = 0$ limits the velocity. A Pfaffian constraint is holonomic only if it integrates to a position constraint. Otherwise it is nonholonomic, like the no-sideways-slip rule of a wheel.

A robot has a **configuration** $\theta = (\theta_1, \dots, \theta_n) \in \mathbb{R}^n$: $n$ numbers such as joint angles or the position and heading of a vehicle (see [[Configuration Space]]). A **constraint** removes some of the possible configurations or motions. This note uses $k$ for the count of constraints. There are two basic types:

- A constraint on **where** the robot can be: $g(\theta) = 0$.
- A constraint on **how** the robot can move at this instant: a condition on the velocity $\dot\theta$.

### Holonomic constraints

**Holonomic constraints** are position-based restrictions. They depend only on the **configuration**, and you can write them as $k$ equations

$$
g_i(\theta) = 0, \qquad i = 1, \dots, k.
$$

Each independent holonomic constraint removes one dimension from the configuration space: the robot can only move on a surface of dimension $n - k$.

> [!example]
> - A train must stay **on the track**.
> - A door must rotate **around its hinge**.

### Nonholonomic constraints

A **nonholonomic constraint** is a constraint that you cannot write in the form $g(\theta) = 0$. Usually it is a condition on the derivatives of $\theta$ that cannot be integrated:

- **First-order nonholonomic constraints** are constraints on velocities.
- **Second-order nonholonomic constraints** are constraints on accelerations.
- **Third-order nonholonomic constraints** are constraints on jerks.
- etc.

In robotics, the important case is the first-order Pfaffian constraint below.

### Pfaffian constraints

A **Pfaffian constraint** is a motion-based restriction that describes how something is allowed to move right now, based on its **current velocity and direction**, not just where it is.

> [!Example]
> A car:
> - ✅ Can drive forward and backward
> - ✅ Can turn
> - ❌ Cannot slide sideways like a shopping cart
>
> Even if the road is empty, the car’s wheels forbid sideways motion. This is a *Pfaffian constraint*.

> [!note]
> A **Pfaffian constraint** is only *linear in the velocities*, $A(\theta)\,\dot{\theta} = 0$. It is **holonomic** if it is integrable to a position constraint $g(\theta) = 0$ (Frobenius theorem), and **nonholonomic** if it is not integrable.
> Many Pfaffian constraints in robotics (for example the car) are nonholonomic: you **cannot** turn them into a simple “stay on this surface” rule.

Pfaffian constraints are generally described by the following form:
$$A(\theta)\,\dot{\theta} = 0$$
$$
\begin{bmatrix}
A_{11}(\theta) & \cdots & A_{1n}(\theta) \\
\vdots & \ddots & \vdots \\
A_{k1}(\theta) & \cdots & A_{kn}(\theta)
\end{bmatrix}
\begin{bmatrix}
\dot{\theta}_1 \\
\vdots \\
\dot{\theta}_n
\end{bmatrix}
= 0
$$
where
- $A(\theta) \in \mathbb{R}^{k \times n}$ is the **constraint matrix** with arbitrary entries $A_{ij}(\theta)$,
- $\dot{\theta} \in \mathbb{R}^n$ is the **generalized velocity vector**,
- and the constraints are **linear in velocities but nonlinear in configuration**, which is the defining feature of Pfaffian constraints.

In the holonomic special case, the rows are the Jacobian of position constraints $g(\theta) = 0$, that is $A_{ij}(\theta) = \dfrac{\partial g_i}{\partial \theta_j}(\theta)$. The reason is the chain rule: if $g_i(\theta(t)) = 0$ for all $t$, then $\frac{d}{dt} g_i = \sum_j \frac{\partial g_i}{\partial \theta_j}\,\dot\theta_j = 0$. If no such functions $g_i$ exist, the Pfaffian constraint is nonholonomic (non-integrable).

### Integrable and non-integrable: two examples

| | Wheel rolling on a line | [[Unicycle Model\|Unicycle]] in the plane |
| --- | --- | --- |
| Configuration | $\theta = (\mechanical{x}, \mechanical{\beta})$: position and wheel rotation angle | $\theta = (\mechanical{x}, \mechanical{y}, \mechanical{\phi})$: position and heading |
| Rule | The wheel rolls without slip | The wheel cannot slide sideways |
| Pfaffian constraint | $\dot{\mechanical{x}} - \mechanical{r}\,\dot{\mechanical{\beta}} = 0$ | $\dot{\mechanical{x}}\sin\mechanical{\phi} - \dot{\mechanical{y}}\cos\mechanical{\phi} = 0$ |
| Constraint matrix | $A = \begin{bmatrix} 1 & -\mechanical{r} \end{bmatrix}$ | $A(\theta) = \begin{bmatrix} \sin\mechanical{\phi} & -\cos\mechanical{\phi} & 0 \end{bmatrix}$ |
| Integrable? | Yes: $\mechanical{x} - \mechanical{r}\,\mechanical{\beta} = c$ | No |
| Reachable set | Only the line $\mechanical{x} = c + \mechanical{r}\,\mechanical{\beta}$ in the $(\mechanical{x}, \mechanical{\beta})$ plane | All of $(\mechanical{x}, \mechanical{y}, \mechanical{\phi})$ |
| Type | Holonomic | Nonholonomic |

For the rolling wheel, the integral $\mechanical{x} - \mechanical{r}\,\mechanical{\beta} = c$ is a position constraint: when you know the wheel angle, you know the position. The wheel has only 1 DoF.

For the unicycle, at each instant only two velocity directions are allowed: drive along the heading and turn on the spot. But a sequence of these two motions moves the unicycle sideways (this is how you parallel park a car). Thus the unicycle can reach every configuration $(\mechanical{x}, \mechanical{y}, \mechanical{\phi})$. A function $g(\mechanical{x}, \mechanical{y}, \mechanical{\phi}) = 0$ would limit the robot to a 2-D surface, so no such function exists, and the constraint is nonholonomic. The constraint removes one velocity direction, but no configuration.

## See also

- [[Unicycle Model]]
- [Wikipedia: Pfaffian constraint](https://en.wikipedia.org/wiki/Pfaffian_constraint)

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\theta$ | — | Configuration | Vector of generalized coordinates. Each entry has its own unit (m or rad). |
| $\dot\theta$ | — | Generalized velocity | Time derivative of the configuration. Each entry has its own unit (m/s or rad/s). |
| $\mechanical{x}, \mechanical{y}$ | $\mathrm{m}$ | Position | Position of the wheel or of the robot reference point. |
| $\mechanical{\phi}$ | $\mathrm{rad}$ | Heading angle | Direction in which the unicycle points. |
| $\mechanical{\beta}$ | $\mathrm{rad}$ | Wheel rotation angle | Rotation angle of the rolling wheel. |
| $\mechanical{r}$ | $\mathrm{m}$ | Wheel radius | Radius of the rolling wheel. |

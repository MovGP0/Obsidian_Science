---
title: "D’Alembert’s principle"
---

> [!TLDR]
> D’Alembert’s principle states that the applied forces minus the inertial terms $\mechanical{m}_i\mechanical{\vec a}_i$ do zero virtual work for every displacement that the constraints allow. Ideal constraint forces do no virtual work, so they drop out, and the principle leads directly to the Euler–Lagrange equations.

**D'Alembert's principle** (after *Jean-Baptiste le Rond d’Alembert*) states that a body is in dynamic equilibrium when you add a "fictitious" inertial force ($\mechanical{\vec F}_{I}=-\mechanical{m}\mechanical{\vec a}$) to the applied forces. For a system of particles with virtual displacements $\delta\mechanical{\vec r}_i$ that agree with the constraints:

$$
\sum_i \left(\mechanical{\vec F}_i^{(a)} - \mechanical{m}_i \mechanical{\vec a}_i\right)\cdot\delta\mechanical{\vec r}_i = 0
\tag{1}
$$

Only the applied forces $\mechanical{\vec F}_i^{(a)}$ occur, because ideal constraint forces do no virtual work.

The principle, which is a restatement of Newton's second law, converts a dynamics problem into a statics problem by introducing an inertial force ($\mechanical{F}_{I}=-\mechanical{m}\mechanical{a}$) that opposes the body's acceleration ($\mechanical{F} = \mechanical{m}\mechanical{a}$). This makes it easier to solve problems, especially those with constraints, by using methods from statics.

## Why the constraint forces drop out

The defining feature of d’Alembert’s principle is not the inertial force alone. It is the removal of the **constraint forces**: string tensions, normal forces of surfaces, and forces in rigid rods. These forces are usually unknown, and in Newton's method you must calculate them before you can find the motion.

Split the total force on particle $i$ into the applied force and the constraint force $\mechanical{\vec F}_i^{(c)}$. Newton's second law is

$$
\mechanical{m}_i\mechanical{\vec a}_i = \mechanical{\vec F}_i^{(a)} + \mechanical{\vec F}_i^{(c)} .
$$

A **virtual displacement** $\delta\mechanical{\vec r}_i$ is an imagined, infinitesimal displacement at a fixed time that the constraints allow (see [[09.04 Virtual Displacements]]). Take the scalar product with $\delta\mechanical{\vec r}_i$ and sum over all particles:

$$
\sum_i \left(\mechanical{\vec F}_i^{(a)} - \mechanical{m}_i\mechanical{\vec a}_i\right)\cdot\delta\mechanical{\vec r}_i
= -\sum_i \mechanical{\vec F}_i^{(c)}\cdot\delta\mechanical{\vec r}_i .
$$

A constraint is **ideal** if its forces do no work in any allowed virtual displacement:

$$
\sum_i \mechanical{\vec F}_i^{(c)}\cdot\delta\mechanical{\vec r}_i = 0 .
$$

For example, the normal force of a smooth surface is perpendicular to every displacement along the surface. With this assumption, the right-hand side is zero, and Eq. (1) follows. The constraint forces are gone. Friction is not an ideal constraint force; if it is present, treat it as an applied force.

> [!note]
> Each single term $\mechanical{\vec F}_i^{(a)} - \mechanical{m}_i\mechanical{\vec a}_i$ is in general **not** zero. It equals $-\mechanical{\vec F}_i^{(c)}$. Only the sum of the virtual works is zero, and only for displacements that the constraints allow.

## Example: the Atwood machine without the tension

Two masses $\mechanical{m}_1$ and $\mechanical{m}_2$ hang on a string over a massless pulley (see [[Atwood machine]]). Let $\mechanical{x}_1$ and $\mechanical{x}_2$ be their heights, measured upward. The string length is constant, so $\mechanical{x}_1+\mechanical{x}_2$ is constant. Thus the allowed virtual displacements and the accelerations satisfy

$$
\delta\mechanical{x}_2 = -\delta\mechanical{x}_1,
\qquad
\mechanical{\ddot x}_2 = -\mechanical{\ddot x}_1 .
$$

The applied forces are the weights $-\mechanical{m}_1\mechanical{g}$ and $-\mechanical{m}_2\mechanical{g}$ (downward). Eq. (1) gives

$$
\left(-\mechanical{m}_1\mechanical{g} - \mechanical{m}_1\mechanical{\ddot x}_1\right)\delta\mechanical{x}_1
+ \left(-\mechanical{m}_2\mechanical{g} - \mechanical{m}_2\mechanical{\ddot x}_2\right)\delta\mechanical{x}_2 = 0 .
$$

Substitute the constraint:

$$
\left[-\mechanical{m}_1\mechanical{g} - \mechanical{m}_1\mechanical{\ddot x}_1 + \mechanical{m}_2\mechanical{g} - \mechanical{m}_2\mechanical{\ddot x}_1\right]\delta\mechanical{x}_1 = 0 .
$$

The displacement $\delta\mechanical{x}_1$ is arbitrary, so the bracket is zero:

$$
\mechanical{\ddot x}_1 = \frac{(\mechanical{m}_2-\mechanical{m}_1)\,\mechanical{g}}{\mechanical{m}_1+\mechanical{m}_2} .
$$

The tension $\mechanical{F}_T$ never appears. It pulls both masses upward, so its virtual work is $\mechanical{F}_T\,\delta\mechanical{x}_1+\mechanical{F}_T\,\delta\mechanical{x}_2=0$. This is the same result as in the Lagrangian derivation in [[Atwood machine]].

## From d’Alembert’s principle to the Euler–Lagrange equations

The virtual displacements $\delta\mechanical{\vec r}_i$ in Eq. (1) are not independent, because the constraints connect them. The next step removes this problem with generalized coordinates.

**Step 1: generalized coordinates.** Describe the system with $f$ independent coordinates $q_1,\dots,q_f$, so that $\mechanical{\vec r}_i=\mechanical{\vec r}_i(q_1,\dots,q_f,t)$. Every allowed virtual displacement has the form

$$
\delta\mechanical{\vec r}_i = \sum_{k=1}^{f}\frac{\partial\mechanical{\vec r}_i}{\partial q_k}\,\delta q_k ,
$$

and now the $\delta q_k$ are independent.

**Step 2: applied forces.** The virtual work of the applied forces becomes

$$
\sum_i \mechanical{\vec F}_i^{(a)}\cdot\delta\mechanical{\vec r}_i = \sum_k Q_k\,\delta q_k,
\qquad
Q_k = \sum_i \mechanical{\vec F}_i^{(a)}\cdot\frac{\partial\mechanical{\vec r}_i}{\partial q_k},
$$

where $Q_k$ is the **generalized force**.

**Step 3: inertial terms.** Use the two identities $\partial\mechanical{\dot{\vec r}}_i/\partial\dot q_k=\partial\mechanical{\vec r}_i/\partial q_k$ and $\frac{d}{dt}\left(\partial\mechanical{\vec r}_i/\partial q_k\right)=\partial\mechanical{\dot{\vec r}}_i/\partial q_k$. With the kinetic energy $\energy{T}=\sum_i\tfrac12\mechanical{m}_i\mechanical{\dot{\vec r}}_i^{\,2}$, the inertial terms become

$$
\sum_i \mechanical{m}_i\mechanical{\vec a}_i\cdot\frac{\partial\mechanical{\vec r}_i}{\partial q_k}
= \frac{d}{dt}\left(\frac{\partial\energy{T}}{\partial\dot q_k}\right) - \frac{\partial\energy{T}}{\partial q_k}.
$$

**Step 4: independent coordinates.** Eq. (1) now reads

$$
\sum_k\left[Q_k - \frac{d}{dt}\left(\frac{\partial\energy{T}}{\partial\dot q_k}\right) + \frac{\partial\energy{T}}{\partial q_k}\right]\delta q_k = 0 .
$$

The $\delta q_k$ are independent, so each bracket is zero:

$$
\frac{d}{dt}\left(\frac{\partial\energy{T}}{\partial\dot q_k}\right) - \frac{\partial\energy{T}}{\partial q_k} = Q_k .
$$

**Step 5: conservative forces.** If the applied forces come from a potential $\energy{V}(q,t)$, then $Q_k=-\partial\energy{V}/\partial q_k$. Because $\energy{V}$ does not depend on $\dot q_k$, the Lagrangian $\energy{L}=\energy{T}-\energy{V}$ gives the [[Euler-Lagrange equation]]

$$
\frac{d}{dt}\left(\frac{\partial\energy{L}}{\partial\dot q_k}\right) - \frac{\partial\energy{L}}{\partial q_k} = 0 .
$$

Thus the Lagrangian method inherits the main advantage of d’Alembert’s principle: the constraint forces never occur. For the full derivation, see [[09.06 d’Alembert’s Equation in Symbolic Form]] and [[10.03 Derivation of Lagrange's Equations]].

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec F}_I,\mechanical{F}_I$ | $\unit{N}$ | Inertial force | The fictitious force $-\mechanical{m}\mechanical{\vec a}$ in d’Alembert’s form of the equation of motion. |
| $\mechanical{\vec F}_i^{(a)}$ | $\unit{N}$ | Applied force | The given force on particle $i$, for example its weight. |
| $\mechanical{\vec F}_i^{(c)}$ | $\unit{N}$ | Constraint force | The force on particle $i$ that keeps it on the allowed path or surface. |
| $\mechanical{F}$ | $\unit{N}$ | Force | The net force in Newton's second law. |
| $\mechanical{F}_T$ | $\unit{N}$ | Tension | The force of the string on each mass of the Atwood machine. |
| $\mechanical{m},\mechanical{m}_i,\mechanical{m}_1,\mechanical{m}_2$ | $\unit{kg}$ | Mass | The mass of a body or particle. |
| $\mechanical{\vec a},\mechanical{\vec a}_i,\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Acceleration | The acceleration of a body or particle. |
| $\mechanical{\vec r}_i$ | $\unit{m}$ | Position | The position vector of particle $i$. |
| $\mechanical{\dot{\vec r}}_i$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of particle $i$. |
| $\delta\mechanical{\vec r}_i,\delta\mechanical{x}_1,\delta\mechanical{x}_2$ | $\unit{m}$ | Virtual displacement | An imagined infinitesimal displacement that the constraints allow. |
| $\mechanical{x}_1,\mechanical{x}_2$ | $\unit{m}$ | Height | The heights of the two Atwood masses, measured upward. |
| $\mechanical{\ddot x}_1,\mechanical{\ddot x}_2$ | $\unit{m\,s^{-2}}$ | Acceleration | The vertical accelerations of the two Atwood masses. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The free-fall acceleration near the Earth's surface. |
| $q_k,\dot q_k,\delta q_k$ | — | Generalized coordinate | An independent coordinate, its time derivative, and its virtual change; the unit depends on the coordinate. |
| $Q_k$ | — | Generalized force | The force conjugate to $q_k$; its unit is $\unit{J}$ divided by the unit of $q_k$. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The kinetic energy of the system. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | The potential energy of the applied forces. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | The difference of kinetic and potential energy. |
| $t$ | $\unit{s}$ | Time | The independent variable of the motion. |

---
title: "Hamiltonian formulation of angular momentum"
---

> [!TLDR]
> In the Hamiltonian description of a rigid body, linear momentum, spin, and total angular momentum are linked by Poisson brackets. A potential that depends on position and orientation transfers angular momentum between the orbital part $\mechanical{\mathbf R}\times\mechanical{\mathbf P}$ and the spin $\mechanical{\mathbf S}$, while the total $\mechanical{\mathbf J}$ stays constant if the potential has rotation symmetry.

The Hamiltonian method describes the same physics as the Lagrangian method, but it focuses more directly on energies and momenta. This note applies it to a rigid body that can move and turn. The main question is: how can a push or a potential change linear momentum and angular momentum together, and when is angular momentum "converted" from one form to another?

## Canonical variables

A rigid body has two kinds of motion: the motion of its center of mass and the rotation about the center of mass. In this picture we work with two pairs of variables:

$$
(\mechanical{\mathbf{R}}, \mechanical{\mathbf{P}}), \quad (\mechanical{\boldsymbol{\theta}}, \mechanical{\mathbf{S}})
$$

Their meaning is:

- $\mechanical{\mathbf{R}}$ is the position of the center of mass and $\mechanical{\mathbf{P}}$ is the linear momentum
- $\mechanical{\boldsymbol{\theta}}$ describes the orientation and $\mechanical{\mathbf{S}}$ is the spin, the angular momentum about the center of mass

The total angular momentum about the origin has an orbital part and a spin part:

$$
\mechanical{\mathbf J} = \mechanical{\mathbf R}\times\mechanical{\mathbf P} + \mechanical{\mathbf S}.
$$

> [!note]
> Only $(\mechanical{\mathbf{R}}, \mechanical{\mathbf{P}})$ is a canonical pair. The components of $\mechanical{\mathbf{S}}$ are not canonical momenta, because $\{\mechanical{S}_i, \mechanical{S}_j\} = \epsilon_{ijk} \mechanical{S}_k \neq 0$. Canonical pairs for the orientation are the Euler angles $(\mechanical{\phi}, \mechanical{\theta}, \mechanical{\psi})$ with their conjugate momenta $(\mechanical{p}_\phi, \mechanical{p}_\theta, \mechanical{p}_\psi)$. The components of $\mechanical{\mathbf{S}}$ are non-canonical (Lie–Poisson) variables. The symbol $\mechanical{\boldsymbol\theta}$ is only a short name for "the orientation"; it is not a vector of canonical coordinates.

So the Hamiltonian picture places linear motion and rotational motion next to each other from the start.

The total energy is described by the Hamiltonian

$$
\energy{H} = \frac{1}{2\mechanical{M}}\mechanical{\mathbf{P}}^2 + \tfrac12 \mechanical{\mathbf{S}}^T \mechanical{\mathbf{I}}^{-1} \mechanical{\mathbf{S}} + \energy{V}(\mechanical{\mathbf{R}}, \mechanical{\boldsymbol{\theta}})
$$

This formula contains:

- the translational kinetic energy of the center of mass
- the rotational kinetic energy about the center of mass
- the potential energy, which can depend on both position and orientation

## Poisson brackets

Poisson brackets tell us how different physical quantities are connected in the Hamiltonian formalism. They also give the time evolution: for any quantity $f$, $\dot f=\{f,\energy{H}\}$. The bracket $\{f, g\}$ tells how $g$ changes under the transformation that $f$ generates.

The basic relations are

$$
\{\mechanical{P}_i, \mechanical{P}_j\} = 0
$$

Different components of linear momentum do not generate each other: translations along different axes commute.

$$
\{\mechanical{S}_i, \mechanical{S}_j\} = \epsilon_{ijk} \mechanical{S}_k
$$

The components of the spin are connected, because rotations about different axes do not commute. (This sign holds for the components in the fixed space frame.)

$$
\{\mechanical{J}_i, \mechanical{P}_j\} = \epsilon_{ijk} \mechanical{P}_k
$$

This is the important mixed relation. It says that angular momentum acts on linear momentum by rotating it. For the orbital part it follows directly from $\{\mechanical{R}_l,\mechanical{P}_j\}=\delta_{lj}$:

$$
\{(\mechanical{\mathbf R}\times\mechanical{\mathbf P})_i, \mechanical{P}_j\}
= \epsilon_{ilm}\{\mechanical{R}_l\mechanical{P}_m, \mechanical{P}_j\}
= \epsilon_{ilm}\,\delta_{lj}\,\mechanical{P}_m
= \epsilon_{ijm}\mechanical{P}_m .
$$

> [!note]
> The spin itself does not rotate $\mechanical{\mathbf P}$: $\{\mechanical{S}_i, \mechanical{P}_j\} = 0$. The mixed relation holds for the orbital angular momentum $\mechanical{\mathbf R}\times\mechanical{\mathbf P}$ and for the total angular momentum $\mechanical{\mathbf{J}}$, which rotates the whole body (position and orientation) together.

## Critical observation

Because

$$
\{\mechanical{J}_i, \mechanical{P}_j\} \neq 0
$$

linear momentum and angular momentum are not completely separate. A rotation changes the direction of momentum, so the two concepts are linked mathematically.

> [!note]
> Angular momentum is the generator of rotations, and those rotations act on linear momentum.

## How change happens over time

In the Hamiltonian picture, time evolution is given by

$$
\mechanical{\dot{P}}_i = \{\mechanical{P}_i, \energy{H}\}
$$

and

$$
\mechanical{\dot{S}}_i = \{\mechanical{S}_i, \energy{H}\}
$$

This means:

- the Hamiltonian tells us how linear momentum changes: $\mechanical{\dot{\mathbf P}}=-\partial\energy{V}/\partial\mechanical{\mathbf R}=\mechanical{\mathbf F}$, the net force
- the Hamiltonian also tells us how the spin changes: $\mechanical{\dot{\mathbf S}}=\mechanical{\boldsymbol\tau}$, the torque about the center of mass that comes from the orientation dependence of $\energy{V}$

If the potential $\energy{V}$ breaks a symmetry, then coupling appears. Typical examples are:

- a non-uniform potential, which creates a force
- a non-central force, which creates a torque

Then a change in $\mechanical{\mathbf{P}}$ can lead to a change in $\mechanical{\mathbf{S}}$, and a change in $\mechanical{\mathbf{S}}$ can influence the motion described by $\mechanical{\mathbf{P}}$.

In ordinary words: if the environment pushes the body in an uneven or off-center way, straight-line motion and rotational motion affect each other.

**When is the total conserved?** Suppose $\energy{V}$ does not change when the position and the orientation are rotated together about the origin, as for a body near a point mass. Then $\{\mechanical{J}_i,\energy{H}\}=0$, and $\mechanical{\mathbf J}$ is constant. The spin $\mechanical{\mathbf S}$ and the orbital part $\mechanical{\mathbf R}\times\mechanical{\mathbf P}$ can still change, but only in opposite directions:

$$
\frac{d}{dt}\left(\mechanical{\mathbf R}\times\mechanical{\mathbf P}\right) = -\frac{d\mechanical{\mathbf S}}{dt}.
$$

This exchange is what "conversion" between linear and angular momentum means.

## Example: a dumbbell in a gravity gradient

A dumbbell has two masses $\mechanical{m}$ at the ends of a light rod of length $\mechanical{\ell}$. Its center of mass is at distance $\mechanical{R}$ from a planet of mass $\mechanical{M}_E$, with $\mechanical{\ell}\ll\mechanical{R}$. Let $\mechanical{\alpha}$ be the angle between the rod and the line to the planet, in the orbital plane.

The near end of the rod feels a slightly stronger pull than the far end. Expand the potential of the two masses to second order in $\mechanical{\ell}/\mechanical{R}$:

$$
\energy{V}(\mechanical{R},\mechanical{\alpha}) \approx -\frac{2\mechanical{G}\mechanical{M}_E\mechanical{m}}{\mechanical{R}}
- \frac{\mechanical{G}\mechanical{M}_E\mechanical{m}\mechanical{\ell}^2}{4\mechanical{R}^3}\left(3\cos^2\mechanical{\alpha}-1\right).
$$

The first term is the potential of a point mass $2\mechanical{m}$. The second term depends on the orientation. For planar rotation, the spin changes by the torque

$$
\mechanical{\dot S}_z = -\frac{\partial\energy{V}}{\partial\mechanical{\alpha}}
= -\frac{3\mechanical{G}\mechanical{M}_E\mechanical{m}\mechanical{\ell}^2}{4\mechanical{R}^3}\sin 2\mechanical{\alpha}
= -\frac{3\mechanical{G}\mechanical{M}_E}{2\mechanical{R}^3}\,\mechanical{I}\sin 2\mechanical{\alpha},
$$

where $\mechanical{I}=\mechanical{m}\mechanical{\ell}^2/2$ is the moment of inertia of the dumbbell about its center.

**Interpretation.**

- The torque is zero for $\mechanical{\alpha}=0$ (rod points at the planet) and for $\mechanical{\alpha}=90^\circ$. The position $\mechanical{\alpha}=0$ is stable: a small tilt gives a torque back toward it. Satellites use this effect to keep one face toward the Earth.
- The same orientation term also makes the force on the center of mass slightly non-central. This force changes the orbital angular momentum $\mechanical{\mathbf R}\times\mechanical{\mathbf P}$ by exactly the opposite amount, so $\mechanical{\mathbf J}$ stays constant.
- The same mechanism, with tidal bulges in place of the dumbbell, slows the Earth's spin and transfers angular momentum to the Moon's orbit.

## Example: an off-center impulse

The exchange is easiest to see for a short push. A free rod of mass $\mechanical{M}$ and length $\mechanical{\ell}$ rests in space. A short impulse $\mechanical{\boldsymbol\Delta p}$ hits it perpendicular to the rod at the point $\mechanical{\mathbf r}$, measured from the center of mass. The impulse changes the linear momentum and the spin at the same time:

$$
\mechanical{\mathbf P} = \mechanical{\boldsymbol\Delta p},
\qquad
\mechanical{\mathbf S} = \mechanical{\mathbf r}\times\mechanical{\boldsymbol\Delta p}.
$$

The center of mass moves in a straight line with $\mechanical{\mathbf v}=\mechanical{\boldsymbol\Delta p}/\mechanical{M}$, independently of where the impulse acts. The rod also turns with $\mechanical{\omega}=\lvert\mechanical{\mathbf r}\times\mechanical{\boldsymbol\Delta p}\rvert/\mechanical{I}$, where $\mechanical{I}=\mechanical{M}\mechanical{\ell}^2/12$. A push through the center of mass ($\mechanical{\mathbf r}=0$) gives no spin.

```manim
const { Line, Arrow, Dot, DashedLine, Text, ValueTracker, FadeIn, FadeOut, GrowArrow, Create, linear } = manim;

// Free rod: M = 1, length 2.4, I = M l^2 / 12 = 0.48. Impulse 1.2 in +x at r = 0.8 above the center.
const Lr = 2.4, M = 1, I = M * Lr * Lr / 12, J = 1.2, d = 0.8;
const v = J / M, w = -d * J / I;          // r x J points into the page: clockwise spin
const x0 = -4.5, y0 = -0.4, T = 7, slow = 0.6;
const cm = (t) => [x0 + slow * v * t, y0, 0];
const rod = (t) => {
  const c = cm(t), a = Math.PI / 2 + slow * w * t;
  const dx = 0.5 * Lr * Math.cos(a), dy = 0.5 * Lr * Math.sin(a);
  return new Line({ start: [c[0] - dx, c[1] - dy, 0], end: [c[0] + dx, c[1] + dy, 0], color: '#58c4dd', strokeWidth: 8 });
};
const tracker = new ValueTracker(0);
const body = rod(0);
const cmDot = new Dot({ point: cm(0), radius: 0.09, color: '#ffffff' });
const hit = new Dot({ point: [x0, y0 + d, 0], radius: 0.07, color: '#ffff00' });
const path = new DashedLine({ start: cm(0), end: cm(T), color: '#888888', strokeWidth: 2 });
const title = new Text({ text: 'one off-center impulse → linear momentum and spin', fontSize: 26, color: '#ffffff' }).moveTo([0, 3.4, 0]);
await scene.play(new Create(body), new FadeIn(cmDot), new FadeIn(title));

const imp = new Arrow({ start: [x0 - 2.0, y0 + d, 0], end: [x0 - 0.05, y0 + d, 0], color: '#ffff00' });
const impLab = new Text({ text: 'impulse Δp', fontSize: 24, color: '#ffff00' }).moveTo([x0 - 1.1, y0 + d + 0.45, 0]);
const rLab = new Text({ text: 'r', fontSize: 24, color: '#ffff00' }).moveTo([x0 + 0.3, y0 + d / 2, 0]);
await scene.play(new GrowArrow(imp), new FadeIn(impLab));
await scene.play(new FadeIn(hit), new FadeIn(rLab));
await scene.play(new FadeOut(imp), new FadeOut(impLab), new FadeOut(rLab), new FadeOut(hit));

const pArrow = new Arrow({ start: cm(0), end: [cm(0)[0] + 1.6, y0, 0], color: '#fc6255' });
const pLab = new Text({ text: 'P = Δp', fontSize: 24, color: '#fc6255' });
const sLab = new Text({ text: 'S = r × Δp  (into the page, clockwise)', fontSize: 24, color: '#83c167' }).moveTo([0, -3.0, 0]);
const vLab = new Text({ text: 'center of mass: straight line, constant speed', fontSize: 22, color: '#bbbbbb' }).moveTo([0, -3.6, 0]);
pLab.moveTo([cm(0)[0] + 0.8, y0 - 0.45, 0]);
await scene.play(new GrowArrow(pArrow), new FadeIn(pLab), new FadeIn(sLab), new Create(path));

body.addUpdater((m) => { m.become(rod(tracker.getValue())); });
cmDot.addUpdater((m) => { m.moveTo(cm(tracker.getValue())); });
pArrow.addUpdater((m) => { const c = cm(tracker.getValue()); m.moveTo([c[0] + 0.8, c[1], 0]); });
pLab.addUpdater((m) => { const c = cm(tracker.getValue()); m.moveTo([c[0] + 0.8, c[1] - 0.45, 0]); });
await scene.play(new FadeIn(vLab, { duration: 0.5 }));
await scene.play(tracker.animateTo(T, { duration: T, rateFunc: linear }));
for (const m of [body, cmDot, pArrow, pLab]) m.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** A short impulse $\mechanical{\boldsymbol\Delta p}$ (yellow) hits a free rod above its center of mass. After the impulse, the center of mass (white dot) moves on a straight line with the momentum $\mechanical{\mathbf P}=\mechanical{\boldsymbol\Delta p}$ (red arrow), and the rod spins clockwise at a constant rate with the spin $\mechanical{\mathbf S}=\mechanical{\mathbf r}\times\mechanical{\boldsymbol\Delta p}$. One impulse creates both quantities, and no further force or torque acts, so both stay constant.

## Bigger picture

The quantities $(\mechanical{\mathbf{P}}, \mechanical{\mathbf{J}})$ belong to one common mathematical structure, called the Euclidean Lie algebra $\mathfrak{se}(3)$.

At a simple level, this just means:

- translations and rotations belong to one unified description of motion in space
- the Hamiltonian can mix them when forces and potentials allow it

So in the Hamiltonian formulation, "conversion" between linear and angular momentum is not mysterious. It is the natural result of how translations and rotations are connected in the equations. See also [[Lagrangian formulation of Angular Momentum]], [[12.06 Poisson Brackets]], and [[Conservation of Angular Momentum]].

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\mathbf R},\mechanical{R}_l,\mechanical{R}$ | $\unit{m}$ | Center-of-mass position | The position of the center of mass, its components, and its distance from the planet. |
| $\mechanical{\mathbf P},\mechanical{P}_i$ | $\unit{kg\,m\,s^{-1}}$ | Linear momentum | The momentum of the center of mass and its components. |
| $\mechanical{\boldsymbol\theta}$ | $\unit{rad}$ | Orientation | A short name for the angles that give the orientation of the body. |
| $\mechanical{\phi},\mechanical{\theta},\mechanical{\psi}$ | $\unit{rad}$ | Euler angles | The canonical orientation coordinates. |
| $\mechanical{p}_\phi,\mechanical{p}_\theta,\mechanical{p}_\psi$ | $\unit{kg\,m^2\,s^{-1}}$ | Conjugate momenta | The canonical momenta of the Euler angles. |
| $\mechanical{\mathbf S},\mechanical{S}_i,\mechanical{S}_z$ | $\unit{kg\,m^2\,s^{-1}}$ | Spin | The angular momentum about the center of mass and its components. |
| $\mechanical{\mathbf J},\mechanical{J}_i$ | $\unit{kg\,m^2\,s^{-1}}$ | Total angular momentum | The sum of orbital angular momentum and spin about the origin. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | The total energy as a function of the variables. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | The potential energy, which depends on position and orientation. |
| $\mechanical{M}$ | $\unit{kg}$ | Mass | The total mass of the body or rod. |
| $\mechanical{\mathbf I},\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | The inertia tensor about the center of mass, or the moment of inertia about the rotation axis. |
| $\mechanical{\mathbf F}$ | $\unit{N}$ | Force | The net force on the center of mass. |
| $\mechanical{\boldsymbol\tau}$ | $\unit{N\,m}$ | Torque | The torque about the center of mass. |
| $\mechanical{m}$ | $\unit{kg}$ | End mass | The mass at each end of the dumbbell. |
| $\mechanical{\ell}$ | $\unit{m}$ | Length | The length of the dumbbell or rod. |
| $\mechanical{M}_E$ | $\unit{kg}$ | Planet mass | The mass of the attracting planet. |
| $\mechanical{G}$ | $\unit{N\,m^2\,kg^{-2}}$ | Gravitational constant | The constant in Newton's law of gravitation. |
| $\mechanical{\alpha}$ | $\unit{rad}$ | Tilt angle | The angle between the dumbbell and the line to the planet. |
| $\mechanical{\boldsymbol\Delta p}$ | $\unit{N\,s}$ | Impulse | The short push on the rod. |
| $\mechanical{\mathbf r}$ | $\unit{m}$ | Lever arm | The position of the impact point relative to the center of mass. |
| $\mechanical{\mathbf v}$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of the center of mass after the impulse. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The spin rate of the rod after the impulse. |

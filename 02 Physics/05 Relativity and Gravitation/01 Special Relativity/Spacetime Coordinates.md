---
title: "Spacetime coordinates"
---

> [!TLDR]
> An event has four coordinates $(\mechanical{c}t,\mechanical{x},\mechanical{y},\mechanical{z})$. The Minkowski metric combines them into the invariant interval $\mechanical{s}^2$, which replaces the separate distance and time of classical physics.

## Distance in space

The distance between two nearby points in space follows from the Pythagorean theorem:

$$
\mathrm d\mechanical{l}=\sqrt{\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2},
\qquad
\mathrm d\mechanical{l}^2=\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2 .
$$

All observers who are at rest relative to each other, but who use rotated axes, get the same $\mathrm d\mechanical{l}$. In special relativity, observers who move relative to each other do not agree on $\mathrm d\mechanical{l}$ or on the time difference $\mathrm dt$ separately.

## Distance in spacetime

Two events have a separation in space and in time. The quantity that all inertial observers agree on is the [[Spacetime Interval]]:

$$
\mathrm d\mechanical{s}^2=\mathrm d\mechanical{x}^2+\mathrm d\mechanical{y}^2+\mathrm d\mechanical{z}^2-\mechanical{c}^2\mathrm dt^2 .
$$

The factor $\mechanical{c}$ converts the time difference into a length, so that all four terms have the same unit. The minus sign is the important difference from the spatial distance.

The invariant is $\mathrm d\mechanical{s}^2$ itself; it can be negative, so its square root is not always real. For a timelike pair of events, $\mathrm d\mechanical{s}^2<0$, and the time that a clock which travels between the events measures is the proper time

$$
\mathrm d\tau=\frac{\sqrt{-\mathrm d\mechanical{s}^2}}{\mechanical{c}} .
$$

**Example.** A clock moves at $\mechanical{v}=0.6\,\mechanical{c}$ for $\mathrm dt=1\,\unit{s}$. Then $\mathrm d\mechanical{x}=0.6\,\mechanical{c}\cdot1\,\unit{s}$ and $\mathrm d\mechanical{s}^2=(0.36-1)\,\mechanical{c}^2(1\,\unit{s})^2$. The clock shows $\mathrm d\tau=\sqrt{0.64}\cdot1\,\unit{s}=0.8\,\unit{s}$.

## Metric notation

Write the coordinates as $\mechanical{x}^0=\mechanical{c}t$, $\mechanical{x}^1=\mechanical{x}$, $\mechanical{x}^2=\mechanical{y}$, $\mechanical{x}^3=\mechanical{z}$. Then the interval is

$$
\mathrm d\mechanical{s}^2=\eta_{\mu\nu}\,\mathrm d\mechanical{x}^\mu\,\mathrm d\mechanical{x}^\nu,
\qquad
\eta_{\mu\nu}=\mathrm{diag}(-1,1,1,1),
$$

with a sum over $\mu,\nu=0,\dots,3$. The Minkowski metric $\eta_{\mu\nu}$ does the job that the identity matrix does for spatial distances. Lorentz transformations are exactly the linear coordinate changes that keep $\eta_{\mu\nu}$ unchanged.

> [!note] Historical convention: imaginary time
> Older textbooks wrote the time term as $-\mechanical{c}^2\mathrm dt^2=(i\mechanical{c}\,\mathrm dt)^2$ and used $\mechanical{x}_4=i\mechanical{c}t$. Then the interval looks like a four-dimensional Pythagorean sum, $\mathrm d\mechanical{s}^2=\sum_{k=1}^4\mathrm d\mechanical{x}_k^2$. This convention hides the difference between time and space and does not extend to curved spacetime. Modern texts do not use it; they use real coordinates and the metric $\eta_{\mu\nu}$, as above.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{l}$ | $\unit{m}$ | Spatial distance | Distance between two points in space. |
| $\mechanical{x},\mechanical{y},\mechanical{z}$ | $\unit{m}$ | Spatial coordinates | Position of an event along the three axes. |
| $\mechanical{x}^\mu,\mechanical{x}_k$ | $\unit{m}$ | Spacetime coordinates | Four coordinates of an event, with time scaled by light speed. |
| $t$ | $\unit{s}$ | Coordinate time | Time of an event in an inertial frame. |
| $\tau$ | $\unit{s}$ | Proper time | Time that a clock which travels between two events measures. |
| $\mechanical{s}$ | $\unit{m}$ | Spacetime interval | Invariant separation of two events; $\mathrm d\mechanical{s}^2$ can be negative. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Velocity | Speed of the clock in the example. |
| $\eta_{\mu\nu}$ | $1$ | Minkowski metric | Metric of flat spacetime in coordinates $(\mechanical{c}t,\mechanical{x},\mechanical{y},\mechanical{z})$. |

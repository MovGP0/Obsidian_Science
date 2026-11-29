---
title: "Rigid-body rotation, torque, and equilibrium problems"
---

> [!TLDR]
> Compute moments of inertia and apply torque and angular momentum balances to rolling bodies and static systems.

These worked problems follow a lecture course. They are in five groups: moment of inertia, rolling and energy, torque and rotational dynamics, static equilibrium, and angular momentum. Each group links to the theory note for that topic.

## Moment of inertia

Theory: [[07.03 Center of Mass and Moment of Inertia]], [[07.09 Calculation of Moments of Inertia by Integration]], [[07.04 Parallel-Axis Theorem (Huygens–Steiner Theorem)]], and [[07.13 Moments of Inertia of Common Solids]].

### Derivation of moment of inertia

A point particle of mass $\mechanical{m}$ rotates about an axis at radius $\mechanical{r}$. With $\mechanical{v}=\mechanical{r}\mechanical{\omega}$,

$$
\energy{K}=\tfrac12\mechanical{m}\mechanical{v}^2=\tfrac12\mechanical{m}(\mechanical{r}\mechanical{\omega})^2=\tfrac12\mechanical{I}\mechanical{\omega}^2,
\qquad \mechanical{I}=\mechanical{m}\mechanical{r}^{\,2}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Point Particle about a Rotation Axis.png|**Fig. 150** Radius and tangent velocity for a point mass.]]

In the equal-mass and equal-outer-radius example, $\mechanical{I}_{\mathrm{disc}}<\mechanical{I}_{\mathrm{donut}}<\mechanical{I}_{\mathrm{wheel}}$. If more of the mass is farther from the axis, $\mechanical{I}$ increases.

![[Kyle Kabasares - Newtonian Mechanics - Mass Elements of Disk and Ring.png|**Fig. 151** Mass elements at different radii in a disk and a ring.]]

### Moment of inertia of four point masses

Two $\quantity{1}{kg}$ masses and two $\quantity{2}{kg}$ masses are at the corners of a rectangle centered at the origin. Its half-height is $\mechanical{a}=\quantity{1}{m}$ and its half-width is $\mechanical{b}=\quantity{2}{m}$. For point masses, $\mechanical{I}=\sum_i\mechanical{m}_i\mechanical{r}_i^2$, with $\mechanical{r}_i$ measured perpendicular to the chosen axis.

![[Kyle Kabasares - Newtonian Mechanics - Four Point Masses on a Rectangle.png|**Fig. 152** Four masses at horizontal distances b and vertical distances a from the origin.]]

1. For an axis perpendicular to the plane through the origin, all $\mechanical{r}_i=\sqrt{\mechanical{a}^2+\mechanical{b}^2}=\quantity{\sqrt5}{m}$. Then $\mechanical{I}=(5+5+10+10)\,\unit{kg\,m^2}=\quantity{30}{kg\,m^2}$.
2. For the $y$ axis, all $\mechanical{r}_i=\mechanical{b}$. Then $\mechanical{I}=(4+4+8+8)\,\unit{kg\,m^2}=\quantity{24}{kg\,m^2}$.

### Moment of inertia of extended objects

Divide the object into small adjacent mass elements $\Delta\mechanical{m}_i$. In the limit,

$$
\mechanical{I}=\lim_{\Delta\mechanical{m}_i\to0}\sum_i\mechanical{r}_i^2\,\Delta\mechanical{m}_i
=\int\mechanical{r}^2\,\mathrm{d}\mechanical{m}.
$$

As for the center of mass, use the linear density $\mechanical{\lambda}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{x}$, the surface density $\mechanical{\sigma}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{A}$, or the volume density $\mechanical{\rho}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{V}$ as applicable.

### Uniform rod rotating about one end

The $y$ axis is perpendicular to the rod and goes through one end. The rod extends from $\mechanical{x}=0$ to $\mechanical{x}=\mechanical{L}$ and has uniform $\mechanical{\lambda}=\mechanical{M}/\mechanical{L}$, so $\mathrm{d}\mechanical{m}=\mechanical{\lambda}\,\mathrm{d}\mechanical{x}$.

![[Kyle Kabasares - Newtonian Mechanics - Rod Rotating about One End.png|**Fig. 153** The rotation axis and a mass element at distance x.]]

$$
\mechanical{I}=\int_0^{\mechanical{L}}\mechanical{x}^2\mechanical{\lambda}\,\mathrm{d}\mechanical{x}
=\mechanical{\lambda}\left[\tfrac13\mechanical{x}^3\right]_0^{\mechanical{L}}=\tfrac13\mechanical{M}\mechanical{L}^2.
$$

### Uniform rod rotating about its midpoint

The axis has the same direction but now goes through the center of the rod.

![[Kyle Kabasares - Newtonian Mechanics - Rod Rotating about Its Midpoint.png|**Fig. 154** The centered rod extends from −L/2 to L/2.]]

$$
\mechanical{I}=\mechanical{\lambda}\int_{-\mechanical{L}/2}^{\mechanical{L}/2}\mechanical{x}^2\,\mathrm{d}\mechanical{x}
=\frac{\mechanical{\lambda}}{3}\left[\left(\frac{\mechanical{L}}{2}\right)^3-\left(-\frac{\mechanical{L}}{2}\right)^3\right]
=\tfrac1{12}\mechanical{M}\mechanical{L}^2.
$$

The moment of inertia is smaller about the midpoint. Thus a given torque gives the rod a larger angular acceleration. For a thin hoop and a solid cylinder about their central symmetry axes, $\mechanical{I}_{\mathrm{hoop}}=\mechanical{M}\mechanical{R}^2$ and $\mechanical{I}_{\mathrm{cylinder}}=\tfrac12\mechanical{M}\mechanical{R}^2$.

![[Kyle Kabasares - Newtonian Mechanics - Hoop and Solid Cylinder.png|**Fig. 155** Thin hoop and solid cylinder of radius R.]]

### Moment of inertia of a disk

Use $\mechanical{I}=\int\mechanical{r}^2\,\mathrm{d}\mechanical{m}$ and $\mechanical{\sigma}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{A}=\mechanical{M}/(\pi\mechanical{R}^2)$. A thin ring of radius $\mechanical{r}$ and width $\mathrm{d}\mechanical{r}$ has area $\mathrm{d}\mechanical{A}=2\pi\mechanical{r}\,\mathrm{d}\mechanical{r}$, so $\mathrm{d}\mechanical{m}=\mechanical{\sigma}(2\pi\mechanical{r}\,\mathrm{d}\mechanical{r})$.

![[Kyle Kabasares - Newtonian Mechanics - Annular Element of a Disk.png|**Fig. 156** The ring unwrapped into a strip of length 2πr and width dr.]]

All mass in the ring is at the same distance $\mechanical{r}$ from the axis. Thus

$$
\mechanical{I}=\int_0^{\mechanical{R}}\mechanical{r}^2\,\mechanical{\sigma}\,2\pi\mechanical{r}\,\mathrm{d}\mechanical{r}
=2\pi\mechanical{\sigma}\,\frac{\mechanical{R}^4}{4}
=\tfrac12(\mechanical{\sigma}\pi\mechanical{R}^2)\mechanical{R}^2
=\tfrac12\mechanical{M}\mechanical{R}^2.
$$

A solid cylinder is a stack of such disks, so it has the same result.

### Spherical moments of inertia

About an axis through the center, a solid sphere has $\mechanical{I}=\tfrac25\mechanical{M}\mechanical{R}^2$ and a thin spherical shell has $\mechanical{I}=\tfrac23\mechanical{M}\mechanical{R}^2$. At equal mass and radius, the shell has the larger moment of inertia.

![[Kyle Kabasares - Newtonian Mechanics - Solid Sphere and Spherical Shell.png|**Fig. 157** A solid sphere and a hollow spherical shell.]]

### Parallel-axis theorem

For an axis parallel to a known axis through the center of mass, at distance $\mechanical{d}$ from it,

$$
\mechanical{I}_{\mathrm{new}}=\mechanical{I}_{\mathrm{CM}}+\mechanical{M}\mechanical{d}^{\,2}.
$$

For a uniform rod, the shift from the midpoint to the end gives $\mechanical{I}_{\mathrm{end}}=\tfrac1{12}\mechanical{M}\mechanical{L}^2+\mechanical{M}(\mechanical{L}/2)^2=\tfrac13\mechanical{M}\mechanical{L}^2$. An axis at $\mechanical{x}=\mechanical{L}/4$ from the end is at $\mechanical{d}=\mechanical{L}/4$ from the center of mass. Thus $\mechanical{I}=\tfrac1{12}\mechanical{M}\mechanical{L}^2+\mechanical{M}(\mechanical{L}/4)^2=\tfrac7{48}\mechanical{M}\mechanical{L}^2$.

![[Kyle Kabasares - Newtonian Mechanics - Rod Axis One Quarter of Length from End.png|**Fig. 158** The rod's center of mass and the shifted parallel axis.]]

For a solid sphere that rotates about a tangent axis at distance $\mechanical{R}$ from its center, $\mechanical{I}_{\mathrm{new}}=\tfrac25\mechanical{M}\mechanical{R}^2+\mechanical{M}\mechanical{R}^2=\tfrac75\mechanical{M}\mechanical{R}^2$.

![[Kyle Kabasares - Newtonian Mechanics - Sphere Rotating about a Tangent Axis.png|**Fig. 159** The shifted axis is one radius from the center.]]

## Rolling and energy

Theory: [[07.11 Rolling Without Slipping]].

### Rolling motion

The rotational kinetic energy is $\energy{K}_{\mathrm{rot}}=\tfrac12\mechanical{I}\mechanical{\omega}^2$. An object that rolls also has the translational kinetic energy of its center of mass:

$$
\energy{K}_{\mathrm{tot}}=\energy{K}_{\mathrm{trans}}+\energy{K}_{\mathrm{rot}},
\qquad
\mechanical{v}_{\mathrm{CM}}=\mechanical{r}\mechanical{\omega}\quad\text{for rolling without slipping}.
$$

For a wheel that rolls to the right without slipping, the kinetic energy is the sum of the rotation about the center of mass and the translation of that center.

![[Kyle Kabasares - Newtonian Mechanics - Wheel Rotation and Translation.png|**Fig. 160** Tangential motion around the axle and rightward motion of the wheel's center.]]

The work–energy theorem applies to rotation: the rotational work is $\energy{W}=\Delta\energy{K}_{\mathrm{rot}}=\energy{K}_{\mathrm{rot},f}-\energy{K}_{\mathrm{rot},i}$. Conservation of energy can include rotational kinetic energy.

### Solid ball rolling down an incline

A solid ball of mass $\quantity{2}{kg}$ and radius $\quantity{0.5}{m}$ starts from rest and rolls down a vertical drop of $\mechanical{h}=\quantity{1}{m}$. Find the speed of its center at the bottom.

![[Kyle Kabasares - Newtonian Mechanics - Solid Ball Rolling down an Incline.png|**Fig. 161** Ball at the start of the incline and its vertical drop.]]

Take the final gravitational potential energy as zero. With $\mechanical{I}=\tfrac25\mechanical{m}\mechanical{r}^2$ and $\mechanical{\omega}_f=\mechanical{v}_f/\mechanical{r}$,

$$
\mechanical{m}\mechanical{g}\mechanical{h}=\tfrac12\mechanical{m}\mechanical{v}_f^2+\tfrac12\mechanical{I}\mechanical{\omega}_f^2
=\tfrac12\mechanical{m}\mechanical{v}_f^2+\tfrac15\mechanical{m}\mechanical{v}_f^2
=\tfrac7{10}\mechanical{m}\mechanical{v}_f^2.
$$

Hence $\mechanical{v}_f=\sqrt{\tfrac{10}{7}\mechanical{g}\mechanical{h}}\approx\quantity{3.7}{m\,s^{-1}}$. The mass and the radius cancel. The speed is less than the free-fall value $\sqrt{2\mechanical{g}\mechanical{h}}$, because part of the energy goes into rotation.

### Pivoted rod released from rest

A uniform rod of length $\mechanical{L}$ pivots at one end. It is released from the horizontal position. At the bottom of the swing, its center of mass is $\mechanical{L}/2$ lower.

![[Kyle Kabasares - Newtonian Mechanics - Pivoted Rod Falling from Horizontal.png|**Fig. 162** Initial and final orientations and the drop of the center of mass.]]

With $\mechanical{I}=\tfrac13\mechanical{m}\mechanical{L}^2$ about the pivot,

$$
\mechanical{m}\mechanical{g}\frac{\mechanical{L}}{2}=\tfrac12\mechanical{I}\mechanical{\omega}^2,\qquad
\mechanical{\omega}=\sqrt{\frac{3\mechanical{g}}{\mechanical{L}}},\qquad
\mechanical{v}_{\mathrm{end}}=\mechanical{L}\mechanical{\omega}=\sqrt{3\mechanical{g}\mechanical{L}}.
$$

### Atwood's machine revisited

A hanging mass $\mechanical{m}$ starts from rest and falls through $\mechanical{h}$. It unwinds a cord from a pulley of mass $\mechanical{M}$ and radius $\mechanical{R}$. Model the pulley as a solid disk, $\mechanical{I}=\tfrac12\mechanical{M}\mechanical{R}^2$.

![[Kyle Kabasares - Newtonian Mechanics - Falling Mass Turns Massive Pulley.png|**Fig. 163** The hanging mass before and after a drop of height h.]]

Conservation of energy with $\mechanical{\omega}_f=\mechanical{v}_f/\mechanical{R}$ gives

$$
\mechanical{m}\mechanical{g}\mechanical{h}=\tfrac12\mechanical{m}\mechanical{v}_f^2+\tfrac12\mechanical{I}\mechanical{\omega}_f^2
=\left(\tfrac12\mechanical{m}+\tfrac14\mechanical{M}\right)\mechanical{v}_f^2,
\qquad
\mechanical{v}_f=\sqrt{\frac{\mechanical{m}\mechanical{g}\mechanical{h}}{\tfrac12\mechanical{m}+\tfrac14\mechanical{M}}}.
$$

### Practice problem — massive pulley and rough table

Mass $\mechanical{m}_2$ hangs from a rope and starts from rest. It falls through $\Delta\mechanical{s}$ and pulls $\mechanical{m}_1$ along a rough table with kinetic friction coefficient $\mechanical{\mu}_{\mathrm{k}}$. The rope goes over a solid-disk pulley with $\mechanical{I}=\tfrac12\mechanical{m}_3\mechanical{R}^2$ and does not slip. Find the speed $\mechanical{v}$ of the blocks.

![[Kyle Kabasares - Newtonian Mechanics - Massive Pulley and Rough Table.png|**Fig. 164** Two blocks attached by a rope over a massive pulley.]]

Start with $\energy{W}_{\mathrm{nc}}=\Delta\energy{K}+\Delta\energy{U}$. Friction $\mechanical{F}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\mechanical{g}$ acts on $\mechanical{m}_1$ opposite to its motion, so $\energy{W}_{\mathrm{nc}}=\mechanical{F}_{\mathrm{k}}\Delta\mechanical{s}\cos180^\circ=-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\mechanical{g}\Delta\mechanical{s}$. Only $\mechanical{m}_2$ changes height: $\Delta\energy{U}=-\mechanical{m}_2\mechanical{g}\Delta\mechanical{s}$. Both blocks have speed $\mechanical{v}$, and the pulley has $\mechanical{\omega}=\mechanical{v}/\mechanical{R}$:

$$
\Delta\energy{K}=\tfrac12(\mechanical{m}_1+\mechanical{m}_2)\mechanical{v}^2+\tfrac12\left(\tfrac12\mechanical{m}_3\mechanical{R}^2\right)\frac{\mechanical{v}^2}{\mechanical{R}^2}
=\tfrac12\left(\mechanical{m}_1+\mechanical{m}_2+\tfrac12\mechanical{m}_3\right)\mechanical{v}^2.
$$

Thus

$$
\mechanical{v}=\sqrt{\frac{2(\mechanical{m}_2-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1)\mechanical{g}\Delta\mechanical{s}}{\mechanical{m}_1+\mechanical{m}_2+\tfrac12\mechanical{m}_3}}.
$$

The blocks move only if $\mechanical{m}_2>\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1$. For $\mechanical{\mu}_{\mathrm{k}}=0$ and $\mechanical{m}_3=0$, the result becomes the frictionless result with a massless pulley.

## Torque and rotational dynamics

Theory: [[07.05 Rotation About a Fixed Axis]] and [[07.07 Worked Examples of Rotational Motion]].

### Cross product

The vector product $\vec A\times\vec B$ is perpendicular to both input vectors. Its magnitude is $\lvert\vec A\times\vec B\rvert=AB\sin\theta$, the area of the parallelogram that the two vectors span.

![[Kyle Kabasares - Newtonian Mechanics - Cross Product Parallelogram.png|**Fig. 165** The shaded area and the direction normal to the parallelogram.]]

A two-by-two determinant gives $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$. For $\vec A=2\hat{\imath}+3\hat{\jmath}-\hat k$ and $\vec B=3\hat{\imath}+4\hat{\jmath}+2\hat k$, expand along the first row with signs $+,-,+$:

$$
\begin{aligned}
\vec A\times\vec B
&=\begin{vmatrix}
\hat{\imath}&\hat{\jmath}&\hat{k}\\
2&3&-1\\
3&4&2
\end{vmatrix}\\
&=\hat{\imath}(6+4)-\hat{\jmath}(4+3)+\hat{k}(8-9)
=10\hat{\imath}-7\hat{\jmath}-\hat{k}.
\end{aligned}
$$

The full cofactor sign pattern is $\begin{pmatrix}+&-&+\\-&+&-\\+&-&+\end{pmatrix}$.

### Right-hand rule for cross products

In a right-handed coordinate system, $\hat{\imath}\times\hat{\jmath}=\hat{k}$, $\hat{k}\times\hat{\jmath}=-\hat{\imath}$, and $\hat{\jmath}\times\hat{k}=\hat{\imath}$. A basis vector crossed with itself gives zero.

### Torque

Torque measures the tendency of a force to rotate an object about an axis. It is the rotational counterpart of force.

$$
\mechanical{\vec\tau}=\mechanical{\vec r}\times\mechanical{\vec F},
\qquad
\mechanical{\tau}=\mechanical{r}\mechanical{F}_\perp=\mechanical{r}\mechanical{F}\sin\mechanical{\theta}.
$$

Here $\mechanical{\vec r}$ points from the pivot to the point where the force acts, and $\mechanical{\theta}$ is the angle between $\mechanical{\vec r}$ and $\mechanical{\vec F}$. Only the perpendicular force component $\mechanical{F}_\perp$ contributes. The unit of torque is $\unit{N\,m}$. The right-hand rule gives the direction. With positive torque out of the page, clockwise is negative and counterclockwise is positive.

![[Kyle Kabasares - Newtonian Mechanics - Torque Right Hand Rule.png|**Fig. 166** Direction of torque for perpendicular force and position vectors.]]

### Net torque on a wrench

A downward force $\mechanical{F}_1$, due to gravity, acts at distance $\mechanical{r}_1$ from the pivot. An angled force $\mechanical{F}_2$ acts at distance $\mechanical{r}_2$. Their torques are clockwise and counterclockwise, respectively.

![[Kyle Kabasares - Newtonian Mechanics - Two Torques on a Wrench.png|**Fig. 167** Pivot and the two applied forces.]]

$$
\mechanical{\tau}_{\mathrm{net}}=-\mechanical{r}_1\mechanical{F}_1\sin90^\circ+\mechanical{r}_2\mechanical{F}_2\sin\mechanical{\theta}
=-\mechanical{r}_1\mechanical{F}_1+\mechanical{r}_2\mechanical{F}_2\sin\mechanical{\theta}.
$$

### Net torque on a cylinder

The forces $\mechanical{F}_1$ and $\mechanical{F}_2$ are tangent to surfaces of radii $\mechanical{r}_1$ and $\mechanical{r}_2$. By the right-hand rule, $\mechanical{\tau}_1$ points into the page and $\mechanical{\tau}_2$ points out of the page.

![[Kyle Kabasares - Newtonian Mechanics - Tangential Forces on Two Radii.png|**Fig. 168** Two tangential forces produce opposing torques.]]

$$
\mechanical{\tau}_{\mathrm{net}}=\mechanical{\tau}_1+\mechanical{\tau}_2=-\mechanical{r}_1\mechanical{F}_1\sin90^\circ+\mechanical{r}_2\mechanical{F}_2\sin90^\circ=-\mechanical{r}_1\mechanical{F}_1+\mechanical{r}_2\mechanical{F}_2.
$$

In the angled-rod example, the perpendicular magnitudes are $\mechanical{m}\mechanical{g}\cos\mechanical{\theta}$ for gravity and $\mechanical{F}\cos\mechanical{\theta}$ for the applied force. The choice of sine or cosine depends on how the angle is defined.

![[Kyle Kabasares - Newtonian Mechanics - Perpendicular Force Components on a Rod.png|**Fig. 169** Force components perpendicular to the pivoted rod.]]

### Relationship between torque and angular acceleration

For a tangential force on a particle, $\mechanical{\tau}=\mechanical{r}\mechanical{F}_\perp=\mechanical{r}\mechanical{F}$. Use $\mechanical{F}=\mechanical{m}\mechanical{a}_{\mathrm{t}}$ and $\mechanical{a}_{\mathrm{t}}=\mechanical{r}\mechanical{\alpha}$:

$$
\mechanical{\tau}=\mechanical{r}\mechanical{m}\mechanical{a}_{\mathrm{t}}=\mechanical{m}\mechanical{r}^2\mechanical{\alpha}=\mechanical{I}\mechanical{\alpha}.
$$

For a fixed axis, apply this to many particles or to an extended object:

$$
\mechanical{\tau}_{\mathrm{net}}=\mechanical{I}\mechanical{\alpha},
\qquad
\mechanical{I}=\sum_i\mechanical{m}_i\mechanical{r}_i^2\quad\text{or}\quad \mechanical{I}=\int\mechanical{r}^2\,\mathrm{d}\mechanical{m}.
$$

### Hanging mass turning a solid disk

The disk and the hanging block each have mass $\mechanical{m}$. The disk has radius $\mechanical{r}$ and moment of inertia $\mechanical{I}=\tfrac12\mechanical{m}\mechanical{r}^2$. Find the acceleration, the angular acceleration, and the tension.

![[Kyle Kabasares - Newtonian Mechanics - Torque of Cord on Solid Disk.png|**Fig. 170** Cord winding, tangent force, and downward motion of the block.]]
![[Kyle Kabasares - Newtonian Mechanics - Hanging Mass for Disk Dynamics.png|**Fig. 171** Tension and weight on the hanging mass.]]

The tension produces the clockwise torque $-\mechanical{r}\mechanical{T}$. Let $\mechanical{a}$ and $\mechanical{\alpha}$ be the magnitudes of the downward acceleration and the clockwise angular acceleration. Then

$$
\mechanical{I}\mechanical{\alpha}=\mechanical{r}\mechanical{T},\qquad
\mechanical{T}-\mechanical{m}\mechanical{g}=-\mechanical{m}\mechanical{a},\qquad
\mechanical{\alpha}=\frac{\mechanical{a}}{\mechanical{r}}.
$$

Thus $\mechanical{T}=\mechanical{I}\mechanical{a}/\mechanical{r}^2$ and $(\mechanical{I}/\mechanical{r}^2+\mechanical{m})\mechanical{a}=\mechanical{m}\mechanical{g}$. With the given disk,

$$
\mechanical{a}=\tfrac23\mechanical{g},\qquad
\mechanical{\alpha}=\frac{2\mechanical{g}}{3\mechanical{r}},\qquad
\mechanical{T}=\mechanical{m}\mechanical{g}-\mechanical{m}\mechanical{a}=\tfrac13\mechanical{m}\mechanical{g}.
$$

### Two masses and a massive pulley

Mass $\mechanical{m}_2$ moves on a frictionless table, and mass $\mechanical{m}_1$ hangs from a cord. The pulley has moment of inertia $\mechanical{I}$ and radius $\mechanical{r}$. The two tensions act in opposite rotational directions.

![[Kyle Kabasares - Newtonian Mechanics - Frictionless Table Massive Pulley Forces.png|**Fig. 172** Table setup and the forces on the pulley and the sliding mass.]]

For the pulley, $\mechanical{r}\mechanical{T}_2-\mechanical{r}\mechanical{T}_1=-\mechanical{I}\mechanical{\alpha}$. For $\mechanical{m}_2$, $\mechanical{T}_2=\mechanical{m}_2\mechanical{a}$ and $\mechanical{N}=\mechanical{m}_2\mechanical{g}$. For a pulley of mass $\mechanical{m}_{\mathrm{p}}$ with a stationary center, the components of the axle reaction follow from

$$
\mechanical{R}_x-\mechanical{T}_2=0,\qquad \mechanical{R}_y-\mechanical{m}_{\mathrm{p}}\mechanical{g}-\mechanical{T}_1=0.
$$

For the hanging mass $\mechanical{m}_1$, take upward as positive and let $\mechanical{a}$ be the downward acceleration. Thus $\mechanical{T}_1-\mechanical{m}_1\mechanical{g}=-\mechanical{m}_1\mechanical{a}$ and $\mechanical{T}_1=\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a}$.

![[Kyle Kabasares - Newtonian Mechanics - Force Diagram for Massive Pulley Hanging Block.png|**Fig. 173** The hanging mass with upward tension and downward weight.]]

Use $\mechanical{T}_2=\mechanical{m}_2\mechanical{a}$ and $\mechanical{\alpha}=\mechanical{a}/\mechanical{r}$ in the pulley equation:

$$
\mechanical{r}(\mechanical{m}_2\mechanical{a})-\mechanical{r}(\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a})=-\mechanical{I}\frac{\mechanical{a}}{\mechanical{r}},\qquad
\left(\mechanical{m}_1+\mechanical{m}_2+\frac{\mechanical{I}}{\mechanical{r}^2}\right)\mechanical{a}=\mechanical{m}_1\mechanical{g}.
$$

For a solid-disk pulley of mass $\mechanical{M}$, $\mechanical{I}=\tfrac12\mechanical{M}\mechanical{r}^2$ and

$$
\mechanical{a}=\frac{\mechanical{m}_1\mechanical{g}}{\mechanical{m}_1+\mechanical{m}_2+\tfrac12\mechanical{M}}.
$$

Put this result into $\mechanical{T}_2=\mechanical{m}_2\mechanical{a}$ and $\mechanical{T}_1=\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a}$. The tensions are different when the pulley has rotational inertia and angular acceleration.

### Mass on an incline and a massive pulley

Mass $\mechanical{m}_2$ slides down a frictionless incline at angle $\mechanical{\theta}$ and raises the hanging mass $\mechanical{m}_1$ over a pulley of radius $\mechanical{R}$ and mass $\mechanical{M}$. Find the acceleration.

![[Kyle Kabasares - Newtonian Mechanics - Exam Review Massive Incline Pulley.png|**Fig. 174** Incline and hanging mass with their free-body diagrams.]]

Take each direction of motion as positive:

$$
\mechanical{T}_1-\mechanical{m}_1\mechanical{g}=\mechanical{m}_1\mechanical{a},\qquad
\mechanical{m}_2\mechanical{g}\sin\mechanical{\theta}-\mechanical{T}_2=\mechanical{m}_2\mechanical{a},\qquad
\mechanical{N}-\mechanical{m}_2\mechanical{g}\cos\mechanical{\theta}=0.
$$

For a solid-disk pulley with $\mechanical{\alpha}=\mechanical{a}/\mechanical{R}$, the torque equation is $(\mechanical{T}_2-\mechanical{T}_1)\mechanical{R}=\tfrac12\mechanical{M}\mechanical{R}^2\mechanical{\alpha}$, so $\mechanical{T}_2-\mechanical{T}_1=\tfrac12\mechanical{M}\mechanical{a}$. Add the three equations to remove the tensions:

$$
\mechanical{a}=\frac{(\mechanical{m}_2\sin\mechanical{\theta}-\mechanical{m}_1)\mechanical{g}}{\mechanical{m}_1+\mechanical{m}_2+\tfrac12\mechanical{M}}.
$$

The assumed direction is correct if $\mechanical{m}_2\sin\mechanical{\theta}>\mechanical{m}_1$.

## Static equilibrium

Theory: [[02 Static Equilibrium of a Rigid Body]].

### Equilibrium conditions

An object in equilibrium has zero linear and angular acceleration. The conditions are $\sum\mechanical{\vec F}=\vec 0$ and $\sum\mechanical{\vec\tau}=\vec 0$. In static problems, you can take torques about any point. A good choice is a point where unknown forces act, because their torques are then zero.

### Seesaw

A uniform board of mass $\mechanical{m}_b=\quantity{4.1}{kg}$ supports two children of masses $\mechanical{m}_1=\quantity{51}{kg}$ and $\mechanical{m}_2=\quantity{35.7}{kg}$. The first child is $\quantity{1.5}{m}$ from the pivot. Find the distance of the second child and the normal force at the pivot.

![[Kyle Kabasares - Newtonian Mechanics - Seesaw with Two Children.png|**Fig. 175** The pivot, weights, and distances along the board.]]

$$
\mechanical{N}-\mechanical{m}_b\mechanical{g}-\mechanical{m}_1\mechanical{g}-\mechanical{m}_2\mechanical{g}=0,\qquad
\mechanical{N}=(\mechanical{m}_b+\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}\approx\quantity{890}{N}.
$$

Take torques about the pivot. The weight of the board acts through the pivot and has zero torque, so $\mechanical{\tau}_1+\mechanical{\tau}_2=0$.

The two weights produce opposite torques, so $\mechanical{r}_1\mechanical{m}_1\mechanical{g}=\mechanical{r}_2\mechanical{m}_2\mechanical{g}$. The second child sits at $\mechanical{r}_2=\mechanical{r}_1\mechanical{m}_1/\mechanical{m}_2=(\quantity{1.5}{m})(51/35.7)=\quantity{2.14}{m}$.

### Biceps force holding a ball

A person holds a ball of mass $\mechanical{m}_b$ with the forearm horizontal. Include the forearm mass $\mechanical{m}_a$, which acts at its center of mass. The biceps force is $\mechanical{F}_m$, and the elbow reaction $\mechanical{R}$ points down.

![[Kyle Kabasares - Newtonian Mechanics - Biceps and Forearm Equilibrium.png|**Fig. 176** The elbow pivot, biceps force, forearm weight, and ball weight.]]

Let $\mechanical{r}_m,\mechanical{r}_a,\mechanical{r}_b$ be the distances from the elbow. The elbow force has zero moment arm. Equilibrium gives

$$
\begin{aligned}
\mechanical{F}_m-\mechanical{R}-\mechanical{m}_a\mechanical{g}-\mechanical{m}_b\mechanical{g}&=0,\\
\mechanical{r}_m\mechanical{F}_m-\mechanical{r}_a\mechanical{m}_a\mechanical{g}-\mechanical{r}_b\mechanical{m}_b\mechanical{g}&=0,\\
\mechanical{F}_m&=\frac{\mechanical{r}_a\mechanical{m}_a\mechanical{g}+\mechanical{r}_b\mechanical{m}_b\mechanical{g}}{\mechanical{r}_m},\\
\mechanical{R}&=\mechanical{F}_m-\mechanical{m}_a\mechanical{g}-\mechanical{m}_b\mechanical{g}.
\end{aligned}
$$

The biceps is attached close to the elbow, so $\mechanical{r}_m$ is small and $\mechanical{F}_m$ is much larger than the weights.

### Ladder

A ladder at angle $\mechanical{\theta}$ to the floor leans against a frictionless wall. Find the static friction force from the floor. The floor normal force is $\mechanical{N}_2$ and the wall normal force is $\mechanical{N}_1$. The ladder has mass $\mechanical{m}_1$, and the worker has mass $\mechanical{m}_2$.

![[Kyle Kabasares - Newtonian Mechanics - Ladder with Worker and Frictionless Wall.png|**Fig. 177** Ladder, worker, and contact forces.]]

$$
\sum\mechanical{F}_x=\mechanical{f}_{\mathrm{s}}-\mechanical{N}_1=0,\qquad
\sum\mechanical{F}_y=\mechanical{N}_2-\mechanical{m}_1\mechanical{g}-\mechanical{m}_2\mechanical{g}=0.
$$

Torques about the foot remove $\mechanical{N}_2$ and $\mechanical{f}_{\mathrm{s}}$. Let $\mechanical{r}_{\mathrm{CM}}$ and $\mechanical{r}_m$ be the distances along the ladder to its center of mass and to the worker, and $\mechanical{r}_{N_1}$ the distance to the wall contact.

$$
-\mechanical{r}_{\mathrm{CM}}\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}-\mechanical{r}_m\mechanical{m}_2\mechanical{g}\cos\mechanical{\theta}
+\mechanical{r}_{N_1}\mechanical{N}_1\sin\mechanical{\theta}=0,\qquad
\mechanical{f}_{\mathrm{s}}=\mechanical{N}_1=
\frac{(\mechanical{r}_{\mathrm{CM}}\mechanical{m}_1+\mechanical{r}_m\mechanical{m}_2)\mechanical{g}\cos\mechanical{\theta}}{\mechanical{r}_{N_1}\sin\mechanical{\theta}}.
$$

The wall normal force equals the floor friction, $\mechanical{N}_1=\mechanical{f}_{\mathrm{s}}$. When the ladder is about to slip, $\mechanical{f}_{\mathrm{s}}=\mechanical{\mu}_{\mathrm{s}}\mechanical{N}_2$, with $\mechanical{N}_2=(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}$.

![[Kyle Kabasares - Newtonian Mechanics - Ladder Force Projections.png|**Fig. 178** Components perpendicular to the ladder for calculating torques.]]

$$
\mechanical{\mu}_{\mathrm{s,min}}=\frac{\mechanical{N}_1}{\mechanical{N}_2}
=\frac{(\mechanical{r}_{\mathrm{CM}}\mechanical{m}_1+\mechanical{r}_m\mechanical{m}_2)\mechanical{g}\cos\mechanical{\theta}}
{\mechanical{r}_{N_1}\sin\mechanical{\theta}\,(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}}.
$$

For the uniform ladder of length $\mechanical{L}$ with the worker at distance $\mechanical{d}$ from the foot, $\mechanical{r}_{\mathrm{CM}}=\mechanical{L}/2$, $\mechanical{r}_m=\mechanical{d}$, and $\mechanical{r}_{N_1}=\mechanical{L}$. A steeper ladder (larger $\mechanical{\theta}$) needs less friction.

### Tipping a board on two supports

A person of mass $\mechanical{m}$ stands at distance $\mechanical{x}$ beyond the second support of a uniform board of mass $\mechanical{m}_b$ and length $\mechanical{L}$. At the tipping threshold, the first support gives no force, $\mechanical{N}_1=0$. Take the second support as the pivot, so $\mechanical{N}_2$ has zero moment arm. The center of the board is at distance $\mechanical{d}-\mechanical{L}/2$ from the pivot, where $\mechanical{d}$ is the distance from the near end of the board to the second support.

![[Kyle Kabasares - Newtonian Mechanics - Board Tipping on a Support.png|**Fig. 179** Board with two supports and a person on the overhanging end.]]

$$
(\mechanical{d}-\mechanical{L}/2)\mechanical{m}_b\mechanical{g}-\mechanical{x}\mechanical{m}\mechanical{g}=0,\qquad \mechanical{x}=\frac{(\mechanical{d}-\mechanical{L}/2)\mechanical{m}_b}{\mechanical{m}}.
$$

## Angular momentum

Theory: [[07.12 Angular Momentum of a Rigid Body]].

### Angular momentum of a particle

For a point particle with $\mechanical{\vec p}=\mechanical{m}\mechanical{\vec v}$, the angular momentum relative to an origin is

$$
\mechanical{\vec L}=\mechanical{\vec r}\times\mechanical{\vec p},
\qquad
\mechanical{L}=\mechanical{r}\mechanical{p}\sin\mechanical{\theta}=\mechanical{m}\mechanical{v}\mechanical{r}\sin\mechanical{\theta}.
$$

Here $\mechanical{\theta}$ is the angle between $\mechanical{\vec r}$ and $\mechanical{\vec p}$. Angular momentum is a vector with unit $\unit{kg\,m^2\,s^{-1}}$.

![[Kyle Kabasares - Newtonian Mechanics - Angular Momentum about an Origin.png|**Fig. 180** Position relative to the origin and the velocity of a point mass.]]

A particle that moves in a straight line can still have angular momentum about a chosen origin. For circular motion about that origin, $\mechanical{\vec v}$ is perpendicular to $\mechanical{\vec r}$, so $\mechanical{L}=\mechanical{m}\mechanical{v}\mechanical{r}$.

![[Kyle Kabasares - Newtonian Mechanics - Angular Momentum in Circular Motion.png|**Fig. 181** The tangent velocity is perpendicular to the radius.]]

### Torque changes angular momentum

The net torque changes the angular momentum according to $\mechanical{\vec\tau}_{\mathrm{net}}=\mathrm{d}\mechanical{\vec L}/\mathrm{d}t$. This is the rotational form of $\mechanical{\vec F}_{\mathrm{net}}=\mathrm{d}\mechanical{\vec p}/\mathrm{d}t$. To derive it, differentiate $\mechanical{\vec L}=\mechanical{\vec r}\times\mechanical{\vec p}$. Since $\mechanical{\vec v}\times\mechanical{m}\mechanical{\vec v}=\vec 0$,

$$
\frac{\mathrm{d}\mechanical{\vec L}}{\mathrm{d}t}
=\frac{\mathrm{d}\mechanical{\vec r}}{\mathrm{d}t}\times\mechanical{\vec p}+
\mechanical{\vec r}\times\frac{\mathrm{d}\mechanical{\vec p}}{\mathrm{d}t}
=\mechanical{\vec r}\times\mechanical{\vec F}=\mechanical{\vec\tau}.
$$

### Angular momentum and rotation

For a point mass on a circle, $\mechanical{L}=\mechanical{m}\mechanical{v}\mechanical{r}\sin90^\circ=\mechanical{m}(\mechanical{r}\mechanical{\omega})\mechanical{r}=\mechanical{m}\mechanical{r}^2\mechanical{\omega}=\mechanical{I}\mechanical{\omega}$. The same expression for the axial component applies to many particles that rotate together about a fixed axis, with $\mechanical{I}=\sum_i\mechanical{m}_i\mechanical{r}_i^2$.

![[Kyle Kabasares - Newtonian Mechanics - Tangential Momentum of Rotating Particle.png|**Fig. 182** The particle's velocity is perpendicular to its radius.]]

### Conservation of angular momentum

With zero net external torque about the axis, $\mechanical{L}_i=\mechanical{L}_f$, so $\mechanical{I}_i\mechanical{\omega}_i=\mechanical{I}_f\mechanical{\omega}_f$.

For a solid sphere of mass $\mechanical{M}=\quantity{1}{kg}$ and radius $\mechanical{R}=\quantity{0.5}{m}$ that spins at $\quantity{10}{rad\,s^{-1}}$,

$$
\mechanical{L}=\mechanical{I}\mechanical{\omega}=\tfrac25\mechanical{M}\mechanical{R}^2\mechanical{\omega}
=\tfrac25(1)(0.5)^2(10)\,\unit{kg\,m^2\,s^{-1}}
=\quantity{1}{kg\,m^2\,s^{-1}}.
$$

### Clay dropped onto a potter's wheel

The wheel is a solid disk of mass $\mechanical{M}$ and radius $\mechanical{R}$. It spins at $\mechanical{\omega}_i=\quantity{10}{rad\,s^{-1}}$ with $\mechanical{I}_d=\tfrac12\mechanical{M}\mechanical{R}^2$. A small lump of clay of mass $\mechanical{m}$ falls onto the wheel and sticks at radius $\mechanical{R}$. Treat it as a point mass, with $\mechanical{I}_b=\mechanical{m}\mechanical{R}^2$. Find the new angular speed.

![[Kyle Kabasares - Newtonian Mechanics - Clay Sticking to Potter Wheel.png|**Fig. 183** The disk before and after a point mass sticks at its rim.]]

The clay falls parallel to the wheel axis, so its initial angular momentum about that axis is zero. The vertical impulse at impact has no torque about the axis. Therefore

$$
\mechanical{L}_i=\mechanical{L}_f,\qquad \mechanical{I}_d\mechanical{\omega}_i=(\mechanical{I}_d+\mechanical{I}_b)\mechanical{\omega}_f,
\qquad
\mechanical{\omega}_f=\frac{\mechanical{I}_d\mechanical{\omega}_i}{\mechanical{I}_d+\mechanical{I}_b}
=\frac{\tfrac12\mechanical{M}\mechanical{R}^2\mechanical{\omega}_i}{\tfrac12\mechanical{M}\mechanical{R}^2+\mechanical{m}\mechanical{R}^2}
=\frac{\mechanical{M}}{\mechanical{M}+2\mechanical{m}}\,\mechanical{\omega}_i.
$$

For example, clay with $\mechanical{m}=\mechanical{M}/10$ gives $\mechanical{\omega}_f=\tfrac{10}{12}(\quantity{10}{rad\,s^{-1}})\approx\quantity{8.3}{rad\,s^{-1}}$.

### Clay hits a pivoted rod

A clay ball of mass $\mechanical{M}/3$ hits the tip of a stationary rod of mass $\mechanical{M}$ and length $\mechanical{d}$ and sticks to it. The rod is hinged at the bottom. The ball moves horizontally with speed $\mechanical{v}_i$. Angular momentum about the pivot is conserved during the impact, because the pivot force has no torque about the pivot. The pivot supplies an external impulse, so the linear momentum of the system changes. The collision also changes its kinetic energy.

![[Kyle Kabasares - Newtonian Mechanics - Clay Hitting a Pivoted Rod.png|**Fig. 184** Incoming clay at the top of the rod and reaction at the pivot.]]

$$
\tfrac13\mechanical{M}\mechanical{v}_i\mechanical{d}
=(\mechanical{I}_{\mathrm{rod}}+\mechanical{I}_{\mathrm{clay}})\mechanical{\omega}_f
=\left(\tfrac13\mechanical{M}\mechanical{d}^2+\tfrac13\mechanical{M}\mechanical{d}^2\right)\mechanical{\omega}_f,
\qquad
\mechanical{\omega}_f=\frac{\mechanical{v}_i}{2\mechanical{d}}.
$$

The tip speed after the impact is $\mechanical{v}_f=\mechanical{d}\mechanical{\omega}_f=\mechanical{v}_i/2$. Without a pivot, and with negligible external impulse and torque, both linear and angular momentum are conserved.

**Energy loss.** At first, only the clay moves. In terms of $\mechanical{v}_f=\mechanical{v}_i/2$ and $\mechanical{\omega}_f=\mechanical{v}_f/\mechanical{d}$,

$$
\begin{aligned}
\energy{K}_i&=\tfrac12(\mechanical{M}/3)\mechanical{v}_i^2=\tfrac23\mechanical{M}\mechanical{v}_f^2,\\
\energy{K}_f&=\tfrac12(\mechanical{M}/3)\mechanical{v}_f^2+\tfrac12\left(\tfrac13\mechanical{M}\mechanical{d}^2\right)(\mechanical{v}_f/\mechanical{d})^2
=\tfrac13\mechanical{M}\mechanical{v}_f^2.
\end{aligned}
$$

The kinetic energy after the impact is half its initial value. The other half becomes internal energy of the deformed clay.

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*.

> [!note] Notes on the handwritten source
> - The lecture shows Wolfram Alpha input for cross products: two component triples in angle brackets, separated by the word "cross".
> - In the two-mass pulley problem, the boxed force equation for the hanging mass has no minus sign. The equation above keeps the minus sign, $\mechanical{T}_1=\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a}$.
> - In the derivation of $\mathrm{d}\mechanical{\vec L}/\mathrm{d}t=\mechanical{\vec\tau}$, the handwritten expansion reverses the factors in the force term. The order $\mechanical{\vec r}\times\mechanical{\vec F}$ above is correct.
> - The tipping board and the incline-pulley problem are exam-review items in the source. They are placed here with static equilibrium and rotational dynamics.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m},\mechanical{M},\mechanical{m}_i,\mechanical{m}_1,\mechanical{m}_2,\mechanical{m}_3$ | $\unit{kg}$ | Mass | The masses of particles, blocks, pulleys, and bodies. |
| $\mechanical{m}_b,\mechanical{m}_a,\mechanical{m}_{\mathrm{p}}$ | $\unit{kg}$ | Mass | The board or ball mass, the forearm mass, and the pulley mass. |
| $\Delta\mechanical{m}_i,\mathrm{d}\mechanical{m}$ | $\unit{kg}$ | Mass element | A small part of an extended body. |
| $\mechanical{r},\mechanical{r}_i,\mechanical{R}$ | $\unit{m}$ | Radius or distance | The distance from the axis or pivot, or the radius of a body. |
| $\mechanical{r}_m,\mechanical{r}_a,\mechanical{r}_b,\mechanical{r}_{\mathrm{CM}},\mechanical{r}_{N_1}$ | $\unit{m}$ | Moment arm | The distances from the pivot to the points where forces act. |
| $\mechanical{a},\mechanical{b}$ | $\unit{m}$ | Half-height and half-width | The dimensions of the rectangle of point masses. |
| $\mechanical{L},\mechanical{d},\mechanical{h},\mechanical{x},\Delta\mechanical{s}$ | $\unit{m}$ | Length or distance | Rod or board length, axis shift or rod length, height drop, position, and travel distance. |
| $\mechanical{A},\mechanical{V}$ | $\unit{m^2},\unit{m^3}$ | Area and volume | The area or volume of a mass element. |
| $\mechanical{\lambda},\mechanical{\sigma},\mechanical{\rho}$ | $\unit{kg\,m^{-1}},\unit{kg\,m^{-2}},\unit{kg\,m^{-3}}$ | Mass density | The mass per unit length, area, or volume. |
| $\mechanical{I},\mechanical{I}_{\mathrm{CM}},\mechanical{I}_d,\mechanical{I}_b$ | $\unit{kg\,m^2}$ | Moment of inertia | The resistance to angular acceleration about the specified axis. |
| $\mechanical{v},\mechanical{\vec v},\mechanical{v}_{\mathrm{CM}},\mechanical{v}_i,\mechanical{v}_f$ | $\unit{m\,s^{-1}}$ | Speed and velocity | The speed of a particle, a block, or a center of mass. |
| $\mechanical{\omega},\mechanical{\omega}_i,\mechanical{\omega}_f$ | $\unit{rad\,s^{-1}}$ | Angular velocity | The rotation rate about the axis. |
| $\mechanical{a},\mechanical{a}_{\mathrm{t}}$ | $\unit{m\,s^{-2}}$ | Acceleration | The linear and tangential acceleration. |
| $\mechanical{\alpha}$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | The rate of change of the angular velocity. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The local acceleration of free fall. |
| $\mechanical{\vec F},\mechanical{F},\mechanical{F}_\perp,\mechanical{F}_1,\mechanical{F}_2,\mechanical{F}_m,\mechanical{F}_{\mathrm{k}}$ | $\unit{N}$ | Force | Applied forces, their perpendicular components, the biceps force, and kinetic friction. |
| $\mechanical{T},\mechanical{T}_1,\mechanical{T}_2$ | $\unit{N}$ | Tension | The force in a cord or rope. |
| $\mechanical{N},\mechanical{N}_1,\mechanical{N}_2$ | $\unit{N}$ | Normal force | The contact force perpendicular to a surface. |
| $\mechanical{f}_{\mathrm{s}}$ | $\unit{N}$ | Static friction force | The friction force of the floor on the ladder. |
| $\mechanical{R},\mechanical{R}_x,\mechanical{R}_y$ | $\unit{N}$ | Reaction force | The elbow reaction and the axle reaction components. |
| $\mechanical{\mu}_{\mathrm{k}},\mechanical{\mu}_{\mathrm{s}}$ | $1$ | Friction coefficient | The kinetic and static coefficients of friction. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Angle | The angle between two vectors, of an incline, or of a ladder. |
| $\mechanical{\vec\tau},\mechanical{\tau}$ | $\unit{N\,m}$ | Torque | The cross product of position from the pivot and applied force. |
| $\mechanical{\vec p},\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Linear momentum | The product of mass and velocity. |
| $\mechanical{\vec L},\mechanical{L}$ | $\unit{kg\,m^2\,s^{-1}}$ | Angular momentum | The moment of linear momentum about the specified origin or axis. |
| $\energy{K},\energy{K}_{\mathrm{rot}},\energy{K}_{\mathrm{trans}}$ | $\unit{J}$ | Kinetic energy | The energy of motion, of rotation, and of translation. |
| $\energy{W},\energy{W}_{\mathrm{nc}}$ | $\unit{J}$ | Work | The rotational work and the work of nonconservative forces. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | The gravitational potential energy. |
| $t$ | $\unit{s}$ | Time | The independent variable. |

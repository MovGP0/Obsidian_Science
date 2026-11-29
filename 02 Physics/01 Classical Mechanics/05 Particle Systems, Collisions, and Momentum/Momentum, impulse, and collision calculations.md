---
title: "Momentum, impulse, and collision calculations"
---

> [!TLDR]
> Impulse changes momentum, and collisions with negligible external force conserve it. Worked problems cover impact forces, collisions in one and two dimensions, and the center of mass.

## Worked lecture material

Momentum is the quantity that a collision cannot change when external forces are negligible. Impulse, the time integral of a force, is the change of momentum that the force causes. This note works through these two ideas in order: momentum and impulse, collisions in one dimension, collisions in two dimensions, and the center of mass, which moves as if the whole system were one particle.

##### Conserved quantities and linear momentum

A conserved quantity is a property of an isolated system that remains constant as the system changes. Linear momentum is $\mechanical{\vec p}=\mechanical{m}\mechanical{\vec v}$. For a mass of $0.2\,\unit{kg}$ at $20\,\unit{m/s}$, $\mechanical{p}=4\,\unit{kg\,m/s}$. The product in the handwriting appears to show $80$ in place of $20$.

With zero net external force, $\mechanical{\vec p}_i=\mechanical{\vec p}_f$ for one object and $\mechanical{\vec p}_{1i}+\mechanical{\vec p}_{2i}=\mechanical{\vec p}_{1f}+\mechanical{\vec p}_{2f}$ for two.

##### Impulse–momentum theorem

$$
\mechanical{\vec F}_{\mathrm{net}}=\frac{\mathrm{d}\mechanical{\vec p}}{\mathrm{d}t},
\qquad
\Delta\mechanical{\vec p}=\mechanical{\vec p}_f-\mechanical{\vec p}_i
=\int_{t_0}^{t_f}\mechanical{\vec F}_{\mathrm{net}}\,\mathrm{d}t.
$$

For a constant force, $\Delta\mechanical{\vec p}=\mechanical{\vec F}_{\mathrm{net}}\Delta t$. In general the same formula uses the average force, $\mechanical{\vec F}_{\mathrm{avg}}=\Delta\mechanical{\vec p}/\Delta t$.

##### Impulse

Impulse is a vector. For a varying force $\mechanical{\vec J}=\Delta\mechanical{\vec p}=\int\mechanical{\vec F}\,\mathrm{d}t$. For a constant force, $\mechanical{\vec J}=\mechanical{\vec F}\Delta t$.

##### Inelastic collision

This is a perfectly inelastic collision in one dimension. Two hook-and-loop balls are thrown toward each other, with $\mechanical{m}_1=0.5\,\unit{kg}$, $\mechanical{v}_1=10\,\unit{m/s}$, $\mechanical{m}_2=0.2\,\unit{kg}$, and $\mechanical{v}_2=-15\,\unit{m/s}$. They stick together. Find the direction and velocity of the combined object.

![[Kyle Kabasares - Newtonian Mechanics - Two Balls Stick after Collision.png|**Fig. 128** The balls approach in opposite directions and leave as one object.]]

$$
\mechanical{m}_1\mechanical{v}_1+\mechanical{m}_2\mechanical{v}_2=(\mechanical{m}_1+\mechanical{m}_2)\mechanical{v}_T,\qquad
\mechanical{v}_T=\frac{(0.5)(10)+(0.2)(-15)}{0.7}\,\unit{m/s}
=+2.86\,\unit{m/s}.
$$

The positive sign gives motion in the direction of the first ball's initial velocity.

##### Stunt performer landing on an airbag

An $80\,\unit{kg}$ stunt performer is moving downward at $10\,\unit{m/s}$ just before landing. The airbag brings him to rest in $0.2\,\unit{s}$. Find the impulse and average net force.

$$
\mechanical{J}_y=\Delta \mechanical{p}_y=\mechanical{m}(\mechanical{v}_f-\mechanical{v}_i)=(80)[0-(-10)]\,\unit{kg\,m/s}
=800\,\unit{kg\,m/s},
\qquad
\mechanical{F}_{\mathrm{avg},y}=\frac{\Delta \mechanical{p}_y}{\Delta t}=4{,}000\,\unit{N}.
$$

Both point upward.

**Why the airbag helps.** The momentum change is fixed: the performer must lose $\quantity{800}{kg\,m/s}$ whatever stops him. Only the stopping time can change. The airbag spreads the same $\Delta \mechanical{p}_y$ over a longer time, so the force is smaller. On concrete, a stop in about $\quantity{0.01}{s}$ would need an average net force of $(\quantity{800}{kg\,m/s})/(\quantity{0.01}{s})=\quantity{80000}{N}$, twenty times larger.

The $\quantity{4000}{N}$ is the average *net* force. Gravity still pulls down on the performer during the stop, so the bag itself must push up with $\mechanical{F}_{\mathrm{bag}}=\mechanical{F}_{\mathrm{avg},y}+\mechanical{m}\mechanical{g}=\quantity{4000}{N}+(\quantity{80}{kg})(\quantity{9.8}{m/s^2})\approx\quantity{4800}{N}$.

A real impact force is not constant. It rises from zero, reaches a peak, and falls back to zero. The average force is the constant force that gives the same impulse, that is, the same area under the $\mechanical{F}(t)$ curve.

```graph
bounds: [-0.035, 7.4, 0.265, -0.9]
height: 320
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: polygon, def: [[0, 0], [0.2, 0], [0.2, 4], [0, 4]], att: {fixed: true, fillColor: '#f59e0b', fillOpacity: 0.25, borders: {strokeColor: '#b45309', strokeWidth: 2, dash: 2}, vertices: {visible: false}}},
  {type: functiongraph, def: ['f:6.2832*sin(PI*x/0.2)', 0, 0.2], att: {fixed: true, strokeColor: '#16709b', strokeWidth: 3}},
  {type: line, def: [[-0.02, 0], [0.25, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -0.5], [0, 7.2]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[-0.004, 6.2832], [0.1, 6.2832]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#16709b', strokeWidth: 1, dash: 1}},
  {type: text, def: [0.006, 7.1, 'F (kN)'], att: {fixed: true, fontSize: 15, anchorY: 'middle'}},
  {type: text, def: [0.243, -0.45, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.1, -0.45, '0.1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.2, -0.45, '0.2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.006, 4, '4.0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.006, 6.2832, '6.3'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.1, 1.2, 'average force 4 kN'], att: {fixed: true, fontSize: 13, color: '#b45309', anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.135, 6.0, 'half-sine pulse'], att: {fixed: true, fontSize: 13, color: '#16709b', anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 128a** A model of the net force on the stunt performer during the $\quantity{0.2}{s}$ stop. The solid curve is a half-sine pulse $\mechanical{F}(t)=\mechanical{F}_{\max}\sin(\pi t/\quantity{0.2}{s})$ with $\mechanical{F}_{\max}=\pi\cdot\quantity{800}{N\,s}/(\quantity{0.4}{s})\approx\quantity{6.3}{kN}$. The dashed rectangle has the height of the average force, $\quantity{4}{kN}$. Both areas are equal to the impulse, $\quantity{800}{N\,s}$. The shape of the pulse is an assumption; only the area is fixed by the data.

##### Collisions and decays in one dimension

Momentum conservation can be used to study collisions and their counterparts, decays.

##### Rockets

The notes assume a constant engine force and point out that both the mass $\mechanical{m}$ and velocity $\mechanical{v}$ depend on time. The product rule gives

$$
\frac{\mathrm{d}(\mechanical{m}\mechanical{v})}{\mathrm{d}t}
=\mechanical{m}\frac{\mathrm{d}\mechanical{v}}{\mathrm{d}t}+\mechanical{v}\frac{\mathrm{d}\mechanical{m}}{\mathrm{d}t}.
$$

The page labels this derivative thrust. For the rocket alone, momentum also leaves with the exhaust, so identifying thrust requires accounting for that flux.

![[Kyle Kabasares - Newtonian Mechanics - Rocket Sketch.png|**Fig. 129** Rocket and exhaust sketched in the notes.]]

##### Types of collisions

- In a perfectly inelastic collision, the objects stick together. The total momentum is conserved for an isolated system and the kinetic energy changes.
- In an elastic collision, the objects bounce apart and both total momentum and kinetic energy are conserved.

##### Separation of a popcorn kernel

A $2\,\unit{g}$ popcorn kernel initially at rest pops into two pieces. The $0.5\,\unit{g}$ piece moves at $5\,\unit{m/s}$. Find the velocity of the $1.5\,\unit{g}$ piece.

$$
\mechanical{p}_i=\mechanical{p}_f,\qquad
0=\mechanical{m}_1\mechanical{v}_{1f}+\mechanical{m}_2\mechanical{v}_{2f},\qquad
\mechanical{v}_{2f}=-\frac{\mechanical{m}_1\mechanical{v}_{1f}}{\mechanical{m}_2}
=-\frac{(0.0005)(5)}{0.0015}\,\unit{m/s}\approx-1.7\,\unit{m/s}.
$$

The second piece moves opposite the first.

##### Elastic collisions in one dimension

Start with conservation of momentum and conservation of kinetic energy:

$$
\mechanical{p}_{1i}+\mechanical{p}_{2i}=\mechanical{p}_{1f}+\mechanical{p}_{2f},\qquad
\energy{K}_{1i}+\energy{K}_{2i}=\energy{K}_{1f}+\energy{K}_{2f}.
$$

##### Final velocities for elastic collisions

![[Kyle Kabasares - Newtonian Mechanics - One Dimensional Elastic Collision.png|**Fig. 130** Two masses approaching and then moving apart in one dimension.]]

$$
\begin{aligned}
\mechanical{v}_{1f}
&=\frac{\mechanical{m}_1-\mechanical{m}_2}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{1i}
+\frac{2\mechanical{m}_2}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{2i},\\
\mechanical{v}_{2f}
&=\frac{2\mechanical{m}_1}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{1i}
+\frac{\mechanical{m}_2-\mechanical{m}_1}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{2i}.
\end{aligned}
$$

##### Limiting cases

If $\mechanical{m}_2$ starts at rest, $\mechanical{v}_{2i}=0$ and the equations reduce to

$$
\mechanical{v}_{1f}=\frac{\mechanical{m}_1-\mechanical{m}_2}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{1i},
\qquad
\mechanical{v}_{2f}=\frac{2\mechanical{m}_1}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{v}_{1i}.
$$

- For $\mechanical{m}_1\ll \mechanical{m}_2$, $\mechanical{v}_{1f}\approx-\mechanical{v}_{1i}$ and $\mechanical{v}_{2f}\approx0$. The lighter object bounces back as it would off a wall.
- For $\mechanical{m}_1\gg \mechanical{m}_2$, $\mechanical{v}_{1f}\approx \mechanical{v}_{1i}$ and $\mechanical{v}_{2f}\approx2\mechanical{v}_{1i}$. The heavy object slows very little and the light object leaves at about twice the incident speed.

##### Elastic collision with a stationary ball

A $1\,\unit{kg}$ ball moving at $5\,\unit{m/s}$ strikes a $2\,\unit{kg}$ ball at rest. For an elastic collision,

$$
\mechanical{v}_{1f}=\frac{1-2}{1+2}(5\,\unit{m/s})=-\tfrac53\,\unit{m/s},
\qquad
\mechanical{v}_{2f}=\frac{2(1)}{1+2}(5\,\unit{m/s})=\tfrac{10}{3}\,\unit{m/s}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Elastic Collision with Stationary Ball.png|**Fig. 131** The incoming ball reverses direction and the target ball moves forward at about 3.33 m/s.]]

##### Conservation of momentum in two dimensions

Both elastic and inelastic collisions can occur at an angle. Resolve momentum into components. In this example, $\mechanical{m}_1$ approaches rightward and $\mechanical{m}_2$ approaches downward and leftward at angle $\theta$ below the leftward horizontal. The masses stick together.

![[Kyle Kabasares - Newtonian Mechanics - Oblique Inelastic Collision.png|**Fig. 132** Incoming directions, components for the second ball, and the common final velocity.]]

The momentum balances are $\mechanical{p}_{1ix}+\mechanical{p}_{2ix}=\mechanical{p}_{Tx}$ and $\mechanical{p}_{1iy}+\mechanical{p}_{2iy}=\mechanical{p}_{Ty}$. Thus

$$
\mechanical{v}_{Tx}=\frac{\mechanical{m}_1\mechanical{v}_{1i}-\mechanical{m}_2\mechanical{v}_{2i}\cos\theta}{\mechanical{m}_1+\mechanical{m}_2},
\qquad
\mechanical{v}_{Ty}=\frac{-\mechanical{m}_2\mechanical{v}_{2i}\sin\theta}{\mechanical{m}_1+\mechanical{m}_2}.
$$

Find the final speed and direction for $\mechanical{m}_1=3\,\unit{kg}$, $\mechanical{m}_2=2\,\unit{kg}$, $\mechanical{v}_{1i}=5\,\unit{m/s}$, $\mechanical{v}_{2i}=3\,\unit{m/s}$, and $\theta=30^\circ$.

##### Two-dimensional collision

The common velocity has components $\mechanical{v}_{Tx}=1.96\,\unit{m/s}$ and $\mechanical{v}_{Ty}=-0.6\,\unit{m/s}$.

![[Kyle Kabasares - Newtonian Mechanics - Oblique Collision Final Velocity.png|**Fig. 133** The final velocity points down and to the right.]]

$$
\phi=\arctan\left(\frac{0.6}{1.96}\right)\approx17^\circ
\quad\text{below the positive }\mechanical{x}\text{ axis},
\qquad
\mechanical{v}_T=\sqrt{1.96^2+(-0.6)^2}\,\unit{m/s}=2.05\,\unit{m/s}.
$$

A homework sketch asks for the velocity of the recoiling nucleus. It marks an electron moving up, a gamma ray moving right, and a recoil directed down and left. The nucleus label appears to read carbon-14.

The sketch gives no numbers, but the method is the same as above. The nucleus is at rest before the decay, so the total momentum is zero before and after:

$$
\mechanical{\vec p}_{\mathrm{N}}=-(\mechanical{\vec p}_{e}+\mechanical{\vec p}_{\gamma}),
\qquad
\mechanical{p}_{\mathrm{N}}=\sqrt{\mechanical{p}_e^2+\mechanical{p}_\gamma^2},
\qquad
\mechanical{v}_{\mathrm{N}}=\frac{\mechanical{p}_{\mathrm{N}}}{\mechanical{m}_{\mathrm{N}}}.
$$

The electron momentum points up and the photon momentum points right, so the recoil points down and to the left, at the angle $\arctan(\mechanical{p}_e/\mechanical{p}_\gamma)$ below the negative $\mechanical{x}$ axis. The nucleus is much heavier than the electron, so its recoil speed is small even when its momentum is not.

![[Kyle Kabasares - Newtonian Mechanics - Homework Recoil Sketch.png|**Fig. 134** Perpendicular outgoing momenta and the direction of recoil.]]

##### Two-dimensional impulse and momentum

Find the components of the average force of a wall on a ball. The ball strikes and leaves at equal angles $\theta$ relative to the horizontal normal. Assume equal incident and outgoing speeds, $\lvert \mechanical{v}_i\rvert=\lvert \mechanical{v}_f\rvert=\mechanical{v}$.

![[Kyle Kabasares - Newtonian Mechanics - Ball Rebounding from Vertical Wall.png|**Fig. 135** The ball approaches from the upper left and rebounds toward the lower left.]]

Use $\Delta\mechanical{\vec p}=\mechanical{\vec J}=\mechanical{\vec F}_{\mathrm{avg}}\Delta t$. Its component equations are $\mechanical{p}_{fx}-\mechanical{p}_{ix}=\mechanical{F}_{\mathrm{avg},x}\Delta t$ and $\mechanical{p}_{fy}-\mechanical{p}_{iy}=\mechanical{F}_{\mathrm{avg},y}\Delta t$. For the horizontal component,

$$
\mechanical{F}_{\mathrm{avg},x}
=\frac{\mechanical{m}(-\mechanical{v}\cos\theta)-\mechanical{m}(\mechanical{v}\cos\theta)}{\Delta t}
=-\frac{2\mechanical{m}\mechanical{v}\cos\theta}{\Delta t}.
$$

##### Ball rebounding from a wall

The incoming and outgoing vertical components are both $-\mechanical{v}\sin\theta$ because the speed and angle are unchanged. Therefore

$$
\mechanical{F}_{\mathrm{avg},y}\Delta t=\mechanical{m}(-\mechanical{v}_f\sin\theta)-\mechanical{m}(-\mechanical{v}_i\sin\theta)=0.
$$

##### Center of mass

The center of mass and center of gravity coincide under conditions such as a uniform gravitational field. For particle $i$, Newton's second law gives $\mechanical{F}_i=\mechanical{m}_i \mechanical{a}_i$. Summing over particles and using $\mechanical{a}_i=\mathrm{d}^2 \mechanical{x}_i/\mathrm{d}t^2$,

$$
\mechanical{F}_T=\sum_i \mechanical{F}_i=\sum_i \mechanical{m}_i \mechanical{a}_i
=\sum_i \mechanical{m}_i\frac{\mathrm{d}^2 \mechanical{x}_i}{\mathrm{d}t^2}
=\frac{\mathrm{d}^2}{\mathrm{d}t^2}\left(\sum_i \mechanical{m}_i \mechanical{x}_i\right)
=\mechanical{m}_T \mechanical{a}_T.
$$

Equate the total force to $\mechanical{m}_T \mechanical{a}_T$ for a total mass $\mechanical{m}_T=\sum_i \mechanical{m}_i=\mechanical{M}$. Define the representative position by $\mechanical{m}_T\mechanical{x}_T=\sum_i \mechanical{m}_i\mechanical{x}_i$. For point masses,

$$
\mechanical{x}_T=\mechanical{x}_{\mathrm{CM}}=\frac{\sum_i \mechanical{m}_i \mechanical{x}_i}{\mechanical{M}},
\qquad
\mechanical{y}_{\mathrm{CM}}=\frac{\sum_i \mechanical{m}_i \mechanical{y}_i}{\mechanical{M}}.
$$

The center of mass is the mass-weighted average position. The net force accelerates it as though the system's mass were concentrated there. The center of mass may lie outside the material of the object.

##### Three masses at the corners of a right triangle

The masses $\mechanical{m}_1=1\,\unit{kg}$, $\mechanical{m}_2=2\,\unit{kg}$, and $\mechanical{m}_3=3\,\unit{kg}$ are at $(0,0)$, $(4,0)$, and $(4,3)$.

![[Kyle Kabasares - Newtonian Mechanics - Three Masses on a Right Triangle.png|**Fig. 136** Positions of the point masses relative to the origin at the lower left.]]

$$
\mechanical{x}_{\mathrm{CM}}=\frac{(1)(0)+(2)(4)+(3)(4)}{1+2+3}=\frac{10}{3},
\qquad
\mechanical{y}_{\mathrm{CM}}=\frac{(1)(0)+(2)(0)+(3)(3)}{1+2+3}=\frac32.
$$

For the assembly of squares, treat each square as a point mass at its center and use the same formulas.

![[Kyle Kabasares - Newtonian Mechanics - Assembly of Squares for Center of Mass.png|**Fig. 137** Equal square masses in an arrangement with the coordinate origin at the lower left.]]

##### Center of mass of an extended object

Divide the object into small pieces of mass $\Delta \mechanical{m}_i$ at positions $\mechanical{x}_i$. The sum approaches an integral as the pieces become infinitesimal.

![[Kyle Kabasares - Newtonian Mechanics - Extended Object Mass Elements.png|**Fig. 138** A rigid body divided into small mass elements.]]

$$
\mechanical{x}_{\mathrm{CM}}=\lim_{\Delta m_i\to0}\frac{\sum_i \mechanical{x}_i\Delta \mechanical{m}_i}{\mechanical{M}}
=\frac{1}{\mechanical{M}}\int \mechanical{x}\,\mathrm{d}\mechanical{m}.
$$

Use the corresponding expressions for $\mechanical{y}_{\mathrm{CM}}$ and $\mechanical{z}_{\mathrm{CM}}$.

##### Uniform rigid rod

Find the center of mass of a rod of length $\mechanical{L}$ and mass $\mechanical{M}$. Its uniform linear density is $\mechanical{\lambda}=\mechanical{M}/\mechanical{L}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{x}$, so $\mathrm{d}\mechanical{m}=\mechanical{\lambda}\,\mathrm{d}\mechanical{x}$.

![[Kyle Kabasares - Newtonian Mechanics - Mass Element of Uniform Rod.png|**Fig. 139** Rod with an element at distance x from the left end.]]

$$
\mechanical{x}_{\mathrm{CM}}=\frac{1}{\mechanical{M}}\int \mechanical{x}\,\mathrm{d}\mechanical{m}
=\frac{\mechanical{\lambda}}{\mechanical{M}}\int_0^L \mechanical{x}\,\mathrm{d}\mechanical{x}
=\frac{\mechanical{\lambda} \mechanical{L}^2}{2\mechanical{M}}=\frac{\mechanical{L}}{2}.
$$

##### Rod with linearly varying density

Find the center of mass of a rod of length $\mechanical{L}$ and mass $\mechanical{M}$ with linear density $\mechanical{\lambda}=\mechanical{b}\mechanical{x}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{x}$, where $\mechanical{b}$ is constant.

$$
\mechanical{x}_{\mathrm{CM}}=\frac{1}{\mechanical{M}}\int \mechanical{x}\,\mathrm{d}\mechanical{m}
=\frac{\mechanical{b}}{\mechanical{M}}\int_0^L \mechanical{x}^2\,\mathrm{d}\mechanical{x}
=\frac{\mechanical{b}\mechanical{L}^3}{3\mechanical{M}}.
$$

Since $\mechanical{M}=\int_0^L \mechanical{b}\mechanical{x}\,\mathrm{d}\mechanical{x}=\mechanical{b}\mechanical{L}^2/2$, the center of mass is at $\mechanical{x}_{\mathrm{CM}}=2\mechanical{L}/3$.

##### Uniform triangular lamina

The triangle has base $\mechanical{a}$, height $\mechanical{b}$, and uniform surface density $\mechanical{\sigma}=\mechanical{M}/\mechanical{A}$. A vertical strip of width $\mathrm{d}\mechanical{x}$ and height $\mechanical{y}$ has mass $\mathrm{d}\mechanical{m}=\mechanical{\sigma}\,\mathrm{d}\mechanical{A}=\mechanical{\sigma} \mechanical{y}\,\mathrm{d}\mechanical{x}$.

![[Kyle Kabasares - Newtonian Mechanics - Triangular Lamina Mass Elements.png|**Fig. 140** The triangular lamina, the similar triangles, and a vertical strip used for integration.]]

By similar triangles, $\mechanical{x}/\mechanical{y}=\mechanical{a}/\mechanical{b}$ and $\mechanical{y}=(\mechanical{b}/\mechanical{a})\mechanical{x}$. Therefore

$$
\mechanical{x}_{\mathrm{CM}}=\frac{\mechanical{\sigma} \mechanical{b}}{\mechanical{M}\mechanical{a}}\int_0^a \mechanical{x}^2\,\mathrm{d}\mechanical{x}
=\frac{\mechanical{\sigma} \mechanical{a}^2\mechanical{b}}{3\mechanical{M}}.
$$

Using $\mechanical{\sigma}=2\mechanical{M}/(\mechanical{a}\mechanical{b})$ gives $\mechanical{x}_{\mathrm{CM}}=2\mechanical{a}/3$. Similarly, $\mechanical{y}_{\mathrm{CM}}=\mechanical{b}/3$.

##### Center-of-mass motion

Knowing the positions, velocities, and accelerations of the particles at an instant determines those of the center of mass. For constant masses, differentiate $\mechanical{x}_{\mathrm{CM}}=\sum_i \mechanical{m}_i\mechanical{x}_i/\mechanical{M}_T$:

$$
\mechanical{v}_{\mathrm{CM},x}=\frac{\mathrm{d}\mechanical{x}_{\mathrm{CM}}}{\mathrm{d}t}
=\frac{\sum_i \mechanical{m}_i \mechanical{v}_{ix}}{\mechanical{M}_T},
\qquad
\mechanical{a}_{\mathrm{CM},x}=\frac{\sum_i \mechanical{m}_i \mechanical{a}_{ix}}{\mechanical{M}_T}.
$$

## Related material from the same lecture pages

The same lecture pages also contain circular-motion energy problems, a friction problem, and rotational kinematics. They do not use momentum, but they are kept here so that no worked problem is lost. For the theory, see [[03.05 Conservation of Mechanical Energy]] for energy methods, [[07.02 Rigid-Body Kinematics]] for rotation, and [[Work, energy, and mechanical power problems]] and [[Rigid-body rotation, torque, and equilibrium problems]] for more problems from the same course.

##### Pendulum loop and hill crest (Chapter 10 problems)

69. A pendulum of length $\mechanical{L}$ is released from rest at angle $\theta$ to the vertical. A peg shortens the radius of the loop to $\mechanical{r}=\mechanical{L}/3$. Measure height from the bottom of the swing, so $\mechanical{h}_i=\mechanical{L}-\mechanical{L}\cos\theta$ and the top of the smaller loop is at $\mechanical{h}_f=2\mechanical{L}/3$.

![[Kyle Kabasares - Newtonian Mechanics - Pendulum Loop around a Peg.png|**Fig. 141** The initial pendulum position and the smaller loop around the peg.]]

At the threshold for completing the smaller loop, the tension at the top is zero, so $\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{v}_f^2/\mechanical{r}$ and $\mechanical{v}_f=\sqrt{\mechanical{g}\mechanical{L}/3}$. Conservation of energy gives

$$
\mechanical{m}\mechanical{g}(\mechanical{L}-\mechanical{L}\cos\theta)=\mechanical{m}\mechanical{g}\frac{2\mechanical{L}}{3}+\tfrac12\mechanical{m}\frac{\mechanical{g}\mechanical{L}}{3},
\qquad
1-\cos\theta=\tfrac23+\tfrac16.
$$

Thus $\cos\theta=1/6$ and $\theta=\arccos(1/6)\approx80^\circ$.

53(a). A block starts at rest at height $\mechanical{h}$ and reaches a hill crest at height $\mechanical{R}$ with radius of curvature $\mechanical{R}$. At the threshold of losing contact, $\mechanical{N}=0$ at the crest, so $\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{v}^2/\mechanical{R}$ and $\mechanical{v}=\sqrt{\mechanical{g}\mechanical{R}}$.

![[Kyle Kabasares - Newtonian Mechanics - Block Leaving Contact at Hill Crest.png|**Fig. 142** The starting height and the forces at the crest.]]

$$
\mechanical{m}\mechanical{g}\mechanical{h}=\mechanical{m}\mechanical{g}\mechanical{R}+\tfrac12\mechanical{m}(\mechanical{g}\mechanical{R}),\qquad \mechanical{h}=\tfrac32\mechanical{R}.
$$

53(b). With $\mechanical{R}=10\,\unit{m}$, $\mechanical{h}=\tfrac32(10\,\unit{m})=15\,\unit{m}$.

##### Sled at constant speed

A $60\,\unit{kg}$ sled is pulled at constant speed by a $120\,\unit{N}$ force at $40^\circ$ above horizontal. Find the coefficient of kinetic friction.

![[Kyle Kabasares - Newtonian Mechanics - Sled Pulled at Forty Degrees.png|**Fig. 143** The sled, rope tension components, friction, normal force, and weight.]]

$$
\begin{aligned}
\sum \mechanical{F}_y&=\mechanical{N}+\mechanical{T}\sin40^\circ-\mechanical{m}\mechanical{g}=0,\\
\sum \mechanical{F}_x&=\mechanical{T}\cos40^\circ-\mechanical{F}_{\mathrm{k}}=0.
\end{aligned}
$$

Since $\mechanical{F}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{N}$ and $\mechanical{N}=\mechanical{m}\mechanical{g}-\mechanical{T}\sin40^\circ$,

$$
\mechanical{\mu}_{\mathrm{k}}=\frac{\mechanical{T}\cos40^\circ}{\mechanical{m}\mechanical{g}-\mechanical{T}\sin40^\circ}=0.179\approx0.18.
$$

##### Spring launch into a vertical loop

A compressed spring with $\mechanical{k}=300\,\unit{N/m}$ launches a $3\,\unit{kg}$ block toward a vertical loop of radius $\mechanical{R}=2\,\unit{m}$. Assume no friction. Find the compression $\Delta \mechanical{x}$ needed to complete the loop.

![[Kyle Kabasares - Newtonian Mechanics - Spring and Vertical Loop Setup.png|**Fig. 144** Compressed spring, block, and vertical loop.]]

At the top of the loop, $\mechanical{F}_N+\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{v}_f^2/\mechanical{R}$. At the threshold $\mechanical{F}_N=0$ and $\mechanical{v}_f=\sqrt{\mechanical{g}\mechanical{R}}\approx4.4\,\unit{m/s}$.

![[Kyle Kabasares - Newtonian Mechanics - Radial Force at Top of Loop.png|**Fig. 145** At the top, the inward radial direction is downward.]]

Taking $\mechanical{y}_f=2\mechanical{R}$ at the top,

$$
\tfrac12\mechanical{k}(\Delta \mechanical{x})^2=\mechanical{m}\mechanical{g}\mechanical{y}_f+\tfrac12\mechanical{m}\mechanical{v}_f^2,\qquad
\Delta \mechanical{x}=\sqrt{\frac{2(\mechanical{m}\mechanical{g}\mechanical{y}_f+\tfrac12\mechanical{m}\mechanical{v}_f^2)}{\mechanical{k}}}.
$$

The page records $0.96\,\unit{m}$. With $\mechanical{k}=300\,\unit{N/m}$, $\mechanical{m}=3\,\unit{kg}$, and $\mechanical{R}=2\,\unit{m}$, the expression gives about $0.99\,\unit{m}$.

##### Rotational kinematics

For a fixed radius $\mechanical{r}$, arc length and angle in radians are related by $\mechanical{s}=\mechanical{r}\theta$.

![[Kyle Kabasares - Newtonian Mechanics - Arc Length and Angle.png|**Fig. 146** An infinitesimal angle and its corresponding arc length.]]

$$
\mechanical{v}=\frac{\mathrm{d}\mechanical{s}}{\mathrm{d}t}=\mechanical{r}\mechanical{\omega},\qquad
\mechanical{\omega}=\frac{\mathrm{d}\theta}{\mathrm{d}t},\qquad
\mechanical{a}_{\mathrm{t}}=\frac{\mathrm{d}\mechanical{v}}{\mathrm{d}t}=\mechanical{r}\mechanical{\alpha},\qquad
\mechanical{\alpha}=\frac{\mathrm{d}\mechanical{\omega}}{\mathrm{d}t}.
$$

Angular velocity has units of $\unit{rad/s}$ or $\unit{s^{-1}}$, and angular acceleration has units of $\unit{rad/s^2}$ or $\unit{s^{-2}}$. Convert revolutions per minute before using equations in radians. Use the right-hand rule for the direction of $\mechanical{\vec\omega}$.

![[Kyle Kabasares - Newtonian Mechanics - Angular Velocity Right Hand Rule.png|**Fig. 147** Tangential motion and the direction of the angular velocity vector.]]

For constant linear or angular acceleration, the corresponding equations are

$$
\begin{aligned}
\mechanical{v}_f&=\mechanical{v}_0+\mechanical{a}t, & \mechanical{\omega}_f&=\mechanical{\omega}_0+\mechanical{\alpha} t,\\
\mechanical{x}_f&=\mechanical{x}_0+\mechanical{v}_0t+\tfrac12\mechanical{a}t^2, & \theta_f&=\theta_0+\mechanical{\omega}_0t+\tfrac12\mechanical{\alpha} t^2,\\
\mechanical{v}_f^2&=\mechanical{v}_0^2+2\mechanical{a}(\mechanical{x}_f-\mechanical{x}_0), & \mechanical{\omega}_f^2&=\mechanical{\omega}_0^2+2\mechanical{\alpha}(\theta_f-\theta_0).
\end{aligned}
$$

##### Rotational kinematics examples

Points A and B on a rigid disk sweep through the same angle in the same time, so $\mechanical{\omega}_A=\mechanical{\omega}_B$. Point B is farther from the axis, so $\mechanical{s}_A<\mechanical{s}_B$ and $\mechanical{v}_A<\mechanical{v}_B$.

![[Kyle Kabasares - Newtonian Mechanics - Rotating Disk Two Radii.png|**Fig. 148** Two points sweep out different arcs through the same angle.]]

A CD player starts at $33\,\unit{rev/min}$ and takes $20\,\unit{s}$ to stop. Convert the initial speed:

$$
\mechanical{\omega}_0=33\,\unit{rev/min}\,
\frac{2\pi\,\unit{rad}}{1\,\unit{rev}}\,
\frac{1\,\unit{min}}{60\,\unit{s}}
\approx3.46\,\unit{rad/s}.
$$

From $\mechanical{\omega}_f=\mechanical{\omega}_0+\mechanical{\alpha} t$ with $\mechanical{\omega}_f=0$, $\mechanical{\alpha}=-\mechanical{\omega}_0/t=-0.173\,\unit{rad/s^2}$.

A bicycle wheel rotates through $3\pi\,\unit{rad}$ from rest with $\mechanical{\alpha}=30\,\unit{rad/s^2}$. Since $\mechanical{\omega}_f^2=\mechanical{\omega}_0^2+2\mechanical{\alpha}(\theta_f-\theta_0)$, $\mechanical{\omega}_f=\sqrt{2\mechanical{\alpha}\Delta\theta}=23.78\,\unit{rad/s}$.

##### Moment of inertia

Moment of inertia $\mechanical{I}$, also called rotational inertia, measures how difficult it is to give an object angular acceleration $\mechanical{\alpha}$. It plays a role in rotational dynamics analogous to that of mass for linear acceleration. It depends on both the amount of mass and how the mass is arranged relative to the rotation axis.

For three objects of equal mass and radius, the mass is concentrated increasingly toward the center from left to right. The first has the largest moment of inertia.

![[Kyle Kabasares - Newtonian Mechanics - Comparing Three Moments of Inertia.png|**Fig. 149** Three mass distributions with the same outer radius and total mass.]]

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{a}$, $\mechanical{a}_{\mathrm{t}}$ | $\unit{m/s^2}$ | Acceleration | Rate of change of velocity, and its tangential component on a circle. |
| $\mechanical{v}$ | $\unit{m/s}$ | Velocity | Rate of change of position. |
| $t$, $\Delta t$ | $\unit{s}$ | Time and elapsed time | The time coordinate and the duration of a collision or stop. |
| $\mechanical{m}$, $\mechanical{M}$, $\mechanical{m}_T$, $\mechanical{M}_T$ | $\unit{kg}$ | Mass | Mass of one body, and the total mass of a system. |
| $\mechanical{\vec p}$ | $\unit{kg\,m/s}$ | Linear momentum | Product of mass and velocity. |
| $\mechanical{\vec J}$ | $\unit{N\,s}$ | Impulse | Time integral of the net force, equal to the momentum change. |
| $\mechanical{\vec F}$, $\mechanical{F}_{\mathrm{avg}}$, $\mechanical{F}_{\max}$, $\mechanical{F}_{\mathrm{bag}}$ | $\unit{N}$ | Force | A force, its time average over a collision, its peak value, and the push of the airbag. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | Energy of motion, conserved in an elastic collision. |
| $\mechanical{g}$ | $\unit{m/s^2}$ | Gravitational acceleration | The acceleration that sets the weight of a body. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$, $\mechanical{x}_{\mathrm{CM}}$ | $\unit{m}$ | Position | Coordinates of a particle or mass element, and of the center of mass. |
| $\mechanical{L}$, $\mechanical{a}$, $\mechanical{b}$ | $\unit{m}$ | Lengths | Rod or pendulum length, and the base and height of the triangular lamina. |
| $\mechanical{A}$ | $\unit{m^2}$ | Area | Area of the lamina. |
| $\mechanical{\lambda}$ | $\unit{kg/m}$ | Linear mass density | Mass per unit length of a rod. |
| $\mechanical{b}$ | $\unit{kg/m^2}$ | Density gradient | Constant in the linear density $\mechanical{\lambda}=\mechanical{b}\mechanical{x}$ of the nonuniform rod. |
| $\mechanical{\sigma}$ | $\unit{kg/m^2}$ | Surface mass density | Mass per unit area of a lamina. |
| $\mechanical{h}$, $\mechanical{R}$, $\mechanical{r}$ | $\unit{m}$ | Height and radius | Release height, radius of a loop or hill crest, and radius of a circular path. |
| $\mechanical{N}$, $\mechanical{F}_N$ | $\unit{N}$ | Normal force | Contact force perpendicular to a surface. |
| $\mechanical{T}$ | $\unit{N}$ | Tension | Pull of the rope on the sled. |
| $\mechanical{\mu}_{\mathrm{k}}$ | 1 | Coefficient of kinetic friction | Ratio of the kinetic friction force to the normal force. |
| $\mechanical{k}$ | $\unit{N/m}$ | Spring constant | Force per unit compression of the launch spring. |
| $\mechanical{s}$ | $\unit{m}$ | Arc length | Distance along a circular path. |
| $\theta$, $\phi$ | $\unit{rad}$ | Angles | Release angle, collision angles, and angular position. |
| $\mechanical{\omega}$ | $\unit{rad/s}$ | Angular velocity | Rate of change of angular position. |
| $\mechanical{\alpha}$ | $\unit{rad/s^2}$ | Angular acceleration | Rate of change of angular velocity. |

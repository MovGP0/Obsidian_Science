---
title: "Work, energy, and mechanical power problems"
---

> [!TLDR]
> Work is the integral of force along the displacement, and the net work equals the change in kinetic energy. Conservative forces go into potential energy, and the remaining nonconservative work changes the mechanical energy, which solves problems with springs, ramps, pulleys, and friction.

## Worked lecture material

##### Concept of work

Pushing on a stationary brick wall does zero mechanical work on the wall because its displacement is zero. In general, work is

$$
\energy{W}=\int_{\vec s_i}^{\vec s_f}\mechanical{\vec F}\cdot\mathrm{d}\mechanical{\vec s},
$$

where $\mechanical{\vec F}$ is the force and $\mathrm{d}\mechanical{\vec s}$ is an infinitesimal displacement. For a constant force vector,

$$
\energy{W}=\mechanical{\vec F}\cdot\int_{\vec s_i}^{\vec s_f}\mathrm{d}\mechanical{\vec s}
=\mechanical{\vec F}\cdot\Delta\mechanical{\vec s}
=\mechanical{F}\Delta \mechanical{s}\cos\mechanical{\theta}=\Delta \mechanical{s}(\mechanical{F}\cos\mechanical{\theta}).
$$

Work is measured in joules, with $1\,\unit{J}=1\,\unit{N\,m}$. The component $\mechanical{F}\cos\mechanical{\theta}$ along the motion contributes to the work.

![[Kyle Kabasares - Newtonian Mechanics - Force Component Doing Work.png|**Fig. 87** An angled applied force and its component along the displacement.]]

For a force perpendicular to the path, $\cos90^\circ=0$ and $\energy{W}=0\,\unit{J}$.

![[Kyle Kabasares - Newtonian Mechanics - Perpendicular Force Does Zero Work.png|**Fig. 88** A vertical force on a block moving horizontally at constant velocity.]]

##### Work by a constant force

The same block travels $5\,\unit{m}$ horizontally with a $10\,\unit{N}$ force applied in the direction of motion.

$$
\energy{W}=\mechanical{F}\Delta \mechanical{s}\cos\mechanical{\theta}=(10)(5)\cos0^\circ\,\unit{J}=50\,\unit{J}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Horizontal Force Doing Work.png|**Fig. 89** The force and displacement point in the same direction.]]

If the $10\,\unit{N}$ force is instead applied at $30^\circ$ above horizontal,

$$
\energy{W}=(10)(5)\cos30^\circ\,\unit{J}=25\sqrt{3}\,\unit{J}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Thirty Degree Force Doing Work.png|**Fig. 90** The applied force makes a 30° angle with the displacement.]]

##### Work by a varying force

In one dimension, $\energy{W}=\int \mechanical{F}_x\,\mathrm{d}\mechanical{x}$. Work is the signed area under the force-versus-position graph. One may also represent the force by a function $\mechanical{F}(\mechanical{x})$, as for a spring. For the spring force $\mechanical{F}=\mechanical{k}\mechanical{x}$ that you apply to stretch a spring, the graph is a straight line, and the area is a triangle.

```graph
bounds: [-0.0045, 18.5, 0.0375, -2.6]
height: 380
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, 0], [0.03, 0], [0.03, 15]], att: {fixed: true, fillColor: '#7c3aed', fillOpacity: 0.25, borders: {strokeColor: '#7c3aed', strokeWidth: 0}, vertices: {visible: false}}},
  {type: functiongraph, def: [f:500*x, 0, 0.033], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: line, def: [[0.03, 0], [0.03, 15]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 15], [0.03, 15]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: point, def: [0.03, 15], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2563eb', strokeColor: '#2563eb'}},
  {type: text, def: [0.0205, 5, 'W = ½ k x² = 0.225 J'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', strokeColor: '#5b21b6'}},
  {type: text, def: [0.0285, 16.2, '(0.03 m, 15 N)'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom'}},
  {type: text, def: [0.012, 9.5, 'F = kx'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'bottom', strokeColor: '#2563eb'}},
  {type: text, def: [0.0372, -0.6, 'x (m)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.0006, 18.2, 'F (N)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 91** The force $\mechanical{F}=\mechanical{k}\mechanical{x}$ needed to stretch a spring with $\mechanical{k}=\quantity{500}{N/m}$. The shaded triangle under the line from $\mechanical{x}=0$ to $\quantity{0.03}{m}$ has the area $\tfrac12(\quantity{0.03}{m})(\quantity{15}{N})=\quantity{0.225}{J}$. This is the work calculated in [[#Spring work and spring constant|the spring example]].

##### Hooke's law

The change in force exerted by a spring is

$$
\Delta\mechanical{F}=-\mechanical{k}\Delta\mechanical{x}.
$$

Choose $\mechanical{x}_0=0$ at equilibrium, where $\mechanical{F}_0=0$, to obtain $\mechanical{F}_{\mathrm{spring}}=-\mechanical{k}\mechanical{x}$. Stretching or compressing the spring farther takes more force. The spring constant $\mechanical{k}$ has units of $\unit{N/m}$. A large $\mechanical{k}$ gives a stiff spring and a small $\mechanical{k}$ gives a soft spring. The negative sign indicates a restoring force opposing the displacement.

To balance the spring force, apply $\mechanical{F}_{\mathrm{applied}}=-\mechanical{F}_{\mathrm{spring}}=\mechanical{k}\mechanical{x}$.

![[Kyle Kabasares - Newtonian Mechanics - Applied and Restoring Spring Forces.png|**Fig. 92** The applied force stretches the spring and the spring pulls in the opposite direction.]]

The work we do on the spring is

$$
\energy{W}_{\mathrm{s}}=\int_{\mechanical{x}_i}^{\mechanical{x}_f}\mechanical{F}_{\mathrm{applied}}\,\mathrm{d}\mechanical{x}
=\int_{\mechanical{x}_i}^{\mechanical{x}_f}\mechanical{k}\mechanical{x}\,\mathrm{d}\mechanical{x}
=\mechanical{k}\left[\frac{\mechanical{x}_f^2}{2}-\frac{\mechanical{x}_i^2}{2}\right]
=\tfrac12\mechanical{k}\mechanical{x}_f^2-\tfrac12\mechanical{k}\mechanical{x}_i^2.
$$

The spring constant $\mechanical{k}$ stays fixed, while $\mechanical{F}_{\mathrm{applied}}=\mechanical{k}\mechanical{x}$ varies with $\mechanical{x}$.

##### Spring work and spring constant

To stretch a spring of stiffness $\mechanical{k}=500\,\unit{N/m}$ by $3\,\unit{cm}$ from equilibrium, the required work is

$$
\energy{W}=\tfrac12\mechanical{k}\mechanical{x}_f^2-\tfrac12\mechanical{k}\mechanical{x}_0^2
=\tfrac12(500)(0.03)^2\,\unit{J}=0.225\,\unit{J}.
$$

The spring potential energy is $\energy{U}_{\mathrm{s}}=\tfrac12\mechanical{k}\mechanical{x}^2$. The textbook uses the symbol $\energy{U}$. The result agrees with the triangle area in Fig. 91.

A $5\,\unit{kg}$ mass attached to a vertical spring slowly stretches it by $\Delta \mechanical{y}=0.2\,\unit{m}$. At equilibrium, $\lvert \mechanical{F}_{\mathrm{s}}\rvert=\mechanical{k}\Delta \mechanical{y}$ balances $\mechanical{m}\mechanical{g}$.

![[Kyle Kabasares - Newtonian Mechanics - Spring Stretched by Five Kilograms.png|**Fig. 93** Unloaded spring and spring extended by the hanging mass.]]

$$
\mechanical{k}=\frac{\mechanical{m}\mechanical{g}}{\Delta \mechanical{y}}=\frac{(5)(9.8)}{0.2}\,\unit{N/m}=245\,\unit{N/m}.
$$

##### Kinetic energy

Kinetic energy is the energy of motion. To obtain its expression, calculate the work done in accelerating an object from $\mechanical{v}_0$ to $\mechanical{v}_f$ by a constant net force along the displacement.

![[Kyle Kabasares - Newtonian Mechanics - Work Accelerating a Block.png|**Fig. 94** Initial and final speeds and the displacement under a constant force.]]

$$
\energy{W}=\mechanical{F}\Delta \mechanical{x}=\mechanical{m}\mechanical{a}\Delta \mechanical{x},\qquad
\mechanical{v}_f^2=\mechanical{v}_0^2+2\mechanical{a}\Delta \mechanical{x}.
$$

$$
\energy{W}_{\mathrm{net}}=\Delta\energy{K}
=\mechanical{m}\frac{\mechanical{v}_f^2-\mechanical{v}_0^2}{2\Delta \mechanical{x}}\Delta \mechanical{x}
=\tfrac12\mechanical{m}\mechanical{v}_f^2-\tfrac12\mechanical{m}\mechanical{v}_0^2.
$$

##### Work–energy theorem

Kinetic energy is a scalar. The net work equals the change in kinetic energy:

$$
\energy{W}_{\mathrm{net}}=\energy{K}_f-\energy{K}_i=\Delta\energy{K}.
$$

For a constant net force, $\energy{W}_{\mathrm{net}}=\mechanical{\vec F}_{\mathrm{net}}\cdot\Delta\mechanical{\vec s}$.

##### Block pulled on a frictionless surface

A $12\,\unit{N}$ force pulls a $6\,\unit{kg}$ block through $3\,\unit{m}$ from rest. Since the force and displacement are parallel, $\mechanical{F}\Delta \mechanical{x}=\tfrac12\mechanical{m}\mechanical{v}_f^2$ and

$$
\mechanical{v}_f=\sqrt{\frac{2\mechanical{F}\Delta \mechanical{x}}{\mechanical{m}}}
=\sqrt{\frac{2(12\,\unit{N})(3\,\unit{m})}{6\,\unit{kg}}}
=3.46\,\unit{m/s}.
$$

##### Same block with friction

Let $\mechanical{\mu}_{\mathrm{k}}=0.15$. Find the work done by the pull and kinetic friction, and the final speed.

![[Kyle Kabasares - Newtonian Mechanics - Friction Doing Negative Work.png|**Fig. 95** Kinetic friction acts opposite the block's displacement.]]

$$
\begin{aligned}
\energy{W}_F&=\mechanical{F}\Delta \mechanical{x}\cos0^\circ=36\,\unit{J},\\
\energy{W}_{f_{\mathrm{k}}}&=\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\Delta \mechanical{x}\cos180^\circ
=-(0.15)(6)(9.8)(3)\,\unit{J}=-26.46\,\unit{J},\\
\energy{W}_{\mathrm{net}}&=36\,\unit{J}-26.46\,\unit{J}=9.54\,\unit{J}
=\tfrac12\mechanical{m}\mechanical{v}_f^2.
\end{aligned}
$$

The final speed is $\mechanical{v}_f=1.78\,\unit{m/s}$. Friction reduces the final kinetic energy by converting some of the mechanical energy into thermal energy and other forms.

##### Power

Power is the rate of doing work or expending energy. The average over an interval and the instantaneous value are

$$
\energy{P}_{\mathrm{avg}}=\frac{\energy{W}}{\Delta t},
\qquad
\energy{P}=\lim_{\Delta t\to0}\frac{\energy{W}}{\Delta t}
=\frac{\mathrm{d}\energy{W}}{\mathrm{d}t}.
$$

Dividing $\energy{W}=\mechanical{F}\Delta \mechanical{s}\cos\mechanical{\theta}$ by the time interval and taking the instantaneous limit gives

$$
\energy{P}=\mechanical{\vec F}\cdot\mechanical{\vec v}
=\mechanical{F}\mechanical{v}\cos\mechanical{\theta}.
$$

##### Elevator motor

An elevator of mass $1{,}000\,\unit{kg}$ moves upward at a constant $2\,\unit{m/s}$. Find the power delivered by the motor.

![[Kyle Kabasares - Newtonian Mechanics - Motor Lifting an Elevator.png|**Fig. 96** Tension and weight on the elevator.]]

$$
\sum \mechanical{F}_y=\mechanical{T}-\mechanical{m}\mechanical{g}=0,\qquad \mechanical{T}=\mechanical{m}\mechanical{g},
\qquad
\energy{P}=\mechanical{T}\mechanical{v}=(1{,}000)(9.8)(2)\,\unit{W}=19{,}600\,\unit{W}.
$$

Force times speed gives watts.

##### Motion down a frictionless 10° slope

The drawing shows a person moving at $2.1\,\unit{m/s}$ on a horizontal surface before reaching a frictionless $10^\circ$ slope. The final speed shown is $20\,\unit{m/s}$ along the slope. In horizontal and downward vertical components,

$$
\mechanical{v}_{fx}=20\cos10^\circ\,\unit{m/s}\approx19.7\,\unit{m/s},
\qquad
\mechanical{v}_{fy}=20\sin10^\circ\,\unit{m/s}\approx3.47\,\unit{m/s}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Frictionless Ten Degree Slope.png|**Fig. 97** The initial motion, forces on the slope, and final velocity components.]]

In the force calculation the $\mechanical{x}$ axis lies along the slope. Then $\sum \mechanical{F}_x=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}=\mechanical{m}\mechanical{a}_x$, so $\mechanical{a}_x=\mechanical{g}\sin10^\circ\approx1.7\,\unit{m/s^2}$. A tentative time of $10.4\,\unit{s}$ is recorded for the motion on the slope. For distances along the slope, use

$$
\mechanical{v}_f^2=\mechanical{v}_0^2+2\mechanical{a}(\mechanical{x}_f-\mechanical{x}_0),\qquad
\mechanical{x}_f=\frac{\mechanical{v}_f^2-\mechanical{v}_0^2}{2\mechanical{a}}\quad(\mechanical{x}_0=0).
$$

Use speeds and acceleration measured along the same axis in this last equation.

A $3\,\unit{kg}$ box is given an initial velocity up a $30^\circ$ incline, where $\mechanical{\mu}_{\mathrm{k}}=0.15$. Find the distance it travels before coming to rest.

![[Kyle Kabasares - Newtonian Mechanics - Work Stopping a Box on an Incline.png|**Fig. 98** Kinetic friction and the component of weight along the incline oppose the uphill motion.]]

Only force components along the displacement do work. Gravity contributes through $\mechanical{m}\mechanical{g}\sin\mechanical{\theta}$ and kinetic friction through $\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\cos\mechanical{\theta}$. Both point at $180^\circ$ to the displacement.

$$
\energy{W}_{\mathrm{net}}=\energy{W}_g+\energy{W}_{f_{\mathrm{k}}}
=-\mechanical{m}\mechanical{g}\sin\mechanical{\theta}\,\Delta \mechanical{x}-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\cos\mechanical{\theta}\,\Delta \mechanical{x}
=\energy{K}_f-\energy{K}_i=-\tfrac12\mechanical{m}\mechanical{v}_0^2.
$$

$$
\Delta \mechanical{x}=\frac{\mechanical{v}_0^2}{2\mechanical{g}(\sin\mechanical{\theta}+\mechanical{\mu}_{\mathrm{k}}\cos\mechanical{\theta})}.
$$

The initial speed is not given. The recorded distance of $2.03\,\unit{m}$ corresponds to $\mechanical{v}_0\approx5\,\unit{m/s}$. Check: $\sin30^\circ+0.15\cos30^\circ=0.630$, and $(5)^2/[2(9.8)(0.630)]\,\unit{m}=2.03\,\unit{m}$.

##### Work done by gravity during lifting

![[Kyle Kabasares - Newtonian Mechanics - Lifting against Gravity.png|**Fig. 99** An object lifted from its initial height to a higher final position.]]

$$
\energy{W}_g=\mechanical{m}\mechanical{g}(\mechanical{y}_f-\mechanical{y}_i)\cos180^\circ=-\mechanical{m}\mechanical{g}\mechanical{y}_f+\mechanical{m}\mechanical{g}\mechanical{y}_i.
$$

When $\mechanical{y}_f>\mechanical{y}_i$, gravity does negative work. Define gravitational potential energy $\energy{U}_g=\mechanical{m}\mechanical{g}\mechanical{y}$. Potential energy is energy associated with position in the gravitational field. Potential energy, kinetic energy, and work all have units of joules.

##### Conservative and nonconservative forces

The work by a conservative force depends only on the endpoints. Gravity is an example. The work by a nonconservative force can depend on the path, as with friction. The two potential energies in this note are the spring potential energy $\tfrac12\mechanical{k}\mechanical{x}^2$ and the gravitational potential energy $\mechanical{m}\mechanical{g}\mechanical{h}$.

##### Conservation of energy

Energy can transform between different forms. The total energy of an isolated system is conserved. When mechanical energy is conserved,

$$
\energy{E}_{\mathrm{mech}}=\energy{K}+\energy{U}=\mathrm{constant},
\qquad
\energy{K}_i+\energy{U}_i=\energy{K}_f+\energy{U}_f.
$$

##### Dropped ball

A $1\,\unit{kg}$ ball is dropped from rest at $\mechanical{y}_i=5\,\unit{m}$. Find the velocity at $\mechanical{y}_f=2\,\unit{m}$.

$$
\tfrac12\mechanical{m}\mechanical{v}_i^2+\mechanical{m}\mechanical{g}\mechanical{y}_i=\tfrac12\mechanical{m}\mechanical{v}_f^2+\mechanical{m}\mechanical{g}\mechanical{y}_f,
\qquad
\tfrac12\mechanical{v}_f^2=\mechanical{g}(\mechanical{y}_i-\mechanical{y}_f).
$$

With upward positive, $\mechanical{v}_f=-\sqrt{2\mechanical{g}(\mechanical{y}_i-\mechanical{y}_f)}=-7.67\,\unit{m/s}$.

##### Pendulum speed at the bottom

A $0.5\,\unit{kg}$ pendulum of length $\mechanical{L}$ swings from an initial angle of $20^\circ$. Set $\mechanical{y}_f=0$ at the bottom and take $\mechanical{v}_i=0$ at the turning point. The starting height is $\mechanical{y}_i=\mechanical{L}-\mechanical{L}\cos\mechanical{\theta}$.

![[Kyle Kabasares - Newtonian Mechanics - Pendulum Height and Swing.png|**Fig. 100** The vertical distance from the release point to the bottom of the swing.]]

$$
\energy{K}_i+\energy{U}_i=\energy{K}_f+\energy{U}_f,
\qquad
\mechanical{m}\mechanical{g}(\mechanical{L}-\mechanical{L}\cos\mechanical{\theta})=\tfrac12\mechanical{m}\mechanical{v}_f^2,
\qquad
\mechanical{v}_f=\sqrt{2\mechanical{g}(\mechanical{L}-\mechanical{L}\cos\mechanical{\theta})}.
$$

##### Frictionless incline

A block of mass $\mechanical{m}$ starts from rest and slides down a frictionless incline. Its initial and final heights are $\mechanical{y}_i$ and $\mechanical{y}_f$, with an arbitrary height origin.

![[Kyle Kabasares - Newtonian Mechanics - Energy on a Frictionless Incline.png|**Fig. 101** Heights used to find the speed at the bottom.]]

$$
\mechanical{m}\mechanical{g}\mechanical{y}_i=\tfrac12\mechanical{m}\mechanical{v}_f^2+\mechanical{m}\mechanical{g}\mechanical{y}_f
\quad\Longrightarrow\quad \mechanical{v}_f=\sqrt{2\mechanical{g}(\mechanical{y}_i-\mechanical{y}_f)}.
$$

##### Work by a nonconservative force

For friction or other nonconservative forces, use $\energy{W}_{\mathrm{nc}}=\Delta \energy{K}+\Delta \energy{U}=\energy{E}_f-\energy{E}_i$, with changes measured as final minus initial.

Why does $\Delta \energy{U}$ appear on the same side as $\Delta \energy{K}$? Start from the work–energy theorem, $\energy{W}_{\mathrm{net}}=\Delta \energy{K}$. Split the net work into the conservative part and the rest, $\energy{W}_{\mathrm{net}}=\energy{W}_{\mathrm{c}}+\energy{W}_{\mathrm{nc}}$. The conservative work is already counted as potential energy, $\energy{W}_{\mathrm{c}}=-\Delta \energy{U}$. Thus $\energy{W}_{\mathrm{nc}}-\Delta \energy{U}=\Delta \energy{K}$, which is the equation above. Do not count gravity or a spring twice: put it either in $\energy{U}$ or in $\energy{W}$, not in both.

> [!note]
> Procedure: identify all forces → put each conservative force (gravity, spring) into $\energy{U}$ → put all other forces (friction, applied pushes) into $\energy{W}_{\mathrm{nc}}$ → write $\energy{W}_{\mathrm{nc}}=\Delta \energy{K}+\Delta \energy{U}$.

A block slides on a rough surface and hits a spring. Given $\Delta \mechanical{x},\mechanical{k},\mechanical{m},\mechanical{\mu}_{\mathrm{k}}$, find the initial speed $\mechanical{v}_0$ when the spring reaches maximum compression $\Delta \mechanical{x}$ at $\mechanical{v}_f=0$.

![[Kyle Kabasares - Newtonian Mechanics - Spring Compression on a Rough Surface.png|**Fig. 102** The block just before contact and at maximum spring compression.]]

$$
(\energy{K}_f-\energy{K}_i)+(\energy{U}_f-\energy{U}_i)=\energy{W}_{\mathrm{nc}},
\qquad
-\tfrac12\mechanical{m}\mechanical{v}_0^2+\tfrac12\mechanical{k}(\Delta \mechanical{x})^2
=\mechanical{f}_{\mathrm{k}}\Delta \mechanical{x}\cos180^\circ
=-\mechanical{f}_{\mathrm{k}}\Delta \mechanical{x}.
$$

##### Spring compression on a rough surface

Since $\mechanical{N}=\mechanical{m}\mechanical{g}$, the energy equation is $-\tfrac12\mechanical{m}\mechanical{v}_0^2+\tfrac12\mechanical{k}(\Delta \mechanical{x})^2=-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\Delta \mechanical{x}$. It gives the speed at first contact:

$$
\mechanical{v}_0=\sqrt{\frac{2[\tfrac12\mechanical{k}(\Delta \mechanical{x})^2+\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\Delta \mechanical{x}]}{\mechanical{m}}}.
$$

The speed $\mechanical{v}_f=0$ applies at maximum compression, not at first contact.

##### Force and potential energy

The work by a conservative force is $\energy{W}_{\mathrm{c}}=-\Delta\energy{U}=-(\energy{U}_f-\energy{U}_i)$. If a falling ball goes from $5\,\unit{J}$ to $2\,\unit{J}$ of potential energy, $\Delta \energy{U}=-3\,\unit{J}$ and gravity does $+3\,\unit{J}$ of work. For a ball moving upward from $2\,\unit{J}$ to $5\,\unit{J}$, gravity does $-3\,\unit{J}$ of work.

From $\energy{W}_{\mathrm{c}}=\int\mechanical{\vec F}\cdot\mathrm{d}\mechanical{\vec s}=-\Delta \energy{U}$, the differential relation in one dimension is

$$
\mechanical{F}_x\,\mathrm{d}\mechanical{x}=-\mathrm{d}\energy{U},
\qquad
\mechanical{F}_x=-\frac{\mathrm{d}\energy{U}}{\mathrm{d}\mechanical{x}}
\approx-\frac{\Delta \energy{U}}{\Delta \mechanical{x}}
$$

for a small finite interval. At point a, the slope is negative and the force pushes right. At point b, the slope is positive and the force pushes left. The force always points toward lower potential energy, so a potential minimum is a stable equilibrium.

![[Kyle Kabasares - Newtonian Mechanics - Force from Potential Energy Slope.png|**Fig. 103** Slopes on opposite sides of a potential-energy minimum.]]

##### Block launched vertically by a spring

Find the maximum height using conservation of energy. The block starts from rest with the spring compressed by $\mechanical{x}$ and has zero speed again at its highest point. Measuring $\mechanical{h}$ from the initial position gives

$$
\energy{U}_i+\energy{K}_i=\energy{U}_f+\energy{K}_f,\qquad
\tfrac12\mechanical{k}\mechanical{x}^2=\mechanical{m}\mechanical{g}\mechanical{h},\qquad
\mechanical{h}=\frac{\mechanical{k}\mechanical{x}^2}{2\mechanical{m}\mechanical{g}}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Spring Launch Maximum Height.png|**Fig. 104** Block on the compressed spring and at maximum height.]]

##### Pulley with the incline mass sliding downhill

Take positive directions downhill for $\mechanical{m}_1$ and upward for the hanging mass $\mechanical{m}_2$. Kinetic friction on $\mechanical{m}_1$ points uphill.

![[Kyle Kabasares - Newtonian Mechanics - Downhill Pulley and Friction.png|**Fig. 105** The pulley and individual force diagrams.]]

$$
\mechanical{T}-\mechanical{m}_2\mechanical{g}=\mechanical{m}_2\mechanical{a},\qquad
\mechanical{N}-\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}=0,
\qquad
\mechanical{m}_1\mechanical{g}\sin\mechanical{\theta}-\mechanical{T}-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}=\mechanical{m}_1\mechanical{a}.
$$

##### Conservation of energy and nonconservative work

Use $\energy{K}_i+\energy{U}_i=\energy{K}_f+\energy{U}_f$ when nonconservative work is zero. Otherwise use $\energy{W}_{\mathrm{nc}}=\Delta \energy{K}+\Delta \energy{U}$, as for a block compressing a spring while moving on a rough surface.

![[Kyle Kabasares - Newtonian Mechanics - Spring Block Nonconservative Work.png|**Fig. 106** Before and after compression on the rough surface.]]

A block starts at rest at the top of a rough incline. Set $\mechanical{y}_f=0$, with $\mechanical{y}_i=\Delta \mechanical{s}\sin\mechanical{\theta}$. To find the final speed, first use $\mechanical{N}-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0$, then apply the energy equation.

![[Kyle Kabasares - Newtonian Mechanics - Rough Incline Energy Geometry.png|**Fig. 107** Vertical drop and distance along the rough slope.]]

$$
\energy{W}_{\mathrm{nc}}=\mechanical{f}_{\mathrm{k}}\Delta \mechanical{s}\cos180^\circ
=-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\cos\mechanical{\theta}\,\Delta \mechanical{s}
=\tfrac12\mechanical{m}\mechanical{v}_f^2-\mechanical{m}\mechanical{g}\Delta \mechanical{s}\sin\mechanical{\theta}.
$$

##### Email problem

Find the final speed as mass $\mechanical{m}_2$ slides a distance $\Delta \mechanical{s}$ down an incline of angle $\mechanical{\theta}$, raising the hanging mass $\mechanical{m}_1$. Assume both start from rest.

![[Kyle Kabasares - Newtonian Mechanics - Exam Review Rough Pulley.png|**Fig. 108** The incline and rope, the hanging mass, and the forces on the sliding mass.]]

With downhill positive on the slope and upward positive for the hanging mass,

$$
\begin{aligned}
\sum \mechanical{F}_{m_1,y}&=\mechanical{T}-\mechanical{m}_1\mechanical{g}=\mechanical{m}_1\mechanical{a},\\
\sum \mechanical{F}_{m_2,y}&=\mechanical{F}_N-\mechanical{m}_2\mechanical{g}\cos\mechanical{\theta}=0,\\
\sum \mechanical{F}_{m_2,x}&=\mechanical{m}_2\mechanical{g}\sin\mechanical{\theta}-\mechanical{T}-\mechanical{f}_{\mathrm{k}}=\mechanical{m}_2\mechanical{a}_x.
\end{aligned}
$$

The vertical drop of $\mechanical{m}_2$ follows from the triangle with hypotenuse $\Delta \mechanical{s}$, vertical side $\Delta \mechanical{s}\sin\mechanical{\theta}$, and horizontal side $\Delta \mechanical{s}\cos\mechanical{\theta}$.

![[Kyle Kabasares - Newtonian Mechanics - Exam Review Displacement Triangle.png|**Fig. 109** Vertical and horizontal components of the distance along the slope.]]

The energy calculation uses $\energy{W}_{\mathrm{nc}}=\Delta \energy{K}+\Delta \energy{U}$. Set the zero of height at the initial position of $\mechanical{m}_1$ and the final position of $\mechanical{m}_2$:

$$
\energy{W}_{\mathrm{nc}}=\tfrac12(\mechanical{m}_1+\mechanical{m}_2)\mechanical{v}_f^2+\mechanical{m}_1\mechanical{g}\mechanical{y}_{1f}-\mechanical{m}_2\mechanical{g}\mechanical{y}_{2i}.
$$

The hanging mass rises by the full rope displacement $\Delta \mechanical{s}$, while the incline mass drops only by $\Delta \mechanical{s}\sin\mechanical{\theta}$. With these distances the equation is

$$
-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_2\mechanical{g}\cos\mechanical{\theta}\,\Delta \mechanical{s}
=\tfrac12(\mechanical{m}_1+\mechanical{m}_2)\mechanical{v}_f^2+\mechanical{m}_1\mechanical{g}\Delta \mechanical{s}-\mechanical{m}_2\mechanical{g}\Delta \mechanical{s}\sin\mechanical{\theta}.
$$

Solve for the final speed:

$$
\mechanical{v}_f=\sqrt{\frac{2\mechanical{g}\Delta \mechanical{s}\,(\mechanical{m}_2\sin\mechanical{\theta}-\mechanical{m}_1-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_2\cos\mechanical{\theta})}{\mechanical{m}_1+\mechanical{m}_2}}.
$$

**Check.** The speed is real only if $\mechanical{m}_2\sin\mechanical{\theta}>\mechanical{m}_1+\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_2\cos\mechanical{\theta}$. The downhill component of the weight of $\mechanical{m}_2$ must be larger than the weight of $\mechanical{m}_1$ plus the kinetic friction. Otherwise the assumed motion does not occur. The same condition makes the acceleration $\mechanical{a}$ from the force equations positive, because $\mechanical{v}_f^2=2\mechanical{a}\Delta \mechanical{s}$.

## Appendix: kinematics and force problems

The problems below come from the same course pages. They use kinematics or force balances, not work and energy. The force problems match [[Newton’s laws, friction, and drag problems]], and the projectile problems match [[Kinematics, projectiles, and circular motion problems]].

##### Discussion problems: forces on blocks and inclines

1(a–b). An applied force $\mechanical{F}$ pulls a $1.5\,\unit{kg}$ block at $30^\circ$ above horizontal. The vertical acceleration is $0\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Discussion Angled Pull.png|**Fig. 110** The applied force components, normal force, weight, and friction.]]

1(c). Use $\sum \mechanical{F}_y=\mechanical{F}_N+\mechanical{F}\sin30^\circ-\mechanical{m}\mechanical{g}=0$, so $\mechanical{F}_N=\mechanical{m}\mechanical{g}-\mechanical{F}\sin30^\circ=[(1.5)(9.8)-(3.8)\sin30^\circ]\,\unit{N}=12.8\,\unit{N}$.

1(d). The kinetic friction is $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}_N=1.28\,\unit{N}$. Horizontally,

$$
\mechanical{F}\cos30^\circ-\mechanical{f}_{\mathrm{k}}=\mechanical{m}\mechanical{a}_x,
\qquad
\mechanical{a}_x=\frac{3.8\cos30^\circ-1.28}{1.5}\,\unit{m/s^2}
\approx1.3\,\unit{m/s^2}.
$$

2. The block starts to slide down the incline when $\mechanical{m}\mechanical{g}\sin\mechanical{\theta}$ exceeds the maximum static friction $\mechanical{\mu}_{\mathrm{s}}\mechanical{F}_N$.

![[Kyle Kabasares - Newtonian Mechanics - Threshold of Sliding on Incline.png|**Fig. 111** The normal force, uphill static friction, and weight resolved along the incline.]]

$$
\sum \mechanical{F}_x=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{f}_{\mathrm{s}}=\mechanical{m}\mechanical{a}_x,
\qquad
\sum \mechanical{F}_y=\mechanical{F}_N-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0.
$$

Using the limiting value $\mechanical{f}_{\mathrm{s}}=\mechanical{\mu}_{\mathrm{s}}\mechanical{m}\mechanical{g}\cos\mechanical{\theta}$, this rearranges to $\mechanical{a}_x/\mechanical{g}=\sin\mechanical{\theta}-\mechanical{\mu}_{\mathrm{s}}\cos\mechanical{\theta}$ and $\sin\mechanical{\theta}=\mechanical{a}_x/\mechanical{g}+\mechanical{\mu}_{\mathrm{s}}\cos\mechanical{\theta}$. At the threshold, $\mechanical{a}_x=0$ and $\tan\mechanical{\theta}=\mechanical{\mu}_{\mathrm{s}}$.

3. A block of mass $\mechanical{M}$ slides down an incline and is connected by a rope over a pulley to a hanging mass $\mechanical{m}$. Take positive directions up the incline for $\mechanical{M}$ and down for $\mechanical{m}$. The friction force $\mechanical{f}$ on $\mechanical{M}$ points uphill.

![[Kyle Kabasares - Newtonian Mechanics - Discussion Pulley with Uphill Friction.png|**Fig. 112** Incline and pulley with the force diagrams for both masses.]]

$$
\begin{aligned}
\sum \mechanical{F}_{x,M}&=\mechanical{T}+\mechanical{f}-\mechanical{M}\mechanical{g}\sin\mechanical{\theta}=\mechanical{M}\mechanical{a},\\
\sum \mechanical{F}_{y,M}&=\mechanical{N}-\mechanical{M}\mechanical{g}\cos\mechanical{\theta}=0,\\
\sum \mechanical{F}_{y,m}&=\mechanical{m}\mechanical{g}-\mechanical{T}=\mechanical{m}\mechanical{a}.
\end{aligned}
$$

4(a). A force $\mechanical{F}$ angled $\mechanical{\theta}$ from vertical presses a block against a wall. The sketch has upward friction and an upward component $\mechanical{F}\cos\mechanical{\theta}$. For downward sliding at constant speed,

![[Kyle Kabasares - Newtonian Mechanics - Block Pressed against a Vertical Wall.png|**Fig. 113** The applied force and its components, the wall's normal force, friction, and weight.]]

$$
\begin{aligned}
\sum \mechanical{F}_x&=\mechanical{N}-\mechanical{F}\sin\mechanical{\theta}=0,\\
\sum \mechanical{F}_y&=\mechanical{f}_{\mathrm{k}}+\mechanical{F}\cos\mechanical{\theta}-\mechanical{m}\mechanical{g}=0.
\end{aligned}
$$

Using $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{N}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}\sin\mechanical{\theta}$ yields

$$
\mechanical{F}=\frac{\mechanical{m}\mechanical{g}}{\mechanical{\mu}_{\mathrm{k}}\sin\mechanical{\theta}+\cos\mechanical{\theta}}.
$$

With $\mechanical{\mu}_{\mathrm{s}}$ in place of $\mechanical{\mu}_{\mathrm{k}}$, the same expression gives the force at the threshold of downward slipping.

4(b). For upward sliding at constant speed, kinetic friction acts downward.

$$
\mechanical{F}\cos\mechanical{\theta}-(\mechanical{f}_{\mathrm{k}}+\mechanical{m}\mechanical{g})=0,\qquad
\mechanical{N}-\mechanical{F}\sin\mechanical{\theta}=0,\qquad
\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}\sin\mechanical{\theta}.
$$

Thus $\mechanical{F}(\cos\mechanical{\theta}-\mechanical{\mu}_{\mathrm{k}}\sin\mechanical{\theta})=\mechanical{m}\mechanical{g}$. For impending upward motion, use the maximum static friction instead, which gives

$$
\mechanical{F}=\frac{\mechanical{m}\mechanical{g}}{\cos\mechanical{\theta}-\mechanical{\mu}_{\mathrm{s}}\sin\mechanical{\theta}}.
$$

4(c). If $\mechanical{\mu}_{\mathrm{s}}\geq\cot\mechanical{\theta}=\cos\mechanical{\theta}/\sin\mechanical{\theta}$, the denominator is zero or negative and a finite positive force at this angle cannot start upward sliding. This uses $\mechanical{N}=\mechanical{F}\sin\mechanical{\theta}$ and $\mechanical{f}_{\mathrm{s,max}}=\mechanical{\mu}_{\mathrm{s}}\mechanical{F}\sin\mechanical{\theta}$.

5(a). Where the centripetal acceleration points upward, the normal force and weight satisfy

$$
\mechanical{F}_{\mathrm{c}}=\mechanical{F}_N-\mechanical{m}\mechanical{g}=\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}},
\qquad
\mechanical{F}_N=\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}}+\mechanical{m}\mechanical{g}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Discussion Upward Centripetal Force.png|**Fig. 114** Upward normal force and downward weight.]]

##### Week 2 worksheet

1. A projectile leaves horizontally from $\mechanical{y}_0=24\,\unit{m}$ and travels $18\,\unit{m}$ horizontally before hitting the ground. Use $\mechanical{v}_{0y}=0$, $\mechanical{y}_f=0$, $\mechanical{a}_x=0$, and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Worksheet Horizontal Launch.png|**Fig. 115** Launch from a 24 m height and landing 18 m away.]]

$$
\mechanical{v}_{fy}^2=\mechanical{v}_{0y}^2+2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)=-2\mechanical{a}_y\mechanical{y}_0,
\qquad
\lvert \mechanical{v}_{fy}\rvert=21.7\,\unit{m/s}\approx22\,\unit{m/s}.
$$

The vertical velocity points downward. From $0=\mechanical{y}_0+\tfrac12\mechanical{a}_yt^2$, obtain $t=\sqrt{-2\mechanical{y}_0/\mechanical{a}_y}=2.2\,\unit{s}$. The horizontal speed is constant, $\mechanical{v}_x=(18\,\unit{m})/(2.2\,\unit{s})=8.2\,\unit{m/s}$.

2(b). A rider leaves a $10^\circ$ ramp and lands at the same height. The sketch labels the gap $7\,\unit{m}$ and the calculation uses a target distance of $8.5\,\unit{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Rider Jumping a Gap.png|**Fig. 116** Ramp, gap, and equal-height landing platform.]]

$$
\mechanical{v}_{0x}=\mechanical{v}_0\cos10^\circ,\qquad
\mechanical{v}_{0y}=\mechanical{v}_0\sin10^\circ,\qquad
t=\frac{8.5\,\unit{m}}{\mechanical{v}_0\cos10^\circ}.
$$

Since $\mechanical{y}_f-\mechanical{y}_0=0$, $\mechanical{v}_{fy}^2=\mechanical{v}_{0y}^2+2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)=\mechanical{v}_{0y}^2$. The landing vertical component has magnitude $\mechanical{v}_0\sin10^\circ$ and points downward.

2(b). Substituting the time from the horizontal motion into the vertical displacement gives, with numerical values in SI units,

$$
0=\mechanical{v}_0\sin10^\circ\frac{8.5}{\mechanical{v}_0\cos10^\circ}
-4.9\left(\frac{8.5}{\mechanical{v}_0\cos10^\circ}\right)^2.
$$

The next handwritten line retains an extra $\mechanical{v}_0$ in the first term, leading to $\mechanical{v}_0^3=243.3$ and a boxed $\mechanical{v}_0=6.2\,\unit{m/s}$. Cancelling $\mechanical{v}_0$ in that term instead gives

$$
\mechanical{v}_0^2=\frac{4.9(8.5)^2}{(8.5\tan10^\circ)\cos^2 10^\circ},
\qquad
\mechanical{v}_0\approx15.6\,\unit{m/s}.
$$

4. A projectile leaves a $200\,\unit{m}$ cliff with a speed of $60\,\unit{m/s}$. The sketch labels the angle $60^\circ$, while the calculation uses $\mechanical{v}_{0x}=52\,\unit{m/s}$ and $\mechanical{v}_{0y}=30\,\unit{m/s}$, which correspond to $30^\circ$ above horizontal.

![[Kyle Kabasares - Newtonian Mechanics - Worksheet Projectile from a Cliff.png|**Fig. 117** Launch point on a 200 m cliff and the horizontal distance to the impact point.]]

Using the component values and taking upward as positive,

$$
\mechanical{v}_{fy}=-\sqrt{\mechanical{v}_{0y}^2+2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)}
\approx-69.4\,\unit{m/s},
\qquad
t=\frac{\mechanical{v}_{fy}-\mechanical{v}_{0y}}{\mechanical{a}_y}\approx10.1\,\unit{s}.
$$

The recorded range is $\mechanical{d}\approx527\,\unit{m}$, using $\mechanical{d}=\mechanical{v}_{0x}t$.

##### Chapter 4

7. An object starts from rest at the origin and accelerates with $\mechanical{a}_x=1.50\,\unit{m/s^2}$ and $\mechanical{a}_y=6.00\,\unit{m/s^2}$. After $6\,\unit{s}$,

$$
\mechanical{x}_f=\tfrac12\mechanical{a}_xt^2=27\,\unit{m},
\qquad
\mechanical{y}_f=\tfrac12\mechanical{a}_yt^2=108\,\unit{m}.
$$

The magnitude of the displacement is $\sqrt{108^2+27^2}\,\unit{m}=111.3\,\unit{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Two Dimensional Acceleration Displacement Triangle.png|**Fig. 118** The displacement components and their resultant.]]

13. For the horizontal projectile example, the drop over a horizontal distance of $50\,\unit{m}$ is $0.02\,\unit{m}$. Use $\mechanical{v}_{0y}=0$ and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$.

$$
\mechanical{v}_{fy}=-\sqrt{2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)}=-0.626\,\unit{m/s},
\qquad
t=\frac{\mechanical{v}_{fy}}{\mechanical{a}_y}=0.064\,\unit{s}.
$$

The horizontal speed is $\mechanical{v}_x=(50\,\unit{m})/(0.064\,\unit{s})\approx780\,\unit{m/s}$.

##### Chapter 4 problems

79. In this version, a horizontal projectile travels $60\,\unit{m}$ and strikes the ground at $3.0^\circ$ below the horizontal. The launch velocity has zero vertical component. Write the impact speed as $\mechanical{v}_f$.

![[Kyle Kabasares - Newtonian Mechanics - Sixty Meter Horizontal Launch.png|**Fig. 119** Launch, impact direction, and impact velocity components.]]

$$
\mechanical{v}_x=\mechanical{v}_f\cos3^\circ,\qquad
\lvert \mechanical{v}_{fy}\rvert=\mechanical{v}_f\sin3^\circ,\qquad
t=\frac{60\,\unit{m}}{\mechanical{v}_f\cos3^\circ}=\frac{\mechanical{v}_f\sin3^\circ}{\mechanical{g}}.
$$

Therefore $\mechanical{v}_f^2\sin3^\circ\cos3^\circ=(60\,\unit{m})\mechanical{g}=588\,\unit{m^2/s^2}$. Using $\sin3^\circ\cos3^\circ\approx0.052$ gives $\mechanical{v}_f\approx106\,\unit{m/s}$ and $\mechanical{v}_x\approx106\,\unit{m/s}$.

25. The speed of a point rotating at radius $\mechanical{r}$ with period $\signal{T}$ is $\mechanical{v}=2\pi \mechanical{r}/\signal{T}$. Compare radii $6.4\times10^6\,\unit{m}$ and $6.4\times10^6\,\unit{m}+300\,\unit{m}$ for $\signal{T}=86{,}400\,\unit{s}$. The notes subtract $465.421\,\unit{m/s}$ from $465.442\,\unit{m/s}$, giving a difference of about $0.021\,\unit{m/s}$.

##### Chapter 6

17. A $300\,\unit{kg}$ box is pushed with $385\,\unit{N}$ and pulled with $350\,\unit{N}$, both horizontally to the right. Its acceleration is zero.

![[Kyle Kabasares - Newtonian Mechanics - Push and Pull with Constant Speed.png|**Fig. 120** Both applied forces point right and kinetic friction points left.]]

$$
\mechanical{N}=\mechanical{m}\mechanical{g},\qquad
\mechanical{f}_{\mathrm{k}}=385\,\unit{N}+350\,\unit{N}=735\,\unit{N},
\qquad
\mechanical{\mu}_{\mathrm{k}}=\frac{735}{(300)(9.8)}=0.25.
$$

21. A $1{,}500\,\unit{kg}$ vehicle stops over $65\,\unit{m}$ with $\mechanical{\mu}_{\mathrm{k}}=0.50$. Find its initial speed.

![[Kyle Kabasares - Newtonian Mechanics - Vehicle Stopping over Sixty Five Meters.png|**Fig. 121** The stopping distance and the forces during the slide.]]

Take forward as positive. Then $\mechanical{N}=\mechanical{m}\mechanical{g}$ and $-\mechanical{f}_{\mathrm{k}}=\mechanical{m}\mechanical{a}_x$, giving $\mechanical{a}_x=-\mechanical{\mu}_{\mathrm{k}}\mechanical{g}=-4.9\,\unit{m/s^2}$. With $\mechanical{v}_f=0$,

$$
\mechanical{v}_f^2=\mechanical{v}_0^2+2\mechanical{a}_x(\mechanical{x}_f-\mechanical{x}_0),
\qquad
\mechanical{v}_0=\sqrt{-2\mechanical{a}_x\Delta \mechanical{x}}\approx25\,\unit{m/s}.
$$

23. An object moving at $10\,\unit{m/s}$ slows due to rolling resistance with $\mechanical{\mu}_{\mathrm{r}}=0.002$. The acceleration along its direction of motion is $\mechanical{a}_x=-\mechanical{\mu}_{\mathrm{r}}\mechanical{g}=-0.0196\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Rolling Resistance Force Diagram.png|**Fig. 122** Rolling resistance acts opposite the motion.]]

$$
t=-\frac{\mechanical{v}_0}{\mechanical{a}_x}\approx510\,\unit{s},
\qquad
\mechanical{x}_f=\mechanical{v}_0t+\tfrac12\mechanical{a}_xt^2\approx2{,}551\,\unit{m}\quad(\mechanical{x}_0=0).
$$

29. Two ropes hold a $1{,}000\,\unit{kg}$ mass. Tension $\mechanical{T}_1$ points $70^\circ$ above the leftward horizontal and $\mechanical{T}_2$ points $60^\circ$ above the rightward horizontal.

![[Kyle Kabasares - Newtonian Mechanics - Thousand Kilogram Load on Two Ropes.png|**Fig. 123** The rope angles and the forces on the load.]]

$$
\mechanical{T}_1\sin70^\circ+\mechanical{T}_2\sin60^\circ-\mechanical{m}\mechanical{g}=0,\qquad
\mechanical{T}_2\cos60^\circ-\mechanical{T}_1\cos70^\circ=0.
$$

Substitute $\mechanical{T}_1=\mechanical{T}_2\cos60^\circ/\cos70^\circ$ into the vertical balance:

$$
\mechanical{T}_2=\frac{\mechanical{m}\mechanical{g}}{\tan70^\circ\cos60^\circ+\sin60^\circ}
\approx4{,}375\,\unit{N},
\qquad
\mechanical{T}_1\approx6{,}396\,\unit{N}.
$$

39(a). A $20{,}000\,\unit{kg}$ object has an upward force of $3.0\times10^5\,\unit{N}$. The net force is $\mechanical{F}-\mechanical{m}\mechanical{g}$.

![[Kyle Kabasares - Newtonian Mechanics - Upward Force on Twenty Tonne Mass.png|**Fig. 124** Upward applied force and downward weight.]]

$$
\mechanical{a}=\frac{\mechanical{F}-\mechanical{m}\mechanical{g}}{\mechanical{m}}
=\frac{3.0\times10^5-(20{,}000)(9.8)}{20{,}000}\,\unit{m/s^2}
=5.2\,\unit{m/s^2}.
$$

39(b). From $\mechanical{F}_{\mathrm{thrust}}-\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{a}$, the remaining mass is $\mechanical{m}=\mechanical{F}_{\mathrm{thrust}}/(\mechanical{a}+\mechanical{g})$. The page records $18{,}987.3\,\unit{kg}$ remaining and approximately $1{,}012.6\,\unit{kg}$ of fuel burned.

47. A sled is pulled at constant speed by a rope angled $30^\circ$ above horizontal.

![[Kyle Kabasares - Newtonian Mechanics - Sled Pulled at Thirty Degrees.png|**Fig. 125** The sled and its free-body diagram.]]

$$
\mechanical{N}+\mechanical{T}\sin30^\circ-\mechanical{m}\mechanical{g}=0,\qquad
\mechanical{T}\cos30^\circ-\mechanical{f}_{\mathrm{k}}=0.
$$

With $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{N}$,

$$
\mechanical{\mu}_{\mathrm{k}}=\frac{\mechanical{T}\cos30^\circ}{\mechanical{m}\mechanical{g}-\mechanical{T}\sin30^\circ}=0.117\approx0.12.
$$

51. A $2\,\unit{kg}$ block slides downward at constant speed against a wall, with $\mechanical{\mu}_{\mathrm{k}}=0.20$. An applied force $\mechanical{F}$ points upward and toward the wall at $45^\circ$.

![[Kyle Kabasares - Newtonian Mechanics - Forty Five Degree Push against Wall.png|**Fig. 126** The horizontal and vertical components of the applied force and the wall contact forces.]]

$$
\mechanical{N}-\mechanical{F}\cos45^\circ=0,\qquad
\mechanical{f}_{\mathrm{k}}+\mechanical{F}\sin45^\circ-\mechanical{m}\mechanical{g}=0.
$$

$$
\mechanical{F}=\frac{\mechanical{m}\mechanical{g}}{\mechanical{\mu}_{\mathrm{k}}\cos45^\circ+\sin45^\circ}=23.1\,\unit{N}.
$$

##### Chapter 8

35(a). A $0.5\,\unit{kg}$ mass swings in a horizontal circle of radius $\mechanical{r}=0.2\,\unit{m}$ on a string of length $\mechanical{L}=1\,\unit{m}$. The string makes an angle $\mechanical{\theta}$ above horizontal. The vertical side of the geometry triangle is $\sqrt{\mechanical{L}^2-\mechanical{r}^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Chapter Eight Conical Pendulum.png|**Fig. 127** The circular trajectory, the string geometry, and the tension components.]]

$$
\mechanical{T}\sin\mechanical{\theta}-\mechanical{m}\mechanical{g}=0,\qquad
\mechanical{T}=\frac{\mechanical{m}\mechanical{g}}{\sin\mechanical{\theta}}
=\frac{\mechanical{m}\mechanical{g}\mechanical{L}}{\sqrt{\mechanical{L}^2-\mechanical{r}^2}}\approx5\,\unit{N}.
$$

35(b). The inward force is $\mechanical{T}\cos\mechanical{\theta}=\mechanical{m}\mechanical{v}^2/\mechanical{r}=\mechanical{m}\mechanical{\omega}^2\mechanical{r}$. Since $\cos\mechanical{\theta}=\mechanical{r}/\mechanical{L}$, this gives

$$
\mechanical{\omega}=\sqrt{\frac{\mechanical{T}}{\mechanical{L}\mechanical{m}}}=3.16\,\unit{rad/s}.
$$

Convert by multiplying by $60\,\unit{s/min}$ and by $1\,\unit{rev}/(2\pi\,\unit{rad})$, giving $30.2\,\unit{rpm}$.

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{F}$, $\mechanical{\vec F}$ | $\unit{N}$ | Force | Interaction that changes momentum; the applied or spring force in the examples. |
| $\mechanical{F}_N$, $\mechanical{N}$ | $\unit{N}$ | Normal force | Contact force perpendicular to the surface. |
| $\mechanical{T}$ | $\unit{N}$ | Tension | Force in a rope or cable. |
| $\mechanical{f}_{\mathrm{k}}$, $\mechanical{f}_{\mathrm{s}}$ | $\unit{N}$ | Kinetic and static friction | Friction force on a sliding block, and static friction up to its maximum. |
| $\mechanical{\mu}_{\mathrm{k}}$, $\mechanical{\mu}_{\mathrm{s}}$ | $1$ | Friction coefficients | Ratio of friction force to normal force. |
| $\mechanical{m}$, $\mechanical{M}$, $\mechanical{m}_1$, $\mechanical{m}_2$ | $\unit{kg}$ | Mass | Masses of the blocks and objects. |
| $\mechanical{g}$ | $\unit{m/s^2}$ | Gravitational acceleration | Local acceleration of free fall. |
| $\mechanical{a}$, $\mechanical{a}_x$, $\mechanical{a}_y$ | $\unit{m/s^2}$ | Acceleration | Rate of change of velocity and its components. |
| $\mechanical{v}$, $\mechanical{v}_0$, $\mechanical{v}_f$ | $\unit{m/s}$ | Speed or velocity component | Speed of the object, and its initial and final values. |
| $\Delta\mechanical{x}$, $\Delta\mechanical{s}$, $\mechanical{\vec s}$ | $\unit{m}$ | Displacement | Final position minus initial position, or distance along the path. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{h}$, $\mechanical{d}$ | $\unit{m}$ | Position, height, and distance | Spring extension or horizontal position, vertical position, height, and horizontal distance. |
| $\mechanical{L}$, $\mechanical{r}$ | $\unit{m}$ | Length and radius | Pendulum or string length, and radius of a circular path. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Angle | Angle of a force, an incline, or a pendulum. |
| $\mechanical{\omega}$ | $\unit{rad/s}$ | Angular speed | Rate of rotation in the conical pendulum. |
| $t$, $\Delta t$ | $\unit{s}$ | Time and elapsed time | Duration of the motion being measured. |
| $\signal{T}$ | $\unit{s}$ | Period | Time for one rotation. |
| $\energy{W}$, $\energy{W}_{\mathrm{c}}$, $\energy{W}_{\mathrm{nc}}$ | $\unit{J}$ | Work | Line integral of force along the path; total, conservative, and nonconservative parts. |
| $\mechanical{k}$ | $\unit{N/m}$ | Spring constant | Force per unit displacement from equilibrium in Hooke's law. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | Energy of motion, $\tfrac12\mechanical{m}\mechanical{v}^2$ for a point mass. |
| $\energy{P}$ | $\unit{W}$ | Power | Work done per unit time. |
| $\energy{U}$, $\energy{U}_g$, $\energy{U}_{\mathrm{s}}$ | $\unit{J}$ | Potential energy | Energy of position: gravitational $\mechanical{m}\mechanical{g}\mechanical{y}$ and spring $\tfrac12\mechanical{k}\mechanical{x}^2$. |
| $\energy{E}$, $\energy{E}_{\mathrm{mech}}$ | $\unit{J}$ | Mechanical energy | Sum of kinetic and potential energies. |

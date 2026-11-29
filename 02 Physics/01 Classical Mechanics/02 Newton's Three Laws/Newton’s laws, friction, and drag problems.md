---
title: "Newton’s laws, friction, and drag problems"
---

> [!TLDR]
> Newton's second law, applied component by component to a free-body diagram, solves problems with ropes, inclines, pulleys, friction, drag, and circular motion. Friction and drag oppose the motion, and in circular motion the net inward force supplies the centripetal acceleration.

## Worked lecture material

##### Force and Newton's laws

A net force causes an object to accelerate. Constant velocity implies zero net force, which is translational equilibrium. Forces are vectors and follow vector arithmetic.

Newton's laws give a systematic way to calculate the effects of forces on objects.

1. **Inertia.** An object at rest stays at rest, and an object moving at constant velocity continues at that velocity unless a net external force acts.
2. **Force and acceleration.** $\mechanical{\vec F}_{\mathrm{net}}=\mechanical{m}\mechanical{\vec a}$. Acceleration is directly proportional to net force and inversely proportional to mass.
3. **Interaction pairs.** The force of body 1 on body 2 and the force of body 2 on body 1 have equal magnitudes and opposite directions, $\mechanical{\vec F}_{1\mathrm{\ on\ }2}=-\mechanical{\vec F}_{2\mathrm{\ on\ }1}$.

One newton is one $\unit{kg\,m/s^2}$. Mass is independent of the object's location. Weight is the gravitational force on the object, $\mechanical{\vec W}=\mechanical{m}\mechanical{\vec g}$.

Weight $\mechanical{\vec W}=\mechanical{m}\mechanical{\vec g}$ is a vector because it is a force. Force has units $\unit{N}=\unit{kg\,m/s^2}$.

A $1000\,\unit{kg}$ car with a driving force of $10{,}000\,\unit{N}$ through the tires accelerates at $10\,\unit{m/s^2}$ when that is the net force.

A $0.3\,\unit{kg}$ hockey puck has net force components $10\,\unit{N}$ in $x$ and $5\,\unit{N}$ in $y$. The force magnitude is $\sqrt{10^2+5^2}=\sqrt{125}\simeq11.2\,\unit{N}$, giving acceleration magnitude $37.3\,\unit{m/s^2}$. Its components are $10/0.3=33.3\,\unit{m/s^2}$ and $5/0.3=16.67\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Forces on a hockey puck.png|**Fig. 37** Perpendicular forces and their resultant on the puck.]]

A Moon rock weighs $200\,\unit{N}$ on the Moon, where $\mechanical{g}_{\mathrm{Moon}}\simeq \mechanical{g}_{\mathrm{Earth}}/6\simeq1.63\,\unit{m/s^2}$. Its mass is $200/1.63\simeq122.7\,\unit{kg}$. Using Earth's gravity gives about $1.20\times10^3\,\unit{N}$, written as $1202.5\,\unit{N}$.

For a $400\,\unit{N}$ box at rest on a table, $\sum \mechanical{F}_y=\mechanical{N}-\mechanical{W}=\mechanical{m}\mechanical{a}_y=0$, so the normal force equals the weight in magnitude.

![[Kyle Kabasares - Newtonian Mechanics - Normal force and weight.png|**Fig. 38** Normal force upward and weight downward on a box at rest.]]

##### Block with two opposing forces

This example uses the second law for one body. A $3\,\unit{kg}$ block on a frictionless surface has a $20\,\unit{N}$ force to the right and a $5\,\unit{N}$ force to the left.

![[Kyle Kabasares - Newtonian Mechanics - Frictionless Block with Opposing Forces.png|**Fig. 39** Applied forces, normal force, and weight on the block.]]

$$
\sum \mechanical{F}_x=(20-5)\,\unit{N}=15\,\unit{N},
\qquad
\sum \mechanical{F}_y=\mechanical{F}_N-\mechanical{m}\mechanical{g}=0.
$$

Thus $\mechanical{F}_N=\mechanical{m}\mechanical{g}$, $\mechanical{a}_y=0$, and $\mechanical{a}_x=(15\,\unit{N})/(3\,\unit{kg})=5\,\unit{m/s^2}$ in the $+\mechanical{x}$ direction.

##### Statics example

Tension $\mechanical{T}$ is a force in a rope, chain, or similar connection. Find $\mechanical{T}$ for a hanging $5\,\unit{kg}$ block.

![[Kyle Kabasares - Newtonian Mechanics - One Hanging Block at Rest.png|**Fig. 40** Upward tension and downward weight.]]

Since the block has zero acceleration, $\sum \mechanical{F}_y=\mechanical{T}-\mechanical{m}\mechanical{g}=0$ and $\mechanical{T}=\mechanical{m}\mechanical{g}$.

##### Statics example 2

Find $\mechanical{T}_1$ in the top rope and $\mechanical{T}_2$ in the rope connecting the two masses.

![[Kyle Kabasares - Newtonian Mechanics - Two Hanging Blocks at Rest.png|**Fig. 41** The system of both blocks and the free-body diagram of the lower block.]]

For both blocks together,

$$
\sum \mechanical{F}_y=\mechanical{T}_1-(\mechanical{m}_1\mechanical{g}+\mechanical{m}_2\mechanical{g})=0,
\qquad
\mechanical{T}_1=(\mechanical{m}_1+\mechanical{m}_2)\mechanical{g}.
$$

For $\mechanical{T}_2$, isolate $\mechanical{m}_2$ as if it were hanging directly from the ceiling.

$$
\sum \mechanical{F}_y=\mechanical{T}_2-\mechanical{m}_2\mechanical{g}=0,
\qquad
\mechanical{T}_2=\mechanical{m}_2\mechanical{g}.
$$

##### Statics example 3

The two vertical ropes supporting the same block have equal tension $\mechanical{T}$.

![[Kyle Kabasares - Newtonian Mechanics - Two Vertical Support Ropes.png|**Fig. 42** Both ropes pull upward on the block.]]

$$
\sum \mechanical{F}_y=\mechanical{T}+\mechanical{T}-\mechanical{m}\mechanical{g}=0,
\qquad
\mechanical{T}=\frac{\mechanical{m}\mechanical{g}}{2}.
$$

**Example 4**

Two ropes support a mass $\mechanical{m}$ and make equal angles $\mechanical{\theta}$ with the horizontal. Break each vector into components and sum the components.

![[Kyle Kabasares - Newtonian Mechanics - Symmetric Angled Support Ropes.png|**Fig. 43** Tension vectors and components for the two angled ropes.]]

$$
\begin{aligned}
\mechanical{T}_{1x}&=-\mechanical{T}_1\cos\mechanical{\theta}, & \mechanical{T}_{1y}&=\mechanical{T}_1\sin\mechanical{\theta},\\
\mechanical{T}_{2x}&=\mechanical{T}_2\cos\mechanical{\theta}, & \mechanical{T}_{2y}&=\mechanical{T}_2\sin\mechanical{\theta}.
\end{aligned}
$$

$$
\sum \mechanical{F}_x=\mechanical{T}_2\cos\mechanical{\theta}-\mechanical{T}_1\cos\mechanical{\theta}=0
\quad\Longrightarrow\quad \mechanical{T}_2=\mechanical{T}_1=\mechanical{T}.
$$

$$
\sum \mechanical{F}_y=\mechanical{T}_2\sin\mechanical{\theta}+\mechanical{T}_1\sin\mechanical{\theta}-\mechanical{m}\mechanical{g}=0
\quad\Longrightarrow\quad
\mechanical{T}=\frac{\mechanical{m}\mechanical{g}}{2\sin\mechanical{\theta}}.
$$

**Example 5**

A rope holds a mass on a frictionless incline. Rotate the coordinate system so that $+\mechanical{x}$ is down the incline and $+\mechanical{y}$ is perpendicular to and away from it. Draw the free-body diagram and resolve the forces into components to find the tension and normal force.

![[Kyle Kabasares - Newtonian Mechanics - Tension on a Frictionless Incline.png|**Fig. 44** The block, its free-body diagram, and the components of its weight.]]

$$
\begin{aligned}
\sum \mechanical{F}_x&=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{T}=0, & \mechanical{T}&=\mechanical{m}\mechanical{g}\sin\mechanical{\theta},\\
\sum \mechanical{F}_y&=\mechanical{F}_N-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0, & \mechanical{F}_N&=\mechanical{m}\mechanical{g}\cos\mechanical{\theta}.
\end{aligned}
$$

**Example 6**

A $5\,\unit{kg}$ mass hangs from two ropes at $\mechanical{\theta}_1=60^\circ$ on the right and $\mechanical{\theta}_2=45^\circ$ on the left, measured from the horizontal.

![[Kyle Kabasares - Newtonian Mechanics - Asymmetric Angled Support Ropes.png|**Fig. 45** Geometry and force components for the two unequal rope angles.]]

$$
\sum \mechanical{F}_x=\mechanical{T}_1\cos\mechanical{\theta}_1-\mechanical{T}_2\cos\mechanical{\theta}_2=0
\quad\Longrightarrow\quad
\mechanical{T}_1=\mechanical{T}_2\frac{\cos\mechanical{\theta}_2}{\cos\mechanical{\theta}_1}.
$$

$$
\sum \mechanical{F}_y=\mechanical{T}_1\sin\mechanical{\theta}_1+\mechanical{T}_2\sin\mechanical{\theta}_2-\mechanical{m}\mechanical{g}=0.
$$

Substitute for $\mechanical{T}_1$ in the vertical equation:

$$
\begin{aligned}
\frac{\mechanical{T}_2\cos\mechanical{\theta}_2}{\cos\mechanical{\theta}_1}\sin\mechanical{\theta}_1+\mechanical{T}_2\sin\mechanical{\theta}_2&=\mechanical{m}\mechanical{g},\\
\mechanical{T}_2(\cos\mechanical{\theta}_2\tan\mechanical{\theta}_1+\sin\mechanical{\theta}_2)&=\mechanical{m}\mechanical{g},\\
\mechanical{T}_2&=\frac{\mechanical{m}\mechanical{g}}{\cos\mechanical{\theta}_2\tan\mechanical{\theta}_1+\sin\mechanical{\theta}_2},\\
\mechanical{T}_1&=\mechanical{T}_2\frac{\cos\mechanical{\theta}_2}{\cos\mechanical{\theta}_1}.
\end{aligned}
$$

##### Week 4 worksheet: Newton's laws and free-body diagrams

Item 3 asks for Newton's three laws:

1. An object in motion stays in motion, and an object at rest stays at rest, unless acted on by a net external force.
2. The sum of the forces on an object equals its mass times its acceleration.
3. When one object exerts a force on a second object, the second object exerts an equal-magnitude force in the opposite direction on the first.

4(a). Gravity is the only force on the ball after release.

![[Kyle Kabasares - Newtonian Mechanics - Ball in Free Fall.png|**Fig. 46** A thrown ball and the downward force on it after release.]]

4(b–d). The acceleration stays at $9.8\,\unit{m/s^2}$ downward because gravity is the only force. The force points downward throughout the motion and is constant.

5. The forces on the person are the upward normal force $\mechanical{F}_N$ and the downward weight $\mechanical{m}\mechanical{g}$.

![[Kyle Kabasares - Newtonian Mechanics - Person in Elevator.png|**Fig. 47** Normal force and weight on a person standing in an elevator.]]

##### Block released from rest on an incline

Find the acceleration and the speed at the bottom of the incline.

![[Kyle Kabasares - Newtonian Mechanics - Block Released on an Incline.png|**Fig. 48** Incline and force diagram for a released block.]]

$$
\begin{aligned}
\sum \mechanical{F}_x&=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}=\mechanical{m}\mechanical{a}, & \mechanical{a}&=\mechanical{g}\sin\mechanical{\theta},\\
\sum \mechanical{F}_y&=\mechanical{F}_N-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0, & \mechanical{F}_N&=\mechanical{m}\mechanical{g}\cos\mechanical{\theta}.
\end{aligned}
$$

Using $\mechanical{v}^2=\mechanical{v}_0^2+2\mechanical{a}(\mechanical{x}-\mechanical{x}_0)$, this gives $\mechanical{v}^2=2(\mechanical{g}\sin\mechanical{\theta})(5-0)\,\unit{m}$ and $\mechanical{v}=7\,\unit{m/s}$.

##### Dynamics example

Two masses hang from the ends of a rope passing over an ideal pulley. If $\mechanical{m}_1>\mechanical{m}_2$, $\mechanical{m}_1$ goes down. The two masses have equal acceleration magnitudes.

![[Kyle Kabasares - Newtonian Mechanics - Ideal Atwood Machine.png|**Fig. 49** Pulley setup and individual force diagrams.]]

$$
\sum \mechanical{F}_{1y}=\mechanical{T}_1-\mechanical{m}_1\mechanical{g}=-\mechanical{m}_1\mechanical{a},
\qquad
\sum \mechanical{F}_{2y}=\mechanical{T}_2-\mechanical{m}_2\mechanical{g}=\mechanical{m}_2\mechanical{a}.
$$

For the massless pulley, $\mechanical{T}_1=\mechanical{T}_2=\mechanical{T}$. Substitute $\mechanical{T}=\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a}$ in the second equation:

$$
\begin{aligned}
\mechanical{m}_1\mechanical{g}-\mechanical{m}_1\mechanical{a}-\mechanical{m}_2\mechanical{g}&=\mechanical{m}_2\mechanical{a},\\
(\mechanical{m}_1-\mechanical{m}_2)\mechanical{g}&=(\mechanical{m}_1+\mechanical{m}_2)\mechanical{a},\\
\mechanical{a}&=\frac{\mechanical{m}_1-\mechanical{m}_2}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{g},\\
\mechanical{T}&=\mechanical{m}_1\mechanical{g}
-\mechanical{m}_1\frac{\mechanical{m}_1-\mechanical{m}_2}{\mechanical{m}_1+\mechanical{m}_2}\mechanical{g}.
\end{aligned}
$$

##### Incline and hanging mass

Assume a frictionless incline and a massless pulley, with $\mechanical{m}_2$ falling and $\mechanical{m}_1$ moving up the incline.

![[Kyle Kabasares - Newtonian Mechanics - Incline Pulley Dynamics.png|**Fig. 50** Incline and pulley setup with the force diagrams of both masses.]]

For $\mechanical{m}_1$, take $+\mechanical{x}$ up the incline and $+\mechanical{y}$ perpendicular to the surface. For $\mechanical{m}_2$, take upward as positive.

$$
\begin{aligned}
\mechanical{T}-\mechanical{m}_1\mechanical{g}\sin\mechanical{\theta}&=\mechanical{m}_1\mechanical{a},\\
\mechanical{F}_N-\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}&=0,\\
\mechanical{T}-\mechanical{m}_2\mechanical{g}&=-\mechanical{m}_2\mechanical{a}.
\end{aligned}
$$

Substitute $\mechanical{T}=\mechanical{m}_2\mechanical{g}-\mechanical{m}_2\mechanical{a}$ in the first equation to obtain $\mechanical{m}_2\mechanical{g}-\mechanical{m}_1\mechanical{g}\sin\mechanical{\theta}=(\mechanical{m}_1+\mechanical{m}_2)\mechanical{a}$. Then

$$
\mechanical{a}=\frac{(\mechanical{m}_2-\mechanical{m}_1\sin\mechanical{\theta})\mechanical{g}}{\mechanical{m}_1+\mechanical{m}_2},
\qquad
\mechanical{T}=\mechanical{m}_2\mechanical{g}-\mechanical{m}_2\mechanical{a}.
$$

##### Three blocks in contact

A force of $6\,\unit{N}$ pushes three blocks of masses $1$, $2$, and $3\,\unit{kg}$ in contact. Find each acceleration and net force.

![[Kyle Kabasares - Newtonian Mechanics - Pushing Three Blocks.png|**Fig. 51** The applied force pushes on the smallest block.]]

$$
\mechanical{F}=(\mechanical{m}_1+\mechanical{m}_2+\mechanical{m}_3)\mechanical{a},
\qquad
\mechanical{a}=\frac{6\,\unit{N}}{(1+2+3)\,\unit{kg}}=1\,\unit{m/s^2}.
$$

The net force on each block is $\mechanical{m}_i \mechanical{a}$, giving $\mechanical{F}_{1,\mathrm{net}}=1\,\unit{N}$, $\mechanical{F}_{2,\mathrm{net}}=2\,\unit{N}$, and $\mechanical{F}_{3,\mathrm{net}}=3\,\unit{N}$.

##### Forces between the blocks

Take rightward as positive. Block 1 accelerates blocks 2 and 3 as a group, while block 2 accelerates block 3.

![[Kyle Kabasares - Newtonian Mechanics - Contact Forces between Three Blocks.png|**Fig. 52** Contacts and group of blocks used to calculate the forces.]]

$$
\begin{aligned}
\mechanical{F}_{12}&=(\mechanical{m}_2+\mechanical{m}_3)\mechanical{a}=(2+3)(1)\,\unit{N}=5\,\unit{N}, & \mechanical{F}_{21}&=-5\,\unit{N},\\
\mechanical{F}_{23}&=\mechanical{m}_3\mechanical{a}=(3)(1)\,\unit{N}=3\,\unit{N}, & \mechanical{F}_{32}&=-3\,\unit{N}.
\end{aligned}
$$

##### Apparent weight in an elevator

A $70\,\unit{kg}$ man stands on a scale in an elevator that starts at rest and then accelerates. Find the apparent weight at $+3\,\unit{m/s^2}$ and $-3\,\unit{m/s^2}$. Take upward as positive.

![[Kyle Kabasares - Newtonian Mechanics - Elevator Scale and Apparent Weight.png|**Fig. 53** A person standing on the elevator scale.]]

$$
\sum \mechanical{F}_y=\mechanical{N}-\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{a}_y.
$$

1. Stationary ($\mechanical{a}_y=0$). $\mechanical{N}=\mechanical{m}\mechanical{g}=686\,\unit{N}$, equal to the actual weight.
2. Accelerating upward ($\mechanical{a}_y=3\,\unit{m/s^2}$). $\mechanical{N}=\mechanical{m}(\mechanical{g}+\mechanical{a}_y)=(70)(9.8+3)\,\unit{N}=896\,\unit{N}$.
3. Accelerating downward ($\mechanical{a}_y=-3\,\unit{m/s^2}$). $\mechanical{N}=\mechanical{m}(\mechanical{g}+\mechanical{a}_y)=(70)(9.8-3)\,\unit{N}=476\,\unit{N}$.

##### Friction

Friction opposes relative sliding or the tendency to slide. There are three kinds: static, kinetic, and rolling friction. It is often harder to start a box sliding than to keep it sliding, because maximum static friction is generally at least as large as kinetic friction. The experimentally determined coefficients depend on the materials. The page gives a range from about $0.001$ to $3$–$4$.

$$
\mechanical{f}_{\mathrm{s}}\leq\mechanical{\mu}_{\mathrm{s}}\mechanical{F}_N,
\qquad
\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}_N.
$$

##### Block pulled by a rope with friction

Find the acceleration of a $5\,\unit{kg}$ block when the horizontal rope tension is $30\,\unit{N}$. The coefficients are $\mechanical{\mu}_{\mathrm{k}}=0.5$ and $\mechanical{\mu}_{\mathrm{s}}=0.7$.

![[Kyle Kabasares - Newtonian Mechanics - Horizontal Rope and Kinetic Friction.png|**Fig. 54** Rope tension, kinetic friction, weight, and normal force.]]

For the sliding case,

$$
\sum \mechanical{F}_y=\mechanical{F}_N-\mechanical{m}\mechanical{g}=0,
\qquad
\sum \mechanical{F}_x=\mechanical{T}-\mechanical{f}_{\mathrm{k}}=\mechanical{m}\mechanical{a}.
$$

$$
\mechanical{a}=\frac{\mechanical{T}-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}}{\mechanical{m}}
=\frac{30\,\unit{N}-(0.5)(5\,\unit{kg})(9.8\,\unit{m/s^2})}{5\,\unit{kg}}
=1.1\,\unit{m/s^2}.
$$

If the block starts at rest, the maximum static friction is $(0.7)(5\,\unit{kg})(9.8\,\unit{m/s^2})=34.3\,\unit{N}$, so the given tension leaves it at rest.

##### Friction force versus applied force

Push on the block of the preceding example with a slowly increasing horizontal force. While the block is at rest, static friction is exactly as large as the push. It cannot become larger than its maximum. For the preceding example, the friction to overcome before the block slides is $\mechanical{f}_{\mathrm{s,max}}=\mechanical{\mu}_{\mathrm{s}}\mechanical{F}_N=(0.7)(5)(9.8)\,\unit{N}=34.3\,\unit{N}$. After the block starts to slide, the friction drops to the kinetic value $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}_N=(0.5)(5)(9.8)\,\unit{N}=24.5\,\unit{N}$, which does not depend on the push.

```graph
bounds: [-6, 42, 62, -7]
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
  {type: line, def: [[0, 0], [34.3, 34.3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: line, def: [[34.3, 34.3], [34.3, 24.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[34.3, 24.5], [58, 24.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[0, 34.3], [34.3, 34.3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1, dash: 1}},
  {type: point, def: [34.3, 34.3], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2563eb', strokeColor: '#2563eb'}},
  {type: text, def: [12, 22, 'static: f = F'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [36.5, 36.5, 'f<sub>s,max</sub> = μ<sub>s</sub>N = 34.3 N'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#2563eb'}},
  {type: text, def: [46, 21.5, 'kinetic: f<sub>k</sub> = μ<sub>k</sub>N = 24.5 N'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#dc2626'}},
  {type: text, def: [17, 3, 'block at rest'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#6b7280'}},
  {type: text, def: [46, 3, 'block slides'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#6b7280'}},
  {type: text, def: [61, -3.2, 'applied force F (N)'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [1, 41, 'friction f (N)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 55** Friction on the $5\,\unit{kg}$ block ($\mechanical{\mu}_{\mathrm{s}}=0.7$, $\mechanical{\mu}_{\mathrm{k}}=0.5$) as a function of a slowly increasing horizontal push. Static friction grows with the push (blue) up to $34.3\,\unit{N}$. Then the block starts to slide, and kinetic friction stays at $24.5\,\unit{N}$ (red).

##### Block sliding down an incline with friction

![[Kyle Kabasares - Newtonian Mechanics - Sliding Block and Weight Components.png|**Fig. 56** Incline, normal force, and components of weight.]]

Take $+\mechanical{x}$ down the incline and $+\mechanical{y}$ perpendicular to and away from the incline.

$$
\sum \mechanical{F}_y=\mechanical{F}_N-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0,
\qquad
\mechanical{F}_N=\mechanical{m}\mechanical{g}\cos\mechanical{\theta}.
$$

$$
\sum \mechanical{F}_x=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{f}_{\mathrm{k}}
=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=\mechanical{m}\mechanical{a}_x,
\qquad
\mechanical{a}_x=\mechanical{g}(\sin\mechanical{\theta}-\mechanical{\mu}_{\mathrm{k}}\cos\mechanical{\theta}).
$$

##### Box dragged horizontally at constant speed

A force $\mechanical{F}$ acts at an angle $\mechanical{\theta}$ above the horizontal. Find $\mechanical{\mu}_{\mathrm{k}}$.

![[Kyle Kabasares - Newtonian Mechanics - Constant Speed Angled Pull.png|**Fig. 57** Forces on the box and the components of the applied force.]]

$$
\begin{aligned}
\sum \mechanical{F}_x&=\mechanical{F}\cos\mechanical{\theta}-\mechanical{f}_{\mathrm{k}}=0,\\
\sum \mechanical{F}_y&=\mechanical{F}_N+\mechanical{F}\sin\mechanical{\theta}-\mechanical{m}\mechanical{g}=0.
\end{aligned}
$$

Using $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{F}_N$ gives

$$
\mechanical{\mu}_{\mathrm{k}}=\frac{\mechanical{F}\cos\mechanical{\theta}}{\mechanical{m}\mechanical{g}-\mechanical{F}\sin\mechanical{\theta}}.
$$

##### Pulley with friction on the incline

Assume that $\mechanical{m}_1$ slides up the incline and $\mechanical{m}_2$ descends. The kinetic friction on $\mechanical{m}_1$ points down the incline.

![[Kyle Kabasares - Newtonian Mechanics - Incline Pulley with Friction.png|**Fig. 58** The pulley setup and the free-body diagrams of the two masses.]]

$$
\begin{aligned}
\sum \mechanical{F}_{1x}&=\mechanical{T}-\mechanical{f}_{\mathrm{k}}-\mechanical{m}_1\mechanical{g}\sin\mechanical{\theta}=\mechanical{m}_1\mechanical{a},\\
\sum \mechanical{F}_{1y}&=\mechanical{N}-\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}=0,\\
\sum \mechanical{F}_{2y}&=\mechanical{T}-\mechanical{m}_2\mechanical{g}=-\mechanical{m}_2\mechanical{a}.
\end{aligned}
$$

Since $\mechanical{f}_{\mathrm{k}}=\mechanical{\mu}_{\mathrm{k}}\mechanical{N}=\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}$, eliminate $\mechanical{T}$ using $\mechanical{T}=\mechanical{m}_2\mechanical{g}-\mechanical{m}_2\mechanical{a}$.

$$
\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\mechanical{g}\cos\mechanical{\theta}+\mechanical{m}_1\mechanical{g}\sin\mechanical{\theta}+\mechanical{m}_1\mechanical{a}=\mechanical{m}_2\mechanical{g}-\mechanical{m}_2\mechanical{a}.
$$

$$
\mechanical{a}=
\frac{(\mechanical{m}_2-\mechanical{\mu}_{\mathrm{k}}\mechanical{m}_1\cos\mechanical{\theta}-\mechanical{m}_1\sin\mechanical{\theta})\mechanical{g}}
{\mechanical{m}_2+\mechanical{m}_1}.
$$

Find the tension by substituting $\mechanical{a}$ back into $\mechanical{T}=\mechanical{m}_2\mechanical{g}-\mechanical{m}_2\mechanical{a}$.

##### Static friction between horizontally accelerated blocks

A horizontal force $\mechanical{F}$ pushes $\mechanical{m}_1$ against $\mechanical{m}_2$ on a frictionless floor. Find the minimum force for which $\mechanical{m}_2$ stays in place vertically. $\mechanical{F}_{12}$ is the normal force that $\mechanical{m}_1$ exerts on $\mechanical{m}_2$.

![[Kyle Kabasares - Newtonian Mechanics - Block Held by Vertical Static Friction.png|**Fig. 59** The applied force, the contact between the blocks, and the forces on the smaller block.]]

For vertical equilibrium, $\sum \mechanical{F}_y=\mechanical{f}_{\mathrm{s}}-\mechanical{m}_2\mechanical{g}=0$. At the threshold of slipping, $\mechanical{\mu}_{\mathrm{s}}\mechanical{F}_N=\mechanical{m}_2\mechanical{g}$.

The system accelerates at $\mechanical{a}=\mechanical{F}/(\mechanical{m}_1+\mechanical{m}_2)$. The normal force is the only horizontal force on $\mechanical{m}_2$, so

$$
\mechanical{F}_{12}=\mechanical{F}_N=\mechanical{m}_2\mechanical{a}=\frac{\mechanical{m}_2\mechanical{F}}{\mechanical{m}_1+\mechanical{m}_2}.
$$

Equating $\mechanical{\mu}_{\mathrm{s}}\mechanical{m}_2\mechanical{F}/(\mechanical{m}_1+\mechanical{m}_2)$ to $\mechanical{m}_2\mechanical{g}$ gives

$$
\mechanical{F}_{\min}=\frac{\mechanical{g}(\mechanical{m}_1+\mechanical{m}_2)}{\mechanical{\mu}_{\mathrm{s}}}.
$$

##### Friction related to rolling and walking

When walking, the foot pushes backward on the ground. By Newton's third law, the ground exerts a forward static friction force on the foot.

![[Kyle Kabasares - Newtonian Mechanics - Static Friction in Walking.png|**Fig. 60** The backward push of the foot and forward static friction from the ground.]]

##### Tires rolling and sliding motion

A driven tire pushes backward on the ground. By Newton's third law, static friction from the ground acts forward on the tire. For a box sliding to the right, friction acts to the left.

![[Kyle Kabasares - Newtonian Mechanics - Tire Traction and Sliding Block.png|**Fig. 61** Force directions for a driven tire and a sliding block.]]

##### Rolling friction

Model the rolling resistance as $\mechanical{f}_{\mathrm{r}}=\mechanical{\mu}_{\mathrm{r}}\mechanical{N}$. Look up $\mechanical{\mu}_{\mathrm{r}}$ for the surfaces. The sketch shows deformation at the contact, likening the tire to a wheel always rolling uphill.

![[Kyle Kabasares - Newtonian Mechanics - Deformation under a Rolling Tire.png|**Fig. 62** Sketch of the tire and ground deformation at contact.]]

##### Drag

Drag is friction from a fluid, such as air or water, interacting with an object. For large objects moving through air, a simple numerical rule is $\mechanical{D}\approx \tfrac14 \mechanical{A}\mechanical{v}^2$ with $\mechanical{D}$ in newtons, $\mechanical{A}$ in square meters, and $\mechanical{v}$ in meters per second. In this numerical rule, the factor $\tfrac14$ includes the units of density. A linear drag law applies for a liquid, $\mechanical{D}=\mechanical{b}\mechanical{v}$, with the drag coefficient $\mechanical{b}$ depending on the object.

##### Skydiving and terminal velocity

Use the quadratic air drag rule $\mechanical{D}=\tfrac14 \mechanical{A}\mechanical{v}^2$, where $\mechanical{A}$ is the person's cross-sectional area. With upward positive,

$$
\sum \mechanical{F}_y=\mechanical{D}-\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{a}_y,
\qquad
\mechanical{a}_y=\frac{\mechanical{D}}{\mechanical{m}}-\mechanical{g}=\frac{\mechanical{A}\mechanical{v}^2}{4\mechanical{m}}-\mechanical{g}.
$$

![[Kyle Kabasares - Newtonian Mechanics - Skydiver Drag and Cross Section.png|**Fig. 63** Drag, weight, and cross-sectional area for the falling person.]]

At terminal velocity, upward drag balances downward weight, so the net force and acceleration vanish. The terminal speed in this model is $\mechanical{v}_{\mathrm{term}}=\sqrt{4\mechanical{m}\mechanical{g}/\mechanical{A}}$, with the same units implicit in the coefficient as in the drag rule above.

##### Discussion problems: ropes, drag, and connected masses

1(a–b). A horizontal tension $\mechanical{T}$ and a rope force $\mechanical{F}_{\mathrm{r}}$ directed $70^\circ$ above the leftward horizontal hold a mass in equilibrium.

![[Kyle Kabasares - Newtonian Mechanics - Horizontal and Angled Rope Equilibrium.png|**Fig. 64** Applied tensions and weight for the hanging object.]]

$$
\mechanical{T}-\mechanical{F}_{\mathrm{r}}\cos70^\circ=0,
\qquad
\mechanical{F}_{\mathrm{r}}\sin70^\circ-\mechanical{m}\mechanical{g}=0.
$$

The notes record $\mechanical{F}_{\mathrm{r}}\approx114\,\unit{N}$ and $\mechanical{T}=72.2\,\unit{N}$. Using the written inputs $\mechanical{m}=9\,\unit{kg}$ and $70^\circ$ gives $\mechanical{F}_{\mathrm{r}}=\mechanical{m}\mechanical{g}/\sin70^\circ\approx93.9\,\unit{N}$ and $\mechanical{T}=\mechanical{F}_{\mathrm{r}}\cos70^\circ\approx32.1\,\unit{N}$.

4(a). For a $50\,\unit{kg}$ person falling at $20\,\unit{m/s}$, use quadratic air drag $\mechanical{F}_{\mathrm{air}}=\mechanical{b}\mechanical{v}^2$ with $\mechanical{b}=0.3\,\unit{kg/m}$. Take upward as positive.

![[Kyle Kabasares - Newtonian Mechanics - Quadratic Air Drag Force Diagram.png|**Fig. 65** Upward air resistance and downward weight.]]

$$
\mechanical{a}_y=\frac{\mechanical{b}\mechanical{v}^2-\mechanical{m}\mechanical{g}}{\mechanical{m}}
=\frac{(0.3)(20)^2-(50)(9.8)}{50}\,\unit{m/s^2}
=-7.4\,\unit{m/s^2}.
$$

4(b). At terminal speed, $\mechanical{b}\mechanical{v}^2-\mechanical{m}\mechanical{g}=0$, so $\mechanical{v}_{\mathrm{term}}=\sqrt{\mechanical{m}\mechanical{g}/\mechanical{b}}=40.4\,\unit{m/s}$.

4(c). The net force is zero because the acceleration is zero.

4(d). The speed levels off near $40\,\unit{m/s}$, and the magnitude of the acceleration tends to zero. For a fall from rest with drag $\mechanical{b}\mechanical{v}^2$, Newton's second law $\mechanical{m}\,\mathrm{d}\mechanical{v}/\mathrm{d}t=\mechanical{m}\mechanical{g}-\mechanical{b}\mechanical{v}^2$ has the solution

$$
\mechanical{v}(t)=\mechanical{v}_{\mathrm{term}}\tanh\!\left(\frac{\mechanical{g}t}{\mechanical{v}_{\mathrm{term}}}\right),
\qquad
\lvert\mechanical{a}(t)\rvert=\mechanical{g}\left[1-\left(\frac{\mechanical{v}}{\mechanical{v}_{\mathrm{term}}}\right)^2\right].
$$

At the start, $\mechanical{a}=\mechanical{g}$, because there is no drag at $\mechanical{v}=0$. After a few multiples of $\mechanical{v}_{\mathrm{term}}/\mechanical{g}\approx4.1\,\unit{s}$, the speed is almost $\mechanical{v}_{\mathrm{term}}$.

```graph
bounds: [-1.6, 47, 16.6, -7]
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
  {type: line, def: [[0, 40.4], [15, 40.4]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: [f:40.4*tanh(9.8*x/40.4), 0, 15], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: [f:4*9.8*(1-tanh(9.8*x/40.4)**2), 0, 15], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2.5, dash: 2}},
  {type: text, def: [14.8, 41.2, 'v<sub>term</sub> = 40.4 m/s'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom', strokeColor: '#6b7280'}},
  {type: text, def: [6.5, 33, 'speed v (m/s)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top', strokeColor: '#2563eb'}},
  {type: text, def: [5.5, 14, '|a| (scale: 10 = 2.5 m/s²)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [16.4, -3.6, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}}
]
```

**Fig. 66** Fall from rest of the $50\,\unit{kg}$ person with quadratic drag $\mechanical{b}=0.3\,\unit{kg/m}$. The speed (blue) approaches the terminal speed $40.4\,\unit{m/s}$. The magnitude of the acceleration (red, dashed, drawn four times larger: 10 on the vertical axis is $2.5\,\unit{m/s^2}$) starts at $\mechanical{g}=9.8\,\unit{m/s^2}$ and decreases to zero.

4(e). Solve the terminal-speed condition for $\mechanical{b}$. The page records $\mechanical{b}=\mechanical{m}\mechanical{g}/\mechanical{v}^2=13.6\,\unit{kg/m}$. The page does not state the speed used. With $\mechanical{m}=50\,\unit{kg}$, this value corresponds to $\mechanical{v}\approx6.0\,\unit{m/s}$.

5. A block $\mechanical{M}$ on an incline is attached over a pulley to a hanging mass $\mechanical{m}$. For $\mechanical{M}$, the component equations are $\mechanical{T}-\mechanical{M}\mechanical{g}\sin\mechanical{\theta}=\mechanical{M}\mechanical{a}$ along the incline and $\mechanical{N}-\mechanical{M}\mechanical{g}\cos\mechanical{\theta}=0$ perpendicular to it. The hanging mass has upward tension and downward weight.

![[Kyle Kabasares - Newtonian Mechanics - Discussion Incline Pulley.png|**Fig. 67** The pulley setup and force diagram for the block on the incline.]]
![[Kyle Kabasares - Newtonian Mechanics - Discussion Hanging Mass.png|**Fig. 68** Forces on the hanging mass.]]

8(a–b). The diagram labels an upward normal force, downward weight, and a downward arrow marked $\mechanical{F}_{\mathrm{leg}}$. The calculation uses $\sum \mechanical{F}_y=\mechanical{N}-\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{a}_y$ and gives $\mechanical{N}=\mechanical{m}\mechanical{g}+\mechanical{m}\mechanical{a}_y=1{,}157\,\unit{N}$.

![[Kyle Kabasares - Newtonian Mechanics - Discussion Normal Force.png|**Fig. 69** The force sketch for problem 8.]]

9(a). Masses $\mechanical{m}_3,\mechanical{m}_2,\mechanical{m}_1,\mechanical{M}$ are connected in a line, with tensions $\mechanical{T}_2,\mechanical{T}_1,\mechanical{T}$ between successive blocks. The notes write $\sum \mechanical{F}=(\mechanical{m}_3+\mechanical{m}_2+\mechanical{m}_1+\mechanical{M})\mechanical{a}$ and put $\mechanical{T}$ in the numerator of the expression for $\mechanical{a}$. For the entire four-block system, the numerator is the net external force. The diagram labels $\mechanical{T}$ at an internal connection.

![[Kyle Kabasares - Newtonian Mechanics - Four Connected Masses.png|**Fig. 70** Arrangement of the four masses and three connecting tensions.]]

9(b). The equations for $\mechanical{m}_1$, $\mechanical{m}_2$, and $\mechanical{m}_3$ are

$$
\mechanical{T}-\mechanical{T}_1=\mechanical{m}_1\mechanical{a},
\qquad
\mechanical{T}_1-\mechanical{T}_2=\mechanical{m}_2\mechanical{a},
\qquad
\mechanical{T}_2=\mechanical{m}_3\mechanical{a}.
$$

Thus $\mechanical{T}_2=\mechanical{m}_3\mechanical{a}$ and $\mechanical{T}_1=\mechanical{m}_2\mechanical{a}+\mechanical{T}_2=(\mechanical{m}_2+\mechanical{m}_3)\mechanical{a}$.

![[Kyle Kabasares - Newtonian Mechanics - Force Diagrams for Three Connected Masses.png|**Fig. 71** Tensions on each of the three trailing masses.]]

##### Quadratic drag force

The general quadratic drag law is

$$
\mechanical{D}=\tfrac12 C\mechanical{\rho}\mechanical{A}\mechanical{v}^{\,2}.
$$

$C$ depends on the object and $\mechanical{\rho}$ is the fluid density, about $1.2\,\unit{kg/m^3}$ for air. Equating drag to weight gives $\mechanical{v}_{\mathrm{term}}=\sqrt{2\mechanical{m}\mechanical{g}/(C\mechanical{\rho} \mechanical{A})}$.

##### Object moving horizontally through a liquid

For linear drag, $\sum \mechanical{F}_x=-\mechanical{b}\mechanical{v}_x=\mechanical{m}\,\mathrm{d}\mechanical{v}_x/\mathrm{d}t$. Separate the variables and integrate from the initial speed $\mechanical{v}_0$:

$$
-\frac{\mechanical{b}}{\mechanical{m}}\int_0^t\mathrm{d}t'
=\int_{\mechanical{v}_0}^{\mechanical{v}_x}\frac{\mathrm{d}\mechanical{v}}{\mechanical{v}},
\qquad
-\frac{\mechanical{b}t}{\mechanical{m}}=\ln\left\lvert\frac{\mechanical{v}_x}{\mechanical{v}_0}\right\rvert,
\qquad
\mechanical{v}_x(t)=\mechanical{v}_0e^{-\mechanical{b}t/\mechanical{m}}.
$$

##### Car coasting uphill

Calculate the acceleration including rolling resistance and drag. Take uphill as positive.

![[Kyle Kabasares - Newtonian Mechanics - Car Coasting Uphill.png|**Fig. 72** The car and the directions of drag, rolling resistance, and weight components.]]

$$
\begin{aligned}
\sum \mechanical{F}_y&=\mechanical{N}-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}=0,\\
\sum \mechanical{F}_x&=-\mechanical{D}-\mechanical{f}_{\mathrm{r}}-\mechanical{m}\mechanical{g}\sin\mechanical{\theta}=\mechanical{m}\mechanical{a}.
\end{aligned}
$$

Use the numerical rule $\mechanical{D}=\tfrac14 \mechanical{A}\mechanical{v}^2$ and $\mechanical{f}_{\mathrm{r}}=\mechanical{\mu}_{\mathrm{r}}\mechanical{N}$. The acceleration points downhill:

$$
\mechanical{a}=-\frac{\mechanical{A}\mechanical{v}^2}{4\mechanical{m}}-\mechanical{\mu}_{\mathrm{r}}\mechanical{g}\cos\mechanical{\theta}-\mechanical{g}\sin\mechanical{\theta}.
$$

##### Circular motion revisited

A ball swings in a vertical circle on a string. If the string is cut at the point shown, the ball initially follows direction B, tangent to the circle.

![[Kyle Kabasares - Newtonian Mechanics - String Cut during Circular Motion.png|**Fig. 73** Candidate directions A–D immediately after the string is cut.]]

The centripetal force is the inward component of the net force. It results from the forces acting on the object and produces centripetal acceleration $\mechanical{a}_{\mathrm{c}}$.

$$
\mechanical{F}_{\mathrm{c}}=\mechanical{m}\mechanical{a}_{\mathrm{c}}
=\frac{\mechanical{m}\mechanical{v}^{\,2}}{\mechanical{r}}.
$$

##### Car on a flat circular track

A $1{,}000\,\unit{kg}$ car travels at $20\,\unit{m/s}$ around a flat track of radius $150\,\unit{m}$. Road friction on the tires supplies the centripetal force. Find the minimum $\mechanical{\mu}_{\mathrm{s}}$.

![[Kyle Kabasares - Newtonian Mechanics - Normal Force on Flat Circular Track.png|**Fig. 74** Vertical force balance on the flat track.]]

At the threshold of slipping,

$$
\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}}=\mechanical{f}_{\mathrm{s,max}}=\mechanical{\mu}_{\mathrm{s}}\mechanical{N}=\mechanical{\mu}_{\mathrm{s}}\mechanical{m}\mechanical{g},
\qquad
\mechanical{\mu}_{\mathrm{s,min}}=\frac{\mechanical{v}^2}{\mechanical{g}\mechanical{r}}.
$$

##### Car over hills and valleys

Find the normal force on a car of mass $\mechanical{m}$ and speed $\mechanical{v}$. At the top of a hill, the centripetal force is downward, so $\mechanical{N}-\mechanical{m}\mechanical{g}=-\mechanical{F}_{\mathrm{c}}$ and the car feels lighter. At the bottom of a valley, $\mechanical{N}-\mechanical{m}\mechanical{g}=\mechanical{F}_{\mathrm{c}}$ and the car feels heavier.

![[Kyle Kabasares - Newtonian Mechanics - Hill and Valley Normal Forces.png|**Fig. 75** Normal force and weight at the crest and the bottom of the valley.]]

For a crest with radius of curvature $\mechanical{r}$,

$$
\mechanical{N}=\mechanical{m}\mechanical{g}-\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}}=\mechanical{m}\left(\mechanical{g}-\frac{\mechanical{v}^2}{\mechanical{r}}\right).
$$

At the speed for loss of contact, $\mechanical{N}=0$, so $\mechanical{v}=\sqrt{\mechanical{g}\mechanical{r}}$.

##### Ball on a string moving in a horizontal circle

Find the tension and speed given the angle $\mechanical{\theta}$ between the string and vertical. The string length is $\mechanical{L}$ and the horizontal circle has radius $\mechanical{r}=\mechanical{L}\sin\mechanical{\theta}$.

![[Kyle Kabasares - Newtonian Mechanics - Conical Pendulum.png|**Fig. 76** The string, circle radius, and components of the tension.]]

$$
\sum \mechanical{F}_y=\mechanical{T}\cos\mechanical{\theta}-\mechanical{m}\mechanical{g}=0,
\qquad
\sum \mechanical{F}_x=\mechanical{T}\sin\mechanical{\theta}=\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}}.
$$

$$
\mechanical{T}=\frac{\mechanical{m}\mechanical{g}}{\cos\mechanical{\theta}},
\qquad
\lvert\mechanical{v}\rvert=\sqrt{\mechanical{g}\mechanical{r}\tan\mechanical{\theta}}.
$$

##### Car on a frictionless banked curve

Find the speed needed to follow the curve without sliding. Keep the axes horizontal and vertical, with $+\mechanical{x}$ directed inward. For bank angle $\mechanical{\theta}$, $\mechanical{N}_x=\mechanical{N}\sin\mechanical{\theta}$ and $\mechanical{N}_y=\mechanical{N}\cos\mechanical{\theta}$.

![[Kyle Kabasares - Newtonian Mechanics - Frictionless Banked Curve.png|**Fig. 77** Banked track and the normal force resolved into radial and vertical components.]]

$$
\sum \mechanical{F}_y=\mechanical{N}\cos\mechanical{\theta}-\mechanical{m}\mechanical{g}=0,
\qquad
\sum \mechanical{F}_x=\mechanical{N}\sin\mechanical{\theta}=\frac{\mechanical{m}\mechanical{v}^2}{\mechanical{r}}.
$$

From $\mechanical{N}=\mechanical{m}\mechanical{g}/\cos\mechanical{\theta}$, the radial equation gives $\mechanical{g}\tan\mechanical{\theta}=\mechanical{v}^2/\mechanical{r}$. The required speed is

$$
\mechanical{v}=\sqrt{\mechanical{g}\mechanical{r}\tan\mechanical{\theta}}.
$$

##### Dot product

The dot product, or scalar product, is one way to multiply vectors:

$$
\vec A\cdot\vec B=AB\cos\theta.
$$

$A$ and $B$ denote magnitudes and $\theta$ is the angle between the vectors when placed tail to tail. The geometric interpretation is the magnitude of $\vec A$ times the signed component of $\vec B$ along $\vec A$, which is $B\cos\theta$. The result is a scalar.

![[Kyle Kabasares - Newtonian Mechanics - Dot Product Projection.png|**Fig. 78** Projection of vector B onto the direction of vector A.]]

For $\vec A=3\hat{\imath}+7\hat{\jmath}-5\hat{k}$ and $\vec B=-2\hat{\imath}-3\hat{\jmath}+4\hat{k}$, products of different basis vectors vanish. Each basis vector dotted with itself gives one. The surviving terms give

$$
\vec A\cdot\vec B=(3)(-2)+(7)(-3)+(-5)(4)=-6-21-20=-47.
$$

The magnitudes are $A=\sqrt{3^2+7^2+(-5)^2}=\sqrt{83}$ and $B=\sqrt{(-2)^2+(-3)^2+4^2}=\sqrt{29}$. Find the angle from

$$
\theta=\arccos\left(\frac{\vec A\cdot\vec B}{AB}\right)
=\arccos\left(\frac{-47}{\sqrt{83}\sqrt{29}}\right)
=\arccos(-0.958)\approx163^\circ.
$$

The dot product is negative, so the angle between the vectors is larger than $90^\circ$. The vectors point in nearly opposite directions.

## Appendix: projectile problems

The problems below come from the same course pages, but they are kinematics problems without forces. They belong with [[Kinematics, projectiles, and circular motion problems]].

##### Problem 4.44

The problem statement and the launch data ($\mechanical{v}_{0x}=15\,\unit{m/s}$, $\mechanical{v}_{0y}\simeq26\,\unit{m/s}$, flight time $3.6\,\unit{s}$) are in [[Kinematics, projectiles, and circular motion problems]].

(a) Cliff height. At $t=3.6\,\unit{s}$, $\mechanical{y}_f=\mechanical{y}_0+\mechanical{v}_{0y}t+\tfrac12\mechanical{a}_yt^2=(26)(3.6)-(4.9)(3.6)^2=30.096\,\unit{m}$.

(b) Apex. With $\mechanical{v}_{0y}=26\,\unit{m/s}$ and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$, the vertical velocity reaches zero at $t=-\mechanical{v}_{0y}/\mechanical{a}_y=2.65\,\unit{s}$. The height is $-\mechanical{v}_{0y}^2/(2\mechanical{a}_y)=34.48\,\unit{m}$. The time from the apex to the cliff is $3.6-2.65=0.95\,\unit{s}$.

(c) Velocity at the cliff. From the apex, the vertical velocity becomes $\mechanical{a}_y(0.95\,\unit{s})\simeq-9.4\,\unit{m/s}$. The horizontal component is still $15\,\unit{m/s}$. The speed is $\sqrt{(-9.4)^2+15^2}\,\unit{m/s}\simeq17.7\,\unit{m/s}$.

![[Kyle Kabasares - Newtonian Mechanics - Velocity at the cliff.png|**Fig. 79** Horizontal and vertical velocity components on arrival at the cliff.]]

##### Problems 4.45 to 4.79

**4.45.** Launch at $17\,\unit{m/s}$ and $4.7^\circ$ from height $2\,\unit{m}$. An obstacle $7\,\unit{m}$ away has height $1\,\unit{m}$. The initial components are $\mechanical{v}_{0x}=17\cos4.7^\circ\simeq16.9\,\unit{m/s}$ and $\mechanical{v}_{0y}=17\sin4.7^\circ\simeq1.4\,\unit{m/s}$. The horizontal travel takes $7/16.9\simeq0.41\,\unit{s}$. The height is $2+(1.4)(0.41)-(4.9)(0.41)^2\simeq1.75\,\unit{m}$, a clearance of $0.75\,\unit{m}$. The handwritten vertical speed calculation squares $1.4$. The velocity equation gives $\mechanical{v}_{fy}=1.4-(9.8)(0.41)\simeq-2.62\,\unit{m/s}$.

![[Kyle Kabasares - Newtonian Mechanics - Projectile obstacle clearance.png|**Fig. 80** Launch geometry for the obstacle-clearance problem.]]

**4.49.** Launch at $6\,\unit{m/s}$ and $15^\circ$ below horizontal from $2.8\,\unit{m}$ above the landing level. Use $\mechanical{v}_{0x}=6\cos15^\circ\simeq5.8\,\unit{m/s}$ and $\mechanical{v}_{0y}=-6\sin15^\circ\simeq-1.55\,\unit{m/s}$. The positive root of $0=2.8-1.55t-4.9t^2$ is $t\simeq0.61\,\unit{s}$. The horizontal range is $(5.8)(0.61)\simeq3.538\,\unit{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Downward launch.png|**Fig. 81** Downward launch and its $2.8\,\unit{m}$ change in height.]]

**4.50(a).** The projectile launches at $20\,\unit{m/s}$ and $20^\circ$ from a cliff $28\,\unit{m}$ high. Its components are $\mechanical{v}_{0x}=20\cos20^\circ\simeq18.8\,\unit{m/s}$ and $\mechanical{v}_{0y}=20\sin20^\circ\simeq6.8\,\unit{m/s}$. Solve $0=28+6.8t-4.9t^2$ for the positive root $t\simeq3.2\,\unit{s}$. The horizontal distance is $(18.8)(3.2)\,\unit{m}\simeq60.2\,\unit{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Launch from a cliff.png|**Fig. 82** Projectile launched at $20^\circ$ from a $28\,\unit{m}$ cliff.]]

**4.50(b).** From $\mechanical{v}_{fy}^2=\mechanical{v}_{0y}^2+2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)$, the vertical impact speed is $24.4\,\unit{m/s}$ downward. Combining with the constant horizontal component gives $\sqrt{24.4^2+18.8^2}\,\unit{m/s}\simeq30.8\,\unit{m/s}$.

**4.57.** The centripetal acceleration is $\mechanical{a}_c=\mechanical{v}^2/\mechanical{r}$. The handwritten expression $\mechanical{m}\mechanical{v}^2/\mechanical{r}$ gives the corresponding force. At fixed speed, halving $\mechanical{r}$ doubles the acceleration. At fixed radius, doubling $\mechanical{v}$ multiplies it by four.

**4.60.** For a speed of $20\,\unit{m/s}$ and centripetal acceleration $1.5\mechanical{g}=14.7\,\unit{m/s^2}$, the radius is $\mechanical{r}=\mechanical{v}^2/\mechanical{a}_c=20^2/14.7\simeq27.2\,\unit{m}$.

**4.62.** Add Earth's radius to the satellite altitude to obtain the orbital radius $\mechanical{r}=6.37\times10^6+3.58\times10^7=4.217\times10^7\,\unit{m}$. For period $\signal{T}=86{,}400\,\unit{s}$, the speed is $\mechanical{v}=2\pi \mechanical{r}/\signal{T}\simeq3066.7\,\unit{m/s}$. The centripetal acceleration is $\mechanical{v}^2/\mechanical{r}\simeq0.223\,\unit{m/s^2}$.

**4.79.** The object leaves horizontally and lands $52\,\unit{m}$ away, with its velocity directed $3^\circ$ below the horizontal at impact. Take the ground as $\mechanical{y}_f=0$. The horizontal acceleration and initial vertical velocity are both zero. The vertical acceleration is $-9.8\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Horizontal Launch at Three Degrees.png|**Fig. 83** Horizontal launch and the velocity components at impact.]]

The kinematics equations are $\mechanical{v}_f=\mechanical{v}_0+\mechanical{a}t$, $\mechanical{v}_f^2=\mechanical{v}_0^2+2\mechanical{a}(\mechanical{x}_f-\mechanical{x}_0)$, and $\mechanical{x}_f=\mechanical{x}_0+\mechanical{v}_0t+\frac12\mechanical{a}t^2$. From the impact velocity triangle,

$$
\lvert \mechanical{v}_{fy}\rvert=\mechanical{g}t=\mechanical{v}_x\tan 3^\circ,
\qquad
t=\frac{52\,\unit{m}}{\mechanical{v}_x}.
$$

$$
\mechanical{v}_x^2\tan 3^\circ=(52\,\unit{m})\mechanical{g},
\qquad
\mechanical{v}_x=\sqrt{\frac{(52\,\unit{m})\mechanical{g}}{\tan 3^\circ}}=98.6\,\unit{m/s}.
$$

##### Week 4 worksheet: projectiles

1(a). A projectile leaves horizontally from $24\,\unit{m}$ above the ground and lands $18\,\unit{m}$ away. Take $\mechanical{x}_0=0$, $\mechanical{y}_f=0$, $\mechanical{v}_{0y}=0$, and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Twenty Four Meter Horizontal Launch.png|**Fig. 84** Horizontal launch from a ledge and the landing point.]]

$$
0=\mechanical{y}_0+\tfrac12\mechanical{a}_yt^2
\quad\Longrightarrow\quad
t=\sqrt{\frac{-2\mechanical{y}_0}{\mechanical{a}_y}}=2.2\,\unit{s},
\qquad
\mechanical{v}_x=\frac{18\,\unit{m}}{2.2\,\unit{s}}=8.2\,\unit{m/s}.
$$

1(b). The horizontal velocity is constant, so $\mechanical{v}_{fx}=8.2\,\unit{m/s}$. The vertical component at impact is $\mechanical{v}_{fy}=\mechanical{v}_{0y}+\mechanical{a}_yt=(-9.8)(2.2)\,\unit{m/s}=-21.6\,\unit{m/s}$.

2(a). Launch at $23\,\unit{m/s}$ at $37^\circ$ above horizontal from a height of $2\,\unit{m}$.

![[Kyle Kabasares - Newtonian Mechanics - Thirty Seven Degree Launch Components.png|**Fig. 85** Launch velocity and its horizontal and vertical components.]]

$$
\mechanical{v}_x=23\cos37^\circ\,\unit{m/s}=18.4\,\unit{m/s},
\qquad
\mechanical{v}_{0y}=23\sin37^\circ\,\unit{m/s}=13.8\,\unit{m/s}.
$$

At impact, $\mechanical{y}_f=0$, and with numerical values in SI units,

$$
0=\mechanical{y}_0+\mechanical{v}_{0y}t+\tfrac12 \mechanical{a}_y t^2=2+13.8t-4.9t^2.
$$

$$
t=\frac{-13.8\pm\sqrt{13.8^2-4(-4.9)(2)}}{2(-4.9)}
\quad\Longrightarrow\quad
t\approx -0.13\,\unit{s}\ \text{or}\ 2.95\,\unit{s}.
$$

The flight time is about $2.95\,\unit{s}$.

2(b). The range is $\mechanical{x}=\mechanical{v}_xt=(18.4\,\unit{m/s})(2.95\,\unit{s})=54.3\,\unit{m}$.

2(c). At maximum height, $\mechanical{v}_{fy}=0$. Starting at $\mechanical{y}_0=2\,\unit{m}$ with $\mechanical{v}_{0y}=13.8\,\unit{m/s}$ and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$ gives

$$
0=\mechanical{v}_{0y}+\mechanical{a}_yt,
\qquad
t=-\frac{\mechanical{v}_{0y}}{\mechanical{a}_y}=1.4\,\unit{s}.
$$

$$
\mechanical{y}_f=\mechanical{y}_0+\mechanical{v}_{0y}t+\tfrac12\mechanical{a}_yt^2
=[2+(13.8)(1.4)-(4.9)(1.4)^2]\,\unit{m}=11.7\,\unit{m}.
$$

2(d). At impact, $\mechanical{v}_x=18.4\,\unit{m/s}$ and $\mechanical{v}_{fy}=\mechanical{v}_{0y}+\mechanical{a}_yt=[13.8+(-9.8)(2.95)]\,\unit{m/s}=-15.1\,\unit{m/s}$.

##### Projectile launched at 45°

Find the launch speed for a projectile that passes through a point $20\,\unit{m}$ away and $4\,\unit{m}$ above its starting point. The launch angle is $45^\circ$, $\mechanical{x}_0=\mechanical{y}_0=0$, and $\mechanical{a}_y=-9.8\,\unit{m/s^2}$.

![[Kyle Kabasares - Newtonian Mechanics - Projectile Reaching Four Meter Wall.png|**Fig. 86** Launch from ground level toward the top of the wall.]]

Use $\mechanical{v}_x=\mechanical{v}_0\cos45^\circ$, $\mechanical{v}_{0y}=\mechanical{v}_0\sin45^\circ$, and $t=(20\,\unit{m})/(\mechanical{v}_0\cos45^\circ)$. The handwritten calculation combines $\mechanical{v}_{fy}=\mechanical{v}_{0y}+\mechanical{a}_yt$ and $\mechanical{v}_{fy}^2=\mechanical{v}_{0y}^2+2\mechanical{a}_y(\mechanical{y}_f-\mechanical{y}_0)$. It drops the cross term on squaring and boxes $\mechanical{v}_0=\sqrt{980}\,\unit{m/s}=31.3\,\unit{m/s}$. Using vertical displacement with the same time of flight gives

$$
\mechanical{y}_f=(20\,\unit{m})\tan45^\circ-\frac{\mechanical{g}(20\,\unit{m})^2}{2\mechanical{v}_0^2\cos^2 45^\circ},
\qquad
\mechanical{v}_0\approx 15.7\,\unit{m/s}.
$$

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{F}$, $\mechanical{\vec F}$ | $\unit{N}$ | Force | Interaction that changes momentum. |
| $\mechanical{F}_{\mathrm{c}}$ | $\unit{N}$ | Centripetal force | Inward component of the net force in circular motion. |
| $\mechanical{F}_{\mathrm{r}}$ | $\unit{N}$ | Rope force | Force of the angled rope in the discussion problem. |
| $\mechanical{T}$, $\mechanical{T}_1$, $\mechanical{T}_2$ | $\unit{N}$ | Tension | Force in a rope, chain, or similar connection. |
| $\mechanical{N}$, $\mechanical{F}_N$ | $\unit{N}$ | Normal force | Contact force perpendicular to the supporting surface. |
| $\mechanical{f}_{\mathrm{s}}$, $\mechanical{f}_{\mathrm{k}}$ | $\unit{N}$ | Static and kinetic friction | Friction on a body at rest, up to its maximum, and on a sliding body. |
| $\mechanical{\mu}_{\mathrm{s}}$, $\mechanical{\mu}_{\mathrm{k}}$ | $1$ | Friction coefficients | Ratio of maximum static or kinetic friction to normal force. |
| $\mechanical{a}$, $\mechanical{a}_x$, $\mechanical{a}_y$ | $\unit{m/s^2}$ | Acceleration | Rate of change of velocity and its components. |
| $\mechanical{a}_{\mathrm{c}}$ | $\unit{m/s^2}$ | Centripetal acceleration | Acceleration toward the center of a circular path, $\mechanical{v}^2/\mechanical{r}$. |
| $\mechanical{v}$, $\mechanical{v}_0$, $\mechanical{v}_x$ | $\unit{m/s}$ | Velocity | Rate of change of position, its initial value, and its components. |
| $\mechanical{v}_{\mathrm{term}}$ | $\unit{m/s}$ | Terminal speed | Speed at which drag balances weight. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{h}$ | $\unit{m}$ | Position and height | Horizontal and vertical position of the body. |
| $\mechanical{r}$, $\mechanical{L}$ | $\unit{m}$ | Radius and length | Radius of a circular path or curvature, and string length. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Angle | Angle of an incline, a rope, or a string. |
| $t$ | $\unit{s}$ | Time | Time since the start of the motion. |
| $\signal{T}$ | $\unit{s}$ | Period | Time for one orbit in problem 4.62. |
| $\mechanical{g}$ | $\unit{m/s^2}$ | Gravitational acceleration | Local acceleration of free fall. |
| $\mechanical{m}$, $\mechanical{M}$, $\mechanical{m}_i$ | $\unit{kg}$ | Mass | Proportionality between net force and acceleration. |
| $\mechanical{\vec W}$, $\mechanical{W}$ | $\unit{N}$ | Weight | Gravitational force on an object. |
| $\mechanical{f}_{\mathrm{r}}$ | $\unit{N}$ | Rolling resistance | Effective force opposing rolling. |
| $\mechanical{\mu}_{\mathrm{r}}$ | $1$ | Rolling resistance coefficient | Ratio of rolling resistance to normal force in the model used here. |
| $\mechanical{D}$ | $\unit{N}$ | Drag force magnitude | Fluid resistance at speed $\mechanical{v}$ relative to the fluid. |
| $\mechanical{b}$ | $\unit{kg/s}$ | Linear drag coefficient | Proportionality factor in $\mechanical{D}=\mechanical{b}\mechanical{v}$. |
| $\mechanical{b}$ | $\unit{kg/m}$ | Quadratic drag coefficient | Proportionality factor in $\mechanical{D}=\mechanical{b}\mechanical{v}^2$. |
| $C$ | $1$ | Drag coefficient | Dimensionless factor in the quadratic drag law. |
| $\mechanical{\rho}$ | $\unit{kg/m^3}$ | Fluid density | Mass per volume of the surrounding fluid. |
| $\mechanical{A}$ | $\unit{m^2}$ | Cross-sectional area | Area presented to the flow in the drag model. |

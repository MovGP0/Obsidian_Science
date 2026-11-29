---
title: "Vector kinematics and moving polar bases"
---

> [!TLDR]
> Vector algebra (components, dot and cross products) and vector derivatives, applied to planar polar coordinates. The polar unit vectors turn with the particle, which adds terms to the velocity and acceleration.

## Vector algebra

### Components and basis vectors

![[Kyle Kabasares - Classical Mechanics - Cartesian and spherical position.png|**Fig. 1** Cartesian components locate point P by its projections. The upper spherical sketch marks the polar angle with ψ and the azimuth with θ.]]

The Cartesian position vector can be written as $\mechanical{\vec r}=(\mechanical{x},\mechanical{y},\mechanical{z})=(\mechanical{r}_1,\mechanical{r}_2,\mechanical{r}_3)$. The basis vectors $\hat{x}$, $\hat{y}$, and $\hat{z}$ are also written $\hat e_1$, $\hat e_2$, and $\hat e_3$.

$$
\mechanical{\vec r}=\sum_{i=1}^3\mechanical{r}_i\hat e_i,
\qquad
\mechanical{\vec v}
=\mechanical{v}_x\hat{x}+\mechanical{v}_y\hat{y}+\mechanical{v}_z\hat{z}
=(\mechanical{v}_x,\mechanical{v}_y,\mechanical{v}_z).
$$

### Vector addition and scaling

Add vectors by collecting the components along each basis vector.

$$
\begin{aligned}
\mechanical{\vec r}+\vec s
&=\sum_{i=1}^3\mechanical{r}_i\hat e_i+\sum_{i=1}^3s_i\hat e_i\\
&=\sum_{i=1}^3(\mechanical{r}_i+s_i)\hat e_i\\
&=(\mechanical{r}_1+s_1,\mechanical{r}_2+s_2,\mechanical{r}_3+s_3).
\end{aligned}
$$

Geometrically, put the tail of $\vec s$ at the head of $\mechanical{\vec r}$. The sum extends from the tail of $\mechanical{\vec r}$ to the head of $\vec s$.

If two forces act on the same body, their sum determines its acceleration.

$$
\begin{aligned}
\mechanical{\vec F}_{\mathrm{net}}
&=\mechanical{\vec F}_a+\mechanical{\vec F}_b
=\mechanical{m}\mechanical{\vec a},\\
\mechanical{\vec F}_{\mathrm{net}}
&=(\mechanical{F}_{a1}+\mechanical{F}_{b1},
\mechanical{F}_{a2}+\mechanical{F}_{b2})\quad\text{in two dimensions}.
\end{aligned}
$$

A scalar multiplier $c$ scales each component, so $c\mechanical{\vec r}=\sum_{i=1}^3c\mechanical{r}_i\hat e_i$. The direction is unchanged for $c>0$ and reverses for $c<0$. The length increases when $\lvert c\rvert>1$ and decreases when $\lvert c\rvert<1$.

### Dot product

The scalar product, also called the dot product or inner product, of two vectors is

$$
\mechanical{\vec r}\cdot\vec s
=\lvert\mechanical{\vec r}\rvert\lvert\vec s\rvert\cos\theta
=\mechanical{r}_1s_1+\mechanical{r}_2s_2+\mechanical{r}_3s_3
=\sum_{i=1}^3\mechanical{r}_is_i,
$$

where $\theta$ is the angle between the vectors. Geometrically, $\vec A\cdot\vec B=(A\cos\theta)B$: the projection of $\vec A$ onto the direction of $\vec B$, multiplied by the length of $\vec B$.

The component formula follows from the orthonormal basis, $\hat e_i\cdot\hat e_j=\delta_{ij}$. For example, $\mechanical{r}_1\hat e_1\cdot s_1\hat e_1=\mechanical{r}_1s_1$, while the products of $\mechanical{r}_1\hat e_1$ with $s_2\hat e_2$ and $s_3\hat e_3$ vanish. Expanding gives

$$
\left(\sum_{i=1}^3\mechanical{r}_i\hat e_i\right)\cdot
\left(\sum_{j=1}^3s_j\hat e_j\right)
=\sum_{i=1}^3\mechanical{r}_is_i.
$$

A vector makes zero angle with itself, so its magnitude is

$$
\mechanical{r}=\lvert\mechanical{\vec r}\rvert
=\sqrt{\mechanical{\vec r}\cdot\mechanical{\vec r}}
=\sqrt{\mechanical{r}_1^2+\mechanical{r}_2^2+\mechanical{r}_3^2}.
$$

The dot product distributes over addition, $\mechanical{\vec r}\cdot(\vec s+\vec q)=\mechanical{\vec r}\cdot\vec s+\mechanical{\vec r}\cdot\vec q$.

### Cross product

The vector product, or cross product, points normal to the plane of the two vectors. Its magnitude contains $\sin\theta$, whereas the dot product contains $\cos\theta$. Its direction follows the right-hand rule.

$$
\begin{aligned}
\mechanical{\vec r}\times\vec s
&=\lvert\mechanical{\vec r}\rvert\lvert\vec s\rvert\sin\theta\,\hat n
=\begin{vmatrix}
\hat{x} & \hat{y} & \hat{z}\\
\mechanical{r}_x & \mechanical{r}_y & \mechanical{r}_z\\
s_x & s_y & s_z
\end{vmatrix}\\
&=\hat e_1(\mechanical{r}_2s_3-\mechanical{r}_3s_2)
-\hat e_2(\mechanical{r}_1s_3-\mechanical{r}_3s_1)
+\hat e_3(\mechanical{r}_1s_2-\mechanical{r}_2s_1).
\end{aligned}
$$

For generic vectors, $\lvert\vec A\times\vec B\rvert=AB\sin\theta$, $\vec A\times\vec B=-\vec B\times\vec A$, and $\vec A\times\vec A=0$. Expand the components directly, use a determinant, or use the permutation symbol.

$$
\vec A\times\vec B=\sum_{i,j,k=1}^3\epsilon_{ijk}A_jB_k\hat e_i,
\qquad
\epsilon_{ijk}=
\begin{cases}
0 & i=j,\ j=k,\ \text{or } k=i,\\
+1 & (i,j,k)\in\{(1,2,3),(2,3,1),(3,1,2)\},\\
-1 & \text{for the other permutations of }(1,2,3).
\end{cases}
$$

Torque is $\mechanical{\vec\tau}=\mechanical{\vec r}\times\mechanical{\vec F}$. A downward force $\mechanical{F}=\mechanical{m}\mechanical{g}$ at the end of a horizontal wrench handle gives the largest torque, because $\sin\theta=1$. When the handle is vertical and the force acts along it, $\sin\theta=0$ and the torque is zero.

### Orthogonality of the cross product

Expand the determinant for $\vec A\times\vec B$:

$$
\begin{aligned}
\vec A\times\vec B
&=\begin{vmatrix}
\hat{\imath}&\hat{\jmath}&\hat{k}\\
A_x&A_y&A_z\\
B_x&B_y&B_z
\end{vmatrix}\\
&=\hat{\imath}(A_yB_z-A_zB_y)
-\hat{\jmath}(A_xB_z-A_zB_x)+\hat{k}(A_xB_y-A_yB_x).
\end{aligned}
$$

Take the dot product with $\vec A$:

$$
\vec A\cdot(\vec A\times\vec B)=A_x(A_yB_z-A_zB_y)-A_y(A_xB_z-A_zB_x)+A_z(A_xB_y-A_yB_x)=0.
$$

All six terms cancel in pairs. The same calculation gives $\vec B\cdot(\vec A\times\vec B)=0$. Thus $\vec A\times\vec B$ is perpendicular to both $\vec A$ and $\vec B$.

**Example.** For $\vec A=(1,2,3)$ and $\vec B=(4,5,6)$, the determinant gives

$$
\vec A\times\vec B
=\hat{\imath}(12-15)-\hat{\jmath}(6-12)+\hat{k}(5-8)
=(-3,6,-3).
$$

Check: $\vec A\cdot(\vec A\times\vec B)=-3+12-9=0$ and $\vec B\cdot(\vec A\times\vec B)=-12+30-18=0$.

```graph3d
bounds: [-7, 7.6, 7, -6.4]
bounds3d: [[-4, 5], [-1, 7], [-4, 7]]
height: 480
width: 620
axis: false
drag: true
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  depthOrder: {enabled: true}
  az: {slider: {start: 0.15, visible: false}}
  el: {slider: {start: 0.45, visible: false}}
elements: [
  {type: line3d, def: [[0, 0, 0], [5, 0, 0]], att: {strokeColor: '#9ca3af', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 7, 0]], att: {strokeColor: '#9ca3af', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 5]], att: {strokeColor: '#9ca3af', strokeWidth: 1, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [1, 2, 3]], att: {strokeColor: '#2563eb', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [4, 5, 6]], att: {strokeColor: '#16a34a', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [-3, 6, -3]], att: {strokeColor: '#dc2626', strokeWidth: 4, lastArrow: true, fixed: true}},
  {type: line3d, def: [[1, 2, 3], [4, 5, 6]], att: {strokeColor: '#94a3b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: text3d, def: [[5.3, 0, 0], 'x'], att: {fontSize: 15, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 7.3, 0], 'y'], att: {fontSize: 15, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[0, 0, 5.3], 'z'], att: {fontSize: 15, fixed: true, anchorX: 'left'}},
  {type: text3d, def: [[1, 4.3, 3.1], 'A = (1, 2, 3)'], att: {fontSize: 15, fixed: true, anchorX: 'left', strokeColor: '#2563eb'}},
  {type: text3d, def: [[4.2, 5.2, 6.4], 'B = (4, 5, 6)'], att: {fontSize: 15, fixed: true, anchorX: 'right', strokeColor: '#16a34a'}},
  {type: text3d, def: [[-3.2, 6.2, -3.3], 'A × B = (−3, 6, −3)'], att: {fontSize: 15, fixed: true, anchorX: 'left', strokeColor: '#dc2626'}}
]
```

**Fig. 2** The vectors $\vec A=(1,2,3)$ and $\vec B=(4,5,6)$ and their cross product $\vec A\times\vec B=(-3,6,-3)$. The cross product is perpendicular to the plane that contains $\vec A$ and $\vec B$. Drag the figure to rotate it.

### Triple products

The notes check whether $(\vec A\times\vec B)\times\vec C=\vec A\times(\vec B\times\vec C)$. Use the example above with $\vec C=(1,0,4)$. Then $(\vec A\times\vec B)\times\vec C=(24,9,-6)$ and $\vec A\times(\vec B\times\vec C)=(20,65,-50)$. The two results differ, so the cross product is nonassociative.

The notes begin verifying the scalar triple product $\vec A\cdot(\vec B\times\vec C)=(\vec A\times\vec B)\cdot\vec C$ by expanding the cross product inside the left-hand side.

$$
\vec B\times\vec C=\hat{\imath}(B_yC_z-B_zC_y)
-\hat{\jmath}(B_xC_z-B_zC_x)+\hat{k}(B_xC_y-B_yC_x).
$$

For the example vectors, both sides equal $-15$. The scalar triple product is the signed volume of the parallelepiped with edges $\vec A$, $\vec B$, and $\vec C$.

## Vector derivatives

$$
\begin{aligned}
\mechanical{\vec v}(t)&=\frac{\mathrm d\mechanical{\vec r}(t)}{\mathrm dt},&
\mechanical{\vec a}(t)&=\frac{\mathrm d\mechanical{\vec v}(t)}{\mathrm dt}
=\frac{\mathrm d^2\mechanical{\vec r}(t)}{\mathrm dt^2},\\
\mechanical{\vec v}_{\mathrm{avg}}&=\frac{\Delta\mechanical{\vec r}}{\Delta t},&
\mechanical{\vec v}&=\lim_{\Delta t\to0}\frac{\Delta\mechanical{\vec r}}{\Delta t}.
\end{aligned}
$$

Differentiation distributes over a vector sum.

$$
\frac{\mathrm d(\mechanical{\vec r}+\vec s)}{\mathrm dt}
=\frac{\mathrm d\mechanical{\vec r}}{\mathrm dt}+\frac{\mathrm d\vec s}{\mathrm dt}.
$$

For a scalar function $f(t)$ and a vector $\mechanical{\vec r}(t)$, the product rule gives

$$
\frac{\mathrm d}{\mathrm dt}\bigl[f(t)\mechanical{\vec r}(t)\bigr]
=\frac{\mathrm df}{\mathrm dt}\mechanical{\vec r}(t)
+f(t)\frac{\mathrm d\mechanical{\vec r}(t)}{\mathrm dt}.
$$

With a fixed Cartesian basis, only the components change:

$$
\frac{\mathrm d\mechanical{\vec r}}{\mathrm dt}
=\frac{\mathrm d\mechanical{x}}{\mathrm dt}\hat x
+\frac{\mathrm d\mechanical{y}}{\mathrm dt}\hat y
+\frac{\mathrm d\mechanical{z}}{\mathrm dt}\hat z.
$$

A basis that turns with the particle also changes with time. Then the product rule gives extra terms, as the next section shows.

A prime can denote a derivative with respect to position, as in $\mechanical{y}'=\mathrm d\mechanical{y}/\mathrm d\mechanical{x}$. A dot denotes a time derivative, as in $\mechanical{\dot y}=\mathrm d\mechanical{y}/\mathrm dt$. Thus $\mechanical{\vec v}=\mechanical{\dot{\vec r}}$ and $\mechanical{\vec a}=\mechanical{\dot{\vec v}}=\mechanical{\ddot{\vec r}}$.

## Planar polar coordinates

### Polar unit vectors

Keep the fixed Cartesian basis $\hat x,\hat y,\hat z$. In the plane, measure $\mechanical{\phi}$ from the positive $x$ axis. Use the radial unit vector $\hat r$ and the tangential unit vector $\hat\phi$ in the direction of increasing $\mechanical{\phi}$.

$$
\begin{aligned}
\mechanical{\vec r}&=\mechanical{x}\hat x+\mechanical{y}\hat y
=\mechanical{r}\cos\mechanical{\phi}\,\hat x+\mechanical{r}\sin\mechanical{\phi}\,\hat y,\\
\hat r&=\frac{\mechanical{\vec r}}{\lvert\mechanical{\vec r}\rvert}
=\cos\mechanical{\phi}\,\hat x+\sin\mechanical{\phi}\,\hat y,\\
\hat\phi&=-\sin\mechanical{\phi}\,\hat x+\cos\mechanical{\phi}\,\hat y.
\end{aligned}
$$

### Velocity

Differentiate the Cartesian expression. Both $\mechanical{r}$ and $\mechanical{\phi}$ depend on time.

$$
\begin{aligned}
\mechanical{\vec v}
&=(\mechanical{\dot r}\cos\mechanical{\phi}-\mechanical{r}\sin\mechanical{\phi}\,\mechanical{\dot\phi})\hat x
+(\mechanical{\dot r}\sin\mechanical{\phi}+\mechanical{r}\cos\mechanical{\phi}\,\mechanical{\dot\phi})\hat y\\
&=\mechanical{\dot r}\hat r+\mechanical{r}\mechanical{\dot\phi}\,\hat\phi.
\end{aligned}
$$

The components are $\mechanical{v}_r=\mechanical{\dot r}$ and $\mechanical{v}_\phi=\mechanical{r}\mechanical{\dot\phi}=\mechanical{r}\mechanical{\omega}$. To calculate acceleration for $\mechanical{\vec F}=\mechanical{m}\mechanical{\ddot{\vec r}}$, differentiate once more, including the time dependence of the basis vectors.

### Change of the polar basis

Compare two radial unit vectors at the angles $\mechanical{\phi}$ and $\mechanical{\phi}+\Delta\mechanical{\phi}$. Both have length one, so their tips lie on a unit circle. The difference $\Delta\hat r=\hat r_2-\hat r_1$ is the chord between the tips. For a small positive $\Delta\mechanical{\phi}$, the chord has length $\approx\Delta\mechanical{\phi}$ and points along $\hat\phi$:

$$
\Delta\hat r\simeq\Delta\mechanical{\phi}\,\hat\phi.
$$

Do not confuse this with the displacement of the particle at fixed radius, $\Delta\mechanical{\vec r}\simeq\mechanical{r}\Delta\mechanical{\phi}\,\hat\phi$. The unit vector has no factor $\mechanical{r}$. Divide by $\Delta t$ and take the limit:

$$
\frac{\mathrm d\hat r}{\mathrm dt}
=\lim_{\Delta t\to0}\frac{\Delta\hat r}{\Delta t}
=\mechanical{\dot\phi}\,\hat\phi.
$$

The same argument for $\hat\phi$ gives a change that points along $-\hat r$. Differentiate $\hat\phi=-\sin\mechanical{\phi}\,\hat x+\cos\mechanical{\phi}\,\hat y$ to confirm it:

$$
\frac{\mathrm d\hat\phi}{\mathrm dt}
=-\mechanical{\dot\phi}(\cos\mechanical{\phi}\,\hat x+\sin\mechanical{\phi}\,\hat y)
=-\mechanical{\dot\phi}\,\hat r.
$$

```manim
const { Circle, Dot, Arrow, Line, Text, MathTex, ValueTracker, Create, FadeIn, linear } = manim;

// Left: particle on the curve r = 1.8 + 0.5 cos(2 phi). Right: the same unit vectors drawn from one point.
const L = [-3.4, -0.2, 0], U = [3.6, -0.2, 0], s = 1.9;   // s = drawn length of a unit vector
const rad = (p) => 1.8 + 0.5 * Math.cos(2 * p);
const P = (p) => [L[0] + rad(p) * Math.cos(p), L[1] + rad(p) * Math.sin(p), 0];
const rh = (p) => [Math.cos(p), Math.sin(p), 0];
const ph = (p) => [-Math.sin(p), Math.cos(p), 0];
const add = (a, v, f) => [a[0] + f * v[0], a[1] + f * v[1], 0];

const segs = [];
for (let i = 0; i < 72; i++) segs.push(new Line({ start: P(2 * Math.PI * i / 72), end: P(2 * Math.PI * (i + 1) / 72), color: '#4b5563', strokeWidth: 2 }));
const origin = new Dot({ point: L, color: '#9ca3af', radius: 0.05 });
const unitCircle = new Circle({ radius: s, color: '#4b5563' }).moveTo(U);
const tl = new Text({ text: 'particle path', fontSize: 22, color: '#e5e7eb' }).moveTo([L[0], 2.9, 0]);
const tu = new Text({ text: 'unit vectors from one point', fontSize: 22, color: '#e5e7eb' }).moveTo([U[0], 2.9, 0]);
const legR = new MathTex({ latex: String.raw`\hat r`, color: '#38bdf8', fontSize: 40 });
const legP = new MathTex({ latex: String.raw`\hat\phi`, color: '#a3e635', fontSize: 40 });
await legR.waitForRender();
await legP.waitForRender();
legR.moveTo([-0.5, -3.4, 0]);
legP.moveTo([0.5, -3.4, 0]);

const tr = new ValueTracker(0.2);
let dyn = [];
const arrow = (a, b, c, w) => new Arrow({ start: a, end: b, color: c, buff: 0, strokeWidth: w });
const draw = () => {
  const p = tr.getValue(), q = P(p);
  if (dyn.length) scene.remove(...dyn);
  dyn = [
    new Dot({ point: q, color: '#ffffff', radius: 0.08 }),
    arrow(q, add(q, rh(p), 0.9), '#38bdf8', 4),
    arrow(q, add(q, ph(p), 0.9), '#a3e635', 4),
    arrow(U, add(U, rh(p), s), '#38bdf8', 4),
    arrow(add(U, rh(p), s), add(add(U, rh(p), s), ph(p), 0.9), '#a3e635', 4),
  ];
  scene.add(...dyn);
};
origin.addUpdater(() => draw());

await scene.play(...segs.map((l) => new Create(l, { duration: 1.2 })), new Create(unitCircle), new FadeIn(origin), new FadeIn(tl), new FadeIn(tu), new FadeIn(legR), new FadeIn(legP));
await scene.play(tr.animateTo(2.0, { duration: 6, rateFunc: linear }));
origin.clearUpdaters();

// Freeze: compare r-hat at phi1 and phi1 + dphi in the unit-vector picture.
const p1 = 2.0, dp = 0.6;
const r1 = arrow(U, add(U, rh(p1), s), '#38bdf8', 4);
const r2 = arrow(U, add(U, rh(p1 + dp), s), '#0ea5e9', 4);
const d = arrow(add(U, rh(p1), s), add(U, rh(p1 + dp), s), '#f59e0b', 5);
const lab = new MathTex({ latex: String.raw`\Delta\hat r\approx\Delta\phi\,\hat\phi`, color: '#f59e0b', fontSize: 40 });
const res = new MathTex({ latex: String.raw`\dot{\hat r}=\dot\phi\,\hat\phi,\qquad \dot{\hat\phi}=-\dot\phi\,\hat r`, color: '#ffffff', fontSize: 40 });
await lab.waitForRender();
await res.waitForRender();
lab.moveTo([U[0] - 2.4, U[1] + 2.4, 0]);
res.moveTo([U[0], -2.75, 0]);
scene.remove(...dyn.slice(3));
await scene.play(new FadeIn(r1), new FadeIn(r2));
await scene.play(new Create(d), new FadeIn(lab));
await scene.play(new FadeIn(res));
await scene.wait(1.5);
```

**Fig. 3** Left: a particle moves on a curve, and the polar unit vectors $\hat r$ (blue) and $\hat\phi$ (green) turn with it. Right: the same unit vectors drawn from one point, so that the tip of $\hat r$ moves on a unit circle and $\hat\phi$ is tangent to that circle. At the end, the change $\Delta\hat r$ (orange) between two nearby angles points along $\hat\phi$ and has length $\approx\Delta\mechanical{\phi}$.

### Polar acceleration

Differentiating $\mechanical{\vec r}=\mechanical{r}\hat r$ gives $\mechanical{\vec v}=\mechanical{\dot r}\hat r+\mechanical{r}\mechanical{\dot\phi}\,\hat\phi$. Apply the product rule to both terms of the velocity.

$$
\begin{aligned}
\mechanical{\vec a}
&=\mechanical{\ddot r}\hat r
+\mechanical{\dot r}\frac{\mathrm d\hat r}{\mathrm dt}
+(\mechanical{\dot r}\mechanical{\dot\phi}+\mechanical{r}\mechanical{\ddot\phi})\hat\phi
+\mechanical{r}\mechanical{\dot\phi}\frac{\mathrm d\hat\phi}{\mathrm dt}\\
&=(\mechanical{\ddot r}-\mechanical{r}\mechanical{\dot\phi}^2)\hat r
+(2\mechanical{\dot r}\mechanical{\dot\phi}+\mechanical{r}\mechanical{\ddot\phi})\hat\phi.
\end{aligned}
$$

For fixed radius, the radial component reduces to $\mechanical{a}_r=-\mechanical{r}\mechanical{\dot\phi}^2=-\mechanical{r}\mechanical{\omega}^2$. The notes label the tangential term $2\mechanical{\dot r}\mechanical{\dot\phi}$ the Coriolis term. For a physical explanation of this term, see [[01.08 Motion in Polar Coordinates]].

## Related dynamics fragments

The lecture notes also apply vectors to work, energy, Newton's second law, inclines, and momentum. These fragments are collected here.

### Work and energy

Work is the line integral of the force along the path.

$$
\begin{aligned}
\energy{W}
&=\int_i^f\mechanical{\vec F}\cdot\mathrm d\mechanical{\vec r}\\
&=\int_i^f\mechanical{F}_x\,\mathrm d\mechanical{x}
+\int_i^f\mechanical{F}_y\,\mathrm d\mechanical{y}
+\int_i^f\mechanical{F}_z\,\mathrm d\mechanical{z}
=\int_i^f\mechanical{F}_{\parallel}\,\mathrm d\mechanical{s}.
\end{aligned}
$$

Here $\mechanical{F}_{\parallel}=\lvert\mechanical{\vec F}\rvert\cos\mechanical{\theta}$ is the force along the local path direction and $\mathrm d\mechanical{s}$ is the path length element. For a constant parallel component, the notes give $\energy{W}=\mechanical{F}_{\parallel}\Delta\mechanical{s}$.

The net work is the change in kinetic energy. For a conservative force its work equals the decrease in potential energy. If only conservative forces do work,

$$
\energy{W}=\Delta\energy{K}=-\Delta\energy{U},
\qquad
\Delta\energy{K}+\Delta\energy{U}=0,
\qquad
\energy{E}_{\mathrm T}=\energy{K}+\energy{U}=\text{constant}.
$$

The work of a conservative force around a closed path is zero. Between two points, its work is the negative change in potential energy.

$$
\oint\mechanical{\vec F}_{\mathrm c}\cdot\mathrm d\mechanical{\vec r}=0,
\qquad
\energy{W}_{\mathrm c}
=\int_i^f\mechanical{\vec F}_{\mathrm c}\cdot\mathrm d\mechanical{\vec r}
=-\Delta\energy{U}.
$$

### Newton’s second law and a constant force

The net force is the rate of change of momentum. For constant mass $\mechanical{m}$,

$$
\mechanical{\vec F}_{\mathrm{net}}
=\frac{\mathrm d\mechanical{\vec p}}{\mathrm dt}
=\frac{\mathrm d(\mechanical{m}\mechanical{\vec v})}{\mathrm dt}
=\mechanical{m}\mechanical{\vec a}
=\mechanical{m}\mechanical{\ddot{\vec r}}.
$$

In the example, a constant force $\mechanical{F}_0$ points along the positive $x$ axis. Then $\mechanical{m}\mechanical{\ddot x}=\mechanical{F}_0$. Integrating with respect to time gives $\mechanical{\dot x}=(\mechanical{F}_0/\mechanical{m})t+C$. The initial condition $\mechanical{v}(0)=\mechanical{v}_0$ fixes $C=\mechanical{v}_0$, so

$$
\mechanical{v}(t)=\mechanical{v}_0+\frac{\mechanical{F}_0}{\mechanical{m}}t
=\mechanical{v}_0+\mechanical{a}t.
$$

Start from $\mathrm d\mechanical{x}/\mathrm dt=\mechanical{v}$ and $\mathrm d\mechanical{v}/\mathrm dt=\mechanical{a}$. For constant acceleration,

$$
\int_{\mechanical{v}_i}^{\mechanical{v}_f}\mathrm d\mechanical{v}
=\int_{t_i}^{t_f}\mechanical{a}\,\mathrm dt,
\qquad
\Delta\mechanical{v}=\mechanical{a}(t_f-t_i).
$$

Set $t_i=0$ and integrate $\mechanical{\dot x}=\mechanical{v}_0+\mechanical{F}_0t/\mechanical{m}$ to obtain

$$
\mechanical{x}(t)=\mechanical{x}_0+\mechanical{v}_0t
+\frac{\mechanical{F}_0t^2}{2\mechanical{m}}
=\mechanical{x}_0+\mechanical{v}_0t+\tfrac12\mechanical{a}t^2.
$$

### Block on an incline

The notes first write Newton’s second law in Cartesian components.

$$
\mechanical{\vec F}_{\mathrm{net}}
=\mechanical{F}_x\hat x+\mechanical{F}_y\hat y+\mechanical{F}_z\hat z
=\mechanical{m}(\mechanical{\ddot x}\hat x+\mechanical{\ddot y}\hat y+\mechanical{\ddot z}\hat z).
$$

Take the positive $x$ direction downhill and the positive $y$ direction outward normal to the incline. For slope angle $\mechanical{\theta}$, resolve the weight into $\mechanical{m}\mechanical{g}\sin\mechanical{\theta}$ downhill and $\mechanical{m}\mechanical{g}\cos\mechanical{\theta}$ into the surface. Without friction the downhill acceleration is $\mechanical{a}_x=\mechanical{g}\sin\mechanical{\theta}$.

For a block sliding down with kinetic friction, the friction force points uphill. The normal acceleration is zero.

$$
\begin{aligned}
\mechanical{N}-\mechanical{m}\mechanical{g}\cos\mechanical{\theta}&=0,\\
\mechanical{m}\mechanical{a}_x
&=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{f}_k\\
&=\mechanical{m}\mechanical{g}\sin\mechanical{\theta}
-\mechanical{\mu}_k\mechanical{m}\mechanical{g}\cos\mechanical{\theta}.
\end{aligned}
$$

For downhill sliding with $\mechanical{x}(0)=0$ and $\mechanical{\dot x}(0)=0$, integrate the acceleration once to find the velocity and again to find the displacement.

$$
\begin{aligned}
\mechanical{\ddot x}
&=\frac{\mechanical{m}\mechanical{g}\sin\mechanical{\theta}-\mechanical{f}_k}{\mechanical{m}}
=\mechanical{g}(\sin\mechanical{\theta}-\mechanical{\mu}_k\cos\mechanical{\theta}),\\
\mechanical{\dot x}(t)&=\mechanical{g}(\sin\mechanical{\theta}-\mechanical{\mu}_k\cos\mechanical{\theta})t,\\
\mechanical{x}(t)&=\frac12\mechanical{g}(\sin\mechanical{\theta}-\mechanical{\mu}_k\cos\mechanical{\theta})t^2.
\end{aligned}
$$

### Conservation of momentum

Two particles exert equal and opposite forces on each other along the line between them. Let $\mechanical{\vec F}_{ij}$ denote the force on particle $i$ due to particle $j$. Lowercase $\mechanical{\vec p}_i$ is individual momentum. Uppercase $\mechanical{\vec P}$ is total momentum.

$$
\begin{aligned}
\mechanical{\dot{\vec p}}_1
&=\mechanical{\vec F}_{12}+\mechanical{\vec F}_{1,\mathrm{ext}},\\
\mechanical{\dot{\vec p}}_2
&=\mechanical{\vec F}_{21}+\mechanical{\vec F}_{2,\mathrm{ext}},\\
\mechanical{\dot{\vec P}}
&=\mechanical{\dot{\vec p}}_1+\mechanical{\dot{\vec p}}_2
=\mechanical{\vec F}_{1,\mathrm{ext}}+\mechanical{\vec F}_{2,\mathrm{ext}}.
\end{aligned}
$$

Newton’s third law gives $\mechanical{\vec F}_{12}=-\mechanical{\vec F}_{21}$. In the absence of external forces, $\mathrm d\mechanical{\vec P}/\mathrm dt=0$. Three particles form three interacting pairs. Their six internal forces sum to

$$
(\mechanical{\vec F}_{12}+\mechanical{\vec F}_{21})
+(\mechanical{\vec F}_{13}+\mechanical{\vec F}_{31})
+(\mechanical{\vec F}_{23}+\mechanical{\vec F}_{32})=0.
$$

For the three particles, the double sum can be evaluated in either order. Define $\mechanical{\vec F}_{\alpha\alpha}=0$ to include all indices in the same sum.

$$
\begin{aligned}
\sum_{\alpha,\beta=1}^3\mechanical{\vec F}_{\alpha\beta}
&=\sum_{\alpha=1}^3\left[\sum_{\beta=1}^3\mechanical{\vec F}_{\alpha\beta}\right]\\
&=\sum_{\alpha=1}^3\mechanical{\vec F}_{\alpha1}
+\sum_{\alpha=1}^3\mechanical{\vec F}_{\alpha2}
+\sum_{\alpha=1}^3\mechanical{\vec F}_{\alpha3}.
\end{aligned}
$$

### Counting internal force pairs

Expanding the double sum over three particles would include terms with the same particle as both source and recipient.

$$
\begin{aligned}
\sum_{\alpha,\beta=1}^3\mechanical{\vec F}_{\alpha\beta}
&=(\mechanical{\vec F}_{11}+\mechanical{\vec F}_{21}+\mechanical{\vec F}_{31})\\
&\quad+(\mechanical{\vec F}_{12}+\mechanical{\vec F}_{22}+\mechanical{\vec F}_{32})\\
&\quad+(\mechanical{\vec F}_{13}+\mechanical{\vec F}_{23}+\mechanical{\vec F}_{33}).
\end{aligned}
$$

The notes explicitly exclude the self terms. For $N$ particles, the internal force sum is

$$
\begin{aligned}
\mechanical{\vec F}_{\mathrm{int}}
&=\sum_{\substack{\alpha,\beta=1\\\alpha\ne\beta}}^N
\mechanical{\vec F}_{\alpha\beta}\\
&=\frac12\sum_{\substack{\alpha,\beta=1\\\alpha\ne\beta}}^N
(\mechanical{\vec F}_{\alpha\beta}+\mechanical{\vec F}_{\beta\alpha})\\
&=\sum_{\substack{\alpha,\beta=1\\\alpha>\beta}}^N
(\mechanical{\vec F}_{\alpha\beta}+\mechanical{\vec F}_{\beta\alpha}).
\end{aligned}
$$

The symmetrized ordered sum counts each pair twice. Restricting to $\alpha>\beta$ counts it once. With $N=3$, the retained pairs are $(2,1)$, $(3,1)$, and $(3,2)$, giving the six force terms of the original sum. Each pair sum is zero by Newton's third law, so $\mechanical{\vec F}_{\mathrm{int}}=0$.

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec r}$, $\mechanical{r}$ | $\unit{m}$ | Position vector and radial distance | The displacement from the origin and its magnitude. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$, $\mechanical{r}_i$ | $\unit{m}$ | Cartesian position components | Projections of position onto the three coordinate axes. |
| $\mechanical{\vec v}$, $\mechanical{v}_i$ | $\unit{m\,s^{-1}}$ | Velocity and components | The directed rate of change of position. |
| $\mechanical{\theta}$, $\mechanical{\phi}$ | $\unit{rad}$ | Angles | The slope angle, the angle between force and path, and the polar angle. |
| $\mechanical{\vec F}$, $\mechanical{\vec F}_{\mathrm{net}}$ | $\unit{N}$ | Force and net force | Individual forces and their vector sum on the body. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The inertia of the body in Newton’s second law. |
| $\mechanical{\vec a}$ | $\unit{m\,s^{-2}}$ | Acceleration | Rate of change of the velocity. |
| $\mechanical{\vec\tau}$ | $\unit{N\,m}$ | Torque | The moment of a force about the selected point. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $t$, $\Delta t$ | $\unit{s}$ | Time and elapsed time | The time coordinate and the interval used for the average velocity. |
| $\energy{W}$ | $\unit{J}$ | Work | The line integral of force along the path. |
| $\mechanical{s}$ | $\unit{m}$ | Path length | Distance measured along the trajectory. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | The energy associated with motion. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | Energy defined from the work of a conservative force. |
| $\energy{E}_{\mathrm T}$ | $\unit{J}$ | Total mechanical energy | The sum of kinetic and potential energy. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Linear momentum | Mass times velocity. |
| $\mechanical{N}$ | $\unit{N}$ | Normal force | Contact force perpendicular to the incline. |
| $\mechanical{f}_k$ | $\unit{N}$ | Kinetic friction force | Contact force opposing sliding along the incline. |
| $\mechanical{\mu}_k$ | 1 | Coefficient of kinetic friction | Ratio of the sliding friction magnitude to the normal force. |
| $\mechanical{\vec P}$ | $\unit{kg\,m\,s^{-1}}$ | Total linear momentum | Vector sum of the individual particle momenta. |
| $\mechanical{\omega}$, $\mechanical{\dot\phi}$ | $\unit{rad\,s^{-1}}$ | Angular velocity | Rate of rotation of the position vector in the plane. |
| $\mechanical{\ddot\phi}$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | Rate of change of the angular velocity. |
| $C$ | $\unit{m\,s^{-1}}$ | Integration constant | Constant of integration in the velocity under a constant force, fixed by $C=\mechanical{v}_0$. |
| $\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Constant acceleration | Magnitude of the constant acceleration in the one-dimensional equations of motion. |

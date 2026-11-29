---
title: "Projectile motion with linear and quadratic drag"
---

> [!TLDR]
> Air drag has a linear and a quadratic part in the speed. With linear drag, the projectile equations separate and give an exact trajectory, which is shorter and asymmetric; for weak drag, the range decreases by the factor $1-4\mechanical{k}\mechanical{v}_{0y}/(3\mechanical{g})$.

## Worked lecture material

A real ball does not follow a parabola. Air pushes against it, so it lands earlier and closer than the drag-free model predicts, and it comes down more steeply than it goes up. This note compares the two drag models and derives the trajectory for linear drag.

##### Drag

Write $\mechanical{\vec v}=\mechanical{v}\hat v$. The drag force points opposite the velocity. A speed expansion of its magnitude has zero constant term because drag vanishes at $\mechanical{v}=0$.

$$
\mechanical{\vec f}
=-(\mechanical{b}\mechanical{v}+\mechanical{c}\mechanical{v}^2)\hat v,
\qquad
\mechanical{f}_{\mathrm{lin}}=\mechanical{b}\mechanical{v},
\qquad
\mechanical{f}_{\mathrm{quad}}=\mechanical{c}\mechanical{v}^2.
$$

The linear term depends on viscosity and the quadratic term on cross-sectional area. For a spherical projectile of diameter $\mechanical{D}$ in air, $\mechanical{b}=\mechanical{\beta}\mechanical{D}$ and $\mechanical{c}=\mechanical{\gamma}\mechanical{D}^2$, with $\mechanical{\beta}=1.6\times10^{-4}\,\unit{N\,s\,m^{-2}}$ and $\mechanical{\gamma}=0.25\,\unit{N\,s^2\,m^{-4}}$.

$$
\frac{\mechanical{f}_{\mathrm{quad}}}{\mechanical{f}_{\mathrm{lin}}}
=\frac{\mechanical{c}\mechanical{v}^2}{\mechanical{b}\mechanical{v}}
=\frac{\mechanical{\gamma}}{\mechanical{\beta}}\mechanical{D}\mechanical{v}
\simeq(1.6\times10^3\,\unit{s\,m^{-2}})\mechanical{D}\mechanical{v}.
$$

For $\mechanical{D}=7\,\unit{cm}$ and $\mechanical{v}=5\,\unit{m\,s^{-1}}$, the ratio is approximately $560$, or about $600$. For a ball in air, quadratic drag is thus much larger. Linear drag applies to very small or very slow objects, such as dust or droplets. The linear model is still useful: its equations can be solved exactly, and they show the main effects of drag.

##### Projectile motion without drag

Start with drag set to zero. A projectile starts at the origin with speed $\mechanical{v}_0$ at angle $\mechanical{\theta}$ above the horizontal.

In the absence of drag, $\mechanical{F}_x=0$ and $\mechanical{F}_y=-\mechanical{m}\mechanical{g}$. Therefore $\mechanical{\ddot x}=0$ and $\mechanical{\ddot y}=-\mechanical{g}$. Integrate each component with the initial velocity.

$$
\begin{aligned}
\mechanical{v}_x(t)&=\mechanical{v}_{0x}=\mechanical{v}_0\cos\mechanical{\theta},\\
\mechanical{v}_y(t)&=\mechanical{v}_{0y}-\mechanical{g}t
=\mechanical{v}_0\sin\mechanical{\theta}-\mechanical{g}t.
\end{aligned}
$$

Integrate again, with $\mechanical{x}_0=\mechanical{y}_0=0$ in the example.

$$
\begin{aligned}
\mechanical{x}(t)&=\mechanical{x}_0+(\mechanical{v}_0\cos\mechanical{\theta})t,\\
\mechanical{y}(t)&=\mechanical{y}_0+(\mechanical{v}_0\sin\mechanical{\theta})t-\tfrac12\mechanical{g}t^2.
\end{aligned}
$$

The speed is the magnitude of the velocity.

$$
\begin{aligned}
\mechanical{v}
&=\sqrt{\mechanical{v}_x^2+\mechanical{v}_y^2}
=\sqrt{\mechanical{v}_0^2\cos^2\mechanical{\theta}+
(\mechanical{v}_0\sin\mechanical{\theta}-\mechanical{g}t)^2}\\
&=\sqrt{\mechanical{v}_0^2+\mechanical{g}^2t^2-2\mechanical{v}_0\mechanical{g}t\sin\mechanical{\theta}}.
\end{aligned}
$$

##### Projectile distance, range, and height

The distance from the origin is the magnitude of the position vector.

$$
\mechanical{r}(t)
=\sqrt{\mechanical{v}_0^2t^2+\frac{\mechanical{g}^2t^4}{4}
-\mechanical{v}_0\mechanical{g}t^3\sin\mechanical{\theta}}.
$$

For a projectile that lands at its launch height, factor the vertical coordinate as $\mechanical{y}(t)=t(\mechanical{v}_0\sin\mechanical{\theta}-\tfrac12\mechanical{g}t)$. The nonzero root and the corresponding horizontal range are

$$
t_f=\frac{2\mechanical{v}_0\sin\mechanical{\theta}}{\mechanical{g}},
\qquad
\mechanical{R}=\mechanical{v}_0\cos\mechanical{\theta}\,t_f
=\frac{\mechanical{v}_0^2\sin(2\mechanical{\theta})}{\mechanical{g}}.
$$

The maximum height occurs halfway through the flight, when the vertical velocity is zero. Substituting $t_{\max}=\mechanical{v}_0\sin\mechanical{\theta}/\mechanical{g}$ gives $\mechanical{y}_{\max}=\mechanical{v}_0^2\sin^2\mechanical{\theta}/(2\mechanical{g})$.

The example uses $\mechanical{v}_0=1450\,\unit{m\,s^{-1}}$, $\mechanical{\theta}=55^\circ$, and $\mechanical{g}=9.8\,\unit{m\,s^{-2}}$, giving about $201.6\,\unit{km}$ in the level-ground model without drag. This number is not realistic. At this speed, drag is much larger than the weight, and the weak-drag correction below does not apply (see [[#Range with weak linear drag|the validity criterion]]).

##### Linear drag: equations of motion

**Assumptions.** The drag is linear, $\mechanical{\vec f}=-\mechanical{b}\mechanical{\vec v}=-\mechanical{k}\mechanical{m}\mechanical{\vec v}$ with $\mechanical{k}=\mechanical{b}/\mechanical{m}$. The gravitational acceleration is constant, and there is no wind. Weight points vertically down, and drag points opposite the velocity. Newton’s second law gives

$$
\begin{aligned}
\mechanical{m}\mechanical{\dot v}_x&=-\mechanical{k}\mechanical{m}\mechanical{v}_x,\\
\mechanical{m}\mechanical{\dot v}_y&=-\mechanical{m}\mechanical{g}
-\mechanical{k}\mechanical{m}\mechanical{v}_y.
\end{aligned}
$$

Linear drag is proportional to the velocity vector. Thus each component of the drag depends only on the same component of the velocity, and the two equations separate. (Quadratic drag $\propto\mechanical{v}\mechanical{\vec v}$ couples them through $\mechanical{v}=\sqrt{\mechanical{v}_x^2+\mechanical{v}_y^2}$.)

##### Horizontal motion

Separate the horizontal equation, $\mathrm d\mechanical{v}_x/\mechanical{v}_x=-\mechanical{k}\,\mathrm dt$. For positive $\mechanical{v}_{0x}$ the integrated equation is $\ln(\mechanical{v}_x/\mechanical{v}_{0x})=-\mechanical{k}t$. Exponentiating gives $\mechanical{v}_x=C\exp(-\mechanical{k}t)$, and the initial condition fixes $C=\mechanical{v}_{0x}$.

$$
\mechanical{\dot x}(t)=\mechanical{v}_{0x}\exp(-\mechanical{k}t).
$$

Integrate the horizontal velocity and use $\mechanical{x}(0)=\mechanical{x}_0$ to find the integration constant.

$$
\begin{aligned}
\mechanical{x}(t)&=-\frac{\mechanical{v}_{0x}}{\mechanical{k}}\exp(-\mechanical{k}t)+C,\\
C&=\mechanical{x}_0+\frac{\mechanical{v}_{0x}}{\mechanical{k}},\\
\mechanical{x}(t)&=\mechanical{x}_0+
\frac{\mechanical{v}_{0x}}{\mechanical{k}}[1-\exp(-\mechanical{k}t)].
\end{aligned}
$$

The horizontal velocity decreases exponentially with the time constant $1/\mechanical{k}$. Thus the projectile can never go farther than $\mechanical{x}_0+\mechanical{v}_{0x}/\mechanical{k}$: the trajectory has a vertical asymptote there.

##### Vertical motion

Separate $\mechanical{\dot v}_y=-(\mechanical{g}+\mechanical{k}\mechanical{v}_y)$.

$$
\frac{\mathrm d\mechanical{v}_y}{\mechanical{g}+\mechanical{k}\mechanical{v}_y}
=-\mathrm dt.
$$

Integrating and exponentiating gives

$$
\begin{aligned}
\mechanical{k}\mechanical{v}_y+\mechanical{g}&=C\exp(-\mechanical{k}t),\\
\mechanical{v}_y&=-\frac{\mechanical{g}}{\mechanical{k}}
+\frac{C}{\mechanical{k}}\exp(-\mechanical{k}t),\\
C&=\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}.
\end{aligned}
$$

At late times $\mechanical{v}_y\to-\mechanical{g}/\mechanical{k}$. This is the terminal speed $\mechanical{v}_{\mathrm{ter}}=\mechanical{g}/\mechanical{k}$, where drag balances weight. Integrating the vertical velocity gives

$$
\mechanical{y}(t)
=-\frac{\mechanical{g}t}{\mechanical{k}}
-\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}{\mechanical{k}^2}
\exp(-\mechanical{k}t)+C.
$$

For an initial height $\mechanical{h}$, $C=\mechanical{h}+(\mechanical{k}\mechanical{v}_{0y}+\mechanical{g})/\mechanical{k}^2$, and

$$
\begin{aligned}
\mechanical{\dot y}(t)
&=-\frac{\mechanical{g}}{\mechanical{k}}
+\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}{\mechanical{k}}
\exp(-\mechanical{k}t),\\
\mechanical{y}(t)
&=\mechanical{h}-\frac{\mechanical{g}t}{\mechanical{k}}
+\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}{\mechanical{k}^2}
[1-\exp(-\mechanical{k}t)].
\end{aligned}
$$

##### Trajectory with linear drag

For a launch from the origin ($\mechanical{x}_0=\mechanical{h}=0$), the two components are

$$
\begin{aligned}
\mechanical{x}(t)
&=\frac{\mechanical{v}_{0x}}{\mechanical{k}}
[1-\exp(-\mechanical{k}t)],\\
\mechanical{y}(t)
&=-\frac{\mechanical{g}t}{\mechanical{k}}
+\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}{\mechanical{k}^2}
[1-\exp(-\mechanical{k}t)].
\end{aligned}
$$

**Check.** For small $\mechanical{k}t$, expand $1-\exp(-\mechanical{k}t)\simeq\mechanical{k}t-\tfrac12(\mechanical{k}t)^2$. Then $\mechanical{x}\to\mechanical{v}_{0x}t$ and $\mechanical{y}\to\mechanical{v}_{0y}t-\tfrac12\mechanical{g}t^2$, the drag-free result.

```graph
bounds: [-8, 27, 105, -4.5]
height: 400
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: ['f(t):21.2132*t', 'f(t):21.2132*t-4.905*t**2', 0, 4.3248], att: {fixed: true, strokeColor: '#111827', strokeWidth: 2.5, dash: 2}},
  {type: curve, def: ['f(t):212.132*(1-exp(-0.1*t))', 'f(t):-98.1*t+(0.1*21.2132+9.81)/0.01*(1-exp(-0.1*t))', 0, 4.0523], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 2.5}},
  {type: curve, def: ['f(t):70.7107*(1-exp(-0.3*t))', 'f(t):-32.7*t+(0.3*21.2132+9.81)/0.09*(1-exp(-0.3*t))', 0, 3.6661], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2.5}},
  {type: line, def: [[70.7107, -1], [70.7107, 25]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 1.5, dash: 1}},
  {type: text, def: [46, 23.6, 'k = 0'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#111827'}},
  {type: text, def: [59, 15.6, 'k = 0.1 s⁻¹'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [28, 9, 'k = 0.3 s⁻¹'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [71.8, 22, 'asymptote x = v₀ₓ/k'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [71.8, 20.5, 'for k = 0.3 s⁻¹'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [104, -1.2, 'x (m)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [1.2, 26.5, 'y (m)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top'}}
]
```

**Fig. 1** Trajectories for $\mechanical{v}_0=\quantity{30}{m\,s^{-1}}$ at $\mechanical{\theta}=45^\circ$ and $\mechanical{g}=\quantity{9.81}{m\,s^{-2}}$. Without drag (black, dashed) the path is a symmetric parabola with range $\quantity{91.7}{m}$. Linear drag with $\mechanical{k}=\quantity{0.1}{s^{-1}}$ (blue) and $\mechanical{k}=\quantity{0.3}{s^{-1}}$ (red) gives ranges of $\quantity{70.7}{m}$ and $\quantity{47.2}{m}$. The paths are lower and shorter, and the descent is steeper than the ascent. The red dotted line is the asymptote $\mechanical{x}=\mechanical{v}_{0x}/\mechanical{k}=\quantity{70.7}{m}$ for $\mechanical{k}=\quantity{0.3}{s^{-1}}$.

##### Flight time with linear drag

Set $\mechanical{y}(T)=0$ at the positive landing time $T$. This is the end of the flight for a launch from ground level.

$$
T=\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}
{\mechanical{g}\mechanical{k}}\,[1-\exp(-\mechanical{k}T)].
$$

This equation has no closed-form solution, but you can solve it numerically or expand it for weak drag. Expand the exponential and divide by $T$ to obtain

$$
1=\frac{\mechanical{k}\mechanical{v}_{0y}+\mechanical{g}}
{\mechanical{g}\mechanical{k}}
\left(\mechanical{k}-\tfrac12\mechanical{k}^2T
+\tfrac16\mechanical{k}^3T^2+\cdots\right).
$$

##### Weak-drag approximation for the flight time

Use $1-\exp(-\mechanical{k}T)=\mechanical{k}T-\tfrac12(\mechanical{k}T)^2+\tfrac16(\mechanical{k}T)^3+\cdots$. Keeping the terms needed to find the first-order correction gives

$$
T\simeq
\frac{2\mechanical{v}_{0y}/\mechanical{g}}
{1+\mechanical{k}\mechanical{v}_{0y}/\mechanical{g}}
+\tfrac13\mechanical{k}T^2.
$$

At $\mechanical{k}=0$, the right side reduces to the drag-free time $T_0=2\mechanical{v}_{0y}/\mechanical{g}=2\mechanical{v}_0\sin\mechanical{\theta}/\mechanical{g}$. Substitute $T_0$ for $T$ in the term already multiplied by $\mechanical{k}$ and use $(1+u)^{-1}\simeq1-u$.

$$
\begin{aligned}
T&\simeq\frac{2\mechanical{v}_{0y}}{\mechanical{g}}
\left(1-\frac{\mechanical{k}\mechanical{v}_{0y}}{\mechanical{g}}\right)
+\tfrac13\mechanical{k}
\left(\frac{2\mechanical{v}_{0y}}{\mechanical{g}}\right)^2\\
&=\frac{2\mechanical{v}_{0y}}{\mechanical{g}}
\left(1-\frac{\mechanical{k}\mechanical{v}_{0y}}{3\mechanical{g}}\right).
\end{aligned}
$$

##### Range with weak linear drag

To find the range, expand the horizontal position at the landing time. The Taylor series of the exponential and the binomial expansion of $(1+u)^n$ are the same tools as for the flight time.

$$
\mechanical{x}(T)
=\frac{\mechanical{v}_{0x}}{\mechanical{k}}
\left(\mechanical{k}T-\tfrac12\mechanical{k}^2T^2
+\tfrac16\mechanical{k}^3T^3+\cdots\right).
$$

Keeping terms through first order in $\mechanical{k}$ gives $\mechanical{R}'\simeq\mechanical{v}_{0x}(T-\tfrac12\mechanical{k}T^2)$. With the flight time from the previous section, the first-order range is

$$
\mechanical{R}'\simeq
\frac{2\mechanical{v}_{0y}\mechanical{v}_{0x}}{\mechanical{g}}
\left(1-\frac{4\mechanical{k}\mechanical{v}_{0y}}{3\mechanical{g}}\right)
=\mechanical{R}\left(1-\frac{4}{3}\frac{\mechanical{v}_{0y}}{\mechanical{v}_{\mathrm{ter}}}\right).
$$

**Interpretation.** The small parameter is

$$
\frac{\mechanical{k}\mechanical{v}_{0y}}{\mechanical{g}}=\frac{\mechanical{v}_{0y}}{\mechanical{v}_{\mathrm{ter}}}.
$$

It compares the vertical launch speed with the terminal speed $\mechanical{v}_{\mathrm{ter}}=\mechanical{g}/\mechanical{k}$. The weak-drag result is valid only when $\mechanical{v}_{0y}\ll\mechanical{v}_{\mathrm{ter}}$: the projectile never moves fast enough for drag to be comparable with its weight.

For the trajectories in Fig. 1, $\mechanical{v}_{0y}/\mechanical{v}_{\mathrm{ter}}=0.22$ at $\mechanical{k}=\quantity{0.1}{s^{-1}}$. The formula gives $\quantity{65.3}{m}$, and the exact range is $\quantity{70.7}{m}$. At $\mechanical{k}=\quantity{0.3}{s^{-1}}$, the ratio is $0.65$, and the first-order formula fails ($\quantity{12.4}{m}$ instead of $\quantity{47.2}{m}$). For the $\quantity{1450}{m\,s^{-1}}$ shell in the drag-free example, the vertical launch speed is about $\quantity{1190}{m\,s^{-1}}$. This is far above any realistic terminal speed, so the shell is far outside the weak-drag regime.

The animation launches two identical projectiles together, one without drag and one with $\mechanical{k}=\quantity{0.2}{s^{-1}}$. The arrows show the velocities.

```manim
const { Axes, Dot, Arrow, Text, ParametricFunction, ValueTracker, Create, FadeIn, linear } = manim;

// v0 = 30 m/s at 45 deg, g = 9.81 m/s^2. Drag-free and linear drag k = 0.2 1/s.
const g = 9.81, vx0 = 30 / Math.SQRT2, vy0 = 30 / Math.SQRT2, k = 0.2;
const T0 = 2 * vy0 / g, Td = 3.8384;            // landing times (Td from y(Td) = 0)
const free = (t) => [vx0 * t, vy0 * t - 0.5 * g * t * t];
const dragP = (t) => [vx0 / k * (1 - Math.exp(-k * t)), -g * t / k + (k * vy0 + g) / (k * k) * (1 - Math.exp(-k * t))];
const freeV = (t) => [vx0, vy0 - g * t];
const dragV = (t) => [vx0 * Math.exp(-k * t), -g / k + (k * vy0 + g) / k * Math.exp(-k * t)];

const axes = new Axes({ xRange: [0, 100, 20], yRange: [0, 25, 5], xLength: 10.5, yLength: 4.4,
  axisConfig: { includeNumbers: false } }).shift([0, -0.5, 0]);
const pathF = new ParametricFunction({ func: (t) => free(t), tRange: [0, T0], axes: axes, numSamples: 200, color: '#bbbbbb', strokeWidth: 3 });
const pathD = new ParametricFunction({ func: (t) => dragP(t), tRange: [0, Td], axes: axes, numSamples: 200, color: '#fc6255', strokeWidth: 3 });
const labs = [
  new Text({ text: 'no drag', fontSize: 22, color: '#bbbbbb' }).moveTo([2.6, 2.6, 0]),
  new Text({ text: 'linear drag, k = 0.2 /s', fontSize: 22, color: '#fc6255' }).moveTo([2.6, 2.1, 0]),
  new Text({ text: 'x (m)', fontSize: 20 }).moveTo(axes.c2p(100, 0)).shift([0.1, -0.4, 0]),
];
scene.add(axes, ...labs);

const tr = new ValueTracker(0);
const s = 0.05;   // scene units per (m/s) for the velocity arrows
const dF = new Dot({ point: axes.c2p(0, 0), radius: 0.09, color: '#ffffff' });
const dD = new Dot({ point: axes.c2p(0, 0), radius: 0.09, color: '#fc6255' });
let arrows = [];
const draw = () => {
  const t = tr.getValue(), tf = Math.min(t, T0), td = Math.min(t, Td);
  const pF = axes.c2p(...free(tf)), pD = axes.c2p(...dragP(td));
  if (arrows.length) scene.remove(...arrows);
  arrows = [];
  if (t < T0) { const v = freeV(tf); arrows.push(new Arrow({ start: pF, end: [pF[0] + s * v[0], pF[1] + s * v[1], 0], color: '#ffffff', buff: 0, strokeWidth: 3 })); }
  if (t < Td) {
    const v = dragV(td);
    arrows.push(new Arrow({ start: pD, end: [pD[0] + s * v[0], pD[1] + s * v[1], 0], color: '#fc6255', buff: 0, strokeWidth: 3 }));
    arrows.push(new Arrow({ start: pD, end: [pD[0] + s * v[0], pD[1], 0], color: '#ffff00', buff: 0, strokeWidth: 3 }));
  }
  if (arrows.length) scene.add(...arrows);
};
dF.addUpdater((m) => { m.moveTo(axes.c2p(...free(Math.min(tr.getValue(), T0)))); draw(); });
dD.addUpdater((m) => { m.moveTo(axes.c2p(...dragP(Math.min(tr.getValue(), Td)))); });
scene.add(dF, dD);
draw();

const vxLab = new Text({ text: 'yellow: horizontal velocity of the drag projectile, decays as exp(-kt)', fontSize: 20, color: '#ffff00' }).moveTo([0, -3.45, 0]);
await scene.play(new FadeIn(vxLab));
await scene.play(
  new Create(pathF, { duration: 9, rateFunc: linear }),
  new Create(pathD, { duration: 9 * Td / T0, rateFunc: linear }),
  tr.animateTo(T0, { duration: 9, rateFunc: linear }),
);
dF.clearUpdaters(); dD.clearUpdaters();
if (arrows.length) scene.remove(...arrows);
const rF = new Text({ text: 'R = 91.7 m', fontSize: 22, color: '#bbbbbb' }).moveTo(axes.c2p(91.7, 0)).shift([0, 0.75, 0]);
const rD = new Text({ text: 'R = 56.8 m', fontSize: 22, color: '#fc6255' }).moveTo(axes.c2p(56.8, 0)).shift([0, 0.75, 0]);
await scene.play(new FadeIn(rF), new FadeIn(rD));
await scene.wait(1.5);
```

**Fig. 2** Two projectiles launched together at $\quantity{30}{m\,s^{-1}}$ and $45^\circ$. The gray one has no drag; the red one has linear drag with $\mechanical{k}=\quantity{0.2}{s^{-1}}$. The yellow arrow is the horizontal velocity of the drag projectile, which decreases as $\exp(-\mechanical{k}t)$. The drag projectile lands earlier ($\quantity{3.84}{s}$ instead of $\quantity{4.32}{s}$) and shorter ($\quantity{56.8}{m}$ instead of $\quantity{91.7}{m}$). Here $\mechanical{v}_{0y}/\mechanical{v}_{\mathrm{ter}}=0.43$, so the first-order formula for $\mechanical{R}'$ is only a rough estimate.

## Other material from the same lectures

The two sections below come from the same lectures but are not about drag. The pendulum note and the Chapter 5 notes on momentum treat them in full.

##### Sliding in a circular track

A block is on the inside of a circular track. The radius $\mechanical{r}$ is fixed, and $\mechanical{\phi}$ is the angle from the downward vertical. The normal force points toward the center. The component of weight tangent to the track is restoring.

$$
\mechanical{F}_{\mathrm{tan}}=-\mechanical{m}\mechanical{g}\sin\mechanical{\phi}
=\mechanical{m}\mechanical{r}\mechanical{\ddot\phi},
\qquad
\mechanical{\ddot\phi}=-\frac{\mechanical{g}}{\mechanical{r}}\sin\mechanical{\phi}.
$$

For small $\mechanical{\phi}$, use $\sin\mechanical{\phi}\simeq\mechanical{\phi}$ to obtain $\mechanical{\ddot\phi}\simeq-\signal{\omega}^2\mechanical{\phi}$ with $\signal{\omega}^2=\mechanical{g}/\mechanical{r}$. The Taylor expansions are

$$
\sin\mechanical{\phi}=\mechanical{\phi}-\frac{\mechanical{\phi}^3}{3!}+\frac{\mechanical{\phi}^5}{5!}-\frac{\mechanical{\phi}^7}{7!}+\cdots,
\qquad
\cos\mechanical{\phi}=1-\frac{\mechanical{\phi}^2}{2!}+\frac{\mechanical{\phi}^4}{4!}-\cdots.
$$

##### Momentum of a system

For three particles, the total internal force is the sum of $\mechanical{\vec F}_{12}$, $\mechanical{\vec F}_{13}$, $\mechanical{\vec F}_{21}$, $\mechanical{\vec F}_{23}$, $\mechanical{\vec F}_{31}$, and $\mechanical{\vec F}_{32}$. For $n$ particles, split the net force into external and internal contributions.

$$
\begin{aligned}
\mechanical{\vec F}_{\mathrm{net}}
&=\mechanical{\vec F}_{\mathrm{net}}^{(\mathrm{ext})}
+\sum_{\substack{\alpha,\beta=1\\\alpha\ne\beta}}^n\mechanical{\vec F}_{\alpha\beta}\\
&=\mechanical{\vec F}_{\mathrm{net}}^{(\mathrm{ext})}
+\sum_{\substack{\alpha,\beta=1\\\alpha>\beta}}^n
(\mechanical{\vec F}_{\alpha\beta}+\mechanical{\vec F}_{\beta\alpha})
=\mechanical{\vec F}_{\mathrm{net}}^{(\mathrm{ext})}.
\end{aligned}
$$

The internal terms cancel by Newton’s third law. Summing Newton’s second law over the particles gives $\mathrm d\mechanical{\vec P}/\mathrm dt=\mechanical{\vec F}_{\mathrm{net}}^{(\mathrm{ext})}$. If the net external force is zero, the total momentum is constant and $\mechanical{\vec P}_f-\mechanical{\vec P}_i=0$.

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec r}$, $\mechanical{r}$ | $\unit{m}$ | Position vector and radial distance | The displacement from the origin and its magnitude, or the radius of the track. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{x}_0$, $\mechanical{y}_0$ | $\unit{m}$ | Cartesian position components | Horizontal and vertical position, and their initial values. |
| $\mechanical{\vec v}$, $\mechanical{v}$, $\mechanical{v}_x$, $\mechanical{v}_y$ | $\unit{m\,s^{-1}}$ | Velocity, speed, and components | The directed rate of change of position. |
| $\mechanical{v}_0$, $\mechanical{v}_{0x}$, $\mechanical{v}_{0y}$ | $\unit{m\,s^{-1}}$ | Launch speed and components | The speed and velocity components at launch. |
| $\mechanical{v}_{\mathrm{ter}}$ | $\unit{m\,s^{-1}}$ | Terminal speed | The falling speed $\mechanical{g}/\mechanical{k}$ at which linear drag balances weight. |
| $\mechanical{\theta}$, $\mechanical{\phi}$ | $\unit{rad}$ | Angles | The launch angle above the horizontal, and the angle of the block from the downward vertical. |
| $\mechanical{\ddot\phi}$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | Second time derivative of the angle on the track. |
| $\mechanical{\vec F}$, $\mechanical{\vec F}_{\mathrm{net}}$, $\mechanical{F}_{\mathrm{tan}}$ | $\unit{N}$ | Force, net force, and tangential force | Individual forces, their vector sum, and the weight component along the track. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The inertia of the body in Newton’s second law. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $t$, $t_f$, $t_{\max}$ | $\unit{s}$ | Time | The time coordinate, the drag-free flight time, and the time of maximum height. |
| $T$, $T_0$ | $\unit{s}$ | Flight time | Positive time when the projectile returns to launch height, with and without drag. |
| $\mechanical{\vec P}$ | $\unit{kg\,m\,s^{-1}}$ | Total linear momentum | Vector sum of the individual particle momenta. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Frequency in radians per second for the small oscillation. |
| $\mechanical{\vec f}$, $\mechanical{f}_{\mathrm{lin}}$, $\mechanical{f}_{\mathrm{quad}}$ | $\unit{N}$ | Drag force and term magnitudes | Drag opposes motion and has linear and quadratic speed terms. |
| $\mechanical{b}$ | $\unit{N\,s\,m^{-1}}$ | Linear drag coefficient | Multiplier of speed in the linear drag term. |
| $\mechanical{c}$ | $\unit{N\,s^2\,m^{-2}}$ | Quadratic drag coefficient | Multiplier of speed squared in the quadratic drag term. |
| $\mechanical{D}$ | $\unit{m}$ | Diameter | The diameter of the spherical projectile. |
| $\mechanical{\beta}$ | $\unit{N\,s\,m^{-2}}$ | Linear drag factor | Coefficient of diameter in the formula for linear drag. |
| $\mechanical{\gamma}$ | $\unit{N\,s^2\,m^{-4}}$ | Quadratic drag factor | Coefficient of diameter squared in the formula for quadratic drag. |
| $\mechanical{R}$, $\mechanical{R}'$ | $\unit{m}$ | Horizontal range | Horizontal distance to the landing point, with a prime used for the weak-drag result. |
| $\mechanical{k}$ | $\unit{s^{-1}}$ | Linear drag rate | Linear drag coefficient divided by the projectile mass. |
| $\mechanical{h}$ | $\unit{m}$ | Initial height | Vertical coordinate at launch in the drag calculation. |
| $C$ | depends on use | Integration constants | Constants fixed by the initial conditions; their units follow the integrated equation. |

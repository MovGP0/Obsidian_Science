---
title: "Variational paths and the brachistochrone"
---

> [!TLDR]
> Use fixed-endpoint variations, cyclic coordinates, and a convenient path parameter to derive stationary paths. Examples are the shortest path, Fermat’s principle, the brachistochrone (a cycloid), and Hamilton’s principle.

> [!note]
> These notes are an edited transcription of handwritten lecture notes and sketches (Physics 105). Where the handwriting had a sign slip, the text below gives the corrected form: the energy line of the brachistochrone setup and the last radical of the polar shortest-path calculation.

## Worked lecture material

##### Variational problems

Compare a candidate curve with an alternate curve joining the same fixed endpoints. For a path $\mechanical{y}(\mechanical{x})$ with increasing $\mechanical{x}$, the arc length is

$$
\mechanical{L}[\mechanical{y}]
=\int_{\mechanical{x}_1}^{\mechanical{x}_2}
\sqrt{1+(\mechanical{y}')^2}\,\mathrm d\mechanical{x}.
$$

The objective in the shortest-path problem is to minimize this length over curves. The idea is the same as for an ordinary function, whose derivative is zero at a smooth interior extremum. Here the "variable" is a whole curve.

##### Fermat’s principle

Light follows a path of stationary travel time. For example, a ray that enters a medium of refractive index $1.1$ from one of index $1.0$ bends toward the normal. In a medium of index $\signal{n}$, the speed is $\mechanical{v}=\mechanical{c}/\signal{n}$. The travel time along a path is

$$
\begin{aligned}
T&=\int_1^2\frac{\mathrm d\mechanical{s}}{\mechanical{v}}
=\frac1{\mechanical{c}}\int_1^2\signal{n}\,\mathrm d\mechanical{s}\\
&=\frac1{\mechanical{c}}\int_{\mechanical{x}_1}^{\mechanical{x}_2}
\signal{n}(\mechanical{x},\mechanical{y})\sqrt{1+(\mechanical{y}')^2}\,
\mathrm d\mechanical{x}.
\end{aligned}
$$

This is the least-time path. The overall constant $1/\mechanical{c}$ can be dropped when comparing paths.

##### Stationary functional and fixed endpoints

Both examples have the general form $S[y]=\int_{x_1}^{x_2}f(y(x),y'(x),x)\,\mathrm dx$. Seek a curve $y(x)$ for which $S$ is stationary. Compare it with $Y(x)=y(x)+\eta(x)$, where $\eta(x_1)=\eta(x_2)=0$ so the varied curve keeps the endpoints.

##### Deriving the Euler–Lagrange equation

Introduce the scalar variation parameter $\alpha$ and set $Y(x)=y(x)+\alpha\eta(x)$. The varied functional becomes an ordinary function of $\alpha$.

$$
S(\alpha)=\int_{x_1}^{x_2}f(Y(x),Y'(x),x)\,\mathrm dx.
$$

Stationarity requires $\mathrm dS/\mathrm d\alpha=0$ at $\alpha=0$ for every allowed $\eta$. In the chain rule, $\partial_\alpha Y=\eta$, $\partial_\alpha Y'=\eta'$, and $\partial_\alpha x=0$. Thus

$$
\begin{aligned}
\left.\frac{\mathrm dS}{\mathrm d\alpha}\right|_{\alpha=0}
&=\int_{x_1}^{x_2}\left(
\frac{\partial f}{\partial y}\eta+\frac{\partial f}{\partial y'}\eta'
\right)\mathrm dx\\
&=\left[\frac{\partial f}{\partial y'}\eta\right]_{x_1}^{x_2}
+\int_{x_1}^{x_2}\left[
\frac{\partial f}{\partial y}
-\frac{\mathrm d}{\mathrm dx}\left(\frac{\partial f}{\partial y'}\right)
\right]\eta\,\mathrm dx.
\end{aligned}
$$

The boundary term from integration by parts vanishes because the endpoints are fixed. Since the variation in the interior is arbitrary, the bracketed integrand coefficient must vanish.

$$
\frac{\partial f}{\partial y}
-\frac{\mathrm d}{\mathrm dx}\left(\frac{\partial f}{\partial y'}\right)=0.
$$

##### Second form of the Euler–Lagrange equation

For $f=f(y,y',x)$, use the chain rule and the product rule.

$$
\begin{aligned}
\frac{\mathrm df}{\mathrm dx}
&=\frac{\partial f}{\partial x}+y'\frac{\partial f}{\partial y}
+y''\frac{\partial f}{\partial y'},\\
\frac{\mathrm d}{\mathrm dx}\left(y'\frac{\partial f}{\partial y'}\right)
&=y''\frac{\partial f}{\partial y'}
+y'\frac{\mathrm d}{\mathrm dx}\left(\frac{\partial f}{\partial y'}\right).
\end{aligned}
$$

Subtract the first equation from the second. The Euler–Lagrange equation cancels the remaining terms proportional to $y'$, giving

$$
\frac{\mathrm d}{\mathrm dx}
\left(y'\frac{\partial f}{\partial y'}-f\right)
+\frac{\partial f}{\partial x}=0.
$$

If $f$ has no explicit dependence on $x$, the expression in parentheses is constant.

##### Why the straight line is not the fastest descent

Before the calculation, predict the answer. A body slides from rest without friction from one point to a lower point. The straight line is the shortest path, but its speed grows slowly because the line is not steep at the start. The speed at each point depends only on the height already lost. A path that first drops steeply gains speed early and keeps this speed for the rest of the trip. This gain can be larger than the cost of the longer path. The fastest path is therefore curved: steep at the start and flatter at the end.

For endpoints that are $2\mechanical{a}$ apart vertically and $\pi\mechanical{a}$ apart horizontally, the descent times are:

| Path | Descent time in units of $\sqrt{\mechanical{a}/\mechanical{g}}$ | For $\mechanical{a}=\quantity{1}{m}$, $\mechanical{g}=\quantity{9.81}{m\,s^{-2}}$ |
| --- | --- | --- |
| Straight line | $3.724$ | $\quantity{1.189}{s}$ |
| Circular arc that starts vertically | $3.221$ | $\quantity{1.028}{s}$ |
| Cycloid (derived below) | $\pi\approx3.142$ | $\quantity{1.003}{s}$ |

##### Brachistochrone setup

The goal is to find the path of shortest travel time for a body released from rest and sliding under gravity. Measure $\mechanical{x}$ downward from the release point and $\mechanical{y}$ horizontally. Conservation of $\energy{E}=\energy{T}+\energy{U}$ with $\energy{U}=-\mechanical{m}\mechanical{g}\mechanical{x}$ and $\energy{E}=0$ gives $\mechanical{v}=\sqrt{2\mechanical{g}\mechanical{x}}$.

$$
T=\int_1^2\frac{\mathrm d\mechanical{s}}{\mechanical{v}}
=\int_{\mechanical{x}_1}^{\mechanical{x}_2}
\frac{\sqrt{1+(\mechanical{y}')^2}}{\sqrt{2\mechanical{g}\mechanical{x}}}\,
\mathrm d\mechanical{x}.
$$

The integrand depends explicitly on $\mechanical{x}$ and on the slope $\mechanical{y}'$. It has no explicit dependence on $\mechanical{y}$, so $\mechanical{y}$ is a cyclic coordinate.

##### Integrating the brachistochrone equation

Because the time integrand is independent of $\mechanical{y}$, the Euler–Lagrange equation gives a constant $\partial f/\partial\mechanical{y}'$. Absorb the factor $1/\sqrt{2\mechanical{g}}$ into the constant and parameterize it by a positive length $\mechanical{a}$.

$$
\frac{\mechanical{y}'}{\sqrt{\mechanical{x}}\sqrt{1+(\mechanical{y}')^2}}
=\frac1{\sqrt{2\mechanical{a}}},
\qquad
(\mechanical{y}')^2=\frac{\mechanical{x}}{2\mechanical{a}-\mechanical{x}}.
$$

Choose the branch for increasing $\mechanical{y}$ on the downward segment. Substitute $\mechanical{x}=\mechanical{a}(1-\cos\theta)$ so that $\mathrm d\mechanical{x}=\mechanical{a}\sin\theta\,\mathrm d\theta$. For $0<\theta<\pi$,

$$
\sqrt{\frac{\mechanical{x}}{2\mechanical{a}-\mechanical{x}}}
=\sqrt{\frac{1-\cos\theta}{1+\cos\theta}}
=\frac{1-\cos\theta}{\sin\theta}.
$$

The last equality uses $\sin^2\theta+\cos^2\theta=1$ and $\sin\theta>0$ on this segment. The sine cancels in the integral, leaving $\mechanical{y}=\int\mechanical{a}(1-\cos\theta)\,\mathrm d\theta$. Choose $\mechanical{y}=0$ at $\theta=0$ to obtain the cycloid.

$$
\mechanical{x}=\mechanical{a}(1-\cos\theta),
\qquad
\mechanical{y}=\mechanical{a}(\theta-\sin\theta).
$$

This is the curve that a point on the rim of a circle of radius $\mechanical{a}$ traces when the circle rolls along the horizontal line $\mechanical{x}=0$. At $\theta=\pi$ the curve reaches its lowest point, $\mechanical{x}=2\mechanical{a}$ and $\mechanical{y}=\pi\mechanical{a}$. These are the endpoints of the comparison table above.

```graph
bounds: [-0.45, 0.68, 3.75, -2.55]
height: 472
width: 630
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[0, 0], [3.1416, -2]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9aa5b1', strokeWidth: 3}},
  {type: curve, def: [f:2.2074-2.2074*cos(x), f:-2.2074*sin(x), 0, 2.0078], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: curve, def: [f:x-sin(x), f:cos(x)-1, 0, 3.1416], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3.5}},
  {type: point, def: [0, 0], att: {size: 4, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: point, def: [3.1416, -2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#111827', strokeColor: '#111827'}},
  {type: text, def: [-0.08, 0.12, '1'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'bottom'}},
  {type: text, def: [3.25, -2.12, '2'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'top'}},
  {type: line, def: [[1.45, 0.52], [1.75, 0.52]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#9aa5b1', strokeWidth: 3}},
  {type: text, def: [1.82, 0.52, 'straight line: 1.189 s'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[1.45, 0.34], [1.75, 0.34]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: text, def: [1.82, 0.34, 'circular arc: 1.028 s'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: line, def: [[1.45, 0.16], [1.75, 0.16]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#dc2626', strokeWidth: 3.5}},
  {type: text, def: [1.82, 0.16, 'cycloid: 1.003 s'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [3.7, -0.22, 'y (m)'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.08, -2.45, '−x (m)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom'}}
]
```

**Fig. 1** Three tracks from the release point 1 to point 2 at $\mechanical{x}=2\mechanical{a}$ (downward) and $\mechanical{y}=\pi\mechanical{a}$ (horizontal), for $\mechanical{a}=\quantity{1}{m}$: straight line (gray), circular arc that starts vertically (blue), and the cycloid $\mechanical{x}=\mechanical{a}(1-\cos\theta)$, $\mechanical{y}=\mechanical{a}(\theta-\sin\theta)$, $0\le\theta\le\pi$ (red). The vertical axis shows $-\mechanical{x}$, so down in the figure is down in space. The legend gives the descent times from rest for $\mechanical{g}=\quantity{9.81}{m\,s^{-2}}$.

```manim
const { Line, Dot, Circle, Text, ParametricFunction, TracedPath, Create, FadeIn, FadeOut, ValueTracker, linear } = manim;

// a = 1 m, g = 9.81 m/s^2. Screen: right = +y (horizontal), up = -x (x points down). Time slowed 5 times.
const g = 9.81, a = 1, slow = 5;
const S = 1.6, O = [-2.6, 2.0, 0];
const P = (yh, xd) => [O[0] + S * yh, O[1] - S * xd, 0];
const c = (Math.PI ** 2 + 4) / (2 * Math.PI), phiB = 2.0078;
const cyc = (th) => P(a * (th - Math.sin(th)), a * (1 - Math.cos(th)));
const arc = (ph) => P(c - c * Math.cos(ph), c * Math.sin(ph));

const lineTrack = new Line({ start: P(0, 0), end: P(Math.PI, 2), color: '#9aa5b1', strokeWidth: 4 });
const arcTrack = new ParametricFunction({ func: (u) => arc(u), tRange: [0, phiB], numSamples: 150, color: '#5b8def', strokeWidth: 4 });
const cycTrack = new ParametricFunction({ func: (u) => cyc(u), tRange: [0, Math.PI], numSamples: 150, color: '#fc6255', strokeWidth: 4 });

// Arc timing: t(phi) with phi = w^2 (finite integrand at the start), then inverse lookup.
const N = 400, wB = Math.sqrt(phiB), tab = [0];
const dtdw = (w) => (w < 1e-9) ? 2 * c / Math.sqrt(2 * g * c) : c * 2 * w / Math.sqrt(2 * g * c * Math.sin(w * w));
for (let i = 1; i <= N; i++) {
  const w0 = wB * (i - 1) / N, w1 = wB * i / N;
  tab.push(tab[i - 1] + (w1 - w0) * (dtdw(w0) + 4 * dtdw((w0 + w1) / 2) + dtdw(w1)) / 6);
}
function arcPhi(t) {
  if (t >= tab[N]) return phiB;
  let i = 1;
  while (tab[i] < t) i++;
  const f = (t - tab[i - 1]) / (tab[i] - tab[i - 1]);
  const w = wB * (i - 1 + f) / N;
  return w * w;
}
const L = Math.hypot(Math.PI, 2), aLine = g * 2 / L;
const linePos = (t) => { const s = Math.min(L, 0.5 * aLine * t * t); return P(Math.PI * s / L, 2 * s / L); };

const clock = new ValueTracker(0);
const bLine = new Dot({ point: P(0, 0), radius: 0.11, color: '#dddddd' });
const bArc = new Dot({ point: P(0, 0), radius: 0.11, color: '#5b8def' });
const bCyc = new Dot({ point: P(0, 0), radius: 0.11, color: '#fc6255' });
bLine.addUpdater((m) => { m.moveTo(linePos(clock.getValue())); });
bArc.addUpdater((m) => { m.moveTo(arc(arcPhi(clock.getValue()))); });
bCyc.addUpdater((m) => { m.moveTo(cyc(Math.min(Math.PI, clock.getValue() * Math.sqrt(g / a)))); });

const title = new Text({ text: 'Race from rest (slowed 5×)', fontSize: 28 }).moveTo([3.4, 3.3, 0]);
const t1 = new Text({ text: 'line 1.19 s', fontSize: 24, color: '#dddddd' }).moveTo([4.6, 2.5, 0]);
const t2 = new Text({ text: 'circle 1.03 s', fontSize: 24, color: '#5b8def' }).moveTo([4.6, 1.95, 0]);
const t3 = new Text({ text: 'cycloid 1.00 s', fontSize: 24, color: '#fc6255' }).moveTo([4.6, 1.4, 0]);

await scene.play(new Create(lineTrack), new Create(arcTrack), new Create(cycTrack), new FadeIn(title));
scene.add(bLine, bArc, bCyc);
await scene.play(clock.animateTo(1.25, { duration: 1.25 * slow, rateFunc: linear }));
await scene.play(new FadeIn(t3), new FadeIn(t2), new FadeIn(t1));
await scene.wait(1);
bLine.clearUpdaters(); bArc.clearUpdaters(); bCyc.clearUpdaters();

// Rolling circle: centre at (y, x) = (a th, a); the rim point traces the cycloid.
await scene.play(new FadeOut(lineTrack), new FadeOut(arcTrack), new FadeOut(cycTrack), new FadeOut(bLine), new FadeOut(bArc), new FadeOut(bCyc),
  new FadeOut(t1), new FadeOut(t2), new FadeOut(t3), new FadeOut(title));
const title2 = new Text({ text: 'A rolling circle traces the cycloid', fontSize: 28 }).moveTo([3.2, 3.3, 0]);
const ceiling = new Line({ start: P(-0.3, 0), end: P(Math.PI + 0.6, 0), color: '#aaaaaa', strokeWidth: 3 });
const th = new ValueTracker(0);
const wheel = new Circle({ radius: S * a, color: '#58c4dd', strokeWidth: 3 }).moveTo(P(0, a));
wheel.addUpdater((m) => { m.moveTo(P(a * th.getValue(), a)); });
const rim = new Dot({ point: cyc(0), radius: 0.1, color: '#ffcc00' });
rim.addUpdater((m) => { m.moveTo(cyc(th.getValue())); });
const spoke = new Line({ start: P(0, a), end: cyc(0), color: '#58c4dd', strokeWidth: 2 });
spoke.addUpdater((m) => { m.become(new Line({ start: P(a * th.getValue(), a), end: cyc(th.getValue()), color: '#58c4dd', strokeWidth: 2 })); });
await scene.play(new FadeIn(title2), new Create(ceiling), new Create(wheel), new FadeIn(rim), new FadeIn(spoke));
const trace = new TracedPath(rim, { strokeColor: '#fc6255', strokeWidth: 4, minDistanceToNewPoint: 0.02 });
scene.add(trace);
await scene.play(th.animateTo(Math.PI, { duration: 4, rateFunc: linear }));
wheel.clearUpdaters(); rim.clearUpdaters(); spoke.clearUpdaters(); trace.clearUpdaters();
await scene.wait(2);
```

**Fig. 2** First, three beads start from rest at the same time on the straight line, the circular arc, and the cycloid of Fig. 1, with the motion slowed down by a factor of 5. The cycloid bead arrives first. Then a circle of radius $\mechanical{a}$ rolls along the line $\mechanical{x}=0$, and a point on its rim traces the same cycloid.

##### Shortest path in polar coordinates

The second form of the Euler–Lagrange equation also applies when the independent and dependent variables are exchanged. Then the functional is written $S=\int f(x,x',y)\,\mathrm dy$, with $x'=\mathrm dx/\mathrm dy$.

As an application, use $\theta$ as the independent variable and let $\mechanical{r}'=\mathrm d\mechanical{r}/\mathrm d\theta$. For increasing $\theta$,

$$
\mathrm d\mechanical{\vec s}=\hat r\,\mathrm d\mechanical{r}
+\hat\theta\,\mechanical{r}\,\mathrm d\theta,
\qquad
\mathrm d\mechanical{s}
=\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}\,\mathrm d\theta.
$$

The length integrand $f=\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}$ has no explicit $\theta$ dependence. Therefore $f-\mechanical{r}'\partial f/\partial\mechanical{r}'$ is constant. Differentiate and combine the terms over a common denominator.

$$
\begin{aligned}
\frac{\partial f}{\partial\mechanical{r}'}
&=\frac{\mechanical{r}'}{\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}},\\
\mechanical{b}
&=\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}
-\frac{(\mechanical{r}')^2}{\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}}
=\frac{\mechanical{r}^2}{\sqrt{(\mechanical{r}')^2+\mechanical{r}^2}}.
\end{aligned}
$$

Squaring gives $\mechanical{r}^4=\mechanical{b}^2[(\mechanical{r}')^2+\mechanical{r}^2]$, hence

$$
(\mechanical{r}')^2=\frac{\mechanical{r}^2(\mechanical{r}^2-\mechanical{b}^2)}
{\mechanical{b}^2}.
$$

On the branch with increasing radius, the polar length equation separates as

$$
\frac{\mathrm d\mechanical{r}}{\mathrm d\theta}
=\frac{\mechanical{r}\sqrt{\mechanical{r}^2-\mechanical{b}^2}}{\mechanical{b}},
\qquad
\theta=\int\frac{\mechanical{b}\,\mathrm d\mechanical{r}}
{\mechanical{r}\sqrt{\mechanical{r}^2-\mechanical{b}^2}}.
$$

To finish the integral, substitute $\mechanical{r}=\mechanical{b}/\cos u$ with $0\le u<\pi/2$. Then $\mathrm d\mechanical{r}=\mechanical{b}\sin u\,\mathrm du/\cos^2u$ and $\sqrt{\mechanical{r}^2-\mechanical{b}^2}=\mechanical{b}\tan u$, so the integrand reduces to $\mathrm du$. With an integration constant $\theta_0$,

$$
\theta-\theta_0=\arccos\frac{\mechanical{b}}{\mechanical{r}}
\quad\Longrightarrow\quad
\mechanical{r}\cos(\theta-\theta_0)=\mechanical{b}.
$$

This is the polar equation of a straight line at distance $\mechanical{b}$ from the origin, with its closest point in the direction $\theta_0$. The variational calculation confirms the expected answer: the shortest path in the plane is a straight line.

##### Chapter 7 and Hamilton’s principle

A one-dimensional spring obeys $\mechanical{m}\mechanical{\ddot x}=-\mechanical{k}\mechanical{x}$, with total energy $\energy{E}_{\mathrm T}=\energy{T}+\energy{U}$. The Lagrangian instead uses the difference $\energy{L}=\energy{T}-\energy{U}$. Hamilton’s principle states that the action is stationary for variations with fixed endpoints.

$$
\energy{S}=\int_{t_1}^{t_2}\energy{L}\,\mathrm dt.
$$

To transfer the general variational calculation to mechanics, replace the independent variable $x$ by $t$, the curve value $y$ by the position $\mechanical{x}$, and the slope $y'$ by $\mechanical{\dot x}$. For the spring, $\energy{T}=\tfrac12\mechanical{m}\mechanical{\dot x}^2$ and $\energy{U}=\tfrac12\mechanical{k}\mechanical{x}^2$. The equation for a stationary action is

$$
\frac{\partial\energy{L}}{\partial\mechanical{x}}
-\frac{\mathrm d}{\mathrm dt}
\left(\frac{\partial\energy{L}}{\partial\mechanical{\dot x}}\right)=0.
$$

With these energies it gives $-\mechanical{k}\mechanical{x}-\mechanical{m}\mechanical{\ddot x}=0$, which is Newton’s law for the spring.

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec s}$, $\mechanical{s}$ | $\unit{m}$ | Path element and path length | Displacement and distance measured along the path. |
| $\mechanical{r}$ | $\unit{m}$ | Radial distance | The distance from the origin in the polar shortest-path problem. |
| $\mechanical{x}$, $\mechanical{y}$ | $\unit{m}$ | Position coordinates | Cartesian coordinates of the path. In the brachistochrone, $\mechanical{x}$ points down and $\mechanical{y}$ is horizontal. For the spring, $\mechanical{x}$ is the displacement. |
| $\theta$, $\theta_0$ | $\unit{rad}$ | Angle | The polar angle, or the cycloid parameter (the rolling angle of the generating circle). |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Speed | The speed of the light or of the sliding body. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The mass of the sliding body or of the spring mass. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $t$, $t_1$, $t_2$ | $\unit{s}$ | Time | The time coordinate and the fixed end times of the action integral. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The energy associated with motion. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | Energy defined from the work of a conservative force. |
| $\energy{E}$, $\energy{E}_{\mathrm T}$ | $\unit{J}$ | Total mechanical energy | The sum of kinetic and potential energy. |
| $\mechanical{L}$ | $\unit{m}$ | Length | Total length of a candidate path. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Force magnitude per unit extension or compression, in the one-dimensional spring. |
| $\signal{n}$ | 1 | Refractive index | Ratio of the vacuum speed of light to the speed in the medium. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light in vacuum | Reference speed in the travel-time functional. |
| $T$ | $\unit{s}$ | Travel time | Time along a candidate path in Fermat’s principle or the brachistochrone problem. |
| $\mechanical{a}$ | $\unit{m}$ | Cycloid scale | Radius of the rolling circle that generates the brachistochrone cycloid. |
| $\mechanical{b}$ | $\unit{m}$ | Polar length integral constant | Constant from the absence of explicit azimuth dependence in the arc-length integrand; the distance of the line from the origin. |
| $\energy{L}$ | $\unit{J}$ | Lagrangian | Kinetic energy minus potential energy for the systems considered here. |
| $\energy{S}$ | $\unit{J\,s}$ | Action | Time integral of the Lagrangian along a candidate trajectory. |

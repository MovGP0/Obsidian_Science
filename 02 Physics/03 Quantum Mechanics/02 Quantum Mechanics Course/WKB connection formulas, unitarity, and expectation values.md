---
title: "WKB connection formulas, unitarity, and expectation values"
---

> [!TLDR]
> Analytic continuation around a turning point connects the decaying and oscillating WKB solutions and gives the phase $\pi/4$ and the quantization condition $\int p\,dx=\pi\hbar(n+\tfrac12)$. Unitary time evolution conserves overlaps and requires a Hermitian Hamiltonian, and an expectation value is the probability-weighted average of the eigenvalues.

## WKB connection formula

### WKB solutions

In one dimension, the stationary Schrödinger equation and the local classical momentum are

$$
\frac{\hbar^2}{2\mechanical{m}}\frac{d^2\psi}{d\mechanical{x}^2}
+[\energy{E}-U(\mechanical{x})]\psi(\mechanical{x})=0,
\qquad
\mechanical{p}(\mechanical{x})
=\sqrt{2\mechanical{m}[\energy{E}-U(\mechanical{x})]}.
$$

In the classically allowed region the WKB approximation is

$$
\psi(\mechanical{x})\simeq
\frac{C_1}{\sqrt{\mechanical{p}(\mechanical{x})}}
e^{\frac{i}{\hbar}\int_{\mechanical{x}_0}^{\mechanical{x}}\mechanical{p}(\mechanical{x}')\,d\mechanical{x}'}
+
\frac{C_2}{\sqrt{\mechanical{p}(\mechanical{x})}}
e^{-\frac{i}{\hbar}\int_{\mechanical{x}_0}^{\mechanical{x}}\mechanical{p}(\mechanical{x}')\,d\mechanical{x}'}.
$$

The approximation is good where the local wavelength $2\pi\hbar/\mechanical{p}$ changes slowly. It fails at a turning point, where $\mechanical{p}=0$ and the prefactor $1/\sqrt{\mechanical{p}}$ diverges. A connection formula tells how the coefficients on the two sides of the turning point are related, although the WKB form itself is not valid at the turning point.

### Continuation around the turning point

Consider a simple turning point at $\mechanical{x}=\mechanical{a}$ with $U$ increasing. On the right the momentum is imaginary, so take the decaying solution with the exponential $\exp[-\hbar^{-1}\int_{\mechanical{a}}^{\mechanical{x}}\lvert\mechanical{p}\rvert\,d\mechanical{x}']$.

To reach the left side without passing through the turning point, go around it in the complex plane. Let $\psi(\mechanical{x})\to\psi(z)$ with $z=\mechanical{x}+i\mechanical{y}$ and $\partial\psi/\partial z^*=0$. The coordinate identities are $\mechanical{x}=(z+z^*)/2$ and $\mechanical{y}=(z-z^*)/(2i)$. The continued equation is

$$
\frac{\hbar^2}{2\mechanical{m}}\frac{d^2\psi}{dz^2}+[\energy{E}-U(z)]\psi(z)=0.
$$

![[Kyle Kabasares - Quantum Mechanics II - Continuation around a turning point.png|**Fig. 26** A simple turning point and a contour that passes above it in the complex plane.]]

Linearize the potential as $U(z)\simeq \energy{E}-\mechanical{F}(z-\mechanical{a})$, where $\mechanical{F}=-U'(\mechanical{a})$. The magnitude of the real-axis momentum is proportional to $\lvert\mechanical{x}-\mechanical{a}\rvert^{1/2}$. Write $z-\mechanical{a}=\mechanical{\rho} e^{i\varphi}$. The WKB prefactor continued from the right is proportional to

$$
(z-\mechanical{a})^{-1/4}
=\mechanical{\rho}^{-1/4}e^{-i\varphi/4}.
$$

Along the semicircle $z=\mechanical{a}+\mechanical{\rho} e^{i\varphi}$, with fixed $\mechanical{\rho}$,

$$
dz=i\mechanical{\rho}e^{i\varphi}\,d\varphi.
$$

The continuation of the right-hand decay integrand, $\sqrt{2\mechanical{m}\lvert\mechanical{F}\rvert(z-\mechanical{a})}\,dz$, is proportional to $e^{3i\varphi/2}\,d\varphi$. The prefactor gets the factor $e^{-i\pi/4}$ as $\varphi$ goes from $0$ (the decaying side) to $\pi$ (the allowed side). This is the origin of the phase $\pi/4$. On the allowed side, the action gives oscillatory phases. The two conjugate oscillatory factors combine into a cosine with $\cos\alpha=(e^{i\alpha}+e^{-i\alpha})/2$, and this factor $1/2$ relates the two amplitudes.

```manim
const { Circle, Line, Arrow, Dot, DashedLine, Text, Create, FadeIn, ValueTracker, linear } = manim;

// Left: z = a + rho e^{i phi} moves on the upper semicircle around the turning point a.
// Right: the phase of (z - a)^(-1/4) is -phi/4 and rotates from 0 to -pi/4.
const c = [-3.3, -1.0, 0];
const rho = 2.0;
const zAt = (phi) => [c[0] + rho * Math.cos(phi), c[1] + rho * Math.sin(phi), 0];
const realAxis = new Line({ start: [-6.4, c[1], 0], end: [-0.4, c[1], 0], color: '#aaaaaa', strokeWidth: 2 });
const imagAxis = new DashedLine({ start: [c[0], c[1] - 0.6, 0], end: [c[0], c[1] + 2.7, 0], color: '#666666', strokeWidth: 1.5 });
const segs = [];
for (let i = 0; i < 48; i++) {
  segs.push(new Line({ start: zAt(Math.PI * i / 48), end: zAt(Math.PI * (i + 1) / 48), color: '#58c4dd', strokeWidth: 3 }));
}
const aDot = new Dot({ point: c, color: '#fc6255' });
const aLab = new Text({ text: 'a', fontSize: 24, color: '#fc6255' }).moveTo([c[0], c[1] - 0.4, 0]);
const reLab = new Text({ text: 'Re z', fontSize: 20, color: '#aaaaaa' }).moveTo([-0.4, c[1] - 0.4, 0]);
const rightLab = new Text({ text: 'decaying side, φ = 0', fontSize: 18 }).moveTo([c[0] + rho, c[1] - 0.8, 0]);
const leftLab = new Text({ text: 'allowed side, φ = π', fontSize: 18 }).moveTo([c[0] - rho, c[1] - 0.8, 0]);

const d = [3.4, -0.4, 0];
const R = 1.7;
const dial = new Circle({ radius: R, color: '#888888' }).moveTo(d);
const zeroRef = new DashedLine({ start: d, end: [d[0] + R + 0.3, d[1], 0], color: '#888888', strokeWidth: 2 });
const endRef = new DashedLine({ start: d, end: [d[0] + R * Math.cos(-Math.PI / 4), d[1] + R * Math.sin(-Math.PI / 4), 0], color: '#83c167', strokeWidth: 2 });
const dialLab = new Text({ text: 'phase of (z − a)^(−1/4) = −φ/4', fontSize: 22 }).moveTo([d[0], d[1] + R + 0.55, 0]);
const title = new Text({ text: 'Going around the turning point gives the WKB phase π/4', fontSize: 24 }).moveTo([0, 3.4, 0]);

const phi = new ValueTracker(0);
const zDot = new Dot({ point: zAt(0), color: '#ffff00' });
const radius = new Line({ start: c, end: zAt(0), color: '#ffff00', strokeWidth: 2 });
const pointer = new Arrow({ start: d, end: [d[0] + R, d[1], 0], color: '#ffff00' });
zDot.addUpdater((m) => { m.moveTo(zAt(phi.getValue())); });
radius.addUpdater((m) => { m.become(new Line({ start: c, end: zAt(phi.getValue()), color: '#ffff00', strokeWidth: 2 })); });
let prevTh = 0;
pointer.addUpdater((m) => {
  const th = -phi.getValue() / 4;
  m.rotate(th - prevTh, { aboutPoint: d });
  prevTh = th;
});

scene.add(title, realAxis, imagAxis, aDot, aLab, reLab);
await scene.play(...segs.map((s) => new Create(s, { duration: 1.2 })), new FadeIn(rightLab), new FadeIn(leftLab));
await scene.play(new Create(dial), new FadeIn(zeroRef), new FadeIn(dialLab), new FadeIn(zDot), new FadeIn(radius), new FadeIn(pointer));
await scene.wait(0.5);
await scene.play(phi.animateTo(Math.PI, { duration: 6, rateFunc: linear }));
zDot.clearUpdaters();
radius.clearUpdaters();
pointer.clearUpdaters();
const result = new Text({ text: 'at φ = π: phase −π/4', fontSize: 22, color: '#83c167' }).moveTo([d[0] + 0.4, d[1] - R - 0.5, 0]);
await scene.play(new FadeIn(endRef), new FadeIn(result));
await scene.wait(2);
```

**Fig. 26a** The point $z=\mechanical{a}+\mechanical{\rho}e^{i\varphi}$ moves on the upper semicircle from the decaying side ($\varphi=0$) to the allowed side ($\varphi=\pi$). The phase of the WKB prefactor $(z-\mechanical{a})^{-1/4}$ is $-\varphi/4$, so it rotates from $0$ to $-\pi/4$. This rotation is the phase $\pi/4$ in the connection formula.

### Connection formula

With amplitude $C$ on the allowed side, the connection formula for the decaying right-hand solution is

$$
\psi(\mechanical{x})\simeq
\begin{cases}
\displaystyle \frac{C}{\sqrt{\mechanical{p}(\mechanical{x})}}
\cos\left[\frac{1}{\hbar}\int_{\mechanical{x}}^{\mechanical{a}}\mechanical{p}(\mechanical{x}')\,d\mechanical{x}'-\frac{\pi}{4}\right],
& \mechanical{x}<\mechanical{a},\\[8pt]
\displaystyle\frac{C/2}{\sqrt{\lvert\mechanical{p}(\mechanical{x})\rvert}}
\exp\left[-\frac{1}{\hbar}\int_{\mechanical{a}}^{\mechanical{x}}\lvert\mechanical{p}(\mechanical{x}')\rvert\,d\mechanical{x}'\right],
& \mechanical{x}>\mechanical{a}.
\end{cases}
$$

The phase $\pi/4$ is dimensionless and stays outside the action divided by $\hbar$. The two WKB forms apply away from the immediate vicinity of the turning point.

### Check with the exact solution

For the linear potential, the Schrödinger equation has an exact solution. Use the dimensionless coordinate $s=(2\mechanical{m}\lvert\mechanical{F}\rvert/\hbar^2)^{1/3}(\mechanical{a}-\mechanical{x})$, which is positive on the allowed side. The equation becomes $d^2\psi/ds^2=-s\psi$, and the solution that decays for $\mechanical{x}>\mechanical{a}$ is the Airy function $\psi\propto\mathrm{Ai}(-s)$. In this coordinate the action is $\hbar^{-1}\int_{\mechanical{x}}^{\mechanical{a}}\mechanical{p}\,d\mechanical{x}'=\tfrac23s^{3/2}$, and $1/\sqrt{\mechanical{p}}\propto s^{-1/4}$. The two WKB forms of the connection formula become the asymptotic forms of the Airy function:

$$
\mathrm{Ai}(-s)\simeq
\begin{cases}
\pi^{-1/2}s^{-1/4}\cos\left(\tfrac23s^{3/2}-\tfrac{\pi}{4}\right), & s\gg1,\\[4pt]
\tfrac12\pi^{-1/2}\lvert s\rvert^{-1/4}e^{-\frac23\lvert s\rvert^{3/2}}, & s\ll-1.
\end{cases}
$$

The amplitude ratio $1:\tfrac12$ and the phase $\pi/4$ are those of the connection formula.

```graph
bounds: [-4.6, 0.95, 10.6, -0.65]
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
  {type: polygon, def: [[-1, -0.6], [1, -0.6], [1, 0.9], [-1, 0.9]], att: {fillColor: '#d9d9d9', fillOpacity: 0.35, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: curve, def: [[-4, -3.9, -3.8, -3.7, -3.6, -3.5, -3.4, -3.3, -3.2, -3.1, -3, -2.9, -2.8, -2.7, -2.6, -2.5, -2.4, -2.3, -2.2, -2.1, -2, -1.9, -1.8, -1.7, -1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 9.9, 10], [0.0010, 0.0012, 0.0014, 0.0017, 0.0021, 0.0026, 0.0031, 0.0038, 0.0046, 0.0055, 0.0066, 0.0079, 0.0094, 0.0112, 0.0133, 0.0157, 0.0186, 0.0218, 0.0256, 0.0300, 0.0349, 0.0406, 0.0470, 0.0543, 0.0625, 0.0717, 0.0820, 0.0935, 0.1061, 0.1200, 0.1353, 0.1519, 0.1698, 0.1892, 0.2098, 0.2317, 0.2547, 0.2788, 0.3037, 0.3292, 0.3550, 0.3808, 0.4063, 0.4309, 0.4542, 0.4757, 0.4948, 0.5110, 0.5236, 0.5320, 0.5356, 0.5338, 0.5262, 0.5123, 0.4917, 0.4643, 0.4299, 0.3886, 0.3408, 0.2868, 0.2274, 0.1635, 0.0961, 0.0267, -0.0433, -0.1123, -0.1785, -0.2400, -0.2951, -0.3419, -0.3788, -0.4044, -0.4174, -0.4172, -0.4032, -0.3755, -0.3348, -0.2820, -0.2189, -0.1474, -0.0703, 0.0097, 0.0892, 0.1650, 0.2337, 0.2922, 0.3375, 0.3674, 0.3800, 0.3745, 0.3508, 0.3095, 0.2526, 0.1826, 0.1029, 0.0178, -0.0683, -0.1506, -0.2244, -0.2851, -0.3291, -0.3535, -0.3564, -0.3373, -0.2971, -0.2380, -0.1635, -0.0783, 0.0121, 0.1017, 0.1843, 0.2540, 0.3059, 0.3358, 0.3413, 0.3218, 0.2783, 0.2137, 0.1329, 0.0417, -0.0527, -0.1429, -0.2216, -0.2822, -0.3196, -0.3303, -0.3131, -0.2692, -0.2021, -0.1173, -0.0221, 0.0750, 0.1653, 0.2405, 0.2935, 0.3191, 0.3147, 0.2802, 0.2189, 0.1362, 0.0402]], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: [f:PI**(-0.5)*x**(-0.25)*cos(2/3*x**1.5-PI/4), 0.1, 10], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:0.5*PI**(-0.5)*(-x)**(-0.25)*exp(-2/3*(-x)**1.5), -4, -0.1], att: {strokeColor: '#e07a5f', strokeWidth: 2, dash: 2, fixed: true}},
  {type: line, def: [[0, -0.6], [0, 0.9]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, dash: 1, fixed: true}},
  {type: text, def: [10.4, -0.05, 's'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.1, 0.88, 'turning point'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [-4.4, 0.88, 'forbidden (x > a)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [6.2, 0.88, 'allowed (x < a)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [3.6, 0.62, 'exact Ai(−s)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [3.6, 0.52, 'WKB oscillating form'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [-4.4, 0.62, 'WKB decaying form'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#e07a5f'}}
]
```

**Fig. 26b** Exact solution $\mathrm{Ai}(-s)$ (blue) for a linear potential and the two WKB forms of the connection formula (dashed). For $|s|\gtrsim1$ the WKB forms agree closely with the exact solution, with the same phase $\pi/4$ and the amplitude ratio $1:\tfrac12$. In the shaded band $|s|<1$ near the turning point, the WKB forms diverge and are not valid.

### Quantization condition

A bound state in a smooth well has two turning points. Denote the left and right turning points by $\mechanical{b}$ and $\mechanical{a}$, respectively. In the symmetric sketch $\mechanical{b}=-\mechanical{a}$.

![[Kyle Kabasares - Quantum Mechanics II - Two turning points in a well.png|**Fig. 27** A horizontal energy line intersects the potential at the two classical turning points.]]

Apply the connection formula at each turning point. Both continuations describe the same wavefunction in the allowed region, so they must match:

$$
\frac{C}{\sqrt{\mechanical{p}(\mechanical{x})}}
\cos\left[\frac{1}{\hbar}\int_{\mechanical{x}}^{\mechanical{a}}\mechanical{p}(\mechanical{x}')\,d\mechanical{x}'-\frac{\pi}{4}\right]
=
\frac{C'}{\sqrt{\mechanical{p}(\mechanical{x})}}
\cos\left[\frac{1}{\hbar}\int_{\mechanical{b}}^{\mechanical{x}}\mechanical{p}(\mechanical{x}')\,d\mechanical{x}'-\frac{\pi}{4}\right].
$$

The amplitudes satisfy $\lvert C\rvert=\lvert C'\rvert$. The two phases change in opposite directions with $\mechanical{x}$, so their sum must be an integer multiple of $\pi$. The sign of $C'/C$ accounts for odd multiples. This gives the WKB quantization condition

$$
\int_{\mechanical{b}}^{\mechanical{a}}\mechanical{p}(\mechanical{x})\,d\mechanical{x}
=\pi\hbar\left(n+\frac12\right),
\qquad n=0,1,2,\ldots.
$$

The term $\tfrac12$ comes from the two phases $\pi/4$, one at each turning point. For the harmonic oscillator the condition gives the exact energies $\hbar\signal{\omega}(n+\tfrac12)$.

## Unitarity and the Hermitian generator

### Conservation of overlaps

A state evolves as $\lvert\Psi(\mechanical{t})\rangle=U(\mechanical{t})\lvert\Psi(0)\rangle$, and its dual is $\langle\Psi(\mechanical{t})\rvert=\langle\Psi(0)\rvert U^\dagger(\mechanical{t})$. If two states are orthogonal initially, unitary evolution keeps their overlap zero:

$$
\langle\Psi(\mechanical{t})\mid\Phi(\mechanical{t})\rangle
=\langle\Psi(0)\lvert U^\dagger(\mechanical{t})U(\mechanical{t})\rvert\Phi(0)\rangle
=0.
$$

More generally, if evolution keeps both the orthogonality and the normalization of a complete orthonormal basis, then

$$
\langle i\lvert U^\dagger(\mechanical{t})U(\mechanical{t})\rvert j\rangle
=\delta_{ij},
\qquad
U^\dagger(\mechanical{t})U(\mechanical{t})=I.
$$

**Example 4.1.** For arbitrary states $\lvert A\rangle$ and $\lvert B\rangle$, the inner product of their evolved states is

$$
\langle A\lvert U^\dagger U\rvert B\rangle
=\langle A\lvert I\rvert B\rangle
=\langle A\mid B\rangle.
$$

Interchanging $A$ and $B$ gives the conjugate overlap, which also stays the same. Unitary evolution conserves all overlaps, and thus all probabilities.

### Hermitian Hamiltonian

Let $U(\mechanical{\epsilon})$ be the evolution over a short time $\mechanical{\epsilon}$, with $U(0)=I$. Expand a differentiable evolution to first order:

$$
U(\mechanical{\epsilon})=I-\frac{i\mechanical{\epsilon}}{\hbar}H+O(\mechanical{\epsilon}^2),
\qquad
U^\dagger(\mechanical{\epsilon})=I+\frac{i\mechanical{\epsilon}}{\hbar}H^\dagger+O(\mechanical{\epsilon}^2).
$$

Therefore,

$$
U^\dagger(\mechanical{\epsilon})U(\mechanical{\epsilon})
=I+\frac{i\mechanical{\epsilon}}{\hbar}(H^\dagger-H)+O(\mechanical{\epsilon}^2).
$$

Unitarity of $U$ requires the coefficient of $\mechanical{\epsilon}$ to be zero. The resulting condition is $H^\dagger=H$. Thus the evolution operator $U$ is unitary, and its generator $H$ is Hermitian.

### Schrödinger equation

The same expansion applied to a state gives

$$
\lim_{\mechanical{\epsilon}\to0}
\frac{\lvert\Psi(\mechanical{t}+\mechanical{\epsilon})\rangle-\lvert\Psi(\mechanical{t})\rangle}{\mechanical{\epsilon}}
=-\frac{i}{\hbar}H\lvert\Psi(\mechanical{t})\rangle.
$$

This is the time-dependent Schrödinger equation:

$$
i\hbar\frac{d}{d\mechanical{t}}\lvert\Psi(\mechanical{t})\rangle
=H\lvert\Psi(\mechanical{t})\rangle.
$$

## Expectation values

Expand a normalized state $\lvert A\rangle$ in an orthonormal eigenbasis of an observable $L$:

$$
\lvert A\rangle=\sum_i\alpha_i\lvert\lambda_i\rangle,
\qquad
L\lvert\lambda_i\rangle=\lambda_i\lvert\lambda_i\rangle.
$$

Then $L\lvert A\rangle=\sum_i\alpha_i\lambda_i\lvert\lambda_i\rangle$. Take the inner product with $\langle A\rvert$ and use orthonormality:

$$
\begin{aligned}
\langle A\lvert L\rvert A\rangle
&=\sum_{i,j}\alpha_j^*\alpha_i\lambda_i\langle\lambda_j\mid\lambda_i\rangle\\
&=\sum_i\lambda_i\lvert\alpha_i\rvert^2
=\langle L\rangle.
\end{aligned}
$$

The weight $\lvert\alpha_i\rvert^2$ is the probability of the $i$th eigenvector. For a degenerate outcome, add these weights over all eigenvectors with that eigenvalue. Thus the expectation value is the average of the possible measurement results, each weighted by its probability. It is the matrix element of the observable between the bra and the ket of the state.

A global phase $e^{i\theta}$ does not change the physical state. It multiplies the ket, and its complex conjugate multiplies the bra, so the two factors cancel in the expectation value.

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Particle mass. |
| $\mechanical{x}$, $\mechanical{x}_0$ | $\unit{m}$ | Position | Particle position and the lower limit of the WKB phase integral. |
| $\psi$ | $\unit{m^{-1/2}}$ | Wave function | Position-space amplitude of the stationary state. |
| $\energy{E}$ | $\unit{J}$ | Energy | Energy of the stationary state. |
| $U(\mechanical{x})$ | $\unit{J}$ | Potential energy | Position-dependent potential of the one-dimensional problem. |
| $\mechanical{p}(\mechanical{x})$ | $\unit{kg\,m\,s^{-1}}$ | Local classical momentum | Momentum $\sqrt{2\mechanical{m}[\energy{E}-U(\mechanical{x})]}$ at position $\mechanical{x}$. |
| $C$, $C'$, $C_1$, $C_2$ | — | WKB amplitudes | Constant coefficients of the WKB solutions. Their unit depends on the normalization. |
| $\mechanical{a}$, $\mechanical{b}$ | $\unit{m}$ | Turning points | Right and left classical turning points, where $\energy{E}=U$. |
| $\mechanical{F}$ | $\unit{N}$ | Force at the turning point | Force $-U'(\mechanical{a})$ in the linearized potential. |
| $z$, $\mechanical{y}$, $\mechanical{\rho}$ | $\unit{m}$ | Complex coordinate | Complex position $\mechanical{x}+i\mechanical{y}$ and its distance $\mechanical{\rho}=\lvert z-\mechanical{a}\rvert$ from the turning point. |
| $\varphi$ | $\unit{rad}$ | Continuation angle | Angle of $z-\mechanical{a}$ in the complex plane. |
| $s$ | $1$ | Scaled coordinate | Dimensionless distance from the turning point into the allowed region for the linear potential. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Angular frequency of the harmonic oscillator. |
| $\mechanical{t}$, $\mechanical{\epsilon}$ | $\unit{s}$ | Time | Time and a short time step of the evolution. |
| $U(\mechanical{t})$ | $1$ | Evolution operator | Unitary operator that maps the state at time $0$ to the state at $\mechanical{t}$. |
| $H$ | $\unit{J}$ | Hamiltonian | Hermitian generator of the time evolution. |
| $L$, $\lambda_i$ | — | Observable and eigenvalues | Observable operator and its eigenvalues; their unit is that of the observable. |
| $\alpha_i$ | $1$ | Expansion amplitudes | Amplitudes of the state in the eigenbasis of $L$. |

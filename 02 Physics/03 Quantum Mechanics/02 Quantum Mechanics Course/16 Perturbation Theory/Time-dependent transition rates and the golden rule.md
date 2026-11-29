---
title: "Time-dependent transition rates and the golden rule"
---

> [!TLDR]
> A constant perturbation gives a first-order transition probability with a $\sin^2$ profile in energy that narrows as time increases. Summed over a continuum of final states, it grows linearly in time with Fermi's golden-rule rate $\Gamma=(2\pi/\hbar)|V|^2\rho$, which also gives scattering cross sections and harmonic and second-order rates.

## First- and second-order amplitudes

The interaction-picture amplitudes come from [[Heisenberg and interaction pictures in perturbation calculations]]. For an initial eigenstate $\lvert i\rangle$, expand the interaction-picture state as $\sum_k c_k(\mechanical{t})\lvert k\rangle$, with $c_k^{(0)}=\delta_{ki}$. The first-order transition amplitude to $k\ne i$ is
$$
c_k^{(1)}=-\frac{i}{\hbar}\int_0^{\mechanical{t}}
e^{i\signal{\omega}_{ki}\mechanical{t}'}\langle k\vert V(\mechanical{t}')\vert i\rangle\,d\mechanical{t}',
\qquad
\signal{\omega}_{ki}=(\energy{E}_k^{(0)}-\energy{E}_i^{(0)})/\hbar.
$$
At second order, the earlier perturbation at $\mechanical{t}''$ takes $\lvert i\rangle$ to an intermediate state $\lvert m\rangle$, and the later perturbation at $\mechanical{t}'$ takes $\lvert m\rangle$ to $\lvert k\rangle$. Sum over $m$ and integrate over $0\leq\mechanical{t}''\leq\mechanical{t}'\leq\mechanical{t}$ with the coefficient $(-i/\hbar)^2$. In terms of Schrödinger-picture matrix elements,
$$
c_k^{(2)}
=\left(-\frac{i}{\hbar}\right)^2
\int_0^{\mechanical{t}}d\mechanical{t}'\int_0^{\mechanical{t}'}d\mechanical{t}''
\sum_m e^{i\signal{\omega}_{km}\mechanical{t}'}e^{i\signal{\omega}_{mi}\mechanical{t}''}
\energy{V}_{km}(\mechanical{t}')\energy{V}_{mi}(\mechanical{t}'').
$$

## First-order transitions and Fermi's golden rule

### Constant perturbation

For an initial state $\lvert0\rangle$ and final state $\lvert n\rangle$, $n\ne0$, the zeroth-order overlap is zero. In the Schrödinger picture the amplitude is $e^{-i\energy{E}_n^{(0)}\mechanical{t}/\hbar}$ times the interaction-picture amplitude. This phase drops out of the probability:
$$
P_{0\to n}(\mechanical{t})
\simeq\frac1{\hbar^2}
\left|\int_0^{\mechanical{t}}e^{i\signal{\omega}_{n0}\mechanical{t}'}\energy{V}_{n0}(\mechanical{t}')\,d\mechanical{t}'\right|^2.
$$
For a constant coupling, the time integral can be written with a sine:
$$
\energy{V}_{nm}\frac{e^{i\signal{\omega}_{nm}\mechanical{t}}-1}{i\signal{\omega}_{nm}}
=\frac{2\energy{V}_{nm}}{\signal{\omega}_{nm}}
e^{i\signal{\omega}_{nm}\mechanical{t}/2}
\sin(\signal{\omega}_{nm}\mechanical{t}/2).
$$
For $V(\mechanical{t})=V(\mechanical{\mathbf x})\Theta(\mechanical{t}-\mechanical{t}_0)$, set the time origin at the switch-on. The matrix element after that is constant. With $\Delta\energy{E}=\energy{E}_n^{(0)}-\energy{E}_0^{(0)}$,
$$
P_{0\to n}(\mechanical{t})
\simeq|\energy{V}_{n0}|^2
\left[\frac{2\sin(\Delta\energy{E}\mechanical{t}/2\hbar)}{\Delta\energy{E}}\right]^2.
$$
This formula has three regimes:

- For $|\Delta\energy{E}|\mechanical{t}/(2\hbar)\ll1$, the probability grows as $|\energy{V}_{n0}|^2\mechanical{t}^2/\hbar^2$.
- At a fixed nonzero energy separation, the leading-order probability oscillates in time and stays small.
- At a fixed time, the dependence on the energy separation has a squared-sinc profile with a $1/(\Delta\energy{E})^2$ envelope. The central peak has the height $|\energy{V}_{n0}|^2\mechanical{t}^2/\hbar^2$ and the half-width $2\pi\hbar/\mechanical{t}$ to the first zero.

Thus, as time increases, the peak becomes higher and narrower. Only final states with $|\Delta\energy{E}|\lesssim2\pi\hbar/\mechanical{t}$ collect appreciable probability. This is the time–energy uncertainty relation of the transition.

![[Kyle Kabasares - Quantum Mechanics II - Transition probability versus energy.png|**Fig. 4** The red curve sketches the decaying side lobes of the transition probability as the final energy moves away from the initial energy.]]

```graph
bounds: [-11.5, 18, 11.5, -2]
height: 400
width: 680
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:4*sin((x+1e-9)/2)**2/(x+1e-9)**2, -10, 10], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:4*sin((x+1e-9))**2/(x+1e-9)**2, -10, 10], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:4*sin((x+1e-9)*2)**2/(x+1e-9)**2, -10, 10], att: {strokeColor: '#d62828', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:4/x**2, 0.5, 10], att: {strokeColor: '#555555', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:4/x**2, -10, -0.5], att: {strokeColor: '#555555', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [11, -0.6, 'ΔE'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.4, 17.6, 'P'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [1.6, 15.5, 't = 4: peak 16, first zero at ΔE = π/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [2.3, 4.6, 't = 2: peak 4'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [4.8, 1.6, 't = 1: peak 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#2a9d8f'}},
  {type: text, def: [-1.6, 3.4, 'envelope 4/ΔE²'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', color: '#555555'}}
]
```

**Fig. 4a** First-order transition probability $P=4|\energy{V}|^2\sin^2(\Delta\energy{E}\,\mechanical{t}/2\hbar)/\Delta\energy{E}^2$ against the energy separation, in units $\hbar=|\energy{V}|=1$, for $\mechanical{t}=1,2,4$. The peak height grows as $\mechanical{t}^2$ and the width decreases as $1/\mechanical{t}$, so the area grows as $\mechanical{t}$. All curves stay below the envelope $4/\Delta\energy{E}^2$ (dashed).

For the fixed-time probability profile, use the dimensionless variable $x=(\energy{E}_n^{(0)}-\energy{E}_0^{(0)})\mechanical{t}/(2\hbar)$. In units with $\hbar=1$, a snapshot at $\mechanical{t}=10$ gives $\energy{E}_n^{(0)}-\energy{E}_0^{(0)}=x/5$.

![[Kyle Kabasares - Quantum Mechanics II - Squared sinc profile.png|**Fig. 5** At a fixed time, the squared sinc has a central peak and successively smaller side lobes.]]

### Sum over a continuum of final states

For a set of continuum states, replace the discrete sum by an integral:
$$
\sum_n P_{0\to n}(\mechanical{t})
\ \longrightarrow\
\int d\energy{E}\,\rho(\energy{E})P_{0\to[\energy{E}]}(\mechanical{t}).
$$
The density of states $\rho(\energy{E})$ counts states per unit energy. This form uses a probability per state at a given energy, which can be an average over all other labels. Matrix elements generally depend on more than the energy. For example, hydrogen states have labels $(n,\ell,m)$ but their unperturbed energies depend only on $n$, with binding energy proportional to $1/n^2$. A radial perturbation $V(\mechanical{r})$ keeps $\ell$ and $m$, so from $(1,0,0)$ the $n=2$ contribution comes from $(2,0,0)$.

If the matrix element can be treated as a function of the final energy, the probability for a group of states is
$$
\int_{\text{group}}d\energy{E}\,\rho(\energy{E})
|\energy{V}_{\energy{E},0}|^2
\left[\frac{2\sin((\energy{E}-\energy{E}_0^{(0)})\mechanical{t}/2\hbar)}{\energy{E}-\energy{E}_0^{(0)}}\right]^2.
$$
To evaluate the integral, find the density of states over the group.

Assume that $|\energy{V}_{\energy{E},0}|^2$ and $\rho(\energy{E})$ change slowly near $\energy{E}_0^{(0)}$. The probability kernel is concentrated within an energy range of order $\hbar/\mechanical{t}$ on each side of that energy. If the continuum extends on both sides of the peak, evaluate the smooth factors at $\energy{E}_0^{(0)}$ and extend the kernel integral to the whole line:
$$
\int_{-\infty}^{\infty}
\left[\frac{2\sin((\energy{E}-\energy{E}_0^{(0)})\mechanical{t}/2\hbar)}{\energy{E}-\energy{E}_0^{(0)}}\right]^2
d\energy{E}=\frac{2\pi\mechanical{t}}{\hbar}.
$$
With $u=(\energy{E}-\energy{E}_0^{(0)})\mechanical{t}/(2\hbar)$, the integral reduces to $(2\mechanical{t}/\hbar)\int_{\mathbb R}(\sin u/u)^2\,du$, and the dimensionless integral is $\pi$. Equivalently, the kernel divided by $\mechanical{t}$ goes, in the distributional sense, to $(2\pi/\hbar)\delta(\energy{E}-\energy{E}_0^{(0)})$: its area stays $2\pi/\hbar$ while its peak becomes narrower.

### The golden-rule rate

The resulting transition probability into the continuum is approximately $\Gamma\mechanical{t}$, with the golden-rule rate
$$
\Gamma=\frac{2\pi}{\hbar}
\left[|\energy{V}_{\energy{E},0}|^2\rho(\energy{E})\right]_{\energy{E}=\energy{E}_0^{(0)}}.
$$
The probability grows linearly, not quadratically, because the peak height grows as $\mechanical{t}^2$ while the number of final states under the peak decreases as $1/\mechanical{t}$.

**Time window.** The rate is valid only in a window of times. Let $\energy{W}$ be the energy range over which the smooth factors $|\energy{V}_{\energy{E},0}|^2\rho(\energy{E})$ change, or the energy interval that the measurement resolves (from $\energy{E}_0$ to $\energy{E}_0+\Delta\energy{E}$ in Fig. 6). Let $\delta\energy{E}$ be the spacing of the individual final levels. Then
$$
\frac{2\pi\hbar}{\energy{W}}\ll\mechanical{t}\ll\frac{2\pi\hbar}{\delta\energy{E}}.
$$
The lower limit makes the peak narrow compared with $\energy{W}$, so the smooth factors can be taken out of the integral. The upper limit keeps the peak wide compared with $\delta\energy{E}$, so the peak samples many levels and the sum is an integral. The perturbative probability $\Gamma\mechanical{t}$ must also stay small.

![[Kyle Kabasares - Quantum Mechanics II - Continuum energy window.png|**Fig. 6** The sketch compares two widths of the probability peak with an energy interval extending from $\energy{E}_0$ to $\energy{E}_0+\Delta\energy{E}$.]]

```manim
const { Axes, Line, DashedLine, Text, Create, FadeIn, FadeOut, ValueTracker, linear } = manim;

// Kernel P/t = 4 sin^2(x t / 2) / (t x^2) in units hbar = |V| = 1. Its area is always 2 pi.
// Final levels (green ticks) have spacing dE = 2; the gray bump stands for the slow factor rho |V|^2.
const kernel = (t) => (x) => {
  const y = x + 1e-9;
  return 4 * Math.sin(y * t / 2) ** 2 / (t * y * y);
};
const axes = new Axes({ xRange: [-10, 10, 2], yRange: [0, 8.5, 2], xLength: 11, yLength: 4.6, tips: false }).shift([0, -0.9, 0]);
const levels = [];
for (let x = -10; x <= 10; x += 2) {
  levels.push(new Line({ start: axes.c2p(x, 0), end: axes.c2p(x, 0.45), color: '#83c167', strokeWidth: 4 }));
}
const slow = axes.plot((x) => 1.2 * Math.exp(-((x / 7) ** 2)), { xRange: [-10, 10], color: '#888888', strokeWidth: 2 });
const t = new ValueTracker(0.3);
const peak = axes.plot(kernel(0.3), { xRange: [-10, 10], numSamples: 400, color: '#ffff00', strokeWidth: 4 });
peak.addUpdater((m) => {
  m.become(axes.plot(kernel(t.getValue()), { xRange: [-10, 10], numSamples: 400, color: '#ffff00', strokeWidth: 4 }));
});
const title = new Text({ text: 'Kernel P/t: area fixed at 2π/ħ, peak height t, width ~ 4πħ/t', fontSize: 22 }).moveTo([0, 3.45, 0]);
const legend = new Text({ text: 'green: final levels (spacing δE)     gray: slow factor ρ|V|² (scale W)', fontSize: 18, color: '#bbbbbb' }).moveTo([0, -3.6, 0]);
scene.add(axes, title, legend);
await scene.play(...levels.map((l) => new FadeIn(l, { duration: 0.8 })), new Create(slow, { duration: 0.8 }));
await scene.play(new Create(peak, { duration: 1 }));

const phases = [
  [1.2, 'too short: peak wider than W, slow factors vary under it', '#fc6255'],
  [2.4, 'golden-rule window: peak narrow, but covers many levels', '#83c167'],
  [8.0, 'too long: peak narrower than δE, single levels resolved', '#fc6255'],
];
let label = null;
for (const [tEnd, text, color] of phases) {
  const next = new Text({ text: text, fontSize: 22, color: color }).moveTo([0, 2.85, 0]);
  if (label) await scene.play(new FadeOut(label, { duration: 0.4 }));
  label = next;
  await scene.play(new FadeIn(label, { duration: 0.4 }));
  await scene.play(t.animateTo(tEnd, { duration: 3, rateFunc: linear }));
  await scene.wait(0.8);
}
peak.clearUpdaters();
await scene.wait(1.5);
```

**Fig. 6a** The kernel $P/\mechanical{t}$ for a constant perturbation as $\mechanical{t}$ increases, in units $\hbar=|\energy{V}|=1$. The area under the curve stays $2\pi/\hbar$ while the peak becomes higher and narrower. The golden rule applies when the peak is narrow compared with the scale $\energy{W}$ of the slow factors but still covers many final levels of spacing $\delta\energy{E}$.

### Forms of the rate

The total probability is $\sum_n P_{0\to n}\simeq\Gamma\mechanical{t}$. The rate can be split into partial rates $\Gamma=\sum_i\Gamma_i$, where $i$ labels subgroups of final states. A form that shows the energy conservation explicitly is
$$
\Gamma=\frac{2\pi}{\hbar}\sum_n |\langle n\vert V\vert0\rangle|^2
\delta(\energy{E}_n-\energy{E}_0).
$$
The Dirac delta has unit integral and selects energy-conserving final states.

For free final states labeled by momentum, $\energy{E}=\mechanical{p}^2/(2\mechanical{m})$ and $d\energy{E}=(\mechanical{p}/\mechanical{m})\,d\mechanical{p}$. The momentum-space measure becomes
$$
d^3\mechanical{\mathbf p}=\mechanical{p}^2\,d\mechanical{p}\,d\Omega
=\mechanical{m}\sqrt{2\mechanical{m}\energy{E}}\,d\energy{E}\,d\Omega.
$$
If the matrix element does not depend on direction, the integral over the sphere gives $4\pi$. Otherwise keep the angular integral. The rate follows when you integrate the squared matrix element and the energy delta with the corresponding continuum normalization.

## Particle in a three-dimensional box

A box makes the continuum countable. Start with a standing-wave product proportional to $\sin(k_x x)\sin(k_y y)\sin(k_z z)$, or use a periodic box for momentum states. For a cube of side $\mechanical{L}$ with periodic boundary conditions, $\signal{k}_j=2\pi n_j/\mechanical{L}$, and
$$
\energy{E}=\frac{\lVert\mechanical{\mathbf p}\rVert^2}{2\mechanical{m}}
=\frac{\hbar^2}{2\mechanical{m}}\left(\frac{2\pi}{\mechanical{L}}\right)^2(n_x^2+n_y^2+n_z^2).
$$
For hard-wall standing waves on an interval of length $\mechanical{L}$, the corresponding component wave numbers are $\pi n_j/\mechanical{L}$.

![[Kyle Kabasares - Quantum Mechanics II - Localized potential in a box.png|**Fig. 7** The box sketch shows a localized profile away from the walls.]]

With plane waves $\langle\mechanical{\mathbf r}\vert\mechanical{\mathbf p}\rangle=\mechanical{L}^{-3/2}e^{i\mechanical{\mathbf p}\cdot\mechanical{\mathbf r}/\hbar}$, the perturbation matrix element is a Fourier transform at the wave-vector transfer:
$$
\langle\mechanical{\mathbf p}'\vert V\vert\mechanical{\mathbf p}\rangle
=\frac1{\mechanical{L}^3}\int d^3\mechanical{\mathbf r}\,
e^{-i(\mechanical{\mathbf p}'-\mechanical{\mathbf p})\cdot\mechanical{\mathbf r}/\hbar}V(\mechanical{\mathbf r}).
$$
The energy delta $\delta(\energy{E}(\mechanical{\mathbf p}')-\energy{E}(\mechanical{\mathbf p}))$ makes the initial and final momentum magnitudes equal for elastic scattering.

![[Kyle Kabasares - Quantum Mechanics II - Scattering into a solid angle.png|**Fig. 8** The cone of outgoing directions defines a small solid angle for the scattered particle.]]

To find the rate into a small solid angle, keep the direction of $\mechanical{\mathbf p}'$ fixed and integrate over its magnitude $\mechanical{p}'$. In periodic box normalization the continuum replacement for the sum contributes $\mechanical{L}^3/(2\pi\hbar)^3$:
$$
\frac{d\Gamma}{d\Omega}=\frac{2\pi}{\hbar}\frac{\mechanical{L}^3}{(2\pi\hbar)^3}
\int_0^\infty d\mechanical{p}'\,(\mechanical{p}')^2
|\langle\mechanical{\mathbf p}'\vert V\vert\mechanical{\mathbf p}\rangle|^2
\delta\bigl(\energy{E}(\mechanical{\mathbf p}')-\energy{E}(\mechanical{\mathbf p})\bigr).
$$
The matrix element can depend on the outgoing direction. Integrate $d\Gamma/d\Omega$ over all solid angles for the total rate.

For the periodic cube, let $n=\sqrt{n_x^2+n_y^2+n_z^2}$. Each lattice point represents one momentum state, so a thin spherical shell contains approximately $dN=4\pi n^2\,dn$ states. From
$$
\energy{E}=\frac{1}{2\mechanical{m}}\left(\frac{2\pi\hbar}{\mechanical{L}}\right)^2n^2,
\qquad
d\energy{E}=\frac{1}{\mechanical{m}}\left(\frac{2\pi\hbar}{\mechanical{L}}\right)^2n\,dn,
$$
the density for one spin species is
$$
\rho(\energy{E})=\frac{dN}{d\energy{E}}
=4\pi n\mechanical{m}\left(\frac{\mechanical{L}}{2\pi\hbar}\right)^2
=\frac{\mechanical{L}^3\mechanical{m}^{3/2}\sqrt{\energy{E}}}{\sqrt2\,\pi^2\hbar^3}.
$$

![[Kyle Kabasares - Quantum Mechanics II - Shell of momentum states.png|**Fig. 9** Counting states between momentum radii $\mechanical{p}$ and $\mechanical{p}+d\mechanical{p}$ gives the density of states.]]

Use the angle-integrated density directly when the matrix element does not depend on direction. For a particular direction, use $d\rho/d\Omega=\rho/(4\pi)$ and the matrix element for that direction. With $\widetilde V$ the spatial Fourier transform and $\mechanical{\mathbf p}=\hbar\signal{\mathbf k}$, this gives
$$
\frac{d\Gamma}{d\Omega}
=\frac{\mechanical{m}\signal{k}}{4\pi^2\hbar^3\mechanical{L}^3}
|\widetilde V(\signal{\mathbf k}'-\signal{\mathbf k})|^2.
$$

### Born cross section

The rate depends on the box size, because the incident plane wave is spread over the box. The incident plane wave has the density $1/\mechanical{L}^3$ and the speed $\mechanical{p}/\mechanical{m}=\hbar\signal{k}/\mechanical{m}$. The incident flux is $j_{\mathrm{in}}=\hbar\signal{k}/(\mechanical{m}\mechanical{L}^3)$. Divide the rate per solid angle by this flux to get the differential cross section:
$$
\frac{d\sigma}{d\Omega}=\frac{1}{j_{\mathrm{in}}}\frac{d\Gamma}{d\Omega}
=\frac{\mechanical{m}^2}{4\pi^2\hbar^4}
|\widetilde V(\signal{\mathbf k}'-\signal{\mathbf k})|^2.
$$
This is the first Born approximation. The factor $\mechanical{L}^3$ cancels: the rate is proportional to $1/\mechanical{L}^3$ because there is one particle in the volume $\mechanical{L}^3$, and the flux has the same factor. The cross section is a property of the potential alone.

### Decay into a particle and a residual state

For decay from $\lvert i\rangle$ into a residual state $\lvert f\rangle$ and an emitted particle with momentum $\hbar\signal{\mathbf k}$, the golden-rule angular rate in box normalization is
$$
\frac{d\Gamma}{d\Omega}
=\frac{2\pi}{\hbar}\frac{\mechanical{L}^3}{(2\pi)^3}
\int_0^\infty \signal{k}^2\,d\signal{k}\,
|\langle f,\hbar\signal{\mathbf k}\vert V\vert i\rangle|^2
\delta\bigl(\energy{E}_i-\energy{E}_f-\energy{E}(\signal{\mathbf k})\bigr).
$$
The delta enforces energy conservation for the combined final state.

## Harmonic perturbation

### First-order amplitude

For $V(\mechanical{t})=Ve^{i\signal{\omega}\mechanical{t}}+V^\dagger e^{-i\signal{\omega}\mechanical{t}}$, the first-order amplitude is
$$
c_n^{(1)}=\frac1\hbar
\left[
\energy{V}_{ni}\frac{1-e^{i(\signal{\omega}_{ni}+\signal{\omega})\mechanical{t}}}{\signal{\omega}_{ni}+\signal{\omega}}
+\langle n\vert V^\dagger\vert i\rangle
\frac{1-e^{i(\signal{\omega}_{ni}-\signal{\omega})\mechanical{t}}}{\signal{\omega}_{ni}-\signal{\omega}}
\right].
$$
The transition probability is $|c_n^{(1)}|^2$. The two contributions have sinc-like peaks. In the long-time continuum limit the peaks enforce $\energy{E}_n-\energy{E}_i+\hbar\signal{\omega}=0$ and $\energy{E}_n-\energy{E}_i-\hbar\signal{\omega}=0$, respectively. The first is emission of energy $\hbar\signal{\omega}$, and the second is absorption.

### Example: sinusoidal envelope of a quadratic drive

The quadratic oscillator drive of [[Heisenberg and interaction pictures in perturbation calculations#Quadratic oscillator drive|the interaction-picture note]] connects $n=i\pm2$. Its upward and downward matrix elements generally differ. For the envelope $f(\mechanical{t}')=\sin(\signal{\omega}\mechanical{t}')$, expand the sine into the two exponentials with coefficient $1/(2i)$. Write $\energy{V}_{ni}$ for the time-independent factor of the matrix element and $\nu_\pm=\signal{\omega}_{ni}\pm\signal{\omega}$. For $n=i\pm2$ this gives
$$
c_n^{(1)}=-\frac{\energy{V}_{ni}}{2\hbar}
\left[\frac{e^{i\nu_+\mechanical{t}}-1}{i\nu_+}
-\frac{e^{i\nu_-\mechanical{t}}-1}{i\nu_-}\right].
$$
In the squared modulus, each term gives a squared sine, and the cross terms have phases $e^{\pm i\signal{\omega}\mechanical{t}}$. In terms of $s_\pm=\sin(\nu_\pm\mechanical{t}/2)/\nu_\pm$,
$$
|c_n^{(1)}|^2=\frac{|\energy{V}_{ni}|^2}{\hbar^2}
\bigl[s_+^2+s_-^2-2s_+s_-\cos(\signal{\omega}\mechanical{t})\bigr].
$$
Near resonance, $\nu_-\approx0$, the term $s_-^2$ is the largest, and it gives a squared-sinc peak as in Fig. 4a.

### Second order and the effective matrix element

If the first-order amplitude is small, include the intermediate states. For a constant perturbation, use $\signal{\omega}_{nm}+\signal{\omega}_{mi}=\signal{\omega}_{ni}$:
$$
c_n^{(2)}
=\frac{i}{\hbar}\sum_m
\frac{\energy{V}_{nm}\energy{V}_{mi}}{\energy{E}_m-\energy{E}_i}
\int_0^{\mechanical{t}}\left(e^{i\signal{\omega}_{ni}\mechanical{t}'}-e^{i\signal{\omega}_{nm}\mechanical{t}'}\right)d\mechanical{t}'.
$$
For off-resonant intermediate states, the part resonant at $\energy{E}_n=\energy{E}_i$ combines with first order into the effective matrix element
$$
\energy{V}_{ni}+\sum_m\frac{\energy{V}_{nm}\energy{V}_{mi}}{\energy{E}_i-\energy{E}_m}.
$$
The corresponding rate for a group of continuum states is $2\pi/\hbar$ times the squared modulus of this expression times the density of final states, evaluated at the resonant energy. The sign of the denominator follows from combining the second-order integral with the first-order factor $-i/\hbar$.

### Example: oscillator in a force pulse

Consider a harmonic oscillator in an electric field switched on at time zero, with
$$
H=\frac{\mechanical{p}^2}{2\mechanical{m}}+\frac{\mechanical{m}\signal{\omega}^2\mechanical{x}^2}{2}
-\mechanical{F}\mechanical{x}\Theta(\mechanical{t}).
$$
For a rectangular pulse of duration $\mechanical{T}$, multiply the force term by $\Theta(\mechanical{t})-\Theta(\mechanical{t}-\mechanical{T})$ instead. From the unperturbed ground state, the first-order amplitude to the first excited state after the pulse contains the integral of $e^{i\signal{\omega}\mechanical{t}'}$ from zero to $\mechanical{T}$ and the factor $(-i/\hbar)(-\mechanical{F})\langle1\vert\mechanical{x}\vert0\rangle$. Use
$$
e^{i\signal{\omega}\mechanical{T}}-1
=2i e^{i\signal{\omega}\mechanical{T}/2}\sin(\signal{\omega}\mechanical{T}/2).
$$

![[Kyle Kabasares - Quantum Mechanics II - Rectangular force pulse.png|**Fig. 10** A constant driving force is applied for a finite time and then switched off.]]

For an exact treatment while the field is on, complete the square:
$$
H=\frac{\mechanical{p}^2}{2\mechanical{m}}+
\frac{\mechanical{m}\signal{\omega}^2}{2}(\mechanical{x}-\mechanical{x}_0)^2
-\frac{\mechanical{F}^2}{2\mechanical{m}\signal{\omega}^2},
\qquad
\mechanical{x}_0=\frac{\mechanical{F}}{\mechanical{m}\signal{\omega}^2}.
$$
The final term is a constant energy offset. If $\psi_k$ is an eigenfunction of $H_0$, then $\widetilde\psi_k(\mechanical{x})=\psi_k(\mechanical{x}-\mechanical{x}_0)$ is an eigenfunction of the shifted oscillator. Expand the initial state as $\lvert0\rangle=\sum_k c_k\lvert\widetilde k\rangle$, with $c_k=\int\widetilde\psi_k^*(\mechanical{x})\psi_0(\mechanical{x})\,d\mechanical{x}$. For $k=0$ this is a product of two Gaussians. For $k=1$ the shifted wavefunction follows from the derivative of a Gaussian in the scaled coordinate $\xi=\sqrt{\mechanical{m}\signal{\omega}/\hbar}(\mechanical{x}-\mechanical{x}_0)$.

The squared overlaps $|\langle\widetilde0\vert0\rangle|^2$ and $|\langle\widetilde1\vert0\rangle|^2$ give probabilities in the shifted basis. For comparison with the perturbative pulse result, evolve each coefficient with its shifted energy during the pulse and project back onto the unperturbed basis when the force switches off. Compare probabilities in the same basis.

For the rectangular force pulse, evolve the initial state in the shifted basis until the pulse ends:
$$
\lvert\psi(\mechanical{T})\rangle
=\sum_k c_k e^{-i\energy{\widetilde E}_k\mechanical{T}/\hbar}\lvert\widetilde k\rangle.
$$
The shifted ground state and first excited state get a relative phase $e^{-i\signal{\omega}\mechanical{T}}$. To first order in the force, $c_0\simeq1$ and $\lvert\widetilde0\rangle\simeq\lvert0\rangle-c_1\lvert1\rangle$, while $\lvert\widetilde1\rangle\simeq\lvert1\rangle$ for the term that already has the factor $c_1$. Thus the amplitude to be in the original first excited state at switch-off is proportional to $e^{-i\signal{\omega}\mechanical{T}}-1$. Its squared modulus gives $4\sin^2(\signal{\omega}\mechanical{T}/2)$, the same factor as in the perturbative result. The relative minus sign comes from the inverse shift. It is necessary, because the amplitude must be zero for a pulse of zero duration. The exact result for all orders is in [[Heisenberg and interaction pictures in perturbation calculations#Force pulse and return amplitude|the force-pulse section]].

## Ionization and slow switch-on

### Baym problem 12-2

Find the ionization rate as a function of the frequency of a sinusoidal electric field. Treat the relative motion in the central potential as that of a particle with the reduced mass. If the proton can move, the field acts on both charges. The signed perturbation $-\mathcal E\mechanical{x}_e+\mathcal E\mechanical{x}_p=-\mathcal E(\mechanical{x}_e-\mechanical{x}_p)$ shows that it depends only on the relative coordinate. Here $\mathcal E$ includes the charge. The outgoing state has a plane-wave form.

![[Kyle Kabasares - Quantum Mechanics II - Ionization in a central potential.png|**Fig. 11** The sketch pairs an attractive central potential with the plane-wave form used for the continuum.]]

The continuum rate can contain a direct amplitude and a second-order amplitude through intermediate states. In practice, sum or integrate over the states available at the final energy.

### Slow switch-on

For slow switch-on from the distant past, a positive parameter $\eta$ in $V(\mechanical{t})e^{\eta\mechanical{t}}$ suppresses the perturbation at early times. Another switching function, $\tfrac12[1+\tanh(\eta\mechanical{t})]$, goes to zero in the distant past and to one in the distant future. Compare these with an abrupt step.

![[Kyle Kabasares - Quantum Mechanics II - Abrupt switching reference.png|**Fig. 12** The step is the abrupt limit against which the smooth switch-on is compared.]]

The exponential switch $e^{\eta\mechanical{t}}$ is zero in the distant past for $\eta>0$ and grows without limit in the distant future. Use it up to a finite observation time, then take $\eta\to0^+$. For a constant spatial perturbation, the first-order amplitude is
$$
\begin{aligned}
c_n^{(1)}
&=-\frac{i}{\hbar}\energy{V}_{ni}\int_{-\infty}^{\mechanical{t}}
e^{(\eta+i\signal{\omega}_{ni})\mechanical{t}'}\,d\mechanical{t}'\\
&=\frac{\energy{V}_{ni}e^{(\eta+i\signal{\omega}_{ni})\mechanical{t}}}
{\energy{E}_i-\energy{E}_n+i\hbar\eta}.
\end{aligned}
$$
The lower limit gives zero. The units of angular frequency, energy, and $\hbar$ are $\unit{s^{-1}}$, $\unit{J}$, and $\unit{J\,s}$, respectively.

For a general time-dependent perturbation with Fourier representation $V(\mechanical{t})=(2\pi)^{-1}\int d\signal{\omega}\,V(\signal{\omega})e^{-i\signal{\omega}\mechanical{t}}$, the same integration gives
$$
c_n^{(1)}=\frac1{2\pi}\int d\signal{\omega}\,
\frac{\energy{V}_{ni}(\signal{\omega})e^{[\eta+i(\signal{\omega}_{ni}-\signal{\omega})]\mechanical{t}}}
{\energy{E}_i-\energy{E}_n+\hbar\signal{\omega}+i\hbar\eta}.
$$
For the constant perturbation, the transition rate to a final state is
$$
\frac{d|c_n^{(1)}|^2}{d\mechanical{t}}
=\frac{2\eta|\energy{V}_{ni}|^2 e^{2\eta\mechanical{t}}}
{(\energy{E}_i-\energy{E}_n)^2+\eta^2\hbar^2}.
$$
As $\eta\to0^+$ at fixed time, this Lorentzian kernel goes to zero away from $\energy{E}_n=\energy{E}_i$ and grows at equality. Its integral over energy is $2\pi/\hbar$, so it goes to $(2\pi/\hbar)\delta(\energy{E}_n-\energy{E}_i)$. This gives the golden rule again, and the method is useful for the Baym problems.

At second order the system goes from $i$ to $m$ at the earlier time and from $m$ to $n$ at the later time:
$$
c_n^{(2)}=\left(-\frac{i}{\hbar}\right)^2\sum_m\energy{V}_{nm}\energy{V}_{mi}
\int_{-\infty}^{\mechanical{t}} e^{(\eta+i\signal{\omega}_{nm})\mechanical{t}'}\,d\mechanical{t}'
\int_{-\infty}^{\mechanical{t}'}e^{(\eta+i\signal{\omega}_{mi})\mechanical{t}''}\,d\mechanical{t}''.
$$
The inner integral gives $e^{(\eta+i\signal{\omega}_{mi})\mechanical{t}'}/(\eta+i\signal{\omega}_{mi})$. The result is completed in [[Light–matter coupling, absorption, and induced emission#Second-order rate with slow switch-on|the second-order rate with slow switch-on]].

![[Kyle Kabasares - Quantum Mechanics II - Intermediate state transition.png|**Fig. 13** Two successive matrix elements connect the initial state $i$ to $n$ through the intermediate state $m$.]]

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{E}_i^{(0)}$ | $\unit{J}$ | Unperturbed energy | Energy eigenvalue of state $i$ before adding the perturbation. |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Oscillator or drive angular frequency. |
| $\signal{\omega}_{ki}$, $\nu_\pm$ | $\unit{rad\,s^{-1}}$ | Transition and detuning frequencies | Frequency of an energy difference, and its sum or difference with the drive frequency. |
| $\mechanical{t}$, $\mechanical{t}_0$ | $\unit{s}$ | Time | Observation time and switching time. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Particle mass. |
| $\mechanical{x}$ | $\unit{m}$ | Position | Displacement along the oscillator axis. |
| $\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum along the oscillator axis, or magnitude of a free-particle momentum. |
| $\energy{E}$, $\energy{E}_0$ | $\unit{J}$ | Energy eigenvalue | Energy of an eigenstate, and the initial energy. |
| $\mechanical{F}$ | $\unit{N}$ | Applied force | Constant force on the oscillator; the driving term in $H$ is $-\mechanical{F}\mechanical{x}$. |
| $\mechanical{x}_0$ | $\unit{m}$ | Shifted equilibrium position | Minimum of the oscillator potential after adding the linear term. |
| $\mechanical{r}$ | $\unit{m}$ | Radius | Distance from the origin in a radial perturbation. |
| $\rho(\energy{E})$ | $\unit{J^{-1}}$ | Density of states | Number of states per unit energy in the set of final states. |
| $\Gamma$ | $\unit{s^{-1}}$ | Transition rate | Leading probability per unit time for transition into the continuum. |
| $P_{0\to n}$ | $1$ | Transition probability | Probability to find the system in state $n$ after a start in state $0$. |
| $\Delta\energy{E}$ | $\unit{J}$ | Energy separation | Difference $\energy{E}_n^{(0)}-\energy{E}_0^{(0)}$ between final and initial unperturbed energies, or the width of a resolved energy interval. |
| $\energy{W}$, $\delta\energy{E}$ | $\unit{J}$ | Energy scales | Width over which the continuum factors change and spacing of individual final levels. |
| $\Omega$ | $\unit{sr}$ | Solid angle | Angular measure for the direction of a final momentum. |
| $\mechanical{L}$ | $\unit{m}$ | Box side length | Periodic normalization length in each coordinate. |
| $\signal{\mathbf k}$, $\signal{k}_j$ | $\unit{m^{-1}}$ | Wave vector and components | Spatial frequencies of the momentum eigenfunction. |
| $\mechanical{\mathbf p}$, $\mechanical{\mathbf p}'$ | $\unit{kg\,m\,s^{-1}}$ | Momentum vectors | Momentum before and after scattering. |
| $d\Gamma/d\Omega$ | $\unit{s^{-1}\,sr^{-1}}$ | Differential transition rate | Transition rate per unit outgoing solid angle. |
| $j_{\mathrm{in}}$ | $\unit{m^{-2}\,s^{-1}}$ | Incident particle flux | Number of incident particles that pass through unit area per unit time. |
| $d\sigma/d\Omega$ | $\unit{m^2\,sr^{-1}}$ | Differential cross section | Scattering rate per unit solid angle divided by the incident flux. |
| $\widetilde V$ | $\unit{J\,m^3}$ | Fourier transform of the potential | Spatial Fourier transform of $V(\mechanical{\mathbf r})$ at the wave-vector transfer. |
| $\mechanical{T}$ | $\unit{s}$ | Pulse duration | Time between switching the force on and off. |
| $\energy{\widetilde E}_k$ | $\unit{J}$ | Shifted oscillator energy | Energy eigenvalue while the constant force acts. |
| $\mathcal E$ | $\unit{N}$ | Electric driving coefficient | Charge-weighted field strength with the sign convention used in the ionization example. |
| $\eta$ | $\unit{s^{-1}}$ | Switching rate | Parameter that sets the speed of the smooth switch-on. |
| $V$, $\energy{V}_{n0}$ | $\unit{J}$ | Perturbation and matrix element | Perturbing potential and its matrix element between unperturbed states. |

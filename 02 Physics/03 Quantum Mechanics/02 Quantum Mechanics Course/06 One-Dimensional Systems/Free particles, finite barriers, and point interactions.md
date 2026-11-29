---
title: "Free particles, finite barriers, and point interactions"
---

> [!TLDR]
> Match wavefunctions at boundaries, compare probability currents, and account for derivative jumps at delta potentials. Free wave packets spread, barriers transmit a fraction $T$ by tunneling, and wells hold discrete bound states.

## Worked lecture material

##### One-dimensional potentials

Topics include the free particle ($V=0$), infinite and finite barriers, the Dirac delta, the particle in a box, and the harmonic oscillator. Bound states in these potentials have quantized energies.

Most problems in this note follow the same recipe:

1. Sketch $\energy{V(x)}$ and identify the regions.
2. Write the time-independent Schrödinger equation in each region.
3. Find the general solution in each region.
4. Apply the boundary conditions (and the initial conditions for a time-dependent problem).
5. Normalize, and find $R$, $T$, the allowed energies, or other quantities as needed.

##### Characteristics of acceptable wavefunctions

1. Single valued, meaning one output for each input.
2. Finite over finite ranges in the examples considered.
3. Continuous.
4. Continuous in the first derivative where the potential is finite and regular. Singular potentials and infinite walls can require different matching conditions.

![[Kyle Kabasares - Quantum Mechanics - Wavefunction Admissibility Sketches.png|**Fig. 10** A multivalued curve, a divergence, and a delta-like spike at a specified position.]]

##### Curvature in the time-independent Schrödinger equation

The spatial equation is second order. The second derivative governs the concavity of a graph, just as the second derivative of position with respect to time gives acceleration. For a real wavefunction,

$$
\psi''(\mechanical{x})=\frac{2\mechanical{m}}{\hbar^2}(\energy{V}-\energy{E})\psi(\mechanical{x}).
$$

The sign of $\energy{V}-\energy{E}$ determines whether $\psi''$ has the same sign as $\psi$ or the opposite sign. The magnitude of $\psi''$ is proportional to $\lvert\energy{V}-\energy{E}\rvert$ and $\lvert\psi\rvert$.

| Sign of $\psi$ | Forbidden region, $E<V$ | Allowed region, $E>V$ |
| --- | --- | --- |
| Positive | Concave up | Concave down |
| Negative | Concave down | Concave up |

In an allowed region, $\psi$ curves back toward the axis and oscillates. In a forbidden region, $\psi$ curves away from the axis and grows or decays exponentially. For example, $\frac{d^2}{dx^2}\sin x=-\sin x$, but $\frac{d^2}{dx^2}e^{-x}=e^{-x}$.

The sketch compares three solutions near a classical turning point, where $\energy{V}=\energy{E}$. A and B diverge on the right. C decays in the forbidden region and is the only candidate of the three for a normalizable state.

![[Kyle Kabasares - Quantum Mechanics - Wavefunction at Classical Turning Point.png|**Fig. 11** Potential, energy, and trial solutions through the classical turning point.]]

A potential can support both bound states and scattering states. Below $\energy{E'}$ the bound-state energies are discrete. Above $\energy{E'}$ the scattering energies are unquantized.

![[Kyle Kabasares - Quantum Mechanics - Bound Levels and Scattering Threshold.png|**Fig. 12** Bound levels below the scattering threshold for a potential with different asymptotic values.]]

##### Free particle

For a free particle there is no potential, $\energy{V(x)}=0$. The time-independent Schrödinger equation is

$$
\frac{d^2\psi}{d\mechanical{x}^2}=-\frac{2\mechanical{m}\energy{E}}{\hbar^2}\psi=-\signal{k}^2\psi,
\qquad
\signal{k}=\frac{\sqrt{2\mechanical{m}\energy{E}}}{\hbar}.
$$

Its solution is $\psi(\mechanical{x})=Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}}$ with $\signal{k}>0$, and $\energy{E}$ is continuous. The time-dependent wavefunction is

$$
\Psi(\mechanical{x},t)=\left(Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}}\right)e^{-i\energy{E}t/\hbar}.
$$

Using $\energy{E}=h\signal{f}$ and $\signal{\omega}=2\pi\signal{f}=\energy{E}/\hbar$ gives

$$
\Psi(\mechanical{x},t)
=Ae^{i\signal{k}(\mechanical{x}-(\signal{\omega}/\signal{k})t)}
+Be^{-i\signal{k}(\mechanical{x}+(\signal{\omega}/\signal{k})t)}.
$$

The first term moves to the right and the second to the left. The phase speed is

$$
\mechanical{v_{\mathrm{phase}}}
=\frac{\signal{\omega}}{\signal{k}}
=\frac{2\pi\signal{f}}{2\pi/\signal{\lambda}}
=\signal{\lambda}\signal{f}.
$$

For the free particle, $\energy{E}=\hbar^2\signal{k}^2/(2\mechanical{m})$, so the phase speed is

$$
\mechanical{v_{\mathrm{phase}}}
=\frac{\signal{\omega}}{\signal{k}}
=\frac{\energy{E}}{\hbar\signal{k}}
=\frac{\hbar\signal{k}}{2\mechanical{m}}.
$$

##### De Broglie wavelength

$$
\mechanical{p}
=\frac{h}{\signal{\lambda}}
=\hbar\signal{k}.
$$

From $\mechanical{p}=\mechanical{m}\mechanical{v}$, the particle speed is $\mechanical{v}=\hbar\signal{k}/\mechanical{m}$, twice the phase speed.

For the right-moving plane wave $\Psi=Ae^{i\signal{k}(\mechanical{x}-(\signal{\omega}/\signal{k})t)}$, the conjugate phases cancel in the probability density. The normalization integral diverges.

$$
\int_{-\infty}^{+\infty}\lvert\Psi\rvert^2\,d\mechanical{x}
=\lvert A\rvert^2\int_{-\infty}^{+\infty}1\,d\mechanical{x}.
$$

A single plane wave is therefore not a physical state. A physical state is a superposition of plane waves, a wave packet.

##### Wave packets and momentum space

Fourier transforms take us between position space and momentum space, also called $\signal{k}$ space.

![[Kyle Kabasares - Quantum Mechanics - Fourier Transform of a Square Pulse.png|**Fig. 13** A spatial wavefunction of height $A$ on $-a<x<a$ and a sketch of its oscillating Fourier transform in wave-number space.]]

When the position-space description is inconvenient, transform to momentum space. The discrete expansion $\Psi=\sum_n c_n\Psi_n$ has a continuous counterpart with coefficients $\phi(\signal{k})\,d\signal{k}$. Start with $\Psi(\mechanical{x},0)$, find $\phi(\signal{k})$, then reconstruct $\Psi(\mechanical{x},t)$.

$$
\Psi(\mechanical{x},0)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty}
\phi(\signal{k})e^{i\signal{k}\mechanical{x}}\,d\signal{k}.
\tag{1}
$$

$$
\phi(\signal{k})=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty}
\Psi(\mechanical{x},0)e^{-i\signal{k}\mechanical{x}}\,d\mechanical{x}.
\tag{2}
$$

$$
\Psi(\mechanical{x},t)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty}
\phi(\signal{k})e^{i(\signal{k}\mechanical{x}-\hbar\signal{k}^2t/(2\mechanical{m}))}\,d\signal{k}.
\tag{3}
$$

The phase in (3) uses $\energy{E}/\hbar$, with $\energy{E}=\hbar^2\signal{k}^2/(2\mechanical{m})$ from $\signal{k}=\sqrt{2\mechanical{m}\energy{E}}/\hbar$.

Each plane-wave component in (3) moves with its own phase speed $\hbar\signal{k}/(2\mechanical{m})$. The components therefore get out of step as time passes, and the packet spreads. Fig. 13a shows this for a Gaussian packet.

```manim
const { Axes, Text, Create, FadeIn, FadeOut, ValueTracker, linear } = manim;

const s0 = 1, k0 = 2;
const width = (t) => s0 * Math.sqrt(1 + (t / (s0 * s0)) ** 2);
const rho = (x, t) => {
    const s = width(t);
    return Math.exp(-((x - k0 * t) ** 2) / (s * s)) / (Math.sqrt(Math.PI) * s);
};

const axes = new Axes({ xRange: [-4, 14, 2], yRange: [0, 0.65, 0.1], xLength: 12, yLength: 4.5, tips: false });
axes.shift([0, -0.5, 0]);
const tr = new ValueTracker(0);
const ghost = axes.plot((x) => rho(x, 0), { color: "#6b7280", strokeWidth: 2 });
const packet = axes.plot((x) => rho(x, 0), { color: "#38bdf8", strokeWidth: 4 });
packet.addUpdater((m) => m.become(axes.plot((x) => rho(x, tr.getValue()), { color: "#38bdf8", strokeWidth: 4 })));

const title = new Text({ text: "|Ψ(x,t)|² of a free Gaussian packet", fontSize: 28, color: "#ffffff" }).moveTo([0, 3.2, 0]);
const clock0 = new Text({ text: "t = 0", fontSize: 28, color: "#38bdf8" }).moveTo([4.2, 2.2, 0]);
const clock1 = new Text({ text: "t = 4 mσ₀²/ℏ", fontSize: 28, color: "#38bdf8" }).moveTo([4.2, 2.2, 0]);

scene.add(axes);
await scene.play(new FadeIn(title), new Create(packet), new FadeIn(clock0));
scene.add(ghost);
await scene.play(tr.animateTo(4, { duration: 9, rateFunc: linear }));
packet.clearUpdaters();
await scene.play(new FadeOut(clock0), new FadeIn(clock1));
const note = new Text({ text: "width σ(t) = σ₀ √(1 + (ℏt / mσ₀²)²)", fontSize: 26, color: "#facc15" }).moveTo([0, 2.2, 0]).shift([-2.6, 0, 0]);
await scene.play(new FadeIn(note));
await scene.wait(1.5);
```

**Fig. 13a** Probability density $\lvert\Psi(\mechanical{x},t)\rvert^2$ of a free Gaussian packet with initial width $\sigma_0$ and mean wave number $\signal{k}_0=2/\sigma_0$, in units with $\hbar=\mechanical{m}=1$. The gray curve is the density at $t=0$. The center moves at the group velocity $\hbar\signal{k}_0/\mechanical{m}$. The packet spreads because its plane-wave components have different phase speeds, and the area under the curve stays one.

To convert between complex exponentials and trigonometric functions, use

$$
e^{\pm i\theta}=\cos\theta\pm i\sin\theta,
\qquad
\cos\theta=\frac{e^{-i\theta}+e^{i\theta}}{2},
\qquad
\sin\theta=\frac{e^{i\theta}-e^{-i\theta}}{2i}.
$$

$\Psi(\mechanical{x},t)$ gives the position distribution through $\lvert\Psi(\mechanical{x},t)\rvert^2$. In wave-number space, $\lvert\phi(\signal{k})\rvert^2$ gives the corresponding distribution in $\signal{k}=\mechanical{p}/\hbar$. The solution proceeds as $\Psi(\mechanical{x},0)\to\phi(\signal{k})\to\Psi(\mechanical{x},t)$.

**Example.** For an initial state made of two Gaussians centered at $\pm x_0$, $\Psi(\mechanical{x},0)=N\bigl[e^{-\gamma(\mechanical{x}-x_0)^2/2}+e^{-\gamma(\mechanical{x}+x_0)^2/2}\bigr]$, Eq. (2) gives a Gaussian momentum distribution modulated by a cosine:

$$
\phi(\signal{k})=\frac{2N}{\sqrt{\gamma}}\cos(\signal{k}x_0)e^{-\signal{k}^2/(2\gamma)} .
$$

Here $\gamma$ is the width parameter of the Gaussian packet and $N$ is the normalization constant. Insert $\phi(\signal{k})$ into Eq. (3) and complete the square in the exponent to evaluate the Gaussian integral.

A useful identity for proofs with the time-dependent Schrödinger equation,

$$
-\frac{\hbar^2}{2\mechanical{m}}\frac{\partial^2\Psi}{\partial \mechanical{x}^2}
+\energy{V}\Psi=i\hbar\frac{\partial\Psi}{\partial t},
$$

is the product rule

$$
\frac{\partial}{\partial \mechanical{x}}\left(
\Psi_1^*\frac{\partial\Psi_2}{\partial \mechanical{x}}
-\frac{\partial\Psi_1^*}{\partial \mechanical{x}}\Psi_2\right)
=\Psi_1^*\frac{\partial^2\Psi_2}{\partial \mechanical{x}^2}
-\frac{\partial^2\Psi_1^*}{\partial \mechanical{x}^2}\Psi_2 .
$$

With it, the time derivative of $\int\Psi_1^*\Psi_2\,d\mechanical{x}$ becomes a boundary term, which is zero for normalizable states. Thus the inner product of two solutions does not change with time.

##### Standing waves and momentum

For $\energy{V}=0$ the spatial wavefunction can be expressed in either basis.

$$
\psi=Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}}
=C\cos(\signal{k}\mechanical{x})+D\sin(\signal{k}\mechanical{x}),
\qquad
\signal{k}=\frac{\sqrt{2\mechanical{m}\energy{E}}}{\hbar}.
$$

The plane waves are momentum eigenfunctions.

$$
\mechanical{\hat p}_x(Ae^{i\signal{k}\mechanical{x}})=\hbar\signal{k}(Ae^{i\signal{k}\mechanical{x}}),
\qquad
\mechanical{\hat p}_x(Be^{-i\signal{k}\mechanical{x}})=-\hbar\signal{k}(Be^{-i\signal{k}\mechanical{x}}).
$$

$$
\mechanical{\hat p}_x\!\left[C\cos(\signal{k}\mechanical{x})+D\sin(\signal{k}\mechanical{x})\right]
=\frac{\hbar\signal{k}}{i}
\left[-C\sin(\signal{k}\mechanical{x})+D\cos(\signal{k}\mechanical{x})\right].
$$

A general standing wave has both momentum components. Using Euler's identity, the cosine term gives

$$
\mechanical{\hat p}_x C\cos(\signal{k}\mechanical{x})
=-\frac{\hbar\signal{k}}{i}C\sin(\signal{k}\mechanical{x})
=-\frac{\hbar\signal{k}}{i}C
\frac{e^{i\signal{k}\mechanical{x}}-e^{-i\signal{k}\mechanical{x}}}{2i}.
$$

##### Reflection and transmission

An incident beam has amplitude $Ae^{i\signal{k}\mechanical{x}}$ and the rebounding particles have amplitude $Be^{-i\signal{k}\mechanical{x}}$.

![[Kyle Kabasares - Quantum Mechanics - Potential Step and Barrier.png|**Fig. 14** An incident and a reflected wave beside a potential step of height $\energy{V_0}$ and a finite barrier between $x_0$ and $x_1$.]]

##### Flux density

$$
J_x=\frac{1}{2\mechanical{m}}\left(\psi^*\mechanical{\hat p}_x\psi+\psi\mechanical{\hat p}_x^*\psi^*\right),
\qquad
\mechanical{\hat p}_x=\frac{\hbar}{i}\frac{d}{d\mechanical{x}},
\qquad
\mechanical{\hat p}_x^*=-\frac{\hbar}{i}\frac{d}{d\mechanical{x}}.
$$

For a free particle moving to the right, $\psi=Ae^{i\signal{k}\mechanical{x}}$. Substitution gives

$$
\begin{aligned}
J_x
&=\frac{1}{2\mechanical{m}}\left[
A^*e^{-i\signal{k}\mechanical{x}}\frac{\hbar}{i}\frac{d}{d\mechanical{x}}(Ae^{i\signal{k}\mechanical{x}})
+Ae^{i\signal{k}\mechanical{x}}\frac{-\hbar}{i}\frac{d}{d\mechanical{x}}(A^*e^{-i\signal{k}\mechanical{x}})
\right]\\
&=\frac{1}{2\mechanical{m}}\left(\hbar\signal{k}\lvert A\rvert^2+\hbar\signal{k}\lvert A\rvert^2\right)
=\frac{\hbar\signal{k}}{\mechanical{m}}\lvert A\rvert^2.
\end{aligned}
$$

The flux is the velocity times the probability density. The rightward velocity is $\mechanical{v}=\mechanical{p}/\mechanical{m}=\hbar\signal{k}/\mechanical{m}$. For a free particle moving to the left, the flux magnitude is $\hbar\signal{k}\lvert B\rvert^2/\mechanical{m}$ and the signed $J_x$ is negative.

The reflection and transmission coefficients are ratios of flux magnitudes.

$$
R=\frac{J_R}{J_i},
\qquad
T=\frac{J_T}{J_i}.
$$

##### Potential step

![[Kyle Kabasares - Quantum Mechanics - Two Regions of a Potential Step.png|**Fig. 15** A potential step at $x=0$ separates the free region from a region of constant potential.]]

The Hamiltonian in the two regions is

$$
\hat H=
\begin{cases}
-\dfrac{\hbar^2}{2\mechanical{m}}\dfrac{d^2}{d\mechanical{x}^2}, & \mechanical{x}<0,\\[4pt]
-\dfrac{\hbar^2}{2\mechanical{m}}\dfrac{d^2}{d\mechanical{x}^2}+\energy{V}, & \mechanical{x}>0.
\end{cases}
$$

The two regions of the potential step have solutions

$$
\begin{aligned}
\psi_{\mathrm I}&=Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}},
&\hbar\signal{k}&=\sqrt{2\mechanical{m}\energy{E}},\\
\psi_{\mathrm{II}}&=A'e^{i\signal{k'}\mechanical{x}}+B'e^{-i\signal{k'}\mechanical{x}},
&\hbar\signal{k'}&=\sqrt{2\mechanical{m}(\energy{E}-\energy{V})}.
\end{aligned}
$$

For $\energy{E}<\energy{V}$, region II is classically forbidden. With $\signal{k'}=i\signal{\kappa}$,

$$
\psi_{\mathrm{II}}=A'e^{-\signal{\kappa}\mechanical{x}}+B'e^{+\signal{\kappa}\mechanical{x}},
\qquad
\hbar\signal{\kappa}=\sqrt{2\mechanical{m}(\energy{V}-\energy{E})}.
$$

For a step extending to $+\infty$, $B'=0$ so the wavefunction remains bounded. The solution oscillates in region I and has real exponentials in region II. The amplitude of the decaying exponential falls to $1/e$ of its starting value after the penetration depth $1/\signal{\kappa}$.

An electron with kinetic energy $\quantity{1}{eV}$ meets a $\quantity{2}{eV}$ potential step. Then $\energy{V}-\energy{E}=\quantity{1}{eV}$ and $1/\signal{\kappa}=\hbar/\sqrt{2\mechanical{m}_{\mathrm e}(\quantity{1}{eV})}\simeq\quantity{0.20}{nm}$. Its amplitude falls to $1/e$ after about $\quantity{0.20}{nm}$, about two atomic diameters.

##### Finite barrier

![[Kyle Kabasares - Quantum Mechanics - Three Regions of a Finite Barrier.png|**Fig. 16** Regions I, II, and III of a rectangular barrier with interfaces at $x=0$ and $x=L$.]]

Consider a barrier of height $\energy{V}$ and width $\mechanical{L}$, with $\energy{E}<\energy{V}$ and incidence from the left. Follow the recipe.

**Steps 1 and 2: regions and Hamiltonians.** Regions I and III have $\energy{V}=0$. Region II has $-\hbar^2\psi''/(2\mechanical{m})+\energy{V}\psi=\energy{E}\psi$.

$$
\begin{aligned}
\hat H_{\mathrm I}&=-\frac{\hbar^2}{2\mechanical{m}}\frac{d^2}{d\mechanical{x}^2},\\
\hat H_{\mathrm{II}}&=-\frac{\hbar^2}{2\mechanical{m}}\frac{d^2}{d\mechanical{x}^2}+\energy{V},\\
\hat H_{\mathrm{III}}&=-\frac{\hbar^2}{2\mechanical{m}}\frac{d^2}{d\mechanical{x}^2}.
\end{aligned}
$$

**Step 3: general solutions.**

$$
\begin{aligned}
\psi_{\mathrm I}&=Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}},\\
\psi_{\mathrm{II}}&=Ce^{i\signal{k'}\mechanical{x}}+De^{-i\signal{k'}\mechanical{x}}
=Ce^{-\signal{\kappa}\mechanical{x}}+De^{\signal{\kappa}\mechanical{x}},\\
\psi_{\mathrm{III}}&=Fe^{i\signal{k}\mechanical{x}}+Ge^{-i\signal{k}\mechanical{x}},
\end{aligned}
$$

$$
\signal{k}=\frac{\sqrt{2\mechanical{m}\energy{E}}}{\hbar},
\qquad
\signal{k'}=\frac{\sqrt{2\mechanical{m}(\energy{E}-\energy{V})}}{\hbar}=i\signal{\kappa},
\qquad
\signal{\kappa}=\frac{\sqrt{2\mechanical{m}(\energy{V}-\energy{E})}}{\hbar}.
$$

$A$ represents the incoming wave, $B$ the reflected wave, and $F$ the transmitted wave. Nothing comes in from the right, so $G=0$. Inside the barrier, the $C$ term decays into the barrier from the left, and the $D$ term decays from the right boundary toward the left. Both terms are necessary because the barrier is finite.

![[Kyle Kabasares - Quantum Mechanics - Exponentials in the Barrier.png|**Fig. 17** Exponential components inside the barrier, drawn decaying away from opposite interfaces.]]

![[Kyle Kabasares - Quantum Mechanics - Rectangular Barrier Review.png|**Fig. 18** Sketch used to identify the three regions of the finite barrier.]]

**Step 4: boundary conditions.** Match the wavefunction and its slope at each interface.

$$
\begin{aligned}
\psi_{\mathrm I}(0)&=\psi_{\mathrm{II}}(0),
&\psi_{\mathrm{II}}(\mechanical{L})&=\psi_{\mathrm{III}}(\mechanical{L}),\\
\psi_{\mathrm I}'(0)&=\psi_{\mathrm{II}}'(0),
&\psi_{\mathrm{II}}'(\mechanical{L})&=\psi_{\mathrm{III}}'(\mechanical{L}).
\end{aligned}
$$

These are four equations for the five amplitudes $A,B,C,D,F$. They fix the ratios $B/A$, $C/A$, $D/A$, and $F/A$. The overall scale $A$ stays free, because a scattering state is not normalizable.

**Step 5: reflection and transmission.** The reflected fraction follows from the fluxes of the two components of $\psi_{\mathrm I}$. Regions I and III have the same $\signal{k}$, so the velocity factors cancel.

$$
R=\frac{J_R}{J_i}
=\frac{J_B}{J_A}
=\frac{(\hbar\signal{k}/\mechanical{m})\lvert B\rvert^2}{(\hbar\signal{k}/\mechanical{m})\lvert A\rvert^2}
=\frac{\lvert B\rvert^2}{\lvert A\rvert^2},
\qquad
T=\frac{J_T}{J_i}=\frac{J_F}{J_A}
=\frac{\lvert F\rvert^2}{\lvert A\rvert^2},
\qquad
R+T=1.
$$

The inverse transmission coefficient follows by algebra and hyperbolic identities.

$$
T^{-1}=1+\frac{(e^{\signal{\kappa}\mechanical{L}}-e^{-\signal{\kappa}\mechanical{L}})^2}
{16(\energy{E}/\energy{V})(1-\energy{E}/\energy{V})}
=1+\frac{\sinh^2(\signal{\kappa}\mechanical{L})}{4(\energy{E}/\energy{V})(1-\energy{E}/\energy{V})}.
$$

Classically, $T=0$ for every $\energy{E}<\energy{V}$. Quantum mechanically, $T>0$: the particle **tunnels** through the barrier. Write $z=\sqrt{2\mechanical{m}\energy{V}}\,\mechanical{L}/\hbar$, so that $\signal{\kappa}\mechanical{L}=z\sqrt{1-\energy{E}/\energy{V}}$. For a thick barrier, $\signal{\kappa}\mechanical{L}\gg1$ and $T\approx16(\energy{E}/\energy{V})(1-\energy{E}/\energy{V})e^{-2\signal{\kappa}\mechanical{L}}$. The transmission is exponentially sensitive to the width and height of the barrier.

```graph
bounds: [-0.13, 0.55, 1.08, -4.75]
height: 420
width: 680
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, -4.5], [1.04, -4.5]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[0, -4.5], [0, 0.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[0, 0], [1, 0]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#bbbbbb', strokeWidth: 1}},
  {type: line, def: [[0, -0.5119], [1, -0.5119]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#bbbbbb', strokeWidth: 1}},
  {type: functiongraph, def: [f:0-log(1+sinh(3*sqrt(1-x))**2/(4*x*(1-x)))/2.302585, 0.0005, 0.9995], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [-0.015, 0, '1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.015, -1, '10⁻¹'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.015, -2, '10⁻²'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.015, -3, '10⁻³'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.015, -4, '10⁻⁴'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-0.008, -1], [0, -1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#555555', strokeWidth: 1}},
  {type: line, def: [[-0.008, -2], [0, -2]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#555555', strokeWidth: 1}},
  {type: line, def: [[-0.008, -3], [0, -3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#555555', strokeWidth: 1}},
  {type: line, def: [[-0.008, -4], [0, -4]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#555555', strokeWidth: 1}},
  {type: text, def: [0, -4.65, '0'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.25, -4.65, '0.25'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.5, -4.65, '0.5'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.75, -4.65, '0.75'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1, -4.65, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1.04, -4.3, 'E / V'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.02, 0.35, 'T'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.55, -1.55, 'z = √(2mV) L / ℏ = 3'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [0.3, -0.33, 'limit 1/(1 + z²/4) ≈ 0.31 at E = V'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#777777'}}
]
```

**Fig. 18a** Transmission coefficient $T$ of a rectangular barrier on a logarithmic scale, from the $T^{-1}$ formula with $z=\sqrt{2\mechanical{m}\energy{V}}\,\mechanical{L}/\hbar=3$ and $0<\energy{E}/\energy{V}<1$. The particle tunnels for every energy below the barrier top. $T$ rises by about three orders of magnitude from low energies to $\energy{E}=\energy{V}$, where it approaches $1/(1+z^2/4)\simeq0.31$.

##### Delta well

![[Kyle Kabasares - Quantum Mechanics - Attractive Delta Well.png|**Fig. 19** Sketch of an attractive delta-function well at the origin.]]

For $\energy{V(x)}=-\alpha\delta(\mechanical{x})$, the normalized bound state is

$$
\psi=B e^{-\mechanical{m}\alpha\lvert \mechanical{x}\rvert/\hbar^2},
\qquad
B=\frac{\sqrt{\mechanical{m}\alpha}}{\hbar}.
$$

The normalization and exponent use the decay constant $\mechanical{m}\alpha/\hbar^2$. The slope of $\psi$ jumps at $\mechanical{x}=0$ because the potential is infinite there.

For scattering at $\energy{E}>0$,

$$
R=\frac{1}{1+2\hbar^2\energy{E}/(\mechanical{m}\alpha^2)},
\qquad
T=\frac{1}{1+\mechanical{m}\alpha^2/(2\hbar^2\energy{E})}.
$$

The two coefficients add to one. At low energy almost everything reflects; at high energy almost everything transmits.

![[Kyle Kabasares - Quantum Mechanics - Delta Well and Adjacent Barrier.png|**Fig. 20** A delta well next to a finite positive barrier of height $\energy{V_0}$.]]

##### Finite square well

![[Kyle Kabasares - Quantum Mechanics - Finite Square Well Regions.png|**Fig. 21** Square well of depth $\energy{V_0}$ from $-a$ to $a$, with a bound energy between the well floor and zero.]]

For each region,

$$
-\frac{\hbar^2}{2\mechanical{m}}\frac{d^2\psi}{d\mechanical{x}^2}+\energy{V}\psi=\energy{E}\psi,
\qquad
\frac{d^2\psi}{d\mechanical{x}^2}=-\frac{2\mechanical{m}(\energy{E}-\energy{V})}{\hbar^2}\psi.
$$

Outside the well, $\signal{k}=\sqrt{2\mechanical{m}\energy{E}}/\hbar$ is imaginary because $\energy{E}<0$. Set $\signal{\kappa}=\sqrt{-2\mechanical{m}\energy{E}}/\hbar>0$. In region I the general solution $Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}}$ becomes $Ae^{-\signal{\kappa}\mechanical{x}}+Be^{\signal{\kappa}\mechanical{x}}$, and $A=0$ for decay as $\mechanical{x}\to-\infty$. In region III the solution is $Fe^{-\signal{\kappa}\mechanical{x}}+Ge^{\signal{\kappa}\mechanical{x}}$, and $G=0$ for decay as $\mechanical{x}\to+\infty$. Both growing terms would prevent normalization.

In region II the bound solutions are standing waves with discrete energies. Here $\energy{E}>\energy{V}$, so the kinetic energy is positive and $\signal{k'}$ is real.

$$
\psi_{\mathrm{II}}=Ce^{i\signal{k'}\mechanical{x}}+De^{-i\signal{k'}\mechanical{x}},
\qquad
\signal{k'}=\frac{\sqrt{2\mechanical{m}(\energy{E}-\energy{V})}}{\hbar}.
$$

The equivalent trigonometric form absorbs the factors of $i$ into new coefficients $C'$ and $D'$.

$$
\psi_{\mathrm{II}}=C'\sin(\signal{k'}\mechanical{x})+D'\cos(\signal{k'}\mechanical{x}).
$$

The potential is symmetric about the origin, so we can choose states of definite parity. Sine is odd and cosine is even.

![[Kyle Kabasares - Quantum Mechanics - Sine and Cosine Parity.png|**Fig. 22** The sine crosses zero at the origin, and the cosine has a maximum there.]]

##### Even functions

$$
\psi(\mechanical{x})=
\begin{cases}
Be^{+\signal{\kappa}\mechanical{x}},&\mechanical{x}<-a,\\
D'\cos(\signal{k'}\mechanical{x}),&-a<\mechanical{x}<a,\\
Fe^{-\signal{\kappa}\mechanical{x}},&\mechanical{x}>a.
\end{cases}
$$

![[Kyle Kabasares - Quantum Mechanics - Square Well Parity States.png|**Fig. 23** Sketches of an even and an odd bound-state wavefunction with tails outside the well.]]

Match the even solution and its derivative at $\mechanical{x}=a$.

$$
D'\cos(\signal{k'}a)=Fe^{-\signal{\kappa}a}.
\tag{4}
$$

$$
-\signal{k'}D'\sin(\signal{k'}a)=-\signal{\kappa}Fe^{-\signal{\kappa}a}.
\tag{5}
$$

Dividing (4) by (5) eliminates the amplitudes.

$$
\frac{1}{-\signal{k'}\tan(\signal{k'}a)}
=\frac{1}{-\signal{\kappa}},
\qquad
\signal{k'}\tan(\signal{k'}a)=\signal{\kappa}.
$$

Both $\signal{k'}$ and $\signal{\kappa}$ depend on $\energy{E}$. For $\energy{V}<\energy{E}<0$,

$$
\signal{\kappa}^2+\signal{k'}^2
=\frac{2\mechanical{m}\lvert\energy{E}\rvert}{\hbar^2}
+\frac{2\mechanical{m}(\energy{E}-\energy{V})}{\hbar^2}
=\frac{2\mechanical{m}\lvert\energy{V}\rvert}{\hbar^2}.
$$

Set $z=\signal{k'}a$ and $z_0^2=2\mechanical{m}a^2\lvert\energy{V}\rvert/\hbar^2$. Multiplying by $a^2$ gives $a^2\signal{\kappa}^2+z^2=z_0^2$, so

$$
z\tan z=\sqrt{z_0^2-z^2},
\qquad
\tan z=\sqrt{\frac{z_0^2}{z^2}-1}.
$$

Graph both sides of this transcendental equation. Each intersection corresponds to an allowed even bound state. The parameter $z_0$ measures the strength of the well: it grows with both the depth and the width.

```graph
bounds: [-0.75, 10.9, 8.75, -2.9]
height: 440
width: 680
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, 0], [8.5, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[0, -2.2], [0, 10.6]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[1.5708, -2.2], [1.5708, 10.2]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#bbbbbb', strokeWidth: 1}},
  {type: line, def: [[4.7124, -2.2], [4.7124, 10.2]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#bbbbbb', strokeWidth: 1}},
  {type: line, def: [[7.8540, -2.2], [7.8540, 10.2]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#bbbbbb', strokeWidth: 1}},
  {type: functiongraph, def: [f:tan(x), 0, 1.4711], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:tan(x), 2.0344, 4.6127], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:tan(x), 5.1760, 7.7543], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:sqrt(64/x**2-1), 0.7961, 8], att: {strokeColor: '#b22222', strokeWidth: 2.5, fixed: true}},
  {type: point, def: [1.3955, 5.6450], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [4.1648, 1.6400], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [6.8307, 0.6097], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [1.5708, -2.55, 'π/2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.1416, -0.35, 'π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4.7124, -2.55, '3π/2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [6.2832, -0.35, '2π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [7.8540, -2.55, '5π/2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [8.05, 0.45, 'z₀ = 8'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [8.5, -0.5, 'z'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.1, 5, '5'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.1, 10, '10'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [1.75, 8.6, 'tan z'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [2.2, 3.6, '√(z₀²/z² − 1)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}}
]
```

**Fig. 24** Graphical solution for the even bound states of a finite square well with $z_0=8$. The blue branches are $\tan z$, the red curve is $\sqrt{z_0^2/z^2-1}$, and the dashed lines are the asymptotes of $\tan z$. The three intersections at $z\simeq1.40$, $4.16$, and $6.83$ are the three even bound states. Each lies just below an asymptote, at $z=\pi/2$, $3\pi/2$, and $5\pi/2$ in the infinite-well limit.

There is always at least one intersection, because the first branch of $\tan z$ starts at zero and the red curve starts at infinity. Thus a symmetric finite well always has at least one even bound state. The deeper the well, the closer the solutions move to the asymptotes of $\tan z$, which are the infinite-well values.

##### Centered infinite well

![[Kyle Kabasares - Quantum Mechanics - Infinite Well Origin Choices.png|**Fig. 25** Griffiths places the infinite well between $0$ and $a$. The lecture centers a well of the same width between $-a/2$ and $a/2$.]]

For the centered well, the outer regions have the potential term in the Schrödinger equation,

$$
-\frac{\hbar^2}{2\mechanical{m}}\psi''+\energy{V}\psi=\energy{E}\psi,
$$

and region II has $-\hbar^2\psi''/(2\mechanical{m})=\energy{E}\psi$. For finite walls, the solutions are $Ae^{i\signal{k}\mechanical{x}}+Be^{-i\signal{k}\mechanical{x}}$ and $Fe^{i\signal{k}\mechanical{x}}+Ge^{-i\signal{k}\mechanical{x}}$ outside, and $Ce^{i\signal{k'}\mechanical{x}}+De^{-i\signal{k'}\mechanical{x}}$ inside. Imaginary $\signal{k}$ gives $Ae^{-\signal{\kappa}\mechanical{x}}+Be^{+\signal{\kappa}\mechanical{x}}$ in region I. The inner solution can be written $C'\sin(\signal{k'}\mechanical{x})+D'\cos(\signal{k'}\mechanical{x})$.

![[Kyle Kabasares - Quantum Mechanics - Mechanical and Optical Confinement.png|**Fig. 26** Sketches of physical confinement and an optical trap.]]

![[Kyle Kabasares - Quantum Mechanics - Centered Well Boundary Conditions.png|**Fig. 27** The centered infinite well has walls at $\pm a/2$ and zero wavefunction outside.]]

As the walls become infinitely high, $\signal{\kappa}\to\infty$ and the outer solutions vanish: $\psi_{\mathrm I}=\psi_{\mathrm{III}}=0$. The interior solution and its slope are

$$
\begin{aligned}
\psi_{\mathrm{II}}&=P\cos(\signal{k}\mechanical{x})+Q\sin(\signal{k}\mechanical{x}),\\
\psi_{\mathrm{II}}'&=-P\signal{k}\sin(\signal{k}\mechanical{x})
+Q\signal{k}\cos(\signal{k}\mechanical{x}).
\end{aligned}
$$

At an infinite wall, impose continuity of $\psi$ and allow its slope to jump. Matching at $\mechanical{x}=-a/2$ and $\mechanical{x}=a/2$ gives

$$
0=P\cos(-\signal{k}a/2)+Q\sin(-\signal{k}a/2),
\qquad
0=P\cos(\signal{k}a/2)+Q\sin(\signal{k}a/2).
$$

Cosine is even and sine is odd, so the first equation is $0=P\cos(\signal{k}a/2)-Q\sin(\signal{k}a/2)$. The sum and the difference of the two equations give

$$
P\cos(\signal{k}a/2)=0,
\qquad
Q\sin(\signal{k}a/2)=0.
$$

Both $\cos(\signal{k}a/2)$ and $\sin(\signal{k}a/2)$ cannot be zero at the same time. Thus there are two families of solutions:

- **Even states:** $Q=0$ and $\cos(\signal{k}a/2)=0$, so $\signal{k}a=\pi,3\pi,5\pi,\ldots$ and $\psi=P\cos(\signal{k}\mechanical{x})$.
- **Odd states:** $P=0$ and $\sin(\signal{k}a/2)=0$, so $\signal{k}a=2\pi,4\pi,\ldots$ and $\psi=Q\sin(\signal{k}\mechanical{x})$.

Together, $\signal{k}_n=n\pi/a$ with $n=1,2,3,\ldots$ ($n=0$ gives $\psi=0$). The allowed energies are

$$
\energy{E}_n=\frac{\hbar^2\signal{k}_n^2}{2\mechanical{m}}=\frac{n^2\pi^2\hbar^2}{2\mechanical{m}a^2}.
$$

These are the same energies as for the well from $0$ to $a$ in [[06.03 Infinite Potential Well]]. Moving the origin changes only the form of the wavefunctions, not the physics. The even states with $\signal{k}a=\pi,3\pi,5\pi$ are the infinite-well limits of the even finite-well states in Fig. 24.

## Source

Kyle Kabasares, *Quantum Mechanics (Physics 137, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the particle. |
| $\mechanical{x}$ | $\unit{m}$ | Position | Position of the particle in one dimension. |
| $\mechanical{p}$ | $\unit{kg\,m/s}$ | Momentum | Momentum of the particle and eigenvalue of $\mechanical{\hat p}_x$. |
| $\mechanical{v}$, $\mechanical{v_{\mathrm{phase}}}$ | $\unit{m/s}$ | Particle speed and phase speed | Speed of the particle and of a point of constant phase. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | Position-dependent energy term in the Hamiltonian, or the barrier height. |
| $\energy{E}$ | $\unit{J}$ | Energy eigenvalue | Energy associated with a stationary state. |
| $\Psi$, $\psi$ | $\unit{m^{-1/2}}$ | Position-space wavefunction | Probability amplitude for one particle in one dimension. Its squared magnitude is a probability density. |
| $\phi(\signal{k})$ | $\unit{m^{1/2}}$ | Wave-number amplitude | Amplitude of the plane wave with wave number $\signal{k}$ in a wave packet. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | Distance through which a sinusoidal wave repeats. |
| $\signal{k}$, $\signal{k'}$ | $\unit{m^{-1}}$ | Wave number | Spatial phase change per unit distance, outside and inside a barrier or well. |
| $\signal{\omega}$ | $\unit{rad/s}$ | Angular frequency | Temporal phase change per unit time. |
| $J_x$ | $\unit{s^{-1}}$ | Probability flux | Signed one-dimensional probability current. |
| $R$, $T$ | $1$ | Reflection and transmission coefficients | Ratios of reflected and transmitted flux magnitudes to the incident flux magnitude. |
| $\signal{\kappa}$ | $\unit{m^{-1}}$ | Decay constant | Reciprocal of the amplitude penetration depth in the forbidden region. |
| $\mechanical{L}$ | $\unit{m}$ | Barrier width | Width of the rectangular barrier. |
| $a$ | $\unit{m}$ | Well size | Half-width of the finite square well, or width of the centered infinite well. |
| $z$, $z_0$ | $1$ | Dimensionless well parameters | $z=\signal{k'}a$, and $z_0=\sqrt{2\mechanical{m}\lvert\energy{V}\rvert}\,a/\hbar$ sets the well strength; for the barrier, $z=\sqrt{2\mechanical{m}\energy{V}}\,\mechanical{L}/\hbar$. |
| $\alpha$ | $\unit{J\,m}$ | Delta strength | Strength of the point interaction $\energy{V(x)}=-\alpha\delta(x)$. |
| $\gamma$ | $\unit{m^{-2}}$ | Gaussian width parameter | Parameter that sets the width of the Gaussian momentum distribution $\phi(\signal{k})$. |
| $\sigma_0$ | $\unit{m}$ | Initial packet width | Width of the free Gaussian packet at $t=0$. |

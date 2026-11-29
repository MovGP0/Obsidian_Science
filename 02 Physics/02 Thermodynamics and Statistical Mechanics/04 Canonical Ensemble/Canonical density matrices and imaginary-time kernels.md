---
title: "Canonical density matrices and imaginary-time kernels"
---

> [!TLDR]
> The canonical density matrix $e^{-\thermal{\beta}\energy{\hat H}}/Z$ gives all thermal averages of a system at fixed temperature. Its position kernel solves a Schrödinger equation in imaginary time, which gives the free-particle and harmonic-oscillator partition functions.

## Worked lecture material

**Why does an equilibrium density depend only on the energy?** An equilibrium ensemble must not change with time. Liouville's theorem, derived in [[Phase-space counting, ideal gases, and Liouville’s theorem]], gives the time evolution of a classical phase-space density. For Hamiltonian flow, $\nabla_\Gamma\cdot\vec v_\Gamma=0$ because the mixed derivatives of $\energy{H}$ cancel. The continuity equation becomes

$$
\frac{\partial P}{\partial t}+\{P,\energy{H}\}=0,
\qquad
\{A,B\}
=\sum_i\left(
\frac{\partial A}{\partial\mechanical{q}_i}\frac{\partial B}{\partial\mechanical{p}_i}
-\frac{\partial B}{\partial\mechanical{q}_i}\frac{\partial A}{\partial\mechanical{p}_i}
\right).
$$

The bracket is the Poisson bracket. The quantum counterpart is the density matrix equation

$$
\frac{\partial\hat\rho}{\partial t}+\frac{1}{i\energy{\hbar}}[\hat\rho,\energy{\hat H}]=0,
$$

where $[\hat\rho,\energy{\hat H}]=\hat\rho\energy{\hat H}-\energy{\hat H}\hat\rho$. In a stationary state, $\partial\hat\rho/\partial t=0$, so $[\hat\rho,\energy{\hat H}]=0$. Any function of the Hamiltonian, $\hat\rho=f(\energy{\hat H})$, commutes with $\energy{\hat H}$ and is therefore stationary. The canonical ensemble below selects one such function, $f(\energy{\hat H})\propto e^{-\thermal{\beta}\energy{\hat H}}$.

##### Canonical ensemble

A small system of energy $\energy{E}_1$ is weakly coupled to a much larger heat bath of energy $\energy{E}_2$. The combined energy is $\energy{E}$, and $\energy{E}_2\gg\energy{E}_1$. The bath has a fixed temperature $\thermal{T}$, with $1/(\thermal{k}_{\mathrm B}\thermal{T})$ equal to the logarithmic energy derivative of the bath state count at equilibrium.

The probability for a particular energy split is proportional to $\Omega_1(\energy{E}_1)\Omega_2(\energy{E}-\energy{E}_1)$. The bath expansion gives

$$
dP\propto\Omega_1(\energy{E}_1)e^{-\thermal{\beta}\energy{E}_1}\,d\energy{E}_1,
\qquad
\thermal{\beta}=\frac{1}{\thermal{k}_{\mathrm B}\thermal{T}}.
$$

For discrete microstates $i$ with energies $\energy{E}_i$, the normalized probabilities are

$$
P_i=\frac{e^{-\thermal{\beta}\energy{E}_i}}{Z},
\qquad
Z=\sum_i e^{-\thermal{\beta}\energy{E}_i}.
$$

The sum includes every state, so several states at the same energy contribute separately. In a classical continuous phase space, normalize the weight over all states. With the same measure $d\Gamma$ in the numerator and the denominator,

$$
P(\mechanical{\vec p},\mechanical{\vec q})
=\frac{e^{-\thermal{\beta}\energy{H}(\mechanical{\vec p},\mechanical{\vec q})}}
{\displaystyle\int e^{-\thermal{\beta}\energy{H}(\mechanical{\vec p},\mechanical{\vec q})}\,d\Gamma}.
$$

A density in energy has the additional state-count factor shown in $dP$ above.

##### The partition function and the density matrix

The partition function $Z$ normalizes the canonical distribution. For a discrete set of states, use the sum above. In the continuum, with the energy origin at the lower limit, use the density of states $g(\energy{E})=\partial\Sigma/\partial\energy{E}$, where $\Sigma$ is the number of states below $\energy{E}$.

$$
Z(\thermal{\beta})
=\int_0^\infty g(\energy{E})e^{-\thermal{\beta}\energy{E}}\,d\energy{E}
=\int e^{-\thermal{\beta}\energy{H}(\mechanical{\vec p},\mechanical{\vec q})}\,d\Gamma.
$$

The first integral is a Laplace transform of the density of states. The classical expression uses the phase-space measure with the normalization appropriate to the state count. The entropy relation also gives $\Omega=e^{\thermal{S}/\thermal{k}_{\mathrm B}}$ for the shell multiplicity.

Use the energy eigenstates $\energy{\hat H}|\psi_i\rangle=\energy{E}_i|\psi_i\rangle$ and the completeness relation $\sum_i|\psi_i\rangle\langle\psi_i|=\mathbb{1}$. The canonical density matrix is

$$
\hat\rho=\sum_i|\psi_i\rangle\frac{e^{-\thermal{\beta}\energy{E}_i}}{Z}\langle\psi_i|
=\frac{e^{-\thermal{\beta}\energy{\hat H}}}{\operatorname{Tr}(e^{-\thermal{\beta}\energy{\hat H}})}.
$$

The operator exponential is defined by its power series. It is diagonal in the energy basis, with the diagonal entries $e^{-\thermal{\beta}\energy{E}_i}$. Thus $Z=\operatorname{Tr}(e^{-\thermal{\beta}\energy{\hat H}})$. The trace does not depend on the basis, so you can calculate $Z$ in any convenient basis, for example the position basis below.

A thermal average is

$$
\langle\hat O\rangle
=\frac{\sum_i e^{-\thermal{\beta}\energy{E}_i}\langle\psi_i|\hat O|\psi_i\rangle}{Z}
=\operatorname{Tr}(\hat\rho\hat O).
$$

Taking $\hat O=\energy{\hat H}$ gives $\langle\energy{E}\rangle=-\partial\ln Z/\partial\thermal{\beta}$.

##### Energy fluctuations

Another derivative of $\ln Z$ gives the energy variance.

$$
\begin{aligned}
\frac{\partial^2\ln Z}{\partial\thermal{\beta}^2}
&=\frac{\sum_i\energy{E}_i^2e^{-\thermal{\beta}\energy{E}_i}}{Z}
-\left(\frac{\sum_i\energy{E}_ie^{-\thermal{\beta}\energy{E}_i}}{Z}\right)^2\\
&=\langle\energy{E}^2\rangle-\langle\energy{E}\rangle^2.
\end{aligned}
$$

The canonical energy variance determines the heat capacity at fixed volume and particle number.

$$
\thermal{C}_V=\left(\frac{\partial\langle\energy{E}\rangle}{\partial\thermal{T}}\right)_{V,N}
=\thermal{k}_{\mathrm B}\thermal{\beta}^2\frac{\partial^2\ln Z}{\partial\thermal{\beta}^2}.
$$

##### Pressure and the Hellmann–Feynman theorem

A displacement of a wall changes the volume by the wall area times its displacement. The force exerted by the system is minus the Hamiltonian derivative with respect to the wall position. Dividing by the area gives the pressure operator $\mechanical{\hat P}=-\partial\energy{\hat H}/\partial\mechanical{V}$. Its thermal average is

$$
\mechanical{P}
=\operatorname{Tr}(\hat\rho\mechanical{\hat P})
=-\frac{1}{Z}\sum_i e^{-\thermal{\beta}\energy{E}_i}
\left\langle\psi_i\left|\frac{\partial\energy{\hat H}}{\partial\mechanical{V}}\right|\psi_i\right\rangle.
$$

For a Hamiltonian depending on a parameter $\lambda$, take a normalized eigenstate satisfying $\energy{\hat H}(\lambda)|\psi(\lambda)\rangle=\energy{E}(\lambda)|\psi(\lambda)\rangle$. Differentiating its energy expectation gives three terms.

$$
\frac{d\energy{E}}{d\lambda}
=\left\langle\psi\left|\frac{\partial\energy{\hat H}}{\partial\lambda}\right|\psi\right\rangle
+\left\langle\frac{\partial\psi}{\partial\lambda}\left|\energy{\hat H}\right|\psi\right\rangle
+\left\langle\psi\left|\energy{\hat H}\right|\frac{\partial\psi}{\partial\lambda}\right\rangle.
$$

Because $\energy{\hat H}$ is Hermitian, the second and third terms sum to $\energy{E}\,d\langle\psi|\psi\rangle/d\lambda=0$. The first term alone gives $d\energy{E}/d\lambda$. Applying the theorem to the volume derivative gives

$$
\mechanical{P}
=-\frac{1}{Z}\sum_i e^{-\thermal{\beta}\energy{E}_i}\frac{\partial\energy{E}_i}{\partial\mechanical{V}}
=\frac{1}{\thermal{\beta}}\left(\frac{\partial\ln Z}{\partial\mechanical{V}}\right)_{\beta,N}.
$$

Compare this result with $\mechanical{P}=-(\partial\energy{A}/\partial\mechanical{V})_{N,T}$. The two agree if the canonical Helmholtz free energy is

$$
\energy{A}(\thermal{T},\mechanical{V},N)=-\frac{1}{\thermal{\beta}}\ln Z(\thermal{\beta},\mechanical{V},N).
$$

##### Entropy from the canonical density matrix

Use $\thermal{S}=-\thermal{k}_{\mathrm B}\operatorname{Tr}(\hat\rho\ln\hat\rho)$ and $\ln\hat\rho=-\thermal{\beta}\energy{\hat H}-(\ln Z)\mathbb{1}$. The trace is linear, and $\operatorname{Tr}\hat\rho=1$. Thus

$$
\thermal{S}=\thermal{k}_{\mathrm B}\thermal{\beta}\langle\energy{E}\rangle+
\thermal{k}_{\mathrm B}\ln Z
=\frac{\langle\energy{E}\rangle-\energy{A}}{\thermal{T}}.
$$

This recovers $\energy{A}=\langle\energy{E}\rangle-\thermal{T}\thermal{S}$.

##### Position representation and imaginary time

With $\energy{\hat H}|\phi_n\rangle=\energy{E}_n|\phi_n\rangle$ and $w_n=e^{-\thermal{\beta}\energy{E}_n}/Z$,

$$
\hat\rho=\sum_n w_n|\phi_n\rangle\langle\phi_n|,
\qquad
\rho(\mechanical{x},\mechanical{x}')
=\sum_n w_n\phi_n(\mechanical{x})\phi_n^*(\mechanical{x}').
$$

Here $\phi_n(\mechanical{x})=\langle\mechanical{x}|\phi_n\rangle$. The diagonal element $\rho(\mechanical{x},\mechanical{x})=\sum_n w_n|\phi_n(\mechanical{x})|^2$ is the thermal probability density of the position: each eigenstate density $|\phi_n|^2$ is weighted with its Boltzmann probability.

Define the unnormalized operator $\hat\rho_u(\thermal{\beta})=e^{-\thermal{\beta}\energy{\hat H}}$, so that $\hat\rho=\hat\rho_u/Z$. Its position kernel satisfies

$$
-\frac{\partial\rho_u(\mechanical{x},\mechanical{x}';\thermal{\beta})}{\partial\thermal{\beta}}
=\energy{\hat H}_x\rho_u(\mechanical{x},\mechanical{x}';\thermal{\beta}),
\qquad
\rho_u(\mechanical{x},\mechanical{x}';0)=\delta(\mechanical{x}-\mechanical{x}').
$$

The operator equation $-\partial\hat\rho_u/\partial\thermal{\beta}=\energy{\hat H}\hat\rho_u$ has the same minus sign, as you can see when you differentiate the exponential. Compare it with the Schrödinger equation $i\energy{\hbar}\,\partial_t\psi=\energy{\hat H}\psi$. Substitute $t=-i\tau$ and $\thermal{\beta}=\tau/\energy{\hbar}$. The Schrödinger equation then becomes the equation for $\rho_u$. Thus a thermal density matrix is a propagator in imaginary time, and the inverse temperature has the role of an imaginary time interval. At $\thermal{\beta}=0$ (infinite temperature) the kernel is a delta function, and it spreads as $\thermal{\beta}$ increases, like heat in a diffusion equation.

##### Free particle kernel

For a free particle on a line, $\energy{\hat H}_x=-(\energy{\hbar}^2/2\mechanical{m})\partial^2/\partial\mechanical{x}^2$. The equation for $\rho_u$ is then a diffusion equation with the diffusion constant $\energy{\hbar}^2/(2\mechanical{m})$ and the time $\thermal{\beta}$. Its solution with a delta-function start is a Gaussian:

$$
\rho_u(\mechanical{x},\mechanical{x}';\thermal{\beta})
=\sqrt{\frac{\mechanical{m}}{2\pi\energy{\hbar}^2\thermal{\beta}}}
\exp\left[-\frac{\mechanical{m}(\mechanical{x}-\mechanical{x}')^2}
{2\energy{\hbar}^2\thermal{\beta}}\right].
$$

The width of this Gaussian is $\energy{\hbar}\sqrt{\thermal{\beta}/\mechanical{m}}=\signal{\lambda}_{\mathrm{th}}/\sqrt{2\pi}$, where $\signal{\lambda}_{\mathrm{th}}=\energy{h}/\sqrt{2\pi\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}$ is the thermal wavelength. Off-diagonal coherence between $\mechanical{x}$ and $\mechanical{x}'$ thus extends only over about one thermal wavelength. Integrate the diagonal kernel over a length $\mechanical{L}$ to get the free-particle trace in the large-box approximation:

$$
Z_1=\int_0^{\mechanical{L}}d\mechanical{x}\,\rho_u(\mechanical{x},\mechanical{x};\thermal{\beta})
=\mechanical{L}\sqrt{\frac{\mechanical{m}}{2\pi\energy{\hbar}^2\thermal{\beta}}}
=\frac{\mechanical{L}}{\signal{\lambda}_{\mathrm{th}}}.
$$

The partition function counts how many thermal wavelengths fit into the box.

##### Canonical ensemble kernels

In summary, at fixed $\thermal{T}$,

$$
Z=\operatorname{Tr}(e^{-\thermal{\beta}\energy{\hat H}}),\qquad
\langle\energy{E}\rangle=-\frac{\partial\ln Z}{\partial\thermal{\beta}},\qquad
\langle(\Delta\energy{E})^2\rangle=\frac{\partial^2\ln Z}{\partial\thermal{\beta}^2}.
$$

The second derivative determines $\thermal{C}_V$. The normalized operator $\hat\rho=e^{-\thermal{\beta}\energy{\hat H}}/Z$ gives $\langle\energy{E}\rangle=\operatorname{Tr}(\hat\rho\energy{\hat H})$. The unnormalized operator $\hat\rho_u=e^{-\thermal{\beta}\energy{\hat H}}$ solves $-\partial\hat\rho_u/\partial\thermal{\beta}=\energy{\hat H}\hat\rho_u$. Under $t=-i\tau$, this is the imaginary-time form of the Schrödinger equation, see the section [[#Position representation and imaginary time]]. The free-particle solution and $Z_1$ are in the section [[#Free particle kernel]].

For $N$ independent particles in three dimensions, each Cartesian direction of each particle gives one factor $Z_1$ with $\mechanical{L}^3=\mechanical{V}$. Before the identical-particle correction,

$$
Z_N=\mechanical{V}^N\left(\frac{\mechanical{m}}{2\pi\energy{\hbar}^2\thermal{\beta}}\right)^{3N/2}.
$$

For identical particles in the dilute classical approximation, divide by $N!$ as in the microcanonical count. The free energy is written $\energy{F}$ or $\energy{A}$, with $Z=e^{-\thermal{\beta}\energy{F}}$. The resulting free energy gives the same equation of state and entropy as the microcanonical calculation, see [[04.06 Classical Ideal Gas in the Canonical Ensemble]].

##### One-dimensional quantum harmonic oscillator

Take $\energy{\hat H}=\mechanical{\hat p}^2/(2\mechanical{m})+\tfrac12\mechanical{m}\mechanical{\omega}^2\mechanical{\hat x}^2$ and $f=\thermal{\beta}\energy{\hbar}\mechanical{\omega}/2=\energy{\hbar}\mechanical{\omega}/(2\thermal{k}_{\mathrm B}\thermal{T})$. The position kernel is the imaginary-time form of the Feynman propagator.

$$
\rho_u(\mechanical{x},\mechanical{x}';\thermal{\beta})
=\sqrt{\frac{\mechanical{m}\mechanical{\omega}}{2\pi\energy{\hbar}\sinh(2f)}}
\exp\left[-\frac{\mechanical{m}\mechanical{\omega}}{2\energy{\hbar}\sinh(2f)}
\left((\mechanical{x}^2+\mechanical{x}'^{\,2})\cosh(2f)-2\mechanical{x}\mechanical{x}'\right)\right].
$$

The leading minus sign in the exponent makes the kernel decay at large positions. For $\mechanical{\omega}\to0$, $\sinh(2f)\to\thermal{\beta}\energy{\hbar}\mechanical{\omega}$, $\cosh(2f)\to1$, and the kernel becomes the free-particle kernel.

Compare the statistical sum over configurations, $Z(\thermal{\beta})=\sum e^{-\thermal{\beta}\energy{H}}$, with the quantum amplitude written as a sum over paths weighted by $e^{i\mathcal{S}_{\mathrm{path}}/\energy{\hbar}}$. Here $\mathcal{S}_{\mathrm{path}}$ is the action of a path. The comparison pairs the real coefficient $-\thermal{\beta}$ with the imaginary coefficient $i/\energy{\hbar}$ in the two exponents.

##### Harmonic oscillator partition function

To trace the oscillator kernel, set $\mechanical{x}'=\mechanical{x}$. With $f=\thermal{\beta}\energy{\hbar}\mechanical{\omega}/2$, the resulting Gaussian is $\mathcal N e^{-B\mechanical{x}^2}$, with

$$
\mathcal N=\sqrt{\frac{\mechanical{m}\mechanical{\omega}}{2\pi\energy{\hbar}\sinh(2f)}},\qquad
B=\frac{\mechanical{m}\mechanical{\omega}}{\energy{\hbar}}\tanh f.
$$

To get $B$, use $(\cosh 2f-1)/\sinh 2f=\tanh f$ in the kernel of the section [[#One-dimensional quantum harmonic oscillator]]. The Gaussian trace is

$$
Z=\int_{-\infty}^{\infty}\rho_u(\mechanical{x},\mechanical{x};\thermal{\beta})\,d\mechanical{x}
=\mathcal N\sqrt{\frac{\pi}{B}}=\frac{1}{2\sinh f}.
$$

The last step uses $\sinh 2f=2\sinh f\cosh f$. Divide the diagonal kernel by $Z$ to get the normalized position distribution:

$$
\frac{\rho_u(\mechanical{x},\mechanical{x};\thermal{\beta})}{Z}=\sqrt{\frac{B}{\pi}}\,e^{-B\mechanical{x}^2},
\qquad
\langle\mechanical{x}^2\rangle=\frac{1}{2B}=\frac{\energy{\hbar}}{2\mechanical{m}\mechanical{\omega}}\coth f.
$$

The two limits show the crossover from quantum to classical behavior:

- **Low temperature**, $f\gg1$: $\tanh f\to1$ and $\langle\mechanical{x}^2\rangle\to\energy{\hbar}/(2\mechanical{m}\mechanical{\omega})$. The distribution is $|\phi_0(\mechanical{x})|^2$, the ground-state Gaussian. The width stays finite at $\thermal{T}=0$ because of the zero-point motion.
- **High temperature**, $f\ll1$: $\tanh f\to f$ and $\langle\mechanical{x}^2\rangle\to\thermal{k}_{\mathrm B}\thermal{T}/(\mechanical{m}\mechanical{\omega}^2)$. The distribution is the classical Boltzmann distribution $\propto e^{-\mechanical{m}\mechanical{\omega}^2\mechanical{x}^2/(2\thermal{k}_{\mathrm B}\thermal{T})}$, which agrees with equipartition, $\tfrac12\mechanical{m}\mechanical{\omega}^2\langle\mechanical{x}^2\rangle=\tfrac12\thermal{k}_{\mathrm B}\thermal{T}$.

```graph
bounds: [-4.6, 0.68, 4.6, -0.09]
height: 420
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-4.3, 0], [4.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [0, 0.63]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: functiongraph, def: [f:sqrt(1/(6*PI))*exp(-(x**2)/6), -4.2, 4.2], att: {strokeColor: '#888888', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:sqrt(tanh(5)/PI)*exp(-tanh(5)*x**2), -4.2, 4.2], att: {strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: functiongraph, def: [f:sqrt(tanh(0.5)/PI)*exp(-tanh(0.5)*x**2), -4.2, 4.2], att: {strokeColor: '#25834c', strokeWidth: 3}},
  {type: functiongraph, def: [f:sqrt(tanh(1/6)/PI)*exp(-tanh(1/6)*x**2), -4.2, 4.2], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: text, def: [0.55, 0.56, 'k_B T/ħω = 0.1 (ground state)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c', useMathJax: false}},
  {type: text, def: [1.15, 0.36, 'k_B T/ħω = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#25834c', useMathJax: false}},
  {type: text, def: [2.2, 0.2, 'k_B T/ħω = 3'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222', useMathJax: false}},
  {type: text, def: [2.2, 0.155, 'dashed: classical limit at 3'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#666666', useMathJax: false}},
  {type: text, def: [-2, -0.045, '−2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.045, '2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-4, -0.045, '−4'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4, -0.045, '4'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.2, -0.075, 'x / √(ħ/mω)'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.12, 0.3, '0.3'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-0.06, 0.3], [0.06, 0.3]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: text, def: [-0.12, 0.6, 'ρ(x, x)/Z'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 1** Normalized diagonal density $\rho(\mechanical{x},\mechanical{x})/Z=\sqrt{B/\pi}\,e^{-B\mechanical{x}^2}$ of a harmonic oscillator in units of $\sqrt{\energy{\hbar}/\mechanical{m}\mechanical{\omega}}$, for $\thermal{k}_{\mathrm B}\thermal{T}/\energy{\hbar}\mechanical{\omega}=0.1$, $1$, and $3$. At low temperature, the curve is the ground-state density. At high temperature, it approaches the classical Boltzmann distribution (dashed gray, for $\thermal{k}_{\mathrm B}\thermal{T}/\energy{\hbar}\mechanical{\omega}=3$).

The Helmholtz free energy can be rewritten as a sum of the zero-point energy and a thermal term.

$$
\energy{A}=\frac{1}{\thermal{\beta}}\ln(2\sinh f)
=\frac12\energy{\hbar}\mechanical{\omega}
+\thermal{k}_{\mathrm B}\thermal{T}\ln(1-e^{-\thermal{\beta}\energy{\hbar}\mechanical{\omega}}).
$$

The mean energy follows from the derivative of $\ln Z$.

$$
\langle\energy{E}\rangle
=\frac{\energy{\hbar}\mechanical{\omega}}{2}\coth f
=\energy{\hbar}\mechanical{\omega}\left[
\frac12+\frac{1}{e^{\thermal{\beta}\energy{\hbar}\mechanical{\omega}}-1}
\right].
$$

The second term in brackets is the Planck occupation factor. At low temperature, it is close to the Boltzmann factor $e^{-\thermal{\beta}\energy{\hbar}\mechanical{\omega}}$. The mean potential energy follows from $\langle\mechanical{x}^2\rangle$ above: $\tfrac12\mechanical{m}\mechanical{\omega}^2\langle\mechanical{x}^2\rangle=\tfrac14\energy{\hbar}\mechanical{\omega}\coth f=\tfrac12\langle\energy{E}\rangle$, half the total at all temperatures. In the classical limit, the kinetic and potential terms each contribute $\tfrac12\thermal{k}_{\mathrm B}\thermal{T}$.

Alternatively, use the discrete levels $\energy{E}_n=\energy{\hbar}\mechanical{\omega}(n+1/2)$ and sum a geometric series.

$$
Z=\sum_{n=0}^\infty e^{-\thermal{\beta}\energy{E}_n}
=e^{-f}\sum_{n=0}^\infty(e^{-2f})^n
=\frac{e^{-f}}{1-e^{-2f}}
=\frac{1}{2\sinh f}.
$$

For $N$ independent identical oscillators with distinct sites, $Z_N=(Z_1)^N$. Masses linked by springs in a crystal lattice are an example. The vibration modes of the lattice are independent harmonic oscillators, and their quanta are phonons. See also [[04.07 Classical and Quantum Harmonic Oscillators]].

## Source

Kyle Kabasares, *Thermodynamics and Statistical Mechanics (Chem 232A - Physics 214A, UC Irvine 2018)*. The lecture follows Pathria (operator exponential and density matrix), Feynman, *Statistical Mechanics* (density matrix and position kernels), and Baym, *Lectures on Quantum Mechanics* (kernels).

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial mass of a particle. |
| $\energy{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\psi$ | — | Wavefunction | Quantum state amplitude with units that depend on the representation. |
| $\energy{\hat H}$ | $\unit{J}$ | Hamiltonian | Energy operator that determines quantum time evolution. |
| $t$ | $\unit{s}$ | Time | Time coordinate for the dynamics. |
| $N$ | 1 | Particle count | Number of atoms or molecules. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates absolute temperature to a microscopic energy scale. |
| $\thermal{T}$ | $\unit{K}$ | Absolute temperature | Temperature of the system or reservoir. |
| $\thermal{S}$ | $\unit{J\,K^{-1}}$ | Entropy | State function whose change along a reversible path is the integral of reversible heat divided by temperature. |
| $\mechanical{\vec p}$, $\mechanical{\hat p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Particle momentum and the momentum operator. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\mechanical{x}$, $\mechanical{x}'$ | $\unit{m}$ | Position | Position arguments of the one-dimensional kernels. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Thermal average of the pressure operator. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Classical energy function in the ensemble weights. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\mechanical{q}_i$, $\mechanical{p}_i$ | — | Generalized coordinates and momenta | Conjugate variables that specify a phase-space point. Their units depend on the coordinates. |
| $\energy{F}$, $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $Z$ | 1 | Partition function | Sum of the Boltzmann weights of the accessible states. |
| $\Omega$ | 1 | Multiplicity | Number of accessible microstates in an energy shell. |
| $\energy{E}_1$, $\energy{E}_2$ | $\unit{J}$ | Subsystem energies | Energies of the small system and of the heat bath. |
| $\energy{E}_i$, $\energy{E}_n$ | $\unit{J}$ | Eigenenergies | Energies of the eigenstates of the Hamiltonian. |
| $\tau$ | $\unit{s}$ | Imaginary time | Real variable with $t=-i\tau$ and $\thermal{\beta}=\tau/\energy{\hbar}$. |
| $\energy{h}$ | $\unit{J\,s}$ | Planck constant | Constant in the thermal wavelength. |
| $\signal{\lambda}_{\mathrm{th}}$ | $\unit{m}$ | Thermal wavelength | Length scale over which the free-particle kernel decays. |
| $f$ | 1 | Reduced inverse temperature | Ratio $\energy{\hbar}\mechanical{\omega}/(2\thermal{k}_{\mathrm B}\thermal{T})$. |
| $B$ | $\unit{m^{-2}}$ | Gaussian width parameter | Coefficient of $\mechanical{x}^2$ in the diagonal oscillator density. |
| $\mathcal N$ | $\unit{m^{-1}}$ | Kernel prefactor | Prefactor of the diagonal oscillator kernel. |
| $\lambda$ | — | Hamiltonian parameter | Parameter of the Hamiltonian in the Hellmann–Feynman theorem. Its unit depends on the parameter. |
| $w_n$ | 1 | Eigenstate weight | Boltzmann probability of eigenstate $n$. |
| $\mechanical{L}$ | $\unit{m}$ | Box length | Side length of the cubic box. |
| $\Sigma$ | 1 | Cumulative state count | Number of states below the specified energy cutoff. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Oscillation frequency in the harmonic Hamiltonian. |
| $P(\mechanical{\vec p},\mechanical{\vec q})$ | — | Phase-space probability density | Density normalized with respect to the chosen phase-space measure. |
| $\hat\rho$ | 1 | Density matrix | Quantum statistical state with trace equal to one. |
| $P_i$ | 1 | Microstate probability | Probability of occupying state $i$ in the ensemble. |
| $g(\energy{E})$ | $\unit{J^{-1}}$ | Density of states | Number of states per unit energy in the continuum approximation. |
| $\rho(\mechanical{x},\mechanical{x}')$, $\rho_u(\mechanical{x},\mechanical{x}';\thermal{\beta})$ | $\unit{m^{-1}}$ in one dimension | Position-space density kernels | Matrix elements of the normalized state or the unnormalized thermal operator. |
| $\mathcal{S}_{\mathrm{path}}$ | $\unit{J\,s}$ | Action | Integral of the Lagrangian along a path in the quantum amplitude. |

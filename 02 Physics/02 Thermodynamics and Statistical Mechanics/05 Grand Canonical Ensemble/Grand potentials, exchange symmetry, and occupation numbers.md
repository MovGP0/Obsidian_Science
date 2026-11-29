---
title: "Grand potentials, exchange symmetry, and occupation numbers"
---

> [!TLDR]
> The grand canonical ensemble lets a system exchange energy and particles with a bath, and its grand potential gives $\energy{\Phi}=-\mechanical{P}\mechanical{V}$. Applied to one quantum state, it gives the Bose–Einstein and Fermi–Dirac occupations, which follow from the exchange symmetry of identical particles.

## Worked lecture material

In the canonical ensemble, the particle number $N$ is fixed. For many systems, this constraint is inconvenient or unphysical: photons and phonons are created and absorbed, and in a quantum gas the constraint $\sum_i n_i=N$ couples all one-particle states. The grand canonical ensemble removes the constraint. The system exchanges particles with a bath, and the chemical potential $\energy{\mu}$ controls the mean particle number. This note derives the ensemble, applies it to the classical ideal gas, and then derives the Bose–Einstein and Fermi–Dirac occupations. The canonical rotor and spin examples from the same lecture are at the end, in the section [[#Canonical examples from the same lecture]].

##### Grand canonical ensemble

A small system $1$ exchanges energy and particles with a large bath $b$. Photons and phonons are examples of particles whose number can vary. The combined quantities $\energy{E}=\energy{E}_1+\energy{E}_b$, $\mechanical{V}=\mechanical{V}_1+\mechanical{V}_b$, and $N=N_1+N_b$ are fixed, with the subsystem quantities small by comparison. In the grand canonical expansion the volumes are held fixed.

At a given energy and particle split, the weight is proportional to $\Omega_1(\energy{E}_1,N_1)\Omega_b(\energy{E}-\energy{E}_1,N-N_1)$. The logarithm of the product gives the sum of the two logarithms. Expand the bath term at the total energy and particle number.

$$
\begin{aligned}
\ln\Omega_b(\energy{E}-\energy{E}_1,N-N_1)
&\approx\ln\Omega_b(\energy{E},N)
-\energy{E}_1\left(\frac{\partial\ln\Omega_b}{\partial\energy{E}}\right)_{V,N}\\
&\quad-N_1\left(\frac{\partial\ln\Omega_b}{\partial N}\right)_{V,E}\\
&=\ln\Omega_b(\energy{E},N)-\thermal{\beta}\energy{E}_1+\thermal{\beta}\energy{\mu}N_1.
\end{aligned}
$$

The bath derivative with respect to $N$ is $-\energy{\mu}/(\thermal{k}_{\mathrm B}\thermal{T})$.

##### Grand potential and entropy

For the canonical ensemble, $\energy{A}=-\thermal{\beta}^{-1}\ln Z$. The grand canonical potential has the same form, with the grand partition function $\Xi$ in place of $Z$:

$$
\energy{\Phi}(\thermal{T},\mechanical{V},\energy{\mu})
=-\frac{1}{\thermal{\beta}}\ln\Xi,\qquad
\Xi=e^{-\thermal{\beta}\energy{\Phi}}.
$$

Many texts write $\Omega$ for this potential, and Feynman writes $g$. This note writes $\energy{\Phi}$, as in [[05.09 Summary]], to keep it distinct from the state count $\Omega$. The normalized density operator obeys

$$
\ln\hat\rho=\thermal{\beta}\energy{\Phi}\mathbb{1}
+\thermal{\beta}\energy{\mu}\hat N-\thermal{\beta}\energy{\hat H},
$$

with hats denoting operators. Substituting into $\thermal{S}=-\thermal{k}_{\mathrm B}\operatorname{Tr}(\hat\rho\ln\hat\rho)$ and using $\operatorname{Tr}\hat\rho=1$ gives

$$
\thermal{S}=-\frac{\energy{\Phi}+\energy{\mu}\langle N\rangle-\langle\energy{E}\rangle}{\thermal{T}}.
$$

Rearranging yields $\energy{\Phi}=\langle\energy{E}\rangle-\thermal{T}\thermal{S}-\energy{\mu}\langle N\rangle=\energy{A}-\energy{\mu}\langle N\rangle$. For a homogeneous extensive system the equation of state is $\energy{\Phi}=-\mechanical{P}\mechanical{V}$.

The grand canonical weight for a microstate with energy $\energy{E}$ and particle count $N$ is the Boltzmann factor times $e^{\thermal{\beta}\energy{\mu}N}$. The normalized probability is

$$
P_{\text{state}}(\energy{E},N)
=\frac{e^{\thermal{\beta}(\energy{\mu}N-\energy{E})}}
{\displaystyle\sum_{N'=0}^{\infty}\sum_{\text{states at }N'}
e^{\thermal{\beta}(\energy{\mu}N'-\energy{E}_{\text{state}})}}.
$$

The normalization factor for the grand canonical distribution is

$$
\Xi(\thermal{T},\mechanical{V},\energy{\mu})
=\sum_{N=0}^\infty\sum_{\text{states at }N}
e^{\thermal{\beta}(\energy{\mu}N-\energy{E}_{\text{state}})}
=\sum_{N=0}^\infty e^{\thermal{\beta}\energy{\mu}N}
Z_N(\thermal{\beta},\mechanical{V}).
$$

The second form groups the states at fixed $N$ into the canonical partition function $Z_N$. Thus $\Xi$ is a power series in the fugacity $z=e^{\thermal{\beta}\energy{\mu}}$, with the canonical partition functions as coefficients.

##### Grand canonical ideal gas

The grand canonical density matrix and its normalization are

$$
\hat\rho=\frac{\exp[\thermal{\beta}(\energy{\mu}\hat N-\energy{\hat H})]}{\Xi},
\qquad
\Xi=\operatorname{Tr}\exp[\thermal{\beta}(\energy{\mu}\hat N-\energy{\hat H})].
$$

The mean particle number and the mean energy follow from derivatives at fixed volume:

$$
\langle N\rangle=\frac{1}{\thermal{\beta}}
\left(\frac{\partial\ln\Xi}{\partial\energy{\mu}}\right)_{\beta,V},
\qquad
\langle\energy{E}\rangle=\energy{\mu}\langle N\rangle-
\left(\frac{\partial\ln\Xi}{\partial\thermal{\beta}}\right)_{\mu,V}.
$$

The chemical potential sets the mean count. The grand potential $\energy{\Phi}=-\thermal{\beta}^{-1}\ln\Xi=-\mechanical{P}\mechanical{V}$ gives the equation of state.

To compute $\Xi$ for the ideal gas, choose states of definite $N$, then sum over $N$. The canonical factor for $N$ identical particles in the dilute classical limit is the product of Gaussian momentum integrals and position integrals, divided by $N!$.

$$
\begin{aligned}
Z_N
&=\frac{\mechanical{V}^N}{(2\pi\energy{\hbar})^{3N}N!}
\int d^3\mechanical{\vec p}_1\cdots d^3\mechanical{\vec p}_N\,
e^{-\thermal{\beta}\sum_i\mechanical{p}_i^2/(2\mechanical{m})}\\
&=\frac{\mechanical{V}^N}{N!}
\left(\frac{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3N/2}.
\end{aligned}
$$

Substitute $Z_N$ into $\Xi=\sum_Ne^{\thermal{\beta}\energy{\mu}N}Z_N$. The series has the form $\sum_{N=0}^{\infty}x^N/N!=e^x$, so

$$
\Xi=\exp\left[
e^{\thermal{\beta}\energy{\mu}}\mechanical{V}
\left(\frac{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3/2}
\right].
$$

For the grand canonical classical gas,

$$
\langle N\rangle
=\frac{1}{\thermal{\beta}}\frac{\partial\ln\Xi}{\partial\energy{\mu}}
=e^{\thermal{\beta}\energy{\mu}}\mechanical{V}
\left(\frac{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3/2}.
$$

Solving gives the dimensionless fugacity $z=e^{\thermal{\beta}\energy{\mu}}=(\langle N\rangle/\mechanical{V})\signal{\lambda}_{\mathrm{th}}^3$, with $\signal{\lambda}_{\mathrm{th}}=\sqrt{2\pi\energy{\hbar}^2/(\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})}$. It scales as $(\langle N\rangle/\mechanical{V})\thermal{T}^{-3/2}$ for fixed particle mass. Also, $\ln\Xi=z\mechanical{V}/\signal{\lambda}_{\mathrm{th}}^3=\langle N\rangle$, so $\mechanical{P}\mechanical{V}=\thermal{k}_{\mathrm B}\thermal{T}\ln\Xi=\langle N\rangle\thermal{k}_{\mathrm B}\thermal{T}$. This is the ideal gas law.

##### Estimate

Is a real gas dilute in this sense? Take a density of $10^{17}\;\unit{cm^{-3}}$, a particle with the proton rest energy $\mechanical{m}\signal{c}^2\approx938\;\unit{MeV}$, $\energy{\hbar}\signal{c}\approx1.97\times10^{-11}\;\unit{MeV\,cm}$, and room-temperature $\thermal{k}_{\mathrm B}\thermal{T}\approx0.024\;\unit{eV}$. Multiply numerator and denominator of $\signal{\lambda}_{\mathrm{th}}^2$ by $\signal{c}^2$:

$$
\signal{\lambda}_{\mathrm{th}}^3=
\left[\frac{2\pi(\energy{\hbar}\signal{c})^2}{(\mechanical{m}\signal{c}^2)\thermal{k}_{\mathrm B}\thermal{T}}\right]^{3/2}
\sim10^{-24}\;\unit{cm^3},
\qquad
z\sim10^{-7}\ll1.
$$

Here $\signal{\lambda}_{\mathrm{th}}\approx10^{-8}\;\unit{cm}$, so $z=n\signal{\lambda}_{\mathrm{th}}^3\sim10^{17}\times10^{-24}=10^{-7}$. The wave packets are much smaller than the distance between particles, and the gas is deep in the dilute classical regime. Quantum statistics becomes important only when $z$ approaches one.

##### Bose and Fermi distributions

For noninteracting quantum particles, it is easier to describe a many-particle state by its occupation numbers than by a wavefunction. An occupation number $n_i$ counts the particles in one one-particle state with energy $\energy{E}_i$. For bosons, several particles can occupy the same state. Then $N=\sum_i n_i$ and $\energy{E}=\sum_i n_i\energy{E}_i$. For fermions, the Fermi energy $\energy{E}_{\mathrm F}$ is the highest occupied one-particle energy at zero temperature.

The grand canonical ensemble is the natural tool here. In the canonical ensemble, the constraint $\sum_i n_i=N$ couples all the occupations. In the grand canonical ensemble, $\energy{\mu}$ replaces this constraint, and each one-particle state becomes an independent subsystem.

For bosons, focus on one state and allow $n_i=0,1,2,\ldots$. The grand partition function of that state is a geometric series.

$$
\Xi_i=\sum_{n_i=0}^{\infty}e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)n_i}
=\frac{1}{1-e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}},
$$

which converges for $\energy{\mu}<\energy{E}_i$ at positive temperature.

The mean occupation of one boson state follows from its grand partition function,

$$
\begin{aligned}
\langle n_i\rangle
&=\frac{1}{\thermal{\beta}}\frac{\partial\ln\Xi_i}{\partial\energy{\mu}}
=-\frac{1}{\thermal{\beta}}\frac{\partial}{\partial\energy{\mu}}
\ln[1-e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}]\\
&=\frac{e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}}{1-e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}}
=\frac{1}{e^{\thermal{\beta}(\energy{E}_i-\energy{\mu})}-1}.
\end{aligned}
$$

This is the Bose–Einstein occupation $\langle n(\energy{E})\rangle$ for a state of energy $\energy{E}$. It has the Planck form for zero chemical potential. For the full derivation, see [[06.07.01 Derivation]].

For all states, the exponent $\thermal{\beta}(\energy{\mu}N-\energy{E})=\sum_i\thermal{\beta}(\energy{\mu}-\energy{E}_i)n_i$ is additive. The sums over each $n_i$ are independent, so

$$
\Xi=\prod_i\left[\sum_{n_i=0}^{\infty}e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)n_i}\right]
=\prod_i\frac{1}{1-e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}}.
$$

In the grand canonical expression, $\energy{\mu}$ sets the mean count $\langle N\rangle$, and the actual particle count fluctuates.

At low temperature, take the ground energy $\energy{E}_1=0$. Suppose that most particles occupy the ground state and few occupy excited states. If $\langle n_1\rangle\approx\langle N\rangle$, then

$$
e^{-\thermal{\beta}\energy{\mu}}-1=\frac{1}{\langle n_1\rangle}
\approx\frac{1}{\langle N\rangle},
\qquad
\energy{\mu}\approx-\frac{1}{\thermal{\beta}}
\ln\left(1+\frac{1}{\langle N\rangle}\right)
\approx-\frac{1}{\thermal{\beta}\langle N\rangle}.
$$

Thus the chemical potential approaches zero from below in this ground-state approximation.

For a fixed excited boson state with $\energy{E}$ above the ground energy, $\thermal{\beta}(\energy{E}-\energy{\mu})$ becomes large at low temperature. The occupation then has the Boltzmann form,

$$
\langle n(\energy{E})\rangle
=\frac{1}{e^{\thermal{\beta}(\energy{E}-\energy{\mu})}-1}
\approx e^{-\thermal{\beta}(\energy{E}-\energy{\mu})}.
$$

You can also rearrange the exact formula as

$$
e^{-\thermal{\beta}(\energy{E}-\energy{\mu})}
=\frac{\langle n(\energy{E})\rangle}{1+\langle n(\energy{E})\rangle}.
$$

When $\langle n(\energy{E})\rangle\ll1$, the denominator on the right is close to one, giving the classical dependence $\langle n(\energy{E})\rangle\propto e^{-\thermal{\beta}\energy{E}}$. This can apply to the sparsely occupied excited states while most bosons occupy the ground state.

##### Fermions

Fermi and Dirac introduced the statistics of fermions independently in 1926. Identical fermions have an antisymmetric wavefunction under exchange of their full particle coordinates, including spin when relevant. In spatial notation,

$$
\psi(\mechanical{\vec r}_1,\mechanical{\vec r}_2)
=-\psi(\mechanical{\vec r}_2,\mechanical{\vec r}_1).
$$

If both particles are in the same state at the same place, the wavefunction must equal its own negative, so it is zero. This is the Pauli exclusion principle: a one-particle state has $n_i=0$ or $1$. The totals remain $N=\sum_i n_i$ and $\energy{E}=\sum_i n_i\energy{E}_i$. The grand partition function for state $i$ now has only two terms,

$$
\Xi_i=\sum_{n_i=0}^{1}e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)n_i}
=1+e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}.
$$

The mean fermion occupation is the probability that the state is occupied,

$$
\langle n_i\rangle=\sum_{n_i=0}^1n_iP(n_i)
=\frac{e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}}{1+e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}}
=\frac{1}{e^{\thermal{\beta}(\energy{E}_i-\energy{\mu})}+1}.
$$

For the full derivation, see [[06.06.01 Derivation]]. The unified form $\langle n(\energy{E})\rangle=[e^{\thermal{\beta}(\energy{E}-\energy{\mu})}\pm1]^{-1}$ takes $+1$ for fermions and $-1$ for bosons. A memory aid: the boson occupation can diverge, as $\energy{E}\to\energy{\mu}$, because the minus sign makes the denominator zero. This divergence is the origin of Bose–Einstein condensation. The fermion occupation can never exceed one.

For the full ideal Fermi system,

$$
\Xi_{\mathrm F}=\prod_i(1+e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}),\qquad
\ln\Xi_{\mathrm F}=\sum_i\ln(1+e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}).
$$

At zero temperature the occupation is a step, with states below the Fermi energy filled and states above it empty. The chemical potential tends to the Fermi energy in the continuum limit. At finite temperature the step is rounded.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Fermi occupation at zero and finite temperature.png|**Fig. 8** The zero-temperature step is rounded over an energy range around the chemical potential at finite temperature.]]

##### Quantum statistics review

For bosons, the many-particle wavefunction is symmetric under exchange. The occupations are $n_i=0,1,2,\ldots$, and several particles can share an energy level. The mean occupation is $[e^{\thermal{\beta}(\energy{E}-\energy{\mu})}-1]^{-1}$. The full partition function is the product of the geometric series, $\Xi_{\mathrm B}=\prod_i[1-e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}]^{-1}$.

For fermions, the mean occupation is $[e^{\thermal{\beta}(\energy{E}-\energy{\mu})}+1]^{-1}$, and the grand partition function is the product $\Xi_{\mathrm F}=\prod_i[1+e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}]$. Each factor has two terms. At low temperature, the Fermi curve has an edge near $\energy{E}\approx\energy{\mu}\approx\energy{E}_{\mathrm F}$, and the Bose curve is concentrated at the lowest energies.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Comparison of Bose and Fermi occupations.png|**Fig. 9** The low-temperature Fermi curve has an occupation plateau, while the Bose curve rises sharply near the ground-state energy.]]

All three distributions depend on energy only through $x=\thermal{\beta}(\energy{E}-\energy{\mu})$. Fig. 9a compares them on the same axis. For $x\gg1$, all three agree, because $e^{x}\pm1\approx e^{x}$: sparsely occupied states behave classically. Near $x=0$ and below, they differ strongly.

```graph
bounds: [-3.6, 2.85, 5.4, -0.42]
height: 430
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-3.2, 0], [5.2, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [0, 2.7]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[-3, 1], [5, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#aaaaaa', strokeWidth: 1, dash: 2}},
  {type: functiongraph, def: [f:exp(-x), -0.9, 5], att: {strokeColor: '#666666', strokeWidth: 2.5, dash: 2}},
  {type: functiongraph, def: [f:1/(exp(x)+1), -3, 5], att: {strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: functiongraph, def: [f:1/(exp(x)-1), 0.34, 5], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: text, def: [0.42, 2.45, 'Bose–Einstein 1/(eˣ − 1)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [-0.75, 2.45, 'Boltzmann e⁻ˣ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', strokeColor: '#666666'}},
  {type: text, def: [-2.9, 0.6, 'Fermi–Dirac 1/(eˣ + 1)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [2.3, 0.45, 'all three agree for x ≫ 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#444444'}},
  {type: text, def: [-2, -0.17, '−2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.17, '2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4, -0.17, '4'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0, -0.17, '0'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.07, 1.06, '1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.07, 2, '2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.4, -0.33, 'x = β(E − μ)'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.1, 2.72, '⟨n⟩'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 9a** Mean occupation of one state as a function of $x=\thermal{\beta}(\energy{E}-\energy{\mu})$: Fermi–Dirac (blue) never exceeds one and equals $1/2$ at $\energy{E}=\energy{\mu}$; Bose–Einstein (red) exists only for $\energy{E}>\energy{\mu}$ and diverges as $x\to0^+$; the classical Boltzmann factor (dashed gray) lies between them for $x>0$. For $x\gtrsim3$, the three curves agree.

##### Exchange symmetry

Why are there only two types of statistics? For identical particles, interchanging the labels leaves the Hamiltonian invariant. If $\energy{\hat H}(1,2)\psi(1,2)=\energy{E}\psi(1,2)$, then the exchanged function $\psi(2,1)$ also solves the eigenvalue equation at $\energy{E}$. Choose a state with definite exchange symmetry and write $\psi(1,2)=\lambda\psi(2,1)$, where $\lambda=e^{i\alpha}$. Exchanging twice gives $\lambda^2=1$, so $\lambda=+1$ for a symmetric state or $\lambda=-1$ for an antisymmetric state. Symmetric states give Bose–Einstein statistics, and antisymmetric states give Fermi–Dirac statistics. For more detail, see [[06.01.02 Consequences for the Wavefunction]].

Which sign applies to which particle? Bosons have integer spin, and fermions have half-integer spin. This is the spin–statistics theorem, which Pauli proved in relativistic quantum field theory and published in 1940 (Phys. Rev. 58, 716).

##### Gases with interactions or internal degrees of freedom

There are two extensions of the ideal gas. One adds pair interactions $\energy{V}_{ij}(\mechanical{\vec x}_i-\mechanical{\vec x}_j)\ne0$. The other adds internal degrees of freedom, illustrated by a rotating diatomic molecule. For a single molecule with total mass $\mechanical{M}=\sum_i\mechanical{m}_i$ and center-of-mass momentum $\mechanical{\vec p}$,

$$
\energy{H}=\frac{\mechanical{p}^2}{2\mechanical{M}}+\energy{H}_{\mathrm{int}}.
$$

##### Canonical examples from the same lecture

These examples belong to the canonical ensemble. For the full treatment, see [[Classical canonical gases and spin magnetization]].

**Quantum rotor.** For one quantum rotor the level of index $\ell$ has degeneracy $2\ell+1$, so

$$
Z_1(\thermal{\beta})=\sum_{\ell=0}^{\infty}(2\ell+1)
\exp\left[-\thermal{\beta}\frac{\energy{\hbar}^2\ell(\ell+1)}{2\mechanical{I}}\right].
$$

**Exercise.** At low temperature, keep the first few levels: $Z_1\approx1+3e^{-\thermal{\beta}\energy{\hbar}^2/\mechanical{I}}$. At high temperature, approximate the sum by an integral over $\ell$. With $a=\thermal{\beta}\energy{\hbar}^2/(2\mechanical{I})$, the integral $\int_0^\infty(2\ell+1)e^{-a\ell(\ell+1)}\,d\ell=1/a$ gives $Z_1\approx2\mechanical{I}\thermal{k}_{\mathrm B}\thermal{T}/\energy{\hbar}^2$. Pathria gives the corrections. For $N$ independent rotors, the partition function is $Z_1^N$. The virial theorem also applies to two-body potentials $\energy{V}_{ij}(|\mechanical{\vec x}_i-\mechanical{\vec x}_j|)$, where it leads to the van der Waals equation.

**Quantum spins.** For $N$ spin-$1/2$ particles in a field $\magnetic{B}$, the energy is $\energy{E}=-\magnetic{\mu}\magnetic{B}(n_\uparrow-n_\downarrow)$. (Some texts write the field as $H$. This note writes $\magnetic{B}$ to avoid a clash with the Hamiltonian $\energy{H}$.) The two orientations give $\ln Z_N=N\ln[2\cosh(\thermal{\beta}\magnetic{\mu}\magnetic{B})]$ and

$$
\langle\energy{E}\rangle=-N\magnetic{\mu}\magnetic{B}\tanh(\thermal{\beta}\magnetic{\mu}\magnetic{B}),
\qquad
\frac{\magnetic{M}_z}{N}=\magnetic{\mu}\tanh(\thermal{\beta}\magnetic{\mu}\magnetic{B}).
$$

The relative standard deviation of the energy is again of order $1/\sqrt N$. For the full derivation, see [[Classical canonical gases and spin magnetization#Quantum spins|Quantum spins]].

The susceptibility is the field derivative of the total moment, $\magnetic{\chi}=\partial\magnetic{M}_z/\partial\magnetic{B}=N\magnetic{\mu}^2/[\thermal{k}_{\mathrm B}\thermal{T}\cosh^2(\thermal{\beta}\magnetic{\mu}\magnetic{B})]$. At zero field, it becomes the Curie law $\magnetic{\chi}=N\magnetic{\mu}^2/(\thermal{k}_{\mathrm B}\thermal{T})$.

With $x=\thermal{\beta}\magnetic{\mu}\magnetic{B}$, the free energy and entropy are

$$
\begin{aligned}
\energy{A}&=-N\thermal{k}_{\mathrm B}\thermal{T}\ln(2\cosh x),\\
\thermal{S}
&=\frac{\langle\energy{E}\rangle-\energy{A}}{\thermal{T}}
=N\thermal{k}_{\mathrm B}\bigl[\ln(2\cosh x)-x\tanh x\bigr].
\end{aligned}
$$

At fixed positive field and low temperature, $\thermal{S}\sim N\thermal{k}_{\mathrm B}(2x+1)e^{-2x}$. It tends to zero as all spins align in the unique ground state. At high temperature, $\thermal{S}\to N\thermal{k}_{\mathrm B}\ln 2$, because each spin has two equally probable states. Between these limits, $\thermal{S}/(N\thermal{k}_{\mathrm B})$ rises monotonically from zero toward $\ln 2$.

## Source

Kyle Kabasares, *Thermodynamics and Statistical Mechanics (Chem 232A - Physics 214A, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial mass of a particle. |
| $\energy{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\psi$ | — | Wavefunction | Quantum state amplitude with units that depend on the representation. |
| $\energy{\hat H}$ | $\unit{J}$ | Hamiltonian | Energy operator that determines quantum time evolution. |
| $N$ | 1 | Particle count | Number of atoms or molecules. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates absolute temperature to a microscopic energy scale. |
| $\thermal{T}$ | $\unit{K}$ | Absolute temperature | Temperature of the system or reservoir. |
| $\thermal{S}$ | $\unit{J\,K^{-1}}$ | Entropy | State function whose change along a reversible path is the integral of reversible heat divided by temperature. |
| $\mechanical{\vec r}$, $\mechanical{\vec x}$ | $\unit{m}$ | Position | Spatial position on a particle trajectory. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Particle momentum or center-of-mass momentum of a molecule. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Force per unit area in the equation of state. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Classical energy function of a molecule. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $Z$ | 1 | Partition function | Sum of the Boltzmann weights of the accessible states. |
| $n_i$ | 1 | Occupation number | Number of particles in a given energy level. |
| $\energy{\mu}$ | $\unit{J}$ per particle | Chemical potential | Intensive energy variable conjugate to particle number. |
| $\Omega$ | 1 | Multiplicity | Number of accessible microstates of a subsystem or the bath. |
| $\signal{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Constant in the rest energy and in the thermal-wavelength estimate. |
| $\signal{\lambda}_{\mathrm{th}}$ | $\unit{m}$ | Thermal de Broglie wavelength | Wavelength scale for a particle of the given mass at the absolute temperature. |
| $\hat\rho$ | 1 | Density matrix | Quantum statistical state with trace equal to one. |
| $\energy{V}_{ij}$ | $\unit{J}$ | Pair potential energy | Contribution to the Hamiltonian from the interaction of particles $i$ and $j$. |
| $\magnetic{\mu}$, $\magnetic{\vec\mu}$ | $\unit{J\,T^{-1}}$ | Magnetic dipole moment | Moment of an individual spin. |
| $\magnetic{B}$ | $\unit{T}$ | Applied magnetic field | Field in the dipole energy. |
| $\magnetic{M}$, $\magnetic{M}_z$ | $\unit{J\,T^{-1}}$ | Total moment along the field | Sum of the mean field-aligned moment components. |
| $\magnetic{\chi}$ | $\unit{J\,T^{-2}}$ in this convention | Magnetic susceptibility | Response of the total moment to a change in the applied field. |
| $\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | Rotational inertia determining the spacing of rotor levels. |
| $\Xi$ | 1 | Grand partition function | Normalizes the weights over energy states and particle numbers. |
| $\energy{\Phi}$ | $\unit{J}$ | Grand potential | Legendre transform of Helmholtz free energy with respect to particle number. |
| $\hat N$ | 1 | Number operator | Operator whose eigenvalue is the particle count in a number state. |
| $z$ | 1 | Fugacity | Exponential of the chemical potential divided by the thermal energy. |
| $\energy{E}_{\mathrm F}$ | $\unit{J}$ or $\unit{eV}$ | Fermi energy | Zero-temperature energy at the edge of the filled one-particle states. |
| $\mechanical{M}$ | $\unit{kg}$ | Molecular mass | Sum of the constituent particle masses. |
| $\energy{H}_{\mathrm{int}}$ | $\unit{J}$ | Internal Hamiltonian | Energy of the molecular degrees of freedom after separating center-of-mass motion. |
| $\alpha$ | $\unit{rad}$ | Exchange phase | Phase of the factor $\lambda=e^{i\alpha}$ under particle exchange. |
| $\energy{E}_1$, $\energy{E}_b$, $\energy{E}_i$ | $\unit{J}$ | Energies | Energies of the small system and the bath, and one-particle energies. |
| $N_1$, $N_b$ | 1 | Particle numbers | Particle numbers of the small system and of the bath. |
| $Z_1$, $Z_N$ | 1 | Canonical partition functions | Partition functions of one rotor or of $N$ particles. |
| $\Xi_i$, $\Xi_{\mathrm F}$, $\Xi_{\mathrm B}$ | 1 | Grand partition functions of states | Grand partition function of one one-particle state, and of the full Fermi or Bose system. |
| $x$ | 1 | Reduced energy | Energy above the chemical potential divided by the thermal energy, or $\thermal{\beta}\magnetic{\mu}\magnetic{B}$ for the spins. |

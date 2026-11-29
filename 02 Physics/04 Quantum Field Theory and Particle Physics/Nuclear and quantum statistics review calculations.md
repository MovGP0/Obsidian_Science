---
title: "Review calculations: nuclei, angular momentum, statistics, and wells"
---

> [!TLDR]
> Work through mixed modern-physics review problems on nuclear structure and decay, orbital angular momentum, quantum statistics, potential wells, and hydrogen radial probabilities.

These worked problems come from the review sessions of one modern-physics course. They are grouped by topic. Each section gives the physical idea first and then the calculation. Several topics have their own, more complete notes, which are linked in the sections.

## Nuclear physics basics

### Nuclear physics review

The mass number $A$ counts nucleons and satisfies $A=Z+N$. The atomic number $Z$ counts protons and determines the element. Changing neutron number $N$ at fixed $Z$ gives another isotope. Nuclides are labeled $\,{}_Z^AX$. One femtometer is $10^{-15}\,\unit{m}$.

The unified atomic mass unit in the notes is $1\,\unit{u}=1.660540\times10^{-27}\,\unit{kg}\simeq931.5\,\unit{MeV}/c^2$. The listed masses are

$$
\mechanical{m}_p=1.007276\,\unit{u},\qquad
\mechanical{m}_n=1.008664\,\unit{u},\qquad
\mechanical{m}_e=0.0005485799\,\unit{u}.
$$

Radioactive nuclei decay at random. An alpha particle is a helium nucleus $\,{}_2^4\mathrm{He}^{2+}$ with no electrons.

$$
\,{}_Z^AX\to\,{}_{Z-2}^{A-4}Y+\,{}_2^4\mathrm{He},
\qquad
\,{}_{92}^{238}\mathrm U\to\,{}_{90}^{234}\mathrm{Th}+\,{}_2^4\mathrm{He}.
$$

A free neutron is unstable and undergoes beta decay into a proton, electron, and electron antineutrino. The abbreviated line on this page shows the proton and electron.

## Orbital angular momentum

### Orbital angular momentum direction

Quantum mechanics fixes the length of $\mechanical{\vec L}$ and one component, but not the direction completely. The vector therefore lies on a cone around the $z$-axis, and it can never point exactly along $z$.

For $\ell=4$, $m_\ell=0,\pm1,\pm2,\pm3,\pm4$ and $\mechanical{L}_z=m_\ell\hbar$. The magnitude is $\sqrt{\ell(\ell+1)}\,\hbar=\sqrt{20}\,\hbar$ and its square is $\mechanical{L}_x^2+\mechanical{L}_y^2+\mechanical{L}_z^2$. The vector model gives $\cos\theta=\mechanical{L}_z/\lvert\mechanical{\vec L}\rvert$. The minimum angle to positive $z$ occurs for $m_\ell=\ell$ and is $\arccos(4/\sqrt{20})=26.6^\circ$. For $\ell=2$, the magnitude is $\sqrt6\,\hbar$ and the minimum angle is $\arccos(2/\sqrt6)=35.3^\circ$. The minimum angle decreases as $\ell$ increases, which is the approach to the classical limit.

![[Kyle Kabasares - Modern Physics - Angular momentum direction review.png|**Fig. 68** Projection $L_z$ and the angle between the orbital angular momentum and the $z$-axis.]]

### Transverse components for ℓ = 2

**10.4 review.** For $\ell=2$, $\mechanical{L}^{\,2}=6\hbar^2$ and $\mechanical{L}_z^2=m_\ell^2\hbar^2$. The possible values of $\lvert m_\ell\rvert$ are $0,1,2$. The transverse part is $\mechanical{L}_x^2+\mechanical{L}_y^2=\mechanical{L}^{\,2}-\mechanical{L}_z^2$.

- The minimum of $\mechanical{L}_x^2+\mechanical{L}_y^2$ occurs at $\lvert m_\ell\rvert=2$ and equals $6\hbar^2-4\hbar^2=2\hbar^2$.
- The maximum occurs at $m_\ell=0$ and equals $6\hbar^2$.
- At $\lvert m_\ell\rvert=1$, it equals $5\hbar^2$.
- The principal quantum number must be at least 3, because $\ell\le n-1$.

## Statistical physics

### Statistical physics review

Maxwell–Boltzmann statistics is the classical case. Bose–Einstein and Fermi–Dirac are the quantum cases. For a classical ideal gas of particles of the same type treated as distinguishable, the Maxwell–Boltzmann distribution uses $f_{\mathrm{MB}}=C_{\mathrm{MB}}e^{-\energy{E}/(k_B\thermal{T})}$, with the exponential as the Boltzmann factor.

Bose–Einstein statistics applies to identical, indistinguishable particles with integer spin, including helium-4 atoms and photons. Its occupation factor is $f_{\mathrm{BE}}=[B_{\mathrm{BE}}e^{\energy{E}/(k_B\thermal{T})}-1]^{-1}$. Fermi–Dirac statistics applies to identical, indistinguishable particles with half-integer spin, such as the free electrons in a conductor. Its occupation factor is $f_{\mathrm{FD}}=[B_{\mathrm{FD}}e^{\energy{E}/(k_B\thermal{T})}+1]^{-1}$. The exponents use the same positive sign as the corrected expressions on [[Statistical populations and quantum counting problems#Statistical physics|the section on Statistical physics]].

![[Kyle Kabasares - Modern Physics - Comparing statistical distributions.png|**Fig. 69** Comparison of Bose–Einstein, Maxwell–Boltzmann, and Fermi–Dirac occupation factors on an energy scale marked in steps of $k_BT$.]]

Write the normalization factors as $B=e^{-\energy{\mu}/(k_B\thermal{T})}$, with the chemical potential $\energy{\mu}$. Then all three factors depend only on $x=(\energy{E}-\energy{\mu})/(k_B\thermal{T})$:

$$
f_{\mathrm{BE}}=\frac1{e^x-1},\qquad f_{\mathrm{MB}}=e^{-x},\qquad f_{\mathrm{FD}}=\frac1{e^x+1}.
$$

For $x\gg1$ the $\pm1$ is negligible and both quantum factors become the classical factor. For small $x$ they differ strongly: the Bose–Einstein factor grows without limit as $x\to0^+$ (bosons collect in the same state), and the Fermi–Dirac factor can never exceed 1 (exclusion principle). Fig. 69a shows these factors.

```graph
bounds: [-3.6, 2.45, 5.4, -0.35]
height: 360
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:1/(exp(x)-1), 0.37, 5], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:exp(-x), -0.79, 5], att: {strokeColor: '#555555', strokeWidth: 3, dash: 2}},
  {type: functiongraph, def: [f:1/(exp(x)+1), -3, 5], att: {strokeColor: '#d62828', strokeWidth: 3}},
  {type: text, def: [0.55, 2.0, 'Bose–Einstein'], att: {fixed: true, fontSize: 14, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.75, 2.3, 'Maxwell–Boltzmann'], att: {fixed: true, fontSize: 14, color: '#555555', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-2.9, 1.1, 'Fermi–Dirac'], att: {fixed: true, fontSize: 14, color: '#d62828', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.6, -0.22, '(E − μ)/kT'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, 2.32, 'f'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 69a** Occupation factors as functions of $(\energy{E}-\energy{\mu})/(k_B\thermal{T})$, computed from the formulas above. The Bose–Einstein factor (blue) diverges as the energy approaches $\energy{\mu}$ from above. The Fermi–Dirac factor (red) stays below 1 and equals $1/2$ at $\energy{E}=\energy{\mu}$. All three curves merge with the Maxwell–Boltzmann factor (dashed) for $\energy{E}-\energy{\mu}\gg k_B\thermal{T}$.

The density of states $g(E)$ is the number of available states per unit energy. The particle count between $E$ and $E+dE$ is $n(E)\,dE$. In each of the three cases $n(E)=g(E)f(E)$, using the corresponding occupation factor.

### Maxwell–Boltzmann population example

The hydrogen ground level $1s$ has two spin states, so $g(E_1)=2$. The first excited level has one $2s$ and three $2p$ orbitals, each with two spin states, so $g(E_2)=8$. With the positive excitation energy $\energy{E}_2-\energy{E}_1=10.2\,\unit{eV}$, the population ratio at $293\,\unit{K}$ is

$$
\frac{n(E_2)}{n(E_1)}
=4e^{-(\energy{E}_2-\energy{E}_1)/(k_B\thermal{T})}
=4\exp\left[-\frac{10.2\,\unit{eV}}
{(8.617\times10^{-5}\,\unit{eV/K})(293\,\unit{K})}\right]
=4e^{-404}\approx1.4\times10^{-175}.
$$

The thermal energy at room temperature is only $k_B\thermal{T}\approx0.025\,\unit{eV}$, which is about $1/400$ of the excitation energy. Thus practically no hydrogen atom is in the first excited level at room temperature. The degeneracy factor 4 cannot compensate for the Boltzmann factor.

### Homework 13.1 — Speed-weighted distribution

This exercise explicitly weights the ordinary speed distribution $f(v)\propto v^2e^{-mv^2/(2k_BT)}$ by $v$. Faster molecules cross a surface more often, so this weighting describes, for example, molecules that leave a small hole in a container. The resulting density is $F(v)=C_Fv^3e^{-\kappa v^2}$ with $\kappa=\mechanical{m}/(2k_B\thermal{T})$. Normalization gives $C_F=[\int_0^\infty v^3e^{-\kappa v^2}\,dv]^{-1}$.

$$
\langle\energy{K}\rangle
=\frac{\mechanical{m}}{2}\frac{I_5}{I_3},
\qquad
I_j=\int_0^\infty v^j e^{-\kappa v^2}\,dv.
$$

The integrals are $I_5=\kappa^{-3}$ and $I_3=\tfrac12\kappa^{-2}$, giving $I_5/I_3=2/\kappa$. Therefore

$$
\langle\energy{K}\rangle=\frac{\mechanical{m}}{2}\cdot\frac{2}{\kappa}=\frac{\mechanical{m}}{\kappa}=2k_B\thermal{T}.
$$

This is larger than the mean $\tfrac32k_B\thermal{T}$ of the ordinary Maxwell distribution, because the extra factor $v$ gives more weight to fast molecules.

**13.1, continued.** The pressure of the gas is $\thermal{P}=(2/3)N_{\mathrm{tot}}\langle\energy{E}\rangle/\mechanical{V}$. To compute mean energy per particle using $n(E)=g(E)f(E)$, integrate $E\,g(E)f(E)$ over the energies and divide by $N_{\mathrm{tot}}$, or use a density already normalized to one.

### Bosons in the lowest mode

**8-33.** Photons are bosons, so any number can occupy the same lowest mode. The notebook uses this fact to compare the available many-particle configurations with a gas subject to exclusion.

### Einstein heat capacity

**8-29.** The Einstein-model molar heat capacity, for oscillators of frequency $\signal{\nu}$, is

$$
\thermal{C}_V=\frac{d\energy{U}}{d\thermal{T}}
=3N_Ak_B\left(\frac{h\signal{\nu}}{k_B\thermal{T}}\right)^2
\frac{e^{h\signal{\nu}/(k_B\thermal{T})}}{(e^{h\signal{\nu}/(k_B\thermal{T})}-1)^2}.
$$

As $\thermal{T}\to\infty$, $x=h\signal{\nu}/(k_B\thermal{T})\to0$ and $e^x-1\simeq x$. The limiting value is $3N_Ak_B=3R$, the classical Dulong–Petit value.

## Potential wells and normalization

### Fourth state of a finite well

**6-23 review.** For the fourth bound state of a finite well, the wave function has three interior nodes. The $n$-th bound state has $n-1$ nodes.

![[Kyle Kabasares - Modern Physics - Fourth state wave function review.png|**Fig. 70** Fourth bound-state wave function and schematic probability density. The squared modulus vanishes at all three wave function nodes.]]

### Midterm 2 — Problem 1

The well has potential $\energy{V}_2$ to the left of $x=0$, zero between $0$ and $a$, $\energy{V}_1$ between $a$ and $L$, and an infinite wall at $L$. The sketches show $0<\energy{E}_2<\energy{V}_1$ for $n=2$, and $\energy{V}_1<\energy{E}_3<\energy{V}_2$ for $n=3$. The second state has one interior node and the third has two. At a finite wall in a forbidden region the tail decays exponentially.

![[Kyle Kabasares - Modern Physics - Midterm stepped well states.png|**Fig. 71** Second and third states in a stepped well with one infinite wall.]]

When potential energy rises, kinetic energy falls. In an allowed region the de Broglie wavelength $h/\mechanical{p}$ increases as momentum falls. The handwritten line uses $hc/\lambda$, which is the photon energy relation.

What is the physical significance of normalization? The total probability of finding the particle somewhere is 100 percent. Normalizing $\psi$ scales its squared modulus so its integral over all space is one.

## Hydrogen radial probability

For $n=2$, $\ell=1$, $m_\ell=-1$, the radial function is

$$
R_{21}(r)=\frac1{\sqrt3}\left(\frac{Z}{2a_0}\right)^{3/2}
\left(\frac{Zr}{a_0}\right)e^{-Zr/(2a_0)}.
$$

Use $P(r)=r^2\lvert R_{21}(r)\rvert^2$ and integrate from $a_0$ to $2a_0$. The factor $r^2$ comes from the volume $4\pi r^2\,dr$ of a thin spherical shell; the angular part is normalized separately. For hydrogen, $Z=1$, so

$$
\Pr(a_0\le r\le2a_0)=\frac{1}{24a_0^5}\int_{a_0}^{2a_0}r^4e^{-r/a_0}\,dr.
$$

The boxed line in the notebook changes the limits to $0$ and $\infty$ and retains the unsquared exponential. The expression above follows the requested interval and squared radial function.

With $u=r/a_0$, the antiderivative is $\int u^4e^{-u}\,du=-e^{-u}(u^4+4u^3+12u^2+24u+24)$. Thus

$$
\Pr(a_0\le r\le2a_0)=\frac1{24}\left(\frac{65}{e}-\frac{168}{e^2}\right)\approx0.049.
$$

As a check, the same antiderivative from $0$ to $\infty$ gives $24/24=1$, so $P(r)$ is normalized. The probability is small because the $2p$ density peaks at $r=4a_0$, which is the Bohr-model radius $n^2a_0$ for $n=2$. Fig. 71a shows the density and the interval.

```graph
bounds: [-1.2, 0.235, 12.6, -0.035]
height: 340
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[1, 0], [1, 0.0153], [1.1, 0.0203], [1.2, 0.026], [1.3, 0.0324], [1.4, 0.0395], [1.5, 0.0471], [1.6, 0.0551], [1.7, 0.0636], [1.8, 0.0723], [1.9, 0.0812], [2, 0.0902], [2, 0]], att: {fillColor: '#2455e6', fillOpacity: 0.35, borders: {strokeColor: '#2455e6', strokeWidth: 1}, vertices: {visible: false}, fixed: true}},
  {type: functiongraph, def: [f:x**4*exp(-x)/24, 0, 12], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[4, 0], [4, 0.1954]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: text, def: [4.2, 0.205, 'maximum at r = 4a₀'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.3, 0.13, 'area ≈ 0.049'], att: {fixed: true, fontSize: 14, color: '#2455e6', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: line, def: [[1.3, 0.122], [1.55, 0.04]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [11.5, -0.022, 'r / a₀'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.25, 0.225, 'a₀ P(r)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 71a** Radial probability density of the hydrogen $2p$ state, $P(r)=r^4e^{-r/a_0}/(24a_0^5)$, multiplied by $a_0$ and plotted against $r/a_0$. The shaded area between $a_0$ and $2a_0$ is the probability $0.049$. The density has its maximum at $r=4a_0$.

## Nuclear decay and binding

### Beta decay and electron capture review

| Process | Nuclear change | Decay energy from neutral atomic masses |
| --- | --- | --- |
| $\beta^-$ | $\,{}_Z^AX\to\,{}_{Z+1}^AD+e^-+\bar\nu_e$ | $[\mechanical{M}(X)-\mechanical{M}(D)]c^2$ |
| $\beta^+$ | $\,{}_Z^AX\to\,{}_{Z-1}^AD+e^++\nu_e$ | $[\mechanical{M}(X)-\mechanical{M}(D)-2\mechanical{m}_e]c^2$ |
| Electron capture | $\,{}_Z^AX+e^-\to\,{}_{Z-1}^AD+\nu_e$ | $[\mechanical{M}(X)-\mechanical{M}(D)]c^2$ |

The nucleon changes are $n\to p+e^-+\bar\nu_e$, $p\to n+e^++\nu_e$ inside a suitable parent nucleus, and $p+e^-\to n+\nu_e$. The review page draws an antineutrino in some of the last two lines. Both of those processes emit an electron neutrino, as on [[Nuclear mass, decay channels, and dating problems#Beta decay, electron capture, and gamma decay|the section on Beta decay, electron capture, and gamma decay]].

The neutral-atom masses already contain the atomic electrons. For $\beta^-$ decay and electron capture these electrons balance, so no electron mass appears. For $\beta^+$ decay the daughter atom has one electron too many and a positron is emitted, so $2\mechanical{m}_e$ must be subtracted.

### Problem 11-33 — Beryllium-8

The sign of binding energy determines stability with respect to the specified channel. For $\,{}^8\mathrm{Be}$ relative to free nucleons,

$$
\energy{B}=[4(1.008665)+4(1.007825)-8.005305](931.5\,\unit{MeV})
=+56.5\,\unit{MeV}.
$$

For breakup into two $\,{}^4\mathrm{He}$ nuclei, the binding energy in the products-minus-parent convention is

$$
\energy{B}_{2\alpha}=[2(4.002603)-8.005305](931.5\,\unit{MeV})
=-0.0922\,\unit{MeV}.
$$

The two-alpha decay is energetically allowed. Thus $\,{}^8\mathrm{Be}$ is bound with respect to free nucleons but unbound with respect to two alpha particles. The same problem appears in [[Nuclear mass, decay channels, and dating problems]] and [[Nuclear binding and radioactive decay]].

### Problem 11-35 — Forces and energies across a carbon nucleus

The radius model gives $\mechanical{R}(\,{}^{12}\mathrm C)=(1.2\,\unit{fm})12^{1/3}=2.74\,\unit{fm}$, so the diameter is $d=5.48\,\unit{fm}$. The sketch places two protons across the diameter.

![[Kyle Kabasares - Modern Physics - Protons across a carbon nucleus.png|**Fig. 72** Two protons separated by the estimated carbon-12 nuclear diameter.]]

The handwritten gravitational force magnitude is $\mechanical{F}_G=G\mechanical{m}_p^{\,2}/d^2=6.19\times10^{-36}\,\unit{N}$. The Coulomb force is $\electric{F}_C=k_e\electric{e}^{\,2}/d^2$. The page gives $9.65\,\unit{N}$. Using the displayed $d$ and constants gives approximately $7.7\,\unit{N}$.

The gravitational potential energy magnitude is $G\mechanical{m}_p^{\,2}/d\simeq3.4\times10^{-50}\,\unit{J}=2.1\times10^{-37}\,\unit{MeV}$. The repulsive electric potential energy is $k_e\electric{e}^{\,2}/d=4.2\times10^{-14}\,\unit{J}\simeq0.26\,\unit{MeV}$. The notebook compares the latter with a nuclear potential depth of $50\,\unit{MeV}$ over about $3\,\unit{fm}$ and gives a ratio of about 192.

The ratio of the two forces does not depend on $d$: $\electric{F}_C/\mechanical{F}_G=k_e\electric{e}^{\,2}/(G\mechanical{m}_p^{\,2})\approx1.2\times10^{36}$. Gravity is negligible inside a nucleus. A strong attractive force is necessary to hold the protons together against the Coulomb repulsion.

### Problem 11-36 — Mass scale from interaction range

A force carried by a particle of mass $\mechanical{m}$ has a range of about its reduced Compton wavelength. The energy–time uncertainty relation allows a virtual particle of rest energy $\mechanical{m}c^2$ to exist for a time $\hbar/(\mechanical{m}c^2)$, and it travels at most $c$ times this time. For an assumed strong-force range $\mechanical{R}=5\,\unit{fm}$, use $\mechanical{R}=\hbar/(\mechanical{m}c)$.

$$
\mechanical{m}=\frac{\hbar}{\mechanical{R}c}
=\frac{1.05\times10^{-34}\,\unit{J\,s}}
{(5\times10^{-15}\,\unit{m})(2.99\times10^8\,\unit{m/s})}
=7.02\times10^{-29}\,\unit{kg}.
$$

The units reduce as $\unit{J\,s^2/m^2}=\unit{kg}$. The mass is about $77$ electron masses, or $39.3\,\unit{MeV}/c^2$ using $\mechanical{m}_ec^2=510.99\,\unit{keV}$.

## Source

Kyle Kabasares, *Modern Physics (Physics 10, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $A$ | $1$ | Mass number | Number of nucleons in a nucleus, $A=Z+N$. |
| $Z$ | $1$ | Atomic number | Number of protons in a nucleus. |
| $N$ | $1$ | Neutron number | Number of neutrons in a nucleus. |
| $N_{\mathrm{tot}}$ | $1$ | Particle number | Number of gas particles in the volume. |
| $\mechanical{m}_p$, $\mechanical{m}_n$, $\mechanical{m}_e$ | $\unit{u}$ | Particle masses | Rest masses of the proton, neutron, and electron. |
| $\mechanical{M}$ | $\unit{u}$ | Neutral atomic mass | Mass of the neutral parent or daughter atom. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of a gas particle, or mass of the particle that sets the force range. |
| $\mechanical{L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Magnitude and $z$-component of the orbital angular momentum. |
| $m_\ell$ | $1$ | Magnetic quantum number | Sets $\mechanical{L}_z=m_\ell\hbar$. |
| $\hbar$, $h$ | $\unit{J\,s}$ | Reduced and ordinary Planck constants | Set the angular-momentum quantum and relate the energy of one quantum to its frequency. |
| $c$ | $\unit{m/s}$ | Speed of light | Converts mass to rest energy. |
| $\energy{E}$ | $\unit{J}$ | Energy | Energy of a particle or level. |
| $\energy{\mu}$ | $\unit{J}$ | Chemical potential | Energy reference of the occupation factors, $B=e^{-\energy{\mu}/(k_B\thermal{T})}$. |
| $\thermal{T}$ | $\unit{K}$ | Absolute temperature | Temperature of the gas or solid. |
| $k_B$ | $\unit{J/K}$ | Boltzmann constant | Converts temperature into energy. |
| $f$ | $1$ | Occupation factor | Mean occupation of a state at energy $E$. |
| $C_{\mathrm{MB}}$, $B_{\mathrm{BE}}$, $B_{\mathrm{FD}}$ | $1$ | Normalization factors | Constants in the occupation factors. |
| $g(E)$ | $\unit{J^{-1}}$ | Density of states | Number of available states per unit energy. For a discrete level, it is the degeneracy. |
| $n(E)$ | $\unit{J^{-1}}$ | Particle energy distribution | Number of particles per unit energy. |
| $v$ | $\unit{m/s}$ | Speed | Speed of a gas molecule. |
| $F(v)$ | $\unit{s/m}$ | Speed-weighted density | Normalized speed density weighted by $v$. |
| $C_F$ | $\unit{s^4/m^4}$ | Normalization constant | Normalizes $F(v)$. |
| $\kappa$ | $\unit{s^2/m^2}$ | Exponent coefficient | $\kappa=\mechanical{m}/(2k_B\thermal{T})$ in the speed distribution. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | Kinetic energy of a gas particle. |
| $\thermal{P}$ | $\unit{Pa}$ | Pressure | Pressure of the ideal gas. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Volume of the gas. |
| $\signal{\nu}$ | $\unit{Hz}$ | Oscillator frequency | Frequency of the oscillators in the Einstein model. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | Potential energy of the stepped well. |
| $a$, $L$ | $\unit{m}$ | Well positions | Positions of the potential step and of the infinite wall. |
| $\mechanical{p}$ | $\unit{kg\,m/s}$ | Momentum | Momentum that sets the de Broglie wavelength $h/\mechanical{p}$. |
| $\lambda$ | $\unit{m}$ | Wavelength | Wavelength in the de Broglie and photon relations. |
| $\psi$ | — | Wave function | State whose squared modulus is a probability density. |
| $R_{21}$ | $\unit{m^{-3/2}}$ | Radial wave function | Hydrogen radial function for $n=2$, $\ell=1$. |
| $r$ | $\unit{m}$ | Radial distance | Distance of the electron from the nucleus. |
| $a_0$ | $\unit{m}$ | Bohr radius | Length scale of the hydrogen atom. |
| $P(r)$ | $\unit{m^{-1}}$ | Radial probability density | Probability per unit radius. |
| $\thermal{C}_V$ | $\unit{J/(mol\,K)}$ | Molar heat capacity at constant volume | Temperature derivative of the molar internal energy. |
| $\energy{U}$ | $\unit{J/mol}$ | Molar internal energy | Internal energy of one mole of the Einstein solid. |
| $N_A$ | $\unit{mol^{-1}}$ | Avogadro constant | Number of particles per mole. |
| $R$ | $\unit{J/(mol\,K)}$ | Molar gas constant | $R=N_Ak_B$. |
| $\energy{B}$ | $\unit{MeV}$ | Nuclear binding energy | Energy for the specified breakup channel. |
| $\mechanical{R}$ | $\unit{fm}$ | Nuclear radius or interaction range | Radius of the carbon-12 nucleus, or the assumed strong-force range. |
| $d$ | $\unit{fm}$ | Separation | Distance between the two protons. |
| $\mechanical{F}_G$ | $\unit{N}$ | Gravitational force | Gravitational force between the two protons. |
| $\electric{F}_C$ | $\unit{N}$ | Coulomb force | Electric force between the two protons. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | Magnitude of the electron charge. |
| $G$, $k_e$ | $\unit{N\,m^2/kg^2}$, $\unit{N\,m^2/C^2}$ | Gravitational and Coulomb constants | Set the strength of the two forces. |

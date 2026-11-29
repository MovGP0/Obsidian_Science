---
title: "Degenerate Fermi gases and the Sommerfeld expansion"
---

> [!TLDR]
> At zero temperature, fermions fill all momentum states up to the Fermi momentum, which gives the Fermi energy, a mean energy of $\tfrac35\energy{E}_{\mathrm F}$ per particle, and a degeneracy pressure. The Sommerfeld expansion gives the small corrections in $(\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F})^2$ and a heat capacity linear in $\thermal{T}$.

## Worked lecture material

> [!note]
> Source notes. This note corrects several slips in the handwritten lecture notes: a square in place of the cube in the ball volume, a missing $\energy{E}_{\mathrm F}$ in a short pressure box, two primes in place of $f'''$ in the quartic Sommerfeld term, and a wrong power in the centimeter-based nuclear density. The lecture writes $z$ for the integration variable $x=\thermal{\beta}(\energy{\epsilon}-\energy{\mu})$. The lecture follows Pathria (chapter 8 and the appendix integral table), Feynman's lectures, and Landau and Lifshitz for the Sommerfeld expansion.

##### Degenerate Fermi gas at zero temperature

At $\thermal{T}=0$, the occupation is a step at $\energy{E}=\energy{\mu}=\energy{E}_{\mathrm F}$ in the continuum description. Because of the exclusion principle, each one-particle state holds at most one fermion. The ground state therefore fills the states from the bottom up, with $g$ spin states per momentum state. The Fermi energy is the energy of the last filled state, and it sets the energy scale of the gas. With spin degeneracy $g=2s+1$, the occupied momentum states fill the ball of radius $\mechanical{p}_{\mathrm F}$:

$$
N=\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}
\int d^3\mechanical{\vec p}\,\Theta(\mechanical{p}_{\mathrm F}-|\mechanical{\vec p}|)
=\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}\frac{4\pi}{3}\mechanical{p}_{\mathrm F}^3.
$$

Solve for the Fermi momentum and energy:

$$
\mechanical{p}_{\mathrm F}=\energy{\hbar}\left(\frac{6\pi^2n}{g}\right)^{1/3},
\qquad
\energy{E}_{\mathrm F}
=\frac{\mechanical{p}_{\mathrm F}^2}{2\mechanical{m}}
=\frac{\energy{\hbar}^2}{2\mechanical{m}}\left(\frac{6\pi^2n}{g}\right)^{2/3}.
$$

Integrate the one-particle energy over the same occupied ball.

$$
\langle\energy{E}\rangle
=\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}\frac{4\pi}{2\mechanical{m}}
\int_0^{\mechanical{p}_{\mathrm F}}\mechanical{p}^4\,d\mechanical{p}
=\frac35N\energy{E}_{\mathrm F}.
$$

Thus the mean energy per particle is $3\energy{E}_{\mathrm F}/5$. It is not zero even at $\thermal{T}=0$, because the exclusion principle forces most particles into states with large momentum. The nonrelativistic relation $\mechanical{P}\mechanical{V}=\tfrac23\langle\energy{E}\rangle$ then yields the Fermi degeneracy pressure,

$$
\mechanical{P}=\frac25n\energy{E}_{\mathrm F}
=\frac25\frac{\energy{\hbar}^2}{2\mechanical{m}}
\left(\frac{6\pi^2}{g}\right)^{2/3}n^{5/3}.
$$

This pressure exists at $\thermal{T}=0$. It supports white dwarfs against gravity.

**Exercise.** Repeat the counting and thermodynamic calculation for $\energy{\epsilon}=\signal{c}|\mechanical{\vec p}|$ in the ultrarelativistic case. The result is in the section [[#Ultrarelativistic degenerate Fermi gas]].

**Exercise.** Check whether the nonrelativistic degeneracy-pressure formula applies to the electrons in a compact star. At high density, $\mechanical{p}_{\mathrm F}\gtrsim\mechanical{m}\signal{c}$, so you must use the ultrarelativistic expression. The density exponent then changes from $5/3$ to $4/3$. For the full relativistic treatment, see [[07.09 Further Study - Relativistic Fermi Gas]].

##### Fermi gas at nonzero temperature

At a small nonzero temperature, the step becomes smooth over an energy range of a few $\thermal{k}_{\mathrm B}\thermal{T}$ around $\energy{\mu}$. Only particles in this thin shell can be excited. This is why the corrections are small. For the particle count, use

$$
N=\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{\sqrt{\energy{\epsilon}}\,d\energy{\epsilon}}{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}+1}.
$$

The number and energy integrals have the general form

$$
I=\int_0^\infty\frac{f(\energy{\epsilon})}{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}+1}\,d\energy{\epsilon},
$$

with $f(\energy{\epsilon})=\sqrt{\energy{\epsilon}}$ or $\energy{\epsilon}^{3/2}$, respectively. In closed form, these integrals are polylogarithms. For the low-temperature expansion, set $x=\thermal{\beta}(\energy{\epsilon}-\energy{\mu})$. Then $d\energy{\epsilon}=\thermal{k}_{\mathrm B}\thermal{T}\,dx$ and $\energy{\epsilon}=\energy{\mu}+\thermal{k}_{\mathrm B}\thermal{T}x$. Split the integral at $x=0$ and reflect the negative part to positive $x$.

$$
\begin{aligned}
I
&=\thermal{k}_{\mathrm B}\thermal{T}\int_{-\thermal{\beta}\energy{\mu}}^\infty
\frac{f(\energy{\mu}+\thermal{k}_{\mathrm B}\thermal{T}x)}{e^x+1}\,dx\\
&=\thermal{k}_{\mathrm B}\thermal{T}\int_0^{\thermal{\beta}\energy{\mu}}
\frac{f(\energy{\mu}-\thermal{k}_{\mathrm B}\thermal{T}x)}{e^{-x}+1}\,dx
+\thermal{k}_{\mathrm B}\thermal{T}\int_0^\infty
\frac{f(\energy{\mu}+\thermal{k}_{\mathrm B}\thermal{T}x)}{e^x+1}\,dx.
\end{aligned}
$$

The signs in the arguments of $f$ differ on the two sides. The next step uses the identity $(e^{-x}+1)^{-1}=1-(e^x+1)^{-1}$.

##### Sommerfeld expansion

**Idea.** Write the smooth Fermi function as the zero-temperature step plus a small correction. The correction is antisymmetric about $\energy{\mu}$: it removes particles just below $\energy{\mu}$ and adds them just above. For a constant $f$, the two parts cancel exactly. Only the slope and the odd derivatives of $f$ give a net result. For the full treatment, see [[07.03.03 Sommerfeld Expansion]].

For $\energy{\mu}>0$, use the identity above to split $I$ into three integrals.

$$
\begin{aligned}
I={}&\thermal{k}_{\mathrm B}\thermal{T}\int_0^{\thermal{\beta}\energy{\mu}}
f(\energy{\mu}-\thermal{k}_{\mathrm B}\thermal{T}x)\,dx\\
&-\thermal{k}_{\mathrm B}\thermal{T}\int_0^{\thermal{\beta}\energy{\mu}}
\frac{f(\energy{\mu}-\thermal{k}_{\mathrm B}\thermal{T}x)}{e^x+1}\,dx\\
&+\thermal{k}_{\mathrm B}\thermal{T}\int_0^\infty
\frac{f(\energy{\mu}+\thermal{k}_{\mathrm B}\thermal{T}x)}{e^x+1}\,dx.
\end{aligned}
$$

The first term equals $\int_0^{\energy{\mu}} f(\energy{\epsilon})\,d\energy{\epsilon}$. For $\thermal{\beta}\energy{\mu}\gg1$, the corrections are dominated by $x$ of order one. Expand $f$ about $\energy{\mu}$ and extend the upper limit of the resulting moment integrals to infinity, with exponentially small tail terms of order $e^{-\thermal{\beta}\energy{\mu}}$ up to powers. Even Taylor terms cancel between the two corrections. The resulting expansion is

$$
I=\int_0^{\energy{\mu}}f(\energy{\epsilon})\,d\energy{\epsilon}
+\frac{\pi^2}{6}(\thermal{k}_{\mathrm B}\thermal{T})^2f'(\energy{\mu})
+\frac{7\pi^4}{360}(\thermal{k}_{\mathrm B}\thermal{T})^4f'''(\energy{\mu})
+O((\thermal{k}_{\mathrm B}\thermal{T})^6).
$$

The coefficients come from $\int_0^\infty x\,dx/(e^x+1)=\pi^2/12$ and $\int_0^\infty x^3\,dx/(e^x+1)=7\pi^4/120$.

Apply the formula first to the particle count, with $f(\energy{\epsilon})=\sqrt{\energy{\epsilon}}$ and $f'(\energy{\mu})=\tfrac12\energy{\mu}^{-1/2}$. The integral becomes

$$
I=\frac23\energy{\mu}^{3/2}
\left[1+\frac{\pi^2}{8}\left(\frac{\thermal{k}_{\mathrm B}\thermal{T}}{\energy{\mu}}\right)^2+\cdots\right].
$$

Multiply by $g\mechanical{V}(2\mechanical{m})^{3/2}/(4\pi^2\energy{\hbar}^3)$ to recover $N$.

At fixed $N$ and $\mechanical{V}$, the left side is fixed and equal to its zero-temperature value $\tfrac23\energy{E}_{\mathrm F}^{3/2}$ times the same prefactor. Thus $\energy{\mu}^{3/2}[1+(\pi^2/8)(\thermal{k}_{\mathrm B}\thermal{T}/\energy{\mu})^2]=\energy{E}_{\mathrm F}^{3/2}$. To quadratic order, replace $\energy{\mu}$ in the correction by its leading value $\energy{E}_{\mathrm F}$. With $t=\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F}$,

$$
\energy{\mu}=\energy{E}_{\mathrm F}\left[1-\frac{\pi^2}{12}t^2+O(t^4)\right].
$$

The chemical potential decreases slightly as the temperature rises. The prefactor $\energy{E}_{\mathrm F}=\frac{\energy{\hbar}^2}{2\mechanical{m}}(6\pi^2n/g)^{2/3}$ depends on density. For details, see [[07.03.04 Chemical Potential at Low Temperature]]. For the energy integral, take $f(\energy{\epsilon})=\energy{\epsilon}^{3/2}$.

$$
\begin{aligned}
\langle\energy{E}\rangle
&=\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{\energy{\epsilon}^{3/2}\,d\energy{\epsilon}}
{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}+1}\\
&\approx\frac25\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\energy{\mu}^{5/2}
\left[1+\frac{5\pi^2}{8}\left(\frac{\thermal{k}_{\mathrm B}\thermal{T}}{\energy{\mu}}\right)^2+\cdots\right].
\end{aligned}
$$

Eliminating $\energy{\mu}$ with the fixed-density expansion gives

$$
\langle\energy{E}\rangle=\frac35N\energy{E}_{\mathrm F}
\left[1+\frac{5\pi^2}{12}t^2+O(t^4)\right].
$$

The prefactor is the zero-temperature energy. Using $\energy{\Omega}=-\mechanical{P}\mechanical{V}=-(2/3)\langle\energy{E}\rangle$, the low-temperature degeneracy pressure is

$$
\mechanical{P}=\frac25n\energy{E}_{\mathrm F}
\left[1+\frac{5\pi^2}{12}t^2+O(t^4)\right].
$$

At fixed $N,\mechanical{V}$, differentiate the energy with respect to $\thermal{T}$:

$$
\thermal{C}_V=N\thermal{k}_{\mathrm B}\left[\frac{\pi^2}{2}t+O(t^3)\right],
$$

so the low-temperature electronic heat capacity is linear in temperature. A simple picture explains this result. Only the fraction $\sim\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F}$ of the electrons near the Fermi surface can absorb thermal energy, and each of them absorbs about $\thermal{k}_{\mathrm B}\thermal{T}$. The thermal energy is then $\sim N(\thermal{k}_{\mathrm B}\thermal{T})^2/\energy{E}_{\mathrm F}$, and its derivative is linear in $\thermal{T}$. The classical value $\tfrac32N\thermal{k}_{\mathrm B}$ is much larger.

With the same $t=\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F}$, the low-temperature Helmholtz free energy and entropy are

$$
\begin{aligned}
\energy{A}&=\frac35N\energy{E}_{\mathrm F}-\frac{\pi^2}{4}N\energy{E}_{\mathrm F}t^2+\cdots,\\
\thermal{S}&=\frac{\langle\energy{E}\rangle-\energy{A}}{\thermal{T}}
=\frac{\pi^2}{2}N\thermal{k}_{\mathrm B}t+\cdots.
\end{aligned}
$$

##### Numerical examples

##### Metals

At room temperature, $\thermal{T}\approx300\;\unit{K}$ and $\thermal{k}_{\mathrm B}\thermal{T}\approx0.026\;\unit{eV}$. The conduction electrons in a metal have Fermi energies of a few electronvolts. Pathria gives these values:

| Metal | Fermi energy |
| --- | --- |
| Sodium (Na) | $3.24\;\unit{eV}$ |
| Silver (Ag) | $5.49\;\unit{eV}$ |
| Copper (Cu) | $7.00\;\unit{eV}$ |
| Gold (Au) | $5.53\;\unit{eV}$ |
| Iron (Fe) | $11.1\;\unit{eV}$ |
| Aluminum (Al) | $11.7\;\unit{eV}$ |

**Example: copper.** With $\energy{E}_{\mathrm F}=7.00\;\unit{eV}$, $t=0.026/7.00\approx3.7\times10^{-3}$ and $t^2\approx1.38\times10^{-5}$. The energy and the pressure therefore differ from their zero-temperature values by about $10^{-5}$, and the electron gas in a metal at room temperature is strongly degenerate. The electronic heat capacity is $\thermal{C}_V\approx(\pi^2/2)t\,N\thermal{k}_{\mathrm B}\approx0.018\,N\thermal{k}_{\mathrm B}$, about one percent of the classical value $\tfrac32N\thermal{k}_{\mathrm B}$.

##### White dwarfs

A solar mass corresponds to about $10^{57}$ nucleons. For a white dwarf, take a temperature of order $10^4\;\unit{K}$, estimated from the luminosity, and an electron density of order $10^{36}\;\unit{m^{-3}}$. The thermal energy is of order $1\;\unit{eV}$. The Fermi energy is $\energy{E}_{\mathrm F}\approx3\times10^5\;\unit{eV}=0.3\;\unit{MeV}$, so the ratio $\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F}$ is of order $10^{-5}$. Thus a hot star is a cold Fermi gas. Because $\energy{E}_{\mathrm F}$ is comparable with the electron rest energy $0.511\;\unit{MeV}$, relativistic corrections are necessary. Sirius B is an example, see [[07.01 Sirius B - Degenerate Electrons]]. An open question is what changes when the electrons cannot be treated as a free Fermi gas.

##### Neutron stars

Above the Chandrasekhar mass, electron degeneracy pressure cannot support the star. The electrons are then captured by protons, $e^-+p^+\to n^0$. Neutrons are fermions, and they contribute degeneracy pressure. Take $\thermal{k}_{\mathrm B}\thermal{T}\approx1\;\unit{MeV}$ and a nuclear-scale number density of order one nucleon per cubic femtometer. Then $\energy{E}_{\mathrm F}\sim30$–$100\;\unit{MeV}$. Since $1\;\unit{fm}=10^{-13}\;\unit{cm}$, one nucleon per cubic femtometer corresponds to $10^{39}\;\unit{cm^{-3}}$.

A neutron star has a mass of order $1.2$–$2$ solar masses and a radius of about $10\;\unit{km}$. The free-gas model is only a first estimate, because neutrons interact strongly.

##### Nuclei

For nucleons in a nucleus, take $\thermal{k}_{\mathrm B}\thermal{T}\sim1\;\unit{MeV}$ and a nuclear-scale density, with $\energy{E}_{\mathrm F}\sim30\;\unit{MeV}$. Then $(\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F})^2$ is roughly in the range $10^{-2}$ to $10^{-4}$, and the nucleons also form a degenerate Fermi gas.

##### Ultrarelativistic degenerate Fermi gas

The nonrelativistic kinetic energy is $\mechanical{p}^2/(2\mechanical{m})$. In the relativistic case,

$$
\energy{\epsilon}(\mechanical{\vec p})
=\sqrt{\mechanical{p}^2\signal{c}^2+\mechanical{m}^2\signal{c}^4}
\approx\signal{c}|\mechanical{\vec p}|
$$

when the rest-energy term is negligible, $\mechanical{p}\gg\mechanical{m}\signal{c}$. The phase-space state count is unchanged. At zero temperature, the momentum cutoff is $\energy{E}_{\mathrm F}/\signal{c}$, so

$$
N=\frac{g\mechanical{V}}{6\pi^2\energy{\hbar}^3}
\left(\frac{\energy{E}_{\mathrm F}}{\signal{c}}\right)^3,\qquad
\energy{E}_{\mathrm F}
=\energy{\hbar}\signal{c}\left(\frac{6\pi^2}{g}\right)^{1/3}
\left(\frac{N}{\mechanical{V}}\right)^{1/3}.
$$

The mass drops out. Integrate $\signal{c}\mechanical{p}$ over the occupied ball. Because the state count grows as $\mechanical{p}^2$, the mean of $\mechanical{p}$ is $\int_0^{\mechanical{p}_{\mathrm F}}\mechanical{p}^3\,d\mechanical{p}/\int_0^{\mechanical{p}_{\mathrm F}}\mechanical{p}^2\,d\mechanical{p}=\tfrac34\mechanical{p}_{\mathrm F}$, so $\langle\energy{E}\rangle=\tfrac34N\energy{E}_{\mathrm F}$. The nonrelativistic factor was $3/5$. With $\mechanical{P}\mechanical{V}=\tfrac13\langle\energy{E}\rangle$, the pressure is

$$
\mechanical{P}=\frac14n\energy{E}_{\mathrm F}
=\frac14\energy{\hbar}\signal{c}\left(\frac{6\pi^2}{g}\right)^{1/3}n^{4/3}.
$$

The pressure grows only as $n^{4/3}$ instead of $n^{5/3}$. This weaker growth is the origin of the Chandrasekhar mass limit, see [[07.09 Further Study - Relativistic Fermi Gas]].

## Source

Kyle Kabasares, *Thermodynamics and Statistical Mechanics (Chem 232A - Physics 214A, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial mass of a particle. |
| $\energy{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $N$ | 1 | Particle count | Number of atoms or molecules. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates absolute temperature to a microscopic energy scale. |
| $\thermal{T}$ | $\unit{K}$ | Absolute temperature | Temperature of the system or reservoir. |
| $\thermal{S}$ | $\unit{J\,K^{-1}}$ | Entropy | State function whose change along a reversible path is the integral of reversible heat divided by temperature. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum of one particle. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Force per unit area of the gas, including the degeneracy pressure. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\energy{F}$, $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $n$ | $\unit{m^{-3}}$ | Number density | Particle count per unit volume. |
| $\energy{\mu}$ | $\unit{J}$ per particle | Chemical potential | Intensive energy variable conjugate to particle number. |
| $\signal{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Constant in the relativistic dispersion. |
| $\energy{\Omega}$ | $\unit{J}$ | Grand potential | Legendre transform of Helmholtz free energy with respect to particle number. |
| $\energy{E}_{\mathrm F}$ | $\unit{J}$ or $\unit{eV}$ | Fermi energy | Zero-temperature energy at the edge of the filled one-particle states. |
| $g$ | 1 | Spin degeneracy | Number of spin states per momentum state, $g=2s+1$. |
| $\mechanical{p}_{\mathrm F}$ | $\unit{kg\,m\,s^{-1}}$ | Fermi momentum | Momentum magnitude at the boundary of the occupied states at zero temperature. |
| $\energy{\epsilon}$ | $\unit{J}$ | One-particle energy | Energy of one fermion as a function of its momentum. |
| $I$ | — | Fermi integral | Integral of $f(\energy{\epsilon})$ times the Fermi function. Its unit depends on $f$. |
| $t$ | 1 | Reduced temperature | Ratio $\thermal{k}_{\mathrm B}\thermal{T}/\energy{E}_{\mathrm F}$. |

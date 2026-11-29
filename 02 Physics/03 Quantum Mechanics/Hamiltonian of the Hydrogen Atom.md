---
title: "Hamiltonian of the Hydrogen Atom"
---

> [!TLDR]
> The hydrogen Hamiltonian is the Coulomb problem plus small corrections: fine structure (relativistic, spin-orbit, and Darwin terms) of order $\alpha^2$ times the Rydberg energy, and hyperfine structure that is smaller by about the electron-to-proton mass ratio.

This note lists the terms of the hydrogen Hamiltonian, from the largest to the smallest. The course chapter [[12.01 Hamiltonian and Separation of Center-of-Mass Motion]] derives the Coulomb problem, and [[12.07 Fine-Structure and Zeeman Corrections]] calculates the energy shifts of the corrections. Including the fine and hyperfine structure, the Hamiltonian of the hydrogen atom is

$$
\energy{\hat H}=\energy{\hat T}+\energy{\hat V}+\energy{\hat H}_{\mathrm{rel}}+\energy{\hat H}_{\mathrm{so}}+\energy{\hat H}_{\mathrm{D}}+\energy{\hat H}_{\mathrm{hf}}.
$$

| Part | Explanation | Contribution | Typical size |
| --- | --- | --- | --- |
| $\energy{\hat T}$ | Kinetic energy of the electron | Gross structure | $\energy{E}_{\mathrm{Ry}}\approx\quantity{13.6}{eV}$ |
| $\energy{\hat V}$ | Coulomb potential between electron and proton | Gross structure | $\energy{E}_{\mathrm{Ry}}$ |
| $\energy{\hat H}_{\mathrm{rel}}$ | Relativistic kinetic energy correction | Fine structure | $\alpha^2\energy{E}_{\mathrm{Ry}}\approx\quantity{7\times10^{-4}}{eV}$ |
| $\energy{\hat H}_{\mathrm{so}}$ | Spin-orbit interaction | Fine structure | $\alpha^2\energy{E}_{\mathrm{Ry}}$ |
| $\energy{\hat H}_{\mathrm{D}}$ | Darwin term | Fine structure | $\alpha^2\energy{E}_{\mathrm{Ry}}$ |
| $\energy{\hat H}_{\mathrm{hf}}$ | Interaction between electron spin and nuclear spin | Hyperfine structure | $\alpha^2(\mechanical{m}_e/\mechanical{m}_p)\energy{E}_{\mathrm{Ry}}$ |

## Gross structure

### Kinetic energy

$$
\energy{\hat T}=-\frac{\mechanical{\hbar}^2}{2\mechanical{\mu}}\nabla^2
$$

This term is the kinetic energy of the relative motion of electron and proton. Here $\mechanical{\mu}=\mechanical{m}_e\mechanical{m}_p/(\mechanical{m}_e+\mechanical{m}_p)$ is the reduced mass of the electron-proton system, and $\nabla^2$ is the Laplacian operator.

### Potential energy

$$
\energy{\hat V}=-\frac{\electric{e}^2}{4\pi\electric{\varepsilon}_0\mechanical{r}}
$$

This term is the Coulomb attraction between the electron and the proton. Here $\mechanical{r}$ is the distance between them, $\electric{e}$ is the elementary charge, and $\electric{\varepsilon}_0$ is the vacuum permittivity.

These two terms give the Bohr levels $\energy{E}_n=-\energy{E}_{\mathrm{Ry}}/n^2$, with the Rydberg energy $\energy{E}_{\mathrm{Ry}}=\alpha^2\mechanical{\mu}\signal{c}^2/2\approx\quantity{13.6}{eV}$. The fine-structure constant is
$$
\alpha=\frac{\electric{e}^2}{4\pi\electric{\varepsilon}_0\mechanical{\hbar}\signal{c}}\approx\frac{1}{137}.
$$
The electron speed in the ground state is about $\alpha\signal{c}$. Thus relativistic and magnetic corrections are smaller than the Bohr energies by a factor of order $\alpha^2\approx5\times10^{-5}$.

## Fine structure

The fine structure contains the relativistic corrections and the spin-orbit interaction. It has three terms. Each term is of order $\alpha^2\energy{E}_{\mathrm{Ry}}$. To this accuracy, $\mechanical{\mu}$ in these terms can be replaced by the electron mass $\mechanical{m}_e$.

### Relativistic kinetic energy correction

$$
\energy{\hat H}_{\mathrm{rel}}=-\frac{\mechanical{\hbar}^4}{8\mechanical{\mu}^3\signal{c}^2}\nabla^4
$$

This term is the next term of the expansion $\sqrt{\mechanical{p}^2\signal{c}^2+\mechanical{\mu}^2\signal{c}^4}\approx\mechanical{\mu}\signal{c}^2+\mechanical{p}^2/(2\mechanical{\mu})-\mechanical{p}^4/(8\mechanical{\mu}^3\signal{c}^2)$, with $\mechanical{p}^4=\mechanical{\hbar}^4\nabla^4$.

### Spin-orbit interaction

$$
\energy{\hat H}_{\mathrm{so}}=\frac{\electric{e}^2}{8\pi\electric{\varepsilon}_0\mechanical{\mu}^2\signal{c}^2\mechanical{r}^3}\mechanical{\mathbf L}\cdot\mechanical{\mathbf S}
$$

Here $\mechanical{\mathbf L}$ is the orbital angular momentum and $\mechanical{\mathbf S}$ is the spin of the electron. In the rest frame of the electron, the proton moves and makes a magnetic field. The electron magnetic moment interacts with this field. The factor $1/2$ relative to the naive result is the Thomas precession. For spin ½ see [[Spin Angular Momentum]].

### Darwin term

$$
\energy{\hat H}_{\mathrm{D}}=\frac{\electric{e}^2\mechanical{\hbar}^2}{8\electric{\varepsilon}_0\mechanical{\mu}^2\signal{c}^2}\delta^3(\mechanical{\mathbf r})
$$

The delta function makes this term act only on $s$ states, which are not zero at the nucleus. It comes from the fluctuation of the electron position over a distance of order $\mechanical{\hbar}/(\mechanical{m}_e\signal{c})$.

### Size of the fine structure

Together, the three terms give the energies
$$
\energy{E}_{nj}=-\frac{\energy{E}_{\mathrm{Ry}}}{n^2}\left[1+\frac{\alpha^2}{n^2}\left(\frac{n}{j+\tfrac12}-\frac34\right)\right],
$$
which depend only on $n$ and the total angular momentum $j$. For example, the splitting between $2P_{3/2}$ and $2P_{1/2}$ is $\alpha^2\energy{E}_{\mathrm{Ry}}/16\approx\quantity{4.5\times10^{-5}}{eV}$, which corresponds to a frequency of about $\quantity{10.9}{GHz}$.

## Hyperfine structure

The hyperfine structure is the interaction between the electron spin and the nuclear magnetic moment. For an $s$ state, only the contact interaction contributes, and

$$
\energy{\hat H}_{\mathrm{hf}}=\frac{\energy{A}}{\mechanical{\hbar}^2}\,\mechanical{\mathbf I}\cdot\mechanical{\mathbf S},
$$

where $\energy{A}$ is the hyperfine coupling constant and $\mechanical{\mathbf I}$ is the nuclear spin. With the total spin $\mechanical{\mathbf F}=\mechanical{\mathbf I}+\mechanical{\mathbf S}$, $\mechanical{\mathbf I}\cdot\mechanical{\mathbf S}=(\mechanical{\mathbf F}^2-\mechanical{\mathbf I}^2-\mechanical{\mathbf S}^2)/2$. For the proton and electron, both with spin ½, this is $\mechanical{\hbar}^2/4$ for $F=1$ and $-3\mechanical{\hbar}^2/4$ for $F=0$. Thus the two levels are separated by $\energy{A}$.

The nuclear magnetic moment is smaller than the electron moment by about the mass ratio $\mechanical{m}_e/\mechanical{m}_p\approx1/1836$. Thus the hyperfine structure is of order $\alpha^2(\mechanical{m}_e/\mechanical{m}_p)\energy{E}_{\mathrm{Ry}}$, with a numerical factor of about 15 for the ground state. The ground-state splitting is $\energy{A}\approx\quantity{5.9\times10^{-6}}{eV}$. The transition between the two levels emits radiation at $\quantity{1420}{MHz}$, with a wavelength of $\quantity{21}{cm}$. Radio astronomy uses this 21 cm line to map interstellar hydrogen.

## Effects not included

This Hamiltonian does not contain the quantum electrodynamic (QED) corrections. The most important one is the Lamb shift. It separates the $2S_{1/2}$ and $2P_{1/2}$ levels, which have the same energy in the fine-structure formula above, by about $\quantity{4.4\times10^{-6}}{eV}$ ($\quantity{1058}{MHz}$). The Lamb shift is of order $\alpha^3\energy{E}_{\mathrm{Ry}}$, with an additional logarithmic factor. It comes from the interaction of the electron with the fluctuations of the quantized electromagnetic field.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{\hat H}$ | $\unit{J}$ | Hamiltonian | Total energy operator of the hydrogen atom. |
| $\energy{\hat T}$, $\energy{\hat V}$ | $\unit{J}$ | Kinetic and potential energy | Kinetic energy of the relative motion and Coulomb potential energy. |
| $\energy{\hat H}_{\mathrm{rel}}$, $\energy{\hat H}_{\mathrm{so}}$, $\energy{\hat H}_{\mathrm{D}}$ | $\unit{J}$ | Fine-structure terms | Relativistic, spin-orbit, and Darwin corrections. |
| $\energy{\hat H}_{\mathrm{hf}}$ | $\unit{J}$ | Hyperfine term | Interaction of the electron spin with the nuclear spin. |
| $\energy{E}_{\mathrm{Ry}}$ | $\unit{J}$ | Rydberg energy | Binding energy of the hydrogen ground state, about $\quantity{13.6}{eV}$. |
| $\energy{E}_n$, $\energy{E}_{nj}$ | $\unit{J}$ | Energy levels | Bohr levels and levels with fine structure. |
| $\energy{A}$ | $\unit{J}$ | Hyperfine coupling constant | Energy separation of the hyperfine levels $F=1$ and $F=0$ of an $s$ state. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{\mu}$ | $\unit{kg}$ | Reduced mass | Reduced mass of the electron-proton system. |
| $\mechanical{m}_e$, $\mechanical{m}_p$ | $\unit{kg}$ | Electron and proton mass | Masses of the two particles. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | Magnitude of the electron and proton charge. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | Constant in the Coulomb law. |
| $\signal{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Vacuum light speed. |
| $\alpha$ | $1$ | Fine-structure constant | Dimensionless strength of the electromagnetic interaction, about $1/137$. |
| $\mechanical{r}$, $\mechanical{\mathbf r}$ | $\unit{m}$ | Relative position | Position of the electron relative to the proton and its magnitude. |
| $\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Magnitude of the momentum of the relative motion. |
| $\mechanical{\mathbf L}$ | $\unit{J\,s}$ | Orbital angular momentum | Orbital angular momentum of the electron. |
| $\mechanical{\mathbf S}$, $\mechanical{\mathbf I}$, $\mechanical{\mathbf F}$ | $\unit{J\,s}$ | Spin angular momenta | Electron spin, nuclear spin, and total spin. |

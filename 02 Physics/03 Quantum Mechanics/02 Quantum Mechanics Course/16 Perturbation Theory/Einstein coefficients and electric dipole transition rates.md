---
title: "Einstein coefficients and electric dipole transition rates"
---

> [!TLDR]
> Photon balance in thermal equilibrium requires spontaneous emission and fixes its rate relative to induced emission. In the electric dipole approximation, the transition dipole sets the radiated power, the selection rules $\Delta m=0,\pm1$, and the radiation pattern.

> [!note] Units
> This note uses Gaussian units, as in [[Light–matter coupling, absorption, and induced emission]]. [[16.06 Radiation Absorption by an Atom]] uses SI units. To convert a Gaussian formula to SI, replace $\electric{q}^2$ with $\electric{q}^2/(4\pi\electric{\varepsilon}_0)$.

## Photon balance and the Einstein coefficients

### Detailed balance for one mode

Consider a lower atomic state $0$, an upper state $n$, and one radiation mode with wave vector $\signal{\mathbf k}$ at resonance, $\energy{E}_n-\energy{E}_0=\hbar\signal{\omega}=\hbar c\signal{k}$. Three processes change the number $N(\signal{k})$ of photons in this mode:

- Absorption removes photons. Its rate is proportional to the photon number and to the probability $P_0$ that the atom is in the lower state.
- Induced emission adds photons. Its rate is proportional to the photon number and to $P_n$.
- Spontaneous emission adds photons even when the mode is empty. Its rate is proportional to $P_n$ only.

With $B$ the induced transition rate per photon in the mode and $A$ the spontaneous rate into the mode,
$$
\left.\frac{dN}{d\mechanical{t}}\right|_{\mathrm{abs}}=-BN(\signal{k})P_0,\qquad
\left.\frac{dN}{d\mechanical{t}}\right|_{\mathrm{ind}}=BN(\signal{k})P_n,\qquad
\left.\frac{dN}{d\mechanical{t}}\right|_{\mathrm{sp}}=AP_n.
$$
Absorption and induced emission have the same coefficient $B$, because their matrix elements are complex conjugates of each other. See [[Light–matter coupling, absorption, and induced emission#Induced emission|the section on induced emission]].

In thermal equilibrium the mean photon number $\overline N(\signal{k})$ is constant, so the three rates add to zero:
$$
(A+B\overline N)P_n=B\overline N P_0,\qquad
A=B\overline N\left(\frac{P_0}{P_n}-1\right).
$$
Without the spontaneous term, the balance would require $P_n=P_0$. This is not the Boltzmann distribution. Thus thermal equilibrium requires spontaneous emission.

### Thermal values

The atomic occupation probabilities satisfy the Boltzmann ratio
$$
\frac{P_n}{P_0}=\exp\left[-\frac{\energy{E}_n-\energy{E}_0}{k_B\thermal{T}}\right].
$$
For the mean photon number of one mode, let $\alpha=\hbar c\signal{k}/(k_B\thermal{T})$. A state with $N$ photons has the Boltzmann weight $e^{-N\alpha}$. The denominator of the average is the geometric series $\sum_{N\geq0}e^{-N\alpha}=1/(1-e^{-\alpha})$. The numerator follows from $Ne^{-N\alpha}=-d(e^{-N\alpha})/d\alpha$. The ratio is the Planck occupation
$$
\overline N(\signal{k})=\frac1{e^{\alpha}-1}=\frac1{e^{\hbar c\signal{k}/(k_B\thermal{T})}-1}.
$$
Substitute both results into the balance condition:
$$
A=B\frac{\exp[(\energy{E}_n-\energy{E}_0)/(k_B\thermal{T})]-1}
{\exp[\hbar c\signal{k}/(k_B\thermal{T})]-1}.
$$
At resonance the two exponentials are equal, so
$$
A=B\qquad\text{(per mode)}.
$$
In words: in one mode, the spontaneous rate equals the induced rate that one photon causes. The total emission rate into the mode is $B(\overline N+1)P_n$. The term $+1$ is the spontaneous part.

### Relation to the standard Einstein coefficients

The relation $A=B$ holds for rates per single mode. The usual Einstein relation is
$$
\frac{A_{21}}{B_{21}}=\frac{\hbar\signal{\omega}^3}{\pi^2c^3}.
$$
Here $A_{21}$ is the total spontaneous rate into all modes, and $B_{21}$ is defined by the total induced rate $B_{21}\energy{u}(\signal{\omega})$, with $\energy{u}(\signal{\omega})$ the spectral energy density per unit angular frequency. The two forms agree:

1. The equality $A=B$ holds mode by mode. Thus, for isotropic thermal radiation, the total spontaneous rate and the total induced rate have the ratio $1/\overline N$.
2. The number of modes per unit volume and per unit angular frequency, for both polarizations, is $\signal{\omega}^2/(\pi^2c^3)$.
3. Each mode holds the mean energy $\hbar\signal{\omega}\overline N$. Hence $\energy{u}(\signal{\omega})=\hbar\signal{\omega}^3\overline N/(\pi^2c^3)$.
4. Therefore $A_{21}/B_{21}=A_{21}\energy{u}/(B_{21}\energy{u})=\energy{u}/\overline N=\hbar\signal{\omega}^3/(\pi^2c^3)$.

The factor $\signal{\omega}^3$ comes only from mode counting. It does not contradict the per-mode equality. The SI rates in [[16.06 Radiation Absorption by an Atom]] satisfy this relation.

### Induced emission rate and mode normalization

The induced emission rate is proportional to the spectral intensity $\energy{I}(\signal{\omega})$ times $|\langle 0\vert\mathbf j(\signal{\mathbf k})\cdot\boldsymbol\epsilon_s^*\vert n\rangle|^2$. Its prefactor is the same as for absorption. At fixed frequency, the intensity is proportional to the squared magnitude of the radiation amplitude.

Set the Gaussian-unit energy of a mode equal to $N\hbar\signal{\omega}$. This gives the continuum mode-strength normalization
$$
|A(\signal{\mathbf k},s)|^2
=\frac{2\pi\hbar c^2}{\signal{\omega}}N(\signal{\mathbf k},s).
$$
For a single discrete plane wave with one-photon energy in a box, the squared field amplitude has an additional inverse-volume factor. In the continuum convention the induced emission rate is
$$
\Gamma_{n\to i}^{\mathrm{ind}}
=\frac{2\pi\electric{q}^2\signal{\omega}^2}{\hbar^2 c^2(2\pi c)^3}
\int d\Omega\sum_s |A(\signal{\mathbf k},s)|^2
|\langle i\vert\mathbf j(\signal{\mathbf k})\cdot\boldsymbol\epsilon_s^*\vert n\rangle|^2,
$$
evaluated at $\energy{E}_n-\energy{E}_i=\hbar c\signal{k}$. The rate is proportional to the photon number $N$ of each mode. This suggests that you treat the electromagnetic field as a set of harmonic oscillators and quantize its modes. The quantized field then also gives the spontaneous term.

A scalar-field analogy shows how a field becomes a set of oscillators. Start with a Lagrangian density proportional to $(\partial_{\mechanical{t}}\varphi)^2-(\nabla\varphi)^2$ in units with $c=1$. Discretize space into sites, with the spacing absorbed into the units. The expression becomes a sum of $\dot\varphi_i^2-(\varphi_{i+1}-\varphi_i)^2$. The squared differences couple neighboring sites, and a normal-mode transformation gives independent oscillators.

## Electric dipole radiation

### Dipole approximation

Put the origin at the center of the atom. If the wavelength is much larger than the atom, then $|\signal{\mathbf k}\cdot\mechanical{\mathbf r}|\ll1$ where the current matrix element is appreciable. Expand
$$
e^{-i\signal{\mathbf k}\cdot\mechanical{\mathbf r}}
=1-i\signal{\mathbf k}\cdot\mechanical{\mathbf r}
+O((\signal{\mathbf k}\cdot\mechanical{\mathbf r})^2).
$$
The leading term in $\langle0\vert\mathbf j(\signal{\mathbf k})\vert n\rangle$ is the spatial integral of $\langle0\vert\mathbf j(\mechanical{\mathbf r})\vert n\rangle$. For identical particles, the integrated number current is
$$
\mathbf j_0=\sum_i\frac{\mechanical{\widehat{\mathbf p}}_i}{\mechanical{m}}
=\frac1{i\hbar}[\mechanical{\mathbf R},H_0],
\qquad
\mechanical{\mathbf R}=\sum_i\mechanical{\mathbf r}_i.
$$
The electric dipole approximation drops the terms with additional powers of $\signal{\mathbf k}\cdot\mechanical{\mathbf r}$.

For $H_0\lvert n\rangle=\energy{E}_n\lvert n\rangle$, the commutator turns the current into a position matrix element:
$$
\langle0\vert\mathbf j_0\vert n\rangle
=\frac{\energy{E}_n-\energy{E}_0}{i\hbar}\langle0\vert\mechanical{\mathbf R}\vert n\rangle
=-i\signal{\omega}\,\mathbf d_{0n},
\qquad
\mathbf d_{0n}=\langle0\vert\mechanical{\mathbf R}\vert n\rangle.
$$
In this note the charge is not part of $\mathbf d_{0n}$, so the electric transition dipole is $\electric{q}\mathbf d_{0n}$. The diagonal matrix element $\electric{q}\langle n\vert\mechanical{\mathbf R}\vert n\rangle$ is the expectation value of the electric dipole in state $n$. The off-diagonal matrix element governs radiation.

### Radiated power

The power radiated into one polarization and per unit solid angle is, in Gaussian units,
$$
\frac{d\energy{P}_{\mathrm{rad}}}{d\Omega}
=\frac{\signal{\omega}^4\electric{q}^2}{2\pi c^3}
|\mathbf d_{0n}\cdot\boldsymbol\epsilon_s^*|^2.
$$
In SI units the same result is
$$
\frac{d\energy{P}_{\mathrm{rad}}}{d\Omega}
=\frac{\signal{\omega}^4\electric{q}^2}{8\pi^2\electric{\varepsilon}_0c^3}
|\mathbf d_{0n}\cdot\boldsymbol\epsilon_s^*|^2.
$$
The polarization vector is transverse, $\widehat{\mathbf k}\cdot\boldsymbol\epsilon_s=0$. Split the dipole into a transverse part and a part along the propagation direction:
$$
\mathbf d_{0n,\perp}=\mathbf d_{0n}-(\mathbf d_{0n}\cdot\widehat{\mathbf k})\widehat{\mathbf k},
\qquad
\mathbf d_{0n,\perp}\cdot\boldsymbol\epsilon_s^*
=\mathbf d_{0n}\cdot\boldsymbol\epsilon_s^*.
$$
Only the transverse part radiates in the direction $\widehat{\mathbf k}$. The sum over both polarizations gives $|\mathbf d_{0n,\perp}|^2$.

### Selection rules for the magnetic quantum number

For a rotationally invariant $H_0$, you can choose the initial and final atomic states as eigenstates of $\mechanical{\mathbf L}^2$ and $\mechanical{L}_z$, with labels $n,\ell,m$. The orbital angular momentum is $\mechanical{\mathbf L}=\sum_i\mechanical{\mathbf r}_i\times\mechanical{\widehat{\mathbf p}}_i$. Its $z$ component commutes with the $z$ components of position and momentum. The perturbation can change the angular momentum quantum numbers, but only as the selection rules permit.

**Component along $z$.** Since $[\mechanical{L}_z,\mechanical{R}_z]=0$, take the matrix element of this commutator between angular momentum eigenstates:
$$
0=\langle n'\ell'm'\vert[\mechanical{L}_z,\mechanical{R}_z]\vert n\ell m\rangle
=\hbar(m'-m)\langle n'\ell'm'\vert\mechanical{R}_z\vert n\ell m\rangle.
$$
Thus the $z$-component matrix element is zero when $m'\ne m$. If $m'=m$, this commutator gives no constraint on its magnitude.

For $m'=m$, the dipole is along the $z$-axis if it is nonzero. In a direction $\widehat{\mathbf k}$ at angle $\theta$ from that axis, its squared transverse projection is $|\mathbf d_{0n}|^2\sin^2\theta$. No radiation goes along the dipole axis.

![[Kyle Kabasares - Quantum Mechanics II - Dipole observation angle.png|**Fig. 18** The angle between the dipole axis and the observation direction sets the transverse projection.]]

**Transverse components.** Use
$$
[\mechanical{L}_z,\mechanical{R}_x]=i\hbar\mechanical{R}_y,\qquad
[\mechanical{L}_z,\mechanical{R}_y]=-i\hbar\mechanical{R}_x.
$$
Write $X=\langle\ell'm'\vert\mechanical{R}_x\vert\ell m\rangle$ and $Y=\langle\ell'm'\vert\mechanical{R}_y\vert\ell m\rangle$. Let $\mechanical{L}_z$ act on the bra and on the ket. This gives $(m'-m)X=iY$ and $(m'-m)Y=-iX$. Therefore $[(m'-m)^2-1]X=0$, so a nonzero transverse matrix element requires $m'-m=\pm1$. Its components are proportional to $(1,\mp i,0)$ for $m'-m=\pm1$. This is a dipole that rotates in the $xy$ plane.

For a rotating dipole with $|\mathbf d_{0n}|$ fixed, the squared transverse projection at angle $\theta$ from the $z$-axis is $|\mathbf d_{0n}|^2(1+\cos^2\theta)/2$. Along the $z$-axis the radiation is circularly polarized. In the $xy$ plane it is linearly polarized, with half the intensity.

For propagation along the positive $z$ direction, the two signs couple to opposite circular polarizations. The lecture calls the photon right circular for emission with $m'=m-1$ and left circular for $m'=m+1$. In the first case the atomic $z$ projection decreases by $\hbar$, and the photon carries this angular momentum.

![[Kyle Kabasares - Quantum Mechanics II - Circular polarization geometry.png|**Fig. 19** The sketch relates the wave direction and circular polarization to the change of the atomic magnetic quantum number.]]

```graph
bounds: [-1.75, 1.35, 1.75, -1.35]
height: 450
width: 580
drag: false
showNavigation: false
keepAspectRatio: true
axis: false
elements: [
  {type: line, def: [[0, -1.2], [0, 1.25]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.2, 0], [1.2, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#9aa0a6', strokeWidth: 1, dash: 2, fixed: true}},
  {type: curve, def: [f:sin(x)**3, f:sin(x)**2*cos(x), 0, 6.2832], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: curve, def: [f:(1+cos(x)**2)/2*sin(x), f:(1+cos(x)**2)/2*cos(x), 0, 6.2832], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, 0], [0.62, 0.62]], att: {straightFirst: false, straightLast: false, strokeColor: '#777777', strokeWidth: 1, dash: 1, fixed: true}},
  {type: text, def: [0.08, 1.25, 'z (dipole axis)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.12, 0.36, 'θ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.02, -0.35, 'Δm = 0: sin²θ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [0.22, -1.08, 'Δm = ±1: (1 + cos²θ)/2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#d62828'}}
]
```

**Fig. 19a** Polar plots of the electric dipole radiation pattern for a transition dipole of fixed magnitude. The distance from the center is proportional to the power per unit solid angle at angle $\theta$ from the $z$-axis. A $\Delta m=0$ transition (blue) radiates as a linear dipole along $z$, with no emission along the axis. A $\Delta m=\pm1$ transition (red) radiates as a dipole that rotates in the $xy$ plane, with the maximum along the axis.

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Angular frequency of the resonant radiation mode. |
| $\mechanical{t}$ | $\unit{s}$ | Time | Time variable of the photon-number rates. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Particle mass. |
| $\energy{E}_n$, $\energy{E}_i$, $\energy{E}_0$ | $\unit{J}$ | Atomic energies | Energies of the upper level and of the lower levels. |
| $P_n$, $P_0$ | $1$ | Occupation probabilities | Equilibrium probabilities to find the atom in the upper or lower level. |
| $N$ | $1$ | Photon number | Number of photons in one radiation mode. |
| $\overline N(\signal{k})$ | $1$ | Mean mode occupation | Thermal average of the photon number in one mode. |
| $A$, $B$ | $\unit{s^{-1}}$ | Mode emission and absorption coefficients | Spontaneous rate and induced transition rate per photon for a single resonant mode. |
| $A_{21}$ | $\unit{s^{-1}}$ | Einstein coefficient of spontaneous emission | Total spontaneous emission rate into all modes. |
| $B_{21}$ | $\unit{m^3\,J^{-1}\,s^{-2}}$ | Einstein coefficient of induced emission | Induced rate divided by the spectral energy density per unit angular frequency. |
| $\energy{u}(\signal{\omega})$ | $\unit{J\,s\,m^{-3}}$ | Spectral energy density | Radiation energy per unit volume and per unit angular frequency. |
| $\alpha$ | $1$ | Reduced photon energy | Ratio $\hbar c\signal{k}/(k_B\thermal{T})$ in the thermal sum. |
| $\thermal{T}$ | $\unit{K}$ | Temperature | Temperature of the equilibrium radiation and atom. |
| $k_B$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Converts temperature to the thermal energy scale. |
| $\signal{\mathbf k}$, $\signal{k}$ | $\unit{m^{-1}}$ | Wave vector and wave number | Propagation vector of the radiation mode and its magnitude. |
| $c$ | $\unit{m\,s^{-1}}$ | Speed of light | Vacuum light speed. |
| $\electric{q}$ | $\unit{C}$ | Electric charge | Signed charge of the particle, with the value expressed in the unit system used for the potentials. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | Constant in the SI form of the radiated power. |
| $\energy{I}(\signal{\omega})$ | $\unit{W\,m^{-2}\,(\mathrm{rad\,s^{-1}})^{-1}}$ | Spectral intensity | Radiation intensity per unit angular frequency. |
| $A(\signal{\mathbf k},s)$ | — | Mode amplitude | Gaussian-unit vector-potential amplitude of mode $(\signal{\mathbf k},s)$; its unit depends on the normalization. |
| $\Gamma_{n\to i}^{\mathrm{ind}}$ | $\unit{s^{-1}}$ | Induced emission rate | Probability per unit time for induced emission from $n$ to $i$. |
| $\Omega$ | $\unit{sr}$ | Solid angle | Angular measure for the direction of the emitted photon. |
| $\theta$ | $\unit{rad}$ | Observation angle | Angle between the $z$-axis and the direction of emission. |
| $\boldsymbol\epsilon_s$ | $1$ | Polarization vector | Unit vector that gives the polarization of a transverse wave mode. |
| $\varphi$ | — | Scalar field | Field of the scalar-field analogy for the mode oscillators. |
| $\mechanical{\widehat{\mathbf p}}$ | $\unit{kg\,m\,s^{-1}}$ | Canonical momentum | Generator of spatial translations in the position representation. |
| $\mathbf j(\mechanical{\mathbf r})$ | $\unit{m^{-2}\,s^{-1}}$ | Canonical number current | Symmetrized momentum density divided by mass. |
| $\mechanical{\mathbf r}$, $\mechanical{\mathbf r}_i$ | $\unit{m}$ | Position | Position measured from the center of the atom. |
| $\mechanical{\mathbf R}$ | $\unit{m}$ | Sum of position vectors | Coordinate sum proportional to the dipole moment for equal charges. |
| $H_0$ | $\unit{J}$ | Atomic Hamiltonian | Unperturbed Hamiltonian of the atom. |
| $\mathbf j_0$ | $\unit{m\,s^{-1}}$ | Integrated number current | Sum of velocities when the vector potential is absent. |
| $\mathbf d_{0n}$ | $\unit{m}$ | Transition position matrix element | Electric dipole matrix element without the common charge factor. |
| $\electric{q}\mathbf d_{0n}$ | $\unit{C\,m}$ | Transition electric dipole moment | Off-diagonal matrix element of the electric dipole. |
| $d\energy{P}_{\mathrm{rad}}/d\Omega$ | $\unit{W\,sr^{-1}}$ | Angular radiated power | Power radiated into a polarization per unit solid angle. |
| $\mechanical{\mathbf L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Total orbital angular momentum and its projection on the $z$-axis. |
| $X$, $Y$ | $\unit{m}$ | Transverse matrix elements | Matrix elements of $\mechanical{R}_x$ and $\mechanical{R}_y$ between angular momentum eigenstates. |

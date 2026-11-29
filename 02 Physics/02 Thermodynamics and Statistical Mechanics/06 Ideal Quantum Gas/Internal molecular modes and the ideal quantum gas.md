---
title: "Internal molecular modes and the ideal quantum gas"
---

> [!TLDR]
> Internal molecular modes add a factor $j(\thermal{T})$ to the partition function, and rotation and vibration contribute to the heat capacity only above their own temperature scales. For an ideal quantum gas, the occupation numbers give the density, pressure, and energy, with $\mechanical{P}\mechanical{V}=\tfrac23\langle\energy{E}\rangle$ and a quantum correction to the ideal gas law at small fugacity.

## Worked lecture material

> [!note]
> Source notes. This note corrects several slips in the handwritten lecture notes: a missing square in the heat-capacity derivative, an incomplete prefactor of the low-temperature rotational heat capacity, a reversed exponent in the first sum for $\ln\Xi$, and $n$ in place of $n^{2/3}$ in the low-temperature condition. The lecture writes $z$ for the integration variable $x=\thermal{\beta}\energy{E}$. This note keeps $z$ for the fugacity. The lecture follows Pathria (internal partition function, diatomic heat capacity) and Feynman's lectures.

A molecule can move as a whole, and it can also rotate, vibrate, and change its electronic state. If these internal motions do not depend on the translation, the partition function factors, and each type of motion adds its own term to the free energy. Separate the center-of-mass position $\mechanical{\vec X}$ from the internal relative coordinates $\mechanical{\vec x}$. In a box of side $\mechanical{L}$ the product wavefunction and energy are

$$
\begin{aligned}
\psi_i&=\mechanical{L}^{-3/2}
e^{i\mechanical{\vec p}\cdot\mechanical{\vec X}/\energy{\hbar}}\phi_i(\mechanical{\vec x}),\\
\energy{\hat H}\psi_i&=\left(\frac{\mechanical{p}^2}{2\mechanical{M}}+\energy{\epsilon}_i\right)\psi_i.
\end{aligned}
$$

The internal levels $\energy{\epsilon}_i$ can include electronic energies. The one-molecule partition function is the translational Gaussian integral times the internal partition function $j$.

$$
\begin{aligned}
Z_1&=\frac{\mechanical{V}}{(2\pi\energy{\hbar})^3}
\int d^3\mechanical{\vec p}\sum_i e^{-\thermal{\beta}(\energy{\epsilon}_i+\mechanical{p}^2/(2\mechanical{M}))}\\
&=\mechanical{V}\left(\frac{\mechanical{M}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3/2}j(\thermal{T}),
\qquad
j(\thermal{T})=\sum_i e^{-\thermal{\beta}\energy{\epsilon}_i}.
\end{aligned}
$$

For $N$ independent identical molecules in the dilute classical regime, $Z_N=Z_1^N/N!$. The internal term gives a separate contribution to the free and mean energies.

$$
\begin{aligned}
\energy{A}&=\energy{A}_{\mathrm{point}}-N\thermal{k}_{\mathrm B}\thermal{T}\ln j,\\
\langle\energy{E}\rangle&=\frac32N\thermal{k}_{\mathrm B}\thermal{T}
-N\frac{\partial\ln j}{\partial\thermal{\beta}}.
\end{aligned}
$$

The heat capacities are $\thermal{C}_V=\thermal{T}(\partial\thermal{S}/\partial\thermal{T})_V=(\partial\langle\energy{E}\rangle/\partial\thermal{T})_V$ and $\thermal{C}_P=\thermal{T}(\partial\thermal{S}/\partial\thermal{T})_P$, at fixed $N$. Thus

$$
\thermal{C}_V=\frac32N\thermal{k}_{\mathrm B}
+N\thermal{k}_{\mathrm B}\thermal{\beta}^2\frac{\partial^2\ln j}{\partial\thermal{\beta}^2}.
$$

For noninteracting molecules, the internal factor is independent of volume, so it does not change the pressure. In the grand ensemble $\ln\Xi=e^{\thermal{\beta}\energy{\mu}}Z_1=\langle N\rangle$, so $\energy{\Omega}=-\langle N\rangle/\thermal{\beta}$ and $\mechanical{P}\mechanical{V}=\langle N\rangle\thermal{k}_{\mathrm B}\thermal{T}$. The pressure heat capacity has the same internal term plus $\tfrac52N\thermal{k}_{\mathrm B}$, so $\thermal{C}_P-\thermal{C}_V=N\thermal{k}_{\mathrm B}$.

##### Monatomic gas example

If level $i$ has degeneracy $p_i$, then $j=\sum_i p_i e^{-\thermal{\beta}\energy{\epsilon}_i}$. The example takes zero electronic orbital and spin angular momentum and a nuclear spin $s_n$, giving degeneracy $2s_n+1$. With the ground energy as zero, $j\to2s_n+1$ as $\thermal{T}\to0$.

When electronic spin $s$ or orbital angular momentum $\ell$ is nonzero, the internal state count includes the associated multiplicities. The spin factor is $2s+1$, the orbital factor is $2\ell+1$, and the nuclear factor is $2s_n+1$. As the temperature rises, $j(\thermal{T})/(2s_n+1)$ increases from the ground-multiplet degeneracy $2J+1$ toward $(2\ell+1)(2s+1)$, because higher levels of the electronic multiplet become thermally accessible.

##### Diatomic molecule

For a diatomic molecule restricted to its electronic ground state, the Hamiltonian separates into center-of-mass translation and relative motion.

$$
\energy{H}=\frac{\mechanical{p}_{\mathrm{cm}}^2}{2\mechanical{M}}
+\energy{\epsilon}_0
+\frac{\mechanical{p}_{\mathrm{rel}}^2}{2\mechanical{m}_{\mathrm r}}
+\energy{U}(\mechanical{r}),
$$

where $\mechanical{m}_{\mathrm r}$ is the reduced mass. The bond potential $\energy{U}(\mechanical{r})$ rises steeply at short range, has a minimum near the bond length $\mechanical{r}_0$, and approaches zero at large separation. The relative motion has two parts: rotation about an axis perpendicular to the bond, and vibration along the bond. Near $\mechanical{r}_0$, use a rigid-rotor term and a harmonic vibrational potential:

$$
\energy{U}_{\mathrm{eff}}\approx
\frac{\energy{\hbar}^2\ell(\ell+1)}{2\mechanical{I}}+
\frac12\mechanical{k}(\mechanical{r}-\mechanical{r}_0)^2,
\qquad \mechanical{\omega}=\sqrt{\frac{\mechanical{k}}{\mechanical{m}_{\mathrm r}}}.
$$

Relative to the electronic energy offset, the internal eigenvalues are

$$
\energy{E}_{\ell,v}=
\frac{\energy{\hbar}^2\ell(\ell+1)}{2\mechanical{I}}
+\energy{\hbar}\mechanical{\omega}\left(v+\frac12\right),
\qquad \ell,v=0,1,2,\ldots.
$$

Each vibrational level carries a ladder of closely spaced rotational levels. In this approximation the two modes are decoupled, so the partition function of one molecule factors, and $\ln Z$ is a sum of translational, rotational, and vibrational terms:

$$
Z=Z_{\mathrm{point}}Z_{\mathrm{rot}}Z_{\mathrm{vib}},\qquad
j=Z_{\mathrm{rot}}Z_{\mathrm{vib}}.
$$

Each mode has its own temperature scale. Define the rotational and vibrational temperatures

$$
\thermal{\theta}_{\mathrm{rot}}=\frac{\energy{\hbar}^2}{2\mechanical{I}\thermal{k}_{\mathrm B}},
\qquad
\thermal{\theta}_{\mathrm{vib}}=\frac{\energy{\hbar}\mechanical{\omega}}{\thermal{k}_{\mathrm B}}.
$$

A mode contributes to the heat capacity only when $\thermal{T}$ is comparable with or larger than its scale. For H₂, $\thermal{\theta}_{\mathrm{rot}}\approx85\;\unit{K}$ and $\thermal{\theta}_{\mathrm{vib}}\approx6300\;\unit{K}$.

**Rotation.** For rotations there are $2\ell+1$ possible projections, $m=-\ell,\ldots,\ell$, so

$$
Z_{\mathrm{rot}}
=\sum_{\ell=0}^\infty(2\ell+1)e^{-\thermal{\beta}\energy{\hbar}^2\ell(\ell+1)/(2\mechanical{I})}
=\sum_{\ell=0}^\infty(2\ell+1)e^{-\ell(\ell+1)\thermal{\theta}_{\mathrm{rot}}/\thermal{T}}.
$$

At low temperature, the $\ell=0$ and $\ell=1$ terms give $Z_{\mathrm{rot}}\approx1+3e^{-\thermal{\beta}\energy{\Delta}_{\mathrm{rot}}}$, where $\energy{\Delta}_{\mathrm{rot}}=\energy{\hbar}^2/\mechanical{I}=2\thermal{k}_{\mathrm B}\thermal{\theta}_{\mathrm{rot}}$ is the first rotational gap. The gap makes the rotational heat capacity exponentially small. Its leading term is $3N\thermal{k}_{\mathrm B}(\thermal{\beta}\energy{\Delta}_{\mathrm{rot}})^2e^{-\thermal{\beta}\energy{\Delta}_{\mathrm{rot}}}$.

At high temperature, many levels contribute. Replace the sum by an integral, and approximate $\ell(\ell+1)\approx\ell^2$ and $2\ell+1\approx2\ell$ for the large $\ell$ values that contribute:

$$
Z_{\mathrm{rot}}\approx\int_0^\infty 2\ell\,e^{-\thermal{\beta}\energy{\hbar}^2\ell^2/(2\mechanical{I})}\,d\ell
=\frac{\thermal{k}_{\mathrm B}\thermal{T}}{\energy{\hbar}^2/(2\mechanical{I})}=\frac{\thermal{T}}{\thermal{\theta}_{\mathrm{rot}}}.
$$

Then $\ln Z_{\mathrm{rot}}=-\ln\thermal{\beta}+\text{const}$, and the rotational contribution to $\thermal{C}_V$ approaches the classical value $N\thermal{k}_{\mathrm B}$: two rotational degrees of freedom, each with $\tfrac12\thermal{k}_{\mathrm B}\thermal{T}$. Between the limits, the exact sum overshoots the classical value. The maximum is $\thermal{C}_{\mathrm{rot}}\approx1.10\,N\thermal{k}_{\mathrm B}$ near $\thermal{T}\approx0.81\,\thermal{\theta}_{\mathrm{rot}}$ (Fig. 10a). This curve applies to a heteronuclear molecule. For H₂, the two identical nuclei split the rotational levels into ortho and para hydrogen, and the measured curve is different.

**Vibration.** The vibrational levels form a harmonic-oscillator ladder:

$$
Z_{\mathrm{vib}}=\sum_{v=0}^\infty e^{-\thermal{\beta}\energy{\hbar}\mechanical{\omega}(v+1/2)}
=\frac{1}{2\sinh[\energy{\hbar}\mechanical{\omega}/(2\thermal{k}_{\mathrm B}\thermal{T})]}.
$$

Two derivatives of $\ln Z_{\mathrm{vib}}$ give the vibrational heat capacity, with $x=\thermal{\theta}_{\mathrm{vib}}/\thermal{T}$:

$$
\frac{\thermal{C}_{\mathrm{vib}}}{N\thermal{k}_{\mathrm B}}=\frac{(x/2)^2}{\sinh^2(x/2)}.
$$

It goes to zero as $\thermal{T}\to0$, and it approaches $N\thermal{k}_{\mathrm B}$ at high temperature, one $\tfrac12\thermal{k}_{\mathrm B}\thermal{T}$ for the kinetic term and one for the potential term. Unlike the rotor, it rises monotonically.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Thermal activation of molecular heat capacity.png|**Fig. 10** An internal mode contributes little to heat capacity at low temperature and approaches its classical contribution as temperature rises.]]

Fig. 10 shows the general shape for one internal mode: an exponentially suppressed contribution at low $\thermal{T}$ and a plateau at $N\thermal{k}_{\mathrm B}$ at high $\thermal{T}$. In the lecture sketch the curve is marked “vibr.”, but the scale $\thermal{T}_0\approx85\;\unit{K}$ next to it is the rotational temperature $\thermal{\theta}_{\mathrm{rot}}$ of H₂, not its vibrational temperature. The freezing out at low temperature is similar to the failure of the Dulong–Petit law for solids. Dulong–Petit is a solid-state law, so this is only an analogy.

```graph
bounds: [-0.42, 1.32, 3.25, -0.24]
height: 420
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, 0], [3.15, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [0, 1.27]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0, 1], [3.05, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#aaaaaa', strokeWidth: 1, dash: 2}},
  {type: curve, def: [[0.050, 0.075, 0.100, 0.125, 0.150, 0.175, 0.200, 0.225, 0.250, 0.275, 0.300, 0.320, 0.340, 0.360, 0.380, 0.400, 0.420, 0.440, 0.460, 0.480, 0.500, 0.520, 0.540, 0.560, 0.580, 0.600, 0.620, 0.640, 0.660, 0.680, 0.700, 0.720, 0.740, 0.760, 0.780, 0.800, 0.820, 0.840, 0.860, 0.880, 0.900, 0.920, 0.940, 0.960, 0.980, 1.000, 1.020, 1.040, 1.060, 1.080, 1.100, 1.120, 1.140, 1.160, 1.180, 1.200, 1.250, 1.375, 1.500, 1.625, 1.750, 1.875, 2.000, 2.125, 2.250, 2.375, 2.500, 2.625, 2.750, 2.875, 3.000], [0.000, 0.000, 0.000, 0.000, 0.001, 0.004, 0.014, 0.033, 0.064, 0.110, 0.168, 0.224, 0.285, 0.350, 0.417, 0.486, 0.553, 0.619, 0.681, 0.740, 0.794, 0.843, 0.887, 0.926, 0.960, 0.989, 1.014, 1.035, 1.052, 1.066, 1.076, 1.084, 1.090, 1.094, 1.097, 1.098, 1.097, 1.096, 1.095, 1.092, 1.090, 1.087, 1.083, 1.080, 1.076, 1.073, 1.069, 1.066, 1.063, 1.060, 1.057, 1.054, 1.051, 1.048, 1.046, 1.043, 1.038, 1.028, 1.021, 1.016, 1.013, 1.011, 1.009, 1.008, 1.007, 1.006, 1.005, 1.005, 1.004, 1.004, 1.003]], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: functiongraph, def: [f:(1/(2*x))**2/sinh(1/(2*x))**2, 0.04, 3], att: {strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: point, def: [0.807, 1.098], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b22222', strokeColor: '#b22222'}},
  {type: text, def: [0.9, 1.23, 'rotor maximum 1.10 at T ≈ 0.81 θ_{rot}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [1.55, 1.1, 'rotor, against T/θ_{rot}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [1.55, 0.88, 'oscillator, against T/θ_{vib}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [1, -0.09, '1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.09, '2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3, -0.09, '3'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.05, 1, '1'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.05, 0.5, '0.5'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [2.6, -0.18, 'T/θ'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.05, 1.27, 'C/(N k_B)'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 10a** Heat capacity per molecule of the rotational mode (red, exact sum over $\ell$, against $\thermal{T}/\thermal{\theta}_{\mathrm{rot}}$) and of the vibrational mode (blue, $(x/2)^2/\sinh^2(x/2)$ with $x=\thermal{\theta}_{\mathrm{vib}}/\thermal{T}$, against $\thermal{T}/\thermal{\theta}_{\mathrm{vib}}$). Both approach the classical value $1$. The rotor overshoots it near $\thermal{T}\approx0.81\,\thermal{\theta}_{\mathrm{rot}}$, and the oscillator rises monotonically.

The combined diatomic heat capacity has three regimes. Translation alone gives $\thermal{C}_V/(N\thermal{k}_{\mathrm B})=3/2$. Activating rotation raises it to $5/2$. Activating vibration raises it to the classical $7/2$. Because $\thermal{\theta}_{\mathrm{rot}}\ll\thermal{\theta}_{\mathrm{vib}}$, the plateaus are well separated. At room temperature, most diatomic gases are on the $5/2$ plateau. The precise scales depend on the molecule.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Diatomic heat capacity plateaus.png|**Fig. 11** The rotational and vibrational modes raise the normalized heat capacity in separate temperature ranges.]]

##### Adiabatic exponent

For a temperature range in which $\thermal{C}_V$ is constant, define $\thermal{\gamma}$ by $\thermal{C}_V/(N\thermal{k}_{\mathrm B})=1/(\thermal{\gamma}-1)$. This is $\thermal{\gamma}=\thermal{C}_P/\thermal{C}_V$ for an ideal gas. Along a reversible adiabat, $\Delta\thermal{S}=0$ and $\thermal{C}_Vd\thermal{T}=-\mechanical{P}\,d\mechanical{V}$. Combining with the ideal gas law gives

$$
\mechanical{P}\mechanical{V}^{\thermal{\gamma}}=\text{constant}.
$$

A polytropic equation of state $\mechanical{P}\propto\rho_m^{\thermal{\gamma}}$ of this form is often used for stellar structure, where $\rho_m$ is the mass density.

##### Fermi and Bose distributions at low and high temperature

Return to the mean occupation $\langle n_i\rangle=[e^{\thermal{\beta}(\energy{\epsilon}_i-\energy{\mu})}\pm1]^{-1}$, with the plus sign for fermions and the minus sign for bosons. From $\Xi$ you can calculate the mean particle number or density, the mean energy, the energy fluctuations, the heat capacity, and the pressure–volume relation. The next sections calculate the density, pressure, and energy.

##### Density of an ideal quantum gas

Multiply the mean occupation by the number of states in a momentum element. With degeneracy $g$, equal to $2s+1$ when all spin states contribute, this gives

$$
d\langle N\rangle=
\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}
\frac{d^3\mechanical{\vec p}}{e^{\thermal{\beta}(\energy{\epsilon}(\mechanical{p})-\energy{\mu})}\pm1}.
$$

Do not forget the degeneracy factor $g$: for electrons, $g=2$. The dispersion is $\energy{\epsilon}=\mechanical{p}^2/(2\mechanical{m})$ in the nonrelativistic case and $\energy{\epsilon}=\signal{c}|\mechanical{\vec p}|$ in the ultrarelativistic case. With the nonrelativistic dispersion, integrate angles and change variables to $\energy{E}=\mechanical{p}^2/(2\mechanical{m})$.

$$
\begin{aligned}
n=\frac{\langle N\rangle}{\mechanical{V}}
&=\frac{4\pi g}{(2\pi\energy{\hbar})^3}\int_0^\infty
\frac{\mechanical{p}^2\,d\mechanical{p}}{e^{\thermal{\beta}(\mechanical{p}^2/(2\mechanical{m})-\energy{\mu})}\pm1}\\
&=\frac{g(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{\sqrt{\energy{E}}\,d\energy{E}}{e^{\thermal{\beta}(\energy{E}-\energy{\mu})}\pm1}.
\end{aligned}
$$

The angular integral is $4\pi$. Set $x=\thermal{\beta}\energy{E}$ to get

$$
n=\frac{g(2\mechanical{m})^{3/2}(\thermal{k}_{\mathrm B}\thermal{T})^{3/2}}
{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{x^{1/2}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}\pm1}.
$$

The interesting limits are $\thermal{\beta}\to0$ (high temperature) and $\thermal{\beta}\to\infty$ (low temperature). In general, the integral gives $n(\thermal{T},\energy{\mu})$, which you can invert to find $\energy{\mu}(\thermal{T},n)$.

The same continuum state count applies to the logarithm of the grand partition function.

$$
\ln\Xi
=\pm\sum_i\ln[1\pm e^{\thermal{\beta}(\energy{\mu}-\energy{E}_i)}]
=\pm\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}
\int d^3\mechanical{\vec p}\,
\ln[1\pm e^{\thermal{\beta}(\energy{\mu}-\energy{\epsilon}(\mechanical{p}))}].
$$

Use the upper sign for fermions and the lower for bosons. In the dilute nonrelativistic limit, $e^{\thermal{\beta}\energy{\mu}}\propto n\thermal{T}^{-3/2}$.

**Exercise.** Repeat the derivation from the beginning for a relativistic particle. For the ultrarelativistic density of states, see [[06.07 Ultrarelativistic Density of States]].

##### Pressure and mean energy of an ideal quantum gas

Change variables from momentum to energy in the grand partition function.

$$
\ln\Xi=\pm\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty \sqrt{\energy{E}}\,
\ln[1\pm e^{\thermal{\beta}(\energy{\mu}-\energy{E})}]\,d\energy{E}.
$$

Integrate by parts using the primitive $(2/3)\energy{E}^{3/2}$ of $\sqrt{\energy{E}}$. The boundary term vanishes at zero and at infinity. The derivative of the signed logarithm is $-\thermal{\beta}/[e^{\thermal{\beta}(\energy{E}-\energy{\mu})}\pm1]$. Thus, with $x=\thermal{\beta}\energy{E}$,

$$
\ln\Xi=
\frac23\frac{g\mechanical{V}(2\mechanical{m})^{3/2}(\thermal{k}_{\mathrm B}\thermal{T})^{3/2}}
{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{x^{3/2}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}\pm1}.
$$

The number-density integral has the power $1/2$ instead of $3/2$. Both have the general form $\int_0^\infty x^a/(A e^x\pm1)\,dx$, with $A=e^{-\thermal{\beta}\energy{\mu}}$. You can evaluate such integrals with power-series expansions in $1/A=z$, as in the section [[#Expansion at small fugacity]].

From $\energy{\Omega}=-\thermal{k}_{\mathrm B}\thermal{T}\ln\Xi=-\mechanical{P}\mechanical{V}$, the pressure is

$$
\mechanical{P}=\frac23
\frac{g(2\mechanical{m})^{3/2}(\thermal{k}_{\mathrm B}\thermal{T})^{5/2}}
{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{x^{3/2}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}\pm1}.
$$

In the energy sum, the extra factor $\energy{E}$ relative to the number sum gives the same integral,

$$
\langle\energy{E}\rangle=
\frac{g\mechanical{V}(2\mechanical{m})^{3/2}(\thermal{k}_{\mathrm B}\thermal{T})^{5/2}}
{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{x^{3/2}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}\pm1}.
$$

The upper sign is for fermions and the lower for bosons. Compare the two results: $\mechanical{P}\mechanical{V}$ and $\langle\energy{E}\rangle$ contain the same integral, and only the factor $\tfrac23$ differs. Thus the exact relation for the nonrelativistic ideal gas is $\mechanical{P}\mechanical{V}=\tfrac23\langle\energy{E}\rangle$, for bosons, fermions, and the classical gas alike. It comes from the dispersion $\energy{\epsilon}\propto\mechanical{p}^2$, not from the statistics. See also [[06.01 Pressure and Energy of a Quantum Gas]]. To express the pressure in terms of density and temperature, eliminate $\energy{\mu}$ with the density integral.

**Exercise.** Repeat for the ultrarelativistic dispersion $\energy{E}=\signal{c}\mechanical{p}$. The result is $\mechanical{P}\mechanical{V}=\tfrac13\langle\energy{E}\rangle$. For the density of states, see [[06.07 Ultrarelativistic Density of States]].

##### High- and low-temperature limits

The lecture returns to the number density, energy per particle, and pressure obtained from $\Xi$ and $\energy{\Omega}$. It considers the high-temperature or low-density limit first, then the low-temperature or high-density limit, including the Fermi energy and Bose condensation.

##### Expansion at small fugacity

For the nonrelativistic dispersion $\energy{\epsilon}=\mechanical{p}^2/(2\mechanical{m})$, use the grand-potential integral of [[#Pressure and mean energy of an ideal quantum gas|the section on Pressure and mean energy of an ideal quantum gas]]. With $x=\thermal{\beta}\energy{\epsilon}$ and $z=e^{\thermal{\beta}\energy{\mu}}\ll1$, expand the occupation factor.

$$
\frac{1}{e^x/z\pm1}
=\frac{ze^{-x}}{1\pm ze^{-x}}
=ze^{-x}(1\mp ze^{-x}+\cdots).
$$

The first two terms in the pressure integral are

$$
\int_0^\infty\frac{x^{3/2}\,dx}{e^x/z\pm1}
=z\,\frac{3\sqrt\pi}{4}
\left(1\mp\frac{z}{2^{5/2}}+\cdots\right).
$$

Substituting gives

$$
\energy{\Omega}=-\mechanical{P}\mechanical{V}
=-g\mechanical{V}\left(\frac{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3/2}
\thermal{k}_{\mathrm B}\thermal{T}\,z
\left(1\mp\frac{z}{2^{5/2}}+\cdots\right).
$$

The first term is the classical ideal gas result. The next task is to express $\mechanical{P}$ in terms of volume at fixed $\langle N\rangle$ by eliminating $z$.

Differentiate the grand potential at fixed $\thermal{T},\mechanical{V}$ to get the mean particle count. Using the thermal wavelength to group the factors,

$$
\langle N\rangle
=-\left(\frac{\partial\energy{\Omega}}{\partial\energy{\mu}}\right)_{T,V}
=\frac{g\mechanical{V}}{\signal{\lambda}_{\mathrm{th}}^3}\,
z\left(1\mp\frac{z}{2^{3/2}}+\cdots\right).
$$

At fixed density $n=\langle N\rangle/\mechanical{V}$, the leading solution is $z_0=n\signal{\lambda}_{\mathrm{th}}^3/g$. Expand the reciprocal of the bracket and insert $z_0$ in its first correction.

$$
z=z_0\left(1\pm\frac{z_0}{2^{3/2}}+\cdots\right),
\qquad
z_0=\frac{n}{g}\left(\frac{2\pi\energy{\hbar}^2}{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}\right)^{3/2}.
$$

This determines $\energy{\mu}(\thermal{T},n)$ through $z=e^{\thermal{\beta}\energy{\mu}}$. Using the same substitution in the pressure expression yields

$$
-\energy{\Omega}=\mechanical{P}\mechanical{V}
=\langle N\rangle\thermal{k}_{\mathrm B}\thermal{T}
\left(1\pm\frac{n\signal{\lambda}_{\mathrm{th}}^3}{2^{5/2}g}+\cdots\right).
$$

The first term is the classical ideal gas law. At the same density and temperature the correction increases the pressure for fermions and decreases it for bosons.

Why does the sign differ? Fermions avoid each other because of the exclusion principle, which acts like an effective repulsion and raises the pressure. Bosons tend to bunch together, which acts like an effective attraction and lowers the pressure. The expansion parameter is $n\signal{\lambda}_{\mathrm{th}}^3$, so the correction is small when the thermal wavelength is small compared with the distance between particles.

The opposite regime is very low temperature or high density. The condition is $n\gg(\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})^{3/2}/\energy{\hbar}^3$, up to constants, or $n\signal{\lambda}_{\mathrm{th}}^3\gg1$. Equivalently, the thermal energy is small compared with $\energy{\hbar}^2n^{2/3}/\mechanical{m}$. In this regime, the series in $z$ fails, and you need the Fermi gas or the Bose condensate.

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
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum of a particle or of the molecular center of mass. |
| $\mechanical{\vec X}$ | $\unit{m}$ | Center-of-mass position | Position of the center of mass of a molecule. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Force per unit area that the gas applies to the walls. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\energy{H}$ | $\unit{J}$ | Hamiltonian | Classical energy function of a diatomic molecule. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\energy{F}$, $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $Z$ | 1 | Partition function | Sum of the Boltzmann weights of the accessible states. |
| $n$ | $\unit{m^{-3}}$ | Number density | Particle count per unit volume. |
| $n_i$ | 1 | Occupation number | Number of particles in a given energy level. |
| $\energy{\epsilon}_i$ | $\unit{J}$ | Single-particle energy | Energy of a particle occupying level $i$. |
| $\energy{\mu}$ | $\unit{J}$ per particle | Chemical potential | Intensive energy variable conjugate to particle number. |
| $\signal{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Constant in the ultrarelativistic dispersion. |
| $\mechanical{L}$ | $\unit{m}$ | Box length | Side length of the cubic box. |
| $\signal{\lambda}_{\mathrm{th}}$ | $\unit{m}$ | Thermal de Broglie wavelength | Wavelength scale for a particle of the given mass at the absolute temperature. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Oscillation frequency in the harmonic Hamiltonian. |
| $\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | Rotational inertia determining the spacing of rotor levels. |
| $\Xi$ | 1 | Grand partition function | Normalizes the weights over energy states and particle numbers. |
| $\energy{\Omega}$ | $\unit{J}$ | Grand potential | Legendre transform of Helmholtz free energy with respect to particle number. |
| $z$ | 1 | Fugacity | Exponential of the chemical potential divided by the thermal energy. |
| $\mechanical{M}$ | $\unit{kg}$ | Molecular mass | Sum of the constituent particle masses. |
| $j$ | 1 | Internal partition function | Sum over molecular states other than translation. |
| $\thermal{C}_P$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant pressure | Heat capacity for a process at fixed pressure and composition. |
| $p_i$ | 1 | Level degeneracy | Number of distinct quantum states at the same level energy. |
| $\mechanical{m}_{\mathrm r}$ | $\unit{kg}$ | Reduced mass | Effective mass of the relative motion of the two atoms. |
| $\energy{U}(\mechanical{r})$, $\energy{U}_{\mathrm{eff}}$ | $\unit{J}$ | Bond potential | Potential energy of the two atoms as a function of their separation, and its effective form with the rotational term. |
| $\mechanical{p}_{\mathrm{cm}}$, $\mechanical{p}_{\mathrm{rel}}$ | $\unit{kg\,m\,s^{-1}}$ | Center-of-mass and relative momentum | Momentum of the molecule as a whole and momentum of the relative motion. |
| $\mechanical{r}_0$ | $\unit{m}$ | Equilibrium bond length | Internuclear separation at the minimum of the molecular potential. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Bond force constant | Curvature of the potential near its minimum. |
| $\energy{\Delta}_{\mathrm{rot}}$ | $\unit{J}$ | First rotational gap | Energy difference between the first excited and ground rotational levels. |
| $\thermal{\gamma}$ | 1 | Adiabatic exponent | Heat-capacity ratio for the ideal gas when the heat capacities are constant. |
| $g$ | 1 | Internal degeneracy | Number of internal states per momentum state. |
| $\thermal{\theta}_{\mathrm{rot}}$, $\thermal{\theta}_{\mathrm{vib}}$ | $\unit{K}$ | Rotational and vibrational temperatures | Temperature scales $\energy{\hbar}^2/(2\mechanical{I}\thermal{k}_{\mathrm B})$ and $\energy{\hbar}\mechanical{\omega}/\thermal{k}_{\mathrm B}$ of the internal modes. |
| $\thermal{C}_{\mathrm{rot}}$, $\thermal{C}_{\mathrm{vib}}$ | $\unit{J\,K^{-1}}$ | Mode heat capacities | Contributions of rotation and vibration to $\thermal{C}_V$. |
| $Z_1$, $Z_N$, $Z_{\mathrm{rot}}$, $Z_{\mathrm{vib}}$, $Z_{\mathrm{point}}$ | 1 | Partition functions | Partition functions of one molecule, of $N$ molecules, and of the rotational, vibrational, and translational motion. |
| $\energy{E}_{\ell,v}$ | $\unit{J}$ | Rovibrational energy | Internal energy of a diatomic molecule with rotational number $\ell$ and vibrational number $v$. |
| $\energy{A}_{\mathrm{point}}$ | $\unit{J}$ | Translational free energy | Free energy of point particles without internal structure. |
| $\rho_m$ | $\unit{kg\,m^{-3}}$ | Mass density | Mass per unit volume in the polytropic law. |
| $\phi_i$ | $\unit{m^{-3/2}}$ | Internal wavefunction | Wavefunction of the internal relative coordinates. |

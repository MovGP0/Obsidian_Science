---
title: "Bose condensation, photon gases, and phonons"
---

> [!TLDR]
> Below a critical temperature, an ideal Bose gas puts a macroscopic fraction of its particles into the ground state, and the ground state must therefore be counted separately. Photons and phonons are bosons with $\energy{\mu}=0$: photons give the Planck spectrum and the Stefan–Boltzmann law, and phonons give the Debye heat capacity of solids.

## Worked lecture material

The previous lecture ended with the ultrarelativistic Fermi gas, see [[Degenerate Fermi gases and the Sommerfeld expansion]]. For any ideal gas with the dispersion $\energy{\epsilon}=\signal{c}|\mechanical{\vec p}|$, the same integration by parts as for $\mechanical{P}\mechanical{V}=\tfrac23\energy{E}$ gives

$$
\mechanical{P}\mechanical{V}=\frac{\energy{E}}{3}.
$$

The photon gas at the end of this note obeys the same relation.

##### Degenerate Bose gas

For nonrelativistic bosons, the mean occupation and dispersion are

$$
n(\energy{\epsilon})=\frac{1}{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}-1},
\qquad
\energy{\epsilon}=\frac{\mechanical{p}^2}{2\mechanical{m}}.
$$

The $-1$ in the denominator changes the low-energy occupation. Counting states in a spherical shell gives

$$
\begin{aligned}
\frac{g\mechanical{V}}{(2\pi\energy{\hbar})^3}\,d^3\mechanical{p}
&\longrightarrow \frac{4\pi g\mechanical{V}}{(2\pi\energy{\hbar})^3}\mechanical{p}^2\,d\mechanical{p} \\
&=\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}\sqrt{\energy{\epsilon}}\,d\energy{\epsilon}.
\end{aligned}
$$

With $x=\thermal{\beta}\energy{\epsilon}$, the continuum particle count is

$$
\begin{aligned}
N_{\mathrm{ex}}
&=\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty \frac{\sqrt{\energy{\epsilon}}\,d\energy{\epsilon}}{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}-1} \\
&=\frac{g\mechanical{V}(2\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty \frac{\sqrt{x}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}-1}.
\end{aligned}
$$

Compare the ground states of the two types of gas. In a Fermi gas, the exclusion principle fills the levels up to the Fermi energy, with one spin pair per level. In a Bose gas, all particles can occupy the lowest level. The question is: at what temperature does a macroscopic ground-state population appear?

##### Critical temperature of the Bose gas

Use the nonrelativistic state count and continuum integral above. Choose the ground-state energy to be zero. Its occupation is

$$
N_0=n(0)=\frac{1}{e^{-\thermal{\beta}\energy{\mu}}-1}.
$$

When nearly all $N$ particles occupy the ground state, $e^{-\thermal{\beta}\energy{\mu}}-1\approx 1/N$. Hence

$$
\energy{\mu}\approx-\thermal{k}_{\mathrm B}\thermal{T}\ln\left(1+\frac{1}{N}\right)
\approx-\frac{\thermal{k}_{\mathrm B}\thermal{T}}{N}.
$$

The chemical potential approaches zero from below as $\thermal{T}\to 0$. It can never become positive, because then the occupation of the ground state would be negative.

Now cool the gas at fixed density. The excited-state integral increases with $\energy{\mu}$, and its largest value is at $\energy{\mu}=0$. At high temperature, the excited states can hold all $N$ particles with $\energy{\mu}<0$. As the temperature decreases, $\energy{\mu}$ rises toward zero. At the critical temperature $\thermal{T}_{\mathrm c}$, in the thermodynamic limit, $\thermal{\beta}\energy{\mu}=0$, and the excited states hold exactly $N$ particles at their maximum capacity:

$$
N=\frac{g\mechanical{V}(2\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c})^{3/2}}{4\pi^2\energy{\hbar}^3}I,
\qquad
I=\int_0^\infty\frac{\sqrt{x}\,dx}{e^x-1}.
$$

The integral follows from the gamma function and the Riemann zeta function,

$$
\begin{aligned}
\int_0^\infty\frac{x^{s-1}\,dx}{e^x-1}&=\Gamma(s)\zeta(s),&
\zeta(s)&=\sum_{j=1}^\infty\frac{1}{j^s}\qquad(s>1),\\
I&=\Gamma\left(\frac32\right)\zeta\left(\frac32\right)
=\frac{\sqrt{\pi}}{2}\zeta\left(\frac32\right)\approx 2.315.
\end{aligned}
$$

Solving the state-count equation gives

$$
\boxed{\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}
=\frac{\energy{\hbar}^2}{2\mechanical{m}}\left(\frac{N}{\mechanical{V}}\right)^{2/3}
\left(\frac{4\pi^2}{gI}\right)^{2/3}.}
$$

The factors $4\pi^2$ and $g$ in the boxed result follow from the state count above. With $\signal{\lambda}_{\mathrm{th}}=\sqrt{2\pi\energy{\hbar}^2/(\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})}$, the condition is $n\signal{\lambda}_{\mathrm{th}}^3=g\,\zeta(3/2)\approx2.612\,g$: condensation begins when the thermal wavelength becomes comparable with the distance between particles. For more detail, see [[08.02.01 Derivation of the Critical Temperature]].

For helium, the ideal-gas calculation gives a critical temperature of roughly $3\;\unit{K}$. The measured lambda point of helium-4 at saturated vapor pressure is $2.17\;\unit{K}$. In 1938, Fritz London proposed that the superfluid transition of helium is a Bose condensation modified by the strong interactions in the liquid.

> [!note] Source clarification
> The lecture gives the year 1928 for London's proposal and $2.19\;\unit{K}$ for the lambda point. The correct values are 1938 and $2.17\;\unit{K}$. The helium sketch in Fig. 13 keeps the lecture's label.

##### Counting the ground state separately

The ground state can hold a macroscopic population. Include its occupation explicitly and use the continuum integral for the excited states,

$$
N=N_0+\frac{g\mechanical{V}(2\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty\frac{\sqrt{x}\,dx}{e^{x-\thermal{\beta}\energy{\mu}}-1}.
$$

Below $\thermal{T}_{\mathrm c}$, set $\energy{\mu}=0$ in the excited-state integral in the thermodynamic limit. Its value is proportional to $\thermal{T}^{3/2}$ and equals $N$ at $\thermal{T}_{\mathrm c}$. Therefore,

$$
N_{\mathrm{ex}}=N\left(\frac{\thermal{T}}{\thermal{T}_{\mathrm c}}\right)^{3/2},
\qquad
N_0=N\left[1-\left(\frac{\thermal{T}}{\thermal{T}_{\mathrm c}}\right)^{3/2}\right].
$$

At zero temperature, all particles occupy the ground state. Above $\thermal{T}_{\mathrm c}$, the ground-state fraction is zero in the thermodynamic limit.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Ground and excited Bose populations.png|**Fig. 12** Ground-state fraction (blue) and excited-state fraction (red) below the critical temperature.]]

```graph
bounds: [-0.17, 1.2, 1.45, -0.15]
height: 400
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, 0], [1.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [0, 1.15]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[1, 0], [1, 1.05]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#aaaaaa', strokeWidth: 1, dash: 2}},
  {type: functiongraph, def: [f:1-x**1.5, 0, 1], att: {strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: line, def: [[1, 0.004], [1.3, 0.004]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: functiongraph, def: [f:x**1.5, 0, 1], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: line, def: [[1, 1], [1.3, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#b22222', strokeWidth: 3}},
  {type: text, def: [0.45, 0.96, 'N₀/N = 1 − (T/T_c)^{3/2}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [0.42, 0.15, 'N_{ex}/N = (T/T_c)^{3/2}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [1.02, 1.07, 'T = T_c'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555'}},
  {type: text, def: [0.5, -0.07, '0.5'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1, -0.07, '1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.03, 1, '1'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.03, 0.5, '0.5'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [1.25, -0.11, 'T/T_c'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 12a** Ground-state fraction $N_0/N=1-(\thermal{T}/\thermal{T}_{\mathrm c})^{3/2}$ (blue) and excited-state fraction $N_{\mathrm{ex}}/N=(\thermal{T}/\thermal{T}_{\mathrm c})^{3/2}$ (red) of an ideal Bose gas for $0\le\thermal{T}/\thermal{T}_{\mathrm c}\le1.3$. Above $\thermal{T}_{\mathrm c}$, all particles are in excited states. The two fractions are equal at $\thermal{T}/\thermal{T}_{\mathrm c}=2^{-2/3}\approx0.63$.

Bose condensation occurs in momentum space, not in position space. The macroscopic ground-state population occupies the $\mechanical{\vec p}=0$ state, which fills the whole volume.

##### Energy and heat capacity

The ground state contributes $N_0\cdot 0$ to the energy. Below $\thermal{T}_{\mathrm c}$, with $\energy{\mu}\to 0$, the excited states give

$$
\begin{aligned}
\energy{E}
&=\frac{g\mechanical{V}(2\mechanical{m})^{3/2}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty \frac{\energy{\epsilon}^{3/2}\,d\energy{\epsilon}}{e^{\thermal{\beta}(\energy{\epsilon}-\energy{\mu})}-1}\\
&=\frac{g\mechanical{V}(2\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T})^{3/2}\thermal{k}_{\mathrm B}\thermal{T}}{4\pi^2\energy{\hbar}^3}
\int_0^\infty \frac{x^{3/2}\,dx}{e^x-1}.
\end{aligned}
$$

The last integral is $\Gamma(5/2)\zeta(5/2)=(3\sqrt{\pi}/4)\zeta(5/2)\approx 1.78329$. Dividing by the state count at $\thermal{T}_{\mathrm c}$ gives

$$
\energy{E}\approx 0.770\,N\thermal{k}_{\mathrm B}\thermal{T}
\left(\frac{\thermal{T}}{\thermal{T}_{\mathrm c}}\right)^{3/2},
\qquad
\thermal{C}_V=\left(\frac{\partial\energy{E}}{\partial\thermal{T}}\right)_{\mechanical{V},N}
=\frac{5\energy{E}}{2\thermal{T}}\propto\thermal{T}^{3/2}.
$$

At $\thermal{T}_{\mathrm c}$, the heat capacity is $\thermal{C}_V=\tfrac52\times0.770\,N\thermal{k}_{\mathrm B}\approx1.93\,N\thermal{k}_{\mathrm B}$, which is larger than the classical value. The ideal Bose gas has a cusp at the transition and approaches the classical heat capacity $3N\thermal{k}_{\mathrm B}/2$ at high temperature. Liquid helium has a sharp anomaly instead, the lambda transition near $2.17\;\unit{K}$, named after the shape of the curve. For more detail, see [[08.03.03 Specific Heat]].

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Bose gas and helium heat capacity.png|**Fig. 13** Heat capacity sketches for the ideal Bose gas and helium. The upper plateau corresponds to $3\thermal{k}_{\mathrm B}/2$ per particle.]]

##### Chemical potential near the Bose transition

In a finite box, $\energy{\mu}$ is not exactly zero at $\thermal{T}_{\mathrm c}$. The ground state becomes macroscopically occupied only when $|\energy{\mu}|$ is smaller than the gap to the first excited level, $\energy{\epsilon}_1\sim\energy{\hbar}^2/(2\mechanical{m}\mechanical{L}^2)$. Thus, at the onset of condensation, $|\energy{\mu}|$ is of the order of this level spacing:

$$
|\energy{\mu}|\sim\frac{\energy{\hbar}^2}{2\mechanical{m}\mechanical{V}^{2/3}}
\longrightarrow 0
\qquad(\mechanical{V}\to\infty).
$$

In the thermodynamic limit, $\energy{\mu}=0$ for all $\thermal{T}\le\thermal{T}_{\mathrm c}$. Above $\thermal{T}_{\mathrm c}$, there is no condensate, and the density equation alone fixes $\energy{\mu}$. With the Bose function $g_{3/2}(z)=\sum_{k\ge1}z^k/k^{3/2}$ and the fugacity $z=e^{\thermal{\beta}\energy{\mu}}$, the density equation reads

$$
g_{3/2}(z)=\zeta(3/2)\left(\frac{\thermal{T}_{\mathrm c}}{\thermal{T}}\right)^{3/2}.
$$

Near $z=1$, $g_{3/2}(z)\approx\zeta(3/2)-2\sqrt{\pi}\sqrt{-\thermal{\beta}\energy{\mu}}$. Just above $\thermal{T}_{\mathrm c}$, this gives

$$
-\thermal{\beta}\energy{\mu}\approx\left[\frac{\zeta(3/2)}{2\sqrt{\pi}}\left(1-\left(\frac{\thermal{T}_{\mathrm c}}{\thermal{T}}\right)^{3/2}\right)\right]^2
\approx\left[\frac{3\zeta(3/2)}{4\sqrt{\pi}}\,\frac{\thermal{T}-\thermal{T}_{\mathrm c}}{\thermal{T}_{\mathrm c}}\right]^2.
$$

Thus $|\energy{\mu}|$ leaves zero quadratically, $|\energy{\mu}|\propto(\thermal{T}-\thermal{T}_{\mathrm c})^2$. At high temperature, $\energy{\mu}$ approaches the classical value $\thermal{k}_{\mathrm B}\thermal{T}\ln(n\signal{\lambda}_{\mathrm{th}}^3/g)$.

```graph
bounds: [0.32, 0.13, 3.2, -1.03]
height: 400
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0.6, 0], [3.12, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0.6, -0.95], [0.6, 0.08]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0.6, 0], [1, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#b22222', strokeWidth: 4}},
  {type: curve, def: [[1.00, 1.02, 1.05, 1.10, 1.15, 1.20, 1.30, 1.40, 1.50, 1.60, 1.80, 2.00, 2.20, 2.40, 2.60, 2.80, 3.00], [0.0000, -0.0005, -0.0028, -0.0105, -0.0220, -0.0366, -0.0726, -0.1149, -0.1611, -0.2097, -0.3099, -0.4104, -0.5087, -0.6039, -0.6953, -0.7829, -0.8667]], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: functiongraph, def: [f:0-(2.612375/(2*sqrt(PI))*(1-x**(-1.5)))**2, 1, 1.6], att: {strokeColor: '#666666', strokeWidth: 2, dash: 2}},
  {type: line, def: [[1, 0.05], [1, -0.95]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#aaaaaa', strokeWidth: 1, dash: 2}},
  {type: text, def: [0.65, -0.07, 'μ = 0 (condensate)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [2.0, -0.3, 'exact βμ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [1.62, -0.12, 'quadratic approximation'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#666666'}},
  {type: text, def: [1, 0.08, '1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, 0.06, '2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3, 0.06, '3'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.57, -0.5, '−0.5'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[0.58, -0.5], [0.62, -0.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: text, def: [0.57, -0.9, '−0.9'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[0.58, -0.9], [0.62, -0.9]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: text, def: [2.85, -0.07, 'T/T_c'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.66, -0.97, 'βμ'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 13a** Reduced chemical potential $\thermal{\beta}\energy{\mu}$ of an ideal Bose gas at fixed density, from $g_{3/2}(e^{\thermal{\beta}\energy{\mu}})=\zeta(3/2)(\thermal{T}_{\mathrm c}/\thermal{T})^{3/2}$ (red). It is zero up to $\thermal{T}_{\mathrm c}$ and leaves zero quadratically (dashed gray: quadratic approximation). At $\thermal{T}=3\thermal{T}_{\mathrm c}$, $\thermal{\beta}\energy{\mu}\approx-0.87$.

##### Photons and phonons

Photons and phonons are bosons whose number is not conserved. A photon has energy $\energy{\epsilon}_{p}=\signal{c}|\mechanical{\vec p}|=\energy{\hbar}\signal{\omega}$, with arbitrarily low energies in the continuum. The walls of a cavity emit and absorb photons, so the number of photons can vary at fixed energy and volume. The equilibrium photon number is the one that makes the entropy a maximum: Entropy maximization gives

$$
\left(\frac{\partial\thermal{S}}{\partial N}\right)_{\mechanical{V},\energy{E}}=-\frac{\energy{\mu}}{\thermal{T}}=0.
$$

Consequently $\energy{\mu}=0$, and the Planck occupation factor is

$$
n(\energy{\epsilon})=\frac{1}{e^{\thermal{\beta}\energy{\epsilon}}-1}
=\frac{1}{e^{\energy{\hbar}\signal{\omega}/(\thermal{k}_{\mathrm B}\thermal{T})}-1}.
$$

Because $\energy{\mu}=0<\energy{\epsilon}$ for all modes, photons do not condense. For the two photon polarizations, the phase-space shell contains

$$
\begin{aligned}
d\mathcal{N}
&=\frac{g\mechanical{V}\,d^3\mechanical{p}}{(2\pi\energy{\hbar})^3}
=\frac{2\mechanical{V}}{(2\pi\energy{\hbar})^3}4\pi\mechanical{p}^2\,d\mechanical{p} \\
&=\frac{\mechanical{V}}{\pi^2\signal{c}^3}\signal{\omega}^2\,d\signal{\omega},
\qquad \mechanical{p}=\frac{\energy{\hbar}\signal{\omega}}{\signal{c}}.
\end{aligned}
$$

The shell substitution gives $\signal{\omega}^2$ for the mode count. The extra factor of $\signal{\omega}$ appears when weighting each mode by its energy.

##### Photon number density

With $x=\thermal{\beta}\energy{\hbar}\signal{\omega}$,

$$
\begin{aligned}
N
&=\frac{\mechanical{V}}{\pi^2\signal{c}^3}
\int_0^\infty\frac{\signal{\omega}^2\,d\signal{\omega}}{e^{\thermal{\beta}\energy{\hbar}\signal{\omega}}-1}\\
&=\frac{\mechanical{V}}{\pi^2\signal{c}^3(\thermal{\beta}\energy{\hbar})^3}
\int_0^\infty\frac{x^2\,dx}{e^x-1},\\
\frac{N}{\mechanical{V}}
&=\frac{\Gamma(3)\zeta(3)}{\pi^2}
\left(\frac{\thermal{k}_{\mathrm B}\thermal{T}}{\energy{\hbar}\signal{c}}\right)^3
\approx 0.2436\left(\frac{\thermal{k}_{\mathrm B}\thermal{T}}{\energy{\hbar}\signal{c}}\right)^3.
\end{aligned}
$$

Ordinary light beams pass through each other with negligible interaction. This is why the photon gas is ideal. Photons scatter on each other only through an electron loop, shown in Fig. 14. The amplitude scales as the fourth power of the elementary charge and hence as $\alpha^2$, where $\alpha\approx1/137$ is the fine-structure constant. The probability scales as $\alpha^4$, and it is also strongly suppressed at photon energies small compared with the electron rest energy.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Photon scattering box diagram.png|**Fig. 14** Electron-loop box diagram for photon–photon scattering. Wavy lines represent photons.]]

##### Mean energy in a frequency interval

Multiply the mode count by the mean occupation and the energy per photon,

$$
d\energy{E}
=\energy{\hbar}\signal{\omega}\,n(\signal{\omega})\,d\mathcal{N}
=\frac{\mechanical{V}}{\pi^2\signal{c}^3}
\frac{\energy{\hbar}\signal{\omega}^3}{e^{\energy{\hbar}\signal{\omega}/(\thermal{k}_{\mathrm B}\thermal{T})}-1}\,d\signal{\omega}.
$$

When $\energy{\hbar}\signal{\omega}\ll\thermal{k}_{\mathrm B}\thermal{T}$, the mean energy per mode approaches the equipartition value $\thermal{k}_{\mathrm B}\thermal{T}$. When $\energy{\hbar}\signal{\omega}\gg\thermal{k}_{\mathrm B}\thermal{T}$, the spectrum falls exponentially.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Planck spectrum peak.png|**Fig. 15** Planck spectrum in the dimensionless frequency $x=\energy{\hbar}\signal{\omega}/(\thermal{k}_{\mathrm B}\thermal{T})$. The maximum of $x^3/(e^x-1)$ lies near $x\approx2.821$.]]

The photon dispersion is $\energy{E}=\signal{c}|\mechanical{\vec p}|$, and $\energy{\mu}=0$. Integrate the Planck spectrum from [[#Photon number density|the section on Photon number density]], using $x=\thermal{\beta}\energy{\hbar}\signal{\omega}$,

$$
\begin{aligned}
\langle\energy{E}\rangle
&=\frac{\mechanical{V}}{\pi^2(\energy{\hbar}\signal{c})^3\thermal{\beta}^4}
\int_0^\infty\frac{x^3\,dx}{e^x-1} \\
&=\frac{\pi^2\mechanical{V}(\thermal{k}_{\mathrm B}\thermal{T})^4}{15(\energy{\hbar}\signal{c})^3}
=\frac{4\thermal{\sigma}\mechanical{V}}{\signal{c}}\thermal{T}^4.
\end{aligned}
$$

The integral is $\pi^4/15$. Here $\thermal{\sigma}$ is the Stefan–Boltzmann constant. Stefan found the $\thermal{T}^4$ law from measurements in 1879, and Boltzmann derived it from thermodynamics in 1884.

The grand potential equals the Helmholtz free energy for this gas. Integration by parts gives

$$
\begin{aligned}
\energy{\Omega}
&=\energy{A}-\energy{\mu}N
=\thermal{k}_{\mathrm B}\thermal{T}\int\ln(1-e^{-\thermal{\beta}\energy{\hbar}\signal{\omega}})\,d\mathcal{N} \\
&=\frac{\thermal{k}_{\mathrm B}\thermal{T}\mechanical{V}}{\pi^2\signal{c}^3}
\int_0^\infty\signal{\omega}^2\ln(1-e^{-\thermal{\beta}\energy{\hbar}\signal{\omega}})\,d\signal{\omega} \\
&=-\frac{\mechanical{V}}{3\pi^2\signal{c}^3}
\int_0^\infty\frac{\energy{\hbar}\signal{\omega}^3\,d\signal{\omega}}{e^{\thermal{\beta}\energy{\hbar}\signal{\omega}}-1}
=-\frac{\langle\energy{E}\rangle}{3}.
\end{aligned}
$$

Using $\energy{\Omega}=-\mechanical{P}\mechanical{V}$ and $\energy{A}=\langle\energy{E}\rangle-\thermal{T}\thermal{S}$,

$$
\mechanical{P}=\frac{4\thermal{\sigma}}{3\signal{c}}\thermal{T}^4,
\qquad
\thermal{S}=\frac{16\thermal{\sigma}\mechanical{V}}{3\signal{c}}\thermal{T}^3.
$$

The radiation pressure is one third of the energy density, as the relation $\mechanical{P}\mechanical{V}=\energy{E}/3$ at the start of this note predicts.

##### Phonons and the Debye model

The vibrations of a crystal lattice are also a gas of bosons. Each vibration mode of frequency $\signal{\omega}$ is a harmonic oscillator, and its quanta are phonons. Like photons, phonons can be created and absorbed freely, so $\energy{\mu}=0$, and each mode has the Planck occupation $1/(e^{\thermal{\beta}\energy{\hbar}\signal{\omega}}-1)$. Two differences from photons are important:

- A phonon has three polarizations (one longitudinal and two transverse) instead of two, and it moves at the speed of sound $\mechanical{c}_s$ instead of $\signal{c}$.
- A crystal of $N$ atoms has only $3N$ modes. The Debye model therefore cuts off the mode spectrum at the Debye frequency $\signal{\omega}_{\mathrm D}$, defined by

$$
\int_0^{\signal{\omega}_{\mathrm D}}\frac{3\mechanical{V}\signal{\omega}^2}{2\pi^2\mechanical{c}_s^3}\,d\signal{\omega}=3N,
\qquad
\signal{\omega}_{\mathrm D}^3=6\pi^2n\mechanical{c}_s^3,
\qquad
\thermal{k}_{\mathrm B}\thermal{\Theta}_{\mathrm D}=\energy{\hbar}\signal{\omega}_{\mathrm D}.
$$

At low temperature, $\thermal{T}\ll\thermal{\Theta}_{\mathrm D}$, only long-wavelength modes are excited, and the cutoff does not matter. The calculation is then the photon calculation with $\signal{c}\to\mechanical{c}_s$ and a factor $3/2$ for the polarizations, so the energy grows as $\thermal{T}^4$ and

$$
\thermal{C}_V=\frac{12\pi^4}{5}N\thermal{k}_{\mathrm B}\left(\frac{\thermal{T}}{\thermal{\Theta}_{\mathrm D}}\right)^3.
$$

This is the Debye $\thermal{T}^3$ law. At high temperature, $\thermal{T}\gg\thermal{\Theta}_{\mathrm D}$, each of the $3N$ modes has the classical energy $\thermal{k}_{\mathrm B}\thermal{T}$, and $\thermal{C}_V=3N\thermal{k}_{\mathrm B}$, the Dulong–Petit law. The Einstein model gives all modes one frequency. It also gives the Dulong–Petit limit, but its low-temperature heat capacity decreases exponentially, which disagrees with experiment. For the full treatment, see [[08.05.02 Debye Model]] and [[08.05.05 Comparison with the Einstein Model]].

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
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum of a boson or a photon. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Force per unit area of the gas or of the radiation. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $n(\energy{\epsilon})$ | 1 | Mean occupation number | Mean number of bosons in one state of energy $\energy{\epsilon}$. |
| $\energy{\mu}$ | $\unit{J}$ per particle | Chemical potential | Intensive energy variable conjugate to particle number. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Angular frequency of a radiation mode. |
| $\signal{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of the photons in the photon gas. |
| $\mechanical{c}_s$ | $\unit{m\,s^{-1}}$ | Speed of sound | Speed of the phonons in the Debye model. |
| $\signal{\omega}_{\mathrm D}$ | $\unit{rad\,s^{-1}}$ | Debye frequency | Cutoff frequency of the phonon spectrum. |
| $\thermal{\Theta}_{\mathrm D}$ | $\unit{K}$ | Debye temperature | Temperature that corresponds to the Debye frequency. |
| $n$ | $\unit{m^{-3}}$ | Number density | Number of particles or atoms per unit volume. |
| $z$ | 1 | Fugacity | Exponential of the chemical potential divided by the thermal energy. |
| $\signal{\lambda}_{\mathrm{th}}$ | $\unit{m}$ | Thermal wavelength | Wavelength scale of a boson at the absolute temperature. |
| $\mechanical{L}$ | $\unit{m}$ | Box length | Side length of a cubic box, $\mechanical{V}=\mechanical{L}^3$. |
| $\energy{\epsilon}$, $\energy{\epsilon}_1$, $\energy{\epsilon}_p$ | $\unit{J}$ | One-particle energy | Energy of one boson or photon, and the energy of the first excited level. |
| $\energy{\Omega}$ | $\unit{J}$ | Grand potential | Legendre transform of Helmholtz free energy with respect to particle number. |
| $g$ | 1 | Internal degeneracy | Number of internal states per momentum state. |
| $\thermal{T}_{\mathrm c}$ | $\unit{K}$ | Critical temperature | Onset of macroscopic ground-state occupation. |
| $N_0$, $N_{\mathrm{ex}}$ | $1$ | Ground and excited populations | Particles in the ground state and particles in all excited states, respectively. |
| $\mathcal{N}$ | $1$ | Mode count | Number of photon modes, including polarization. |
| $\alpha$ | $1$ | Fine-structure constant | Electromagnetic coupling used in the photon scattering estimate. |
| $\thermal{\sigma}$ | $\unit{W\,m^{-2}\,K^{-4}}$ | Stefan–Boltzmann constant | Coefficient of $\thermal{T}^4$ in the blackbody radiant flux. |

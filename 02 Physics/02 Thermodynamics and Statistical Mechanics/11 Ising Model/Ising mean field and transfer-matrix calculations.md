---
title: "Ising mean field and transfer-matrix calculations"
---

> [!TLDR]
> The mean-field Ising model orders below a finite critical temperature, with a heat-capacity jump of $\tfrac32N\thermal{k}_{\mathrm B}$. The exact transfer-matrix solution of the one-dimensional chain shows no spontaneous order at any positive temperature.

## Worked lecture material

##### Lecture opening: ensembles and ideal-gas entropy

> [!note]
> This part of the lecture is not about the Ising model. It compares the microcanonical and canonical entropy of the classical ideal gas. For the full derivation, see [[03.06 Sackur–Tetrode Formula]]. The Ising model starts at [[#Mean-field approximation to the Ising model|the mean-field section]].

The lecture opens by comparing the microcanonical and canonical ensembles. A reversible adiabatic process has $\Delta\thermal{S}=0$. The microcanonical ensemble fixes $\energy{E}$ through isolation and fixed external parameters, while the canonical ensemble fixes $\thermal{T}$ through contact with a heat reservoir. The corresponding phase-space weights are

$$
p_{\mathrm{mc}}\propto\delta\bigl(\energy{E}-\energy{H}(\mechanical{p},\mechanical{q})\bigr),
\qquad
p_{\mathrm{can}}\propto e^{-\thermal{\beta}\energy{H}(\mechanical{p},\mechanical{q})}.
$$

The classical energy-shell density of states is

$$
g(\energy{E})=
\int\frac{\displaystyle\prod_{i=1}^N d^3\mechanical{p}_i\,d^3\mechanical{q}_i}
{(2\pi\energy{\hbar})^{3N}N!}
\delta\bigl(\energy{E}-\energy{H}(\mechanical{p},\mechanical{q})\bigr).
$$

With a step function $\Theta$ in place of $\delta$, the integral gives the cumulative state count $\Omega(\energy{E})$ inside the energy surface. The entropy from the dimensionless state count is $\thermal{S}=\thermal{k}_{\mathrm B}\ln\Omega$. The ideal-gas result combines the volume per particle and energy per particle,

$$
\thermal{S}(\energy{E},\mechanical{V},N)=N\thermal{k}_{\mathrm B}
\left[
\ln\left(
\frac{\mechanical{V}}{N}
\left(\frac{\mechanical{m}}{2\pi\energy{\hbar}^2}\frac{2\energy{E}}{3N}\right)^{3/2}
\right)+\frac52
\right].
$$

The canonical calculation uses $\energy{A}=\energy{E}-\thermal{T}\thermal{S}$ or the density matrix formula $\thermal{S}=-\thermal{k}_{\mathrm B}\operatorname{Tr}(\hat{\rho}\ln\hat{\rho})$. It gives

$$
\thermal{S}(\thermal{T},N,\mechanical{V})=
N\thermal{k}_{\mathrm B}\left[
\ln\left(
\frac{\mechanical{V}}{N}
\left(\frac{\mechanical{m}\thermal{k}_{\mathrm B}\thermal{T}}{2\pi\energy{\hbar}^2}\right)^{3/2}
\right)+\frac52
\right].
$$

By equipartition, $\energy{E}=\tfrac32 N\thermal{k}_{\mathrm B}\thermal{T}$, so the two expressions agree.

In the microcanonical ensemble, count states on the surface $\energy{E}=\energy{H}(\mechanical{p},\mechanical{q})$ for each choice of the external parameters. A canonical description can likewise follow a sequence of equilibrium states at different temperatures. Along a reversible adiabatic path,

$$
d\thermal{S}
=\left(\frac{\partial\thermal{S}}{\partial\energy{E}}\right)_{\mechanical{V},N}d\energy{E}
+\left(\frac{\partial\thermal{S}}{\partial\mechanical{V}}\right)_{\energy{E},N}d\mechanical{V}
+\left(\frac{\partial\thermal{S}}{\partial N}\right)_{\energy{E},\mechanical{V}}dN
=0.
$$

The lecture notes that either ensemble can describe the equilibrium states along such a path.

##### Mean-field approximation to the Ising model

The Hamiltonian and canonical partition function are

$$
\energy{H}=-\energy{J}\sum_{\langle ij\rangle}\sigma_i\sigma_j-\energy{h}\sum_i\sigma_i,
\qquad
\sigma_i\in\{-1,1\},
\qquad
Z=\sum_{\{\sigma_i\}}e^{-\thermal{\beta}\energy{H}(\{\sigma_i\})}.
$$

Here $\langle ij\rangle$ runs over neighboring pairs. The idea of the mean-field approximation is simple: one spin does not see the exact, fluctuating values of its neighbors. It sees only their average. Thus replace neighboring spins by their mean $\bar{\sigma}$. The lattice sketch shows four nearest neighbors around one spin on a square lattice. The coordination number $q$ is the number of neighbors. The approximation works best when $q$ is large, because the average over many neighbors fluctuates less.

Each spin has $q$ neighbors, and each pair occurs once in the sum. The mean field on one spin is therefore $q\energy{J}\bar{\sigma}+\energy{h}$. A single spin in this field has the mean value $\tanh$ of $\thermal{\beta}$ times the field. Self-consistency requires that this mean value is again $\bar{\sigma}$:

$$
\bar{\sigma}=\tanh\bigl[\thermal{\beta}(q\energy{J}\bar{\sigma}+\energy{h})\bigr],
\qquad
\thermal{T}_{\mathrm c}=\frac{q\energy{J}}{\thermal{k}_{\mathrm B}}.
$$

At zero field, the equation is $\bar{\sigma}=\tanh(\bar{\sigma}\thermal{T}_{\mathrm c}/\thermal{T})$. The slope of the right side at $\bar{\sigma}=0$ is $\thermal{T}_{\mathrm c}/\thermal{T}$. For $\thermal{T}>\thermal{T}_{\mathrm c}$, this slope is less than one, and $\bar{\sigma}=0$ is the only solution. For $\thermal{T}<\thermal{T}_{\mathrm c}$, the slope is more than one, and two additional solutions $\pm\bar{\sigma}\ne0$ appear. Thus the ordered phase below $\thermal{T}_{\mathrm c}$ has $\bar{\sigma}\ne0$, and the disordered phase above $\thermal{T}_{\mathrm c}$ has $\bar{\sigma}=0$. Expand $\tanh y\approx y-y^3/3$ for small $\bar{\sigma}$. In the positive branch near the transition, this gives

$$
\bar{\sigma}\sim\sqrt{3}\left(1-\frac{\thermal{T}}{\thermal{T}_{\mathrm c}}\right)^{1/2}.
$$

The sketch shows the mean spin decreasing from one at zero temperature to zero at the critical temperature.

##### Internal energy and heat capacity of the Ising model

The mean-field internal energy at zero applied field is given as an exercise,

$$
\energy{U}(\thermal{T})=-N\frac{\energy{J}q}{2}\bar{\sigma}^{\,2}.
$$

The heat capacity is $\thermal{C}_V=(\partial\energy{U}/\partial\thermal{T})_{\mechanical{V},N}$. With the critical temperature and near-critical spin on [[#Mean-field approximation to the Ising model|the section on Mean-field approximation to the Ising model]], the ordered-side limit is $\tfrac32N\thermal{k}_{\mathrm B}$. The calculation is short. Near the transition, $\bar{\sigma}^{\,2}\approx3(1-\thermal{T}/\thermal{T}_{\mathrm c})$ and $q\energy{J}=\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}$, so

$$
\energy{U}\approx-\frac32N\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}\left(1-\frac{\thermal{T}}{\thermal{T}_{\mathrm c}}\right),
\qquad
\thermal{C}_V\to\frac32N\thermal{k}_{\mathrm B}\quad(\thermal{T}\to\thermal{T}_{\mathrm c}^-).
$$

The mean-field energy is zero above $\thermal{T}_{\mathrm c}$, so the heat capacity drops to zero there. The mean-field heat capacity therefore has a finite jump, not a divergence. In the language of critical exponents, this jump corresponds to $\alpha=0$.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Ising heat capacity.png|**Fig. 17** Mean-field heat capacity with a jump at the transition.]]

```graph
bounds: [-0.2, 1.85, 1.65, -0.25]
height: 420
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [1.58, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#68737d', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, 0], [0, 1.75]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#68737d', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:tanh(x)/x, f:tanh(x), 0.01, 30], att: {strokeColor: '#1f5e99', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[0, 1], [0.034, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#1f5e99', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [f:tanh(x)/x, f:-tanh(x)*x*x/(cosh(x)**2)/(x/(cosh(x)**2)-tanh(x)), 0.01, 30], att: {strokeColor: '#bb2836', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[1, 0], [1.5, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#6a3d9a', strokeWidth: 3.5, fixed: true}},
  {type: line, def: [[1, 1.5], [1, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#bb2836', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: line, def: [[0, 1.5], [1, 1.5]], att: {straightFirst: false, straightLast: false, strokeColor: '#68737d', strokeWidth: 1, dash: 2, fixed: true}},
  {type: point, def: [1, 1.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#bb2836', strokeColor: '#bb2836'}},
  {type: text, def: [0, -0.1, '0'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.5, -0.1, '0.5'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1, -0.1, '1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.5, -0.1, '1.5'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.6, -0.18, 'T / T꜀'], att: {fixed: true, fontSize: 15, strokeColor: '#68737d', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.04, 1, '1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.04, 1.5, '3/2'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, 1.08, 'Mean spin σ̄'], att: {fixed: true, fontSize: 15, strokeColor: '#1f5e99', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, 1.0, 'C_V / (N k_B)'], att: {fixed: true, fontSize: 15, strokeColor: '#bb2836', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, 1.5, 'Jump of 3/2'], att: {fixed: true, fontSize: 15, strokeColor: '#bb2836', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, 0.12, 'σ̄ = 0 and C_V = 0'], att: {fixed: true, fontSize: 15, strokeColor: '#6a3d9a', anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 17a** Numerical mean-field solution at zero field. The mean spin $\bar{\sigma}$ (blue) solves $\bar{\sigma}=\tanh(\bar{\sigma}\thermal{T}_{\mathrm c}/\thermal{T})$ and falls from one at zero temperature to zero at $\thermal{T}_{\mathrm c}$. The heat capacity $\thermal{C}_V/(N\thermal{k}_{\mathrm B})$ (red) rises to $3/2$ just below $\thermal{T}_{\mathrm c}$ and jumps to zero above it. Above $\thermal{T}_{\mathrm c}$, both quantities are zero (purple).

##### Magnetic susceptibility

The summed spin is $N\bar{\sigma}$. In magnetic-moment units, $\magnetic{M}=N\magnetic{\mu}\bar{\sigma}$, with moment $\magnetic{\mu}$ per spin. Differentiate with respect to the applied field $\magnetic{H}$ and evaluate at zero field to obtain

$$
\begin{aligned}
\magnetic{\chi}(\thermal{T})
&=\frac{\partial\magnetic{M}}{\partial\magnetic{H}}
=N\magnetic{\mu}\frac{\partial\bar{\sigma}}{\partial\magnetic{H}}\\
&=\frac{N\magnetic{\mu}^{\,2}}{\energy{J}q}
\frac{\thermal{T}_{\mathrm c}/\thermal{T}}
{\cosh^2(\bar{\sigma}\thermal{T}_{\mathrm c}/\thermal{T})-\thermal{T}_{\mathrm c}/\thermal{T}}.
\end{aligned}
$$

The mean-field susceptibility has a simple pole near the transition. From below, $\magnetic{\chi}\propto(1-\thermal{T}/\thermal{T}_{\mathrm c})^{-1}$. From above, $\bar{\sigma}=0$ and the formula reduces to the Curie–Weiss law $\magnetic{\chi}=N\magnetic{\mu}^{\,2}/[\thermal{k}_{\mathrm B}(\thermal{T}-\thermal{T}_{\mathrm c})]$.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Ising susceptibility.png|**Fig. 18** Magnetic susceptibility near the critical temperature.]]

##### Spontaneous symmetry breaking

At $\thermal{T}\to0$ the sketches show an array of all up spins or all down spins. The zero-field Hamiltonian has the symmetry $\sigma_i\mapsto-\sigma_i$ for all sites, and selecting either ordered configuration breaks that symmetry spontaneously.

At low nonzero temperature, small islands of reversed spins form in an otherwise ordered region. As $\thermal{T}\to\thermal{T}_{\mathrm c}$, the lecture describes islands of both orientations at many sizes, illustrating scale invariance.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Ising spin domains.png|**Fig. 19** A small reversed-spin domain at low temperature and a larger domain near the critical temperature.]]

At high temperature, $\thermal{\beta}\to0$ and $e^{-\thermal{\beta}\energy{H}}\to1$. All configurations have the same weight in that limit, so the spin orientations are random. On cooling toward $\thermal{T}_{\mathrm c}$ from above, correlated islands begin to form again. The lecture contrasts the difficulty of an exact solution in three dimensions with the one-dimensional calculation below.

##### One-dimensional Ising model

Take a chain of $N$ sites with unit spacing and periodic boundary conditions, $\sigma_{N+1}=\sigma_1$. Each site has $\sigma_i=\pm1$, and the Hamiltonian and partition function are

$$
\energy{H}(\{\sigma_i\})
=-\energy{J}\sum_{i=1}^N\sigma_i\sigma_{i+1}
-\energy{h}\sum_{i=1}^N\sigma_i,
\qquad
Z=\sum_{\{\sigma_i\}}e^{-\thermal{\beta}\energy{H}(\{\sigma_i\})}.
$$

Share the field energy equally between the two adjacent bonds of each site. The Boltzmann factor becomes

$$
e^{-\thermal{\beta}\energy{H}}
=\prod_{i=1}^N
\exp\left[
\thermal{\beta}\energy{J}\sigma_i\sigma_{i+1}
+\frac{\thermal{\beta}\energy{h}}2(\sigma_i+\sigma_{i+1})
\right].
$$

##### Transfer matrix

The configuration sum means summing each $\sigma_i$ independently over $\{-1,1\}$. Each bond factor depends only on the two spins $\sigma_i$ and $\sigma_{i+1}$. Thus write it as a matrix element $\mathsf{T}_{\sigma_i\sigma_{i+1}}$. The sum over each intermediate spin is then a matrix product, and the periodic chain closes into a trace. The four possible neighboring pairs give a $2\times 2$ transfer matrix,

$$
\mathsf{T}=
\begin{pmatrix}
e^{\thermal{\beta}(\energy{J}+\energy{h})} & e^{-\thermal{\beta}\energy{J}} \\
e^{-\thermal{\beta}\energy{J}} & e^{\thermal{\beta}(\energy{J}-\energy{h})}
\end{pmatrix},
\qquad
Z_N=\operatorname{Tr}(\mathsf{T}^N).
$$

The trace is invariant under the orthogonal change of basis that diagonalizes $\mathsf{T}$. Its eigenvalues are

$$
\lambda_\pm=e^{\thermal{\beta}\energy{J}}\left[
\cosh(\thermal{\beta}\energy{h})
\pm\sqrt{\sinh^2(\thermal{\beta}\energy{h})+e^{-4\thermal{\beta}\energy{J}}}
\right].
$$

The expression under the square root follows by diagonalizing the displayed matrix. Using the two eigenvalues,

$$
Z_N=\lambda_+^N+\lambda_-^N
=\lambda_+^N\left[1+\left(\frac{\lambda_-}{\lambda_+}\right)^N\right].
$$

At positive temperature, $|\lambda_-|<\lambda_+$. In the thermodynamic limit, the free energy per site and the mean spin are

$$
\begin{aligned}
\energy{f}&=-\thermal{k}_{\mathrm B}\thermal{T}\ln\lambda_+,\\
\bar{\sigma}&=-\frac{\partial\energy{f}}{\partial\energy{h}}
=\frac{\sinh(\thermal{\beta}\energy{h})}
{\sqrt{\sinh^2(\thermal{\beta}\energy{h})+e^{-4\thermal{\beta}\energy{J}}}}.
\end{aligned}
$$

At fixed positive temperature, $\bar{\sigma}\to0$ as $\energy{h}\to0$. The mean spin is an odd, smooth function of $\energy{h}$ that passes through zero. Stronger coupling makes the rise near $\energy{h}=0$ steeper, because the slope there is $\thermal{\beta}e^{2\thermal{\beta}\energy{J}}$. It does not produce a jump.

```graph
bounds: [-2.35, 1.35, 2.35, -1.35]
height: 420
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[-2.1, 0], [2.15, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#68737d', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, -1.2], [0, 1.25]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#68737d', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-2, 1], [2, 1]], att: {straightFirst: false, straightLast: false, strokeColor: '#68737d', strokeWidth: 1, dash: 2, fixed: true}},
  {type: line, def: [[-2, -1], [2, -1]], att: {straightFirst: false, straightLast: false, strokeColor: '#68737d', strokeWidth: 1, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:sinh(x)/sqrt(sinh(x)**2+exp(-2)), -2, 2], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:sinh(x)/sqrt(sinh(x)**2+exp(-4)), -2, 2], att: {strokeColor: '#1f5e99', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:sinh(x)/sqrt(sinh(x)**2+exp(-8)), -2, 2], att: {strokeColor: '#bb2836', strokeWidth: 2.5, fixed: true}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [2.2, -0.1, 'βh'], att: {fixed: true, fontSize: 15, strokeColor: '#68737d', anchorX: 'right', anchorY: 'top', useMathJax: false}},
  {type: text, def: [0.06, 1.25, 'σ̄'], att: {fixed: true, fontSize: 15, strokeColor: '#68737d', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.06, 1, '1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'right', anchorY: 'bottom', useMathJax: false}},
  {type: text, def: [0.06, -1, '−1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'left', anchorY: 'top', useMathJax: false}},
  {type: text, def: [-2, -0.1, '−2'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [-1, -0.1, '−1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [1, -0.1, '1'], att: {fixed: true, fontSize: 14, strokeColor: '#68737d', anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [-2, 0.45, 'βJ = 0.5'], att: {fixed: true, fontSize: 14, strokeColor: '#2a9d8f', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-2, 0.6, 'βJ = 1'], att: {fixed: true, fontSize: 14, strokeColor: '#1f5e99', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-2, 0.75, 'βJ = 2'], att: {fixed: true, fontSize: 14, strokeColor: '#bb2836', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, -0.45, 'σ̄ = 0 at h = 0'], att: {fixed: true, fontSize: 14, strokeColor: '#222222', anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 19a** Mean spin of the one-dimensional Ising chain against the field parameter, $\bar{\sigma}(\thermal{\beta}\energy{h})$, for $\thermal{\beta}\energy{J}=0.5$, $1$, and $2$. All curves are smooth and pass through $\bar{\sigma}=0$ at $\energy{h}=0$. Stronger coupling makes the curve steeper near the origin, but no curve has a jump, so the chain has no spontaneous magnetization at positive temperature.

##### Ordering in one and two dimensions

The one-dimensional nearest-neighbor Ising model has zero spontaneous magnetization at every positive temperature. The disordered phase persists down to zero temperature from above. A simple energy–entropy estimate shows why. Start from a fully ordered periodic chain and reverse one segment of spins. This needs two domain walls, and each wall costs the energy $2\energy{J}$. The two walls can be at about $N^2/2$ pairs of positions, so the free-energy change is about $4\energy{J}-\thermal{k}_{\mathrm B}\thermal{T}\ln(N^2/2)$. For a long chain at any positive temperature, this change is negative. Thus domain walls form spontaneously and destroy the long-range order.

Differentiating the mean spin on [[#Transfer matrix|the section on Transfer matrix]] gives the zero-field susceptibility per site, measured with respect to the energy parameter $\energy{h}$,

$$
\magnetic{\chi}_h
=\left.\frac{\partial\bar{\sigma}}{\partial\energy{h}}\right|_{\energy{h}=0}
=\thermal{\beta}e^{2\thermal{\beta}\energy{J}}.
$$

For ferromagnetic coupling, the exponential growth dominates as $\thermal{T}\to0$. The sketch shows the susceptibility falling as temperature rises.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - One dimensional Ising susceptibility.png|**Fig. 20** Susceptibility of the Ising chain, with its low-temperature exponential growth marked on the curve.]]

The lecture relates the absence of ordering in one dimension to the limited number of neighbors. For the two-dimensional square lattice at zero field, it cites Onsager's 1944 exact solution and identifies a finite-temperature phase transition. The dimensionless critical coupling is

$$
\frac{\energy{J}}{\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}}
=\frac12\ln(1+\sqrt{2}).
$$

In the Hamiltonian convention used here, the right side is the inverse reduced critical temperature, so $\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}\approx2.269\,\energy{J}$. Mean-field theory with $q=4$ gives $\thermal{k}_{\mathrm B}\thermal{T}_{\mathrm c}=4\energy{J}$. It overestimates the critical temperature because it ignores fluctuations.

## Source

Kyle Kabasares, *Thermodynamics and Statistical Mechanics (Chem 232A - Physics 214A, UC Irvine 2018)*.

> [!note] Source remarks
> - The notebook uses the effective coupling $\energy{J}q/2$ and writes $\thermal{T}_{\mathrm c}=\energy{J}q/(2\thermal{k}_{\mathrm B})$. With the Hamiltonian above, where each pair occurs once, the correct value is $\thermal{T}_{\mathrm c}=\energy{J}q/\thermal{k}_{\mathrm B}$. The factor $1/2$ belongs only in the internal energy.
> - The notebook labels the transfer-matrix method “Ising 1920.”
> - The handwritten square-root expressions in the eigenvalues and in the mean spin of the chain differ from the result of the diagonalization. This note gives the corrected expressions.
> - The notebook labels the Onsager logarithm $\thermal{T}_{\mathrm c}$. It is the inverse reduced critical temperature.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial mass of a particle. |
| $\energy{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $N$ | 1 | Particle count | Number of atoms or molecules. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates absolute temperature to a microscopic energy scale. |
| $\thermal{T}$ | $\unit{K}$ | Absolute temperature | Temperature of the system or reservoir. |
| $\energy{U}$ | $\unit{J}$ | Internal energy | Total microscopic energy of the system. |
| $\thermal{S}$ | $\unit{J\,K^{-1}}$ | Entropy | State function whose change along a reversible path is the integral of reversible heat divided by temperature. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Spatial extent of a simple system. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\energy{H}$ | $\unit{J}$ | Enthalpy or Hamiltonian | Internal energy plus the pressure–volume product in thermodynamics. In mechanics and ensemble weights, the Hamiltonian. |
| $\energy{E}$ | $\unit{J}$ | Energy | Microscopic energy that enters the Boltzmann weight. |
| $\thermal{\beta}$ | $\unit{J^{-1}}$ | Inverse thermal energy | Reciprocal of Boltzmann's constant times the absolute temperature. |
| $\mechanical{q}_i$, $\mechanical{p}_i$ | — | Generalized coordinates and momenta | Conjugate variables that specify a phase-space point. Their units depend on the coordinates. |
| $\energy{A}$ | $\unit{J}$ | Helmholtz free energy | Canonical thermodynamic potential obtained from the partition function. |
| $Z$ | 1 | Partition function | Sum of the Boltzmann weights of the accessible states. |
| $\Omega$ | 1 | Multiplicity | Number of accessible microstates, including the cumulative count in the ideal-gas calculation. |
| $g(\energy{E})$ | $\unit{J^{-1}}$ | Density of states | Number of states per unit energy in the continuum approximation. |
| $\magnetic{\mu}$, $\magnetic{\vec\mu}$ | $\unit{J\,T^{-1}}$ | Magnetic dipole moment | Moment of an individual spin. |
| $\magnetic{H}$, $\magnetic{\vec H}$ | $\unit{T}$ in this convention | Applied magnetic field | Field entering the dipole energy in the notebook's notation. |
| $\magnetic{M}$, $\magnetic{M}_z$ | $\unit{J\,T^{-1}}$ | Total moment along the field | Sum of the mean field-aligned moment components. |
| $\magnetic{\chi}$ | $\unit{J\,T^{-2}}$ in this convention | Magnetic susceptibility | Response of the total moment to a change in the applied field. |
| $\thermal{T}_{\mathrm c}$ | $\unit{K}$ | Critical temperature | Temperature below which the Ising spins order spontaneously. |
| $\energy{J}$ | $\unit{J}$ | Ising coupling | Energy coefficient of the neighboring-spin interaction. |
| $\energy{h}$ | $\unit{J}$ | Ising field parameter | Energy coefficient of the single-spin term. |
| $\sigma_i$, $\bar{\sigma}$ | $1$ | Ising spin and mean spin | Individual orientation and its average in the mean-field approximation. |
| $\alpha$ | $1$ | Heat-capacity critical exponent | Exponent of the heat-capacity singularity. The mean-field jump corresponds to $\alpha=0$. |
| $q$ | $1$ | Coordination number | Number of neighboring lattice sites. |
| $\energy{f}$ | $\unit{J}$ | Free energy per site | Thermodynamic-limit free energy of the Ising chain divided by the site count. |
| $\magnetic{\chi}_h$ | $\unit{J^{-1}}$ | Ising spin susceptibility | Change in mean spin per unit change in the field energy parameter. |

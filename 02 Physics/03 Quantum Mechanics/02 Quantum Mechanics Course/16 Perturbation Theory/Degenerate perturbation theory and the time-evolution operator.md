---
title: "Degenerate perturbation theory and the time-evolution operator"
---

> [!TLDR]
> Diagonalize the perturbation inside a degenerate subspace to remove the divergent energy denominators. Then build the time-evolution operator for a time-dependent Hamiltonian as a time-ordered exponential.

## Degenerate perturbation theory

This note covers two topics. The first part shows why nondegenerate perturbation theory fails for equal energies and how a rotation inside the degenerate subspace fixes it. The second part sets up the time-evolution operator for a Hamiltonian that changes in time. For driven-oscillator transition amplitudes, see [[Heisenberg and interaction pictures in perturbation calculations]].

### Normalization of the perturbed state

Write the perturbed Hamiltonian as $H=H_0+V$ and expand the state in the unperturbed basis:
$$
\lvert i\rangle=\sum_{i'} C_{ii'}\lvert i'\rangle_0,\qquad
C_{ii'}^{(0)}=\delta_{ii'},\qquad
C_{ii'}^{(1)}=O(\epsilon)\quad(i'\ne i).
$$
You do not have to compute the first-order diagonal coefficient directly. The norm of $\lvert i\rangle$ is one, so
$$
1=|C_{ii}|^2+\sum_{i'\ne i}|C_{ii'}|^2.
$$
The sum is of order $\epsilon^2$. Choose the phase so that the diagonal coefficient is real and positive. Then $C_{ii}=1+O(\epsilon^2)$. Hence $C_{ii}^{(1)}=0$, and the first correction to $C_{ii}$ is $O(\epsilon^2)$.

### Why the nondegenerate formula fails

For $H=H_0+V$, the perturbation matrix elements are $\energy{V}_{ij}=\langle i\vert V\vert j\rangle$ in the original basis and $\energy{V}_{\widetilde i\widetilde j}=\langle\widetilde i\vert V\vert\widetilde j\rangle$ in a rotated basis. In nondegenerate perturbation theory, the first-order energy shift is $\Delta\energy{E}_i=\energy{V}_{ii}$. The first-order admixture of $j$ into $i$ contains the ratio
$$
\frac{\energy{V}_{ji}^{(0)}}{\energy{E}_i^{(0)}-\energy{E}_j^{(0)}}.
$$
This ratio is not small when the energy separation goes to zero and the numerator stays nonzero. The formula then gives a large "correction", and the expansion is not valid.

The solution uses a freedom of the degenerate subspace. If two unperturbed eigenstates have equal energies, any nonzero linear combination is also an eigenstate at that energy. Thus you can choose a basis inside the degenerate subspace in which the perturbation matrix is diagonal. In that basis the dangerous numerator $\energy{V}_{\widetilde 1\widetilde 2}$ is zero, and no divergent ratio occurs.

### Diagonalization in a two-state subspace

For two states and a real symmetric perturbation matrix, a rotation has the form
$$
\begin{aligned}
\lvert\widetilde 1\rangle&=\cos\alpha\lvert1\rangle+\sin\alpha\lvert2\rangle,\\
\lvert\widetilde 2\rangle&=-\sin\alpha\lvert1\rangle+\cos\alpha\lvert2\rangle.
\end{aligned}
$$
Choose the rotation so that the off-diagonal matrix element is zero:
$$
\begin{aligned}
\energy{V}_{\widetilde i\widetilde j}
&=(\cos\alpha\langle i\rvert+\sin\alpha\langle j\rvert)
V(-\sin\alpha\lvert i\rangle+\cos\alpha\lvert j\rangle)\\
&=-\cos\alpha\sin\alpha\,\energy{V}_{ii}
-\sin^2\alpha\,\energy{V}_{ji}
+\cos^2\alpha\,\energy{V}_{ij}
+\sin\alpha\cos\alpha\,\energy{V}_{jj}=0.
\end{aligned}
$$
With $\energy{V}_{12}=\energy{V}_{21}$, use $\cos^2\alpha-\sin^2\alpha=\cos2\alpha$ and $2\sin\alpha\cos\alpha=\sin2\alpha$. The condition becomes a closed formula for the mixing angle:
$$
\tan2\alpha=\frac{2\energy{V}_{12}}{\energy{V}_{11}-\energy{V}_{22}}.
$$
For $\energy{V}_{11}=\energy{V}_{22}$, the angle is $\alpha=\pi/4$, so the two states mix equally. In the two-dimensional subspace the transformation diagonalizes the matrix:
$$
\begin{pmatrix}\energy{V}_{11}&\energy{V}_{12}\\\energy{V}_{21}&\energy{V}_{22}\end{pmatrix}
\longrightarrow
\begin{pmatrix}
\energy{V}_{\widetilde 1\widetilde 1}&0\\
0&\energy{V}_{\widetilde 2\widetilde 2}
\end{pmatrix}.
$$
The diagonal entries are the eigenvalues of the $2\times2$ matrix:
$$
\energy{V}_{\widetilde 1\widetilde 1,\widetilde 2\widetilde 2}
=\frac{\energy{V}_{11}+\energy{V}_{22}}{2}
\pm\sqrt{\left(\frac{\energy{V}_{11}-\energy{V}_{22}}{2}\right)^2+\energy{V}_{12}^2}.
$$
The normalized eigenvectors are the rotated states $\lvert\widetilde 1\rangle$ and $\lvert\widetilde 2\rangle$. The restriction of $H_0$ to this subspace is $\energy{E}_0 I$, so both states stay eigenstates of $H_0$. The projected perturbed Hamiltonian has the energies
$$
\energy{E}_{\widetilde 1}=\energy{E}_0+\energy{V}_{\widetilde 1\widetilde 1},\qquad
\energy{E}_{\widetilde 2}=\energy{E}_0+\energy{V}_{\widetilde 2\widetilde 2}.
$$
These are the first-order energies of the full system. At the next order, products $\langle i\vert V\vert k\rangle_0\,{}_0\langle k\vert V\vert j\rangle$, summed over intermediate states $k$ outside the subspace, form the numerator of the second-order correction.

### Example: avoided crossing

The two-state result also shows what happens when two levels are close but not exactly degenerate. Take two levels with unperturbed energies $\pm\energy{\Delta}/2$ and a coupling $\energy{v}$. The Hamiltonian in this subspace is
$$
H=\begin{pmatrix}\energy{\Delta}/2&\energy{v}\\\energy{v}&-\energy{\Delta}/2\end{pmatrix},
\qquad
\energy{E}_\pm=\pm\sqrt{\frac{\energy{\Delta}^2}{4}+\energy{v}^2}.
$$
Nondegenerate second-order perturbation theory gives instead
$$
\energy{E}_{1}\simeq\frac{\energy{\Delta}}{2}+\frac{\energy{v}^2}{\energy{\Delta}},\qquad
\energy{E}_{2}\simeq-\frac{\energy{\Delta}}{2}-\frac{\energy{v}^2}{\energy{\Delta}}.
$$
This is the expansion of the exact result for $|\energy{\Delta}|\gg|\energy{v}|$. For $\energy{\Delta}\to0$, the correction $\energy{v}^2/\energy{\Delta}$ diverges, but the exact levels stay finite and separated by $2|\energy{v}|$. Exact diagonalization in the near-degenerate subspace removes the divergence.

```graph
bounds: [-4.9, 3.9, 4.9, -3.9]
height: 420
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:x/2, -4, 4], att: {strokeColor: '#9aa0a6', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:-x/2, -4, 4], att: {strokeColor: '#9aa0a6', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: [f:x/2+1/x, 0.3, 4], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 3, fixed: true}},
  {type: functiongraph, def: [f:x/2+1/x, -4, -0.3], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 3, fixed: true}},
  {type: functiongraph, def: [f:-x/2-1/x, 0.3, 4], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 3, fixed: true}},
  {type: functiongraph, def: [f:-x/2-1/x, -4, -0.3], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 3, fixed: true}},
  {type: functiongraph, def: [f:sqrt(x**2/4+1), -4, 4], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: [f:-sqrt(x**2/4+1), -4, 4], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, -1], [0, 1]], att: {straightFirst: false, straightLast: false, firstArrow: true, lastArrow: true, strokeColor: '#222222', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [0.15, 0.45, '2v'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.7, -0.35, 'Δ/v'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [0.15, 3.75, 'E/v'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'top'}},
  {type: text, def: [-4.7, 3.5, 'exact: ±√(Δ²/4 + v²)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [-4.7, 3.0, 'second order: ±(Δ/2 + v²/Δ)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [-4.7, 2.5, 'unperturbed: ±Δ/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', color: '#7a7f85'}}
]
```

**Fig. 0a** Avoided crossing of two coupled levels in units of the coupling $\energy{v}$. The exact eigenvalues (blue) stay a distance $2|\energy{v}|$ apart at $\energy{\Delta}=0$. The nondegenerate second-order result (red, dashed) agrees for $|\energy{\Delta}|\gg|\energy{v}|$ but diverges as $\energy{\Delta}\to0$.

### Two-dimensional harmonic oscillator

For a two-dimensional oscillator with common angular frequency $\signal{\omega}$, every level above the ground state is degenerate. The unperturbed Hamiltonian and a quadratic perturbation are
$$
H_0=\hbar\signal{\omega}(a_x^\dagger a_x+a_y^\dagger a_y+1),\qquad
V=\hbar\signal{\delta}
\begin{pmatrix}a_x^\dagger&a_y^\dagger\end{pmatrix}
\begin{pmatrix}K_{11}&K_{12}\\K_{21}&K_{22}\end{pmatrix}
\begin{pmatrix}a_x\\a_y\end{pmatrix}.
$$
Diagonalizing the quadratic form gives new ladder operators $\widetilde a_1,\widetilde a_2$ and angular frequencies $\signal{\omega}_j=\signal{\omega}+\signal{\kappa}_j$, with $\signal{\kappa}_j$ the eigenvalues of $\signal{\delta} K$. This is the same rotation as above, applied to the mode operators. In the standard oscillator form with a half quantum of energy per mode,
$$
H=\hbar\signal{\omega}_1(\widetilde a_1^\dagger\widetilde a_1+1/2)
+\hbar\signal{\omega}_2(\widetilde a_2^\dagger\widetilde a_2+1/2).
$$
For the displayed $V$, this form differs from $H_0+V$ by the additive constant $\hbar(\signal{\kappa}_1+\signal{\kappa}_2)/2$.

## Time-dependent perturbations and the evolution operator

### Sudden switching

Assume the perturbation $V(\mechanical{t})$ is small and look for an approximate solution. For an oscillator with
$$
H_0=\frac{\mechanical{p}^2}{2\mechanical{m}}+\frac{\mechanical{m}\signal{\omega}^2\mechanical{x}^2}{2},
$$
one example is a quartic term switched on at $\mechanical{t}_0$:
$$
V(\mechanical{t})=\frac{\energy{\lambda}}4\mechanical{x}^4\,\Theta(\mechanical{t}-\mechanical{t}_0).
$$
Immediately after the switch, the state has not changed yet. Expand the initial unperturbed state $\lvert i\rangle_0$ in eigenstates of the new Hamiltonian. The overlap coefficients give the amplitudes to find the system in those states after the switch.

![[Kyle Kabasares - Quantum Mechanics II - Sudden switching of a perturbation.png|**Fig. 1** The perturbation changes abruptly at the switching time.]]

### Evolution under a constant Hamiltonian

In the Schrödinger picture, the states evolve, while operators without explicit time dependence stay fixed. Expand the initial state as $\lvert\alpha,\mechanical{t}_0\rangle_S=\sum_n c_n\lvert n,\mechanical{t}_0\rangle$. Under the time-independent $H_0$,
$$
\begin{aligned}
i\hbar\frac{\partial}{\partial\mechanical{t}}\lvert\alpha,\mechanical{t}\rangle_S
&=H_0\lvert\alpha,\mechanical{t}\rangle_S,\\
\lvert\alpha,\mechanical{t}\rangle_S
&=e^{-iH_0(\mechanical{t}-\mechanical{t}_0)/\hbar}\lvert\alpha,\mechanical{t}_0\rangle_S\\
&=\sum_n c_n e^{-i\energy{E}_n^{(0)}(\mechanical{t}-\mechanical{t}_0)/\hbar}\lvert n,\mechanical{t}_0\rangle.
\end{aligned}
$$
Each eigenstate only collects a phase. The exponential is the evolution operator. With $\Delta\mechanical{t}=\mechanical{t}-\mechanical{t}_0$, its power series begins
$$
e^{-iH_0\Delta\mechanical{t}/\hbar}
=I-\frac{iH_0\Delta\mechanical{t}}{\hbar}
-\frac{H_0^2(\Delta\mechanical{t})^2}{2\hbar^2}
+\frac{iH_0^3(\Delta\mechanical{t})^3}{3!\hbar^3}+\cdots.
$$

Define the Schrödinger-picture evolution operator by
$$
\lvert\alpha,\mechanical{t}\rangle_S=U(\mechanical{t},\mechanical{t}_0)\lvert\alpha,\mechanical{t}_0\rangle_S,\qquad
i\hbar\frac{\partial U}{\partial\mechanical{t}}=H(\mechanical{t})U.
$$
For time-independent $H$, $U(\mechanical{t},\mechanical{t}_0)=e^{-iH(\mechanical{t}-\mechanical{t}_0)/\hbar}$. If the initial state is an eigenstate of $H$ with energy $\energy{E}$, the evolution is a multiplication by the phase $e^{-i\energy{E}(\mechanical{t}-\mechanical{t}_0)/\hbar}$.

### Time-dependent Hamiltonian and time ordering

If $H$ were a number, the solution would be $\exp[-(i/\hbar)\int_{\mechanical{t}_0}^{\mechanical{t}}H(\mechanical{t}')\,d\mechanical{t}']$. For operators, this is generally wrong, because $H$ at different times does not commute with itself. For example, take
$$
H(\mechanical{t})=\frac{\mechanical{p}^2}{2\mechanical{m}}
+\frac{\mechanical{m}\signal{\omega}^2\mechanical{x}^2}{2}
+\energy{\lambda}_n\mechanical{x}^n f(\mechanical{t}).
$$
The position-dependent terms commute with each other. With $[\mechanical{x},\mechanical{p}]=i\hbar$, the remaining commutator is
$$
[H(\mechanical{t}),H(\mechanical{t}')]
=\frac{in\hbar\energy{\lambda}_n}{2\mechanical{m}}
\bigl(\mechanical{x}^{n-1}\mechanical{p}+\mechanical{p}\mechanical{x}^{n-1}\bigr)
\bigl(f(\mechanical{t})-f(\mechanical{t}')\bigr).
$$
It is zero only if the envelope has the same value at both times.

The factorization $e^{A+B}=e^Ae^B$ is valid when $A$ and $B$ commute. For small $\epsilon$, the leading noncommuting correction is
$$
e^{\epsilon(A+B)}=e^{\epsilon A}e^{\epsilon B}
e^{-\epsilon^2[A,B]/2+O(\epsilon^3)}.
$$
The correction is second order in the step size. Thus split the time interval into short steps, where $H$ is almost constant, and compose the short-step propagators in chronological order, with the latest factor on the left:
$$
U(\mechanical{t},\mechanical{t}_0)=
U(\mechanical{t},\mechanical{t}-\Delta\mechanical{t})
U(\mechanical{t}-\Delta\mechanical{t},\mechanical{t}-2\Delta\mechanical{t})
\cdots U(\mechanical{t}_0+\Delta\mechanical{t},\mechanical{t}_0).
$$
In the limit of infinitely many steps, the time-ordering operator $\mathcal T$ gives the compact form
$$
U(\mechanical{t},\mechanical{t}_0)=
\mathcal T\exp\left[-\frac{i}{\hbar}
\int_{\mechanical{t}_0}^{\mechanical{t}}H(\mechanical{t}')\,d\mechanical{t}'\right].
$$
If $H(\mechanical{t})$ commutes with itself at all times, $\mathcal T$ has no effect and the ordinary exponential of the integral is correct. The expansion of this operator in powers of the perturbation is the Dyson series in [[Heisenberg and interaction pictures in perturbation calculations]].

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{E}_i^{(0)}$ | $\unit{J}$ | Unperturbed energy | Energy eigenvalue of state $i$ before adding the perturbation. |
| $\energy{V}_{ji}^{(0)}$ | $\unit{J}$ | Perturbation matrix element | Matrix element of $V$ between unperturbed states. |
| $\Delta\energy{E}_i$, $\energy{E}_{\widetilde i}$ | $\unit{J}$ | Energy shift and perturbed energy | First-order shift and energy of a state selected by diagonalization. |
| $\energy{V}_{ij}$, $\energy{V}_{\widetilde i\widetilde j}$ | $\unit{J}$ | Perturbation matrix elements | Entries in the original and rotated bases. |
| $\energy{\Delta}$ | $\unit{J}$ | Level splitting | Unperturbed energy difference of the two levels in the avoided-crossing example. |
| $\energy{v}$ | $\unit{J}$ | Coupling | Off-diagonal matrix element that couples the two levels. |
| $\energy{E}_\pm$, $\energy{E}_1$, $\energy{E}_2$ | $\unit{J}$ | Level energies | Exact and second-order energies of the two coupled levels. |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\signal{\omega}$, $\signal{\omega}_j$ | $\unit{rad\,s^{-1}}$ | Angular frequencies | Common unperturbed frequency and frequencies of the new oscillator modes. |
| $\signal{\delta}$, $\signal{\kappa}_j$ | $\unit{rad\,s^{-1}}$ | Frequency parameters | Perturbation scale and resulting shifts of the mode frequencies. |
| $\mechanical{t}$, $\mechanical{t}_0$, $\Delta\mechanical{t}$ | $\unit{s}$ | Time | Observation time, initial or switching time, and elapsed time. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Particle mass. |
| $\mechanical{x}$ | $\unit{m}$ | Position | Displacement along the oscillator axis. |
| $\mechanical{p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Momentum along the oscillator axis. |
| $\energy{\lambda}$ | $\unit{J\,m^{-4}}$ | Quartic coupling | Coefficient that sets the strength of the quartic potential. |
| $\energy{E}$, $\energy{E}_0$ | $\unit{J}$ | Energy eigenvalue | Energy of an eigenstate, and the common energy of the degenerate subspace. |
| $\energy{\lambda}_n$ | $\unit{J\,m^{-n}}$ | Power-law coupling | Coefficient of the perturbation proportional to the $n$th power of displacement. |
| $H$, $H_0$, $V$ | $\unit{J}$ | Hamiltonian operators | Full Hamiltonian, unperturbed Hamiltonian, and perturbation. |
| $C_{ii'}$ | $1$ | Expansion coefficients | Amplitudes of the perturbed state $\lvert i\rangle$ in the unperturbed basis. |
| $\epsilon$ | $1$ | Perturbation order parameter | Small parameter that counts the order of the perturbation. |
| $\alpha$ | $\unit{rad}$ | Mixing angle | Rotation angle that diagonalizes the perturbation in the degenerate subspace. |
| $a_x$, $a_y$ | $1$ | Ladder operators | Lowering operators of the two oscillator axes. |
| $K_{ij}$ | $1$ | Quadratic-form matrix | Dimensionless coefficients of the quadratic oscillator perturbation. |
| $U$ | $1$ | Evolution operator | Unitary operator that maps the state at $\mechanical{t}_0$ to the state at $\mechanical{t}$. |
| $\Theta$ | $1$ | Step function | Switches the quartic perturbation on at $\mechanical{t}_0$. |

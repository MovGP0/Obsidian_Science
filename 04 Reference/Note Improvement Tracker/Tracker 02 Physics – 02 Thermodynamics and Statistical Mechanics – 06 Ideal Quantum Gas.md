---
title: "Note Improvement Tracker – 02 Physics/02 Thermodynamics and Statistical Mechanics/06 Ideal Quantum Gas"
---

> [!TLDR]
> This note tracks the review of the 48 notes in `02 Physics/02 Thermodynamics and Statistical Mechanics/06 Ideal Quantum Gas`. It lists possible errors, the review status of each note, and the improvement suggestions.

Back to the index: [[Note Improvement Tracker]]

## Correctness findings

The review found 2 possible errors or notation conflicts. 2 of them are verified (2 fixed); the other 0 are not verified yet. Each item links to the full suggestion entry.

- [[#N1416|N1416]] Internal molecular modes and the ideal quantum gas: Symbol clashes: $\mu$ is both the reduced mass ${\mechanical{\mu}}$ (diatomic section) and the chemical potential ${\energy{\mu}}$. $V$ is both volume ${\mechanical{V}}$ and the bond potential ${\energy{V}}(r)$. $n$ is the vibrational quantum number, the number density, and (in the table) amount of substance. $P$ is both ${\mechanical{P}}_{\mathrm{cm}}$ and pressure. Rename them, for example $m_r$, $U(r)$, $v$ and $\mathbf p_{\mathrm{cm}}$. **Fixed:** Renamed reduced mass to m_r, bond potential to U(r) and U_eff, vibrational quantum number to v, P_cm to p_cm; added table rows for m_r, U, p_cm and p_rel
- [[#N1416|N1416]] Internal molecular modes and the ideal quantum gas: The quantity table has entries that are wrong for this note: $\mechanical{M}$ "Stellar mass" (here molecular mass, listed twice), $n$ in $\unit{mol}$, $\Omega$ "Multiplicity" (here ${\energy{\Omega}}$ is the grand potential), $g$ "Landé factor" (here internal degeneracy), and $\theta,\phi$ orientation angles and $P_{\mathrm{int}},P_{\mathrm{ext}}$, which never appear. Remove or correct these rows. **Fixed:** Removed Stellar mass, n in mol, Omega Multiplicity, Lande g, theta/phi rows; reduced pressure row to P

## Tracking table

Legend: **Status** is Rewritten when the suggestions were applied to the note. **Priority** shows how much a note gains from a rewrite. **Graph** and **Manim** show whether a plot or an animation is recommended.

| ID | Note | Status | Priority | Graph | Manim | Suggestions |
| --- | --- | --- | --- | --- | --- | --- |
| N1369 | [[06.00 Ideal Quantum Gas\|06.00 Ideal Quantum Gas]] | Analyzed | low | no | no | [[#N1369\|View]] |
| N1370 | [[06.01 Particle Indistinguishability in Quantum Mechanics\|06.01 Particle Indistinguishability in Quantum Mechanics]] | Analyzed | low | no | no | [[#N1370\|View]] |
| N1371 | [[06.01.01 The Indistinguishability Problem\|06.01.01 The Indistinguishability Problem]] | Analyzed | low | no | yes | [[#N1371\|View]] |
| N1372 | [[06.01.02 Consequences for the Wavefunction\|06.01.02 Consequences for the Wavefunction]] | Analyzed | low | yes | no | [[#N1372\|View]] |
| N1373 | [[06.01.03 Symmetrization and Antisymmetrization\|06.01.03 Symmetrization and Antisymmetrization]] | Analyzed | low | no | no | [[#N1373\|View]] |
| N1374 | [[06.02 Spin–Statistics Theorem - Bosons and Fermions\|06.02 Spin–Statistics Theorem - Bosons and Fermions]] | Analyzed | low | no | no | [[#N1374\|View]] |
| N1375 | [[06.03 Occupation Numbers and Fock Space\|06.03 Occupation Numbers and Fock Space]] | Analyzed | low | no | no | [[#N1375\|View]] |
| N1376 | [[06.03.01 Occupation-Number Representation\|06.03.01 Occupation-Number Representation]] | Analyzed | low | no | no | [[#N1376\|View]] |
| N1377 | [[06.03.02 Fock Space\|06.03.02 Fock Space]] | Analyzed | low | no | no | [[#N1377\|View]] |
| N1378 | [[06.03.03 Creation and Annihilation Operators - Notes\|06.03.03 Creation and Annihilation Operators - Notes]] | Analyzed | low | no | no | [[#N1378\|View]] |
| N1379 | [[06.04 Grand Partition Function for Quantum Particles\|06.04 Grand Partition Function for Quantum Particles]] | Analyzed | low | no | no | [[#N1379\|View]] |
| N1380 | [[06.04.01 Grand Canonical Ensemble\|06.04.01 Grand Canonical Ensemble]] | Analyzed | low | no | no | [[#N1380\|View]] |
| N1381 | [[06.04.02 Factorization over Individual Levels\|06.04.02 Factorization over Individual Levels]] | Analyzed | low | no | no | [[#N1381\|View]] |
| N1382 | [[06.04.03 Grand Partition Function for Fermions\|06.04.03 Grand Partition Function for Fermions]] | Analyzed | low | no | no | [[#N1382\|View]] |
| N1383 | [[06.04.04 Grand Partition Function for Bosons\|06.04.04 Grand Partition Function for Bosons]] | Analyzed | low | yes | no | [[#N1383\|View]] |
| N1384 | [[06.05 Derivation of Mean Occupation Distributions\|06.05 Derivation of Mean Occupation Distributions]] | Analyzed | low | no | no | [[#N1384\|View]] |
| N1385 | [[06.06 Fermi–Dirac Distribution\|06.06 Fermi–Dirac Distribution]] | Analyzed | low | no | no | [[#N1385\|View]] |
| N1386 | [[06.06.01 Derivation\|06.06.01 Derivation]] | Analyzed | low | no | no | [[#N1386\|View]] |
| N1387 | [[06.06.02 Properties of the Fermi–Dirac Distribution\|06.06.02 Properties of the Fermi–Dirac Distribution]] | Analyzed | medium | yes | yes | [[#N1387\|View]] |
| N1388 | [[06.07 Bose–Einstein Distribution\|06.07 Bose–Einstein Distribution]] | Analyzed | low | no | no | [[#N1388\|View]] |
| N1389 | [[06.07.01 Derivation\|06.07.01 Derivation]] | Analyzed | low | yes | no | [[#N1389\|View]] |
| N1390 | [[06.07.02 Properties of the Bose–Einstein Distribution\|06.07.02 Properties of the Bose–Einstein Distribution]] | Analyzed | medium | yes | no | [[#N1390\|View]] |
| N1391 | [[06.08 Classical Limit - Maxwell–Boltzmann Distribution\|06.08 Classical Limit - Maxwell–Boltzmann Distribution]] | Analyzed | low | no | no | [[#N1391\|View]] |
| N1392 | [[06.08.01 Derivation as a Limit of Quantum Statistics\|06.08.01 Derivation as a Limit of Quantum Statistics]] | Analyzed | low | yes | no | [[#N1392\|View]] |
| N1393 | [[06.08.02 Thermal de Broglie Wavelength\|06.08.02 Thermal de Broglie Wavelength]] | Analyzed | low | no | no | [[#N1393\|View]] |
| N1394 | [[06.08.03 Quantum Degeneracy Parameter\|06.08.03 Quantum Degeneracy Parameter]] | Analyzed | low | yes | no | [[#N1394\|View]] |
| N1395 | [[06.09 Density of States for a Free Particle\|06.09 Density of States for a Free Particle]] | Analyzed | low | no | no | [[#N1395\|View]] |
| N1396 | [[06.09.01 Motivation and Problem Formulation\|06.09.01 Motivation and Problem Formulation]] | Analyzed | low | yes | yes | [[#N1396\|View]] |
| N1397 | [[06.09.02 Density of States in Three Dimensions\|06.09.02 Density of States in Three Dimensions]] | Analyzed | low | no | no | [[#N1397\|View]] |
| N1398 | [[06.09.03 Density of States in Two Dimensions\|06.09.03 Density of States in Two Dimensions]] | Analyzed | low | no | no | [[#N1398\|View]] |
| N1399 | [[06.09.04 Density of States in One Dimension\|06.09.04 Density of States in One Dimension]] | Analyzed | low | yes | no | [[#N1399\|View]] |
| N1400 | [[06.09.05 Transition from a Sum to an Integral\|06.09.05 Transition from a Sum to an Integral]] | Analyzed | low | no | no | [[#N1400\|View]] |
| N1401 | [[06.10 Comparison of the Three Statistics\|06.10 Comparison of the Three Statistics]] | Analyzed | low | no | no | [[#N1401\|View]] |
| N1402 | [[06.10.01 Comparison Table\|06.10.01 Comparison Table]] | Analyzed | low | no | no | [[#N1402\|View]] |
| N1403 | [[06.10.02 Graphs of the Three Distributions\|06.10.02 Graphs of the Three Distributions]] | Analyzed | low | no | no | [[#N1403\|View]] |
| N1404 | [[06.10.03 Analysis of the Comparison\|06.10.03 Analysis of the Comparison]] | Analyzed | low | yes | no | [[#N1404\|View]] |
| N1405 | [[06.11 Grand Potential and the Fermi and Bose Functions\|06.11 Grand Potential and the Fermi and Bose Functions]] | Analyzed | medium | yes | no | [[#N1405\|View]] |
| N1406 | [[06.12 Equation of State and Degeneracy Pressure\|06.12 Equation of State and Degeneracy Pressure]] | Analyzed | low | yes | no | [[#N1406\|View]] |
| N1407 | [[06.13 Summary\|06.13 Summary]] | Analyzed | low | no | no | [[#N1407\|View]] |
| N1408 | [[06.99 Exercises\|06.99 Exercises]] | Analyzed | low | no | no | [[#N1408\|View]] |
| N1409 | [[06.01 Pressure and Energy of a Quantum Gas\|99 Exercises/06.01 Pressure and Energy of a Quantum Gas]] | Analyzed | low | no | no | [[#N1409\|View]] |
| N1410 | [[06.02 Ground-State Energy of a Fermi Gas\|99 Exercises/06.02 Ground-State Energy of a Fermi Gas]] | Analyzed | low | yes | no | [[#N1410\|View]] |
| N1411 | [[06.03 Grand Partition Function and Pressure\|99 Exercises/06.03 Grand Partition Function and Pressure]] | Analyzed | low | no | no | [[#N1411\|View]] |
| N1412 | [[06.04 Low-Temperature Fermi Heat Capacity\|99 Exercises/06.04 Low-Temperature Fermi Heat Capacity]] | Analyzed | low | yes | no | [[#N1412\|View]] |
| N1413 | [[06.05 Planck Blackbody Spectrum\|99 Exercises/06.05 Planck Blackbody Spectrum]] | Analyzed | low | yes | no | [[#N1413\|View]] |
| N1414 | [[06.06 Ordering of Occupation Distributions\|99 Exercises/06.06 Ordering of Occupation Distributions]] | Analyzed | low | no | no | [[#N1414\|View]] |
| N1415 | [[06.07 Ultrarelativistic Density of States\|99 Exercises/06.07 Ultrarelativistic Density of States]] | Analyzed | low | no | no | [[#N1415\|View]] |
| N1416 | [[Internal molecular modes and the ideal quantum gas\|Internal molecular modes and the ideal quantum gas]] | Rewritten | high | yes | no | [[#N1416\|View]] |

## Suggestions

### N1369

Note: [[06.00 Ideal Quantum Gas|06.00 Ideal Quantum Gas]]  
Priority: low · Graph: no · Manim: no

Clear chapter introduction with working links and a sensible reading route.

- [Intuition] Add the quantitative degeneracy criterion $n\lambda_{\mathrm{th}}^3\gtrsim1$ in the first paragraph, so "lower temperature or higher density" has a concrete meaning, and link it to \[\[06.08.03 Quantum Degeneracy Parameter\]\].

### N1370

Note: [[06.01 Particle Indistinguishability in Quantum Mechanics|06.01 Particle Indistinguishability in Quantum Mechanics]]  
Priority: low · Graph: no · Manim: no

Short hub that links the three subnotes; the second and third paragraphs are abstract for an entry page.

- [Simplify] Replace the paragraph "Use the following route..." with one plain sentence per subnote result (identical particles defined; exchange sign $\pm1$; Slater determinant and permanent-type symmetric sum).

### N1371

Note: [[06.01.01 The Indistinguishability Problem|06.01.01 The Indistinguishability Problem]]  
Priority: low · Graph: no · Manim: yes

Correct and readable conceptual note, but it has no formula or worked case to anchor the argument.

- [Example] Add the two-particle amplitude $\psi_a(x_1)\psi_b(x_2)\pm\psi_b(x_1)\psi_a(x_2)$ for well-separated packets $a,b$ and show that the cross term vanishes when the overlap is zero, making the "approximate labels" paragraph concrete.
- [Manim] Animate two Gaussian wave packets that approach, overlap and separate, showing $|\psi|^2$ for the symmetric and antisymmetric combinations side by side, so the loss of trackable labels during overlap is visible.

### N1372

Note: [[06.01.02 Consequences for the Wavefunction|06.01.02 Consequences for the Wavefunction]]  
Priority: low · Graph: yes · Manim: no

Correct argument with appropriate caveats on the phase assumption and anyons.

- [Graph] Plot $|\Psi_\pm(x_1,x_2)|^2$ for two 1D harmonic-oscillator orbitals ($n=0,1$) as 3D surfaces or contour plots over $x_1,x_2\in[-3,3]$, showing the antisymmetric node on the diagonal $x_1=x_2$ and the symmetric enhancement there.
- [Simplify] Shorten the "As a check" paragraph to one sentence; its interference point is better shown by the plot above.

### N1373

Note: [[06.01.03 Symmetrization and Antisymmetrization|06.01.03 Symmetrization and Antisymmetrization]]  
Priority: low · Graph: no · Manim: no

Correct constructions and normalization checks; the two-particle checks are given in words instead of formulas.

- [Example] Write the two-particle cases explicitly: $\Psi_S=\frac1{\sqrt2}[\phi_a(\xi_1)\phi_b(\xi_2)+\phi_b(\xi_1)\phi_a(\xi_2)]$, $\Psi_S=\phi_a(\xi_1)\phi_a(\xi_2)$ for equal orbitals, and the $2\times2$ determinant for fermions.
- [Structure] Move Remark 6.1 (sum over permutations with sign) directly after Eq. (6.1), since it parallels the bosonic formula given just before.

### N1374

Note: [[06.02 Spin–Statistics Theorem - Bosons and Fermions|06.02 Spin–Statistics Theorem - Bosons and Fermions]]  
Priority: low · Graph: no · Manim: no

Correct statement with an accurate citation and a useful particle table.

- [Example] Add one sentence on the observable consequence of the ⁴He/³He distinction (superfluid transition at 2.17 K versus a few millikelvin) to show why composite statistics matter.

### N1375

Note: [[06.03 Occupation Numbers and Fock Space|06.03 Occupation Numbers and Fock Space]]  
Priority: low · Graph: no · Manim: no

Short hub with a helpful two-particle counting test.

- [Structure] No change needed.

### N1376

Note: [[06.03.01 Occupation-Number Representation|06.03.01 Occupation-Number Representation]]  
Priority: low · Graph: no · Manim: no

Correct and clear, with a good level diagram (counts 6 bosons and 3 fermions as stated).

- [Example] Extend the two-particle count to a general rule: $N$ bosons in $g$ states give $\binom{N+g-1}{N}$ configurations, $N$ fermions give $\binom{g}{N}$, and compare with $g^N/N!$ for the classical count.
- [Simplify] Merge the note about lines denoting complete states (paragraph before the figure) into the figure caption.

### N1377

Note: [[06.03.02 Fock Space|06.03.02 Fock Space]]  
Priority: low · Graph: no · Manim: no

Correct and short, with a good four-state fermionic example.

- [Example] Write the four basis vectors of the two-mode fermionic example explicitly, $|00\rangle,|10\rangle,|01\rangle,|11\rangle$, and show the dimension $2^M$ of the fermionic Fock space for $M$ modes.

### N1378

Note: [[06.03.03 Creation and Annihilation Operators - Notes|06.03.03 Creation and Annihilation Operators - Notes]]  
Priority: low · Graph: no · Manim: no

Correct operator definitions with useful checks of the commutator and ordering sign.

- [Example] Write the two-mode fermion check as formulas: $\hat c_1^\dagger\hat c_2^\dagger|00\rangle=-|11\rangle$ and $\hat c_2^\dagger\hat c_1^\dagger|00\rangle=+|11\rangle$ (with the stated ordering convention), which shows $\{\hat c_1^\dagger,\hat c_2^\dagger\}=0$.
- [Simplify] Write the bosonic commutator check as $\hat a\hat a^\dagger|n\rangle-\hat a^\dagger\hat a|n\rangle=(n+1-n)|n\rangle$ instead of describing it in words.

### N1379

Note: [[06.04 Grand Partition Function for Quantum Particles|06.04 Grand Partition Function for Quantum Particles]]  
Priority: low · Graph: no · Manim: no

Clear hub that explains why the grand ensemble is used and why no Gibbs factorial appears.

- [Structure] No change needed.

### N1380

Note: [[06.04.01 Grand Canonical Ensemble|06.04.01 Grand Canonical Ensemble]]  
Priority: low · Graph: no · Manim: no

Correct and brief; the paragraph on normalization states the obvious at length.

- [Simplify] Replace the normalization paragraph with the explicit density operator $\hat\rho=e^{-\beta(\hat H-\mu\hat N)}/\Xi$ and the number equation $\langle N\rangle=k_{\mathrm B}T\,\partial\ln\Xi/\partial\mu$.

### N1381

Note: [[06.04.02 Factorization over Individual Levels|06.04.02 Factorization over Individual Levels]]  
Priority: low · Graph: no · Manim: no

Correct factorization with a good two-mode check of why the grand ensemble, not the canonical one, factorizes.

- [Example] Write the two-mode product explicitly, $(1+w_1)(1+w_2)=1+w_1+w_2+w_1w_2$ with $w_\alpha=e^{-\beta(\varepsilon_\alpha-\mu)}$, and identify each term with an occupation list.

### N1382

Note: [[06.04.03 Grand Partition Function for Fermions|06.04.03 Grand Partition Function for Fermions]]  
Priority: low · Graph: no · Manim: no

Correct and clear.

- [Structure] No change needed.

### N1383

Note: [[06.04.04 Grand Partition Function for Bosons|06.04.04 Grand Partition Function for Bosons]]  
Priority: low · Graph: yes · Manim: no

Correct, with a helpful numeric geometric-series check and a compact unified formula.

- [Graph] Plot the occupation probabilities $P(n)=(1-r)r^n$ as bars for $r=0.2,0.5,0.9$ ($n=0..15$) to show how the distribution broadens as $\mu$ approaches $\varepsilon_\alpha$.

### N1384

Note: [[06.05 Derivation of Mean Occupation Distributions|06.05 Derivation of Mean Occupation Distributions]]  
Priority: low · Graph: no · Manim: no

Correct and clear general formula with sign and unit checks.

- [Example] Add the companion variance formula $\langle(\Delta n_\alpha)^2\rangle=k_{\mathrm B}T\,\partial\langle n_\alpha\rangle/\partial\mu=\langle n_\alpha\rangle(1\mp\langle n_\alpha\rangle)$, which follows from the same derivative and is used later.

### N1385

Note: [[06.06 Fermi–Dirac Distribution|06.06 Fermi–Dirac Distribution]]  
Priority: low · Graph: no · Manim: no

Short hub with a good motivating question.

- [Structure] No change needed.

### N1386

Note: [[06.06.01 Derivation|06.06.01 Derivation]]  
Priority: low · Graph: no · Manim: no

Correct derivation with two independent checks.

- [Structure] No change needed; optionally write the "independent route" as the formula $\langle n\rangle=w/(1+w)$ with $w=e^{-\beta(\varepsilon-\mu)}$.

### N1387

Note: [[06.06.02 Properties of the Fermi–Dirac Distribution|06.06.02 Properties of the Fermi–Dirac Distribution]]  
Priority: medium · Graph: yes · Manim: yes

Correct properties (half occupation at $\mu$, slope $-\beta/4$, delta-function limit), but the key picture of the smeared step is missing.

- [Graph] Plot $n_{\mathrm{FD}}(\varepsilon)$ against $\varepsilon/\mu$ for $k_{\mathrm B}T/\mu=0,0.02,0.1,0.3$, and below it $-\partial n_{\mathrm{FD}}/\partial\varepsilon$ for the same temperatures, showing the width of about $4k_{\mathrm B}T$.
- [Manim] Animate $n_{\mathrm{FD}}$ as $T$ increases from 0, with the step rounding symmetrically about $\mu$ and particles moving from just below to just above $\mu$.
- [Example] Give a number: for copper, $\varepsilon_F\approx7\,\mathrm{eV}$ and $k_{\mathrm B}T\approx0.026\,\mathrm{eV}$ at 300 K, so only a fraction of order $k_{\mathrm B}T/\varepsilon_F\approx0.4\,\%$ of electrons can change occupation.

### N1388

Note: [[06.07 Bose–Einstein Distribution|06.07 Bose–Einstein Distribution]]  
Priority: low · Graph: no · Manim: no

Short hub with a good motivating question.

- [Structure] No change needed.

### N1389

Note: [[06.07.01 Derivation|06.07.01 Derivation]]  
Priority: low · Graph: yes · Manim: no

Correct derivation with sign and numeric checks.

- [Graph] Plot $n_{\mathrm{BE}}$, $n_{\mathrm{FD}}$ and $e^{-x}$ against $x=\beta(\varepsilon-\mu)\in[0.05,5]$ on a logarithmic vertical axis to show the divergence of $n_{\mathrm{BE}}$ as $x\to0^+$ and the common Boltzmann tail.

### N1390

Note: [[06.07.02 Properties of the Bose–Einstein Distribution|06.07.02 Properties of the Bose–Einstein Distribution]]  
Priority: medium · Graph: yes · Manim: no

Physically careful and correct, but the key small-gap result is given only in words and the limit equation drops the semantic macros.

- [Simplify] In "Chemical-potential constraint", replace the sentence "approximately thermal energy divided by that gap" with the displayed formula ${\mechanical{n}}_0\simeq {\thermal{k}}_B{\thermal{T}}/({\energy{\varepsilon}}_0-{\energy{\mu}})$ and its one-line derivation from $e^y-1\approx y$.
- [Structure] The limit in "Unbounded occupation" writes plain $\mu\to\varepsilon_\alpha^-$; use ${\energy{\mu}}$ and ${\energy{\varepsilon}}_\alpha$ like the rest of the note.
- [Example] Add a number: for $({\energy{\varepsilon}}_0-{\energy{\mu}})/({\thermal{k}}_B{\thermal{T}})=10^{-6}$ the ground state holds about $10^6$ particles, which shows how a macroscopic population arises without $\mu$ reaching $\varepsilon_0$.
- [Graph] Plot ${\mechanical{n}}_0$ against $y=\beta(\varepsilon_0-\mu)$ for $y\in[0.01,3]$ on log axes, together with the asymptote $1/y$, to show where the linear approximation holds.
- [Structure] The quantity table lists ${\mechanical{n}}_\alpha$ but the body uses ${\mechanical{n}}_{\mathrm{BE}}$ and the ground-state occupation; add both symbols to the table.

### N1391

Note: [[06.08 Classical Limit - Maxwell–Boltzmann Distribution|06.08 Classical Limit - Maxwell–Boltzmann Distribution]]  
Priority: low · Graph: no · Manim: no

Clear hub note that motivates the classical limit and links its three subsections correctly.

- [Simplify] The sentence "retain the identical-particle counting already built into quantum number states" is abstract; say concretely that it is the source of the $1/N!$ in the classical partition function.

### N1392

Note: [[06.08.01 Derivation as a Limit of Quantum Statistics|06.08.01 Derivation as a Limit of Quantum Statistics]]  
Priority: low · Graph: yes · Manim: no

Short and correct derivation with a good numerical error estimate; the error numbers are right ($0.009901$, $0.010101$).

- [Simplify] Introduce the helper $r$ as a displayed equation $r=e^{-{\thermal{\beta}}({\energy{\varepsilon}}-{\energy{\mu}})}$ and give the expansion $r/(1\pm r)=r\mp r^2+\dots$ explicitly, so the "opposite signs, order $r^2$" claim is visible.
- [Graph] Plot the ratios $n_{\mathrm{FD}}/n_{\mathrm{MB}}=1/(1+r)$ and $n_{\mathrm{BE}}/n_{\mathrm{MB}}=1/(1-r)$ against $x=\beta(\varepsilon-\mu)$ for $x\in[0.2,6]$, with a 1 % band, to show where the Maxwell–Boltzmann law is accurate.
- [Links] Link the "populated low-energy states" remark to \[\[06.08.03 Quantum Degeneracy Parameter\]\], where the criterion is turned into $n\lambda_T^3\ll1$.

### N1393

Note: [[06.08.02 Thermal de Broglie Wavelength|06.08.02 Thermal de Broglie Wavelength]]  
Priority: low · Graph: no · Manim: no

Correct and well checked (the $h/p=\sqrt\pi\lambda_T$ remark is right), with an existing scaling graph; it only lacks concrete magnitudes.

- [Example] Add typical values: for ⁴He at $300\,\mathrm K$, $\lambda_T\approx0.050\,\mathrm{nm}$; for an electron at $300\,\mathrm K$, $\lambda_T\approx4.3\,\mathrm{nm}$. Compare each with the spacing in a gas at $1\,\mathrm{atm}$ (about $3.4\,\mathrm{nm}$) and in a metal (about $0.2\,\mathrm{nm}$).
- [Simplify] Display the Gaussian integral behind Eq. (6.6), $\int_0^\infty\sqrt\varepsilon\,e^{-\beta\varepsilon}d\varepsilon=\tfrac{\sqrt\pi}2(k_BT)^{3/2}$, instead of saying only "evaluate the Gaussian integral".
- [Structure] The letter $g$ appears as ${\energy{g}}(\varepsilon)$ (density of states) and ${\mechanical{g}}_s$ (spin degeneracy) in the same note. This is fine, but the convention callout should say explicitly that $g_s$ is a pure number.

### N1394

Note: [[06.08.03 Quantum Degeneracy Parameter|06.08.03 Quantum Degeneracy Parameter]]  
Priority: low · Graph: yes · Manim: no

Correct and careful; the ⁴He ($5.61\,\mathrm K$) and electron ($2.58\times10^4\,\mathrm K$) degeneracy temperatures recompute exactly.

- [Graph] Add a log–log "degeneracy map" of number density ($10^{20}$ to $10^{36}\,\mathrm{m^{-3}}$) against temperature ($10^{-9}$ to $10^{8}\,\mathrm K$). Draw the lines $n\lambda_T^3=1$ for electrons and for ⁴He atoms, and mark air at STP, liquid He, copper electrons, white-dwarf electrons, and a cold-atom BEC.
- [Structure] ${\mechanical{n}}$ here is number density, while the neighbouring notes use ${\mechanical{n}}_\alpha$ for occupation. Add a one-line reminder at the definition so that readers do not mix the two.
- [Intuition] State the geometric picture directly: ${\mechanical{\eta}}=(\lambda_T/d)^3$, so "$\eta\sim1$" means that the thermal wavelength equals the mean spacing, which links to Fig. 6.2.

### N1395

Note: [[06.09 Density of States for a Free Particle|06.09 Density of States for a Free Particle]]  
Priority: low · Graph: no · Manim: no

Clear hub with correct links and a good geometric preview.

- [Structure] No change needed.

### N1396

Note: [[06.09.01 Motivation and Problem Formulation|06.09.01 Motivation and Problem Formulation]]  
Priority: low · Graph: yes · Manim: yes

Correct and readable set-up of periodic boundary conditions, but the central idea (a uniform $k$-grid with one state per cell of volume $(2\pi/L)^d$) is never stated as a formula or shown.

- [Simplify] Add the explicit statement that each allowed $\mathbf k$ occupies a cell of volume $(2\pi/{\mechanical{L}})^d$, so the number of states in $d^d k$ is $L^d\,d^dk/(2\pi)^d$. This is the bridge to 06.09.02, which currently starts from that formula without derivation.
- [Graph] Show a 2D lattice of allowed $(k_x,k_y)$ points, spaced $2\pi/L$, with a circle of radius $k$ and a thin shell, to illustrate state counting.
- [Manim] Animate a growing circle on the $k$-grid while a counter compares the number of enclosed lattice points with $\pi k^2/(2\pi/L)^2$, showing how the continuum count becomes accurate for large $k$.
- [Structure] The quantity table lists ${\signal{\phi}}_\alpha$ while the body uses ${\signal{\phi}}_{\mathbf k}$; align the subscript.

### N1397

Note: [[06.09.02 Density of States in Three Dimensions|06.09.02 Density of States in Three Dimensions]]  
Priority: low · Graph: no · Manim: no

Correct derivation (the prefactor $g_sV(2m)^{3/2}/(4\pi^2\hbar^3)$ checks) with useful scaling checks.

- [Simplify] Between the two lines of the aligned derivation, add the simplification step $4\pi/(2\pi)^3=1/(2\pi^2)$ and $2m\varepsilon\sqrt{m/2\varepsilon}=(2m)^{3/2}\sqrt\varepsilon/2$, so that the reader can reach Eq. (6.7) without scratch work.
- [Example] Add a magnitude: the number of states below $k_BT$ at $300\,\mathrm K$ for ⁴He in $1\,\mathrm{cm^3}$ is about $V/\lambda_T^3\sim10^{25}$, far more than the atoms in a dilute gas. This motivates the continuum treatment.

### N1398

Note: [[06.09.03 Density of States in Two Dimensions|06.09.03 Density of States in Two Dimensions]]  
Priority: low · Graph: no · Manim: no

Short, correct, and well explained, including the Jacobian-cancellation intuition.

- [Example] Mention a physical realization, such as a 2D electron gas in a GaAs heterostructure with $g_s=2$ and $m^*\approx0.067\,m_e$, where the constant density of states produces the step-like density of states of subbands.

### N1399

Note: [[06.09.04 Density of States in One Dimension|06.09.04 Density of States in One Dimension]]  
Priority: low · Graph: yes · Manim: no

Correct (the prefactor and the Bose integrability argument $\varepsilon^{d/2-2}$, integrable only for $d>2$, check), with a useful dimension-comparison remark.

- [Graph] Next to Remark 6.4, plot $g(\varepsilon)\propto\varepsilon^{-1/2}$, $\varepsilon^0$ and $\varepsilon^{1/2}$ on common normalized axes for $\varepsilon\in(0,4]$, so the three dimensions can be compared at a glance.
- [Structure] The quantity table lists ${\mechanical{n}}_\alpha$, but the note uses ${\mechanical{n}}_{\mathrm{BE}}$ only; rename the table entry.
- [Links] Link the "special role of three dimensions" sentence to \[\[08.02 Bose–Einstein Condensation\]\].

### N1400

Note: [[06.09.05 Transition from a Sum to an Integral|06.09.05 Transition from a Sum to an Integral]]  
Priority: low · Graph: no · Manim: no

Correct and explicit about total and per-volume densities, but its validity condition is stated without a number.

- [Example] Quantify the condition $k_BT\gg$ level spacing: for ⁴He in a $1\,\mathrm{cm}$ box the lowest spacing $\hbar^2(2\pi/L)^2/2m$ is about $8\times10^{-17}\,k_B\cdot300\,\mathrm K$, so the sum-to-integral step is excellent.
- [Structure] $\ln\Xi_\alpha$ in Eq. (6.9) is used without being defined here; add its explicit FD/BE form $\pm\ln(1\pm z e^{-\beta\varepsilon})$ or link to the note that defines it.
- [Structure] In the sentence "With total density of states $g$", use ${\energy{g}}$ for consistency with the macros.

### N1401

Note: [[06.10 Comparison of the Three Statistics|06.10 Comparison of the Three Statistics]]  
Priority: low · Graph: no · Manim: no

Clear hub; its distinction between a fixed $\mu$ and a fixed density is valuable.

- [Structure] No change needed.

### N1402

Note: [[06.10.01 Comparison Table|06.10.01 Comparison Table]]  
Priority: low · Graph: no · Manim: no

Accurate comparison table with good caveats; one cell is phrased awkwardly.

- [Simplify] In the "Chemical-potential condition" row, replace "No bosonic upper bound" for Fermi–Dirac with "Any real ${\energy{\mu}}$", which says the same thing positively.
- [Structure] In the quantity table, $\lambda_T$ in the ${\mechanical{\eta}}$ row lacks the ${\signal{}}$ macro, and $k_B$ in the ${\thermal{\beta}}$ row lacks ${\thermal{}}$.

### N1403

Note: [[06.10.02 Graphs of the Three Distributions|06.10.02 Graphs of the Three Distributions]]  
Priority: low · Graph: no · Manim: no

Good graph with a correct reconstruction point ($x=\ln2$ gives $1/3$, $1/2$, $1$).

- [Simplify] In the caption, say explicitly that the BE curve starts at $x\approx0.28$ only because it leaves the plotted range there, so readers do not read it as a physical cutoff.

### N1404

Note: [[06.10.03 Analysis of the Comparison|06.10.03 Analysis of the Comparison]]  
Priority: low · Graph: yes · Manim: no

Correct and clear analysis; the $n_{\mathrm{MB}}=1/2$ check is right.

- [Graph] Plot the ratios $n_{\mathrm{BE}}/n_{\mathrm{MB}}=1/(1-n_{\mathrm{MB}})$ and $n_{\mathrm{FD}}/n_{\mathrm{MB}}=1/(1+n_{\mathrm{MB}})$ against $n_{\mathrm{MB}}\in[0,0.9]$. This turns the "Quantum correction" formula into a picture of statistical attraction and repulsion.
- [Structure] The quantity table lists ${\mechanical{n}}_\alpha$, but the body uses ${\mechanical{n}}_{\mathrm{FD,BE,MB}}$; align the table.

### N1405

Note: [[06.11 Grand Potential and the Fermi and Bose Functions|06.11 Grand Potential and the Fermi and Bose Functions]]  
Priority: medium · Graph: yes · Manim: no

Correct results and a correct convergence discussion, but the number and pressure formulas are stated without the short derivation that justifies orders $3/2$ and $5/2$.

- [Simplify] Show the substitution explicitly: $N=\int g(\varepsilon)n\,d\varepsilon=A_{3D}(k_BT)^{3/2}\Gamma(3/2)f_{3/2}(z)$ and $A_{3D}(k_BT)^{3/2}\Gamma(3/2)=g_sV/\lambda_T^3$. Without this, the "counting meaning" paragraph has nothing to point to.
- [Graph] Plot $f_{3/2}(z)$, $g_{3/2}(z)$ and $z$ for $z\in[0,1]$ (and $f_{3/2}$ to $z=5$). Mark $g_{3/2}(1)\approx2.612$ to show the bounded Bose excited-state capacity that leads to condensation.
- [Example] Add the leading series $f_\ell(z)=z-z^2/2^\ell+\dots$, $g_\ell(z)=z+z^2/2^\ell+\dots$. Remark 6.6 then follows immediately, and the series connects to the second virial correction.
- [Structure] The note uses $g$ for the Bose function $g_\ell$ and for the spin degeneracy ${\mechanical{g}}_s$. It also uses ${\energy{\Phi}}$ for the grand potential, while the companion lecture note uses ${\energy{\Omega}}$. Add a notation remark.

### N1406

Note: [[06.12 Equation of State and Degeneracy Pressure|06.12 Equation of State and Degeneracy Pressure]]  
Priority: low · Graph: yes · Manim: no

Correct and concrete; the copper numbers recompute ($\varepsilon_F=6.99\,\mathrm{eV}$, $T_F=8.1\times10^4\,\mathrm K$, $P_0=3.8\times10^{10}\,\mathrm{Pa}$).

- [Graph] Plot $P$ against $n$ on log–log axes. Show the degeneracy line $P_0=\tfrac25n\varepsilon_F$ (slope $5/3$) together with classical isotherms $P=nk_BT$ for 300 K and $10^4$ K, to show where degeneracy pressure dominates.
- [Structure] The quantity table lists ${\mechanical{P}}$, ${\energy{\varepsilon}}$ and ${\mechanical{m}}$, but the body uses ${\mechanical{P}}_0$, ${\energy{\varepsilon}}_F$ and ${\mechanical{m}}_e$; add those symbols.
- [Simplify] In the Example, note that $(6\pi^2n/g_s)^{2/3}$ becomes $(3\pi^2n)^{2/3}$ for $g_s=2$, since the displayed numeric line silently changes the form.

### N1407

Note: [[06.13 Summary|06.13 Summary]]  
Priority: low · Graph: no · Manim: no

Accurate and well-structured summary; the two-state self-check (four bosonic configurations) is correct.

- [Links] "the Fermi-gas chapter" is not linked; use \[\[07.00 Fermi Gas\]\]. Consider linking the Bose–Einstein condensation, blackbody, and Debye mentions to \[\[08.02 Bose–Einstein Condensation\]\], \[\[08.04 Photon Gas and Blackbody Radiation\]\] and \[\[08.05 Phonons and the Debye Model\]\].

### N1408

Note: [[06.99 Exercises|06.99 Exercises]]  
Priority: low · Graph: no · Manim: no

Clear exercise hub with correct links and a helpful guided route.

- [Structure] The sentence about "supplied screenshots" with no answer key is workflow metadata; shorten it to "Worked solutions are added derivations, not from the source".

### N1409

Note: [[06.01 Pressure and Energy of a Quantum Gas|06.01 Pressure and Energy of a Quantum Gas]]  
Priority: low · Graph: no · Manim: no

Correct and well-explained integration-by-parts derivation that covers both statistics, including the boundary terms.

- [Example] Add a closing generalization: for dispersion $\varepsilon\propto k^s$ in $d$ dimensions, $PV=(s/d)U$. This recovers $2/3$ here and $1/3$ in Exercise 6.7, and links the two exercises.
- [Structure] The quantity table lists ${\mechanical{n}}_\alpha$, but the body uses ${\mechanical{n}}(\varepsilon)$. Also add $q$ and $A_{3D}$ as helper symbols in the text, or say that they are helpers.

### N1410

Note: [[06.02 Ground-State Energy of a Fermi Gas|06.02 Ground-State Energy of a Fermi Gas]]  
Priority: low · Graph: yes · Manim: no

Correct, compact, and well interpreted.

- [Graph] Plot $g(\varepsilon)\propto\sqrt\varepsilon$ with the area up to $\varepsilon_F$ shaded and a vertical line at the mean $3\varepsilon_F/5$. This shows why the mean lies above $\varepsilon_F/2$.

### N1411

Note: [[06.03 Grand Partition Function and Pressure|06.03 Grand Partition Function and Pressure]]  
Priority: low · Graph: no · Manim: no

Correct derivation; the prefactor $\tfrac23A_{3D}(k_BT)^{3/2}\Gamma(5/2)=g_sV/\lambda_T^3$ checks.

- [Simplify] In step 2, show the one-line prefactor check $\tfrac23\cdot\tfrac{3\sqrt\pi}{4}A_{3D}(k_BT)^{3/2}=g_sV/\lambda_T^3$, rather than asserting it.
- [Structure] $g_0$ (ground-mode degeneracy) lacks a macro and sits next to ${\mechanical{g}}_s$ and ${\energy{g}}(\varepsilon)$. Consider writing ${\mechanical{g}}_0$ and noting that it is a pure count.

### N1412

Note: [[06.04 Low-Temperature Fermi Heat Capacity|06.04 Low-Temperature Fermi Heat Capacity]]  
Priority: low · Graph: yes · Manim: no

Correct Sommerfeld derivation (the $\mu$ shift, the $\pi^2/6$ energy coefficient and $C_V=\tfrac{\pi^2}{2}Nk_BT/T_F$ all check); the numerical check ($3.29\%$) is right.

- [Graph] Plot $C_V/(Nk_B)$ against $T/T_F$ for $0$–$2$, using the exact numerical FD result, with the Sommerfeld line $\tfrac{\pi^2}2T/T_F$ and the classical plateau $3/2$. This shows where the linear law fails.
- [Links] Link the Sommerfeld expansion in step 1 to \[\[07.03.03 Sommerfeld Expansion\]\] for its derivation.

### N1413

Note: [[06.05 Planck Blackbody Spectrum|06.05 Planck Blackbody Spectrum]]  
Priority: low · Graph: yes · Manim: no

Correct and clear derivation with useful limiting cases.

- [Graph] Plot the dimensionless spectrum $x^3/(e^x-1)$ for $x=h\nu/k_BT\in[0,12]$ with the Rayleigh–Jeans curve $x^2$ and the Wien curve $x^3e^{-x}$. Mark the peak at $x\approx2.821$.
- [Links] Link to \[\[08.04.02 Density of States and the Planck Spectrum\]\] and \[\[08.04.04 Wien Displacement Law\]\] for the continuation.

### N1414

Note: [[06.06 Ordering of Occupation Distributions|06.06 Ordering of Occupation Distributions]]  
Priority: low · Graph: no · Manim: no

Correct and complete elementary proof with a good domain caveat.

- [Links] No change needed; optionally link to \[\[06.10.02 Graphs of the Three Distributions\]\], whose figure shows the same ordering.

### N1415

Note: [[06.07 Ultrarelativistic Density of States|06.07 Ultrarelativistic Density of States]]  
Priority: low · Graph: no · Manim: no

Correct derivation of $g\propto\varepsilon^2$ and $PV=U/3$, including the classical check $\langle\varepsilon\rangle=3k_BT$.

- [Structure] $g_{\mathrm{rel}}$ is written without the ${\energy{}}$ macro, although the quantity table lists ${\energy{g}}(\varepsilon)$; use ${\energy{g}}_{\mathrm{rel}}$ in the text and the table.
- [Links] Link the photon remark to \[\[06.05 Planck Blackbody Spectrum\]\] (same $\varepsilon^2$ density with $g_s=2$).

### N1416

Note: [[Internal molecular modes and the ideal quantum gas|Internal molecular modes and the ideal quantum gas]]  
Priority: high · Graph: yes · Manim: no

The derivations are correct (the rotational limits, the small-fugacity virial correction $1\pm n\lambda^3/(2^{5/2}g)$ and $PV=\tfrac23E$ check), but the note mixes transcription commentary into the physics and has several symbol clashes and a wrong quantity table.

- [Correctness] Symbol clashes: $\mu$ is both the reduced mass ${\mechanical{\mu}}$ (diatomic section) and the chemical potential ${\energy{\mu}}$. $V$ is both volume ${\mechanical{V}}$ and the bond potential ${\energy{V}}(r)$. $n$ is the vibrational quantum number, the number density, and (in the table) amount of substance. $P$ is both ${\mechanical{P}}_{\mathrm{cm}}$ and pressure. Rename them, for example $m_r$, $U(r)$, $v$ and $\mathbf p_{\mathrm{cm}}$.
- [Correctness] The quantity table has entries that are wrong for this note: $\mechanical{M}$ "Stellar mass" (here molecular mass, listed twice), $n$ in $\unit{mol}$, $\Omega$ "Multiplicity" (here ${\energy{\Omega}}$ is the grand potential), $g$ "Landé factor" (here internal degeneracy), and $\theta,\phi$ orientation angles and $P_{\mathrm{int}},P_{\mathrm{ext}}$, which never appear. Remove or correct these rows.
- [Simplify] Move the transcription remarks ("The margin cites Pathria page 142", "The handwritten derivative drops a superscript", "The handwritten prefactor is incomplete", "written $z$ in the notebook") into one source-notes callout so that the physics reads continuously.
- [Simplify] The "Internal modes of diatomic molecules" section repeats the rotational partition function and limits from "Diatomic molecule". Merge the two, and say clearly that the heat-capacity sketch marked "vibr." with $T_0\approx85\,\mathrm K$ refers to the rotational scale of H₂ ($\theta_{\mathrm{rot}}\approx85\,\mathrm K$, while $\theta_{\mathrm{vib}}\approx6300\,\mathrm K$). Also note that Dulong–Petit is a solid-state law and is only an analogy here.
- [Graph] Add a native plot of $C/(Nk_B)$ against $T/\theta$ for the rotor (exact sum, showing the overshoot near $T\approx0.8\,\theta_{\mathrm{rot}}$) and for the oscillator, $(x/2)^2/\sinh^2(x/2)$ with $x=\theta_{\mathrm{vib}}/T$. This would complement the hand-drawn Figs. 10–11 quantitatively.
- [Links] Link the relativistic exercise prompts to \[\[06.07 Ultrarelativistic Density of States\]\] and the $PV=\tfrac23E$ result to \[\[06.01 Pressure and Energy of a Quantum Gas\]\]. Also use ${\signal{c}}$ for the speed of light as the chapter does, instead of ${\mechanical{c}}$.

**Rewrite applied:** collected the transcription remarks (Pathria page, dropped superscript, incomplete prefactor, reversed exponent, z vs x, n vs n^(2/3)) in one source-notes callout; merged "Internal modes of diatomic molecules" into "Diatomic molecule" with θ_rot and θ_vib defined, stated that the "vibr."-marked sketch with T0 ≈ 85 K is the rotational scale of H₂ (θ_rot ≈ 85 K, θ_vib ≈ 6300 K), noted the ortho/para caveat for H₂ and that Dulong–Petit is a solid-state law used only as an analogy; added the vibrational heat capacity formula and the rotor overshoot (1.10 at 0.81 θ_rot); linked the relativistic exercises to \[\[06.07 Ultrarelativistic Density of States\]\] and PV = 2/3 E to \[\[06.01 Pressure and Energy of a Quantum Gas\]\] and explained why PV = 2/3 E holds for any statistics; explained the sign of the quantum pressure correction; c now \signal{c}; updated TLDR and quantity table (Hamiltonian row fixed; θ, C_rot, C_vib, Z factors, E_lv, A_point, ρ_m, φ_i, X added)  
**Skipped:** none  
**New graphs:** 1 (Fig. 10a, C/(Nk_B) for the rotor from the exact sum against T/θ_rot and for the oscillator (x/2)²/sinh²(x/2) against T/θ_vib; hand-drawn Figs. 10–11 kept) · **New animations:** 0

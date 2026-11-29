---
title: "Spinors in Physics"
---

> [!TLDR]
> The elementary particles of the Standard Model are fermions with spin 1/2, described by spinor fields, and bosons with spin 1 or 0, described by vector and scalar fields.

## Standard Model particles by spin

The spin of a particle decides which kind of field describes it. A field with spin 0 has one component (scalar), a field with spin 1 is a vector, and a field with spin 1/2 is a spinor.

| Particles | Spin | Type | Field (representation) |
| --- | --- | --- | --- |
| Quarks: up, down, charm, strange, top, bottom | $\frac12$ | Fermions (matter) | Dirac spinor (bispinor, four components) |
| Charged leptons: electron, muon, tau | $\frac12$ | Fermions (matter) | Dirac spinor (bispinor, four components) |
| Neutrinos: electron, muon, tau neutrino | $\frac12$ | Fermions (matter) | Left-handed Weyl spinor (two components) in the minimal Standard Model; with mass, a Dirac or a Majorana spinor |
| Photon, 8 gluons, W⁺, W⁻, Z⁰ | $1$ | Gauge bosons (force carriers) | Vector field |
| Higgs boson | $0$ | Scalar boson | Scalar field |

Each fermion also has an antiparticle with the same spin. The antiparticle is described by the same spinor field.

Notes on the table:

- A Dirac spinor is a pair of Weyl spinors with opposite handedness. A Dirac fermion has both handedness components and can have a mass through the Higgs field (see [[Dirac Equation]]).
- Neutrinos have a small mass, but the minimal Standard Model has no right-handed neutrino. It is not known whether neutrinos are Dirac or Majorana particles (a Majorana particle is its own antiparticle).
- The **Higgs boson** is not a force carrier in the same sense as the gauge bosons. The gauge bosons come from the gauge symmetries of the forces. The Higgs field gives mass to the W and Z bosons and, through its couplings, to the fermions.
- The graviton (spin 2) is a hypothetical particle and is not part of the Standard Model.

## Bosons

- Integer spin.
- The spin quantum number $s$ is an integer. The maximum projection of the intrinsic angular momentum is $s\mechanical{\hbar}$, and its magnitude is $\sqrt{s(s+1)}\,\mechanical{\hbar}$.
- Their fields are not spinors (scalars for $s = 0$, vectors for $s = 1$).
- Many particles can be in the same state at the same time
  (see [[Spin-Statistics-Theorem]]).

## Fermions

- Half-integer spin.
- The spin quantum number is $s = \frac{n}{2}$, where $n$ is an odd integer. The maximum projection of the intrinsic angular momentum (spin) is $s\mechanical{\hbar}$, and its magnitude is $\sqrt{s(s+1)}\,\mechanical{\hbar}$.
- Their wave functions are spinors. A rotation by $2\pi$ changes their sign (see [[Spinors]]).
- Dirac fermions (quarks and charged leptons) are described by a bispinor field. Neutrinos are described by Weyl spinors, or by Majorana spinors if they are their own antiparticles.
- Two identical fermions cannot be in the same state at the same time
  (see [[Spin-Statistics-Theorem]] and [[Pauli Exclusion Principle]]).

> [!seealso]
> [[Dirac Equation]]

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $s$ | $1$ | Spin quantum number | The quantum number of the intrinsic angular momentum of the particle. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | The unit of angular momentum. |

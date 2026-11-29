---
title: "Dirac Equation"
---

> [!TLDR]
> The Dirac equation is the relativistic wave equation of a spin-1/2 particle such as the electron. It is first order in time and space, and this is possible only if the wave function is a four-component bispinor and the coefficients $\gamma^\mu$ are matrices.

$$
(i \mechanical{\hbar}\, \gamma^\mu \partial_\mu - \mechanical{m} \mechanical{c})\signal{\psi} = 0
$$

Here the wave function $\signal{\psi}$ is a **bispinor** field with four complex components:

$$
\signal{\psi} = \begin{bmatrix}
\signal{\psi_1} \\
\signal{\psi_2} \\
\signal{\psi_3} \\
\signal{\psi_4}
\end{bmatrix}
$$

In the Dirac representation of the matrices $\gamma^\mu$, we split $\signal{\psi}$ into an **upper** pair and a **lower** pair of components:

$$
\signal{\varphi} = \begin{bmatrix}
\signal{\psi_1} \\
\signal{\psi_2}
\end{bmatrix} \in ℂ^2,
\qquad
\signal{\chi} = \begin{bmatrix}
\signal{\psi_3} \\
\signal{\psi_4}
\end{bmatrix} \in ℂ^2
$$

Each pair is a two-component spinor, like the spin state in the [[Stern-Gerlach-Experiment]].

- For a particle at rest, the solutions with positive energy (the electron) have only upper components, and the solutions with negative energy (related to the positron) have only lower components.
- For a slow electron with the speed $\mechanical{v}$, the lower components are small, of the order of $\mechanical{v}/\mechanical{c}$ relative to the upper components. Thus $\signal{\varphi}$ is the *large* and $\signal{\chi}$ the *small* component. In the nonrelativistic limit, $\signal{\varphi}$ satisfies the Pauli equation.
- For a fast electron, both pairs mix. The split into "electron part" and "positron part" is then not valid.

In the Weyl (chiral) representation, the two pairs are instead the left-handed and the right-handed Weyl spinors.

## Derivation sketch

### Step 1: Mass shell

Start from the relativistic relation between energy and momentum. With the four-momentum $\mechanical{p^\mu} = (\energy{E}/\mechanical{c}, \mechanical{\mathbf p})$ and the metric signature $(+,-,-,-)$, Lorentz invariance gives the **mass shell**

$$
\mechanical{p^\mu} \mechanical{p_\mu} = \frac{\energy{E}^2}{\mechanical{c}^2} - \mechanical{\mathbf p}^2 = (\mechanical{m}\mechanical{c})^2 .
$$

### Step 2: Quantum operators

Replace energy and momentum with the **quantum energy–momentum operators**

$$
\hat{\mechanical{p}}_\mu = i\mechanical{\hbar}\, \partial_\mu .
$$

For $\mu = 0$, this is $\hat{\energy{E}} = i\mechanical{\hbar}\,\partial/\partial \signal{t}$. For the spatial components, $\hat{\mechanical{p}}_j = i\mechanical{\hbar}\,\partial_j$ is the same as $\hat{\mechanical{\mathbf p}} = -i\mechanical{\hbar}\nabla$, because $\mechanical{p_j} = -\mechanical{p^j}$ in this signature.

If we use the mass shell directly, we get the **Klein–Gordon equation**

$$
\left(\mechanical{\hbar}^2\, \partial^\mu \partial_\mu + \mechanical{m}^2\mechanical{c}^2\right)\signal{\psi} = 0 .
$$

It is second order in time and describes particles with spin 0. Dirac wanted an equation that is **first order in time**, like the Schrödinger equation. Relativity treats time and space equally, so the equation must then also be **first order in space**.

### Step 3: Factorize the mass shell

Find a linear expression $\gamma^\mu \mechanical{p_\mu}$ whose square gives the mass shell. Multiply the two factors:

$$
(\gamma^\mu \mechanical{p_\mu} + \mechanical{m}\mechanical{c})(\gamma^\nu \mechanical{p_\nu} - \mechanical{m}\mechanical{c}) = \gamma^\mu\gamma^\nu \mechanical{p_\mu}\mechanical{p_\nu} - \mechanical{m}^2\mechanical{c}^2 .
$$

The terms with $\mechanical{m}\mechanical{c}$ cancel. The product $\mechanical{p_\mu}\mechanical{p_\nu}$ is symmetric in $\mu$ and $\nu$, so only the symmetric part of $\gamma^\mu\gamma^\nu$ contributes:

$$
\gamma^\mu\gamma^\nu \mechanical{p_\mu}\mechanical{p_\nu} = \frac{1}{2}\{\gamma^\mu,\gamma^\nu\}\, \mechanical{p_\mu}\mechanical{p_\nu} .
$$

This is equal to $\mechanical{p^\mu}\mechanical{p_\mu} = \eta^{\mu\nu}\mechanical{p_\mu}\mechanical{p_\nu}$ for every momentum only if the **Clifford relation** is true:

$$
\{\gamma^\mu,\gamma^\nu\} = \gamma^\mu\gamma^\nu + \gamma^\nu\gamma^\mu = 2\eta^{\mu\nu} .
$$

Then

$$
\mechanical{p^\mu} \mechanical{p_\mu} - \mechanical{m}^2\mechanical{c}^2 = (\gamma^\mu \mechanical{p_\mu} + \mechanical{m}\mechanical{c})(\gamma^\nu \mechanical{p_\nu} - \mechanical{m}\mechanical{c}) .
$$

### Step 4: Why matrices and four components

Ordinary numbers commute, so they cannot satisfy $\gamma^\mu\gamma^\nu = -\gamma^\nu\gamma^\mu$ for $\mu \neq \nu$. Thus the $\gamma^\mu$ must be matrices. The smallest matrices that satisfy the Clifford relation for four space-time directions are $4\times4$ matrices. Thus the wave function must have four components: it is a bispinor.

### Step 5: The Dirac equation

Any solution of the first-order equation $(\gamma^\nu \hat{\mechanical{p}}_\nu - \mechanical{m}\mechanical{c})\signal{\psi} = 0$ also satisfies the mass shell, because of the factorization above. With $\hat{\mechanical{p}}_\nu = i\mechanical{\hbar}\partial_\nu$, the equation becomes

$$
(i\mechanical{\hbar}\,\gamma^\mu\partial_\mu - \mechanical{m}\mechanical{c})\signal{\psi} = 0 .
$$

> [!Note]
> Each component of a solution of the Dirac equation also satisfies the Klein–Gordon equation. The Dirac equation adds the matrix structure: the four components transform as a bispinor under Lorentz transformations, and the equation describes particles with spin 1/2 (fermions).

## Spin-Statistics Theorem

The Dirac equation describes particles with spin 1/2. By the spin–statistics theorem, these particles are fermions:

![[Spin-Statistics-Theorem#Statement]]

See [[Spin-Statistics-Theorem]] for the exchange rule and the Pauli exclusion principle.

## References

- [Deriving the Dirac Equation](https://youtu.be/CbYFanAGsSM?si=ZicIp-_YOxhacJrb)
- [Space-Time Algebra by David Hestenes](https://link.springer.com/book/10.1007/978-3-319-18413-5)
- [Pauli and the Spin-Statistics Theorem](https://www.worldscientific.com/worldscibooks/10.1142/3457?srsltid=AfmBOor5Py4vjdm-Y_ER1asiZplHluFd6__rDx5CCWlbYPQ8_UWGUyAs#t=aboutBook)

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\signal{\psi}$, $\signal{\psi_1}$ … $\signal{\psi_4}$, $\signal{\varphi}$, $\signal{\chi}$ | $\unit{m^{-3/2}}$ | Bispinor wave function | The four-component wave function and its upper and lower two-component parts, normalized to one particle. |
| $\gamma^\mu$ | $1$ | Dirac matrices | The $4\times4$ matrices that satisfy the Clifford relation. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The rest mass of the particle. |
| $\mechanical{c}$ | $\unit{m/s}$ | Speed of light | The speed of light in a vacuum. |
| $\mechanical{v}$ | $\unit{m/s}$ | Speed | The speed of the particle. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | The Planck constant divided by $2\pi$. |
| $\mechanical{p^\mu}$, $\mechanical{p_\mu}$, $\mechanical{\mathbf p}$ | $\unit{kg\,m/s}$ | Momentum | The four-momentum (contravariant and covariant components) and the three-momentum. |
| $\energy{E}$ | $\unit{J}$ | Energy | The total relativistic energy of the particle. |
| $\signal{t}$ | $\unit{s}$ | Time | The time coordinate. |
| $\eta^{\mu\nu}$ | $1$ | Minkowski metric | The metric with the signature $(+,-,-,-)$. |

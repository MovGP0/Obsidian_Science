---
title: "Spin Angular Momentum"
---

> [!TLDR]
> Spin is an intrinsic angular momentum of a particle. For spin ½, each spin component has only the two values $\pm\mechanical{\hbar}/2$, and the Pauli matrices give the spin operators.

This note gives a short, self-contained overview of spin ½. The course chapter [[10.00 Spin]] gives the full treatment, and [[22.07 Angular Momentum and Spin]] lists the main formulas.

## Motivation: the Stern–Gerlach result

In the [[Stern-Gerlach-Experiment|Stern–Gerlach experiment]], a beam of silver atoms moves through an inhomogeneous magnetic field. Each atom has a magnetic moment $\magnetic{\boldsymbol\mu}$. The field gradient pushes the atom with the force

$$
\mechanical{F_z}=\magnetic{\mu_z}\,\frac{\partial\magnetic{B_z}}{\partial z}. \tag{1}
$$

**Classical prediction.** If the moments point in random directions, $\magnetic{\mu_z}$ takes all values between $-\lvert\magnetic{\boldsymbol\mu}\rvert$ and $+\lvert\magnetic{\boldsymbol\mu}\rvert$. The beam then spreads into one continuous band.

**Observation.** The beam splits into exactly two separate spots.

Thus the component $\magnetic{\mu_z}$ has only two possible values. The orbital angular momentum of a silver atom in its ground state is zero, so the moment does not come from orbital motion. The moment comes from the spin of the one unpaired electron. Spin is an angular momentum that the particle has even at rest. It is not a literal rotation of a small sphere.

## Spin as angular momentum

Spin uses the same algebra as all angular momenta (see [[10.01 Algebraic Definition]] and [[09.00 Orbital Angular Momentum]]). The spin components are Hermitian operators with

$$
[\mechanical{\hat S_x},\mechanical{\hat S_y}]=i\mechanical{\hbar}\,\mechanical{\hat S_z} \tag{2}
$$

and the cyclic permutations of $x,y,z$. From this algebra alone, the eigenvalues are

$$
\mechanical{\hat{\mathbf S}^2}\lvert s,m_s\rangle=\mechanical{\hbar}^2 s(s+1)\lvert s,m_s\rangle,
\qquad
\mechanical{\hat S_z}\lvert s,m_s\rangle=m_s\mechanical{\hbar}\lvert s,m_s\rangle, \tag{3}
$$

with $m_s=-s,-s+1,\ldots,s$. Orbital angular momentum allows only integer quantum numbers, because the wave function must be single-valued in the azimuth. Spin has no such wave function, so half-integer values are also possible. Electrons, protons, and neutrons have $s=1/2$.

For $s=1/2$, there are $2s+1=2$ values $m_s=\pm1/2$. This agrees with the two spots.

## Spin ½: states and Pauli matrices

A spin-½ state is a vector with two complex components. Use the eigenstates of $\mechanical{\hat S_z}$ as the basis:

$$
\lvert+\rangle=\lvert\uparrow\rangle=\begin{pmatrix}1\\0\end{pmatrix},
\qquad
\lvert-\rangle=\lvert\downarrow\rangle=\begin{pmatrix}0\\1\end{pmatrix}. \tag{4}
$$

The spin operators are $\mechanical{\hat S_i}=(\mechanical{\hbar}/2)\,\sigma_i$, where the **Pauli matrices** are

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}. \tag{5}
$$

Important properties (see [[10.02 Spin ½ and the Pauli Matrices]]):

- $\sigma_i^2=I$, so each $\sigma_i$ has the eigenvalues $\pm1$. Each spin component therefore has the eigenvalues $\pm\mechanical{\hbar}/2$.
- $[\sigma_i,\sigma_j]=2i\varepsilon_{ijk}\sigma_k$. With $\mechanical{\hat S_i}=(\mechanical{\hbar}/2)\sigma_i$, this gives Eq. (2): $(\mechanical{\hbar}/2)^2\,2i\sigma_z=i\mechanical{\hbar}\,(\mechanical{\hbar}/2)\sigma_z$.
- $\mechanical{\hat{\mathbf S}^2}=(\mechanical{\hbar}^2/4)(\sigma_x^2+\sigma_y^2+\sigma_z^2)=\tfrac34\mechanical{\hbar}^2 I$. This agrees with $s(s+1)=3/4$ in Eq. (3).

> [!note]
> The length of the spin vector is $\sqrt{3/4}\,\mechanical{\hbar}\approx0.87\,\mechanical{\hbar}$. This is larger than the largest component $\mechanical{\hbar}/2$. Thus the spin never points exactly along an axis: the two other components cannot both be zero.

### Eigenstates along other axes

The eigenvectors of $\sigma_x$ and $\sigma_y$ are

$$
\lvert\pm x\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\\pm1\end{pmatrix},
\qquad
\lvert\pm y\rangle=\frac1{\sqrt2}\begin{pmatrix}1\\\pm i\end{pmatrix}. \tag{6}
$$

A general normalized state is a **spinor**

$$
\lvert\signal{\chi}\rangle=a\lvert+\rangle+b\lvert-\rangle,
\qquad
\lvert a\rvert^2+\lvert b\rvert^2=1. \tag{7}
$$

A measurement of $\mechanical{\hat S_z}$ gives $+\mechanical{\hbar}/2$ with probability $\lvert a\rvert^2$ and $-\mechanical{\hbar}/2$ with probability $\lvert b\rvert^2$. For a measurement along another axis, project onto the eigenstates of that axis. For example, the probability for $+\mechanical{\hbar}/2$ along $x$ is $\lvert\langle+x\vert\signal{\chi}\rangle\rvert^2$.

Up to a global phase, every spinor has the form $a=\cos(\theta/2)$, $b=e^{i\phi}\sin(\theta/2)$. The angles $\theta$ and $\phi$ give a point on the [[10.03 Bloch Sphere]], and the expectation vector $\langle\boldsymbol\sigma\rangle=(\sin\theta\cos\phi,\ \sin\theta\sin\phi,\ \cos\theta)$ points to that point.

### Worked example

Prepare the state with $\theta=60^\circ$ and $\phi=0$:

$$
\lvert\signal{\chi}\rangle=\cos 30^\circ\lvert+\rangle+\sin 30^\circ\lvert-\rangle
=\frac{\sqrt3}{2}\lvert+\rangle+\frac12\lvert-\rangle .
$$

- **Measurement along $z$.** $P(+\mechanical{\hbar}/2)=3/4$ and $P(-\mechanical{\hbar}/2)=1/4$. The mean value is $\langle\mechanical{\hat S_z}\rangle=(\mechanical{\hbar}/2)(3/4-1/4)=\mechanical{\hbar}/4=(\mechanical{\hbar}/2)\cos60^\circ$.
- **Measurement along $x$.** $\langle+x\vert\signal{\chi}\rangle=(\sqrt3/2+1/2)/\sqrt2$, so $P(+\mechanical{\hbar}/2)=(2+\sqrt3)/4\approx0.93$. The mean value is $\langle\mechanical{\hat S_x}\rangle=(\mechanical{\hbar}/2)\sin60^\circ\approx0.43\,\mechanical{\hbar}$.

Each single measurement gives only $+\mechanical{\hbar}/2$ or $-\mechanical{\hbar}/2$. Only the probabilities change with the direction of the state.

### Limiting case: incompatible components

The state $\lvert+\rangle$ gives $+\mechanical{\hbar}/2$ along $z$ with certainty. Along $x$, Eq. (6) gives $\lvert+\rangle=(\lvert+x\rangle+\lvert-x\rangle)/\sqrt2$, so both results have probability $1/2$. Because $\mechanical{\hat S_x}$ and $\mechanical{\hat S_z}$ do not commute, no state has definite values of both. A sequence of Stern–Gerlach analyzers shows this directly (see [[10.05 Stern–Gerlach Revisited]]).

## Spin and magnetic moment

The spin of a charged particle gives a magnetic moment. For the electron,

$$
\magnetic{\boldsymbol\mu}=-g_e\,\frac{\electric{e}}{2\mechanical{m_e}}\,\mechanical{\hat{\mathbf S}}, \qquad g_e\approx2.0023. \tag{8}
$$

The minus sign comes from the negative electron charge. In a field $\magnetic{\mathbf B}=\magnetic{B}\hat{\mathbf z}$, the energy is $\energy{E}=-\magnetic{\boldsymbol\mu}\cdot\magnetic{\mathbf B}=g_e\magnetic{\mu_B}\magnetic{B}\,m_s$ with the Bohr magneton $\magnetic{\mu_B}=\electric{e}\mechanical{\hbar}/(2\mechanical{m_e})\approx\quantity{9.274\times10^{-24}}{J\,T^{-1}}$. The two levels $m_s=\pm1/2$ are separated by $\Delta\energy{E}=g_e\magnetic{\mu_B}\magnetic{B}\approx2\magnetic{\mu_B}\magnetic{B}$. A spin that is not along $\magnetic{\mathbf B}$ precesses about the field (see [[10.04 Larmor Precession]]). The spin–orbit and hyperfine terms in the [[Hamiltonian of the Hydrogen Atom]] also come from spin magnetic moments.

## Rotations and the sign change

A rotation by the angle $\alpha$ about the unit axis $\hat{\mathbf n}$ acts on a spinor as

$$
R_{\hat{\mathbf n}}(\alpha)=\cos\frac{\alpha}{2}\,I-i\sin\frac{\alpha}{2}\,\boldsymbol\sigma\cdot\hat{\mathbf n}. \tag{9}
$$

For $\alpha=2\pi$, $R=-I$: one full turn changes the sign of the spinor. A global sign does not change any probability. Interference experiments with neutrons show the sign when only one part of a beam turns. Only a rotation by $4\pi$ gives the identity. See [[Unitary rotations of spinors and Pauli matrices]].

## Summary

- The Stern–Gerlach experiment shows two discrete values of the spin component.
- Spin obeys the angular momentum algebra, Eq. (2), and permits half-integer $s$.
- For spin ½, $\mechanical{\hat S_i}=(\mechanical{\hbar}/2)\sigma_i$, each component has the values $\pm\mechanical{\hbar}/2$, and $\mechanical{\hat{\mathbf S}^2}=\tfrac34\mechanical{\hbar}^2$.
- A spinor gives the probabilities for every measurement axis. Different spin components are incompatible.
- The spin magnetic moment causes Zeeman splitting and precession in a magnetic field.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\hat S_i},\mechanical{\hat{\mathbf S}}$ | $\unit{J\,s}$ | Spin | The intrinsic angular momentum operator and its component along axis $i$. |
| $\mechanical{\hat{\mathbf S}^2}$ | $\unit{J^2\,s^2}$ | Squared spin | The sum of the squared spin components. |
| $s,m_s$ | $1$ | Spin quantum numbers | The labels of the squared spin and its $z$ projection. |
| $\sigma_i,\langle\boldsymbol\sigma\rangle$ | $1$ | Pauli matrices and Bloch vector | The spin matrices and their expectation vector. |
| $\theta,\phi$ | $\unit{rad}$ | Bloch angles | The polar and azimuthal angles of the spin state. |
| $\lvert\signal{\chi}\rangle$ | $1$ | Spinor | The normalized two-component spin state. |
| $\magnetic{\boldsymbol\mu},\magnetic{\mu_z}$ | $\unit{J\,T^{-1}}$ | Magnetic moment | The magnetic dipole moment and its $z$ component. |
| $\magnetic{\mathbf B},\magnetic{B_z}$ | $\unit{T}$ | Magnetic flux density | The external field and its $z$ component. |
| $\mechanical{F_z}$ | $\unit{N}$ | Force | The force from the field gradient that deflects the atom. |
| $\energy{E},\Delta\energy{E}$ | $\unit{J}$ | Energy | The magnetic energy of a spin level and the level splitting. |
| $g_e$ | $1$ | Electron g-factor | The ratio that relates electron spin to its magnetic moment. |
| $\magnetic{\mu_B}$ | $\unit{J\,T^{-1}}$ | Bohr magneton | The natural unit of the electron magnetic moment. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | The magnitude of the electron charge. |
| $\mechanical{m_e}$ | $\unit{kg}$ | Electron mass | The rest mass of the electron. |
| $\alpha$ | $\unit{rad}$ | Rotation angle | The angle of the spinor rotation about $\hat{\mathbf n}$. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | The scale of angular momentum. |

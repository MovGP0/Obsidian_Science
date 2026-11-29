---
title: "Unitary rotations of spinors and Pauli matrices"
---

> [!TLDR]
> The Pauli matrices generate spin rotations $g=e^{-i\phi\,\widehat{\mathbf n}\cdot\boldsymbol\sigma/2}$ in $SU(2)$. Because of the half angle, a $2\pi$ rotation multiplies a spinor by $-1$ and only a $4\pi$ rotation restores it, so $SU(2)$ covers the rotation group $SO(3)$ twice.

A vector returns to itself after a rotation by $2\pi$. A spin-$1/2$ state does not: it changes sign. This note explains why. It builds spin rotations from the Pauli matrices, shows how they act on spinors and on ordinary vectors, and collects the spin operators. The last section keeps related material on coupled angular momenta from the same lectures. For the course treatment, see [[10.02 Spin ½ and the Pauli Matrices]] and [[10.03 Bloch Sphere]].

## Spin rotations from the Pauli matrices

### The group $SU(2)$

The rotation algebra has a two-dimensional (spinor) representation. It is a representation of $SU(2)$, which has the same local structure as $SO(3)$ and covers it twice. Start with the group $U(2)$ of $2\times2$ matrices with $U^\dagger U=I$. The determinant of this identity gives $|\det U|^2=1$, so $\det U=e^{i\alpha}$ for a real $\alpha$. The matrices with determinant one form the special unitary group $SU(2)$.

### Pauli matrices and the rotation matrix $g$

Use the Hermitian, traceless Pauli matrices. With the convention $[\sigma_x,\sigma_y]=2i\sigma_z$, they are

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Let $\boldsymbol\omega=\phi\widehat{\mathbf n}$ be the angle-axis parameter of the rotation. Then

$$
g=e^{-i\boldsymbol\omega\cdot\boldsymbol\sigma/2}
=I-\frac i2\boldsymbol\omega\cdot\boldsymbol\sigma
-\frac18(\boldsymbol\omega\cdot\boldsymbol\sigma)^2+\cdots.
$$

The Hermiticity of the Pauli matrices gives $g^\dagger g=I$. The determinant of $g$ is one, because the determinant of a matrix exponential is the exponential of its trace and the Pauli matrices are traceless.

The generators $T_i=\sigma_i/2$ obey $[T_i,T_j]=i\epsilon_{ijk}T_k$. This is the same algebra as the active rotation generators on three-component vectors (see [[Spatial rotations and the angular momentum generators#Rotations about different axes do not commute|the rotation generators]]). Thus small spin rotations compose like small spatial rotations. The difference appears only for large angles.

### Rotation about $z$ and the sign change at $2\pi$

The matrices $\sigma_i/2$ generate rotations of the spin components of a two-component wavefunction:

$$
\begin{pmatrix}\psi_\uparrow(\mechanical{\mathbf x})\\\psi_\downarrow(\mechanical{\mathbf x})\end{pmatrix}
=\psi_\uparrow(\mechanical{\mathbf x})\begin{pmatrix}1\\0\end{pmatrix}
+\psi_\downarrow(\mechanical{\mathbf x})\begin{pmatrix}0\\1\end{pmatrix}.
$$

For a spin rotation by $\phi$ about $\widehat{\mathbf n}$, the infinitesimal matrix is $I-i\phi\boldsymbol\sigma\cdot\widehat{\mathbf n}/2$, and the finite matrix is its exponential. About $z$, $\sigma_z^2=I$ separates the even and odd powers:

$$
e^{-i\phi\sigma_z/2}=\cos(\phi/2)I-i\sin(\phi/2)\sigma_z
=\begin{pmatrix}e^{-i\phi/2}&0\\0&e^{i\phi/2}\end{pmatrix}.
$$

The angle appears as $\phi/2$. Thus:

- At $\phi=2\pi$: $\cos\pi\,I-i\sin\pi\,\sigma_z=-I$. Every spinor changes sign.
- At $\phi=4\pi$: $\cos2\pi\,I-i\sin2\pi\,\sigma_z=+I$. The spinor returns to its start.

The state ray is the same at $2\pi$, so a measurement on the rotated spin alone cannot detect the sign. The sign becomes observable in interference. Split a beam into two paths, rotate the spin in one path only, and recombine the beams. The relative sign between the paths changes the interference pattern. Neutron interferometry experiments confirmed this $4\pi$ periodicity: a spin precession angle of $2\pi$ in one path gives a sign change in the interference term.

### Double cover

The matrices $g$ and $-g$ give the same spatial rotation (see the next section). A rotation by $\phi$ and a rotation by $\phi+2\pi$ are the same element of $SO(3)$, but they give $g$ and $-g$ in $SU(2)$. Thus each rotation of $SO(3)$ corresponds to two elements $\pm g$ of $SU(2)$. This is the double cover.

Fig. 1 shows the effect. The spin starts along $+x$, $\chi(0)=(1,1)^{\mathsf T}/\sqrt2$, and is rotated about $z$. Then

$$
\chi(\phi)=e^{-i\phi\sigma_z/2}\chi(0)=e^{-i\phi/2}\,\frac{1}{\sqrt2}\begin{pmatrix}1\\e^{i\phi}\end{pmatrix}.
$$

The relative phase $e^{i\phi}$ sets the direction of the Bloch vector, which returns after $2\pi$. The overall factor $e^{-i\phi/2}$ returns only after $4\pi$. (A spin along $+z$ would not move under a rotation about $z$, so the figure uses $+x$.)

```manim
const { Circle, Line, Arrow, Dot, Text, ValueTracker, FadeIn, Create, linear } = manim;

const CL = [-3.4, -0.2, 0], CR = [3.5, -0.2, 0];
const R = 1.9, r = 1.6, tilt = 0.35;
const bloch = (phi) => [CL[0] + R * Math.sin(phi), CL[1] - tilt * R * Math.cos(phi), 0];
const phase = (phi) => [CR[0] + r * Math.cos(-phi / 2), CR[1] + r * Math.sin(-phi / 2), 0];

const sphere = new Circle({ radius: R, color: '#64748b' }).moveTo(CL);
const equator = [];
for (let k = 0; k < 72; k++) {
  equator.push(new Line({ start: bloch(2 * Math.PI * k / 72), end: bloch(2 * Math.PI * (k + 1) / 72), color: '#475569', strokeWidth: 2 }));
}
const zAxis = new Arrow({ start: [CL[0], CL[1] - R - 0.2, 0], end: [CL[0], CL[1] + R + 0.4, 0], color: '#94a3b8', buff: 0, strokeWidth: 2 });
const zLab = new Text({ text: 'z', fontSize: 24, color: '#cbd5e1' }).moveTo([CL[0] + 0.25, CL[1] + R + 0.35, 0]);
const xLab = new Text({ text: 'x', fontSize: 24, color: '#cbd5e1' }).moveTo([CL[0] - 0.25, CL[1] - tilt * R - 0.35, 0]);
const yLab = new Text({ text: 'y', fontSize: 24, color: '#cbd5e1' }).moveTo([CL[0] + R + 0.3, CL[1], 0]);
const unit = new Circle({ radius: r, color: '#64748b' }).moveTo(CR);
const reAx = new Line({ start: [CR[0] - r - 0.3, CR[1], 0], end: [CR[0] + r + 0.3, CR[1], 0], color: '#475569', strokeWidth: 2 });
const imAx = new Line({ start: [CR[0], CR[1] - r - 0.3, 0], end: [CR[0], CR[1] + r + 0.3, 0], color: '#475569', strokeWidth: 2 });
const plus1 = new Text({ text: '+1', fontSize: 22, color: '#cbd5e1' }).moveTo([CR[0] + r + 0.35, CR[1] + 0.3, 0]);
const minus1 = new Text({ text: '-1', fontSize: 22, color: '#cbd5e1' }).moveTo([CR[0] - r - 0.35, CR[1] + 0.3, 0]);
const titleL = new Text({ text: 'Bloch vector, rotation about z', fontSize: 24, color: '#e5e7eb' }).moveTo([CL[0], 3.2, 0]);
const titleR = new Text({ text: 'spinor factor e^(-iφ/2)', fontSize: 24, color: '#e5e7eb' }).moveTo([CR[0], 3.2, 0]);

const tr = new ValueTracker(0);
let dyn = [];
const draw = () => {
  const phi = tr.getValue();
  if (dyn.length) scene.remove(...dyn);
  dyn = [];
  const n = Math.max(1, Math.ceil(phi / (2 * Math.PI) * 72));
  for (let i = 0; i < n && phi > 0.01; i++) {
    const a = Math.min(phi, 2 * Math.PI) * i / n, b = Math.min(phi, 2 * Math.PI) * (i + 1) / n;
    dyn.push(new Line({ start: bloch(a), end: bloch(b), color: '#facc15', strokeWidth: 4 }));
    const c = phi * i / n, d = phi * (i + 1) / n;
    dyn.push(new Line({ start: phase(c), end: phase(d), color: '#f472b6', strokeWidth: 4 }));
  }
  dyn.push(new Arrow({ start: CL, end: bloch(phi), color: '#facc15', buff: 0, strokeWidth: 5 }));
  dyn.push(new Arrow({ start: CR, end: phase(phi), color: '#f472b6', buff: 0, strokeWidth: 5 }));
  dyn.push(new Dot({ point: phase(phi), color: '#f472b6', radius: 0.09 }));
  scene.add(...dyn);
};
sphere.addUpdater(() => draw());

await scene.play(new Create(sphere), new Create(unit), new FadeIn(zAxis), new FadeIn(reAx), new FadeIn(imAx),
  ...equator.map((l) => new FadeIn(l)), new FadeIn(zLab), new FadeIn(xLab), new FadeIn(yLab),
  new FadeIn(plus1), new FadeIn(minus1), new FadeIn(titleL), new FadeIn(titleR));
await scene.play(tr.animateTo(2 * Math.PI, { duration: 5, rateFunc: linear }));
const msg1 = new Text({ text: 'φ = 2π: vector is back, spinor is multiplied by -1', fontSize: 24, color: '#fca5a5' }).moveTo([0, -3.3, 0]);
await scene.play(new FadeIn(msg1));
await scene.wait(1.5);
scene.remove(msg1);
await scene.play(tr.animateTo(4 * Math.PI, { duration: 5, rateFunc: linear }));
sphere.clearUpdaters();
const msg2 = new Text({ text: 'φ = 4π: spinor is back to +1', fontSize: 24, color: '#86efac' }).moveTo([0, -3.3, 0]);
await scene.play(new FadeIn(msg2));
await scene.wait(2);
```

**Fig. 1** A spin along $+x$ rotated about $z$ by $\phi$ from $0$ to $4\pi$. Left: the Bloch vector (yellow) goes once around the equator for every $2\pi$. Right: the overall spinor factor $e^{-i\phi/2}$ (pink) on the unit circle reaches $-1$ at $\phi=2\pi$ and returns to $+1$ only at $\phi=4\pi$.

## Spinors and vectors

### A vector as a $2\times2$ matrix

A real three-vector $\mathbf r=(x,y,z)$ corresponds to the traceless Hermitian matrix

$$
\mathbf r\cdot\boldsymbol\sigma=
\begin{pmatrix}z&x-iy\\x+iy&-z\end{pmatrix}.
$$

With $g=e^{-i\phi\widehat{\mathbf n}\cdot\boldsymbol\sigma/2}$, the transformation $g^\dagger(\mathbf r\cdot\boldsymbol\sigma)g$ gives the components of the passively rotated vector. For a rotation about $z$, the $(1,2)$ entry becomes $(x-iy)e^{i\phi}$. Thus $x'=x\cos\phi+y\sin\phi$, $y'=-x\sin\phi+y\cos\phi$, and $z'=z$.

The vector uses $g$ twice, once as $g^\dagger$ and once as $g$. The two factors $e^{\pm i\phi/2}$ combine to the full angle $e^{i\phi}$, and the sign of $g$ cancels. This is why $g$ and $-g$ give the same spatial rotation, and why a vector has period $2\pi$ while a spinor has period $4\pi$. A spinor column times a spinor row is another example of a $2\times2$ matrix that transforms with two factors.

### Three kinds of objects

A scalar does not change under a rotation. A Cartesian vector transforms as $\mathbf A\mapsto O\mathbf A$, where $O=e^{-i\phi\widehat{\mathbf n}\cdot\boldsymbol{\mathcal J}}$ for the dimensionless Cartesian $3\times3$ generators $\mathcal J_i$. A two-component spinor transforms under $g$. These are different representations of the same rotations.

An infinitesimal coordinate rotation acts on the Cartesian components $(V_x,V_y,V_z)$ as $(I_3-i\epsilon L_z)\mathbf V$, with the passive generator of [[Spatial rotations and the angular momentum generators#The three-dimensional rotation group|the three-dimensional rotation group]]. In the $\ell=1$ spherical basis with the order $m=1,0,-1$, the dimensionless quantum generator $\mechanical{L}_z/\hbar$ is $\operatorname{diag}(1,0,-1)$. The dimensionful operators satisfy $[\mechanical{L}_i,\mechanical{L}_j]=i\hbar\epsilon_{ijk}\mechanical{L}_k$.

### Orbital states with spin

The spin-up and spin-down basis states are $\lvert\uparrow\rangle$ and $\lvert\downarrow\rangle$. A general one-particle spinor is $\psi_\uparrow\lvert\uparrow\rangle+\psi_\downarrow\lvert\downarrow\rangle$, and each spatial component can be expanded in the states $\lvert n,\ell,m\rangle$.

The hydrogen ground-state spatial wavefunction is radial. The excited multiplet $n=2,\ell=1$ has three basis states with $m=1,0,-1$. At fixed $n$ and $\ell=1$, a state is $\psi=C_1\psi_{n,1,1}+C_0\psi_{n,1,0}+C_{-1}\psi_{n,1,-1}$, and the coefficient column represents it in this basis. Each basis wavefunction is normalized. To include spin, combine the orbital states with the spinor basis columns.

A spatial ground-state function that depends only on the radius does not change under a spatial rotation. It can multiply an arbitrary spinor $c_1\lvert\downarrow\rangle+c_2\lvert\uparrow\rangle$. If both coefficients are not zero, the state has no definite spin projection on the $z$ axis. The notation $\lvert n\ell m,\uparrow\rangle$ or $\lvert n\ell m,\downarrow\rangle$ gives both the orbital state and the spin projection.

## Quantum angular momentum and spin operators

### Orbital and spin operators

The position-space orbital operator and the spin-$1/2$ operator are

$$
\mechanical{\widehat{\mathbf L}}=-i\hbar\mechanical{\mathbf r}\times\nabla,\qquad
\mechanical{\widehat{\mathbf S}}=\frac{\hbar}{2}\boldsymbol\sigma.
$$

Division by $\hbar$ gives the generators of the orbital and the spin rotations. On the spin basis, $\mechanical{\widehat S}_z\lvert\uparrow\rangle=(\hbar/2)\lvert\uparrow\rangle$ and $\mechanical{\widehat S}_z\lvert\downarrow\rangle=-(\hbar/2)\lvert\downarrow\rangle$. Each Pauli matrix squares to the identity, so $\mechanical{\widehat{\mathbf S}}^2=(\hbar^2/4)(\sigma_x^2+\sigma_y^2+\sigma_z^2)=3\hbar^2 I/4$. Both basis states have the same spin magnitude.

The orbital eigenvalues of $\mechanical{\mathbf L}^2$ and $\mechanical{L}_z$ are $\hbar^2\ell(\ell+1)$ and $\hbar m$, with $m=-\ell,\ldots,\ell$. Spin has the squared magnitude $\hbar^2s(s+1)$ and the projections $\hbar m_s$, where $m_s=\pm1/2$ for $s=1/2$.

### Adding angular momenta

For a two-particle orbital system, define $\mechanical{\mathbf J}=\mechanical{\mathbf L}_1+\mechanical{\mathbf L}_2$. For one particle with orbital motion and spin, define $\mechanical{\mathbf J}=\mechanical{\mathbf L}+\mechanical{\mathbf S}$. The components of each angular momentum obey the same algebra:

$$
[\mechanical{L}_i,\mechanical{L}_j]=i\hbar\epsilon_{ijk}\mechanical{L}_k,\qquad
[\mechanical{S}_i,\mechanical{S}_j]=i\hbar\epsilon_{ijk}\mechanical{S}_k,\qquad
[\mechanical{J}_i,\mechanical{J}_j]=i\hbar\epsilon_{ijk}\mechanical{J}_k.
$$

For spin $1/2$, $\mechanical{S}_i=\hbar\sigma_i/2$. In a spinor wavefunction, $\mechanical{\mathbf L}$ acts on the spatial functions and $\mechanical{\mathbf S}$ acts on the spin components. Their sum acts on the full state.

The operators $\mechanical{\mathbf L}_1$ and $\mechanical{\mathbf L}_2$ act on different particle spaces, so all components of one commute with all components of the other. Their sum $\mechanical{\mathbf L}$ satisfies

$$
\mechanical{\mathbf L}^2=\mechanical{\mathbf L}_1^2+2\mechanical{\mathbf L}_1\cdot\mechanical{\mathbf L}_2+\mechanical{\mathbf L}_2^2.
$$

This square commutes with $\mechanical{\mathbf L}_1^2$, $\mechanical{\mathbf L}_2^2$, and $\mechanical{L}_z=\mechanical{L}_{1z}+\mechanical{L}_{2z}$. In general, it does not commute with the separate projections $\mechanical{L}_{1z}$ and $\mechanical{L}_{2z}$. Thus there are two useful bases:

- The coupled basis diagonalizes the commuting set $\{\mechanical{\mathbf L}^2,\mechanical{L}_z,\mechanical{\mathbf L}_1^2,\mechanical{\mathbf L}_2^2\}$.
- The product basis diagonalizes $\{\mechanical{\mathbf L}_1^2,\mechanical{\mathbf L}_2^2,\mechanical{L}_{1z},\mechanical{L}_{2z}\}$.

### Ladder operators

For the total angular momentum, define $\mechanical{J}_\pm=\mechanical{J}_x\pm i\mechanical{J}_y$. When you add the two products, the cross terms cancel:

$$
\mechanical{\mathbf J}^2=\frac12(\mechanical{J}_+\mechanical{J}_-+\mechanical{J}_-\mechanical{J}_+)+\mechanical{J}_z^2.
$$

The ladder actions in the orbital and the total bases are

$$
\begin{aligned}
\mechanical{L}_\pm\lvert n,\ell,m\rangle&=\hbar\sqrt{\ell(\ell+1)-m(m\pm1)}\,\lvert n,\ell,m\pm1\rangle,\\
\mechanical{J}_\pm\lvert j,m_j\rangle&=\hbar\sqrt{j(j+1)-m_j(m_j\pm1)}\,\lvert j,m_j\pm1\rangle.
\end{aligned}
$$

For a spin-$1/2$ particle,

$$
\mechanical{S}_+=\frac{\hbar}{2}(\sigma_x+i\sigma_y)
=\frac{\hbar}{2}\begin{pmatrix}0&2\\0&0\end{pmatrix}
=\hbar\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
\mechanical{S}_+\lvert\downarrow\rangle=\hbar\lvert\uparrow\rangle.
$$

The ladder formula gives the same result, because the square root for $s=1/2$, $m_s=-1/2$ is $\sqrt{\tfrac34+\tfrac14}=1$.

### Two spins $1/2$

Two spin-$1/2$ particles have a symmetric triplet and an antisymmetric singlet:

$$
\begin{aligned}
\lvert j=1,m=1\rangle&=\lvert\uparrow\uparrow\rangle,\\
\lvert j=1,m=0\rangle&=(\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle)/\sqrt2,\\
\lvert j=1,m=-1\rangle&=\lvert\downarrow\downarrow\rangle,\\
\lvert j=0,m=0\rangle&=(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)/\sqrt2.
\end{aligned}
$$

The triplet has the same three projection labels as the orbital $\ell=1$ representation.

## Related material from the same lectures

### Coupling two $\ell=1$ systems

For the general method, see [[11.04 Clebsch–Gordan Coefficients]]. For two systems with $\ell_1=\ell_2=1$, there are nine product states $\lvert m_1,m_2\rangle$, with each label equal to $1$, $0$, or $-1$. They form a quintet ($\ell=2$), a triplet ($\ell=1$), and a singlet ($\ell=0$): $9=5+3+1$.

The extreme states of the $\ell=2$ multiplet are $\lvert1,1\rangle$ and $\lvert-1,-1\rangle$ in the product basis. The next two are

$$
\begin{aligned}
\lvert\ell=2,m=1\rangle&=\frac{\lvert1,0\rangle+\lvert0,1\rangle}{\sqrt2},\\
\lvert\ell=2,m=-1\rangle&=\frac{\lvert-1,0\rangle+\lvert0,-1\rangle}{\sqrt2}.
\end{aligned}
$$

The $m=0$ quintet state is

$$
\lvert\ell=2,m=0\rangle=\frac{\lvert1,-1\rangle+2\lvert0,0\rangle+\lvert-1,1\rangle}{\sqrt6}.
$$

The antisymmetric triplet has the coupled states

$$
\begin{aligned}
\lvert\ell=1,m=1\rangle&=\frac{\lvert1,0\rangle-\lvert0,1\rangle}{\sqrt2},\\
\lvert\ell=1,m=0\rangle&=\frac{\lvert1,-1\rangle-\lvert-1,1\rangle}{\sqrt2},\\
\lvert\ell=1,m=-1\rangle&=\frac{\lvert0,-1\rangle-\lvert-1,0\rangle}{\sqrt2}.
\end{aligned}
$$

In the usual ladder-operator phase convention, the normalized singlet is

$$
\lvert\ell=0,m=0\rangle=\frac{\lvert1,-1\rangle-\lvert0,0\rangle+\lvert-1,1\rangle}{\sqrt3}.
$$

These signs follow when you apply the total lowering operator to the states with $m=1$. The middle coefficient of the singlet has a minus sign, so that total raising and lowering annihilate the singlet. The triplet has no $\lvert0,0\rangle$ term, and the quintet state with $m=0$ is orthogonal to the singlet.

### Occupation numbers

In occupation-number notation, $\lvert\uparrow\rangle=a_\uparrow^\dagger\lvert0\rangle$ and $\lvert\downarrow\rangle=a_\downarrow^\dagger\lvert0\rangle$, where $\lvert0\rangle$ is the vacuum. Bosonic creation and annihilation operators obey canonical commutation relations. Fermionic operators obey the corresponding anticommutation relations. The quantization of the electromagnetic field gives photons with spin 1 and two transverse helicities. For identical particles, see [[14.03 Identical Particles]].

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{\mathbf x}$, $\mechanical{\mathbf r}$ | $\unit{m}$ | Position | Position of the particle in the spinor wavefunction and in $\mechanical{\widehat{\mathbf L}}$. |
| $\mathbf r=(x,y,z)$ | $\unit{m}$ | Position vector | Vector written as the matrix $\mathbf r\cdot\boldsymbol\sigma$. |
| $\phi$, $\boldsymbol\omega$ | $\unit{rad}$ | Rotation angle and angle-axis parameter | Angle of the rotation and the parameter $\boldsymbol\omega=\phi\widehat{\mathbf n}$. |
| $\psi_\uparrow$, $\psi_\downarrow$ | $\unit{m^{-3/2}}$ | Spinor components | Spatial amplitudes for spin up and spin down. |
| $\mechanical{\mathbf L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Total orbital angular momentum and its projection on the $z$-axis. |
| $\mechanical{\mathbf S}$, $\mechanical{S}_i$ | $\unit{J\,s}$ | Spin angular momentum | Intrinsic angular momentum and its Cartesian components. |
| $\mechanical{\mathbf J}$, $\mechanical{J}_i$ | $\unit{J\,s}$ | Total angular momentum | Sum of orbital and spin angular momentum or of two subsystems' angular momenta. |
| $\ell$, $m$, $s$, $m_s$, $j$, $m_j$ | $1$ | Angular momentum quantum numbers | Quantum numbers of the squared magnitudes and the $z$ projections. |

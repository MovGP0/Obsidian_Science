---
title: "Spatial rotations and the angular momentum generators"
---

> [!TLDR]
> Each finite rotation is the exponential of a generator, and the generators satisfy $[J_i,J_j]=i\epsilon_{ijk}J_k$ because rotations about different axes do not commute. The same algebra fixes the quantum angular momentum, the rotation of fixed-$\ell$ states, tensor decompositions, and the dipole selection rule $\ell'=\ell\pm1$.

Rotate a book by $90^\circ$ about one axis and then about a second axis. Then do the same in the opposite order. The book ends in a different orientation. This note shows that this everyday fact contains the angular momentum commutation relations. It builds every finite rotation from small rotations, finds the generators, and applies the result to quantum states, tensors, and dipole transitions. For the course treatment, see [[09.07 Rotations as Unitary Operators]] and [[17.03 Rotations and Conservation of Angular Momentum]].

## Conventions

The source uses two conventions. This note states each one at its first use.

- A *passive* (coordinate) rotation turns the coordinate axes and keeps the vector fixed. Its matrix is written $O(\alpha)$, and its generators are written $L_k$.
- An *active* rotation turns the vector and keeps the axes fixed. An active rotation by $\alpha$ equals a passive rotation by $-\alpha$, so its matrix is $O(\alpha)^{\mathsf T}$.
- The main result uses the active generators

$$
(J_k)_{ij}=-i\epsilon_{kij},
\qquad
[J_i,J_j]=i\epsilon_{ijk}J_k,
\qquad
R(\phi,\widehat{\mathbf n})=e^{-i\phi\,\widehat{\mathbf n}\cdot\mathbf J}.
\tag{1}
$$

- The passive generators are their negatives, $L_k=-J_k$, and obey $[L_i,L_j]=-i\epsilon_{ijk}L_k$.
- All exponentials use the sign $e^{-i\alpha(\cdots)}$.

## Rotations in a plane

### The group $SO(2)$

A plane coordinate rotation (passive) has the matrix

$$
O(\alpha)=\begin{pmatrix}\cos\alpha&\sin\alpha\\-\sin\alpha&\cos\alpha\end{pmatrix},
\qquad
\begin{pmatrix}x'\\y'\end{pmatrix}=O(\alpha)\begin{pmatrix}x\\y\end{pmatrix}.
$$

It belongs to $O(2)$ because $O^{\mathsf T}O=I$: it keeps all lengths. For any orthogonal matrix, the determinant of this identity gives $(\det O)^2=1$.

A real orthogonal matrix thus has determinant $+1$ or $-1$. The reflection $\operatorname{diag}(1,-1)$ has determinant $-1$ and squares to the identity. Orthogonal matrices form a group under multiplication, because the product of two orthogonal matrices is orthogonal and $O^{-1}=O^{\mathsf T}$. The special orthogonal group $SO(2)$ is the subgroup of real $2\times2$ orthogonal matrices with determinant $+1$, that is, the rotations without reflection.

### A rotation as an exponential

Use the Hermitian generator

$$
T=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
$$

Its square is $I$, so its even powers equal $I$ and its odd powers equal $T$. The expansion of the exponential gives

$$
\begin{aligned}
e^{-i\alpha T}
&=I-i\alpha T-\frac{\alpha^2}{2!}I+\frac{i\alpha^3}{3!}T+\cdots\\
&=I\cos\alpha-iT\sin\alpha
=\begin{pmatrix}\cos\alpha&\sin\alpha\\-\sin\alpha&\cos\alpha\end{pmatrix}.
\end{aligned}
$$

The real antisymmetric matrix in the exponent is $-iT$. Every element of $SO(2)$ has this form for some $\alpha$. The idea is simple: a small rotation is $I-i\epsilon T+O(\epsilon^2)$, and many small rotations in a row give the exponential.

### $SO(2)$ and $U(1)$

In the one-dimensional complex representation, the generator is the number $1$. With the same sign convention, the finite transformations are the complex numbers $e^{-i\alpha}$ of modulus one. Their multiplication adds angles,

$$
e^{-i\alpha_1}e^{-i\alpha_2}=e^{-i(\alpha_1+\alpha_2)},
$$

and they satisfy the unitarity condition $U^\dagger U=1$. Plane rotations also add angles, $O(\alpha_2)O(\alpha_1)=O(\alpha_1+\alpha_2)$. Thus the plane rotation group $SO(2)$ is isomorphic to $U(1)$. Both groups are commutative: the order of two plane rotations does not matter.

## Rotations in three dimensions

### The three-dimensional rotation group

A real $3\times3$ matrix with $O^{\mathsf T}O=I_3$ belongs to $O(3)$ and has determinant $\pm1$. The subgroup $SO(3)$ contains the proper rotations, with determinant $+1$. In the passive (coordinate) convention, a rotation about $z$ is

$$
O_z(\phi)=
\begin{pmatrix}\cos\phi&\sin\phi&0\\-\sin\phi&\cos\phi&0\\0&0&1\end{pmatrix}.
$$

For a small angle $\epsilon$, $O_z(\epsilon)=I_3-i\epsilon L_z+O(\epsilon^2)$. The dimensionless passive generators are

$$
L_x=\begin{pmatrix}0&0&0\\0&0&i\\0&-i&0\end{pmatrix},\qquad
L_y=\begin{pmatrix}0&0&-i\\0&0&0\\i&0&0\end{pmatrix},\qquad
L_z=\begin{pmatrix}0&i&0\\-i&0&0\\0&0&0\end{pmatrix}.
$$

Composition of many infinitesimal rotations gives the finite transformation $O_z(\phi)=e^{-i\phi L_z}$. To first order, $O_j(\epsilon)=I_3-i\epsilon L_j$. In particular,

$$
O_z(\epsilon)=\begin{pmatrix}1&\epsilon&0\\-\epsilon&1&0\\0&0&1\end{pmatrix}
+O(\epsilon^2).
$$

### Rotations about different axes do not commute

Unlike plane rotations, rotations about different axes give different results in different orders. Fig. 20 shows this with a book.

```manim
const { Polygon, Line, Text, ValueTracker, FadeIn, FadeOut, smooth, linear } = manim;

const deg = Math.PI / 180;
const az = 35 * deg, el = 22 * deg;
const view = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
const proj = (p, C) => [
  C[0] - Math.sin(az) * p[0] + Math.cos(az) * p[1],
  C[1] - Math.sin(el) * Math.cos(az) * p[0] - Math.sin(el) * Math.sin(az) * p[1] + Math.cos(el) * p[2],
  0,
];
const mul = (A, B) => A.map((r) => [0, 1, 2].map((j) => r[0] * B[0][j] + r[1] * B[1][j] + r[2] * B[2][j]));
const app = (A, p) => A.map((r) => r[0] * p[0] + r[1] * p[1] + r[2] * p[2]);
const Rx = (a) => [[1, 0, 0], [0, Math.cos(a), -Math.sin(a)], [0, Math.sin(a), Math.cos(a)]];
const Ry = (a) => [[Math.cos(a), 0, Math.sin(a)], [0, 1, 0], [-Math.sin(a), 0, Math.cos(a)]];

// Book: thickness along x, width along y, height along z (half-dimensions).
const h = [0.28, 0.85, 1.15];
const faces = [
  { k: 0, s: 1, col: '#2563eb' }, { k: 0, s: -1, col: '#1e3a8a' },
  { k: 1, s: 1, col: '#f5e6c8' }, { k: 1, s: -1, col: '#dc2626' },
  { k: 2, s: 1, col: '#facc15' }, { k: 2, s: -1, col: '#6b7280' },
];
const facePolys = (R, C) => {
  const out = [];
  for (const f of faces) {
    const n = [0, 0, 0]; n[f.k] = f.s;
    const nw = app(R, n);
    if (nw[0] * view[0] + nw[1] * view[1] + nw[2] * view[2] <= 1e-6) continue;
    const i = (f.k + 1) % 3, j = (f.k + 2) % 3;
    const verts = [[1, 1], [-1, 1], [-1, -1], [1, -1]].map(([a, b]) => {
      const p = [0, 0, 0]; p[f.k] = f.s * h[f.k]; p[i] = a * h[i]; p[j] = b * h[j];
      return proj(app(R, p), C);
    });
    out.push(new Polygon({ vertices: verts, color: '#111827', strokeWidth: 2 }).setFill(f.col, 1));
  }
  return out;
};

const CL = [-3.3, -0.1, 0], CR = [3.3, -0.1, 0];
const axes = (C) => {
  const O = [C[0] - 2.3, C[1] - 1.9, 0];
  const items = [];
  [[1, 0, 0, 'x'], [0, 1, 0, 'y'], [0, 0, 1, 'z']].forEach(([a, b, c, name]) => {
    const e = proj([0.7 * a, 0.7 * b, 0.7 * c], O);
    items.push(new Line({ start: O, end: e, color: '#9ca3af', strokeWidth: 2 }));
    const t = proj([0.95 * a, 0.95 * b, 0.95 * c], O);
    items.push(new Text({ text: name, fontSize: 20, color: '#d1d5db' }).moveTo(t));
  });
  return items;
};

const s = new ValueTracker(0);
const th = new ValueTracker(90);
let dyn = [];
const draw = () => {
  const t = th.getValue() * deg, v = s.getValue();
  const a = t * Math.min(v, 1), b = t * Math.max(v - 1, 0);
  if (dyn.length) scene.remove(...dyn);
  dyn = [...facePolys(mul(Ry(b), Rx(a)), CL), ...facePolys(mul(Rx(b), Ry(a)), CR)];
  scene.add(...dyn);
};
const anchor = new Line({ start: [-7, 3.9, 0], end: [-6.99, 3.9, 0], color: '#000000', strokeWidth: 1 });
scene.add(anchor);
draw();
anchor.addUpdater(() => draw());

const titleL = new Text({ text: '1) about x   2) about y', fontSize: 26, color: '#e5e7eb' }).moveTo([CL[0], 3.1, 0]);
const titleR = new Text({ text: '1) about y   2) about x', fontSize: 26, color: '#e5e7eb' }).moveTo([CR[0], 3.1, 0]);
await scene.play(new FadeIn(titleL), new FadeIn(titleR), ...axes(CL).map((m) => new FadeIn(m)), ...axes(CR).map((m) => new FadeIn(m)));
await scene.play(s.animateTo(1, { duration: 2, rateFunc: smooth }));
await scene.play(s.animateTo(2, { duration: 2, rateFunc: smooth }));
const note1 = new Text({ text: '90° each: different final orientations', fontSize: 24, color: '#fca5a5' }).moveTo([0, -3.3, 0]);
await scene.play(new FadeIn(note1));
await scene.wait(1);
await scene.play(new FadeOut(note1), th.animateTo(10, { duration: 4, rateFunc: linear }));
anchor.clearUpdaters();
const A = mul(Ry(10 * deg), Rx(10 * deg)), B = mul(Rx(10 * deg), Ry(10 * deg));
const M = mul(A, [0, 1, 2].map((i) => [0, 1, 2].map((j) => B[j][i])));
const mis = Math.acos((M[0][0] + M[1][1] + M[2][2] - 1) / 2) / deg;
const note2 = new Text({ text: `10° each: they differ by ${mis.toFixed(2)}° about z  (θ² = ${(Math.pow(10 * deg, 2) / deg).toFixed(2)}°)`, fontSize: 24, color: '#86efac' }).moveTo([0, -3.3, 0]);
await scene.play(new FadeIn(note2));
await scene.wait(2);
```

**Fig. 20** A book is turned about $x$ and then about $y$ (left), and about $y$ and then about $x$ (right), with active rotations. For $90^\circ$ steps the final orientations are very different. When the angle $\theta$ decreases to $10^\circ$, the two results differ only by a small rotation of about $\theta^2$ about the $z$ axis.

Now make this precise with small angles. Compare the two orders of the small $x$ and $y$ rotations in the passive convention. The linear terms cancel, and the leading difference is

$$
O_y(\epsilon)O_x(\epsilon)-O_x(\epsilon)O_y(\epsilon)
=\epsilon^2[L_x,L_y]+O(\epsilon^3)
=\begin{pmatrix}0&\epsilon^2&0\\-\epsilon^2&0&0\\0&0&0\end{pmatrix}
+O(\epsilon^3).
$$

This is $-i\epsilon^2L_z=O_z(\epsilon^2)-I_3$ to this order. Thus the two orders differ by a rotation about the third axis, through the angle $\epsilon^2$. This is the result in Fig. 20.

The passive matrices obey $[L_i,L_j]=-i\epsilon_{ijk}L_k$. The active generators $J_k=-L_k$ obey the positive-sign relation of Eq. (1), $[J_i,J_j]=i\epsilon_{ijk}J_k$. For example,

$$
J_z=\begin{pmatrix}0&-i&0\\i&0&0\\0&0&0\end{pmatrix},
\qquad
e^{-i\phi J_z}=\begin{pmatrix}\cos\phi&-\sin\phi&0\\\sin\phi&\cos\phi&0\\0&0&1\end{pmatrix},
$$

which turns a vector counterclockwise about $z$. In the active convention, the difference between two orders of infinitesimal rotations is

$$
R_x(\epsilon_x)R_y(\epsilon_y)-R_y(\epsilon_y)R_x(\epsilon_x)
=-\epsilon_x\epsilon_y[J_x,J_y]+\text{higher orders}.
$$

Since $[J_x,J_y]=iJ_z$, the leading term is $-i\epsilon_x\epsilon_yJ_z=R_z(\epsilon_x\epsilon_y)-I$ to this order. The commutator thus measures how much two small rotations fail to commute. The same non-commutativity appears in the composition of Euler rotations.

### General rotations

For a rotation about the unit vector $\widehat{\mathbf n}$, use the angle-axis parameter $\boldsymbol\omega=\phi\widehat{\mathbf n}$. In the active convention, write

$$
R(\phi,\widehat{\mathbf n})=e^{-i\boldsymbol\omega\cdot\mathbf J}
=I_3-i\phi\,\widehat{\mathbf n}\cdot\mathbf J
-\frac{\phi^2}{2}(\widehat{\mathbf n}\cdot\mathbf J)^2+O(\phi^3).
$$

This matrix acts on the components of any vector, for example the vector potential $\magnetic{\mathbf A}$. The square in the term of order $\phi^2$ contains $n_x^2J_x^2+n_y^2J_y^2+n_z^2J_z^2$ and cross terms such as $n_xn_y(J_xJ_y+J_yJ_x)$. For the active generator, $J_z^2=\operatorname{diag}(1,1,0)$: it projects onto the plane of rotation. With $[J_x,J_y]=iJ_z$, the cross term is $J_xJ_y+J_yJ_x=2J_xJ_y-iJ_z$.

## Rotations of quantum states

### States with fixed $n$ and $\ell$

For quantum states, a linear combination of the basis functions $\psi_{n\ell m}$ is a vector in Hilbert space. For the hydrogen bound states, a fixed $n$ leaves a subspace with $0\leq\ell\leq n-1$ and $-\ell\leq m\leq\ell$. Without spin, its dimension is $\sum_{\ell=0}^{n-1}(2\ell+1)=n^2$. A fixed $n$ and $\ell$ leave a $(2\ell+1)$-dimensional subspace. For example, for $\ell=1$ its vectors have the form

$$
C_1\lvert n,1,1\rangle+C_0\lvert n,1,0\rangle+C_{-1}\lvert n,1,-1\rangle.
$$

You can change the quantization axis by rotating the coordinate axes. For $\ell=1$, the three basis states with $m=1,0,-1$ span a three-dimensional space. A rotation mixes the three components within that space, but it never moves a state out of it. The matrices that do this mixing form a representation of the rotation group.

![[Kyle Kabasares - Quantum Mechanics II - Angular momentum basis axes.png|**Fig. 21** Rotating the axes changes the basis used to label the magnetic quantum number.]]

### Representation matrices

For fixed $n,\ell$, the $2\ell+1$ coefficients specify a state $\lvert\alpha\rangle$. For $\ell=2$, for instance, it is $\sum_{m=-2}^{2} C_m\lvert n,2,m\rangle$. Write the rotated state as $\lvert\alpha(R)\rangle=D(R)\lvert\alpha\rangle$. The rotation $R_1$ followed by $R_2$ gives

$$
D(R_2R_1)=D(R_2)D(R_1).
$$

The operators are unitary, with $D(R)^\dagger=D(R^{-1})$ and $D(R)^\dagger D(R)=I$. Thus $\langle\alpha\vert D(R)^\dagger D(R)\vert\alpha\rangle=\langle\alpha\vert\alpha\rangle$: a rotation keeps probabilities.

The matrices $D(R)$ must have the same composition law as the rotations, including the non-commutativity of Fig. 20. For a fixed-$\ell$ space, their generators $T_a$ are $(2\ell+1)\times(2\ell+1)$ matrices, and

$$
D(R)=e^{-i\phi^a T_a},\qquad [T_a,T_b]=i\epsilon_{abc}T_c
$$

in the active convention. For example, $\ell=2$ gives five-dimensional matrices. The dimensionful quantum angular momenta $\mechanical{L}_a$ obey $[\mechanical{L}_a,\mechanical{L}_b]=i\hbar\epsilon_{abc}\mechanical{L}_c$. Division by $\hbar$ gives dimensionless generators with the algebra of Eq. (1).

### Different representations, one algebra

The rotation review compares two representations of the same rotations. The Cartesian vector representation acts on $(v_x,v_y,v_z)$. The $\ell=1$ representation acts on the three spherical components. In Cartesian coordinates, a rotation uses the matrix exponential with the angle-axis parameter $\boldsymbol\omega=\phi\widehat{\mathbf n}$.

For $\ell=2$, the five basis functions have $m=2,1,0,-1,-2$. Different representations use different matrices, but their generators obey the same rotation algebra. For the active Cartesian generators, $[J_x,J_y]=iJ_z$ and $[J_y,J_x]=-iJ_z$. The quantum rotation operator that corresponds to $e^{-i\boldsymbol\omega\cdot\mathbf J}$ in the Cartesian representation is $e^{-i\boldsymbol\omega\cdot\mechanical{\widehat{\mathbf L}}/\hbar}$. The dimensionless matrices $T_i$ on the fixed-$\ell$ space obey $[T_i,T_j]=i\epsilon_{ijk}T_k$.

## Tensors and their decomposition

### Splitting a rank-two tensor

The outer product $T=VW^{\mathsf T}$ of two three-component vectors is a $3\times3$ matrix, or rank-two tensor. Under a rotation $O$, it transforms as $T\mapsto OTO^{\mathsf T}$. It splits into a trace part, a symmetric traceless part, and an antisymmetric part:

$$
T=\frac{\operatorname{tr}T}{3}I_3
+\left[\frac{T+T^{\mathsf T}}2-\frac{\operatorname{tr}T}{3}I_3\right]
+\frac{T-T^{\mathsf T}}2.
$$

Each part transforms separately under rotations. Write the outer product $T^i{}_j=V^iW_j$ as its trace part, the symmetric traceless part $S$, and the antisymmetric part $A$. The parts have $1$, $5$, and $3$ independent components. Under a rotation,

$$
T'=OTO^{\mathsf T}=\tfrac13(\operatorname{tr}T)I_3+OSO^{\mathsf T}+OAO^{\mathsf T}.
$$

The trace is invariant because $\operatorname{tr}(OTO^{\mathsf T})=\operatorname{tr}(O^{\mathsf T}OT)=\operatorname{tr}T$. Also $(OSO^{\mathsf T})^{\mathsf T}=OSO^{\mathsf T}$ and $(OAO^{\mathsf T})^{\mathsf T}=-OAO^{\mathsf T}$, so the symmetric and antisymmetric spaces stay separate. The Cartesian generator matrices are antisymmetric under transpose, as $O=I-i\boldsymbol\omega\cdot\mathbf J+\cdots$ shows.

The count $9=1+3+5$ matches angular momentum: the three parts behave like $\ell=0$, $\ell=1$, and $\ell=2$.

### Axial vectors and products of states

An antisymmetric three-dimensional tensor has three components and can be written as an axial vector. For example, $\mechanical{\mathbf L}=\mechanical{\mathbf r}\times\mechanical{\mathbf p}$ transforms under an orthogonal matrix $O$ with the extra factor $\det O$. Thus it does not change under spatial inversion.

A product state is written $\lvert n_1,\ell_1,m_1\rangle\otimes\lvert n_2,\ell_2,m_2\rangle$. The notes couple a vector to a symmetric traceless tensor, which corresponds to $\ell_1=1$ and $\ell_2=2$. Their product gives $\ell_{\mathrm{tot}}=3,2,1$, with dimensions $7$, $5$, and $3$. Their sum, $15$, equals $3\times5$. For the general rule, see [[11.03 Addition Rule]].

## Application: the dipole selection rule

In the dipole limit, $e^{-i\signal{\mathbf k}\cdot\mechanical{\mathbf r}}\simeq1-i\signal{\mathbf k}\cdot\mechanical{\mathbf r}$, because the wavelength is much larger than the atom. The leading term gives the dipole projection transverse to the propagation direction.

![[Kyle Kabasares - Quantum Mechanics II - Dipole transverse component.png|**Fig. 22** The perpendicular projection of a vertical dipole has magnitude $|\mathbf d_{0n}|\sin\theta$.]]

The position $\mechanical{\mathbf r}$ is a vector, so it carries one unit of angular momentum. Rotation symmetry thus limits which transitions it can cause. For a single particle in a central potential, the notes derive the orbital selection rule from the double commutator

$$
[\mechanical{\mathbf L}^2,[\mechanical{\mathbf L}^2,\mechanical{\mathbf r}]]
=2\hbar^2(\mechanical{\mathbf L}^2\mechanical{\mathbf r}+\mechanical{\mathbf r}\mechanical{\mathbf L}^2).
$$

On the left, the expanded terms are $(\mechanical{\mathbf L}^2)^2\mechanical{\mathbf r}-2\mechanical{\mathbf L}^2\mechanical{\mathbf r}\mechanical{\mathbf L}^2+\mechanical{\mathbf r}(\mechanical{\mathbf L}^2)^2$. Take the matrix element between states of orbital angular momentum $\ell'$ and $\ell$. Each $\mechanical{\mathbf L}^2$ becomes $\hbar^2\ell'(\ell'+1)$ on the left or $\hbar^2\ell(\ell+1)$ on the right. After you cancel $\hbar^4$ and factor the polynomial, you get

$$
(\ell+\ell')(\ell+\ell'+2)\bigl[(\ell'-\ell)^2-1\bigr]
\langle\ell'm'\vert\mechanical{\mathbf r}\vert\ell m\rangle=0.
$$

When both labels are zero, the vector matrix element vanishes by parity. Otherwise, the first two factors are not zero, so a dipole transition requires $\ell'=\ell\pm1$. For example, $2p\to1s$ is allowed, but $2s\to1s$ is not. Angular momentum is conserved for the combined atom and radiation system when their interaction is rotationally invariant: the photon carries away one unit.

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\signal{\mathbf k}$ | $\unit{m^{-1}}$ | Wave vector | Wave vector of the radiation field in the dipole expansion. |
| $\mechanical{\mathbf p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Linear momentum in $\mechanical{\mathbf L}=\mechanical{\mathbf r}\times\mechanical{\mathbf p}$. |
| $\mechanical{\mathbf r}$ | $\unit{m}$ | Position | Position operator of the particle. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Example of a vector whose components a rotation matrix transforms. |
| $\mathbf d_{0n}$ | $\unit{m}$ | Transition position matrix element | Electric dipole matrix element with the common charge factored out. |
| $\mechanical{\mathbf L}$, $\mechanical{L}_a$ | $\unit{J\,s}$ | Orbital angular momentum | Orbital angular momentum operator and its Cartesian components. |
| $L_k$, $J_k$, $T_a$ | $1$ | Rotation generators | Dimensionless passive and active Cartesian generators, and generators of the fixed-$\ell$ representation. |
| $O$, $R$, $D(R)$ | $1$ | Rotation matrices | Passive and active orthogonal rotation matrices, and the unitary representation matrix of the rotation $R$. |
| $\alpha$, $\phi$, $\epsilon$, $\theta$ | $\unit{rad}$ | Rotation angle | Finite and infinitesimal rotation angles, and the dipole angle in Fig. 22. |
| $\boldsymbol\omega$ | $\unit{rad}$ | Angle-axis parameter | Rotation parameter $\boldsymbol\omega=\phi\widehat{\mathbf n}$. |
| $\ell$, $m$ | $1$ | Orbital quantum numbers | Quantum numbers of $\mechanical{\mathbf L}^2$ and $\mechanical{L}_z$. |
| $n$ | $1$ | Principal quantum number | Hydrogen energy-level index. |

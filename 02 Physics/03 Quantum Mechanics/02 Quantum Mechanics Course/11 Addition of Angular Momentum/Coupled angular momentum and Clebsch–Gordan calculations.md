---
title: "Coupled angular momentum and Clebsch–Gordan calculations"
---

> [!TLDR]
> Two angular momenta can be described in the product basis or in the coupled basis; the Clebsch–Gordan coefficients that connect them follow from the highest state and the lowering operator. The note applies this to two spins, to $\ell\otimes\tfrac12$, to spinor indices, to the Zeeman effect, and to the spin–orbit term.

Two spins, or an orbital angular momentum and a spin, can be described in two ways. The product basis gives each part a definite projection. The coupled basis gives the total angular momentum a definite magnitude and projection. This note shows how to change from one basis to the other, and then uses the coupled states in physical problems: the Zeeman effect, the spin–orbit coupling, and two coupled spins in a field. For the course treatment, see [[11.02 Uncoupled and Coupled Bases]], [[11.04 Clebsch–Gordan Coefficients]], and [[11.06 Spin–Orbit Coupling]].

> [!note]
> Units. The magnetic and spin–orbit sections use Gaussian units, so the speed of light $\mechanical{c}$ appears in the couplings and the Coulomb energy is $\electric{e}^2/\mechanical{r}$.

## Two spins

### Product and coupled states

The two-particle spin basis contains $\lvert\uparrow\uparrow\rangle$, $\lvert\uparrow\downarrow\rangle$, $\lvert\downarrow\uparrow\rangle$, and $\lvert\downarrow\downarrow\rangle$. In the coupled basis, the four states have $j=1$ with $m=1,0,-1$, or $j=0$ with $m=0$.

With $\mechanical{\mathbf J}=\mechanical{\mathbf S}_1+\mechanical{\mathbf S}_2$, both single-spin projections contribute $\hbar/2$ to $\mechanical{J}_z\lvert\uparrow\uparrow\rangle$. To find the squared magnitude, use $\mechanical{\mathbf J}^2=\mechanical{\mathbf S}_1^2+\mechanical{\mathbf S}_2^2+2\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2$ and

$$
\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2
=\mechanical{S}_{1z}\mechanical{S}_{2z}
+\frac12(\mechanical{S}_{1+}\mechanical{S}_{2-}+\mechanical{S}_{1-}\mechanical{S}_{2+}).
$$

The ladder terms annihilate $\lvert\uparrow\uparrow\rangle$. The projection product gives $\hbar^2/4$, and each single-spin square contributes $3\hbar^2/4$. Hence $\mechanical{\mathbf J}^2\lvert\uparrow\uparrow\rangle=(\tfrac34+\tfrac34+\tfrac12)\hbar^2\lvert\uparrow\uparrow\rangle=2\hbar^2\lvert\uparrow\uparrow\rangle$, which identifies $\lvert\uparrow\uparrow\rangle=\lvert j=1,m=1\rangle$. The state $\lvert\downarrow\downarrow\rangle$ likewise has $j=1$ and $m=-1$. Both states are symmetric under particle exchange. The mixed product states change into each other under exchange.

In the $m=0$ subspace, the symmetric combination of the mixed states is the triplet state, and the antisymmetric combination is the singlet. Their overlap is $(1-1)/2=0$, because the two product states are orthonormal.

## General addition and Clebsch–Gordan coefficients

### Allowed total angular momenta

For general $j_1,j_2$, the total projection is $\mechanical{J}_z=\mechanical{J}_{1z}+\mechanical{J}_{2z}$ and $m=m_1+m_2$. The total angular momentum quantum number goes from $|j_1-j_2|$ to $j_1+j_2$ in unit steps. The product basis and the coupled basis have the same dimension:

$$
(2j_1+1)(2j_2+1)=\sum_{j=|j_1-j_2|}^{j_1+j_2}(2j+1).
$$

For two spins $1/2$: $2\times2=3+1$.

### Change of basis

Insert the resolution of the identity in the product basis to express a coupled state:

$$
\lvert j,m;j_1,j_2\rangle
=\sum_{m_1,m_2}\lvert j_1,m_1;j_2,m_2\rangle
\langle j_1,m_1;j_2,m_2\vert j,m;j_1,j_2\rangle.
$$

The overlaps are the Clebsch–Gordan coefficients. They are zero unless $m=m_1+m_2$.

### Method: start at the top and lower

1. The product of the two highest-projection states, $\lvert j_1,j_1;j_2,j_2\rangle$, has the $\mechanical{J}_z$ eigenvalue $\hbar(j_1+j_2)$. The total raising operator annihilates it. Its squared total angular momentum eigenvalue is $\hbar^2(j_1+j_2)(j_1+j_2+1)$. Thus it is the highest state of the multiplet $j=j_1+j_2$.
2. Apply $\mechanical{J}_-$ in the coupled basis and $\mechanical{J}_{1-}+\mechanical{J}_{2-}$ in the product basis.
3. Set the two results equal and read off the coefficients.

Let $j=j_1+j_2$ and start with $\lvert j,j\rangle=\lvert j_1,j_1;j_2,j_2\rangle$. The operator $\mechanical{J}_-$ in the coupled basis gives $\hbar\sqrt{2j}\lvert j,j-1\rangle$. The operator $\mechanical{J}_{1-}+\mechanical{J}_{2-}$ lowers one of the two projections, with factors $\hbar\sqrt{2j_1}$ and $\hbar\sqrt{2j_2}$. Thus

$$
\lvert j,j-1\rangle=
\sqrt{\frac{j_1}{j}}\lvert j_1,j_1-1;j_2,j_2\rangle
+\sqrt{\frac{j_2}{j}}\lvert j_1,j_1;j_2,j_2-1\rangle
$$

for $j>0$. A term is absent when its angular momentum is zero. The projection onto either product state gives its Clebsch–Gordan coefficient. For two spins $1/2$ ($j_1=j_2=\tfrac12$, $j=1$), both coefficients are $1/\sqrt2$, which gives the triplet state $(\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle)/\sqrt2$.

## Coupling orbital angular momentum and spin one-half

### Highest state

The highest projection of $\mechanical{J}_z=\mechanical{L}_z+\mechanical{S}_z$ is $\hbar(\ell+1/2)$. Thus the highest coupled state is

$$
\lvert j=\ell+\tfrac12,m_j=\ell+\tfrac12\rangle=\lvert\ell,\ell\rangle\lvert\uparrow\rangle.
$$

### First lowering step

To lower it, use $\mechanical{J}_-=\mechanical{L}_-+\mechanical{S}_-$. The spin ladder matrices are

$$
\mechanical{S}_+=\hbar\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
\mechanical{S}_-=\hbar\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

These follow from $\mechanical{S}_\pm=\tfrac{\hbar}{2}(\sigma_x\pm i\sigma_y)$, where the two Pauli matrices together give an entry $2$. The operator $\mechanical{J}_-$ on the highest state gives $\hbar\sqrt{2\ell}\lvert\ell,\ell-1\rangle\lvert\uparrow\rangle+\hbar\lvert\ell,\ell\rangle\lvert\downarrow\rangle$ in the product basis. In the coupled basis, the result is $\hbar\sqrt{2\ell+1}\lvert\ell+\tfrac12,\ell-\tfrac12\rangle$. Division gives the two Clebsch–Gordan coefficients, $\sqrt{2\ell/(2\ell+1)}$ and $1/\sqrt{2\ell+1}$.

In the product basis, the projection onto $\lvert\ell,\ell-1;\tfrac12,\tfrac12\rangle$ is the ratio of the orbital and the total lowering factors:

$$
\frac{\sqrt{\ell(\ell+1)-\ell(\ell-1)}}
{\sqrt{(\ell+\tfrac12)(\ell+\tfrac32)-(\ell+\tfrac12)(\ell-\tfrac12)}}
=\sqrt{\frac{2\ell}{2\ell+1}}.
$$

The spin-lowered term has the numerator one, so the state is

$$
\lvert\ell+\tfrac12,\ell-\tfrac12\rangle
=\sqrt{\frac{2\ell}{2\ell+1}}\lvert\ell,\ell-1\rangle\lvert\uparrow\rangle
+\frac{1}{\sqrt{2\ell+1}}\lvert\ell,\ell\rangle\lvert\downarrow\rangle.
$$

The squares of the coefficients add to one. For $\ell=1$, the state with $j=\tfrac32$, $m_j=\tfrac12$ is $\sqrt{2/3}\lvert1,0\rangle\lvert\uparrow\rangle+\sqrt{1/3}\lvert1,1\rangle\lvert\downarrow\rangle$.

A second application of $\mechanical{J}_-$ gives the state with $m_j=\ell-3/2$ in the same multiplet, when that projection exists. Its coupled-basis lowering factor is $\hbar\sqrt{(\ell+\tfrac12)(\ell+\tfrac32)-(\ell-\tfrac12)(\ell-\tfrac32)}$.

## Spinor indices

### Lowering an index with $\varepsilon$

For a two-component spinor $\chi=(\chi_1,\chi_2)^{\mathsf T}$, the antisymmetric tensor

$$
\varepsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}=i\sigma_y
$$

maps the components to $(\chi_2,-\chi_1)^{\mathsf T}$. Equivalently, the row with these entries is $\chi^{\mathsf T}\varepsilon^{\mathsf T}$. This is the spinor dual made with $\varepsilon$. If $\chi'=g\chi$, then $\varepsilon\chi'=\varepsilon g\chi$ with

$$
g=e^{-i\phi\widehat{\mathbf n}\cdot\boldsymbol\sigma/2}
=I\cos(\phi/2)-i(\widehat{\mathbf n}\cdot\boldsymbol\sigma)\sin(\phi/2).
$$

The tensor $\varepsilon$ is invariant under $SU(2)$, $g^{\mathsf T}\varepsilon g=\varepsilon$. Thus the dual row transforms by right multiplication with $g^{-1}$. The raised spinor index is $\chi'^a=\varepsilon^{ab}\chi'_b$. Volume 4 of the Landau series gives an introduction to spinors.

A spinor transforms as $\chi'^\alpha=g^\alpha{}_\beta\chi^\beta$ with $g=e^{-i\phi\widehat{\mathbf n}\cdot\boldsymbol\sigma/2}$. Lower its index with $\chi_\alpha=\varepsilon_{\alpha\beta}\chi^\beta$, where

$$
(\varepsilon_{\alpha\beta})=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

### Comparison with four-vectors

The operation is similar to lowering a four-vector index with $g_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$. The spatial components change sign, and the invariant contraction is $V_\mu V^\mu=(V^0)^2-(V^1)^2-(V^2)^2-(V^3)^2$. Raising again gives $V^\mu$, because $g^{\mu\nu}g_{\nu\rho}=\delta^\mu{}_\rho$. The inverse antisymmetric tensor similarly satisfies $\varepsilon^{\alpha\beta}\varepsilon_{\beta\gamma}=\delta^\alpha{}_\gamma$.

The difference is that $\varepsilon$ is antisymmetric. With the lowering convention above, the spinor contraction is $\chi_\alpha\chi^\alpha=\chi^2\chi^1-\chi^1\chi^2$. It vanishes for commuting components, but equals $2\chi^2\chi^1$ for anticommuting components. In the latter case, $(\chi^1)^2=(\chi^2)^2=0$. For two different spinors, the contraction is proportional to $\chi_1^1\chi_2^2-\chi_1^2\chi_2^1$, with the subscripts that identify the particles. This antisymmetric combination is the rotation-invariant scalar.

### Spin $0$ and spin $1$ from two spinors

For two independent spinors, take the outer product of the first spinor with the lowered second spinor:

$$
\chi_1^a\chi_{2b}
=
\begin{pmatrix}
\chi_1^1\chi_2^2 & -\chi_1^1\chi_2^1\\
\chi_1^2\chi_2^2 & -\chi_1^2\chi_2^1
\end{pmatrix}.
$$

Here $1$ and $2$ in the subscripts identify the particles. The three symmetric combinations form the spin-$1$ triplet and transform as the components of a vector:

$$
\chi_1^1\chi_2^1,\qquad
\frac{\chi_1^1\chi_2^2+\chi_1^2\chi_2^1}{\sqrt{2}},\qquad
\chi_1^2\chi_2^2.
$$

The antisymmetric combination $(\chi_1^1\chi_2^2-\chi_1^2\chi_2^1)/\sqrt{2}$ is the spin-$0$ singlet and transforms as a scalar. These are the same combinations as the two-spin triplet and singlet states.

### Problem: decompose a product of two spinors

Problem. Decompose the product of two spinors $\eta$ and $\chi$ into spin $0$ and spin $1$.

Solution. Lower the index on $\chi^\beta$ with

$$
\chi_\alpha=\epsilon_{\alpha\beta}\chi^\beta,\qquad
(\epsilon_{\alpha\beta})=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$

and form the matrix $\Psi^\alpha{}_\beta=\eta^\alpha\chi_\beta$:

$$
\begin{aligned}
\Psi
&=
\begin{pmatrix}\eta^1\\\eta^2\end{pmatrix}
\begin{pmatrix}\chi^2&-\chi^1\end{pmatrix}\\
&=\frac12(\eta^1\chi^2-\eta^2\chi^1)I_2+
\begin{pmatrix}
\tfrac12(\eta^1\chi^2+\eta^2\chi^1)&-\eta^1\chi^1\\
\eta^2\chi^2&-\tfrac12(\eta^1\chi^2+\eta^2\chi^1)
\end{pmatrix}.
\end{aligned}
$$

The identity part does not change under rotations and has spin $0$. The traceless part contains the three spin-$1$ components.

To see why the traceless part is a vector, use the Pauli matrices: they identify an ordinary vector with a traceless matrix. For a position vector,

$$
\mechanical{\mathbf r}\cdot\boldsymbol{\sigma}
=\begin{pmatrix}
\mechanical{z}&\mechanical{x}-i\mechanical{y}\\
\mechanical{x}+i\mechanical{y}&-\mechanical{z}
\end{pmatrix}.
$$

For a general vector $\mathbf V$,

$$
\mathbf V\cdot\boldsymbol{\sigma}
=\begin{pmatrix}
V_z&V_x-iV_y\\
V_x+iV_y&-V_z
\end{pmatrix}.
$$

Under a rotation by $\mechanical{\varphi}$ about $\hat{\mathbf n}$, the vector components transform with $R=\exp(-i\mechanical{\varphi}\hat{\mathbf n}\cdot\mathbf L)$, where $\mathbf L$ are the dimensionless spin-$1$ generators. The corresponding spinor rotation is $U=\exp(-i\mechanical{\varphi}\hat{\mathbf n}\cdot\boldsymbol{\sigma}/2)$.

The upper-index spinor column transforms as $\chi'=U\chi$. The lower-index row transforms with the inverse rotation:

$$
\begin{pmatrix}\chi'_1&\chi'_2\end{pmatrix}
=
\begin{pmatrix}\chi^2&-\chi^1\end{pmatrix}U^{-1}.
$$

Thus the matrix $\Psi$ transforms as $\Psi'=U\Psi U^{-1}$, and $(R\mathbf V)\cdot\boldsymbol{\sigma}=U(\mathbf V\cdot\boldsymbol{\sigma})U^{-1}$. The traceless part of $\Psi$ transforms like $\mathbf V\cdot\boldsymbol\sigma$, so it is a vector (spin $1$). The trace does not change, so it is a scalar (spin $0$).

### Helicity

A two-component spinor has the entries $\chi^1,\chi^2$. For a massive electron, spin up and spin down can be defined relative to any chosen axis. Helicity uses the momentum direction as the spin quantization axis. The lecture separates electrons from positrons and uses positive and negative helicity in the massless limit.

## Identical particles and exchange symmetry

A creation operator on the vacuum gives a one-particle state:

$$
a^\dagger(n,\ell,m,\chi)\lvert 0\rangle
=
\lvert n\ell m,\chi\rangle.
$$

Its wavefunction is $c_1\psi_{n\ell m,1/2}+c_2\psi_{n\ell m,-1/2}$, with $\lvert c_1\rvert^2+\lvert c_2\rvert^2=1$. For a pair of identical particles, exchange both the spatial and the spin labels. The complete two-particle wavefunction obeys

$$
\Psi(1,2)=\pm\Psi(2,1),
$$

with the plus sign for bosons and the minus sign for fermions.

Before you apply the exchange symmetry, the two-particle state is a product of one-particle spatial and spin states:

$$
\left(\lvert n\ell m\rangle\otimes\lvert s\rangle\right)_1
\otimes
\left(\lvert n'\ell'm'\rangle\otimes\lvert s'\rangle\right)_2.
$$

For identical fermions, the complete state must be antisymmetric. If it separates into a spatial and a spin factor, there are two possibilities:

| Spatial factor | Spin factor |
| --- | --- |
| Symmetric under exchange | Antisymmetric under exchange |
| Antisymmetric under exchange | Symmetric under exchange |

The antisymmetric spin state is the singlet, with total spin quantum number $0$:

$$
\frac{\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle}{\sqrt{2}}.
$$

The symmetric spin states are the triplet, with total spin quantum number $1$:

$$
\lvert\uparrow\uparrow\rangle,\qquad
\frac{\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle}{\sqrt{2}},\qquad
\lvert\downarrow\downarrow\rangle.
$$

For the two electrons in helium, consider the matrix element of the Coulomb repulsion $\electric{e}^2/\mechanical{r}_{12}$:

$$
\left\langle n\ell m s,n'\ell'm's'
\left\lvert\frac{\electric{e}^2}{\mechanical{r}_{12}}\right\rvert
n\ell m s,n'\ell'm's'\right\rangle.
$$

The symmetric spatial factor for two electrons is proportional to

$$
\psi_{n\ell m}(\mechanical{\mathbf r}_1)\psi_{n'\ell'm'}(\mechanical{\mathbf r}_2)
+
\psi_{n\ell m}(\mechanical{\mathbf r}_2)\psi_{n'\ell'm'}(\mechanical{\mathbf r}_1).
$$

It goes with the spin singlet. The repulsion has no spin operator, but the spin symmetry fixes the spatial symmetry and thus the Coulomb energy. For the helium calculation, see [[14.06 Helium Atom]].

## Magnetic moment and the Zeeman effect

### Magnetic moment

Both the orbital angular momentum and the spin of a charged particle contribute to its magnetic dipole moment. For a particle with signed charge $\electric{q}$,

$$
\magnetic{\boldsymbol{\mu}}
=
\frac{\electric{q}}{2\mechanical{m}\mechanical{c}}
\left(\mechanical{\mathbf L}+g\mechanical{\mathbf S}\right).
$$

Here $g$ is the spin $g$-factor. For an electron, $\electric{q}=-\electric{e}$ and $g\approx2$. The electron magnetic moment is one of the most precisely measured quantities in physics. A 2023 measurement gives $g/2=1.00115965218059(13)$, a relative uncertainty of $0.13$ parts per trillion, or about 14 significant figures. The leading quantum correction is $g-2=\alpha/\pi+O(\alpha^2)$, where $\alpha$ is the fine-structure constant. [Schwinger's original calculation](https://journals.aps.org/pr/abstract/10.1103/PhysRev.73.416)

The magnetic interaction is

$$
H_{\mathrm{mag}}
=
-\magnetic{\boldsymbol{\mu}}\cdot\magnetic{\mathbf B}
=
-\frac{\electric{q}}{2\mechanical{m}\mechanical{c}}
\left(\mechanical{\mathbf L}+g\mechanical{\mathbf S}\right)\cdot\magnetic{\mathbf B}.
$$

### Hydrogen in a uniform field

For hydrogen in a uniform external magnetic field, choose $\magnetic{\mathbf A}=-\mechanical{\mathbf r}\times\magnetic{\mathbf B}/2$ and $\electric{\phi}_{\mathrm{ext}}=0$. With $g=2$,

$$
H=
\frac{1}{2\mechanical{m}_e}
\left(\mechanical{\mathbf p}-\frac{\electric{q}}{\mechanical{c}}\magnetic{\mathbf A}\right)^2
-\frac{\electric{e}^2}{\mechanical{r}}
-\frac{\electric{q}}{\mechanical{m}_e\mechanical{c}}
\mechanical{\mathbf S}\cdot\magnetic{\mathbf B}.
$$

The expansion about the field-free Hamiltonian $H_0$ gives

$$
H=H_0
-\frac{\electric{q}}{2\mechanical{m}_e\mechanical{c}}
\left(\mechanical{\mathbf p}\cdot\magnetic{\mathbf A}+\magnetic{\mathbf A}\cdot\mechanical{\mathbf p}\right)
-\frac{\electric{q}}{\mechanical{m}_e\mechanical{c}}\mechanical{\mathbf S}\cdot\magnetic{\mathbf B}
+O(\magnetic{\mathbf A}^2).
$$

To simplify the linear orbital term, permute the scalar triple products cyclically:

$$
\begin{aligned}
\mechanical{\mathbf p}\cdot\magnetic{\mathbf A}+\magnetic{\mathbf A}\cdot\mechanical{\mathbf p}
&=-\frac12\left[
\mechanical{\mathbf p}\cdot(\mechanical{\mathbf r}\times\magnetic{\mathbf B})
+(\mechanical{\mathbf r}\times\magnetic{\mathbf B})\cdot\mechanical{\mathbf p}\right]\\
&=-\frac12\left[
(\mechanical{\mathbf p}\times\mechanical{\mathbf r})\cdot\magnetic{\mathbf B}
-(\magnetic{\mathbf B}\times\mechanical{\mathbf r})\cdot\mechanical{\mathbf p}\right].
\end{aligned}
$$

The momentum operator obeys $[\mechanical{\mathbf p},f(\mechanical{\mathbf r})]=-i\hbar\nabla f$. In particular, it commutes with a uniform $\magnetic{\mathbf B}$. Also, $\mechanical{\mathbf p}\times\mechanical{\mathbf r}=-\mechanical{\mathbf r}\times\mechanical{\mathbf p}$, because the only nonzero Cartesian commutators have matching indices, and these drop out of the cross product. Therefore,

$$
\begin{aligned}
\mechanical{\mathbf p}\cdot\magnetic{\mathbf A}+\magnetic{\mathbf A}\cdot\mechanical{\mathbf p}
&=-\frac12\left[(\mechanical{\mathbf p}\times\mechanical{\mathbf r})\cdot\magnetic{\mathbf B}
-\magnetic{\mathbf B}\cdot(\mechanical{\mathbf r}\times\mechanical{\mathbf p})\right]\\
&=\magnetic{\mathbf B}\cdot\mechanical{\mathbf L}.
\end{aligned}
$$

The first-order perturbation is thus

$$
H'=-\frac{\electric{q}}{2\mechanical{m}_e\mechanical{c}}\magnetic{\mathbf B}\cdot
\left(\mechanical{\mathbf L}+g\mechanical{\mathbf S}\right),
$$

which is $-\magnetic{\boldsymbol\mu}\cdot\magnetic{\mathbf B}$ again.

### Degeneracy and the orbital shift

For a given $\ell$, the field-free energy has $2\ell+1$ orbital states. At fixed $n$, $\ell$ goes from $0$ to $n-1$. This gives $\sum_{\ell=0}^{n-1}(2\ell+1)=n^2$ orbital states, and a further factor of two for the electron spin. (The highest $\ell=n-1$ alone has $2(n-1)+1$ states.)

Ignore spin first and choose the $z$ axis along $\magnetic{\mathbf B}$. For an electron, $\electric{q}=-\electric{e}$, so

$$
H'=\frac{\electric{e}\magnetic{B}}{2\mechanical{m}_e\mechanical{c}}\mechanical{L}_z.
$$

The perturbation matrix is diagonal in the orbital basis:

$$
\left\langle n'\ell'm'\left\lvert H'\right\rvert n\ell m\right\rangle
=
\magnetic{\mu}_B m\magnetic{B}\,\delta_{nn'}\delta_{\ell\ell'}\delta_{mm'},
\qquad
\magnetic{\mu}_B=\frac{\electric{e}\hbar}{2\mechanical{m}_e\mechanical{c}}.
$$

Here $m$ is the magnetic quantum number and $\magnetic{\mu}_B$ is the Bohr magneton in Gaussian units.

### Shifts of the $2p$ level

For fixed $n=2$ and $\ell=1$, the orbital Zeeman shifts are $\magnetic{\mu}_B\magnetic{B}m$, with $m=-1,0,1$. With the electron spin and $g=2$,

$$
\begin{aligned}
\left\langle n'\ell'm',m_s'\left\lvert H'\right\rvert n\ell m,m_s\right\rangle
&=\frac{\electric{e}\magnetic{B}}{2\mechanical{m}_e\mechanical{c}}
\left\langle n'\ell'm',m_s'\left\lvert\mechanical{L}_z+2\mechanical{S}_z\right\rvert n\ell m,m_s\right\rangle,\\
\Delta\energy{E}^{(1)}
&=\magnetic{\mu}_B\magnetic{B}(m+2m_s),\qquad m_s=\pm\tfrac12.
\end{aligned}
$$

This calculation neglects the spin–orbit coupling, so it applies when the Zeeman energy is larger than the fine-structure splitting (strong field). The six spin-orbital states form five levels with the slopes $m+2m_s=2,1,0,0,-1,-2$. The zero level contains $(m,m_s)=(1,-\tfrac12)$ and $(-1,\tfrac12)$. The slope $-1$ belongs to $(0,-\tfrac12)$.

```graph
bounds: [-0.55, 2.55, 4.45, -2.6]
height: 400
width: 720
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, -2.35], [0, 2.3]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -2.35], [1.15, -2.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[2.0, -2.35], [2.0, 2.3]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[2.0, -2.35], [3.15, -2.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [1.15, -2.5, 'B'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.15, -2.5, 'B'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.06, 2.3, 'ΔE/μ_B'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.5, 2.45, 'orbital only'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.5, 2.45, 'orbital + spin (g = 2)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: functiongraph, def: ['f:x', 0, 1], att: {fixed: true, strokeColor: '#925122', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:0', 0, 1], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-x', 0, 1], att: {fixed: true, strokeColor: '#287362', strokeWidth: 2.5}},
  {type: text, def: [1.04, 1, 'm = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.04, 0, 'm = 0'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.04, -1, 'm = −1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: functiongraph, def: ['f:2*(x-2)', 2, 3], att: {fixed: true, strokeColor: '#b91c1c', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:(x-2)', 2, 3], att: {fixed: true, strokeColor: '#925122', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:0', 2, 3], att: {fixed: true, strokeColor: '#166289', strokeWidth: 4.5}},
  {type: functiongraph, def: ['f:-(x-2)', 2, 3], att: {fixed: true, strokeColor: '#287362', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-2*(x-2)', 2, 3], att: {fixed: true, strokeColor: '#674896', strokeWidth: 2.5}},
  {type: text, def: [3.04, 2, '(1, ½)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.04, 1, '(0, ½)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.04, 0, '(1, −½), (−1, ½)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.04, -1, '(0, −½)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.04, -2, '(−1, −½)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 22** Zeeman shifts $\Delta E/\mu_B$ of the hydrogen $2p$ level against the field $B$, without spin–orbit coupling. Left: orbital shifts $mB$ for $m=1,0,-1$. Right: with the electron spin, the six states $(m,m_s)$ have slopes $m+2m_s$ and form five levels; the thick zero line is doubly degenerate.

### Ground state

In the hydrogen ground state, $n=1$ and $\ell=m=0$. Only the spin contributes, so the two spin projections split by $2\magnetic{\mu}_B\magnetic{B}$.

![[Kyle Kabasares - Quantum Mechanics II - Ground-state Zeeman doublet.png|**Fig. 23** Splitting of the hydrogen ground state by the electron spin interaction.]]

## Spin–orbit coupling from a boost

### Magnetic field in the rest frame

A boost mixes electric and magnetic fields. A particle moves with velocity $\mechanical{\mathbf v}$ in a laboratory electric field with $\magnetic{\mathbf B}=0$. In the instantaneous rest frame of the particle, the magnetic field is $\magnetic{\mathbf B}'\simeq-\mechanical{\mathbf v}\times\electric{\mathbf E}/\mechanical{c}$. The dipole coupling $-\magnetic{\boldsymbol{\mu}}_{\mathrm{spin}}\cdot\magnetic{\mathbf B}'$ can also be written as an electric dipole coupling $-\electric{\mathbf d}\cdot\electric{\mathbf E}$, with

$$
\electric{\mathbf d}
=
\frac{\mechanical{\mathbf v}\times\magnetic{\boldsymbol{\mu}}_{\mathrm{spin}}}{\mechanical{c}},
\qquad
\magnetic{\boldsymbol{\mu}}_{\mathrm{spin}}
=\frac{\electric{q}}{\mechanical{m}_e\mechanical{c}}\mechanical{\mathbf S}
\quad(g=2).
$$

### Central potential

For an electron in a central potential energy $V(\mechanical{r})$,

$$
\mechanical{\mathbf F}=-\electric{e}\electric{\mathbf E}=-\nabla V,
\qquad
\electric{e}\electric{\mathbf E}
=\frac{\mechanical{\mathbf r}}{\mechanical{r}}\frac{dV}{d\mechanical{r}}.
$$

Combine the spin coupling to the transformed magnetic field with the Thomas factor $1/2$, which comes from the rotation of the electron rest frame. At this order, replace $\mechanical{\mathbf v}$ by $\mechanical{\mathbf p}/\mechanical{m}_e$:

$$
\begin{aligned}
\Delta H
&=-\frac{1}{2\mechanical{m}_e^2\mechanical{c}^2}
\mechanical{\mathbf S}\cdot(\mechanical{\mathbf p}\times\nabla V)\\
&=\frac{1}{2\mechanical{m}_e^2\mechanical{c}^2}
(\nabla V\times\mechanical{\mathbf p})\cdot\mechanical{\mathbf S}\\
&=\frac{1}{2\mechanical{m}_e^2\mechanical{c}^2}
\frac{1}{\mechanical{r}}\frac{dV}{d\mechanical{r}}\,
\mechanical{\mathbf L}\cdot\mechanical{\mathbf S}.
\end{aligned}
$$

The cross product can be reversed with a minus sign because the curl of $\nabla V$ vanishes. In the last step, $\nabla V=(\mechanical{\mathbf r}/\mechanical{r})\,dV/d\mechanical{r}$ and $\mechanical{\mathbf r}\times\mechanical{\mathbf p}=\mechanical{\mathbf L}$. The term $\mechanical{\mathbf L}\cdot\mechanical{\mathbf S}$ commutes with $\mechanical{\mathbf J}^2$ and $\mechanical{J}_z$ but not with $\mechanical{L}_z$ or $\mechanical{S}_z$, so the coupled basis diagonalizes it.

## Practice problem on coupled spins

### Problem

Consider two spin-$1/2$ particles with the spin coupling $A$ and a magnetic field at their respective positions:

$$
H=A\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2
-\frac{\electric{q}}{\mechanical{m}\mechanical{c}}
\left[\magnetic{\mathbf B}(\mechanical{\mathbf r}_1)\cdot\mechanical{\mathbf S}_1
+\magnetic{\mathbf B}(\mechanical{\mathbf r}_2)\cdot\mechanical{\mathbf S}_2\right].
$$

Find the energy levels.

### Choice of basis

One choice is to use the spin–spin coupling as $H_0$ and the field terms as the perturbation. Another choice is to diagonalize the full $4\times4$ matrix in the spin space. A uniform field allows an exact solution in the coupled basis.

The product basis, ordered by the individual spin projections, is

$$
\lvert\uparrow\uparrow\rangle,\quad
\lvert\uparrow\downarrow\rangle,\quad
\lvert\downarrow\uparrow\rangle,\quad
\lvert\downarrow\downarrow\rangle.
$$

The triplet and singlet basis is

$$
\lvert\uparrow\uparrow\rangle,\quad
\lvert\downarrow\downarrow\rangle,\quad
\frac{\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle}{\sqrt{2}},\quad
\frac{\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle}{\sqrt{2}}.
$$

In the product basis, $\mechanical{S}_{i1}=(\hbar/2)(\sigma_i\otimes I_2)$ and $\mechanical{S}_{i2}=(\hbar/2)(I_2\otimes\sigma_i)$. The coupling is the sum of the three component products:

$$
\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2
=\mechanical{S}_{x1}\mechanical{S}_{x2}
+\mechanical{S}_{y1}\mechanical{S}_{y2}
+\mechanical{S}_{z1}\mechanical{S}_{z2}.
$$

For either one-particle factor, the $x$ and $y$ components are

$$
\mechanical{S}_x=\frac{\hbar}{2}\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\mechanical{S}_y=\frac{\hbar}{2}\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
$$

The sum of the three Kronecker products gives

$$
\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2=\frac{\hbar^2}{4}
\begin{pmatrix}1&0&0&0\\0&-1&2&0\\0&2&-1&0\\0&0&0&1\end{pmatrix}.
$$

Its eigenvalues are $\hbar^2/4$ (three times, the triplet) and $-3\hbar^2/4$ (the singlet).

### Solution for a uniform field

For a uniform field $\magnetic{\mathbf B}=\magnetic{B}\hat{\mathbf z}$, the field term is $-(\electric{q}\magnetic{B}/\mechanical{m}\mechanical{c})\mechanical{J}_z$ with $\mechanical{J}_z=\mechanical{S}_{1z}+\mechanical{S}_{2z}$. It commutes with $\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2$, so the triplet–singlet basis diagonalizes $H$. With $\mechanical{\omega}=\electric{q}\magnetic{B}/(\mechanical{m}\mechanical{c})$:

| State | $m$ | Energy |
| --- | --- | --- |
| $\lvert1,1\rangle=\lvert\uparrow\uparrow\rangle$ | $1$ | $A\hbar^2/4-\hbar\mechanical{\omega}$ |
| $\lvert1,0\rangle$ | $0$ | $A\hbar^2/4$ |
| $\lvert1,-1\rangle=\lvert\downarrow\downarrow\rangle$ | $-1$ | $A\hbar^2/4+\hbar\mechanical{\omega}$ |
| $\lvert0,0\rangle$ | $0$ | $-3A\hbar^2/4$ |

Both spins have the same factor $\electric{q}/(\mechanical{m}\mechanical{c})$ and feel the same field, so the $m=0$ block stays diagonal.

### Nonuniform field

If $\magnetic{\mathbf B}(\mechanical{\mathbf r}_1)\ne\magnetic{\mathbf B}(\mechanical{\mathbf r}_2)$, the field term contains $\mechanical{S}_{1z}-\mechanical{S}_{2z}$. This operator connects $\lvert1,0\rangle$ and $\lvert0,0\rangle$, so the two $m=0$ levels mix and repel. For the full matrix and a plot of the levels, see [[Spin in magnetic fields and atomic Zeeman splitting]].

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{m}$, $\mechanical{m}_e$ | $\unit{kg}$ | Mass | Mass of a general charged particle and electron mass. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Cartesian coordinates | Components of the position vector in $\mechanical{\mathbf r}\cdot\boldsymbol\sigma$. |
| $\mechanical{\mathbf r}$, $\mechanical{r}$, $\mechanical{r}_{12}$ | $\unit{m}$ | Position and distances | Position vector, distance from the nucleus, and distance between the two electrons. |
| $\mechanical{\mathbf p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Canonical momentum operator of the electron. |
| $\mechanical{\mathbf v}$ | $\unit{m\,s^{-1}}$ | Velocity | Velocity of the particle in the laboratory frame. |
| $\mechanical{\mathbf F}$ | $\unit{N}$ | Force | Force on the electron in the central potential. |
| $\mechanical{\varphi}$ | $\unit{rad}$ | Rotation angle | Angle of the rotation that acts on vectors and spinors. |
| $\mechanical{\omega}$ | $\unit{rad\,s^{-1}}$ | Larmor angular frequency | Field parameter $\electric{q}\magnetic{B}/(\mechanical{m}\mechanical{c})$ in the practice problem. |
| $V$ | $\unit{J}$ | Potential energy | Central potential energy of the electron. |
| $H$, $H_0$, $H'$, $\Delta H$ | $\unit{J}$ | Hamiltonians | Full, field-free, first-order magnetic, and spin–orbit Hamiltonians. |
| $\Delta\energy{E}^{(1)}$ | $\unit{J}$ | First-order Zeeman shift | Energy shift of a hydrogen level in a uniform magnetic field. |
| $A$ | $\unit{J^{-1}\,s^{-2}}$ | Spin–spin coupling constant | Coefficient of $\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2$ in the practice problem. |
| $\electric{\phi}$ | $\unit{V}$ | Scalar electric potential | External scalar potential, set to zero for the uniform magnetic field. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Vector potential of the uniform magnetic field. |
| $\magnetic{\mathbf B}$, $\magnetic{B}$, $\magnetic{\mathbf B}'$ | $\unit{T}$ | Magnetic flux density | Laboratory field and the field in the particle rest frame. |
| $\electric{\mathbf E}$ | $\unit{V\,m^{-1}}$ | Electric field strength | Laboratory electric field. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Vacuum light speed in the Gaussian-unit expressions. |
| $\electric{q}$ | $\unit{C}$ | Electric charge | Signed charge of the particle, with the value expressed in the unit system used for the potentials. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge magnitude | Positive magnitude of the proton or electron charge. |
| $g$ | $1$ | Spin g-factor | Ratio between the spin magnetic moment and the classical value for the same angular momentum. |
| $\alpha$ | $1$ | Fine-structure constant | Coupling constant in the leading correction to $g-2$. |
| $\mechanical{\mathbf L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Total orbital angular momentum and its projection on the $z$-axis. |
| $\mechanical{\mathbf S}$, $\mechanical{S}_i$ | $\unit{J\,s}$ | Spin angular momentum | Intrinsic angular momentum and its Cartesian components. |
| $\mechanical{\mathbf J}$, $\mechanical{J}_i$ | $\unit{J\,s}$ | Total angular momentum | Sum of orbital and spin angular momentum or of two subsystems' angular momenta. |
| $j$, $m$, $\ell$, $m_s$ | $1$ | Angular momentum quantum numbers | Total, magnetic, orbital, and spin projection quantum numbers. |
| $\magnetic{\boldsymbol{\mu}},\magnetic{\mu}_B$ | $\unit{erg/G}$ | Magnetic dipole moment and Bohr magneton | The orbital and spin contributions couple to a magnetic field. |
| $\electric{\mathbf d}$ | $\unit{statC}\cdot\unit{cm}$ | Electric dipole moment | Effective electric moment of a moving magnetic dipole in Gaussian units. |

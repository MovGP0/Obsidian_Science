---
title: "Spin in magnetic fields and atomic Zeeman splitting"
---

> [!TLDR]
> A magnetic field makes a spin precess and shifts spin levels. For two coupled spins, a field difference mixes the triplet and singlet $m_s=0$ states; for an atom, the weak-field shift is $\Delta E=g_J\mu_B m_jB$ with the Landé factor $g_J$.

This note applies the magnetic interaction to spin in three steps. First, a single spin-$1/2$ precesses in a field. Second, two coupled spins in different fields show level repulsion. Third, an atom with orbital and spin angular momentum gets the Zeeman shift with the Landé factor. The last section keeps other review topics from the same lectures.

> [!note]
> Units. The spin and gauge sections use Gaussian units, so the speed of light $\mechanical{c}$ appears in the couplings, for example $\electric{q}\magnetic{\mathbf A}/\mechanical{c}$. The hydrogen radial equation and the gas equations use SI units. In SI units, remove the factor $1/\mechanical{c}$ from the magnetic couplings.

## A spin-$1/2$ particle in a magnetic field

### Pauli equation

Write the state as a spinor wavefunction with an up and a down component. A superposition of normalized orthogonal spin states has coefficients $c_1,c_2$ with $\lvert c_1\rvert^2+\lvert c_2\rvert^2=1$. With the coefficients absorbed into the components, the Schrödinger equation is

$$
i\hbar\frac{\partial}{\partial\mechanical{t}}
\begin{pmatrix}\psi_\uparrow\\\psi_\downarrow\end{pmatrix}
=
\left\{
\left[\frac{1}{2\mechanical{m}}\left(-i\hbar\nabla-\frac{\electric{q}}{\mechanical{c}}\magnetic{\mathbf A}\right)^2
+V(\mechanical{\mathbf r},\mechanical{t})\right]I_2
-\frac{g\electric{q}\hbar}{4\mechanical{m}\mechanical{c}}\boldsymbol{\sigma}\cdot\magnetic{\mathbf B}
\right\}
\begin{pmatrix}\psi_\uparrow\\\psi_\downarrow\end{pmatrix}.
$$

The bracket acts in the same way on both components. Only the last term acts on the spin. The three Pauli matrices give

$$
\boldsymbol{\sigma}\cdot\magnetic{\mathbf B}=
\begin{pmatrix}
\magnetic{B}_z&\magnetic{B}_x-i\magnetic{B}_y\\
\magnetic{B}_x+i\magnetic{B}_y&-\magnetic{B}_z
\end{pmatrix}.
$$

### Spin precession

Neglect the orbital motion and keep only the spin term, $H_{\mathrm{sp}}=-g\electric{q}\mechanical{\mathbf S}\cdot\magnetic{\mathbf B}/(2\mechanical{m}\mechanical{c})$, with $\mechanical{\mathbf S}=\hbar\boldsymbol\sigma/2$. A spin-independent energy eigenvalue $\energy{E}_n$ adds only a common phase $e^{-i\energy{E}_n\mechanical{t}/\hbar}$. In the Heisenberg picture, the spin operator obeys

$$
i\hbar\frac{d\mechanical{S}_i}{d\mechanical{t}}
=[\mechanical{S}_i,H_{\mathrm{sp}}]
=-\frac{g\electric{q}}{2\mechanical{m}\mechanical{c}}
[\mechanical{S}_i,\mechanical{S}_j]\magnetic{B}_j.
$$

With $[\mechanical{S}_i,\mechanical{S}_j]=i\hbar\epsilon_{ijk}\mechanical{S}_k$, the factor $i\hbar$ from the commutator cancels the $i\hbar$ on the left:

$$
\frac{d\mechanical{S}_i}{d\mechanical{t}}
=-\frac{g\electric{q}}{2\mechanical{m}\mechanical{c}}
\epsilon_{ijk}\magnetic{B}_j\mechanical{S}_k.
$$

In vector form, the spin precession equation is the classical torque equation:

$$
\frac{d\mechanical{\mathbf S}}{d\mechanical{t}}
=\frac{g\electric{q}}{2\mechanical{m}\mechanical{c}}\mechanical{\mathbf S}\times\magnetic{\mathbf B}
=\magnetic{\boldsymbol{\mu}}_{\mathrm{spin}}\times\magnetic{\mathbf B}.
$$

The change of $\mechanical{\mathbf S}$ is perpendicular to $\mechanical{\mathbf S}$ and to $\magnetic{\mathbf B}$. Thus the spin keeps its length and its angle to the field, and it turns about $\magnetic{\mathbf B}$ with the Larmor angular frequency $\lvert g\electric{q}\magnetic{B}/(2\mechanical{m}\mechanical{c})\rvert$. For more detail, see [[10.04 Larmor Precession]].

## Two coupled spins in a magnetic field

### Spin–spin coupling

Write the spin coupling with ladder operators or with the total spin $\mechanical{\mathbf S}_T=\mechanical{\mathbf S}_1+\mechanical{\mathbf S}_2$:

$$
\begin{aligned}
\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2
&=\tfrac12(\mechanical{S}_{+1}\mechanical{S}_{-2}+\mechanical{S}_{-1}\mechanical{S}_{+2})
+\mechanical{S}_{z1}\mechanical{S}_{z2}\\
&=\tfrac12(\mechanical{\mathbf S}_T^2-\mechanical{\mathbf S}_1^2-\mechanical{\mathbf S}_2^2).
\end{aligned}
$$

For two spins $1/2$, $\mechanical{\mathbf S}_1^2=\mechanical{\mathbf S}_2^2=\tfrac34\hbar^2$, and $\mechanical{\mathbf S}_T^2$ is $2\hbar^2$ for the triplet and $0$ for the singlet. For the coupling $K\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2$, the triplet thus has the spin-coupling energy $a=K\hbar^2/4$, and the singlet has $\tilde a=-3K\hbar^2/4$.

### Hamiltonian matrix

Now put the spins in fields $\magnetic{B}_i\hat{\mathbf z}$, which can be different at the two positions. With $g=2$, set $b_i=-\electric{q}\hbar\magnetic{B}_i/(\mechanical{m}\mechanical{c})$, so that the Zeeman term of spin $i$ is $b_i\mechanical{S}_{zi}/\hbar$. Use the ordered basis $\lvert1,1\rangle,\lvert1,0\rangle,\lvert1,-1\rangle,\lvert0,0\rangle$, with the singlet $\lvert0,0\rangle=(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)/\sqrt2$. The Hamiltonian is

$$
H=
\begin{pmatrix}
a+(b_1+b_2)/2&0&0&0\\
0&a&0&(b_1-b_2)/2\\
0&0&a-(b_1+b_2)/2&0\\
0&(b_1-b_2)/2&0&\tilde a
\end{pmatrix}.
$$

The field-difference term connects only the two $m_s=0$ states. It vanishes for a uniform field.

### Eigenvalues and level repulsion

The states $\lvert1,\pm1\rangle$ do not mix with other states, so their energies are $a\pm(b_1+b_2)/2$. The $m_s=0$ block is a $2\times2$ matrix with eigenvalues

$$
\energy{E}_\pm=\frac{a+\tilde a}{2}\pm\sqrt{\left(\frac{a-\tilde a}{2}\right)^2+\left(\frac{b_1-b_2}{2}\right)^2}
=-\frac{K\hbar^2}{4}\pm\sqrt{\frac{K^2\hbar^4}{4}+\frac{(b_1-b_2)^2}{4}}.
\tag{1}
$$

The two levels never cross. In a uniform field ($b_1=b_2$), they are the triplet and the singlet, separated by $K\hbar^2$. In a strongly nonuniform field ($\lvert b_1-b_2\rvert\gg K\hbar^2$), the eigenstates become the product states $\lvert\uparrow\downarrow\rangle$ and $\lvert\downarrow\uparrow\rangle$, with energies near $-K\hbar^2/4\pm(b_1-b_2)/2$.

```graph
bounds: [-3.6, 1.8, 5.0, -2.25]
height: 420
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-3.2, -2.05], [3.3, -2.05]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -2.05], [0, 1.7]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [0.1, 1.62, 'E/(Kħ²)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.4, -2.05, '(b₁ − b₂)/(Kħ²)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-2, -2.17, '−2'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2, -2.17, '2'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.08, 1, '1'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.08, -1, '−1'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: functiongraph, def: ['f:-0.25+0.5*x', -2.6, 3.0], att: {fixed: true, strokeColor: '#94a3b8', strokeWidth: 1.2, dash: 2}},
  {type: functiongraph, def: ['f:-0.25-0.5*x', -3.0, 2.6], att: {fixed: true, strokeColor: '#94a3b8', strokeWidth: 1.2, dash: 2}},
  {type: functiongraph, def: ['f:0.85', -3.0, 3.0], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-0.35', -3.0, 3.0], att: {fixed: true, strokeColor: '#287362', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-0.25+sqrt(0.25+x*x/4)', -3.0, 3.0], att: {fixed: true, strokeColor: '#925122', strokeWidth: 3}},
  {type: functiongraph, def: ['f:-0.25-sqrt(0.25+x*x/4)', -3.0, 3.0], att: {fixed: true, strokeColor: '#674896', strokeWidth: 3}},
  {type: text, def: [3.08, 0.85, '|1,1⟩'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.08, -0.35, '|1,−1⟩'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.08, 1.33, 'E₊'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.08, -1.83, 'E₋'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.12, 0.38, '|1,0⟩'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'bottom', useMathJax: false}},
  {type: text, def: [0.12, -0.8, '|0,0⟩'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top', useMathJax: false}},
  {type: line, def: [[-0.6, 0.25], [-0.6, -0.75]], att: {straightFirst: false, straightLast: false, firstArrow: true, lastArrow: true, fixed: true, strokeColor: '#b91c1c', strokeWidth: 1.5}},
  {type: text, def: [-0.7, -0.25, 'Kħ²'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 24** Energies of two coupled spins against the field difference $(b_1-b_2)/(K\hbar^2)$, with $(b_1+b_2)/2=0.6\,K\hbar^2$ fixed. The flat lines are $\lvert1,\pm1\rangle$. The two $m_s=0$ levels $\energy{E}_\pm$ of Eq. (1) repel each other: they start as $\lvert1,0\rangle$ and $\lvert0,0\rangle$, separated by $K\hbar^2$, and approach the dashed product-state energies $-K\hbar^2/4\pm(b_1-b_2)/2$.

The curves $\energy{E}_+$ and $\lvert1,1\rangle$ cross, because states with different $m_s$ do not mix. Only states with the same $m_s$ repel.

## Gauge transformation of a uniform field

Start from the symmetric gauge $\magnetic{\mathbf A}=\tfrac12\magnetic{\mathbf B}\times\mechanical{\mathbf r}$. For $\magnetic{\mathbf B}=\magnetic{B}\hat{\mathbf z}$, the gauge function $\chi=-\magnetic{B}\mechanical{x}\mechanical{y}/2$ gives

$$
\magnetic{\mathbf A}'=\magnetic{\mathbf A}+\nabla\chi
=\frac{\magnetic{B}}{2}(-\mechanical{y},\mechanical{x},0)
+\frac{\magnetic{B}}{2}(-\mechanical{y},-\mechanical{x},0)
=(-\magnetic{B}\mechanical{y},0,0).
$$

Both potentials give the same field, $\nabla\times\magnetic{\mathbf A}'=\magnetic{B}\hat{\mathbf z}$. The wavefunction changes by a position-dependent phase, $\psi'=\exp(i\electric{q}\chi/(\hbar\mechanical{c}))\psi$, so all probabilities stay the same. For an electron ($\electric{q}=-\electric{e}$), this is $\psi'=\exp(i\electric{e}\magnetic{B}\mechanical{x}\mechanical{y}/(2\hbar\mechanical{c}))\psi$.

## Zeeman effect in atoms

### Hamiltonian

For several electrons, add the orbital and spin angular momenta of all electrons:

$$
\mechanical{\mathbf L}=\sum_i\mechanical{\boldsymbol{\ell}}_i,\qquad
\mechanical{\mathbf S}=\sum_i\mechanical{\mathbf S}_i.
$$

In a uniform field and with $g=2$, the expansion of the minimal-coupling kinetic energy plus the spin term gives

$$
H=H_0+
\frac{\magnetic{\mu}_B}{\hbar}\left(\mechanical{\mathbf L}+2\mechanical{\mathbf S}\right)\cdot\magnetic{\mathbf B}
+\frac{\electric{e}^2}{8\mechanical{m}_e\mechanical{c}^2}\sum_i
\lvert\magnetic{\mathbf B}\times\mechanical{\mathbf r}_i\rvert^2.
$$

Here $H_0$ contains the kinetic energy and the field-free interactions. The factor $1/\hbar$ makes the angular momenta dimensionless. The last term is quadratic in $\magnetic{B}$ and is very small in a weak field. In a weak field along $z$, the linear shift is

$$
\Delta\energy{E}^{(1)}=
\frac{\magnetic{\mu}_B\magnetic{B}}{\hbar}
\left(\langle\mechanical{L}_z\rangle+2\langle\mechanical{S}_z\rangle\right)
=
\frac{\magnetic{\mu}_B\magnetic{B}}{\hbar}
\left(\langle\mechanical{J}_z\rangle+\langle\mechanical{S}_z\rangle\right).
$$

### Why $\langle\mechanical{S}_z\rangle$ needs care

"Weak field" means that the Zeeman energy is much smaller than the spin–orbit (fine-structure) splitting. Then the unperturbed states are the simultaneous eigenstates of $\mechanical{\mathbf J}^2,\mechanical{J}_z,\mechanical{\mathbf L}^2,\mechanical{\mathbf S}^2$. The axial symmetry keeps $\mechanical{J}_z$, so $\langle\mechanical{J}_z\rangle=\hbar m_j$. The remaining task is to calculate $\langle\mechanical{S}_z\rangle$, because these states are not eigenstates of $\mechanical{S}_z$.

The physical picture: spin–orbit coupling makes $\mechanical{\mathbf L}$ and $\mechanical{\mathbf S}$ precess rapidly about $\mechanical{\mathbf J}$. Only the component of $\mechanical{\mathbf S}$ along $\mechanical{\mathbf J}$ survives the average. Thus, within a fixed total-angular-momentum multiplet, the expectation of $\mechanical{\mathbf S}$ is parallel or antiparallel to that of $\mechanical{\mathbf J}$.

### Landé factor

Within a fixed $(\ell,s,j)$ multiplet with $j>0$, the projection of the spin operator onto the multiplet is proportional to $\mechanical{\mathbf J}$. Write $\langle\mechanical{S}_z\rangle=\alpha\langle\mechanical{J}_z\rangle=\alpha\hbar m_j$. To find $\alpha$, use

$$
\mechanical{\mathbf S}\cdot\mechanical{\mathbf J}
=\mechanical{\mathbf S}^2+\mechanical{\mathbf S}\cdot\mechanical{\mathbf L}
=\tfrac12\left(\mechanical{\mathbf J}^2+\mechanical{\mathbf S}^2-\mechanical{\mathbf L}^2\right).
$$

The expectation value in the multiplet gives

$$
\alpha\hbar^2j(j+1)
=\frac{\hbar^2}{2}\left[j(j+1)+s(s+1)-\ell(\ell+1)\right].
$$

The linear shift for a field along $z$ is therefore

$$
\Delta\energy{E}^{(1)}=\magnetic{\mu}_B g_J m_j\magnetic{B},
\qquad
g_J=1+\frac{j(j+1)+s(s+1)-\ell(\ell+1)}{2j(j+1)}.
\tag{2}
$$

The quantity $g_J$ is the Landé factor for orbital and spin factors $1$ and $2$. Equivalently, the magnetic moment projected onto the multiplet is $-\magnetic{\mu}_B g_J\mechanical{\mathbf J}/\hbar$, so the shift is the expectation value of $-\magnetic{\boldsymbol{\mu}}\cdot\magnetic{\mathbf B}$. Check the limits: for $s=0$, $g_J=1$ (pure orbital), and for $\ell=0$, $g_J=2$ (pure spin).

### Example: the $2P$ levels of a one-electron atom

For one electron in a $p$ orbital, $\ell=1$ and $s=\tfrac12$, so $j=\tfrac32$ or $j=\tfrac12$. Eq. (2) gives

$$
g_J({}^2P_{3/2})=1+\frac{\tfrac{15}{4}+\tfrac34-2}{2\cdot\tfrac{15}{4}}=\frac43,
\qquad
g_J({}^2P_{1/2})=1+\frac{\tfrac34+\tfrac34-2}{2\cdot\tfrac34}=\frac23.
$$

The ${}^2P_{3/2}$ level splits into four sublevels with $\Delta\energy{E}=\tfrac43m_j\magnetic{\mu}_B\magnetic{B}$ for $m_j=\pm\tfrac32,\pm\tfrac12$. The ${}^2P_{1/2}$ level splits into two sublevels with $\Delta\energy{E}=\pm\tfrac13\magnetic{\mu}_B\magnetic{B}$. The spacing is different in the two levels, so the spectral lines do not form the simple triplet of the normal Zeeman effect. This is the *anomalous* Zeeman effect.

```graph
bounds: [-0.62, 5.7, 1.7, -3.5]
height: 440
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[0, -3.0], [1.32, -3.0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, -3.0], [0, 5.55]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [1.36, -3.0, 'B (T)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.03, 5.5, 'E/μ_B (T), offsets not to scale'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: line, def: [[0.5, -3.06], [0.5, -2.94]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[1.0, -3.06], [1.0, -2.94]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [0.5, -3.12, '0.5'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [1.0, -3.12, '1.0'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: functiongraph, def: ['f:2.5+2*x', 0, 1.2], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:2.5+(2/3)*x', 0, 1.2], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:2.5-(2/3)*x', 0, 1.2], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:2.5-2*x', 0, 1.2], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-2+(1/3)*x', 0, 1.2], att: {fixed: true, strokeColor: '#925122', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:-2-(1/3)*x', 0, 1.2], att: {fixed: true, strokeColor: '#925122', strokeWidth: 2.5}},
  {type: text, def: [-0.04, 2.5, '²P₃/₂, g = 4/3'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.04, -2, '²P₁/₂, g = 2/3'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, 4.9, 'm = 3/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, 3.3, 'm = 1/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, 1.7, 'm = −1/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, 0.1, 'm = −3/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, -1.6, 'm = 1/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.23, -2.4, 'm = −1/2'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 25** Weak-field Zeeman splitting $\Delta E=g_J\mu_Bm_jB$ of the ${}^2P_{3/2}$ level ($g_J=4/3$, slopes $\pm2$ and $\pm\tfrac23$) and the ${}^2P_{1/2}$ level ($g_J=2/3$, slopes $\pm\tfrac13$), in units of $\mu_B$. The zero-field energies are shifted for clarity; only the slopes are to scale. The labels give $m_j$.

The linear lines are valid only while the Zeeman energy stays much smaller than the fine-structure splitting. In a strong field the coupling of $\mechanical{\mathbf L}$ and $\mechanical{\mathbf S}$ breaks (Paschen–Back regime). For the hydrogen corrections, see [[12.07 Fine-Structure and Zeeman Corrections]].

## Other review topics from the same lectures

These topics are not about spin, but they appear in the same lectures. They are kept here as short summaries. For the full treatment, see [[12.03 Solution of the Radial Equation]], [[09.02 van der Waals Equation]], and [[09.03 Virial Expansion]].

### Hydrogen radial wavefunction

In SI units, the radial Schrödinger equation is

$$
\left[
-\frac{\hbar^2}{2\mechanical{m}_e\mechanical{r}^2}
\frac{d}{d\mechanical{r}}\left(\mechanical{r}^2\frac{d}{d\mechanical{r}}\right)
+\frac{\ell(\ell+1)\hbar^2}{2\mechanical{m}_e\mechanical{r}^2}
-\frac{\electric{e}^2}{4\pi\electric{\epsilon}_0\mechanical{r}}
\right]R(\mechanical{r})=\energy{E}R(\mechanical{r}).
$$

The first term is the radial kinetic energy. The second term is the angular kinetic energy and acts as a centrifugal barrier. The characteristic atomic size is of order $10^{-10}\,\unit{m}$. For comparison, the nuclear size is of order $10^{-15}\,\unit{m}$.

The bound-state radial function decays exponentially at large $\mechanical{r}$ and behaves as $B\mechanical{r}^{\ell}$ near the origin. For $\ell=0,1,2$, the leading behaviors are $B$, $B\mechanical{r}$, and $B\mechanical{r}^2$. The full radial function is

$$
R_{n\ell}(\mechanical{r})=Ae^{-\signal{k}\mechanical{r}}\mechanical{r}^{\ell}v_n^\ell(\mechanical{r}),
\qquad
j_{\max}=n-\ell-1,
$$

where $v_n^\ell$ is a polynomial of degree $j_{\max}$. The radial normalization is

$$
\int_0^\infty \lvert R_{n\ell}(\mechanical{r})\rvert^2\mechanical{r}^2\,d\mechanical{r}=1.
$$

### Real gases and the van der Waals equation

At high pressure and low temperature, a gas can condense to a liquid. The van der Waals equation is

$$
\left[\mechanical{P}+a\left(\frac{n}{\mechanical{V}}\right)^2\right](\mechanical{V}-nb)=nR\thermal{T}.
$$

The constant $a$ accounts for the intermolecular attraction, and $b$ for the excluded volume per mole. The pressure correction $\mechanical{P}\mapsto\mechanical{P}+a(n/\mechanical{V})^2$ adds back the decrease in pressure that the attractive forces cause. The available volume is $\mechanical{V}-nb$, where $nb$ is the volume that the finite molecular size excludes.

For hard spheres of radius $\mechanical{r}$, the minimum distance between centers is $2\mechanical{r}$. The sphere that is closed to the center of a second particle has eight times the volume of one molecule. In the dilute hard-sphere model, each pair is counted once, so the excluded-volume contribution per molecule to the second virial coefficient is four times the molecular volume.

![[Kyle Kabasares - Quantum Mechanics II - Hard-sphere contact.png|**Fig. 26** The centers of two touching hard spheres are separated by one diameter.]]

At low molar density, $n/\mechanical{V}\to0$, the equation approaches the ideal gas law. With the molar volume $\mechanical{v}=\mechanical{V}/n$,

$$
\left(\mechanical{P}+\frac{a}{\mechanical{v}^2}\right)(\mechanical{v}-b)=R\thermal{T}.
$$

### Boyle temperature and virial expansion

At high temperature, the isotherms resemble the rectangular hyperbolae of Boyle's law. Expand the equation of state in the molar density $1/\mechanical{v}$:

$$
\mechanical{P}\mechanical{v}
=R\thermal{T}
\left[1+\frac{A(\thermal{T})}{\mechanical{v}}+
\frac{B(\thermal{T})}{\mechanical{v}^2}+\cdots\right].
$$

This is the virial equation of state. The Boyle temperature is the temperature where the leading correction $A(\thermal{T})$ vanishes.

The pressure–volume sketch compares the Boyle-temperature isotherm, the critical isotherm, and a subcritical van der Waals curve. The dotted boundary marks the liquid–vapor coexistence region.

![[Kyle Kabasares - Quantum Mechanics II - Boyle and critical isotherms.png|**Fig. 27** Pressure–volume sketch with the Boyle and critical isotherms and a subcritical loop.]]

At the Boyle temperature $\thermal{T}_B$, the leading virial correction is zero, $A(\thermal{T}_B)=0$. To find it, rearrange the van der Waals equation and expand for $\mechanical{v}\gg b$:

$$
\begin{aligned}
\mechanical{P}\mechanical{v}
&=R\thermal{T}\left(1-\frac{b}{\mechanical{v}}\right)^{-1}-\frac{a}{\mechanical{v}}\\
&=R\thermal{T}\left[1+\frac{b}{\mechanical{v}}+O(\mechanical{v}^{-2})\right]-\frac{a}{\mechanical{v}}\\
&=R\thermal{T}+\frac{bR\thermal{T}-a}{\mechanical{v}}+O(\mechanical{v}^{-2}).
\end{aligned}
$$

The coefficient of $\mechanical{v}^{-1}$ vanishes when $bR\thermal{T}_B=a$, so

$$
\thermal{T}_B=\frac{a}{Rb}.
$$

At that temperature, the first deviation from the ideal gas law is of order $\mechanical{v}^{-2}$: the repulsion ($b$) and the attraction ($a$) cancel to first order.

## Source

Kyle Kabasares, *Quantum Mechanics II (Physics 215B, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\mechanical{t}$ | $\unit{s}$ | Time | Time in the Schrödinger equation and in the spin precession. |
| $\mechanical{m}$, $\mechanical{m}_e$ | $\unit{kg}$ | Mass | Particle mass and electron mass. |
| $\mechanical{x}$, $\mechanical{y}$ | $\unit{m}$ | Cartesian coordinates | Coordinates in the gauge function and in the vector potential. |
| $\mechanical{\mathbf r}$, $\mechanical{r}$ | $\unit{m}$ | Position and radius | Position vector and radial distance. In the hard-sphere model, $\mechanical{r}$ is the sphere radius. |
| $\energy{E}$, $\energy{E}_n$, $\energy{E}_\pm$ | $\unit{J}$ | Energy eigenvalue | Energy of a stationary state; $\energy{E}_\pm$ are the mixed $m_s=0$ levels of two spins. |
| $\Delta\energy{E}^{(1)}$ | $\unit{J}$ | First-order Zeeman shift | Linear energy shift of an atomic level in a weak field. |
| $V$ | $\unit{J}$ | Potential energy | Scalar potential energy in the spinor Hamiltonian. |
| $K$ | $\unit{J^{-1}\,s^{-2}}$ | Spin–spin coupling constant | Coefficient of $\mechanical{\mathbf S}_1\cdot\mechanical{\mathbf S}_2$ in the Hamiltonian. |
| $a$, $\tilde a$ (spin) | $\unit{J}$ | Spin-coupling energies | Spin–spin energy of the triplet and of the singlet. |
| $b_i$ | $\unit{J}$ | Zeeman energy parameter | Field-dependent energy $-\electric{q}\hbar\magnetic{B}_i/(\mechanical{m}\mechanical{c})$ for spin $i$. |
| $\magnetic{\mathbf B}$, $\magnetic{B}_i$ | $\unit{T}$ | Magnetic flux density | Applied magnetic field and its components. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Vector potential of the uniform field. |
| $\chi$ | $\unit{T\,m^2}$ | Gauge function | Scalar function whose gradient changes the gauge of $\magnetic{\mathbf A}$. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Vacuum light speed in the Gaussian-unit coupling terms. |
| $\electric{q}$ | $\unit{C}$ | Electric charge | Signed charge of the particle, with the value expressed in the unit system used for the potentials. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge magnitude | Positive magnitude of the proton or electron charge. |
| $\electric{\epsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | Constant in the SI Coulomb potential. |
| $g$, $g_J$ | $1$ | g-factor and Landé factor | Spin g-factor and the effective g-factor of a $(\ell,s,j)$ multiplet. |
| $\magnetic{\mu}_B$ | $\unit{J\,T^{-1}}$ | Bohr magneton | Unit of the atomic magnetic moment. |
| $\magnetic{\boldsymbol{\mu}}$, $\magnetic{\boldsymbol{\mu}}_{\mathrm{spin}}$ | $\unit{J\,T^{-1}}$ | Magnetic moment | Magnetic moment of the atom and of the spin. |
| $\mechanical{\mathbf L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Total orbital angular momentum and its projection on the $z$-axis. |
| $\mechanical{\mathbf S}$, $\mechanical{S}_i$ | $\unit{J\,s}$ | Spin angular momentum | Intrinsic angular momentum and its Cartesian components. |
| $\mechanical{\mathbf J}$, $\mechanical{J}_z$ | $\unit{J\,s}$ | Total angular momentum | Sum of orbital and spin angular momentum. |
| $\ell$, $s$, $j$, $m_j$, $m_s$ | $1$ | Angular momentum quantum numbers | Orbital, spin, and total quantum numbers, and the projection quantum numbers. |
| $\alpha$ | $1$ | Projection factor | Ratio $\langle\mechanical{S}_z\rangle/\langle\mechanical{J}_z\rangle$ in a fixed multiplet. |
| $R_{n\ell}$ | $\unit{m^{-3/2}}$ | Radial wavefunction | Radial part of the hydrogen wavefunction. |
| $\signal{k}$ | $\unit{m^{-1}}$ | Radial decay constant | Exponential decay rate of the bound radial function. |
| $\mechanical{P}$ | $\unit{Pa}$ | Pressure | Gas pressure. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | Container volume. |
| $\mechanical{v}$ | $\unit{m^3\,mol^{-1}}$ | Molar volume | Container volume per mole in the gas equations. |
| $n$ | $\unit{mol}$ | Amount of substance | Number of moles in the van der Waals equation. |
| $R$ | $\unit{J\,mol^{-1}\,K^{-1}}$ | Molar gas constant | Factor that multiplies absolute temperature in the gas equations. |
| $\thermal{T}$, $\thermal{T}_B$ | $\unit{K}$ | Temperature and Boyle temperature | Gas temperature and the temperature at which the second virial coefficient vanishes. |
| $a$ (gas) | $\unit{Pa\,m^6\,mol^{-2}}$ | van der Waals attraction parameter | Attractive pressure correction. |
| $b$ (gas) | $\unit{m^3\,mol^{-1}}$ | van der Waals excluded volume | Excluded volume per mole. |
| $A(\thermal{T})$ | $\unit{m^3\,mol^{-1}}$ | Second virial coefficient | First correction to the ideal-gas compressibility factor in powers of molar density. |
| $B(\thermal{T})$ | $\unit{m^6\,mol^{-2}}$ | Third virial coefficient | Second correction to the ideal-gas compressibility factor. |

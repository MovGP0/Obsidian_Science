---
title: "Dirac notation, representations, and quantum uncertainty"
---

> [!TLDR]
> Use bra-ket notation and inner products to calculate expectations, variances, and uncertainty bounds in discrete and continuous bases.

The sections build the tools in order: complex numbers, kets and bras, inner products, matrices, eigenvalue problems, expansion in eigenbases, expectation values, and the proof of the uncertainty principle.

## Worked lecture material

##### Complex numbers

A complex number has form $z=x+iy$, with $i^2=-1$. Its conjugate is $z^*=x-iy$ and $(z^*)^*=z$.

![[Kyle Kabasares - Quantum Mechanics - Conjugation in the Complex Plane.png|**Fig. 40** Complex conjugation reflects $z=x+iy$ across the real axis.]]

The modulus is the length of the vector. Its square is

$$
\lvert z^*\rvert^2=\lvert z\rvert^2=zz^*=(x+iy)(x-iy)=x^2+y^2.
$$

A real number such as $z=2$ equals its own conjugate.

##### Kets and bras

A ket is a column vector with possibly complex entries. Its corresponding bra is the conjugate transpose: a row vector of the conjugated entries. The entrywise conjugate of a ket, $\lvert a^*\rangle$, is still a column.

$$
\lvert a\rangle=\begin{pmatrix}a_1\\a_2\\\vdots\\a_n\end{pmatrix},
\qquad
\lvert a^*\rangle=\begin{pmatrix}a_1^*\\a_2^*\\\vdots\\a_n^*\end{pmatrix},
\qquad
\langle a\rvert=\begin{pmatrix}a_1^*&a_2^*&\cdots&a_n^*\end{pmatrix}.
$$

To add two kets of the same dimension, add the corresponding entries. For example,

$$
\lvert a\rangle+\lvert b\rangle
=\begin{pmatrix}a_1\\a_2\\a_3\end{pmatrix}
+\begin{pmatrix}b_1\\b_2\\b_3\end{pmatrix}
=\begin{pmatrix}a_1+b_1\\a_2+b_2\\a_3+b_3\end{pmatrix}
=\lvert c\rangle.
$$

Multiplying a ket by a scalar $\alpha$, which may be complex, multiplies each component.

$$
\lvert c\rangle=\alpha\lvert a\rangle
=\alpha\begin{pmatrix}a_1\\a_2\\a_3\end{pmatrix}
=\begin{pmatrix}\alpha a_1\\\alpha a_2\\\alpha a_3\end{pmatrix}.
$$

##### Inner products

The product of a bra and a ket is a scalar called the inner product. A row times a column multiplies matching entries and adds them, for example $(a\ b\ c)(1,2,3)^{\mathsf T}=a+2b+3c$.

$$
\begin{aligned}
\langle a\mid b\rangle
&=\begin{pmatrix}a_1^*&a_2^*&a_3^*\end{pmatrix}
\begin{pmatrix}b_1\\b_2\\b_3\end{pmatrix}
=a_1^*b_1+a_2^*b_2+a_3^*b_3,\\
\langle b\mid a\rangle&=b_1^*a_1+b_2^*a_2+b_3^*a_3,\\
\langle b\mid a\rangle^*&=b_1a_1^*+b_2a_2^*+b_3a_3^*
=\langle a\mid b\rangle.
\end{aligned}
$$

Reversing the order of an inner product conjugates it. Thus $\langle a\mid a\rangle=\sum_i\lvert a_i\rvert^2$ is real and not negative.

##### Matrices

In $M$, $m_{ij}$ labels the entry in row $i$ and column $j$. Each entry can be complex. Entrywise conjugation sends $m_{ij}$ to $m_{ij}^*$.

$$
M=\begin{pmatrix}m_{11}&m_{12}&m_{13}\\m_{21}&m_{22}&m_{23}\\m_{31}&m_{32}&m_{33}\end{pmatrix},
\qquad
M^*=\begin{pmatrix}m_{11}^*&m_{12}^*&m_{13}^*\\m_{21}^*&m_{22}^*&m_{23}^*\\m_{31}^*&m_{32}^*&m_{33}^*\end{pmatrix}.
$$

Applying a $2\times2$ matrix to a $2\times1$ ket gives another ket.

$$
M\lvert a\rangle
=\begin{pmatrix}m_{11}&m_{12}\\m_{21}&m_{22}\end{pmatrix}
\begin{pmatrix}a_1\\a_2\end{pmatrix}
=\begin{pmatrix}m_{11}a_1+m_{12}a_2\\m_{21}a_1+m_{22}a_2\end{pmatrix}
=\lvert c\rangle.
$$

##### Transpose and Hermitian conjugate

The transpose switches rows and columns, sending $m_{ij}$ to $m_{ji}$ and preserving the diagonal entries.

$$
M^{\mathsf T}=
\begin{pmatrix}
m_{11}&m_{21}&m_{31}\\
m_{12}&m_{22}&m_{32}\\
m_{13}&m_{23}&m_{33}
\end{pmatrix}.
$$

$M^\dagger$, read “$M$ dagger,” is the complex conjugate of the transpose, also called the Hermitian conjugate or adjoint matrix. It sends $m_{ij}$ to $m_{ji}^*$, so $(M^\dagger)_{ij}=M_{ji}^*$.

$$
M^\dagger=
\begin{pmatrix}
m_{11}^*&m_{21}^*&m_{31}^*\\
m_{12}^*&m_{22}^*&m_{32}^*\\
m_{13}^*&m_{23}^*&m_{33}^*
\end{pmatrix}.
$$

A bra is the Hermitian conjugate of its ket, $\langle a\rvert=(\lvert a\rangle)^\dagger$. A square matrix is Hermitian, or self-adjoint, when $M=M^\dagger$. It is skew-Hermitian, or anti-Hermitian, when $M=-M^\dagger$. For example,

$$
M=\begin{pmatrix}1&1+i\\1-i&3\end{pmatrix}
=M^\dagger.
$$

The diagonal entries of a Hermitian matrix are real, and the off-diagonal entries are conjugate pairs. For products, the order reverses:

$$
(ST)^{\mathsf T}=T^{\mathsf T}S^{\mathsf T},
\qquad
(ST)^\dagger=T^\dagger S^\dagger.
$$

##### Identity, unitary matrices, determinant, and trace

$$
I=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix},
\qquad
UU^\dagger=I\quad\text{for a unitary matrix }U.
$$

For $M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$,

$$
\det M=\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc,
\qquad
\operatorname{Tr}M=a+d.
$$

The trace is the sum of the diagonal entries. For the $2\times2$ identity, $\det I=(1)(1)-(0)(0)=1$.

The inverse of a square matrix $T$ with $\det T\ne0$ is

$$
T^{-1}=\frac{C^{\mathsf T}}{\det T},
$$

where $C$ is the matrix of cofactors, $C_{ij}=(-1)^{i+j}\times$ (the determinant left after deleting row $i$ and column $j$). The transpose $C^{\mathsf T}$ is the adjugate, historically also called the classical adjoint. It is not the Hermitian adjoint $T^\dagger$.

The commutator of two matrices is $[S,T]=ST-TS$. It is zero only when the order of multiplication does not matter.

##### Matrix exercise

$$
A=\begin{pmatrix}-1&1&i\\2&0&3\\2i&-2i&2\end{pmatrix},
\qquad
B=\begin{pmatrix}2&0&-i\\0&1&0\\i&3&2\end{pmatrix}.
$$

Determine $[A,B]$, $A^{\mathsf T}$, and $B^{-1}$, and check $BB^{-1}=I$.

**Commutator.** Multiply rows by columns in each order. For example, $(AB)_{11}=(-1)(2)+(1)(0)+(i)(i)=-3$.

$$
AB=\begin{pmatrix}
-3&1+3i&3i\\
4+3i&9&6-2i\\
6i&6-2i&6
\end{pmatrix},
\qquad
BA=\begin{pmatrix}
0&0&0\\
2&0&3\\
6+3i&-3i&12
\end{pmatrix}.
$$

$$
[A,B]=AB-BA
=\begin{pmatrix}
-3&1+3i&3i\\
2+3i&9&3-2i\\
-6+3i&6+i&-6
\end{pmatrix}.
$$

The commutator is not zero, so $A$ and $B$ do not commute.

**Transpose.** Switch rows and columns:

$$
A^{\mathsf T}=\begin{pmatrix}-1&2&2i\\1&0&-2i\\i&3&2\end{pmatrix}.
$$

**Inverse.** Expand $\det B$ along the first row:

$$
\det B=2\begin{vmatrix}1&0\\3&2\end{vmatrix}-0+(-i)\begin{vmatrix}0&1\\i&3\end{vmatrix}
=2(2)+(-i)(-i)=4-1=3.
$$

The nine cofactors $C_{ij}=(-1)^{i+j}M_{ij}$ give

$$
C=\begin{pmatrix}
2&0&-i\\
-3i&3&-6\\
i&0&2
\end{pmatrix}.
$$

For example, $C_{11}=+\begin{vmatrix}1&0\\3&2\end{vmatrix}=2$, $C_{21}=-\begin{vmatrix}0&-i\\3&2\end{vmatrix}=-3i$, and $C_{31}=+\begin{vmatrix}0&-i\\1&0\end{vmatrix}=i$. Transpose $C$ and divide by $\det B=3$:

$$
B^{-1}=\frac{C^{\mathsf T}}{3}
=\frac13\begin{pmatrix}
2&-3i&i\\
0&3&0\\
-i&-6&2
\end{pmatrix}.
$$

**Check.** The first row of $B$ times the first column of $B^{-1}$ gives $\tfrac13[(2)(2)+(0)(0)+(-i)(-i)]=\tfrac13(4-1)=1$. The first row of $B$ times the second column gives $\tfrac13[(2)(-3i)+(0)(3)+(-i)(-6)]=0$. The remaining products follow in the same way, and $BB^{-1}=I$.

##### Eigenvalue problems

An eigenvector of a matrix is a nonzero ket that the matrix maps to a scalar multiple of itself. The scalar is the eigenvalue. For a Hermitian matrix $H=H^\dagger$,

$$
H\lvert a\rangle=\lambda_a\lvert a\rangle,
\qquad
H\lvert b\rangle=\lambda_b\lvert b\rangle.
$$

The eigenvalues of a Hermitian matrix are real, and its eigenvectors for distinct eigenvalues are orthogonal. This is why quantum observables are represented by Hermitian operators: their measured values are real, and their eigenvectors form an orthonormal basis.

In a basis, the eigenvalue equation $\hat H\psi=\energy{E}\psi$ has a matrix $\hat H$, a column vector $\psi$, and a scalar $\energy{E}$. To find the eigenvalues, write $(\hat H-\energy{E}I)\psi=0$. A nonzero solution exists only if $\det(\hat H-\energy{E}I)=0$.

**Example.** Find the eigenvalues of

$$
M=\begin{pmatrix}2&0&-2\\-2i&i&2i\\1&0&-1\end{pmatrix}
$$

by setting $\det(M-\lambda I)=0$. Expand along the first row.

$$
\begin{aligned}
\det(M-\lambda I)
&=(2-\lambda)\begin{vmatrix}i-\lambda&2i\\0&-1-\lambda\end{vmatrix}
-2\begin{vmatrix}-2i&i-\lambda\\1&0\end{vmatrix}\\
&=(2-\lambda)(i-\lambda)(-1-\lambda)+2(i-\lambda)\\
&=(i-\lambda)\big[(2-\lambda)(-1-\lambda)+2\big]\\
&=(i-\lambda)(\lambda^2-\lambda)
=(i-\lambda)\lambda(\lambda-1).
\end{aligned}
$$

The eigenvalues are $\lambda=i,0,1$. The eigenvalue $i$ is not real, which is possible because $M$ is not Hermitian.

##### Expansion in a discrete eigenbasis

![[Kyle Kabasares - Quantum Mechanics - Discrete and Continuous Spectra.png|**Fig. 41** The infinite well and harmonic oscillator have discrete levels. The barrier has a continuum, and the well below the outer potential adds discrete bound levels.]]

An ordinary vector can be expressed as a linear combination, such as $\mathbf C=a\mathbf A+b\mathbf B$. The Cartesian unit vectors satisfy $\hat{\mathbf x}\cdot\hat{\mathbf x}=1$ and $\hat{\mathbf y}\cdot\hat{\mathbf x}=0$. For $\mathbf v=v_x\hat{\mathbf x}+v_y\hat{\mathbf y}+v_z\hat{\mathbf z}$, the dot product $\hat{\mathbf x}\cdot\mathbf v=v_x$ selects its $x$ component. For real vectors,

$$
\mathbf A\cdot\mathbf B=\sum_{i=x,y,z}A_iB_i.
$$

Wavefunctions work in the same way. A measurement of an observable $Q$ gives an eigenvalue of its Hermitian operator $\hat Q$. Let $f_n$ be its orthonormal eigenfunctions, $\hat Q f_n=\lambda_n f_n$, with

$$
\langle f_m\mid f_n\rangle=\int f_m^*f_n\,dx=\delta_{mn}
=\begin{cases}1,&m=n,\\0,&m\ne n.\end{cases}
$$

$\delta_{mn}$ is the Kronecker delta. A state $\Psi$ can be a superposition of these functions:

$$
\Psi=\sum_n c_nf_n,
\qquad
\Psi=c_1f_1+c_2f_2+c_3f_3
\quad\text{for the three-term example}.
$$

The coefficient $c_n$ gives the amplitude of the eigenfunction $f_n$. Like the dot product with $\hat{\mathbf x}$, the inner product with $f_1$ selects one coefficient:

$$
c_1=\langle f_1\mid\Psi\rangle=\int f_1^*\Psi\,dx.
$$

This integral projects the full wavefunction onto the basis function $f_1$. The probability of the corresponding nondegenerate outcome $\lambda_1$ is the squared modulus $\lvert c_1\rvert^2=\lvert\langle f_1\mid\Psi\rangle\rvert^2$, not the coefficient itself.

For $\Psi=\sum_n c_nf_n$ and $\Phi=\sum_m d_mf_m$ in the same orthonormal basis,

$$
\langle\Psi\mid\Phi\rangle=\int\Psi^*\Phi\,dx
=\sum_{m,n}c_n^*d_m\int f_n^*f_m\,dx
=\sum_{m,n}c_n^*d_m\delta_{nm}
=\sum_n c_n^*d_n.
$$

Only equal indices contribute. In coordinates, the bra is the row $\langle\Psi\rvert=(c_1^*,c_2^*,\ldots,c_n^*)$ and the ket is the column of the $c_n$. The ket $\lvert\Psi\rangle$ is independent of the basis. Its coordinates require a choice of basis.

##### Continuous spectrum

For a continuous spectrum, the eigenvalues are labeled $\lambda(z)$ and the generalized eigenfunctions are $f_z$, where $z$ may be a label other than position. The expansion coefficient is $c(z)=\langle f_z\mid\Psi\rangle$. It is a probability amplitude density: the probability in an interval $dz$ is $\lvert c(z)\rvert^2\,dz$. In a discrete spectrum, the corresponding probability is $\lvert c_n\rvert^2$.

##### Momentum space

The momentum eigenfunctions are a continuous basis. Write the momentum-space coefficients as $\Phi(\mechanical{p},t)$. The de Broglie relation is $\mechanical{p}=h/\signal{\lambda}=\hbar\signal{k}$, since $\signal{k}=2\pi/\signal{\lambda}$.

$$
\begin{aligned}
\Phi(\mechanical{p},t)
&=\langle f_p\mid\Psi\rangle
=\frac{1}{\sqrt{2\pi\hbar}}
\int_{-\infty}^{+\infty}e^{-i\mechanical{p}\mechanical{x}/\hbar}\Psi(\mechanical{x},t)\,d\mechanical{x},\\
\Psi(\mechanical{x},t)
&=\frac{1}{\sqrt{2\pi\hbar}}
\int_{-\infty}^{+\infty}e^{i\mechanical{p}\mechanical{x}/\hbar}\Phi(\mechanical{p},t)\,d\mechanical{p}.
\end{aligned}
$$

The probability of measuring a momentum in the interval of width $d\mechanical{p}$ is $\lvert\Phi(\mechanical{p},t)\rvert^2\,d\mechanical{p}$.

##### Expectation values in Dirac notation

A normalized state satisfies

$$
\langle\Psi\mid\Psi\rangle=\int_{-\infty}^{+\infty}\Psi^*\Psi\,dx=1.
$$

The expectation value of $Q$ is

$$
\langle Q\rangle
=\int_{-\infty}^{+\infty}\Psi^*\hat Q\Psi\,dx
=\langle\Psi\mid\hat Q\mid\Psi\rangle.
$$

In position space, the bra $\langle\Psi\rvert$ supplies the conjugate $\Psi^*$, the ket $\lvert\Psi\rangle$ represents $\Psi$, and $\hat Q\lvert\Psi\rangle$ represents the result of applying $\hat Q$ to $\Psi$. Both can be complex, but the result is real for Hermitian $\hat Q$.

Expanding the state in the eigenfunctions of $\hat Q$ and using orthonormality gives

$$
\begin{aligned}
\langle Q\rangle
&=\left\langle\sum_{n'}c_{n'}f_{n'}\;\middle|\;\hat Q\sum_nc_nf_n\right\rangle\\
&=\sum_{n',n}c_{n'}^*c_n\lambda_n\langle f_{n'}\mid f_n\rangle\\
&=\sum_n\lvert c_n\rvert^2\lambda_n.
\end{aligned}
$$

Each outcome $\lambda_n$ is weighted by its probability $\lvert c_n\rvert^2$, with $c_n=\langle f_n\mid\Psi\rangle$.

Two rules help with calculations. An operator can be moved across an inner product by taking its adjoint, and expectation values are linear:

$$
\langle\hat A^\dagger u\mid u\rangle=\langle u\mid\hat A u\rangle,
\qquad
\langle u\mid\hat A\pm\hat B\mid u\rangle
=\langle u\mid\hat A\mid u\rangle\pm\langle u\mid\hat B\mid u\rangle.
$$

##### Standard deviation

$$
\sigma_Q=\sqrt{\sigma_Q^2}=\sqrt{\langle Q^2\rangle-\langle Q\rangle^2}.
$$

In the classical example, $\langle\mechanical{x}\rangle$ is the mean and $\mechanical{x}-\langle\mechanical{x}\rangle$ is the deviation. The mean deviation is zero. The mean squared deviation is generally positive.

![[Kyle Kabasares - Quantum Mechanics - Standard Deviation on a Bell Curve.png|**Fig. 42** The mean and a distance of one standard deviation marked on a bell curve.]]

##### Uncertainty principle

The standard deviations of position and momentum in the same state obey the Heisenberg uncertainty principle

$$
\mechanical{\sigma_{p_x}}\mechanical{\sigma_x}\ge\frac{\hbar}{2}.
$$

It follows from the canonical commutator $[\mechanical{\hat x},\mechanical{\hat p}_x]=i\hbar$, where

$$
[\mechanical{\hat x},\mechanical{\hat p}_x]f=\mechanical{x}(\mechanical{\hat p}_x f)-\mechanical{\hat p}_x(\mechanical{x}f).
$$

Reversing the order reverses the sign: $[\mechanical{\hat p}_x,\mechanical{\hat x}]=-i\hbar$. The general form for any two observables is

$$
\sigma_A\sigma_B\ge\frac12\left\lvert\left\langle[\hat A,\hat B]\right\rangle\right\rvert.
$$

The modulus makes the bound independent of the order of $A$ and $B$. The proof follows.

**Step 1: write the variances as norms.** For observables $A$ and $B$ in a normalized state $\psi$, define the centered vectors $\lvert f\rangle=(\hat A-\langle A\rangle)\lvert\psi\rangle$ and $\lvert g\rangle=(\hat B-\langle B\rangle)\lvert\psi\rangle$. Because the operators are Hermitian,

$$
\sigma_A^2=\langle f\mid f\rangle,
\qquad
\sigma_B^2=\langle g\mid g\rangle.
$$

**Step 2: the Schwarz inequality.** For functions,

$$
\left\lvert\int_a^b f(x)^*g(x)\,dx\right\rvert
\le
\sqrt{\int_a^b\lvert f(x)\rvert^2\,dx\ \int_a^b\lvert g(x)\rvert^2\,dx}.
$$

This generalizes the result for real vectors, where $0\le\cos^2\theta\le1$ implies

$$
\lvert\mathbf C\cdot\mathbf D\rvert^2
=\lvert\mathbf C\rvert^2\lvert\mathbf D\rvert^2\cos^2\theta
\le\lvert\mathbf C\rvert^2\lvert\mathbf D\rvert^2.
$$

Thus $\sigma_A^2\sigma_B^2\ge\lvert\langle f\mid g\rangle\rvert^2$.

**Step 3: keep only the imaginary part.** The inner product $z=\langle f\mid g\rangle$ can be complex. If $z=x+iy$, then

$$
\lvert z\rvert^2=(x+iy)(x-iy)=x^2+y^2
\ge y^2
=\left(\frac{z-z^*}{2i}\right)^2.
$$

Since $\langle g\mid f\rangle=\langle f\mid g\rangle^*$,

$$
\lvert\langle f\mid g\rangle\rvert^2
\ge\left(\frac{\langle f\mid g\rangle-\langle g\mid f\rangle}{2i}\right)^2.
$$

**Step 4: evaluate the inner products.** Here $\langle A\rangle=\langle\psi\mid\hat A\mid\psi\rangle$ and $\langle B\rangle=\langle\psi\mid\hat B\mid\psi\rangle$ are real numbers, and the product operator has expectation $\langle\hat A\hat B\rangle=\langle\psi\mid\hat A\hat B\mid\psi\rangle$. Expanding the centered vectors gives

$$
\langle f\mid g\rangle=\langle\hat A\hat B\rangle-\langle A\rangle\langle B\rangle,
\qquad
\langle g\mid f\rangle=\langle\hat B\hat A\rangle-\langle B\rangle\langle A\rangle.
$$

The products of scalar expectations cancel in the difference.

**Step 5: combine.**

$$
\begin{aligned}
\sigma_A^2\sigma_B^2
&\ge\lvert\langle f\mid g\rangle\rvert^2\\
&\ge\left[\frac{\langle f\mid g\rangle-\langle g\mid f\rangle}{2i}\right]^2\\
&=\left[\frac{\langle\hat A\hat B\rangle-\langle\hat B\hat A\rangle}{2i}\right]^2
=\left[\frac{\langle[\hat A,\hat B]\rangle}{2i}\right]^2.
\end{aligned}
$$

Taking the square root of the variance inequality gives

$$
\sigma_A\sigma_B\ge\frac12\left\lvert\left\langle[\hat A,\hat B]\right\rangle\right\rvert,
\qquad
\mechanical{\sigma_x}\mechanical{\sigma_{p_x}}\ge\frac12\lvert i\hbar\rvert=\frac{\hbar}{2}.
$$

As a check on Step 4, expand $\lvert\psi\rangle=\sum_n c_n\lvert\psi_n\rangle$ in orthonormal eigenstates of $\hat B$ with eigenvalues $b_n$. Then

$$
\langle B\rangle
=\left\langle\psi\;\middle|\;\sum_n b_nc_n\psi_n\right\rangle
=\sum_n b_n\lvert c_n\rvert^2,
\qquad
\langle\hat A\hat B\rangle
=\left\langle\psi\;\middle|\;\sum_n b_nc_n\hat A\psi_n\right\rangle.
$$

A further replacement $\hat A\psi_n=a_n\psi_n$ is allowed only if the basis is also an eigenbasis of $\hat A$. In that case $\hat A$ and $\hat B$ commute, and the lower bound is zero.

## Source

Kyle Kabasares, *Quantum Mechanics (Physics 137, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\energy{E}$ | $\unit{J}$ | Energy eigenvalue | Energy associated with a stationary state. |
| $\Psi$ | $\unit{m^{-1/2}}$ | Position-space wavefunction | Probability amplitude $\Psi(\mechanical{x},t)$ for one particle in one dimension. Its squared magnitude is a probability density. |
| $\Phi(\mechanical{p},t)$ | $\unit{(kg\,m\,s^{-1})^{-1/2}}$ | Momentum-space wavefunction | Probability amplitude in the momentum representation. $\lvert\Phi\rvert^2\,d\mechanical{p}$ is a probability. |
| $\mechanical{p}$ | $\unit{kg\,m/s}$ | Momentum | Momentum of the particle and eigenvalue of $\mechanical{\hat p}_x$. |
| $\mechanical{x}$ | $\unit{m}$ | Position | Position of the particle in one dimension and eigenvalue of $\mechanical{\hat x}$. |
| $h$ | $\unit{J\,s}$ | Planck constant | Constant in the de Broglie relation. |
| $\sigma_Q$ | — | Standard deviation | Spread of the measured values of the observable $Q$. Its unit is the unit of $Q$. |
| $\mechanical{\sigma_x}$, $\mechanical{\sigma_{p_x}}$ | $\unit{m}$, $\unit{kg\,m/s}$ | Position and momentum standard deviations | Spreads of position and momentum in the uncertainty relation. |
| $c_n$ | $1$ | Expansion coefficient | Amplitude of the eigenfunction $f_n$ in the state. $\lvert c_n\rvert^2$ is the probability of the outcome $\lambda_n$. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | Distance through which a sinusoidal wave repeats. |
| $\signal{k}$ | $\unit{m^{-1}}$ | Wave number | Spatial phase change per unit distance. |

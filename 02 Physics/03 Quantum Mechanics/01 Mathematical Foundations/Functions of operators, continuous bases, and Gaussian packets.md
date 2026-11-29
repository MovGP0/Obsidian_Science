---
title: "Functions of operators, continuous bases, and Gaussian packets"
---

> [!TLDR]
> Solve matrix eigenvalue problems, define functions of operators by power series, and extend bases to continuous position and wave-number kets. A Gaussian wave packet shows that its position and momentum widths are reciprocal, with $\Delta X\,\Delta P=\hbar/2$.

The note follows Shankar's mathematical introduction in this order:

1. the eigenvalue problem of a finite matrix (§1.8);
2. functions of operators and their derivatives (§1.9);
3. bases with a continuous label, such as position and wave number (§1.10);
4. a Gaussian wave packet in the position and momentum bases (Shankar example 4.2.4).

## The eigenvalue problem (Shankar §1.8)

An operator $\Omega$ sends $\lvert V\rangle$ to $\lvert V'\rangle$. When $\Omega\lvert V\rangle=\omega\lvert V\rangle$ for a nonzero $\lvert V\rangle$, the ket is an eigenket and $\omega$ is its eigenvalue.

**Example 1.8.1.** Every nonzero ket is an eigenket of the identity, with eigenvalue $1$.

**Example 1.8.2.** For a normalized ket $\lvert V\rangle$, let $P_V=\lvert V\rangle\langle V\rvert$. Every nonzero ket parallel to $\lvert V\rangle$ has eigenvalue $1$. Any nonzero perpendicular ket has eigenvalue $0$.

$$
P_V\lvert V_\perp\rangle
=\lvert V\rangle\langle V\mid V_\perp\rangle
=0\lvert V_\perp\rangle.
$$

A ket $\alpha\lvert V\rangle+\beta\lvert V_\perp\rangle$ with both components nonzero has no single eigenvalue under $P_V$.

**Example 1.8.3.** A rotation through $\pi/2$ about the $x$ axis leaves the basis vector $\lvert 1\rangle$ fixed, so $R(\pi/2,\hat{\mathbf i})\lvert 1\rangle=\lvert 1\rangle$. The rotation has two additional eigendirections in $V^3(\mathbb C)$ with complex eigenvalues.

### Characteristic equation

Rewrite the eigenvalue equation as $(\Omega-\omega I)\lvert V\rangle=\lvert 0\rangle$. Suppose $(\Omega-\omega I)^{-1}$ exists and apply it to both sides.

If the inverse existed, then $\lvert V\rangle=(\Omega-\omega I)^{-1}\lvert 0\rangle=\lvert 0\rangle$, contradicting the nonzero eigenket requirement. Recall that $M^{-1}=\operatorname{adj}(M)/\det M$ when the determinant is nonzero. Here $\operatorname{adj}(M)$ denotes the transpose of the cofactor matrix. Thus nonzero eigenvectors require $\det(\Omega-\omega I)=0$.

Project onto $\langle i\rvert$ and insert the identity $I=\sum_{j=1}^n\lvert j\rangle\langle j\rvert=\sum_{j=1}^n P_j$ before $\lvert V\rangle$.

$$
\sum_{j=1}^n\langle i\mid\Omega-\omega I\mid j\rangle\langle j\mid V\rangle
=\sum_{j=1}^n(\Omega_{ij}-\omega\delta_{ij})V_j=0.
$$

The determinant gives the characteristic polynomial $P^n(\omega)=\sum_{m=0}^n c_m\omega^m$. Its roots solve the characteristic equation $P^n(\omega)=0$.

### Diagonalization of Hermitian matrices

Consider a Hermitian operator $\Omega$ on $V^n(\mathbb C)$ with orthonormal basis $\lvert 1\rangle,\ldots,\lvert n\rangle$. In an orthonormal basis of its eigenkets $\lvert\omega_1\rangle,\ldots,\lvert\omega_n\rangle$, the matrix is diagonal. The operator $U$ that maps $\lvert i\rangle$ to $\lvert\omega_i\rangle$ is unitary because it maps one orthonormal basis to another. Its columns contain the eigenvector components in the original basis. Every Hermitian matrix in $V^n(\mathbb C)$ can be diagonalized by such a unitary change of basis.

In a passive change of basis, the unitary matrix $U$ built from the orthonormal eigenvectors of a Hermitian $\Omega$ makes $U^\dagger\Omega U$ diagonal.

### Example — Eigenvectors of a non-Hermitian matrix

Find the eigenvalues and normalized eigenvectors of

$$
\Omega=\begin{bmatrix}1&3&1\\0&2&0\\0&1&4\end{bmatrix},
\qquad
\Omega^\dagger=\begin{bmatrix}1&0&0\\3&2&1\\1&0&4\end{bmatrix}.
$$

The two matrices differ, so $\Omega$ is non-Hermitian. Subtracting $\omega I$ and expanding the determinant gives

$$
\Omega-\omega I=\begin{bmatrix}1-\omega&3&1\\0&2-\omega&0\\0&1&4-\omega\end{bmatrix},
\qquad
\det(\Omega-\omega I)=(1-\omega)(2-\omega)(4-\omega).
$$

The roots are $\omega_1=1$, $\omega_2=2$, and $\omega_3=4$. For $\omega_1=1$, the eigenvector equation is

$$
\begin{bmatrix}0&3&1\\0&1&0\\0&1&3\end{bmatrix}
\begin{bmatrix}v_1\\v_2\\v_3\end{bmatrix}
=\begin{bmatrix}0\\0\\0\end{bmatrix}.
$$

The equations $3v_2+v_3=0$, $v_2=0$, and $v_2+3v_3=0$ leave $v_1$ free. A normalized choice is $(1,0,0)^{\mathsf T}$.

For $\omega_2=2$, the rows of $\Omega-2I$ give $-v_1+3v_2+v_3=0$ and $v_2+2v_3=0$. Set $v_3=1$. Then $v_2=-2$ and $v_1=3v_2+v_3=-5$. The vector $(-5,-2,1)^{\mathsf T}$ becomes $(-5,-2,1)^{\mathsf T}/\sqrt{30}$ upon normalization.

For $\omega_3=4$, the rows of $\Omega-4I$ give $-2v_2=0$ and $-3v_1+3v_2+v_3=0$. Thus $v_2=0$ and $v_3=3v_1$.

With $v_1=1$, the vector $(1,0,3)^{\mathsf T}$ gives the normalized eigenvector

$$
\mathbf V_3=\frac{1}{\sqrt{10}}\begin{bmatrix}1\\0\\3\end{bmatrix}.
$$

These three eigenvectors are linearly independent, but they are **not orthogonal**. For example,

$$
\langle V_1\mid V_3\rangle=\frac{1}{\sqrt{10}},\qquad
\langle V_1\mid V_2\rangle=-\frac{5}{\sqrt{30}},\qquad
\langle V_2\mid V_3\rangle=-\frac{2}{\sqrt{300}}.
$$

This is the difference from the Hermitian case above. A Hermitian matrix has orthogonal eigenvectors for distinct eigenvalues, so a unitary matrix diagonalizes it. The matrix $\Omega$ is diagonalizable because its eigenvalues are distinct, but the matrix of its eigenvectors is not unitary.

### Example — Expansion in Pauli matrices (Sakurai 1.2)

**(a)** Write $M=a_0I+\boldsymbol\sigma\cdot\mathbf a$, where $\mathbf a=(a_1,a_2,a_3)$ and $\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)$ consists of the Pauli matrices.

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Expanding the sum gives

$$
M=\begin{pmatrix}a_0+a_3&a_1-ia_2\\a_1+ia_2&a_0-a_3\end{pmatrix},
\qquad
\operatorname{Tr}M=2a_0.
$$

Each Pauli matrix has zero trace, and $\operatorname{Tr}(\sigma_j\sigma_k)=2\delta_{jk}$. Thus $\operatorname{Tr}(\sigma_k M)$ gives $2a_1$, $2a_2$, and $2a_3$, respectively. Thus $a_k=\operatorname{Tr}(\sigma_k M)/2$ for $k=1,2,3$, with $\sigma_1=\sigma_x$, $\sigma_2=\sigma_y$, and $\sigma_3=\sigma_z$.

**(b)** Solve for the coefficients from the four entries of $M$.

$$
a_0=\frac{M_{11}+M_{22}}{2},\qquad
a_1=\frac{M_{12}+M_{21}}{2},\qquad
a_2=\frac{M_{21}-M_{12}}{2i},\qquad
a_3=\frac{M_{11}-M_{22}}{2}.
$$

## Functions of operators (Shankar §1.9)

Scalars are called $c$-numbers and operators $q$-numbers. Given $f(x)=\sum_{n=0}^\infty a_nx^n$ for a scalar $x$, the corresponding operator series defines $f(\Omega)=\sum_{n=0}^\infty a_n\Omega^n$ wherever it converges. For example,

$$
e^\Omega=\sum_{n=0}^\infty\frac{\Omega^n}{n!}.
$$

For a Hermitian matrix $\Omega$, work in its eigenbasis. If $\Omega=\operatorname{diag}(w_1,w_2,\ldots,w_N)$, then $\Omega^m=\operatorname{diag}(w_1^m,w_2^m,\ldots,w_N^m)$. The exponential is diagonal with entries $\sum_{m=0}^\infty w_i^m/m!=e^{w_i}$.

### Exercise 1.9.1

For $f(\Omega)=\sum_{n=0}^\infty\Omega^n$, ask when the series represents $(I-\Omega)^{-1}$. In the eigenbasis, write the partial sum as the identity plus diagonal terms with entries $w_i,w_i^2,\ldots,w_i^n$. Each diagonal entry is a scalar geometric series.

For the matrix geometric series, each diagonal series $\sum_{n=0}^{\infty}w_i^n$ must converge. This holds exactly when $\lvert w_i\rvert<1$ for every $i$.

### Exercise 1.9.2

If $H=H^\dagger$, show that $U=e^{iH}$ is unitary. Taking the adjoint term by term in the exponential gives

$$
U^\dagger=(e^{iH})^\dagger=e^{-iH^\dagger}=e^{-iH}.
$$

The exponents commute, so $UU^\dagger=e^{iH}e^{-iH}=e^0=I$.

### Exercise 1.9.3

Show that $\det U=e^{i\operatorname{Tr}H}$. In the eigenbasis of $H$, write $H=\operatorname{diag}(h_1,\ldots,h_N)$, so $U=\operatorname{diag}(e^{ih_1},\ldots,e^{ih_N})$. The determinant of a diagonal matrix is the product of its diagonal entries.

$$
\det U=\prod_{k=1}^Ne^{ih_k}
=e^{i\sum_{k=1}^N h_k}
=e^{i\operatorname{Tr}H}.
$$

The product of the diagonal entries is $\det(e^{iH})$, not $\operatorname{Tr}(e^{iH})$.

### Derivatives of operators with respect to parameters

For an operator $\Theta(\lambda)$, define

$$
\frac{d\Theta}{d\lambda}
=\lim_{\Delta\lambda\to0}\frac{\Theta(\lambda+\Delta\lambda)-\Theta(\lambda)}{\Delta\lambda}.
$$

In a fixed matrix basis, differentiate the entries. For $\Theta(\lambda)=e^{\lambda\Omega}$ with Hermitian $\Omega$, use the eigenbasis to get $\Theta'=\Omega e^{\lambda\Omega}=e^{\lambda\Omega}\Omega$. The series gives the same result for a non-Hermitian matrix.

$$
\frac{d}{d\lambda}\sum_{n=0}^{\infty}\frac{\lambda^n\Omega^n}{n!}
=\Omega\sum_{n=1}^{\infty}\frac{\lambda^{n-1}\Omega^{n-1}}{(n-1)!}
=\Omega e^{\lambda\Omega}.
$$

With constant $\Omega$, the first-order operator equation $\Theta'-\Theta\Omega=0$ has solution

$$
\Theta(\lambda)=C\exp\left(\int_0^\lambda\Omega\,d\lambda'\right)
=Ce^{\lambda\Omega},
$$

where $C=\Theta(0)$ is the constant operator of integration. An integrating factor gives the same result. Operator order matters because $q$-numbers need not commute.

Functions of a single operator commute, so $e^{\alpha\Omega}e^{\beta\Omega}=e^{(\alpha+\beta)\Omega}$. For two operators the following identities hold when $[\Omega,\Theta]=0$ and can fail otherwise.

$$
e^{\alpha\Omega}e^{\beta\Theta}=e^{\alpha\Omega+\beta\Theta},
\qquad
e^{\alpha\Omega}e^{\beta\Theta}e^{-\alpha\Omega}=e^{\beta\Theta}.
$$

The product rule preserves operator order.

$$
\frac{d}{d\lambda}\big(e^{\lambda\Omega}e^{\lambda\Theta}\big)
=\Omega e^{\lambda\Omega}e^{\lambda\Theta}
+e^{\lambda\Omega}e^{\lambda\Theta}\Theta.
$$

## Generalization to infinite dimensions (Shankar §1.10)

For real-valued functions on $[0,L]$, $\langle f\mid g\rangle=\int_0^L f(x)g(x)\,dx$ and $\langle f\mid f\rangle=\int_0^L f(x)^2\,dx$. For complex functions on $[a,b]$,

$$
\langle f\mid g\rangle=\int_a^b f(x)^*g(x)\,dx.
$$

Each point $x$ has a generalized basis ket $\lvert x\rangle$. Distinct points are orthogonal in the sense that $\langle x\mid x'\rangle$ vanishes away from $x=x'$. The resolution of the identity is

$$
\int_a^b\lvert x'\rangle\langle x'\rvert\,dx'=I.
$$

Multiply by $\langle x\rvert$ on the left and $\lvert f\rangle$ on the right to obtain

$$
\int_a^b\langle x\mid x'\rangle\langle x'\mid f\rangle\,dx'
=\langle x\mid I\mid f\rangle=\langle x\mid f\rangle.
$$

The coordinates in this basis are $\langle x\mid f\rangle=f(x)$ and $\langle x'\mid f\rangle=f(x')$.

Write $\langle x\mid x'\rangle=\delta(x-x')$. The delta distribution is supported at $x'=x$. For $\epsilon>0$ and $x$ in the interior,

$$
\int_{x-\epsilon}^{x+\epsilon}\delta(x-x')f(x')\,dx'=f(x),
\qquad
\int_{x-\epsilon}^{x+\epsilon}\delta(x-x')\,dx'=1.
$$

To motivate this, replace $f(x')$ in the shrinking region by $f(x)$ and pull it outside the integral. Over $[a,b]$, the same normalization holds for $a<x<b$. The delta is real and even.

$$
\delta(x-x')=\langle x\mid x'\rangle
=\langle x'\mid x\rangle^*
=\delta(x'-x)^*=\delta(x'-x).
$$

For its derivative,

$$
\delta'(x-x')=\frac{d}{dx}\delta(x-x')=-\frac{d}{dx'}\delta(x-x').
$$

The centered difference $[f(x+\epsilon)-f(x-\epsilon)]/(2\epsilon)$ motivates the derivative integral. To verify it, differentiate the sifting integral with respect to $x$, or use integration by parts in $x'$ with the boundary term zero.

$$
\int\delta'(x-x')f(x')\,dx'
=\frac{d}{dx}\int\delta(x-x')f(x')\,dx'
=\frac{df(x)}{dx}.
$$

The derivative $\delta'$ is odd. More generally, differentiating the sifting relation $n$ times with respect to $x$ transfers the derivative to the sampled function.

$$
\int \frac{\partial^n}{\partial x^n}\delta(x-x')\,f(x')\,dx'
=\int\delta(x-x')\frac{d^n f(x')}{dx'^n}\,dx'
=f^{(n)}(x).
$$

### Fourier representation of the delta function

$$
\tilde f(k)=\frac1{\sqrt{2\pi}}\int_{-\infty}^{+\infty}e^{-ikx}f(x)\,dx,
\qquad
f(x')=\frac1{\sqrt{2\pi}}\int_{-\infty}^{+\infty}e^{ikx'}\tilde f(k)\,dk.
$$

Substituting the first equation into the second gives

$$
f(x')=\int_{-\infty}^{+\infty}\left[
\frac1{2\pi}\int_{-\infty}^{+\infty}e^{ik(x'-x)}\,dk\right]f(x)\,dx.
$$

Compare with $f(x')=\int\delta(x'-x)f(x)\,dx$. The bracket is the Fourier representation of the delta distribution.

$$
\delta(x'-x)=\frac1{2\pi}\int_{-\infty}^{+\infty}e^{ik(x'-x)}\,dk.
$$

### Operators in infinite dimensions

An operator $\Omega$ maps $\lvert f\rangle$ to $\lvert\tilde f\rangle$. For differentiation, $D\lvert f\rangle=\lvert df/dx\rangle$. To find the matrix elements of $D$ in the position basis, multiply the equation by $\langle x\rvert$.

Insert the resolution of the identity between $D$ and $\lvert f\rangle$.

$$
\langle x\mid D\mid f\rangle
=\int\langle x\mid D\mid x'\rangle\langle x'\mid f\rangle\,dx'
=f'(x).
$$

Comparing with the differentiated sifting relation gives the kernel $D_{xx'}=\langle x\mid D\mid x'\rangle=\delta'(x-x')$. The continuous matrix multiplies the components $f_{x'}=f(x')$ by integration over the second index and returns the derivative at the first index. Equivalently its action can be written

$$
\int\delta(x-x')\frac{d}{dx'}f(x')\,dx'=f'(x).
$$

The real, odd derivative of the delta satisfies

$$
D_{x'x}^*=\delta'(x'-x)=-\delta'(x-x')=-D_{xx'}.
$$

Multiplication by $-i$ gives the formally Hermitian kernel $K=-iD$, since $K_{x'x}^*=i\delta'(x'-x)=-i\delta'(x-x')=K_{xx'}$. The test with the operator inner product follows, which requires a suitable domain and boundary conditions.

$$
\langle g\mid K\mid f\rangle
=\langle g\mid Kf\rangle
=\langle Kf\mid g\rangle^*
=\langle f\mid K^\dagger\mid g\rangle^*
=\langle f\mid K\mid g\rangle^*
$$

when $K^\dagger=K$.

Writing both inner products in the position basis and evaluating the kernels reduces the Hermiticity test to an integration by parts.

$$
\langle g\mid Kf\rangle
=-i\int_a^b g^*(x)f'(x)\,dx
=-i[g^*f]_a^b+i\int_a^b(g^*)'(x)f(x)\,dx.
$$

The remaining integral is $\langle Kg\mid f\rangle$. The symmetry condition is that the boundary term vanish for functions in the domain.

On the full real line, consider both decaying functions and generalized plane waves $e^{ikx}$. For plane waves the boundary term involves $e^{i(k-k')x}$. An average over a long interval is used, which tends to zero for $k\ne k'$ even though the exponential continues to oscillate.

$$
\lim_{\Lambda\to\infty}\frac{1}{\Lambda}
\int_{x_0}^{x_0+\Lambda}e^{i(k-k')x}\,dx=0
\quad(k\ne k').
$$

### Eigenvalue problem of $K$

Set $K\lvert k\rangle=k\lvert k\rangle$ and $\psi_k(x)=\langle x\mid k\rangle$. Insert the identity in the position basis.

$$
k\psi_k(x)=\langle x\mid K\mid k\rangle
=\int\langle x\mid K\mid x'\rangle\langle x'\mid k\rangle\,dx'
=-i\int\delta'(x-x')\psi_k(x')\,dx'
=-i\frac{d\psi_k}{dx}.
$$

The position-space eigenfunction of $K=-iD$ is $\psi_k(x)=\langle x\mid k\rangle$. Apply the derivative kernel to the eigenvalue equation.

$$
-i\int_{-\infty}^{\infty}\langle x\mid D\mid x'\rangle\langle x'\mid k\rangle\,dx'
=-i\psi_k'(x)=k\psi_k(x).
$$

The equation $\psi_k'=ik\psi_k$ has characteristic root $ik$ and solution $Ae^{ikx}$. Choose $A=1/\sqrt{2\pi}$ so that the generalized eigenfunctions are delta-normalized.

$$
\langle k\mid k'\rangle
=\int_{-\infty}^{\infty}\psi_k^*(x)\psi_{k'}(x)\,dx
=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{i(k'-k)x}\,dx
=\delta(k-k').
$$

The plane waves with real $k$ form a generalized basis for expanding normalizable wave packets. Write $f(x)=\langle x\mid f\rangle$ and $f(k)=\langle k\mid f\rangle$. Inserting the identity in each basis gives the Fourier transform pair.

$$
f(k)=\int_{-\infty}^{\infty}\langle k\mid x\rangle\langle x\mid f\rangle\,dx
=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{-ikx}f(x)\,dx.
$$

$$
f(x)=\int_{-\infty}^{\infty}\langle x\mid k\rangle\langle k\mid f\rangle\,dk
=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{ikx}f(k)\,dk.
$$

The expanded integrals include the normalization factors implied by the eigenfunctions above.

### Position in the position and wave-number bases

In the $k$ basis, $\langle k\mid K\mid k'\rangle=k'\delta(k-k')$. Likewise, in the position basis,

$$
X\lvert x\rangle=x\lvert x\rangle,\qquad
\langle x'\mid X\mid x\rangle=x\delta(x'-x).
$$

Inserting the position identity gives the action of $X$ on $f(x)=\langle x\mid f\rangle$.

$$
\begin{aligned}
\langle x\mid X\mid f\rangle
&=\int_{-\infty}^{\infty}\langle x\mid X\mid x'\rangle\langle x'\mid f\rangle\,dx'\\
&=x\int_{-\infty}^{\infty}\delta(x'-x)f(x')\,dx'=xf(x).
\end{aligned}
$$

In the $k$ basis, the same operator has the kernel

$$
\begin{aligned}
\langle k\mid X\mid k'\rangle
&=\int_{-\infty}^{\infty}\langle k\mid X\mid x\rangle\langle x\mid k'\rangle\,dx\\
&=\frac{1}{2\pi}\int_{-\infty}^{\infty}x e^{i(k'-k)x}\,dx\\
&=i\frac{\partial}{\partial k}
\left(\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{i(k'-k)x}\,dx\right)
=i\frac{\partial}{\partial k}\delta(k-k').
\end{aligned}
$$

Thus if $g(k)=\langle k\mid g\rangle$, then $\langle k\mid X\mid g\rangle=i\,dg(k)/dk$. The plane-wave overlaps supply the single factor of $1/(2\pi)$ in the expanded integral.

### Commutator of position and wave number

In the position representation, $Xf=xf(x)$ and $Kf=-i\,df/dx$. The two products give

$$
(XKf)(x)=-ix\frac{df}{dx},\qquad
(KXf)(x)=-i\frac{d}{dx}\bigl(xf(x)\bigr).
$$

Subtracting and applying the product rule gives

$$
([X,K]f)(x)=-ixf'(x)+ixf'(x)+if(x)=if(x),
\qquad [X,K]=iI.
$$

## Example — Gaussian wave packet (Shankar example 4.2.4)

Expand the ket in the position basis and assume a Gaussian profile centered at $a$ with width parameter $\Delta>0$.

$$
\lvert\psi\rangle=\int_{-\infty}^{\infty}\lvert x\rangle\langle x\mid\psi\rangle\,dx
=\int_{-\infty}^{\infty}\lvert x\rangle\psi(x)\,dx,
\qquad
\psi(x)=Ae^{-(x-a)^2/(2\Delta^2)}.
$$

![[Kyle Kabasares - Quantum Mechanics - Gaussian wave packet in position and momentum.png|**Fig. 64** The position-space amplitude is centered at $a$, and the momentum-space amplitude is centered at zero.]]

Normalize the state.

$$
1=\langle\psi\mid\psi\rangle
=\int_{-\infty}^{\infty}\langle\psi\mid x\rangle\langle x\mid\psi\rangle\,dx
=\int_{-\infty}^{\infty}\lvert\psi(x)\rvert^2\,dx
=\lvert A\rvert^2\sqrt{\pi\Delta^2}.
$$

Choose $A=(\pi\Delta^2)^{-1/4}$, so $\psi(x)=(\pi\Delta^2)^{-1/4}e^{-(x-a)^2/(2\Delta^2)}$. The position operator multiplies this wavefunction by $x$.

$$
\langle x\mid X\mid\psi\rangle
=\int_{-\infty}^{\infty}\langle x\mid X\mid x'\rangle\langle x'\mid\psi\rangle\,dx'
=\int_{-\infty}^{\infty}x\delta(x-x')\psi(x')\,dx'=x\psi(x).
$$

The expectation value follows by inserting the position identity between the bra and $X$. With $y=x-a$,

$$
\begin{aligned}
\langle X\rangle
&=\langle\psi\mid X\mid\psi\rangle
=\int_{-\infty}^{\infty}\psi^*(x)x\psi(x)\,dx\\
&=\frac{1}{\sqrt{\pi\Delta^2}}\int_{-\infty}^{\infty}(y+a)e^{-y^2/\Delta^2}\,dy=a.
\end{aligned}
$$

The odd part integrates to zero. The expectation integral uses the squared normalization factor, since it contains both $\psi^*$ and $\psi$.

Calculate the position uncertainty about the mean $\langle X\rangle=a$.

$$
\begin{aligned}
\Delta X
&=\left[\langle\psi\mid(X-\langle X\rangle I)^2\mid\psi\rangle\right]^{1/2}\\
&=\left[\langle X^2\rangle-2\langle X\rangle\langle\psi\mid X\mid\psi\rangle+\langle X\rangle^2\right]^{1/2}\\
&=\left[\langle X^2\rangle-a^2\right]^{1/2}.
\end{aligned}
$$

For the normalized Gaussian,

$$
\langle X^2\rangle
=\frac{1}{\sqrt{\pi\Delta^2}}\int_{-\infty}^{\infty}
e^{-(x-a)^2/(2\Delta^2)}x^2e^{-(x-a)^2/(2\Delta^2)}\,dx
=\frac{\Delta^2}{2}+a^2.
$$

Hence $\Delta X=\Delta/\sqrt{2}$.

### Momentum amplitude

Change to the momentum basis with $\langle p\mid x\rangle=e^{-ipx/\hbar}/\sqrt{2\pi\hbar}$. This is the wave-number basis above with $p=\hbar k$, normalized so that $\langle p\mid p'\rangle=\delta(p-p')$. The Gaussian integral gives

$$
\psi(p)=\langle p\mid\psi\rangle
=\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty}e^{-ipx/\hbar}\psi(x)\,dx
=\left(\frac{\Delta^2}{\pi\hbar^2}\right)^{1/4}e^{-ipa/\hbar}\,e^{-p^2\Delta^2/(2\hbar^2)}.
$$

The shift of the center to $x=a$ appears only as the phase factor $e^{-ipa/\hbar}$. It does not change $\lvert\psi(p)\rvert^2$. The momentum density is a Gaussian centered at zero, so $\langle P\rangle=0$. Its exponent $-p^2\Delta^2/\hbar^2$ has the same form as $-(x-a)^2/\Delta^2$ in position space, with $\Delta$ replaced by $\hbar/\Delta$. The same moment calculation as for $\Delta X$ gives

$$
\Delta P=\frac{\hbar}{\sqrt2\,\Delta},
\qquad
\Delta X\,\Delta P=\frac{\Delta}{\sqrt2}\cdot\frac{\hbar}{\sqrt2\,\Delta}=\frac{\hbar}{2}.
$$

The product does not depend on $\Delta$ or $a$. A narrow packet in position is wide in momentum, and a wide packet is narrow. The Gaussian reaches the lower limit $\hbar/2$ of the uncertainty relation, so it is a minimum-uncertainty state.

```graph
bounds: [-5, 1.42, 23, -0.32]
height: 400
width: 760
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-4.3, 0], [8.6, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[-4, 0], [-4, 1.3]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[9.7, 0], [22.6, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[10, 0], [10, 1.3]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: functiongraph, def: [f:exp(-(((x-2)/0.5)**2))/(sqrt(PI)*0.5), -4, 8], att: {strokeColor: '#b22222', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:exp(-(((x-2)/1)**2))/(sqrt(PI)*1), -4, 8], att: {strokeColor: '#6a3d9a', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:exp(-(((x-2)/2)**2))/(sqrt(PI)*2), -4, 8], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:0.5*exp(-(((x-16)*0.5)**2))/sqrt(PI), 10, 22], att: {strokeColor: '#b22222', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:1*exp(-(((x-16)*1)**2))/sqrt(PI), 10, 22], att: {strokeColor: '#6a3d9a', strokeWidth: 2.5, fixed: true}},
  {type: functiongraph, def: [f:2*exp(-(((x-16)*2)**2))/sqrt(PI), 10, 22], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[1.6464, 0], [1.6464, 0.6844]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#b22222', strokeWidth: 1.5}},
  {type: line, def: [[2.3536, 0], [2.3536, 0.6844]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#b22222', strokeWidth: 1.5}},
  {type: line, def: [[1.2929, 0], [1.2929, 0.3422]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 1.5}},
  {type: line, def: [[2.7071, 0], [2.7071, 0.3422]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 1.5}},
  {type: line, def: [[0.5858, 0], [0.5858, 0.1711]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#1f4e8c', strokeWidth: 1.5}},
  {type: line, def: [[3.4142, 0], [3.4142, 0.1711]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#1f4e8c', strokeWidth: 1.5}},
  {type: line, def: [[14.5858, 0], [14.5858, 0.1711]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#b22222', strokeWidth: 1.5}},
  {type: line, def: [[17.4142, 0], [17.4142, 0.1711]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#b22222', strokeWidth: 1.5}},
  {type: line, def: [[15.2929, 0], [15.2929, 0.3422]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 1.5}},
  {type: line, def: [[16.7071, 0], [16.7071, 0.3422]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 1.5}},
  {type: line, def: [[15.6464, 0], [15.6464, 0.6844]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#1f4e8c', strokeWidth: 1.5}},
  {type: line, def: [[16.3536, 0], [16.3536, 0.6844]], att: {straightFirst: false, straightLast: false, dash: 2, fixed: true, strokeColor: '#1f4e8c', strokeWidth: 1.5}},
  {type: text, def: [-4, -0.1, '−4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0, -0.1, '0'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.1, 'a = 2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4, -0.1, '4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [6, -0.1, '6'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [12, -0.1, '−4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [14, -0.1, '−2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [16, -0.1, '0'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [18, -0.1, '2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [20, -0.1, '4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [8.6, -0.22, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [22.6, -0.22, 'p'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-3.7, 1.3, '|ψ(x)|²'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [10.3, 1.3, '|ψ(p)|²'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [4.5, 1.0, 'Δ = 0.5'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [4.5, 0.87, 'Δ = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#6a3d9a'}},
  {type: text, def: [4.5, 0.74, 'Δ = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}}
]
```

**Fig. 65** Probability densities of the Gaussian packet with $a=2$ and $\Delta=0.5$, $1$, and $2$, in units with $\hbar=1$. Left: $\lvert\psi(x)\rvert^2$ in position space. Right: $\lvert\psi(p)\rvert^2$ in momentum space. The dashed lines mark $a\pm\Delta X$ and $\pm\Delta P$. The narrowest position density belongs to the widest momentum density, and the reverse, so the product $\Delta X\,\Delta P=\hbar/2$ stays constant.

## Source

Kyle Kabasares, *Quantum Mechanics (Physics 137, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $x$, $x'$ | $\unit{m}$ | Position | The position coordinate and the position eigenvalue of $X$. |
| $k$, $k'$ | $\unit{m^{-1}}$ | Wave number | The eigenvalue of $K=-iD$ for a plane wave. |
| $a$ | $\unit{m}$ | Packet center | The center and mean position of the Gaussian wave packet. |
| $\Delta$ | $\unit{m}$ | Width parameter | The width parameter of the Gaussian wave packet. |
| $\Delta X$ | $\unit{m}$ | Position uncertainty | The standard deviation of position for the Gaussian wave packet. |
| $\psi(x)$, $A$ | $\unit{m^{-1/2}}$ | Wavefunction and normalization factor | The Gaussian position amplitude and its normalization constant. |
| $p$, $P$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | The momentum eigenvalue $p=\hbar k$ and the momentum operator $P$. |
| $\Delta P$ | $\unit{kg\,m\,s^{-1}}$ | Momentum uncertainty | The standard deviation of momentum for the Gaussian wave packet. |
| $\psi(p)$ | $\unit{(kg\,m\,s^{-1})^{-1/2}}$ | Momentum amplitude | The Gaussian wave packet in the momentum basis. |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | The constant that relates momentum and wave number. |

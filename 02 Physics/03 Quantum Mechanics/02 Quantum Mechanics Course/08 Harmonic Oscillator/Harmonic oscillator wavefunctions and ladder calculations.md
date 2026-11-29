---
title: "Harmonic oscillator wavefunctions and ladder calculations"
---

> [!TLDR]
> The oscillator energies $E_n=(n+\tfrac12)\hbar\omega$ follow from the termination of a power series or from ladder operators. The states are Hermite polynomials times a Gaussian, and they penetrate beyond the classical turning points, unlike infinite-well states.

This note solves the quantum harmonic oscillator in two ways. The first way uses the behavior at large $\lvert x\rvert$ and a power series. The second way uses the raising and lowering operators. The last part collects related one-dimensional well and delta-potential problems from the same lectures. For the systematic course treatment, see [[08.01 Algebraic Form – Operators â and â†]] and [[08.02 Position Representation – Hermite Functions]].

## Harmonic oscillator

![[Kyle Kabasares - Quantum Mechanics - Harmonic Oscillator Ground State.png|**Fig. 28** Parabolic potential and a sketch of the ground state spanning the two classical turning points.]]

### Classical and quantum setup

The restoring force is $\mechanical{F}=-\mechanical{k}x$, giving $\energy{V(x)}=\frac12\mechanical{k}x^2$. Classically,

$$
x(t)=A\sin(\mechanical{\omega}t)+B\cos(\mechanical{\omega}t),
\qquad
\mechanical{\omega}=\sqrt{\frac{\mechanical{k}}{m}},
\qquad
\energy{V}=\frac12m\mechanical{\omega}^2x^2.
$$

Classically the total energy is $\energy{E_{\mathrm{tot}}}=\mechanical{p}^2/(2m)+\frac12\mechanical{k}x^2$. In quantum mechanics, replace $\mechanical{p}$ by $-i\hbar\,d/dx$ and solve $\hat H\psi=\energy{E}\psi$ with

$$
\hat H=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}+\energy{V(x)}
=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}+\frac12m\mechanical{\omega}^2x^2.
$$

The solutions of this time-independent equation are stationary states. The full state is $\Psi(x,t)=\psi(x)e^{-i\energy{E}t/\hbar}$. A bound state must decay on both sides, far from the origin.

Before the calculation, note what to expect. The potential grows without limit, so every state is bound and the spectrum is discrete. The potential is even, so the states are even or odd. A wavefunction can enter the classically forbidden region beyond the turning points, but it must decay there.

### Curvature and the shape of a state

Write the Schrödinger equation as

$$
\frac{d^2\psi}{dx^2}=-\frac{2m}{\hbar^2}(\energy{E}-\energy{V})\psi
=-\signal{k}^2\psi,
\qquad
\signal{k}=\frac{\sqrt{2m(\energy{E}-\energy{V})}}{\hbar}.
$$

In the classically allowed region ($\energy{E}>\energy{V}$), $\psi$ curves toward the axis and oscillates. A larger $\energy{E}-\energy{V}$ gives a larger local wave number and more rapid oscillations. Near a turning point, $\energy{E}-\energy{V}$ is small, so the wavefunction oscillates slowly and has a large amplitude there. In the forbidden region ($\energy{E}<\energy{V}$), $\psi$ curves away from the axis and must decay.

### Approach 1: large-$\lvert x\rvert$ behavior and power series

#### Gaussian factor

Far from the origin, the quadratic potential is much larger than $\energy{E}$.

$$
-\frac{\hbar^2}{2m}\psi''
=\left(\energy{E}-\frac12m\mechanical{\omega}^2x^2\right)\psi
\approx -\frac12m\mechanical{\omega}^2x^2\psi,
\qquad
\psi''\approx \frac{m^2\mechanical{\omega}^2}{\hbar^2}x^2\psi.
$$

The leading exponential factors are $e^{\pm m\mechanical{\omega}x^2/(2\hbar)}$. The growing factor must have zero coefficient. Factor out the decaying Gaussian and let a function $f(x)$ describe the behavior at smaller $\lvert x\rvert$.

$$
\psi(x)=f(x)e^{-m\mechanical{\omega}x^2/(2\hbar)}.
$$

#### Quick check of the ground state

Test the simplest case, $f=N$, with the trial function $\psi=Ne^{-Kx^2}$ in

$$
-\frac{\hbar^2}{2m}\psi''+\frac12m\mechanical{\omega}^2x^2\psi=\energy{E}\psi.
$$

The chain rule gives $\psi''=(4K^2x^2-2K)\psi$. The $x^2$ terms cancel for $K=m\mechanical{\omega}/(2\hbar)$. The remaining constant terms give $\energy{E_0}=\hbar\mechanical{\omega}/2$ and

$$
\psi_0(x)=\left(\frac{m\mechanical{\omega}}{\pi\hbar}\right)^{1/4}
e^{-m\mechanical{\omega}x^2/(2\hbar)}.
$$

#### Warm-up: the power-series method

A power series can solve a linear ordinary differential equation. Familiar examples are

$$
\begin{aligned}
e^x&=1+x+\frac{x^2}{2!}+\cdots=\sum_{n=0}^{\infty}\frac{x^n}{n!},\\
\sin x&=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots
=\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n+1}}{(2n+1)!},\\
\cos x&=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots
=\sum_{n=0}^{\infty}(-1)^n\frac{x^{2n}}{(2n)!}.
\end{aligned}
$$

For example, $g''+g=0$ has the solution $c_1\cos x+c_2\sin x$. To recover it with the series method, assume $g=\sum_{n=0}^{\infty}a_nx^n$ and differentiate term by term.

$$
\begin{aligned}
g&=a_0+a_1x+a_2x^2+\cdots=\sum_{n=0}^{\infty}a_nx^n,\\
g'&=a_1+2a_2x+3a_3x^2+4a_4x^3+\cdots
=\sum_{n=1}^{\infty}na_nx^{n-1},\\
g''&=2a_2+3\cdot2a_3x+4\cdot3a_4x^2+\cdots
=\sum_{n=2}^{\infty}n(n-1)a_nx^{n-2}.
\end{aligned}
$$

In $g''+g=0$, use $n=k+2$ in the first sum and then rename $k$ to $n$.

$$
\sum_{n=2}^{\infty}n(n-1)a_nx^{n-2}+\sum_{n=0}^{\infty}a_nx^n
=\sum_{n=0}^{\infty}\big[(n+2)(n+1)a_{n+2}+a_n\big]x^n=0.
$$

Each coefficient must vanish, so $a_{n+2}=-a_n/[(n+2)(n+1)]$ for $n\ge 0$. Iterate the recurrence:

$$
\begin{aligned}
a_2&=-\frac{a_0}{2\cdot1},&
a_4&=-\frac{a_2}{4\cdot3}=\frac{(-1)^2a_0}{4!},\\
a_3&=-\frac{a_1}{3\cdot2},&
a_5&=-\frac{a_3}{5\cdot4}=\frac{(-1)^2a_1}{5!}.
\end{aligned}
$$

The even and odd coefficients are

$$
a_{2n}=\frac{(-1)^na_0}{(2n)!},
\qquad
a_{2n+1}=\frac{(-1)^na_1}{(2n+1)!}.
$$

Substitute them into the series to recover the cosine and the sine.

$$
g=a_0\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n}}{(2n)!}
+a_1\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+1}}{(2n+1)!}
=a_0\cos x+a_1\sin x.
$$

The two free constants $a_0$ and $a_1$ give the even and the odd solution. The oscillator calculation below has the same structure.

#### Oscillator series and energy quantization

Use the dimensionless coordinate $y=\sqrt{m\mechanical{\omega}/\hbar}\,x$ and the dimensionless energy $\lambda=2\energy{E}/(\hbar\mechanical{\omega})$. The Schrödinger equation becomes

$$
\frac{d^2\psi}{dy^2}-y^2\psi=-\lambda\psi.
$$

For large $\lvert y\rvert$, the $y^2$ term is dominant. The leading exponential factors are $Ae^{-y^2/2}$ and $Be^{+y^2/2}$. For their sum,

$$
\psi'=-Ay e^{-y^2/2}+By e^{y^2/2},
\qquad
\psi''=(y^2-1)Ae^{-y^2/2}+(y^2+1)Be^{y^2/2}.
$$

Thus $\psi''\approx y^2\psi$ at large $\lvert y\rvert$. A normalizable state requires $B=0$. Factor out $e^{-y^2/2}$ and write the remaining factor as $f(y)=\sum_{n=0}^{\infty}a_ny^n$. Substitution of $\psi=e^{-y^2/2}f(y)$ into $\psi''-y^2\psi=-\lambda\psi$ gives

$$
f''-2yf'+(\lambda-1)f=0.
$$

The same index shift as in the warm-up gives the recurrence

$$
(n+2)(n+1)a_{n+2}-a_n(2n-\lambda+1)=0,
\qquad
a_{n+2}=\frac{2n+1-\lambda}{(n+1)(n+2)}\,a_n.
$$

Now find which values of $\lambda$ give a normalizable state.

1. Suppose that the series does not stop. For large $n$, $a_{n+2}/a_n\approx 2/n$. The series of $e^{y^2}=\sum_k y^{2k}/k!$ has the same ratio. Thus $f$ grows like $e^{y^2}$, and $\psi=e^{-y^2/2}f$ grows like $e^{+y^2/2}$. This state is not normalizable.
2. Thus the series must stop at a finite power $n$. This occurs when the numerator vanishes, $2n+1-\lambda=0$. Set the other parity series to zero with $a_1=0$ (even $n$) or $a_0=0$ (odd $n$).
3. With $\lambda=2n+1$ and $\lambda=2\energy{E}/(\hbar\mechanical{\omega})$, the energy is

$$
\energy{E_n}=\left(n+\frac12\right)\hbar\mechanical{\omega},
\qquad n=0,1,2,\ldots. \tag{1}
$$

4. For $\lambda=2n+1$, the equation for $f$ is $f''-2yf'+2nf=0$, which is the Hermite equation. Its polynomial solution of degree $n$ is the Hermite polynomial $H_n(y)$, up to a constant factor.

For example, $n=2$ gives $a_2=(1-5)/2\,a_0=-2a_0$ and $a_4=0$. Thus $f=a_0(1-2y^2)$, which is proportional to $H_2(y)=4y^2-2$.

The energy is quantized for the same reason as in a well: only special values of $\energy{E}$ let the wavefunction decay on both sides.

### Approach 2: ladder operators

#### Factorizing the Hamiltonian

$$
\hat H=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}+\frac12m\mechanical{\omega}^2x^2
=\frac{1}{2m}\left[\hat p_x^2+(m\mechanical{\omega}\hat x)^2\right].
$$

For numbers, $a^2+b^2=(a+ib)(a-ib)$. For operators the order matters, and the commutator $[a,b]=ab-ba$ measures the difference. Define the raising and lowering operators

$$
a_\pm=\frac{m\mechanical{\omega}\hat x\mp i\hat p_x}{\sqrt{2m\mechanical{\omega}\hbar}}.
$$

In $a_+a_-$, $a_-$ acts first. With $[\hat x,\hat p_x]=i\hbar$, the product is

$$
\begin{aligned}
a_+a_-
&=\frac{(m\mechanical{\omega}\hat x-i\hat p_x)(m\mechanical{\omega}\hat x+i\hat p_x)}
{2m\mechanical{\omega}\hbar}\\
&=\frac{m^2\mechanical{\omega}^2\hat x^2+im\mechanical{\omega}[\hat x,\hat p_x]+\hat p_x^2}
{2m\mechanical{\omega}\hbar}\\
&=\frac{m^2\mechanical{\omega}^2\hat x^2-m\mechanical{\omega}\hbar+\hat p_x^2}
{2m\mechanical{\omega}\hbar}\\
&=\frac{\hat H}{\hbar\mechanical{\omega}}-\frac12.
\end{aligned}
$$

The reversed product is $a_-a_+=\hat H/(\hbar\mechanical{\omega})+\frac12$. Thus

$$
\hat H=\hbar\mechanical{\omega}\left(a_+a_-+\frac12\right)
=\hbar\mechanical{\omega}\left(a_-a_+-\frac12\right)
=\hbar\mechanical{\omega}\left(a_\mp a_\pm\mp\frac12\right),
$$

and the commutator of the ladder operators is

$$
[a_-,a_+]=a_-a_+-a_+a_-
=\left(\frac{\hat H}{\hbar\mechanical{\omega}}+\frac12\right)
-\left(\frac{\hat H}{\hbar\mechanical{\omega}}-\frac12\right)=1.
$$

#### Raising and lowering the energy

Claim. If $\hat H\psi=\energy{E}\psi$, then the nonzero functions $a_+\psi$ and $a_-\psi$ are also eigenfunctions, with energies $\energy{E}+\hbar\mechanical{\omega}$ and $\energy{E}-\hbar\mechanical{\omega}$.

To prove the raising property, use $a_-a_+=a_+a_-+1$.

$$
\begin{aligned}
\hat H(a_+\psi)
&=\hbar\mechanical{\omega}\left(a_+a_-+\frac12\right)a_+\psi\\
&=\hbar\mechanical{\omega}a_+\left(a_-a_++\frac12\right)\psi\\
&=\hbar\mechanical{\omega}a_+\left(a_+a_-+1+\frac12\right)\psi\\
&=a_+(\hat H+\hbar\mechanical{\omega})\psi\\
&=(\energy{E}+\hbar\mechanical{\omega})(a_+\psi).
\end{aligned}
$$

Exercise. Prove that $\hat H(a_-\psi)=(\energy{E}-\hbar\mechanical{\omega})(a_-\psi)$.

Solution. Use $a_+a_-=a_-a_+-1$.

$$
\begin{aligned}
\hat H(a_-\psi)
&=\hbar\mechanical{\omega}(a_-a_+-\tfrac12)a_-\psi\\
&=\hbar\mechanical{\omega}a_-(a_+a_--\tfrac12)\psi\\
&=\hbar\mechanical{\omega}a_-(a_-a_+-\tfrac12-1)\psi\\
&=a_-(\hat H-\hbar\mechanical{\omega})\psi\\
&=(\energy{E}-\hbar\mechanical{\omega})(a_-\psi).
\end{aligned}
$$

The operators thus move along a ladder of levels with equal spacing $\hbar\mechanical{\omega}$.

#### Ground state

The energy cannot decrease without limit, because $\hat H$ has no negative expectation values. Thus a lowest state $\psi_0$ exists, and the ladder must stop there: $a_-\psi_0=0$. In position space the ladder operators are

$$
a_\pm=\frac{1}{\sqrt{2\hbar m\mechanical{\omega}}}
\left(m\mechanical{\omega}x\mp\hbar\frac{d}{dx}\right),
\qquad
\left(\hbar\frac{d}{dx}+m\mechanical{\omega}x\right)\psi_0=0.
$$

The nonzero prefactor drops out. Separate the variables and integrate.

$$
\frac{d\psi_0}{dx}=-\frac{m\mechanical{\omega}}{\hbar}x\psi_0,
\qquad
\int\frac{d\psi_0}{\psi_0}=-\frac{m\mechanical{\omega}}{\hbar}\int x\,dx.
$$

For a real positive phase, $\ln\psi_0=-m\mechanical{\omega}x^2/(2\hbar)+\text{constant}$. With $e^{a+b}=e^ae^b$, $\psi_0=A_0e^{-m\mechanical{\omega}x^2/(2\hbar)}$. To find $A_0$, use $\int_{-\infty}^{+\infty}e^{-ax^2}\,dx=\sqrt{\pi/a}$ for $a>0$:

$$
1=\int_{-\infty}^{+\infty}\lvert\psi_0\rvert^2\,dx
=A_0^2\int_{-\infty}^{+\infty}e^{-m\mechanical{\omega}x^2/\hbar}\,dx
=A_0^2\sqrt{\frac{\hbar\pi}{m\mechanical{\omega}}},
\qquad
A_0=\left(\frac{m\mechanical{\omega}}{\hbar\pi}\right)^{1/4}.
$$

This result agrees with the trial-function check in Approach 1. Since $a_-\psi_0=0$, the ground-state energy is

$$
\hat H\psi_0=\hbar\mechanical{\omega}(a_+a_-+\tfrac12)\psi_0
=\tfrac12\hbar\mechanical{\omega}\psi_0
=\energy{E_0}\psi_0,
\qquad
\energy{E_0}=\frac12\hbar\mechanical{\omega}.
$$

The zero-point energy $\energy{E_0}>0$ agrees with the uncertainty relation: a state with $x=0$ and $\mechanical{p}=0$ at the same time is not possible.

#### Excited states and Hermite polynomials

Generate the excited states with $\psi_n=A_n(a_+)^n\psi_0$. Choose the constants $A_n$ for normalization. For $n=1$,

$$
\begin{aligned}
\psi_1
&=a_+\psi_0
=\frac{A_0}{\sqrt{2m\mechanical{\omega}\hbar}}
\left(-\hbar\frac{d}{dx}+m\mechanical{\omega}x\right)
e^{-m\mechanical{\omega}x^2/(2\hbar)}\\
&=A_0\frac{2m\mechanical{\omega}}{\sqrt{2m\mechanical{\omega}\hbar}}\,
x e^{-m\mechanical{\omega}x^2/(2\hbar)}.
\end{aligned}
$$

The first excited state is $\psi_1=A_1xe^{-m\mechanical{\omega}x^2/(2\hbar)}$ with $\energy{E_1}=\frac32\hbar\mechanical{\omega}$. Each step up the ladder adds $\hbar\mechanical{\omega}$, which gives Eq. (1) again. The general spatial state is

$$
\psi_n(x)=A_n H_n(\gamma x)e^{-\gamma^2x^2/2},
\qquad
\gamma=\sqrt{\frac{m\mechanical{\omega}}{\hbar}}
=\left(\frac{m\mechanical{k}}{\hbar^2}\right)^{1/4},
\qquad
A_n=\sqrt{\frac{\gamma}{2^n n!\sqrt{\pi}}}.
$$

Here $H_n$ is the Hermite polynomial of order $n$, and $\gamma x=y$ is the dimensionless coordinate of Approach 1. The two approaches give the same states.

| $n$ | $H_n(z)$ |
| --- | --- |
| $0$ | $1$ |
| $1$ | $2z$ |
| $2$ | $4z^2-2$ |
| $3$ | $8z^3-12z$ |
| $4$ | $16z^4-48z^2+12$ |

### The lowest states in a picture

Fig. 29 shows the first four states in the dimensionless coordinate $y=\gamma x$. In these units, $\energy{V}/(\hbar\mechanical{\omega})=y^2/2$, and each state is drawn at its energy $\energy{E_n}/(\hbar\mechanical{\omega})=n+\frac12$. The classical turning points are where $y^2/2=n+\frac12$, that is, $y=\pm\sqrt{2n+1}$.

```graph
bounds: [-4.3, 4.8, 4.3, -0.45]
height: 430
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-4.0, 0], [4.15, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, 0], [0, 4.7]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [0.12, 4.62, 'E/(ℏω)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.2, -0.25, 'y = γx'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-3, -0.22, '−3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-2, -0.22, '−2'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-1, -0.22, '−1'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1, -0.22, '1'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2, -0.22, '2'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3, -0.22, '3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: functiongraph, def: ['f:0.5*x*x', -3.02, 3.02], att: {fixed: true, strokeColor: '#334155', strokeWidth: 2.5}},
  {type: text, def: [-3.12, 4.45, 'V = y²/2'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: line, def: [[-3.2, 0.5], [3.2, 0.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 1}},
  {type: line, def: [[-3.2, 1.5], [3.2, 1.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 1}},
  {type: line, def: [[-3.2, 2.5], [3.2, 2.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 1}},
  {type: line, def: [[-3.2, 3.5], [3.2, 3.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#94a3b8', strokeWidth: 1, dash: 1}},
  {type: functiongraph, def: ['f:0.5+0.4*0.7511*exp(-x*x/2)', -3.2, 3.2], att: {fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: ['f:1.5+0.4*0.5311*(2*x)*exp(-x*x/2)', -3.2, 3.2], att: {fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: ['f:2.5+0.4*0.2656*(4*x*x-2)*exp(-x*x/2)', -3.2, 3.2], att: {fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: ['f:3.5+0.4*0.1084*(8*x*x*x-12*x)*exp(-x*x/2)', -3.2, 3.2], att: {fixed: true, strokeColor: '#9ca3af', strokeWidth: 1.5, dash: 2}},
  {type: functiongraph, def: ['f:0.5+1.2*(0.7511)**2*exp(-x*x)', -3.2, 3.2], att: {fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:1.5+1.2*(0.5311*2*x)**2*exp(-x*x)', -3.2, 3.2], att: {fixed: true, strokeColor: '#925122', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:2.5+1.2*(0.2656*(4*x*x-2))**2*exp(-x*x)', -3.2, 3.2], att: {fixed: true, strokeColor: '#674896', strokeWidth: 2.5}},
  {type: functiongraph, def: ['f:3.5+1.2*(0.1084*(8*x*x*x-12*x))**2*exp(-x*x)', -3.2, 3.2], att: {fixed: true, strokeColor: '#287362', strokeWidth: 2.5}},
  {type: point, def: [-1, 0.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [1, 0.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [-1.7321, 1.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [1.7321, 1.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [-2.2361, 2.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [2.2361, 2.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [-2.6458, 3.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: point, def: [2.6458, 3.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b91c1c', strokeColor: '#b91c1c'}},
  {type: text, def: [3.3, 0.5, 'n = 0'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.3, 1.5, 'n = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.3, 2.5, 'n = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.3, 3.5, 'n = 3'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 29** Oscillator states $n=0$ to $3$ against $y=\gamma x$, each drawn at its energy $n+\tfrac12$ in units of $\hbar\omega$. Colored curves show the probability density $\lvert\psi_n\rvert^2$, gray dashed curves show $\psi_n$, and red dots mark the classical turning points $y=\pm\sqrt{2n+1}$ on the potential $V=y^2/2$.

The figure shows three features. First, $\psi_n$ has $n$ nodes and alternates between even and odd. Second, the density leaks a little beyond the red turning points into the forbidden region. Third, for larger $n$ the density is largest near the turning points, where a classical particle moves slowly and spends the most time.

### Harmonic oscillator and infinite well

| Property | Harmonic oscillator | Infinite well on $0<x<L$ |
| --- | --- | --- |
| Ground-state index | $n=0$ | $n=1$ |
| Symmetry | Even and odd states about $x=0$ | Even and odd states about $x=L/2$ |
| Classically forbidden region | Wavefunction penetrates beyond the turning points | $\psi=0$ outside the well |
| Mean position | $\langle x\rangle=0$ | $\langle x\rangle=L/2$ |
| Mean momentum | $\langle\mechanical{p_x}\rangle=0$ | $\langle\mechanical{p_x}\rangle=0$ |
| Stationary states | Orthonormal, with a polynomial times a decaying Gaussian | Orthonormal sinusoidal functions |
| Energies | $\energy{E_n}=(n+\frac12)\hbar\mechanical{\omega}$ | $\energy{E_n}=\energy{E_1}n^2=\pi^2\hbar^2n^2/(2mL^2)$ |

In excited oscillator states the amplitude is largest near the turning points (Fig. 29). The oscillator levels have equal spacing $\hbar\mechanical{\omega}$, but the gaps in the infinite well increase with $n$. The reason is that the oscillator becomes wider at higher energy, while the well keeps a fixed width.

## Related one-dimensional problems

The same lectures also treat the infinite well, the finite well, and the delta potential. These problems use the same methods: write a solution in each region and apply boundary conditions. For the full course treatment, see [[06.03 Infinite Potential Well]], [[06.04 Finite Potential Well]], [[06.05 Attractive Delta Potential]], and [[Square-well, oscillator, and tunneling problems]].

### Centered infinite well

In the centered infinite well of width $a$, $\psi_{\mathrm I}=\psi_{\mathrm{III}}=0$ and $\psi_{\mathrm{II}}=A\sin(\signal{k}x)+B\cos(\signal{k}x)$. At the left wall,

$$
\psi_{\mathrm{II}}(-a/2)
=-A\sin(\signal{k}a/2)+B\cos(\signal{k}a/2)=0.
$$

For even states, set $A=0$. The cosine vanishes at the walls for $\signal{k}a/2=\pi/2,3\pi/2,5\pi/2,\ldots$. For odd states, set $B=0$. The sine vanishes when $\signal{k}a/2=n\pi$ with $n=1,2,\ldots$.

For the even sequence,

$$
\signal{k}=\frac{(2n+1)\pi}{a}
=\frac{\sqrt{2m\energy{E}}}{\hbar},
\qquad
\frac{(2n+1)^2\pi^2}{a^2}=\frac{2m\energy{E}}{\hbar^2},
\qquad
\energy{E}=\frac{(2n+1)^2\pi^2\hbar^2}{2ma^2},
\qquad n=0,1,2,\ldots.
$$

The odd sequence has $\signal{k}=2n\pi/a$. Both sequences together give $\energy{E_N}=N^2\pi^2\hbar^2/(2ma^2)$ with $N=1,2,3,\ldots$. Odd $N$ gives an even state and even $N$ gives an odd state.

![[Kyle Kabasares - Quantum Mechanics - Lowest States of the Centered Well.png|**Fig. 30** The even ground state and the odd first excited state drawn at different energies in the centered infinite well.]]

### Problem: superposition in the infinite well

Problem. A particle in the infinite well on $0<x<a$ starts in the state $\Psi(x,0)=A(\psi_2+\psi_3)$. Find $A$ and $\Psi(x,t)$.

Solution. The stationary states are orthonormal:

$$
\int_{-\infty}^{+\infty}\psi_m^*(x)\psi_n(x)\,dx=\delta_{mn},
\qquad
\int_{-\infty}^{+\infty}\psi_2^*(x)\psi_3(x)\,dx=0.
$$

Thus $1=\lvert A\rvert^2(1+1)$, and $A=1/\sqrt2$. To evolve $\Psi(x,0)$ into $\Psi(x,t)$, attach the phase $e^{-i\energy{E_n}t/\hbar}$ to each stationary state. For example,

$$
\Psi_2(x,t)=\sqrt{\frac{2}{a}}\sin\left(\frac{2\pi x}{a}\right)e^{-i\energy{E_2}t/\hbar},
$$

and

$$
\Psi(x,t)=\frac{1}{\sqrt2}\left[\psi_2(x)e^{-i\energy{E_2}t/\hbar}+\psi_3(x)e^{-i\energy{E_3}t/\hbar}\right],
\qquad
\energy{E_n}=\frac{n^2\pi^2\hbar^2}{2ma^2}.
$$

The same procedure applies to any eigenvalue equation. For example, the squared angular momentum satisfies $\hat L^2\psi=\hbar^2\ell(\ell+1)\psi$.

### Expectation values in the infinite well

Calculate $\langle x\rangle$, $\langle x^2\rangle$, $\langle\mechanical{p}\rangle$, and $\langle\mechanical{p}^2\rangle$. For $\langle x\rangle$, use $\sin^2 u=(1-\cos 2u)/2$ and set $\beta=n\pi/a$.

$$
\langle x\rangle
=\frac{2}{a}\int_0^a x\sin^2(\beta x)\,dx
=\frac{1}{a}\int_0^a x\,dx-\frac{1}{a}\int_0^a x\cos(2\beta x)\,dx.
$$

Integrate the second term by parts with $u=x$ and $v=\sin(2\beta x)/(2\beta)$. The endpoint sine vanishes and the endpoint cosines agree.

$$
\langle x\rangle
=\frac{a}{2}-\frac{1}{a}
\left[\frac{x\sin(2\beta x)}{2\beta}+\frac{\cos(2\beta x)}{4\beta^2}\right]_0^a
=\frac{a}{2}.
$$

For the infinite well on $0<x<a$, $\langle x\rangle=a/2$ and $\energy{E_n}=\energy{E_1}n^2$, where $\energy{E_1}$ is the ground-state energy of the well. The result $a/2$ follows also from symmetry: $\lvert\psi_n\rvert^2$ is symmetric about the center.

![[Kyle Kabasares - Quantum Mechanics - Well Wavefunctions and Densities.png|**Fig. 31** Wavefunctions in gray and probability densities in blue for $n=1$ and $n=2$.]]

### Finite and infinite wells

For the same width and well floor, the infinite well has higher energies than the corresponding finite-well bound states. In the finite well the wavefunction leaks into the walls, so it has more space and a smaller curvature.

![[Kyle Kabasares - Quantum Mechanics - Well with Positive Outer Potential.png|**Fig. 32** A finite well with its floor at zero and a bound energy $\energy{E}<\energy{V_0}$.]]

Even and odd states satisfy separate transcendental equations. With $a$ the half-width, $z=\signal{k}a$, $\signal{k}=\sqrt{2m\energy{E}}/\hbar$, and $z_0=a\sqrt{2m\energy{V_0}}/\hbar$,

$$
\begin{aligned}
\tan z&=\sqrt{(z_0/z)^2-1} &&\text{even},\\
-\cot z&=\sqrt{(z_0/z)^2-1} &&\text{odd}.
\end{aligned}
$$

A finite square well always has at least one even bound state. An odd state exists only if $z_0>\pi/2$. A deeper or wider well increases $z_0$. A narrower well alone decreases $z_0$.

![[Kyle Kabasares - Quantum Mechanics - Bound State Intersection.png|**Fig. 33** The intersection of the left and right sides of the transcendental equation marks a bound state.]]

The uncertainty relation

$$
\Delta x\,\Delta\mechanical{p}\ge\frac{\hbar}{2}
$$

explains why stronger confinement makes quantization more apparent: a smaller $\Delta x$ forces a larger $\Delta\mechanical{p}$ and a larger kinetic energy.

![[Kyle Kabasares - Quantum Mechanics - Confinement in Finite and Infinite Wells.png|**Fig. 34** Ground-state sketches compare the spread $\Delta x$ and the energy above the well floor in finite and infinite wells.]]

### Strategy for wavefunction problems

1. Sketch the potential and identify the regions.
2. Write $\hat H$ and its general solution in each region.
3. Apply the boundary conditions and the conditions specific to the problem.
4. Normalize bound states. Then compute energies, reflection and transmission coefficients, or expectation values, as the problem requires.

$$
\begin{aligned}
\psi_{\mathrm I}&=Ae^{i\signal{k}x}+Be^{-i\signal{k}x},\\
\psi_{\mathrm{II}}&=Ce^{i\signal{k'}x}+De^{-i\signal{k'}x},\\
\psi_{\mathrm{III}}&=Fe^{i\signal{k''}x}+Ge^{-i\signal{k''}x}.
\end{aligned}
$$

For incidence from the left with the same wave number on both sides, $R=\lvert B\rvert^2/\lvert A\rvert^2$ and $R+T=1$. For the rectangular barrier of width $L$ with $\energy{E}<\energy{V}$,

$$
T=\left[1+\frac{(e^{\signal{\kappa}L}-e^{-\signal{\kappa}L})^2}
{16(\energy{E}/\energy{V})(1-\energy{E}/\energy{V})}\right]^{-1},
\qquad
\signal{\kappa}=\frac{\sqrt{2m(\energy{V}-\energy{E})}}{\hbar}.
$$

A scattering particle incident on a finite well with zero potential outside has $\energy{E}>0$.

![[Kyle Kabasares - Quantum Mechanics - Scattering Energy Above a Square Well.png|**Fig. 35** The scattering energy is above the exterior potential of a centered finite well.]]

For symmetric wells, choose even or odd solutions. An even function obeys $f(-a)=f(a)$, as for cosine. An odd function obeys $f(-a)=-f(a)$, as for sine or $x$.

![[Kyle Kabasares - Quantum Mechanics - Symmetric Double Well.png|**Fig. 36** Two narrow attractive wells placed symmetrically at $-a$ and $+a$.]]

In a symmetric region, the even and odd combinations are

$$
\psi_{\mathrm{even}}=B(e^{i\signal{k}x}+e^{-i\signal{k}x}),
\qquad
\psi_{\mathrm{odd}}=B(e^{i\signal{k}x}-e^{-i\signal{k}x}).
$$

![[Kyle Kabasares - Quantum Mechanics - Double Well Even and Odd States.png|**Fig. 37** Even and odd wavefunctions sketched for wells centered at $-a$ and $a$.]]

### Boundary conditions

$\psi$ is continuous. Its derivative is continuous across a finite step. Delta potentials and infinite walls have separate rules. For symmetric potentials, parity lets you apply the interface conditions on one side only.

### Delta-function discontinuity

![[Kyle Kabasares - Quantum Mechanics - Positive Delta Potential.png|**Fig. 38** Sketch of a positive delta potential separating regions I and II at $x=0$.]]

For $\energy{V(x)}=+\alpha\delta(x)$, $\psi_{\mathrm I}(0)=\psi_{\mathrm{II}}(0)$. Integrate the Schrödinger equation from $-\epsilon$ to $\epsilon$ and take the limit.

$$
\lim_{\epsilon\to0^+}\left[
-\frac{\hbar^2}{2m}\int_{-\epsilon}^{\epsilon}\psi''\,dx
+\int_{-\epsilon}^{\epsilon}\energy{V(x)}\psi\,dx
\right]=\lim_{\epsilon\to0^+}\int_{-\epsilon}^{\epsilon}\energy{E}\psi\,dx=0.
$$

The first integral gives $\psi'(0^+)-\psi'(0^-)$, and the potential integral tends to $\alpha\psi(0)$. Thus the slope jumps by

$$
\psi_{\mathrm{II}}'(0)-\psi_{\mathrm I}'(0)=\frac{2m\alpha}{\hbar^2}\psi(0).
$$

![[Kyle Kabasares - Quantum Mechanics - Wavefunction with a Cusp.png|**Fig. 39** A finite, continuous wavefunction with a jump in its slope at the origin.]]

For the left-hand general solution,

$$
\begin{aligned}
\psi_{\mathrm I}&=Ae^{i\signal{k}x}+Be^{-i\signal{k}x},\\
\psi_{\mathrm I}'&=i\signal{k}Ae^{i\signal{k}x}-i\signal{k}Be^{-i\signal{k}x},\\
\psi_{\mathrm I}'(0)&=i\signal{k}(A-B).
\end{aligned}
$$

For particles incident from the left, $\psi_{\mathrm{II}}=Fe^{i\signal{k}x}+Ge^{-i\signal{k}x}$ with $G=0$, so $\psi_{\mathrm{II}}'(0)=i\signal{k}F$. The positive delta potential gives the matching equation

$$
i\signal{k}F-i\signal{k}(A-B)=\frac{2m\alpha}{\hbar^2}\psi(0).
$$

For real $\signal{k}$, $e^{\pm\signal{k}x}$ are real and $e^{i\signal{k}x}$ is generally complex. If the wave number is imaginary, write $\signal{k}=i\signal{\kappa}$ with real $\signal{\kappa}$, so $i\signal{k}=-\signal{\kappa}$.

![[Kyle Kabasares - Quantum Mechanics - Finite Well Energy Reference Choices.png|**Fig. 40** Two energy conventions for a finite well. The first sets the exterior potential to zero, and the second sets the well floor to zero.]]

In either convention, the interior solution is $Ce^{i\signal{k'}x}+De^{-i\signal{k'}x}$ with $\signal{k'}=\sqrt{2m(\energy{E}-\energy{V})}/\hbar$ real. For the first well, $\energy{V}=0$ outside and the bound energy is negative. There the exterior wave number is $\signal{k}=i\sqrt{2m\lvert\energy{E}\rvert}/\hbar=i\signal{\kappa}$ and the exterior solution is $Ae^{-\signal{\kappa}x}+Be^{+\signal{\kappa}x}$. For the second well, the exterior potential exceeds $\energy{E}$ and the exterior wave number is

$$
\frac{\sqrt{2m(\energy{E}-\energy{V})}}{\hbar}
=i\frac{\sqrt{2m(\energy{V}-\energy{E})}}{\hbar}
=i\signal{\kappa}.
$$

The choice of the energy zero changes the numbers for $\energy{E}$ and $\energy{V}$, but it does not change $\energy{E}-\energy{V}$ or the physics.

## Source

Kyle Kabasares, *Quantum Mechanics (Physics 137, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $m$ | $\unit{kg}$ | Particle mass | Mass of the oscillating or confined particle. |
| $x$ | $\unit{m}$ | Position | Coordinate of the particle along the line. |
| $\mechanical{p}$, $\mechanical{p_x}$ | $\unit{kg\,m/s}$ | Momentum | Linear momentum along $x$; its operator is $-i\hbar\,d/dx$. |
| $\mechanical{F}$ | $\unit{N}$ | Restoring force | Spring force $-\mechanical{k}x$ on the oscillator. |
| $\mechanical{k}$ | $\unit{N/m}$ | Spring constant | Proportionality between restoring force and displacement. |
| $\mechanical{\omega}$ | $\unit{rad/s}$ | Oscillator angular frequency | Classical angular frequency $\sqrt{\mechanical{k}/m}$; it sets the level spacing $\hbar\mechanical{\omega}$. |
| $\energy{V}$, $\energy{U}$, $\energy{V_0}$ | $\unit{J}$ | Potential energy | Position-dependent energy term in the Hamiltonian; $\energy{V_0}$ is the finite-well or barrier height. |
| $\energy{E}$, $\energy{E_n}$ | $\unit{J}$ | Energy eigenvalue | Energy of a stationary state with index $n$. |
| $\psi$, $\Psi$ | $\unit{m^{-1/2}}$ | Position-space wavefunction | Probability amplitude in one dimension; its squared magnitude is a probability density. |
| $y$ | $1$ | Dimensionless position | Oscillator coordinate $y=\gamma x$. |
| $\lambda$ | $1$ | Dimensionless energy | Oscillator energy $2\energy{E}/(\hbar\mechanical{\omega})$; it equals $2n+1$ for bound states. |
| $\gamma$ | $\unit{m^{-1}}$ | Oscillator scale parameter | Inverse length $\gamma=\sqrt{m\mechanical{\omega}/\hbar}$ in the Hermite wavefunctions. |
| $\signal{k}$, $\signal{k'}$, $\signal{k''}$ | $\unit{m^{-1}}$ | Wave number | Spatial phase change per unit distance in a region. |
| $\signal{\kappa}$ | $\unit{m^{-1}}$ | Decay constant | Reciprocal of the amplitude penetration depth in the forbidden region. |
| $a$, $L$ | $\unit{m}$ | Well or barrier width | Width of the infinite well, half-width of the finite well, or barrier width, as stated in each section. |
| $z$, $z_0$ | $1$ | Dimensionless well parameters | $z=\signal{k}a$ and $z_0=a\sqrt{2m\energy{V_0}}/\hbar$ in the finite-well equations. |
| $\Delta x$ | $\unit{m}$ | Position uncertainty | Standard deviation of the position. |
| $\Delta\mechanical{p}$ | $\unit{kg\,m/s}$ | Momentum uncertainty | Standard deviation of the momentum. |
| $R$, $T$ | $1$ | Reflection and transmission coefficients | Ratios of reflected and transmitted flux magnitudes to the incident flux magnitude. |
| $\alpha$ | $\unit{J\,m}$ | Delta strength | Strength of the point interaction $\energy{V(x)}=+\alpha\delta(x)$. |

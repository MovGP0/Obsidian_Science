---
title: "Atomic spectra and wave mechanics review problems"
---

> [!TLDR]
> Review problems on sketching one-dimensional wave functions, hydrogen and the vector model of angular momentum, the Stern–Gerlach experiment, and atomic terms with selection rules. Each problem shows the method and the numerical result.

This note collects review problems from an introductory modern-physics course. They are grouped by topic: wave functions and how to sketch them, one-dimensional calculations, hydrogen and angular momentum, the Stern–Gerlach experiment, and atomic terms with selection rules. For the systematic treatment, see [[12.04 Wave Functions and Degeneracy]], [[06.04 Finite Potential Well]], and [[Hydrogen, spin, and the structure of the periodic table]].

## Wave functions and how to sketch them

### Traveling waves

A traveling wave can be written as $\psi=e^{i(kx-\omega t)}$, where $i=\sqrt{-1}$. Euler's formula gives $e^{i\alpha x}=\cos(\alpha x)+i\sin(\alpha x)$. The real part is sinusoidal, $\cos(kx-\omega t)$, with the wave number $k=2\pi/\signal{\lambda}$.

![[Kyle Kabasares - Modern Physics - Sinusoidal wavelength.png|**Fig. 42** One wavelength of a sinusoidal wave.]]

### Rules for sketching a bound state

1. Choose a trial energy $\energy{E}$. The turning points, where $\energy{E}=\energy{U}(x)$, separate the classically allowed and forbidden regions.
2. The local kinetic energy $\energy{E}-\energy{U}(x)$ changes with position. In the allowed region, the local wave number is $k=\sqrt{2\mechanical{m}[\energy{E}-\energy{U}(x)]}/\hbar$.
3. In the allowed region, $\psi''=-k^2\psi$, so the curvature points toward the axis. The curvature becomes sharper as $\energy{E}-\energy{U}(x)$ and $k$ increase.
4. In the forbidden region, $\psi''=\kappa^2\psi$ with $\kappa^2=2\mechanical{m}[\energy{U}(x)-\energy{E}]/\hbar^2$. The curvature points away from the axis, and a bound-state tail decays as $x\to\pm\infty$.
5. The ground state $n=1$ has no nodes. State $n$ has $n-1$ interior nodes.

![[Kyle Kabasares - Modern Physics - Turning points and kinetic energy.png|**Fig. 43** The trial energy intersects the potential at the turning points. The vertical gap inside gives the local kinetic energy.]]

6. The wave amplitude depends on $\energy{E}-\energy{U}(x)$. In the step-potential sketch, the particle moves more slowly in region II, so it spends more time there: the amplitude and the probability $\int_{\mathrm{II}}\lvert\psi(x)\rvert^2\,dx$ are larger. To see the role of the wave number, take $\psi=A\sin(kx)$, so $\psi'=kA\cos(kx)$ and $\psi^2+(\psi')^2/k^2=A^2$. Both $\psi$ and $\psi'$ are continuous at a finite step, but $k=\sqrt{2\mechanical{m}(\energy{E}-\energy{U})}/\hbar$ changes. A smaller $k$ thus gives a larger amplitude $A$.
7. For $\energy{U}(x)=\energy{U}(-x)$, the definite-parity solutions have $\lvert\psi(x)\rvert^2=\lvert\psi(-x)\rvert^2$. An even wave function obeys $\psi(x)=+\psi(-x)$, and an odd one obeys $\psi(x)=-\psi(-x)$.

![[Kyle Kabasares - Modern Physics - Step potential amplitude.png|**Fig. 44** A stepped potential changes the wave number and amplitude between regions I and II.]]

With zero potential in the well, $k^2=(\mechanical{p}/\hbar)^2=2\mechanical{m}\energy{E}/\hbar^2$. In the forbidden region outside a finite well, the wave function curves away from the axis.

### Finite well with two interior potentials

Take $\energy{V}_2>\energy{E}>\energy{V}_1>0$. In region I, $\energy{V}=0$, and the kinetic energy is constant and largest, so the de Broglie wavelength is constant and shortest there. The amplitude is smaller in this region, where the particle moves faster. In region II, $\energy{V}=\energy{V}_1$: the kinetic energy decreases, the wavelength increases, and the amplitude is larger. Outside both regions, $\energy{V}_2>\energy{E}$, and the bound-state wave function decays exponentially.

![[Kyle Kabasares - Modern Physics - Stepped finite well problem.png|**Fig. 45** Wave function in a stepped finite well with two oscillatory regions and evanescent tails.]]

### Book problems 6-23 and 6-26

**6-23.** Sketch $\psi(x)$ and $P(x)=\lvert\psi(x)\rvert^2$ for the $n=4$ state of a finite square well with $\energy{E}_4<\energy{V}_0$. The wave function has $n-1=3$ interior nodes, so the probability density has four lobes. The tails extend into the walls.

![[Kyle Kabasares - Modern Physics - Fourth state of a finite well.png|**Fig. 46** Fourth bound-state sketch in a finite square well.]]

**6-26.** Sketch a wave function for a stepped well with $\energy{V}_1<\energy{E}<\energy{V}_2$. Use the rules above: shorter wavelength and smaller amplitude where the kinetic energy is larger, and decaying tails where $\energy{V}_2>\energy{E}$.

![[Kyle Kabasares - Modern Physics - Stepped well book problem.png|**Fig. 47** A wave function with two oscillatory regions and tails in the exterior potential $V_2$.]]

![[Kyle Kabasares - Modern Physics - Finite well wave function and density.png|**Fig. 48** Potential, fourth-state wave function, and squared modulus sketches for problem 6-23.]]

![[Kyle Kabasares - Modern Physics - Stepped well and separate wave function.png|**Fig. 49** Stepped potential and wave function for problem 6-26, with the interior step at $x_1$ and the right boundary at $x_2$.]]

In the last sketch, as the kinetic energy decreases, the momentum decreases and $\signal{\lambda}=h/\mechanical{p}$ increases.

![[Kyle Kabasares - Modern Physics - Variable wavelength in a well.png|**Fig. 50** Two wave functions in a varying potential between infinite walls, at the indicated energies of $2\,\unit{eV}$ and $0.5\,\unit{eV}$.]]

### Penetration depth

In a forbidden region, a bound-state wave function decays as $\psi\propto e^{-\alpha x}$, with the decay constant $\alpha=\sqrt{2\mechanical{m}(\energy{V_0}-\energy{E})}/\hbar$. This is the constant $\kappa$ of rule 4. The penetration depth $\mechanical{\eta}=1/\alpha$ is the distance over which the amplitude decreases by the factor $1/e$:

$$
\mechanical{\eta}=\frac{\hbar}{\sqrt{2\mechanical{m}(\energy{V_0}-\energy{E})}},
\qquad
\energy{V_0}-\energy{E}=\frac{\hbar^2}{2\mechanical{m}\mechanical{\eta}^{\,2}}.
$$

For an electron and $\mechanical{\eta}=1.0\times10^{-9}\,\unit{m}$, use $\hbar=1.05\times10^{-34}\,\unit{J\,s}$ and $\mechanical{m}_e=9.11\times10^{-31}\,\unit{kg}$. The energy difference is $0.038\,\unit{eV}$. A particle just below the top of the barrier penetrates far.

## One-dimensional calculations

### Electron in an infinite well

For $\mechanical{L}=0.100\,\unit{nm}$, use $\energy{E}_n=n^2h^2/(8\mechanical{m}_e\mechanical{L}^{\,2})$. With $h=6.626\times10^{-34}\,\unit{J\,s}$ and $\mechanical{m}_e=9.11\times10^{-31}\,\unit{kg}$,

$$
\energy{E}_1=6.02\times10^{-18}\,\unit{J}=37.6\,\unit{eV}.
$$

With this rounded ground-state energy, $\energy{E}_2=4\energy{E}_1=150.4\,\unit{eV}$, $\energy{E}_3=9\energy{E}_1=338.4\,\unit{eV}$, and $\energy{E}_4=16\energy{E}_1=601.6\,\unit{eV}$.

### Momentum expectation in an infinite well

For $n=3$ in a well of width $L$, $\psi_3(x)=\sqrt{2/L}\sin(3\pi x/L)$ inside the well and zero outside. Apply the momentum operator $\hat p_x=(\hbar/i)d/dx$.

$$
\begin{aligned}
\langle\mechanical{p}_x\rangle
&=\int_0^L\psi_3^*\frac{\hbar}{i}\frac{d\psi_3}{dx}\,dx\\
&=\frac{6\pi\hbar}{iL^2}\int_0^L
\sin(3\pi x/L)\cos(3\pi x/L)\,dx\\
&=\frac{3\pi\hbar}{iL^2}\left[-\frac{L}{6\pi}\cos(6\pi x/L)\right]_0^L=0.
\end{aligned}
$$

The two endpoint cosines are equal. Physically, a standing wave is an equal mixture of waves with momenta $+\hbar k$ and $-\hbar k$.

### Homework 8.3: differentiating an oscillator state

The oscillator ground state and potential are

$$
\psi_0(x)=Ae^{-x^2/(2L^2)},\qquad
\energy{V}(x)=\tfrac12\mechanical{k}x^2=\frac{\hbar^2x^2}{2\mechanical{m}\mechanical{L}^{\,4}}.
$$

Define $\psi_{\mathrm{new}}(x)=L\,d\psi_0/dx$, so that $\psi_{\mathrm{new}}'=L\psi_0''$. The derivative of the Gaussian is $\psi_0'=-(x/L^2)Ae^{-x^2/(2L^2)}$, so $\psi_{\mathrm{new}}=-(Ax/L)e^{-x^2/(2L^2)}$. The product rule gives

$$
\psi_{\mathrm{new}}'=-\frac{A}{L}\left(1-\frac{x^2}{L^2}\right)e^{-x^2/(2L^2)}.
$$

For the second derivative, apply the product rule to $f=x^2$ and $g=e^{-x^2/(2L^2)}/L^2$. Then $f'=2x$ and $g'=-xe^{-x^2/(2L^2)}/L^4$, which gives

$$
\psi_{\mathrm{new}}''=-\frac{A}{L}
\left(-\frac{x}{L^2}-\frac{2x}{L^2}+\frac{x^3}{L^4}\right)e^{-x^2/(2L^2)}.
$$

Equivalently, $\psi_{\mathrm{new}}''=(x^2/L^4-3/L^2)\psi_{\mathrm{new}}$. Substitute into $-\hbar^2\psi_{\mathrm{new}}''/(2\mechanical{m})+\energy{V}\psi_{\mathrm{new}}=\energy{E}\psi_{\mathrm{new}}$. The $x^2$ term cancels against the oscillator potential, and the result is $\energy{E}=3\hbar^2/(2\mechanical{m}L^2)$. With $\mechanical{\omega}=\hbar/(\mechanical{m}L^2)$ from problem 6-4 below, this is $\tfrac32\hbar\mechanical{\omega}$: $\psi_{\mathrm{new}}$ is the first excited state.

### Problem 6-3: find the potential from the wave function

Given $\psi(x)=Ae^{-x^2/(2L^2)}$ and $\energy{E}=\hbar^2/(2\mechanical{m}L^2)$, use the time-independent Schrödinger equation. The first derivative is $\psi'=-(Ax/L^2)e^{-x^2/(2L^2)}$. The product rule gives

$$
\psi''(x)=\frac{A}{L^2}\frac{d}{dx}\left[-xe^{-x^2/(2L^2)}\right]
=\frac{A}{L^2}\left[\frac{x^2}{L^2}-1\right]e^{-x^2/(2L^2)}.
$$

Solve for $\energy{V}(x)$ and substitute the Gaussian and its second derivative.

$$
\begin{aligned}
\energy{V}(x)
&=\energy{E}+\frac{\hbar^2}{2\mechanical{m}}\frac{\psi''(x)}{\psi(x)}\\
&=\frac{\hbar^2}{2\mechanical{m}L^2}+\frac{\hbar^2}{2\mechanical{m}}
\left(\frac{x^2}{L^4}-\frac{1}{L^2}\right)
=\frac{\hbar^2x^2}{2\mechanical{m}L^4}.
\end{aligned}
$$

This is $\energy{V}(x)=\tfrac12\mechanical{k}x^2$ with $\mechanical{k}=\hbar^2/(\mechanical{m}L^4)$.

### Problem 6-4: classical picture of the same state

**(a)** The classical kinetic energy at position $x$ is

$$
\energy{K}(x)=\energy{E}-\energy{V}(x)=
\frac{\hbar^2}{2\mechanical{m}L^2}-\frac{\hbar^2x^2}{2\mechanical{m}L^4}
=\frac{\hbar^2(L^2-x^2)}{2\mechanical{m}L^4}.
$$

**(b)** A classical turning point has $\energy{K}=0$, or $\energy{E}=\energy{V}(x)$. Here $L^2-x^2=0$, so $x=\pm L$.

**(c)** Equate the coefficients in $\energy{V}(x)=\tfrac12\mechanical{m}\mechanical{\omega}^{\,2}x^2=\hbar^2x^2/(2\mechanical{m}L^4)$. This gives $\mechanical{\omega}^2=\hbar^2/(\mechanical{m}^2L^4)$, so $\mechanical{\omega}=\hbar/(\mechanical{m}L^2)$. Then

$$
\energy{E}=\energy{V}(x)+\energy{K}(x)=\tfrac12\mechanical{m}\mechanical{\omega}^{\,2}L^2
=\frac{\hbar^2}{2\mechanical{m}L^2}=\tfrac12\hbar\mechanical{\omega}.
$$

This is the oscillator ground-state energy. Also, $\hbar=h/(2\pi)$, so $\hbar^2=h^2/(4\pi^2)$.

The de Broglie wavelength is $\signal{\lambda}=h/\mechanical{p}=h/(\mechanical{m}\mechanical{v})$, where $\mechanical{p}=\sqrt{2\mechanical{m}\energy{K}}$ in the nonrelativistic case.

### Problem 6-6(a): a sinusoidal wave function

The wave function is $\psi(x)=A\sin(kx)$ with $k=2.5\times10^{10}\,\unit{m^{-1}}$. Set up the expectation integral with $\hat p=(\hbar/i)\partial/\partial x$, and note that $\psi''=-k^2\psi$ for the zero-potential equation. The wavelength is $\signal{\lambda}=2\pi/k=0.251\,\unit{nm}$. The function is a standing wave, so $\langle\mechanical{p}\rangle=0$, and each traveling part has $\lvert\mechanical{p}\rvert=\hbar k=2.64\times10^{-24}\,\unit{kg\,m/s}$. For an electron with $\energy{V}=0$, the energy is $\energy{E}=\hbar^2k^2/(2\mechanical{m}_e)=23.8\,\unit{eV}$.

### Problem 6-16: well width from a photon

The infinite-well separation between $n=2$ and $n=1$ corresponds to a photon with $\signal{\lambda}=694.3\,\unit{nm}$.

$$
\Delta\energy{E}=\energy{E}_2-\energy{E}_1=\frac{3\pi^2\hbar^2}{2\mechanical{m}_eL^2}
=\frac{hc}{\signal{\lambda}},\qquad
L=\sqrt{\frac{3\pi^2\hbar^2\signal{\lambda}}{2\mechanical{m}_ehc}}
=0.795\,\unit{nm}.
$$

## Hydrogen and angular momentum

### Models of hydrogen

- The Bohr model describes the electron as a point particle on a circle. Its postulated fixed energy levels give the correct energies, but it does not explain the origin of the quantization.
- The de Broglie model gives the same energies. It explains the quantization with a standing wave of the electron on a ring. The ring is an effectively one-dimensional model.
- Both models give incorrect orbital angular momenta and do not extend to atoms with many electrons.
- The Schrödinger equation describes the electron as a three-dimensional wave. Boundary conditions give the quantized energies. The equation also gives the correct orbital angular momenta and extends to atoms with many electrons.

![[Kyle Kabasares - Modern Physics - Bohr orbit review.png|**Fig. 51** Circular Bohr orbits around a positive nucleus.]]

![[Kyle Kabasares - Modern Physics - De Broglie ring review.png|**Fig. 52** Standing matter wave around a ring.]]

### Three-dimensional wave functions

For hydrogen, $\psi_{n\ell m}(r,\theta,\phi)=R_{n\ell}(r)Y_{\ell m}(\theta,\phi)$, or $\psi=R(r)f(\theta)g(\phi)$. The probability in $d\tau$ is $P(r,\theta,\phi)\,d\tau=\psi_{n\ell m}^*\psi_{n\ell m}\,d\tau$.

![[Kyle Kabasares - Modern Physics - Three-dimensional wave function coordinates.png|**Fig. 53** Spherical position coordinates $r$, $\theta$, and $\phi$.]]

For a bound electron, the radial function goes to zero at infinity. This agrees with normalizability and with a vanishing probability density far from the nucleus. The azimuthal factor must match at $\phi=0$ and $2\pi$. In general, $g(\phi+2\pi)=g(\phi)$.

### Total angular momentum of a $3d$ electron

An electron has $\mechanical{\vec J}=\mechanical{\vec L}+\mechanical{\vec S}$. For hydrogen in $3d$, $n=3$, $\ell=2$, and $s=1/2$. Find the possible $j$, $\mechanical{J}$, and $\mechanical{J}_z$. From $\lvert\ell-s\rvert$ to $\ell+s$, the values of $j$ are $3/2$ and $5/2$. The magnitude $\sqrt{j(j+1)}\,\hbar$ is $\sqrt{15/4}\,\hbar$ and $\sqrt{35/4}\,\hbar$.

The projection is $\mechanical{J}_z=m_j\hbar$ with $m_j=-j,-j+1,\ldots,j$. For $j=3/2$, $m_j=\pm1/2,\pm3/2$. For $j=5/2$, $m_j=\pm1/2,\pm3/2,\pm5/2$. The combined list of projections is $\mechanical{J}_z=\pm\hbar/2,\pm3\hbar/2,\pm5\hbar/2$.

### Homework set 11

**11.1.** For $j=3/2$, the projections are $m_j=-3/2,-1/2,1/2,3/2$. The magnetic field defines the $z$ axis in the Stern–Gerlach experiment, so there are four lines. For zero total spin and $\ell=1$, there are $2\ell+1=3$ lines from the orbital projections.

**11.2.** Hydrogen in $3d$ has $\ell=2$ and $s=1/2$. The range $\lvert\ell-s\rvert$ to $\ell+s$ gives $j=3/2,5/2$. The magnitudes are $\sqrt{15/4}\,\hbar$ and $\sqrt{35/4}\,\hbar$. The combined projections are $\mechanical{J}_z/\hbar=-5/2,-3/2,-1/2,1/2,3/2,5/2$.

**11.3(a).** For a $p$ electron, $\ell=1$ and $s=1/2$, so the possible $j$ values are $1/2$ and $3/2$. The $p\to s$ transition changes $\ell$ by $-1$.

### Angle of the orbital angular momentum

In the vector model, the angular momentum vector has the length $\sqrt{\ell(\ell+1)}\,\hbar$ and the projection $m_\ell\hbar$ on the $z$ axis, so

$$
\cos\theta=\frac{\mechanical{L}_z}{\lvert\mechanical{\vec L}\rvert}
=\frac{m_\ell}{\sqrt{\ell(\ell+1)}}.
$$

![[Kyle Kabasares - Modern Physics - Orbital angular momentum angle.png|**Fig. 54** Projection of orbital angular momentum and the angle to the $z$-axis.]]

The smallest angle corresponds to the largest cosine, at $m_\ell=\ell$. For $\ell=4$, $m_\ell$ goes from $-4$ to $4$, so $\theta_{\min}=\arccos(4/\sqrt{20})=26.6^\circ$. For $\ell=2$, the largest projection is $m_\ell=2$, so $\theta_{\min}=\arccos(2/\sqrt6)=35.3^\circ$. Fig. 55 shows the $\ell=2$ case. The angle is never zero, because $m_\ell<\sqrt{\ell(\ell+1)}$: the vector cannot point exactly along $z$. As $\ell$ increases, $\theta_{\min}$ decreases, which approaches the classical limit.

```graph
bounds: [-1.25, 3.25, 3.75, -3.05]
height: 630
width: 500
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: line, def: [[0, -2.85], [0, 3.05]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, 0], [3.1, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [0.1, 3.05, 'L_z'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.1, -0.2, 'L⊥'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: curve, def: ['f(t):2.4495*cos(t)', 'f(t):2.4495*sin(t)', -1.5708, 1.5708], att: {fixed: true, strokeColor: '#94a3b8', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 2], [1.4142, 2]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#cbd5e1', strokeWidth: 1, dash: 1}},
  {type: line, def: [[0, 1], [2.2361, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#cbd5e1', strokeWidth: 1, dash: 1}},
  {type: line, def: [[0, -1], [2.2361, -1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#cbd5e1', strokeWidth: 1, dash: 1}},
  {type: line, def: [[0, -2], [1.4142, -2]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#cbd5e1', strokeWidth: 1, dash: 1}},
  {type: line, def: [[0, 0], [1.4142, 2]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b91c1c', strokeWidth: 3}},
  {type: line, def: [[0, 0], [2.2361, 1]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: line, def: [[0, 0], [2.4495, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: line, def: [[0, 0], [2.2361, -1]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: line, def: [[0, 0], [1.4142, -2]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#166289', strokeWidth: 2.5}},
  {type: curve, def: ['f(t):0.8*cos(t)', 'f(t):0.8*sin(t)', 0.9553, 1.5708], att: {fixed: true, strokeColor: '#b91c1c', strokeWidth: 2}},
  {type: text, def: [0.3, 2.75, 'θ = 35.3°'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, color: '#b91c1c'}},
  {type: text, def: [-0.1, 2, '2ħ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.1, 1, 'ħ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.1, 0, '0'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.1, -1, '−ħ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.1, -2, '−2ħ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.85, 1.95, '|L| = √6 ħ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 55** Vector model for $\ell=2$ in the $(L_\perp,L_z)$ plane. Each vector has the length $\sqrt6\,\hbar$, and its projection is $L_z=m_\ell\hbar$ with $m_\ell=-2,\ldots,2$. The red vector with $m_\ell=2$ has the smallest angle to the $z$ axis, $\theta_{\min}=\arccos(2/\sqrt6)=35.3^\circ$.

### Transverse angular momentum

With $\ell=2$,

$$
\mechanical{L}_x^2+\mechanical{L}_y^2
=\mechanical{L}^{\,2}-\mechanical{L}_z^2
=[\ell(\ell+1)-m_\ell^2]\hbar^2.
$$

For $m_\ell=2$, the result is $(6-4)\hbar^2=2\hbar^2$. In Fig. 55, this is the square of the horizontal component of the red vector.

**10.4(b–d).** For $\ell=2$, the largest value of $\mechanical{L}_x^2+\mechanical{L}_y^2$ is $6\hbar^2$, at $m_\ell=0$. At $m_\ell=1$, the sum is $6\hbar^2-\hbar^2=5\hbar^2$. The individual transverse components are not determined in this state. The smallest principal quantum number for $\ell=2$ is $n=3$, because $\ell\le n-1$.

## The Stern–Gerlach experiment

### Magnetic moment of an orbit

A charge on a circular orbit has a magnetic moment proportional to its angular momentum. By the right-hand rule, $\mechanical{\vec L}=\mechanical{m}(\mechanical{\vec r}\times\mechanical{\vec v})$. For a positive charge, the two vectors are parallel. For a negative charge, they are antiparallel.

$$
\magnetic{\mu}=\circuit{I}\mechanical{A}
=\electric{q}\frac{\mechanical{v}}{2\pi r}\pi r^2
=\frac{\electric{q}}{2\mechanical{m}}\mechanical{L}.
$$

![[Kyle Kabasares - Modern Physics - Angular momentum of circular current.png|**Fig. 56** Angular momentum of a particle following a circular orbit.]]

For the hydrogen electron, the orbital moment has the magnitude $\magnetic{\mu}_B\sqrt{\ell(\ell+1)}$ and the component $\magnetic{\mu}_z=-m_\ell\magnetic{\mu}_B$, with $\magnetic{\mu}_B=\electric{e}\hbar/(2\mechanical{m}_e)$.

### The experiment

Atoms from an oven are collimated and sent through a magnet. The shape of the poles gives a gradient of $\magnetic{B}_z$ along $z$, so the force on an atom is proportional to $\magnetic{\mu}_z$. The description treats the transverse components as constant along the beam. Classical dipoles could have a continuum of orientations, which would give a continuous band on the detector.

![[Kyle Kabasares - Modern Physics - Stern Gerlach apparatus.png|**Fig. 57** Oven, collimator, shaped magnet poles, and detector in the Stern–Gerlach apparatus.]]

With orbital angular momentum alone, there are $2\ell+1$ possible values of $\magnetic{\mu}_z$, and thus $2\ell+1$ beam positions, including the undeflected one. This gives one position for $\ell=0$ and three for $\ell=1$, which correspond to $m_\ell=-1,0,1$. The number of positions is always odd.

The silver ground configuration is $[\mathrm{Kr}]\,4d^{10}5s^1$. The $s$ valence electron has $\ell=0$, so the orbital-only argument predicts one beam position. The experiment gave two deflections. An even number of positions requires a half-integer angular momentum: the electron spin.

### Total angular momentum

The total angular momentum and its projection satisfy

$$
\mechanical{\vec J}=\mechanical{\vec L}+\mechanical{\vec S},\qquad
\lvert\mechanical{\vec J}\rvert=\sqrt{j(j+1)}\,\hbar,\qquad
\mechanical{J}_z=m_j\hbar.
$$

For one electron, $j=\ell+s$ or $\lvert\ell-s\rvert$, and the $2j+1$ projections are $m_j=-j,-j+1,\ldots,j$. For $\ell=0$, $j=s=1/2$, so the two projections come from spin. For $\ell=1$, $j=3/2$ or $1/2$. The vector model calls these parallel and antiparallel coupling.

### Problem 10.6(a): a spinning-sphere electron

Model the electron as a classical uniform sphere of radius $r=1.0\times10^{-15}\,\unit{m}$, about the size of a proton. Its angular momentum is $\mechanical{L}=\mechanical{I}\mechanical{\omega}=(2/5)\mechanical{m}_e r^2\mechanical{\omega}=(2/5)\mechanical{m}_er\mechanical{v}$, where $\mechanical{v}$ is the surface speed. Set this equal to $\sqrt{s(s+1)}\,\hbar=\sqrt{3/4}\,\hbar$:

$$
\mechanical{v}=\frac{5\sqrt{3/4}\,\hbar}{2\mechanical{m}_er}=2.51\times10^{11}\,\unit{m/s}\approx837\,c.
$$

The speed is much larger than the speed of light. Thus spin is not the rotation of a small classical sphere; it is an intrinsic quantum property.

## Atomic terms and selection rules

### LS coupling

For two electrons outside a closed shell, $\mechanical{\vec L}=\mechanical{\vec L}_1+\mechanical{\vec L}_2$, $\mechanical{\vec S}=\mechanical{\vec S}_1+\mechanical{\vec S}_2$, and $\mechanical{\vec J}=\mechanical{\vec L}+\mechanical{\vec S}$. For each addition, the quantum number goes from the difference to the sum in unit steps. The term label is $n\,{}^{2S+1}L_J$.

The optical (electric dipole) selection rules are $\Delta L=\pm1$, $\Delta S=0$, and $\Delta J=0,\pm1$, except that $J=0\to J=0$ is forbidden.

For $4p$ and $4d$ electrons, $\ell_1=1$, $\ell_2=2$, and $s_1=s_2=1/2$. Thus $L=1,2,3$ and $S=0,1$. For $S=1$, $J$ goes from $\lvert L-1\rvert$ to $L+1$, so the case $L=1$, $S=1$ gives $J=0,1,2$. All cases together give $J=0,1,2,3,4$. See also [[Hydrogen, spin, and the structure of the periodic table#LS coupling example|the LS coupling example]].

Two electrons with $\ell_1=2$ and $\ell_2=3$ have total orbital quantum numbers from $\lvert2-3\rvert=1$ to $2+3=5$, that is, $L=1,2,3,4,5$.

### Problem 11.4(a): one-electron transitions

Test the transitions with the order $(n,\ell,m_\ell,m_s)$. The one-electron rules are: any $\Delta n$, $\Delta\ell=\pm1$, $\Delta m_\ell=0,\pm1$, and $\Delta m_s=0$.

1. $(5,2,1,1/2)\to(5,2,1,-1/2)$ fails the condition $\Delta\ell=\pm1$.
2. $(4,3,0,1/2)\to(4,2,1,-1/2)$ satisfies $\Delta\ell=-1$ and $\Delta m_\ell=+1$, but changes the spin projection. It is forbidden.
3. $(5,2,-2,-1/2)\to(1,0,0,-1/2)$ fails both the $\Delta\ell$ and the $\Delta m_\ell$ conditions.
4. The fourth transition is allowed. Its levels are not given; the value $2.55\,\unit{eV}$ matches the emission $n_i=4\to n_f=2$. The emitted photon energy is $\lvert\Delta\energy{E}\rvert=\energy{E}_i-\energy{E}_f=(13.6\,\unit{eV})(1/n_f^2-1/n_i^2)=2.55\,\unit{eV}$.

### Problem 11.4: term-to-term transitions

The rules here allow any $\Delta n$, require $\Delta L=\pm1$ and $\Delta S=0$, and allow $\Delta J=0,\pm1$ except $J=0\to0$.

| Transition | Classification |
| --- | --- |
| $4S_{1/2}\to3S_{1/2}$ | Forbidden, $\Delta L=0$. |
| $4S_{1/2}\to3P_{3/2}$ | Allowed, $\Delta L=+1$ and $\Delta J=+1$. |
| $4P_{3/2}\to3S_{1/2}$ | Allowed, $\Delta L=-1$ and $\Delta J=-1$. |
| $4D_{5/2}\to3P_{1/2}$ | Forbidden, $\lvert\Delta J\rvert=2$. |
| $4D_{3/2}\to3P_{1/2}$ | Allowed, $\Delta L=-1$ and $\Delta J=-1$. |
| $4D_{3/2}\to3S_{1/2}$ | Forbidden, $\lvert\Delta L\rvert=2$. |
| $5D_{3/2}\to4S_{1/2}$ | Forbidden, $\lvert\Delta L\rvert=2$. |
| $5P_{1/2}\to3S_{1/2}$ | Allowed, $\Delta L=-1$ and $\Delta J=0$. |

### Possible energy states of atomic carbon

Carbon has six electrons, $1s^2\,2s^2\,2p^2$. The contributions of the closed subshells cancel. Each remaining electron has $n=2$, $\ell=1$, and $s=1/2$. The coupling gives $L=0,1,2$ and $S=0,1$, with $J$ from $\lvert L-S\rvert$ to $L+S$. Before the Pauli restriction, the union of the $J$ values is $0,1,2,3$.

| $S$ | $L$ | $J$ | Term | Pauli restriction |
| --- | --- | --- | --- | --- |
| $0$ | $0$ | $0$ | $2\,{}^1S_0$ | Allowed |
| $0$ | $1$ | $1$ | $2\,{}^1P_1$ | Excluded, see [[Hydrogen, spin, and the structure of the periodic table#Carbon term symbols\|Carbon term symbols]] |
| $0$ | $2$ | $2$ | $2\,{}^1D_2$ | Allowed |
| $1$ | $0$ | $1$ | $2\,{}^3S_1$ | Excluded |
| $1$ | $1$ | $0,1,2$ | $2\,{}^3P_{0,1,2}$ | Allowed |
| $1$ | $2$ | $1,2,3$ | $2\,{}^3D_{1,2,3}$ | Excluded |

The reason for the exclusions: two equivalent $p$ electrons must have an antisymmetric total state. The spatial part with $L=2$ or $L=0$ is symmetric, so it needs the antisymmetric spin singlet $S=0$. The spatial part with $L=1$ is antisymmetric, so it needs the symmetric triplet $S=1$. The $S$ in the term ${}^3S_1$ means the total orbital quantum number $L=0$; each electron in this configuration is still a $p$ electron. The allowed terms ${}^1S$, ${}^1D$, and ${}^3P$ contain $1+5+9=15$ states, which equals the number of ways to put two electrons into the six $2p$ spin-orbitals, $\binom62=15$.

## Source

Kyle Kabasares, *Modern Physics (Physics 10, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | Magnitude of the electron charge. |
| $\electric{q}$ | $\unit{C}$ | Charge | Signed charge on the circular orbit. |
| $h$ | $\unit{J\,s}$ | Planck constant | Relates the energy of one quantum to its frequency. |
| $\hbar$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $c$ | $\unit{m/s}$ | Speed of light | Relates photon energy and wavelength. |
| $\mechanical{m}$, $\mechanical{m}_e$ | $\unit{kg}$ | Mass | Particle mass and electron mass. |
| $x$ | $\unit{m}$ | Position | Coordinate in the one-dimensional problems. |
| $\mechanical{L}$, $L$ | $\unit{m}$ | Length scale | Width of the infinite well, or the length scale of the Gaussian oscillator state. |
| $r$ | $\unit{m}$ | Radius | Radial coordinate, orbit radius, or radius of the model sphere. |
| $\energy{E}$, $\energy{E}_n$ | $\unit{J}$ | Energy | Energy of a state or of the $n$th level, often given in electronvolts. |
| $\energy{V}$, $\energy{U}$, $\energy{V_0}$ | $\unit{J}$ | Potential energy | Position-dependent potential energy; $\energy{V_0}$ is the barrier height. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | Classical kinetic energy $\energy{E}-\energy{V}$. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | De Broglie wavelength $h/\mechanical{p}$, or the photon wavelength. |
| $k$ | $\unit{m^{-1}}$ | Wave number | Local wave number $2\pi/\signal{\lambda}$ in a classically allowed region. |
| $\omega$ | $\unit{rad/s}$ | Angular frequency | Temporal phase change per unit time of a traveling wave. |
| $\kappa$, $\alpha$ | $\unit{m^{-1}}$ | Decay constant | Exponential decay rate of the wave function in a forbidden region. |
| $\mechanical{\eta}$ | $\unit{m}$ | Penetration depth | Distance over which the wave function decays by $1/e$ in a barrier. |
| $\mechanical{p}$, $\mechanical{p}_x$ | $\unit{kg\,m/s}$ | Momentum | Linear momentum of the particle. |
| $\mechanical{v}$ | $\unit{m/s}$ | Speed | Orbital speed, or surface speed of the model sphere. |
| $\mechanical{\omega}$ | $\unit{rad/s}$ | Angular frequency | Oscillator angular frequency, or rotation rate of the model sphere. |
| $\mechanical{k}$ | $\unit{N/m}$ | Spring constant | Coefficient of the oscillator potential $\tfrac12\mechanical{k}x^2$. |
| $\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | Moment of inertia of the model sphere. |
| $\mechanical{A}$ | $\unit{m^2}$ | Area | Area enclosed by the circular orbit. |
| $\circuit{I}$ | $\unit{A}$ | Current | Equivalent current of the orbiting charge. |
| $\magnetic{\mu}$, $\magnetic{\mu}_z$ | $\unit{J/T}$ | Magnetic moment | Orbital magnetic moment and its $z$ component. |
| $\magnetic{\mu}_B$ | $\unit{J/T}$ | Bohr magneton | Scale of the electron orbital magnetic moment. |
| $\magnetic{B}_z$ | $\unit{T}$ | Magnetic flux density | Field component whose gradient deflects the atoms. |
| $\mechanical{\vec L}$, $\mechanical{L}_z$ | $\unit{J\,s}$ | Orbital angular momentum | Angular momentum of the orbital motion and its $z$ component $m_\ell\hbar$. |
| $\mechanical{\vec S}$ | $\unit{J\,s}$ | Spin angular momentum | Intrinsic angular momentum of a particle. |
| $\mechanical{\vec J}$, $\mechanical{J}_z$ | $\unit{J\,s}$ | Total angular momentum | Vector sum of orbital and spin angular momenta, and its projection. |
| $\theta$ | $\unit{rad}$ | Polar angle | Angle between the angular momentum vector and the $z$ axis. |
| $\ell$, $m_\ell$, $s$, $j$, $m_j$, $n$ | $1$ | Quantum numbers | Orbital, magnetic, spin, total, total projection, and principal quantum numbers. |
| $L$, $S$, $J$ (terms) | $1$ | Term quantum numbers | Total orbital, spin, and angular momentum quantum numbers of a multi-electron atom. |
| $\psi$ | — | Wave function | Probability amplitude of the particle. Its unit depends on the dimension. |

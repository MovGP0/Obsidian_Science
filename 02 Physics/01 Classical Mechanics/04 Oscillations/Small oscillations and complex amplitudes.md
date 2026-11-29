---
title: "Small oscillations and complex amplitudes"
---

> [!TLDR]
> Near a stable equilibrium, the potential is approximately quadratic, so small displacements give simple harmonic motion. Complex exponentials organize the real solutions in one compact form.

Near a stable equilibrium, almost every potential looks like a parabola. Thus a small displacement gives a restoring force that is proportional to the displacement, and the motion is simple harmonic. This note first finds such equilibria and their stiffness (pendulum, spring, cube on a cylinder, radial potential). It then solves the harmonic equation and shows how the complex form $\operatorname{Re}[C\exp(i\signal{\omega}t)]$ gives the same real motion as the cosine-sine and amplitude-phase forms.

## Small oscillations near equilibrium

##### Simple pendulum and energy

For $N$ masses subject to $k$ independent position constraints, the notes give $3N-k$ degrees of freedom. A single pendulum constrained to a plane and to a fixed distance from its pivot has $3(1)-2=1$. The sketch uses angle $\phi$ from the downward vertical and length $\mechanical{\ell}$. Choose $\energy{U}(0)=0$. The speed is $\mechanical{\ell}\lvert\dot\phi\rvert$, giving

$$
\energy{E}=\energy{T}+\energy{U}
=\tfrac12\mechanical{m}\mechanical{\ell}^2\dot\phi^2
+\mechanical{m}\mechanical{g}\mechanical{\ell}(1-\cos\phi)
=\text{constant}.
$$

The page begins differentiating the energy with respect to time and notes that $\mathrm d(\dot\phi^2)/\mathrm dt=2\dot\phi\ddot\phi$.

##### Pendulum equation and small oscillations

Differentiate the conserved energy.

$$
0=\frac{\mathrm d\energy{E}}{\mathrm dt}
=\mechanical{m}\mechanical{\ell}^2\dot\phi\ddot\phi
+\mechanical{m}\mechanical{g}\mechanical{\ell}\sin\phi\,\dot\phi.
$$

On a moving segment, cancel $\dot\phi$. The torque equation $\mechanical{I}\ddot\phi=\mechanical{F}_{\mathrm{tan}}\mechanical{\ell}$, with $\mechanical{I}=\mechanical{m}\mechanical{\ell}^2$ and $\mechanical{F}_{\mathrm{tan}}=-\mechanical{m}\mechanical{g}\sin\phi$, gives the same result and also applies at the turning points.

$$
\ddot\phi=-\frac{\mechanical{g}}{\mechanical{\ell}}\sin\phi.
$$

For small angles, with about $10^\circ$ given as a practical scale in the notes, $\sin\phi\simeq\phi$. The resulting motion is

$$
\ddot\phi\simeq-\signal{\omega}^2\phi,
\qquad
\phi(t)=A\cos(\signal{\omega}t)+B\sin(\signal{\omega}t),
\qquad
\signal{T}=\frac{2\pi}{\signal{\omega}}
=2\pi\sqrt{\frac{\mechanical{\ell}}{\mechanical{g}}}.
$$

The boxed period fixes $\signal{\omega}=\sqrt{\mechanical{g}/\mechanical{\ell}}$. The line above it appears to omit the square root.

##### Hooke’s law

The spring sketch shows compression, equilibrium, and extension. With $\mechanical{x}$ measured from equilibrium, the restoring force $\mechanical{F}_x(\mechanical{x})=-\mechanical{k}\mechanical{x}$ vanishes at $\mechanical{x}=0$.

$$
\energy{U}(\mechanical{x})
=-\int_0^{\mechanical{x}}\mechanical{F}_x(u)\,\mathrm du
=-\int_0^{\mechanical{x}}(-\mechanical{k}u)\,\mathrm du
=\frac12\mechanical{k}\mechanical{x}^2.
$$

##### Stability and the quadratic approximation

For the spring, the force is zero at $\mechanical{x}=0$, negative for $\mechanical{x}>0$, and positive for $\mechanical{x}<0$. Its potential has slope $\mechanical{k}\mechanical{x}$ and positive curvature $\mechanical{k}$, so the origin is a stable equilibrium. The two sketches compare the exact spring parabola with a general smooth potential that has a minimum at the origin.

For a general one-dimensional potential, expand about the equilibrium $\mechanical{x}_0$.

$$
\begin{aligned}
\energy{U}(\mechanical{x})
={}&\energy{U}(\mechanical{x}_0)+
\energy{U}'(\mechanical{x}_0)(\mechanical{x}-\mechanical{x}_0)\\
&+\tfrac12\energy{U}''(\mechanical{x}_0)(\mechanical{x}-\mechanical{x}_0)^2+\cdots.
\end{aligned}
$$

The linear term vanishes at equilibrium. Taking $\mechanical{x}_0=0$ and choosing $\energy{U}(0)=0$ gives $\energy{U}(\mechanical{x})\simeq\tfrac12\mechanical{k}\mechanical{x}^2$ with $\mechanical{k}=\energy{U}''(0)$, provided the curvature is positive.

The sign of the curvature gives the stability test:

- $\energy{U}''(\mechanical{x}_0)>0$: the potential has a minimum. A small displacement gives a restoring force, and the body oscillates with $\signal{\omega}^2=\energy{U}''(\mechanical{x}_0)/\mechanical{m}$. The equilibrium is stable.
- $\energy{U}''(\mechanical{x}_0)<0$: the potential has a maximum. A small displacement gives a force away from equilibrium, and the displacement grows. The equilibrium is unstable.
- $\energy{U}''(\mechanical{x}_0)=0$: the quadratic term does not decide. Higher-order terms of the expansion decide.

##### Cube rolling on a fixed cylinder

A cube of side $2\mechanical{b}$ and center $C$ is placed on a fixed horizontal cylinder of radius $\mechanical{r}$ and center $O$. Initially $C$ is directly above $O$. Contact and rolling without slipping restrict the motion in the plane to one degree of freedom, represented by $\theta$. The no-slip condition equates the rolled length along the face to the arc length $\mechanical{r}\theta$.

![[Kyle Kabasares - Classical Mechanics - Cube rolling on a cylinder.png|**Fig. 5** The cube rolls without slipping. The geometry gives the height of its center above the cylinder center.]]

The notes give the potential energy from the height of $C$, then differentiate it twice.

$$
\begin{aligned}
\energy{U}(\theta)
&=\mechanical{m}\mechanical{g}[(\mechanical{r}+\mechanical{b})\cos\theta+
\mechanical{r}\theta\sin\theta],\\
\energy{U}'(\theta)
&=\mechanical{m}\mechanical{g}(\mechanical{r}\theta\cos\theta-\mechanical{b}\sin\theta),\\
\energy{U}''(\theta)
&=\mechanical{m}\mechanical{g}[(\mechanical{r}-\mechanical{b})\cos\theta-
\mechanical{r}\theta\sin\theta].
\end{aligned}
$$

A rough sketch beside the calculation illustrates extrema of a potential as a function of angle.

##### Small tilt of the cube

Apply the stability test to the cube. At $\theta=0$, $\energy{U}'(0)=0$, so the upright position is an equilibrium. For small $\theta$, use $\cos\theta=1-\theta^2/2+\theta^4/4!-\cdots\simeq1-\theta^2/2$ and $\sin\theta=\theta-\theta^3/3!+\cdots\simeq\theta$. Substitution in the potential gives, through second order,

$$
\begin{aligned}
\energy{U}(\theta)
&\simeq \mechanical{m}\mechanical{g}
\left[(\mechanical{r}+\mechanical{b})(1-\theta^2/2)+\mechanical{r}\theta^2\right]\\
&=\mechanical{m}\mechanical{g}(\mechanical{r}+\mechanical{b})
+\tfrac12\mechanical{m}\mechanical{g}(\mechanical{r}-\mechanical{b})\theta^2.
\end{aligned}
$$

This agrees with the exact second derivative, $\energy{U}''(0)=\mechanical{m}\mechanical{g}(\mechanical{r}-\mechanical{b})$. The result is:

$$
\text{upright cube stable}
\quad\Longleftrightarrow\quad
\mechanical{r}>\mechanical{b}.
$$

The upright cube is stable only if the cylinder radius is larger than half the side of the cube. Physically, a tilt raises the center by the rolling term $\mechanical{r}\theta\sin\theta\simeq\mechanical{r}\theta^2$ and lowers it by the rotation term $(\mechanical{r}+\mechanical{b})\theta^2/2$. On a wide cylinder the contact point moves far enough to keep the center above the support. On a narrow cylinder the cube tips off. For $\mechanical{r}=\mechanical{b}$, the quadratic term is zero and the test does not decide.

```graph
bounds: [-1.38, 1.92, 1.38, 0.38]
height: 340
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-1.15, 0.55], [1.2, 0.55]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: line, def: [[0, 0.55], [0, 1.85]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: functiongraph, def: ['f:1.5*cos(x)+x*sin(x)', -1, 1], att: {fixed: true, strokeColor: '#16709b', strokeWidth: 3}},
  {type: functiongraph, def: ['f:0.8*cos(x)+0.3*x*sin(x)', -1, 1], att: {fixed: true, strokeColor: '#a22836', strokeWidth: 3, dash: 2}},
  {type: point, def: [0, 1.5], att: {size: 3, fixed: true, withLabel: false, fillColor: '#16709b', strokeColor: '#16709b'}},
  {type: point, def: [0, 0.8], att: {size: 3, fixed: true, withLabel: false, fillColor: '#a22836', strokeColor: '#a22836'}},
  {type: text, def: [0.06, 1.82, 'U/(mg)'], att: {fixed: true, fontSize: 15, anchorY: 'middle'}},
  {type: text, def: [1.08, 0.6, 'θ (rad)'], att: {fixed: true, fontSize: 15, anchorY: 'bottom'}},
  {type: text, def: [-1, 0.49, '−1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1, 0.49, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.55, 1.73, 'r = 1 > b: minimum, stable'], att: {fixed: true, fontSize: 14, color: '#16709b', anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.55, 0.92, 'r = 0.3 < b: maximum, unstable'], att: {fixed: true, fontSize: 14, color: '#a22836', anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 6** Potential energy $\energy{U}(\theta)/(\mechanical{m}\mechanical{g})=(\mechanical{r}+\mechanical{b})\cos\theta+\mechanical{r}\theta\sin\theta$ of the cube for $\mechanical{b}=0.5$ (lengths in arbitrary units). For $\mechanical{r}=1>\mechanical{b}$ (solid), $\theta=0$ is a minimum and the upright cube is stable. For $\mechanical{r}=0.3<\mechanical{b}$ (dashed), $\theta=0$ is a maximum and the cube tips off. The formula is valid only while the contact point stays on the bottom face, that is, while $\mechanical{r}\lvert\theta\rvert\le\mechanical{b}$.

For a stable cube, the frequency of small rocking follows from the kinetic energy as well. At small $\theta$, the cube turns about the contact point, which is a distance $\mechanical{b}$ below the center. The moment of inertia of the cube about its central axis is $\tfrac23\mechanical{m}\mechanical{b}^2$. The parallel-axis theorem gives the moment of inertia about the contact point, $\mechanical{I}=\tfrac23\mechanical{m}\mechanical{b}^2+\mechanical{m}\mechanical{b}^2=\tfrac53\mechanical{m}\mechanical{b}^2$. Thus $\energy{T}\simeq\tfrac12\mechanical{I}\dot\theta^2$. The comparison with $\energy{U}\simeq\text{constant}+\tfrac12\mechanical{k}_{\theta}\theta^2$, where $\mechanical{k}_{\theta}=\mechanical{m}\mechanical{g}(\mechanical{r}-\mechanical{b})$, gives

$$
\signal{\omega}^2=\frac{\mechanical{k}_{\theta}}{\mechanical{I}}
=\frac{3\mechanical{g}(\mechanical{r}-\mechanical{b})}{5\mechanical{b}^2}.
$$

##### Small oscillations in a radial potential

The example gives $\energy{U}(\mechanical{r})=\energy{U}_0(\mechanical{r}/\mechanical{R}+\lambda^2\mechanical{R}/\mechanical{r})$. For positive parameters, the equilibrium and local stiffness follow from the first two derivatives.

$$
\begin{aligned}
\energy{U}'(\mechanical{r})
&=\energy{U}_0\left(\frac1{\mechanical{R}}-\frac{\lambda^2\mechanical{R}}{\mechanical{r}^2}\right),&
\mechanical{r}_0&=\lambda\mechanical{R},\\
\energy{U}''(\mechanical{r})
&=\frac{2\energy{U}_0\lambda^2\mechanical{R}}{\mechanical{r}^3},&
\energy{U}''(\mechanical{r}_0)&=\frac{2\energy{U}_0}{\lambda\mechanical{R}^2}.
\end{aligned}
$$

Measured from the equilibrium energy, the quadratic term is $\tfrac12\energy{U}''(\mechanical{r}_0)(\mechanical{r}-\mechanical{r}_0)^2$. The handwritten quadratic uses $\mechanical{r}^2$ as shorthand for the squared displacement from equilibrium. The curvature is positive, so $\mechanical{r}_0$ is stable. For a particle of mass $\mechanical{m}$ that moves only along $\mechanical{r}$, the frequency of small radial oscillations is $\signal{\omega}=\sqrt{\energy{U}''(\mechanical{r}_0)/\mechanical{m}}=\sqrt{2\energy{U}_0/(\mechanical{m}\lambda\mechanical{R}^2)}$.

## Harmonic oscillator and complex amplitudes

##### Simple harmonic motion

The cube potential from [[#Small tilt of the cube|the section on Small tilt of the cube]] is a constant plus $\tfrac12\mechanical{k}_{\theta}\theta^2$ to second order, with $\mechanical{k}_{\theta}=\mechanical{m}\mechanical{g}(\mechanical{r}-\mechanical{b})$. The notes then turn to the translational spring with $\mechanical{F}_x=-\mechanical{k}\mechanical{x}$. Its second-order equation is

$$
\mechanical{\ddot x}=-\frac{\mechanical{k}}{\mechanical{m}}\mechanical{x}
=-\signal{\omega}^2\mechanical{x},
\qquad
\signal{\omega}=\sqrt{\frac{\mechanical{k}}{\mechanical{m}}}.
$$

Differentiating each of $\exp(i\signal{\omega}t)$ and $\exp(-i\signal{\omega}t)$ twice multiplies it by $-\signal{\omega}^2$. The general solution is therefore

$$
\mechanical{x}(t)=C_1\exp(i\signal{\omega}t)+C_2\exp(-i\signal{\omega}t).
$$

The notes separate the even and odd terms of $\exp(i\theta)$ into cosine and $i$ times sine. Using $\theta=\signal{\omega}t$ gives the real form

$$
\mechanical{x}(t)=B_1\cos(\signal{\omega}t)+B_2\sin(\signal{\omega}t),
\qquad
B_1=C_1+C_2,
\qquad
B_2=i(C_1-C_2).
$$

At $t=0$, $\mechanical{x}_0=B_1$. Differentiating introduces a factor of $\signal{\omega}$ in both terms, so $\mechanical{v}_0=\signal{\omega}B_2$. The derivative line in the handwriting omits these factors, but the final boxed initial-velocity equation includes the required one.

##### Initial conditions for the oscillator

The upper sketches compare two choices. Starting from rest at displacement $\mechanical{x}_0$ gives a cosine. Starting at equilibrium with a kick of velocity $\mechanical{v}_0$ gives a sine.

$$
\begin{aligned}
\mechanical{x}(t)&=\mechanical{x}_0\cos(\signal{\omega}t)
&&(\mechanical{\dot x}(0)=0),\\
\mechanical{x}(t)&=\frac{\mechanical{v}_0}{\signal{\omega}}\sin(\signal{\omega}t)
&&(\mechanical{x}(0)=0).
\end{aligned}
$$

The shadow of a rotating arm illustrates sinusoidal motion as a projection of uniform circular motion. In one revolution a point on a circle of radius $\mechanical{R}$ travels $2\pi\mechanical{R}$ at speed $\mechanical{R}\signal{\omega}$, so $\signal{\omega}\signal{T}=2\pi$. For the spring, $\signal{T}=2\pi/\signal{\omega}=2\pi\sqrt{\mechanical{m}/\mechanical{k}}$.

##### Amplitude and phase form

The right triangle in the notes has legs $B_1,B_2$, hypotenuse $\mechanical{A}$, and angle $\signal{\delta}$. Define $\mechanical{A}=\sqrt{B_1^2+B_2^2}$, with $\cos\signal{\delta}=B_1/\mechanical{A}$ and $\sin\signal{\delta}=B_2/\mechanical{A}$ for nonzero amplitude.

$$
\begin{aligned}
\mechanical{x}(t)
&=B_1\cos(\signal{\omega}t)+B_2\sin(\signal{\omega}t)\\
&=\mechanical{A}[\cos\signal{\delta}\cos(\signal{\omega}t)
+\sin\signal{\delta}\sin(\signal{\omega}t)]\\
&=\mechanical{A}\cos(\signal{\omega}t-\signal{\delta}).
\end{aligned}
$$

##### Complex amplitudes

Invert the relations $B_1=C_1+C_2$ and $B_2=i(C_1-C_2)$. Adding and subtracting $iB_1$ gives $B_2+iB_1=2iC_1$ and $B_2-iB_1=-2iC_2$. Thus

$$
C_1=\tfrac12(B_1-iB_2),
\qquad
C_2=\tfrac12(B_1+iB_2).
$$

For real $B_1,B_2$ these coefficients are complex conjugates. For a general $z=x+iy$, $z^*=x-iy$ and $z+z^*=2\operatorname{Re}z$. The handwritten product $zz^*$ is the squared magnitude $\lvert z\rvert^2$.

In the oscillator, the two exponential terms are conjugates, so the displacement is twice the real part of one. Define $C=2C_1=B_1-iB_2=\mechanical{A}\exp(-i\signal{\delta})$ using the amplitude triangle from [[#Amplitude and phase form|the section on Amplitude and phase form]].

$$
\begin{aligned}
\mechanical{x}(t)
&=C_1\exp(i\signal{\omega}t)+C_1^*\exp(-i\signal{\omega}t)\\
&=2\operatorname{Re}[C_1\exp(i\signal{\omega}t)]
=\operatorname{Re}[C\exp(i\signal{\omega}t)]\\
&=\operatorname{Re}\left[\mechanical{A}\exp(i(\signal{\omega}t-\signal{\delta}))\right]
=\mechanical{A}\cos(\signal{\omega}t-\signal{\delta}).
\end{aligned}
$$

##### Oscillator representations and energy

On the complex plane, $\exp(i\theta)=\cos\theta+i\sin\theta$ lies on the unit circle. Its product with its conjugate is $1$. The second circle sketch scales the radius to $\mechanical{A}$ and shows that the horizontal projection is $\mechanical{x}(t)=\mechanical{A}\cos(\signal{\omega}t-\signal{\delta})$. The notes collect the equivalent forms

$$
\begin{aligned}
\mechanical{x}(t)
&=C_1\exp(i\signal{\omega}t)+C_2\exp(-i\signal{\omega}t)\\
&=B_1\cos(\signal{\omega}t)+B_2\sin(\signal{\omega}t)\\
&=\mechanical{A}\cos(\signal{\omega}t-\signal{\delta})
=\operatorname{Re}[C\exp(i\signal{\omega}t)].
\end{aligned}
$$

The amplitude triangle on this page interchanges the labels $B_1$ and $B_2$ relative to the adjacent formula. The cosine and sine coefficients follow the definitions in [[#Simple harmonic motion|the section on Simple harmonic motion]].

$$
\begin{aligned}
\energy{U}&=\tfrac12\mechanical{k}\mechanical{A}^2\cos^2(\signal{\omega}t-\signal{\delta}),\\
\mechanical{v}(t)&=-\mechanical{A}\signal{\omega}\sin(\signal{\omega}t-\signal{\delta}),\\
\energy{T}&=\tfrac12\mechanical{m}\mechanical{A}^2\signal{\omega}^2
\sin^2(\signal{\omega}t-\signal{\delta}),\\
\energy{T}+\energy{U}&=\tfrac12\mechanical{k}\mechanical{A}^2.
\end{aligned}
$$

The last line uses $\mechanical{m}\signal{\omega}^2=\mechanical{k}$.

## Related material from the same lecture pages

The lecture pages also contain vector-calculus, electromagnetism, and variational scratch work between the oscillation topics. This material is not necessary for small oscillations. It is collected here so that the main text above reads without interruption. For full treatments, see the vector-calculus, electromagnetism, and variational-calculus notes of the vault.

##### Gradient and coordinate increments

The handwritten date appears to end in 2014, although it falls between the March 2015 lectures. For a scalar function $f$, its Cartesian differential and gradient are

$$
\begin{aligned}
\mathrm df&=\nabla f\cdot\mathrm d\mechanical{\vec r}
=\frac{\partial f}{\partial\mechanical{x}}\,\mathrm d\mechanical{x}
+\frac{\partial f}{\partial\mechanical{y}}\,\mathrm d\mechanical{y}
+\frac{\partial f}{\partial\mechanical{z}}\,\mathrm d\mechanical{z},\\
\nabla f&=\hat x\frac{\partial f}{\partial\mechanical{x}}
+\hat y\frac{\partial f}{\partial\mechanical{y}}
+\hat z\frac{\partial f}{\partial\mechanical{z}}.
\end{aligned}
$$

The notes box the displacement in cylindrical and spherical coordinates. In the cylindrical formula $\theta$ is azimuth. In the spherical formula $\theta$ is polar angle and $\phi$ is azimuth.

$$
\begin{aligned}
\mathrm d\mechanical{\vec r}
&=\mathrm d\mechanical{r}\,\hat r+\mechanical{r}\,\mathrm d\theta\,\hat\theta
+\mathrm d\mechanical{z}\,\hat z
&&\text{(cylindrical)},\\
\mathrm d\mechanical{\vec r}
&=\mathrm d\mechanical{r}\,\hat r+\mechanical{r}\,\mathrm d\theta\,\hat\theta
+\mechanical{r}\sin\theta\,\mathrm d\phi\,\hat\phi
&&\text{(spherical)}.
\end{aligned}
$$

##### Curl in cylindrical coordinates

The page sets up a curl calculation for $\electric{\vec E}=\electric{E}_\rho\hat\rho+\electric{E}_\phi\hat\phi+\electric{E}_z\hat z$. The first row of the proposed determinant contains the cylindrical basis vectors. The second row labels the three directions of differentiation. Unlike the fixed Cartesian basis, the cylindrical basis depends on $\phi$.

$$
\hat\rho=\hat x\cos\phi+\hat y\sin\phi,
\qquad
\hat\phi=-\hat x\sin\phi+\hat y\cos\phi,
\qquad
\frac{\partial\hat\rho}{\partial\phi}=\hat\phi.
$$

The page begins the basis derivative at the last expression. The $\phi$ derivative of a vector field must act on the basis vectors as well as on the components.

##### Expanding the cylindrical basis

For $\vec A=A_\rho\hat\rho+A_\phi\hat\phi+A_z\hat z$, the scratch work rewrites the directional derivative operators in $\nabla\times\vec A$ by substituting $\hat\rho=\hat x\cos\phi+\hat y\sin\phi$ and $\hat\phi=-\hat x\sin\phi+\hat y\cos\phi$. Here the gradient’s directional operators are $\partial_\rho$, $\rho^{-1}\partial_\phi$, and $\partial_z$.

##### Differentiating a vector field in cylindrical coordinates

The notes write the curl as

$$
\nabla\times\vec A
=\hat\rho\times\partial_\rho\vec A
+\frac{\hat\phi}{\rho}\times\partial_\phi\vec A
+\hat z\times\partial_z\vec A.
$$

For derivatives with respect to $\rho$ or $z$, the derivatives of all three basis vectors vanish. Only the components need to be differentiated. The azimuthal basis derivatives are $\partial_\phi\hat\rho=\hat\phi$, $\partial_\phi\hat\phi=-\hat\rho$, and $\partial_\phi\hat z=0$. Hence

$$
\begin{aligned}
\partial_\rho\vec A&=(\partial_\rho A_\rho)\hat\rho
+(\partial_\rho A_\phi)\hat\phi+(\partial_\rho A_z)\hat z,\\
\partial_\phi\vec A&=(\partial_\phi A_\rho-A_\phi)\hat\rho
+(\partial_\phi A_\phi+A_\rho)\hat\phi+(\partial_\phi A_z)\hat z,\\
\partial_z\vec A&=(\partial_z A_\rho)\hat\rho
+(\partial_z A_\phi)\hat\phi+(\partial_z A_z)\hat z.
\end{aligned}
$$

The page stops at the point of taking the cross products. The displayed basis derivatives fix the cosine in the $y$ component of $\hat\phi$, which is written as a sine in one handwritten line.

##### Electric circulation and induced emf

The rectangular-loop sketch marks two points $A$ and $B$ at the gap and indicates electric field directions around the loop. The page records both the zero circulation of an electrostatic field and the relation between circulation and curl.

$$
\oint_{\partial S}\electric{\vec E}\cdot\mathrm d\mechanical{\vec\ell}
=\int_S(\nabla\times\electric{\vec E})\cdot\mathrm d\mechanical{\vec A}.
$$

The integral is zero in electrostatics. For a changing magnetic flux through a fixed loop, the emf magnitude is $\lvert\electric{\mathcal E}\rvert=\lvert\mathrm d\magnetic{\Phi}/\mathrm dt\rvert$. For consistent orientation of the loop and surface, the signed relation is

$$
\oint_{\partial S}\electric{\vec E}\cdot\mathrm d\mechanical{\vec\ell}
=-\frac{\mathrm d\magnetic{\Phi}}{\mathrm dt},
\qquad
\magnetic{\Phi}=\int_S\magnetic{\vec B}\cdot\mathrm d\mechanical{\vec A}.
$$

The last handwritten line drops the minus sign. The page also records Ampère’s law for a steady current, $\oint_{\partial S}\magnetic{\vec B}\cdot\mathrm d\mechanical{\vec\ell}=\magnetic{\mu}_0\electric{I}_{\mathrm{enc}}$.

##### Circular loop and changing flux

The sketches show a coil and a straight conductor with a circular field line. In the calculation alongside them, the flux is $\magnetic{\Phi}=\pi\mechanical{r}^2\magnetic{B}$, corresponding to a uniform changing field normal to a circular loop. With cylindrical symmetry the tangential electric field has constant magnitude around the loop.

$$
2\pi\mechanical{r}\lvert\electric{E}_\phi\rvert
=\pi\mechanical{r}^2\left\lvert\frac{\mathrm d\magnetic{B}}{\mathrm dt}\right\rvert,
\qquad
\lvert\electric{E}_\phi\rvert
=\frac{\mechanical{r}}2\left\lvert\frac{\mathrm d\magnetic{B}}{\mathrm dt}\right\rvert.
$$

The notes give the azimuthal field with a positive sign. For $\hat\phi$ oriented by the right-hand rule about the positive flux normal, the signed component has the minus sign of Faraday’s law.

##### Virtual work and the shortest path

Under the heading “Principle of Virtual Work (D’Alembert’s Principle),” the lecture first reviews Newton’s equations in Cartesian and polar coordinates. The Cartesian components are $\mechanical{F}_x=\mechanical{m}\mechanical{\ddot x}$, $\mechanical{F}_y=\mechanical{m}\mechanical{\ddot y}$, and $\mechanical{F}_z=\mechanical{m}\mechanical{\ddot z}$. The planar polar components are

$$
\mechanical{\vec F}
=\mechanical{m}(\mechanical{\ddot r}-\mechanical{r}\dot\phi^2)\hat r
+\mechanical{m}(\mechanical{r}\ddot\phi+2\mechanical{\dot r}\dot\phi)\hat\phi.
$$

The next example asks why the shortest path between two points is a straight line. The sketch shows a general curve $\mechanical{y}(\mechanical{x})$ between the fixed endpoints. With $\mechanical{y}'=\mathrm d\mechanical{y}/\mathrm d\mechanical{x}$ and increasing $\mechanical{x}$, the length to minimize is

$$
\begin{aligned}
\mathrm d\mechanical{s}&=\sqrt{(\mathrm d\mechanical{x})^2+(\mathrm d\mechanical{y})^2}
=\sqrt{1+(\mechanical{y}')^2}\,\mathrm d\mechanical{x},\\
\mechanical{L}&=\int_1^2\mathrm d\mechanical{s}
=\int_{\mechanical{x}_1}^{\mechanical{x}_2}\sqrt{1+(\mechanical{y}')^2}\,\mathrm d\mechanical{x}.
\end{aligned}
$$

## Source

Kyle Kabasares, *Classical Mechanics (Physics 105, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec r}$, $\mechanical{r}$ | $\unit{m}$ | Position vector and radial distance | The displacement from the origin and its magnitude, or the radial coordinate in the radial potential. |
| $\mechanical{r}$ | $\unit{m}$ | Cylinder radius | Radius of the fixed cylinder under the cube. |
| $\mechanical{r}_0$ | $\unit{m}$ | Equilibrium radius | Radius where the radial potential has its minimum. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$, $\mechanical{x}_0$ | $\unit{m}$ | Cartesian coordinates and displacement | Position components; for the spring, the displacement from equilibrium and its initial value. |
| $\theta$, $\phi$ | $\unit{rad}$ | Angles | Pendulum angle, cube tilt angle, and angular coordinates. |
| $\dot\phi$, $\dot\theta$ | $\unit{rad\,s^{-1}}$ | Angular velocity | Rate of change of the pendulum angle or the cube tilt. |
| $\ddot\phi$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | Second time derivative of the pendulum angle. |
| $\mechanical{\vec F}$, $\mechanical{F}_x$, $\mechanical{F}_{\mathrm{tan}}$ | $\unit{N}$ | Force | A force, its $x$ component, and the tangential component on the pendulum bob. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Mass of the bob, cube, or oscillating body. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration that sets the weight of the body. |
| $t$ | $\unit{s}$ | Time | The time coordinate. |
| $\mechanical{v}$, $\mechanical{v}_0$ | $\unit{m\,s^{-1}}$ | Velocity | Velocity of the oscillator and its initial value. |
| $\energy{T}$ | $\unit{J}$ | Kinetic energy | The energy associated with motion. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | Energy defined from the work of a conservative force. |
| $\energy{E}$ | $\unit{J}$ | Total mechanical energy | The sum of kinetic and potential energy. |
| $\energy{U}_0$ | $\unit{J}$ | Potential energy scale | Multiplier of the dimensionless radial potential. |
| $\mechanical{\ell}$ | $\unit{m}$ | Pendulum length | Distance from the pivot to the bob. |
| $\mechanical{I}$ | $\unit{kg\,m^2}$ | Moment of inertia | Moment of inertia of the bob about the pivot, or of the cube about the contact point. |
| $\mechanical{b}$ | $\unit{m}$ | Cube half-width | Half the length of an edge of the cube. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | Force magnitude per unit extension or compression, or the local curvature of a position potential. |
| $\mechanical{k}_{\theta}$ | $\unit{J\,rad^{-2}}$ | Angular potential curvature | Second derivative of the cube’s potential energy at zero tilt. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Angular frequency of the small oscillation. |
| $\signal{T}$ | $\unit{s}$ | Oscillation period | Time for one complete cycle. |
| $\mechanical{A}$ | $\unit{m}$ | Oscillation amplitude | Peak displacement of the harmonic oscillator. |
| $B_1$, $B_2$ | $\unit{m}$ | Quadrature coefficients | Coefficients of the cosine and sine components of the harmonic oscillator. |
| $\signal{\delta}$ | $\unit{rad}$ | Oscillation phase constant | Phase offset determined by the two coefficients. |
| $C$, $C_1$, $C_2$ | $\unit{m}$ | Complex displacement coefficients | Coefficients of the complex exponentials used to represent a real oscillation. |
| $\mechanical{R}$ | $\unit{m}$ | Radial scale and circle radius | Reference length in the radial potential, and the radius of the rotating arm in the projection picture. |
| $\lambda$ | 1 | Radial potential parameter | Sets the equilibrium radius in multiples of the radial scale. |
| $\mechanical{s}$ | $\unit{m}$ | Path length | Distance measured along a curve. |
| $\mechanical{L}$ | $\unit{m}$ | Path length functional | Total length of a candidate path between two fixed points. |
| $\mathrm d\mechanical{\vec A}$, $\mathrm d\mechanical{\vec\ell}$ | $\unit{m^2}$, $\unit{m}$ | Area and line elements | Directed surface element and directed line element in the circulation integrals. |
| $\electric{\vec E}$, $\electric{E}_\phi$ | $\unit{V\,m^{-1}}$ | Electric field | Field whose circulation gives the signed emf, and its azimuthal component. |
| $\electric{\mathcal E}$ | $\unit{V}$ | Induced emf | Electric-field circulation around the closed loop. |
| $\magnetic{\vec B}$, $\magnetic{B}$ | $\unit{T}$ | Magnetic flux density | Field integrated over the loop surface to find the magnetic flux. |
| $\magnetic{\Phi}$ | $\unit{Wb}$ | Magnetic flux | Integral of the normal magnetic field over a surface. |
| $\magnetic{\mu}_0$ | $\unit{N\,A^{-2}}$ | Vacuum permeability | Coefficient in Ampère’s law. |
| $\electric{I}_{\mathrm{enc}}$ | $\unit{A}$ | Enclosed current | Net steady current through the surface. |

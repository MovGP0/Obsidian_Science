---
title: "Mechanical oscillation and traveling-wave problems"
---

> [!TLDR]
> A restoring force proportional to displacement gives simple harmonic motion with $\signal{\omega}=\sqrt{\mechanical{k}/\mechanical{m}}$, and damping makes its amplitude decay exponentially. The note then describes traveling waves, their speed and intensity, and the acoustic Doppler shift.

## Worked lecture material

The main part of this note starts with oscillations and continues with waves. Two exam-review items from the same lecture, on pulley torque and on the center of mass of a rod, are at the end of the note.

##### Oscillatory motion

Periodic motion repeats its features. The waveform can have a shape other than a sine or cosine. The period $\signal{T}$ is the time for one oscillation and the frequency $\signal{f}=1/\signal{T}$ is the number of oscillations per second. Frequency is measured in hertz, $\unit{Hz}=\unit{s^{-1}}$. The amplitude $\mechanical{A}$ measures the maximum deviation of the plotted quantity from its central value. The plotted quantity may be position, velocity, or acceleration.

![[Kyle Kabasares - Newtonian Mechanics - Period and Amplitude of an Oscillation.png|**Fig. 185** A repeating waveform marked with amplitude and period.]]

Human hearing covers about $20$–$20{,}000\,\unit{Hz}$. The longest audible period is $1/(20\,\unit{Hz})=5\times10^{-2}\,\unit{s}$, and the shortest is $1/(20{,}000\,\unit{Hz})=5\times10^{-5}\,\unit{s}$.

##### Simple harmonic motion

A restoring force proportional to displacement from equilibrium gives simple harmonic motion. Hooke's law, $\mechanical{F}=-\mechanical{k}\mechanical{x}$, is an example.

##### Mass–spring differential equation

Attach a spring to a block on a frictionless surface and let it oscillate.

![[Kyle Kabasares - Newtonian Mechanics - Horizontal Mass Spring Oscillator.png|**Fig. 186** A block oscillates horizontally on a spring.]]

Hooke's law gives $\mechanical{F}=-\mechanical{k}\mechanical{x}$ and Newton's second law gives $\mechanical{F}=\mechanical{m}\mechanical{a}$. Since $\mechanical{a}=\mathrm{d}\mechanical{v}/\mathrm{d}t=\mathrm{d}^2\mechanical{x}/\mathrm{d}t^2$,

$$
\mechanical{m}\frac{\mathrm{d}^2\mechanical{x}}{\mathrm{d}t^2}+\mechanical{k}\mechanical{x}=0.
$$

An algebraic equation such as $x^2-x=0$ has the numbers $0$ and $1$ as solutions. The differential equation instead determines a function $\mechanical{x}(t)$ that gives the block's displacement from equilibrium at any time. Try $\mechanical{x}=\mechanical{A}\cos(\signal{\omega}t)$, with amplitude $\mechanical{A}$ and angular frequency $\signal{\omega}$. Then

$$
\frac{\mathrm{d}\mechanical{x}}{\mathrm{d}t}=-\signal{\omega}\mechanical{A}\sin(\signal{\omega}t),
\qquad
\frac{\mathrm{d}^2\mechanical{x}}{\mathrm{d}t^2}=-\signal{\omega}^2\mechanical{A}\cos(\signal{\omega}t).
$$

Substitution gives $(\mechanical{k}-\mechanical{m}\signal{\omega}^2)\mechanical{A}\cos(\signal{\omega}t)=0$. The cosine vanishes only at some times, such as $\signal{\omega}t=\pi/2$ and $3\pi/2$. For a nonzero-amplitude solution at all times, set $\mechanical{k}-\mechanical{m}\signal{\omega}^2=0$.

$$
\signal{\omega}=\sqrt{\frac{\mechanical{k}}{\mechanical{m}}},\qquad
\signal{T}=\frac{2\pi}{\signal{\omega}}=\frac1{\signal{f}}=2\pi\sqrt{\frac{\mechanical{m}}{\mechanical{k}}}.
$$

The result makes physical sense. A stiffer spring (larger $\mechanical{k}$) pulls back harder and makes the oscillation faster. A heavier block (larger $\mechanical{m}$) responds more slowly and makes it slower. The ideal linear spring's period is independent of amplitude. Many systems obey $\mechanical{F}=-\mechanical{k}\mechanical{x}$ only approximately at small amplitudes. Sine and cosine with any phase also solve the equation.

##### Phase of simple harmonic motion

The expression $\mechanical{x}=\mechanical{A}\cos(\signal{\omega}t\pm\signal{\phi})$ also solves the oscillator equation. The phase constant is measured in radians. A negative phase in the cosine argument shifts the graph to the right.

![[Kyle Kabasares - Newtonian Mechanics - Phase Shift of a Cosine.png|**Fig. 187** Two cosine curves with different phase constants.]]

##### Velocity and acceleration

For $\mechanical{x}=\mechanical{A}\cos(\signal{\omega}t)$,

$$
\mechanical{v}=\frac{\mathrm{d}\mechanical{x}}{\mathrm{d}t}=-\signal{\omega}\mechanical{A}\sin(\signal{\omega}t),
\qquad
\mechanical{a}=\frac{\mathrm{d}^2\mechanical{x}}{\mathrm{d}t^2}=-\signal{\omega}^2\mechanical{A}\cos(\signal{\omega}t)=-\signal{\omega}^2\mechanical{x}.
$$

At equilibrium $\mechanical{a}=0$ and the speed has its maximum $\signal{\omega}\mechanical{A}$. At either turning point $\mechanical{v}=0$ and the acceleration magnitude has its maximum $\signal{\omega}^2\mechanical{A}$. The velocity leads the position by a quarter period, and the acceleration is always opposite to the displacement. A phase-shifted position graph with positive initial slope has positive initial velocity.

```graph
bounds: [-0.18, 1.55, 2.12, -1.4]
height: 340
width: 660
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: ['f:cos(2*PI*x)', 0, 2], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: ['f:-sin(2*PI*x)', 0, 2], att: {fixed: true, strokeColor: '#16a34a', strokeWidth: 3}},
  {type: functiongraph, def: ['f:-cos(2*PI*x)', 0, 2], att: {fixed: true, dash: 2, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[0.25, -1.15], [0.25, 1.15]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 1, strokeColor: '#9ca3af', strokeWidth: 1}},
  {type: line, def: [[0.5, -1.15], [0.5, 1.15]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 1, strokeColor: '#9ca3af', strokeWidth: 1}},
  {type: text, def: [0.02, 1.38, 'x / A'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [0.4, 1.38, 'v / (ωA)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#16a34a'}},
  {type: text, def: [0.9, 1.38, 'a / (ω²A)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [0.25, -1.27, 'equilibrium'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'middle', strokeColor: '#6b7280'}},
  {type: text, def: [0.5, 1.22, 'turning point'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'middle', strokeColor: '#6b7280'}},
  {type: text, def: [2.1, -0.32, 't / T'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 188** Normalized displacement, velocity, and acceleration of $\mechanical{x}=\mechanical{A}\cos(\signal{\omega}t)$ over two periods. At equilibrium ($t=\signal{T}/4$) the speed is largest and the acceleration is zero. At a turning point ($t=\signal{T}/2$) the velocity is zero and the acceleration is largest, opposite to the displacement.

##### Torsional oscillation

The rotational counterpart of Hooke's law is $\mechanical{\tau}=-\mechanical{\kappa}\mechanical{\theta}$, with $\mechanical{\kappa}$ the torsion constant. Since $\mechanical{\tau}=\mechanical{I}\mechanical{\alpha}$,

$$
\mechanical{I}\frac{\mathrm{d}^2\mechanical{\theta}}{\mathrm{d}t^2}=-\mechanical{\kappa}\mechanical{\theta},
\qquad
\signal{\omega}=\sqrt{\frac{\mechanical{\kappa}}{\mechanical{I}}},
\qquad
\mechanical{\theta}=\mechanical{\theta}_0\cos(\signal{\omega}t).
$$

This is the mass–spring equation with $\mechanical{m}\to\mechanical{I}$ and $\mechanical{k}\to\mechanical{\kappa}$.

![[Kyle Kabasares - Newtonian Mechanics - Torsional Oscillator Sketch.png|**Fig. 189** Angular displacement of a suspended disk.]]

##### Physical pendulum

Any rigid body that swings about a pivot can act as a physical pendulum. Let $\mechanical{L}$ be the distance from the pivot to the center of mass. The pivot force has zero moment arm and gravity provides the restoring torque.

![[Kyle Kabasares - Newtonian Mechanics - Physical Pendulum and Gravity Torque.png|**Fig. 190** Pivot, center of mass, and the component of weight that contributes torque.]]

$$
\mechanical{\tau}=-\mechanical{m}\mechanical{g}\mechanical{L}\sin\mechanical{\theta}=\mechanical{I}\mechanical{\alpha},
\qquad
\mechanical{I}\frac{\mathrm{d}^2\mechanical{\theta}}{\mathrm{d}t^2}=-\mechanical{m}\mechanical{g}\mechanical{L}\sin\mechanical{\theta}.
$$

The Taylor expansion is $\sin\mechanical{\theta}=\mechanical{\theta}-\mechanical{\theta}^3/3!+\cdots$. For small angles in radians, $\sin\mechanical{\theta}\approx\mechanical{\theta}\approx\tan\mechanical{\theta}$. At $\mechanical{\theta}=0.2\,\unit{rad}$ (about $11^\circ$), the error of $\sin\mechanical{\theta}\approx\mechanical{\theta}$ is less than $1\,\%$. The approximate equation is $\mechanical{I}\ddot{\mechanical{\theta}}=-\mechanical{m}\mechanical{g}\mechanical{L}\mechanical{\theta}$, so $\mechanical{\theta}=\mechanical{\theta}_0\cos(\signal{\omega}t)$ for release from rest, with $\signal{\omega}=\sqrt{\mechanical{m}\mechanical{g}\mechanical{L}/\mechanical{I}}$ and $\mechanical{I}$ taken about the pivot.

##### Solid sphere as a pendulum

A sphere of mass $\mechanical{M}$ and radius $\mechanical{R}$ swings with its center at distance $\mechanical{L}$ from the pivot. Assume $\mechanical{R}=\mechanical{L}/2$.

![[Kyle Kabasares - Newtonian Mechanics - Solid Sphere on a Pendulum Arm.png|**Fig. 191** The sphere's center lies a distance L from the pivot.]]

$$
\mechanical{I}=\mechanical{I}_{\mathrm{CM}}+\mechanical{M}\mechanical{L}^2=\tfrac25\mechanical{M}(\mechanical{L}/2)^2+\mechanical{M}\mechanical{L}^2=\tfrac{11}{10}\mechanical{M}\mechanical{L}^2.
$$

$$
\signal{\omega}=\sqrt{\frac{10\mechanical{g}}{11\mechanical{L}}},\qquad
\signal{T}_{\mathrm{sphere}}=2\pi\sqrt{\frac{11\mechanical{L}}{10\mechanical{g}}},
\qquad
\signal{T}_{\mathrm{point}}=2\pi\sqrt{\frac{\mechanical{L}}{\mechanical{g}}}.
$$

The sphere's period is longer by the factor $\sqrt{1.1}\approx1.05$. The extra rotational inertia of the extended body about its own center makes it swing more slowly than a point mass at the same distance.

##### Energy of a mass–spring oscillator

Use $\mechanical{x}=\mechanical{A}\cos(\signal{\omega}t)$, $\mechanical{v}=-\signal{\omega}\mechanical{A}\sin(\signal{\omega}t)$, and $\signal{\omega}^2=\mechanical{k}/\mechanical{m}$.

$$
\begin{aligned}
\energy{U}&=\tfrac12\mechanical{k}\mechanical{x}^2=\tfrac12\mechanical{k}\mechanical{A}^2\cos^2(\signal{\omega}t),\\
\energy{K}&=\tfrac12\mechanical{m}\mechanical{v}^2=\tfrac12\mechanical{m}\signal{\omega}^2\mechanical{A}^2\sin^2(\signal{\omega}t)=\tfrac12\mechanical{k}\mechanical{A}^2\sin^2(\signal{\omega}t),\\
\energy{E}_{\mathrm{tot}}&=\energy{K}+\energy{U}=\tfrac12\mechanical{k}\mechanical{A}^2=\mathrm{constant}.
\end{aligned}
$$

Energy moves back and forth between the spring and the block, but the sum stays constant. At displacement $\mechanical{x}$, $\tfrac12\mechanical{m}\mechanical{v}^2+\tfrac12\mechanical{k}\mechanical{x}^2=\tfrac12\mechanical{k}\mechanical{A}^2$. The signed velocity is

$$
\mechanical{v}=\pm\sqrt{\frac{\mechanical{k}}{\mechanical{m}}(\mechanical{A}^2-\mechanical{x}^2)}
=\pm\signal{\omega}\sqrt{\mechanical{A}^2-\mechanical{x}^2}.
$$

Give the block initial velocity $\mechanical{v}_i$ at the spring's equilibrium position and find the amplitude. The initial energy is entirely kinetic, $\energy{E}_{\mathrm{tot}}=\tfrac12\mechanical{m}\mechanical{v}_i^2$. At the turning point it is entirely elastic, $\tfrac12\mechanical{k}\mechanical{A}^2$. Equate the two:

$$
\mechanical{A}=\mechanical{v}_i\sqrt{\frac{\mechanical{m}}{\mechanical{k}}}=\frac{\mechanical{v}_i}{\signal{\omega}}.
$$

This agrees with the maximum speed $\signal{\omega}\mechanical{A}$ found above.

![[Kyle Kabasares - Newtonian Mechanics - Initial Velocity at Spring Equilibrium.png|**Fig. 192** The block receives a rightward initial velocity at equilibrium.]]

##### Vertical simple harmonic oscillator

Gently lower a mass onto a hanging spring. The equilibrium shifts downward by $\mechanical{d}$. At the new equilibrium the spring force balances the weight, $\mechanical{k}\mechanical{d}=\mechanical{m}\mechanical{g}$, so

$$
\mechanical{d}=\frac{\mechanical{m}\mechanical{g}}{\mechanical{k}}.
$$

Measure the displacement $\mechanical{y}$ from this new equilibrium. The net force is $-\mechanical{k}(\mechanical{d}+\mechanical{y})+\mechanical{m}\mechanical{g}=-\mechanical{k}\mechanical{y}$, because gravity cancels the constant part of the spring force. Thus the vertical system has the same frequency $\sqrt{\mechanical{k}/\mechanical{m}}$ as the horizontal system with the same mass and spring constant.

![[Kyle Kabasares - Newtonian Mechanics - Shifted Equilibrium of Vertical Spring.png|**Fig. 193** Unloaded spring and loaded spring with equilibrium shifted downward.]]

##### Damped harmonic motion

Include a resistive force proportional to velocity, $\mechanical{F}_d=-\mechanical{b}\mechanical{v}$, where $\mechanical{b}$ is the damping coefficient and the minus sign indicates opposition to motion.

$$
\mechanical{m}\ddot{\mechanical{x}}=-\mechanical{k}\mechanical{x}\quad\text{without damping},
\qquad
\mechanical{m}\ddot{\mechanical{x}}=-\mechanical{k}\mechanical{x}-\mechanical{b}\dot{\mechanical{x}}\quad\text{with damping}.
$$

For an underdamped oscillator, one solution is $\mechanical{x}=\mechanical{A}e^{-\mechanical{b}t/(2\mechanical{m})}\cos(\signal{\omega}_d t)$, with the damped angular frequency

$$
\signal{\omega}_d=\sqrt{\frac{\mechanical{k}}{\mechanical{m}}-\frac{\mechanical{b}^2}{4\mechanical{m}^2}}.
$$

The exponential is the envelope factor, and $\mechanical{A}$ is the envelope amplitude at $t=0$.

![[Kyle Kabasares - Newtonian Mechanics - Three Damping Regimes.png|**Fig. 194** Underdamped (a), critically damped (b), and overdamped (c) responses.]]

For weak damping, the damped angular frequency, frequency, and period are close to the undamped values, and the amplitude decreases exponentially. The regime boundaries follow from the sign of $\mechanical{b}^2-4\mechanical{m}\mechanical{k}$, which is the sign of the expression under the root in $\signal{\omega}_d$:

- $\mechanical{b}^2<4\mechanical{m}\mechanical{k}$: underdamped. The mass oscillates inside a decaying envelope.
- $\mechanical{b}^2=4\mechanical{m}\mechanical{k}$: critically damped. The mass returns to equilibrium in the shortest time without overshoot.
- $\mechanical{b}^2>4\mechanical{m}\mechanical{k}$: overdamped. The mass creeps back slowly without oscillation.

The damping ratio $\zeta=\mechanical{b}/(2\sqrt{\mechanical{m}\mechanical{k}})$ combines these cases into one number: $\zeta<1$, $\zeta=1$, and $\zeta>1$. Fig. 194a shows the three cases for a release from rest.

```graph
bounds: [-1.3, 1.25, 20.8, -0.95]
height: 360
width: 660
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: ['f:exp(-0.1*x)', 0, 20], att: {fixed: true, dash: 2, strokeColor: '#93c5fd', strokeWidth: 2}},
  {type: functiongraph, def: ['f:-exp(-0.1*x)', 0, 20], att: {fixed: true, dash: 2, strokeColor: '#93c5fd', strokeWidth: 2}},
  {type: functiongraph, def: ['f:exp(-0.1*x)*(cos(0.99499*x)+0.100504*sin(0.99499*x))', 0, 20], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: ['f:(1+x)*exp(-x)', 0, 20], att: {fixed: true, strokeColor: '#16a34a', strokeWidth: 3}},
  {type: functiongraph, def: ['f:1.07735*exp(-0.26795*x)-0.07735*exp(-3.73205*x)', 0, 20], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[10, 0], [10, 0.3679]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 1, strokeColor: '#6b7280', strokeWidth: 1}},
  {type: point, def: [10, 0.3679], att: {size: 3, fixed: true, withLabel: false, fillColor: '#1d4ed8', strokeColor: '#1d4ed8'}},
  {type: text, def: [10.3, 0.47, 'envelope = 1/e at t = 2m/b'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#1d4ed8'}},
  {type: text, def: [13, 1.12, 'ζ = 0.1 (underdamped)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [13, 0.98, 'ζ = 1 (critical)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#16a34a'}},
  {type: text, def: [13, 0.84, 'ζ = 2 (overdamped)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [20.6, -0.22, 'ω₀t'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-1.1, 1.15, 'x / x(0)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 194a** Release from rest, $\mechanical{x}(0)=1$ and $\dot{\mechanical{x}}(0)=0$, for damping ratios $\zeta=0.1$, $1$, and $2$, with time in units of $1/\signal{\omega}_0=\sqrt{\mechanical{m}/\mechanical{k}}$. The dashed curves are the envelope $\pm\mathrm{e}^{-\mechanical{b}t/(2\mechanical{m})}$ of the underdamped case, which falls to $1/\mathrm{e}$ at $t=2\mechanical{m}/\mechanical{b}$. The critically damped curve returns fastest without crossing zero, and the overdamped curve creeps back slowly.

##### Time for the amplitude to reach 37 percent

Use the envelope to find when the amplitude is $1/e\approx0.37$ of its original value:

$$
\mechanical{A}e^{-\mechanical{b}t/(2\mechanical{m})}=\frac{\mechanical{A}}{e},\qquad
\frac{\mechanical{b}t}{2\mechanical{m}}=1,\qquad t=\frac{2\mechanical{m}}{\mechanical{b}}.
$$

Weaker damping (smaller $\mechanical{b}$) or a heavier mass gives a longer decay time.

##### Wave motion

The amplitude is $\mechanical{A}$, the wavelength $\signal{\lambda}$ is the distance between successive points in the same phase, and $\mechanical{v}$ is the propagation speed. Water, sound, and light are examples of traveling waves. A wave carries energy from place to place, but the medium itself only oscillates about its equilibrium.

![[Kyle Kabasares - Newtonian Mechanics - Wavelength and Amplitude.png|**Fig. 195** One full wavelength marked on the waveform.]]

Transverse waves include light and waves on a string. Longitudinal waves include sound and compression waves on a spring. Their maxima and minima in density are compressions and rarefactions. Water surface waves have both transverse and longitudinal motion. The sketch uses "node" for a zero crossing and "antinode" for an extremum. Strictly, these terms describe fixed locations in a standing wave, not points on a traveling wave.

![[Kyle Kabasares - Newtonian Mechanics - Transverse and Longitudinal Waves.png|**Fig. 196** Transverse wave profile and longitudinal compressions and rarefactions.]]

##### One-dimensional traveling waves

At constant speed $\mechanical{v}$, a pulse moves a distance $\mechanical{v}t$ in time $t$ without a change of shape.

![[Kyle Kabasares - Newtonian Mechanics - Traveling Pulse at Two Times.png|**Fig. 197** The pulse at zero time and after moving to the right.]]

$$
\frac{\partial^2 \mechanical{y}}{\partial \mechanical{x}^2}=\frac1{\mechanical{v}^2}\frac{\partial^2 \mechanical{y}}{\partial t^2}.
$$

The right-moving and left-moving forms are $\mechanical{y}=f(\mechanical{x}-\mechanical{v}t)$ and $\mechanical{y}=f(\mechanical{x}+\mechanical{v}t)$, respectively. To see why $f(\mechanical{x}-\mechanical{v}t)$ moves to the right, follow one feature of the pulse: it keeps the same argument, so $\mechanical{x}-\mechanical{v}t$ is constant and $\mechanical{x}$ increases at the rate $\mechanical{v}$. The wave equation is linear, so a sum of one wave of each form is also a solution. Two pulses moving in opposite directions pass through each other and continue unchanged.

##### Speed of a wave on a string

For tension $\mechanical{F}$ and linear mass density $\mechanical{\mu}$, $\mechanical{v}=\sqrt{\mechanical{F}/\mechanical{\mu}}$. A larger tension gives a stronger restoring force, and a larger density gives more inertia. A $10\,\unit{kg}$ mass hangs from a $1\,\unit{m}$ rope of mass $0.2\,\unit{kg}$. Pluck the rope. Using $\mechanical{\mu}=0.2\,\unit{kg\,m^{-1}}$ and approximating $\mechanical{F}$ by the weight of the hanging mass gives

$$
\mechanical{v}=\sqrt{\frac{\mechanical{m}\mechanical{g}}{\mechanical{\mu}}}=\sqrt{\frac{(10\,\unit{kg})(9.8\,\unit{m\,s^{-2}})}{0.2\,\unit{kg\,m^{-1}}}}\approx22\,\unit{m\,s^{-1}}.
$$

The approximation neglects the rope's own weight, which adds up to $2\,\%$ to the tension near the top.

##### Traveling waves

The speed is $\mechanical{v}=\signal{f}\signal{\lambda}$: in one period the wave moves one wavelength. Wavelength is measured in meters and frequency in hertz. For a sinusoidal wave,

$$
\mechanical{y}(\mechanical{x},t)=\mechanical{A}\cos(\signal{k}\mechanical{x}\pm\signal{\omega}t),\qquad
\signal{k}=\frac{2\pi}{\signal{\lambda}},\qquad \mechanical{v}=\frac{\signal{\omega}}{\signal{k}}.
$$

Here $\signal{k}$ is the wave number in $\unit{rad\,m^{-1}}$ and $\signal{\omega}$ is the angular frequency. The minus sign gives a wave that moves toward $+\mechanical{x}$.

Three ocean wave crests span $17\,\unit{s}$ from first to third, and the distance between crests is about $20\,\unit{m}$. Two periods fit in the interval, so $\signal{T}=8.5\,\unit{s}$, $\signal{f}\approx0.118\,\unit{Hz}$, and $\mechanical{v}=\signal{f}\signal{\lambda}\approx2.35\,\unit{m\,s^{-1}}$.

![[Kyle Kabasares - Newtonian Mechanics - Three Ocean Wave Crests.png|**Fig. 198** The time between the first and third crests spans two periods.]]

For $\mechanical{A}=0.75\,\unit{m}$, $\signal{k}=2\pi/(20\,\unit{m})\approx0.314\,\unit{rad\,m^{-1}}$ and $\signal{\omega}=2\pi\signal{f}\approx0.74\,\unit{rad\,s^{-1}}$. For rightward propagation, $\mechanical{y}=0.75\cos(0.314\mechanical{x}-0.74t)$ with values in SI units.

##### Intensity of spherical waves

A source that radiates sound or light uniformly in all directions spreads its power $\energy{P}$ over a sphere of area $4\pi\mechanical{r}^2$. Without absorption, the intensity is

$$
\signal{I}=\frac{\energy{P}}{4\pi\mechanical{r}^2}.
$$

Intensity is measured in watts per square meter. It follows an inverse-square law: at twice the distance, the intensity is one quarter.

##### Doppler shift

A moving sound source such as a fire truck can be heard at a shifted frequency. The emitted frequency is $\signal{f}$ and the observed frequency is $\signal{f}'$.

$$
\signal{f}'=\signal{f}\frac{\mechanical{v}\pm\mechanical{v}_o}{\mechanical{v}\mp\mechanical{v}_s}.
$$

Here $\mechanical{v}$ is the sound speed, taken as $343\,\unit{m\,s^{-1}}$, and $\mechanical{v}_o,\mechanical{v}_s$ are observer and source speeds relative to the medium. Choose the numerator plus sign when the observer moves toward the source and the denominator minus sign when the source moves toward the observer.

The two speeds enter in different ways. A moving source changes the spacing of the crests in the air: ahead of it the wavelength is $(\mechanical{v}-\mechanical{v}_s)/\signal{f}$, and behind it the wavelength is $(\mechanical{v}+\mechanical{v}_s)/\signal{f}$. A moving observer does not change the wavelength. It changes the rate at which it meets the crests. For example, a source at $\mechanical{v}_s=0.5\mechanical{v}$ that approaches a fixed listener doubles the frequency, while the same source that recedes lowers it to $2/3$ of $\signal{f}$.

![[Kyle Kabasares - Newtonian Mechanics - Stationary and Moving Sound Source.png|**Fig. 199** Waves arriving at an observer from stationary and approaching sources.]]

```manim
const { Circle, Dot, Line, Text, ValueTracker, FadeIn, linear } = manim;

// Two sources emit one front per period P; fronts expand at speed v from their emission points.
const v = 0.6, P = 1.0, Tend = 5.0, y0 = -0.4;
const panels = [
  { vs: 0.0, cx: -3.6, x0: 0.0, color: '#38bdf8', title: 'source at rest' },
  { vs: 0.5, cx: 3.6, x0: -0.3, color: '#f59e0b', title: 'source moving right, vₛ = 0.5 v' },
];
const T = new ValueTracker(0);
const lbl = (txt, p, size, color) => new Text({ text: txt, fontSize: size, color: color }).moveTo(p);

const fixedParts = [];
panels.forEach((q) => {
  fixedParts.push(lbl(q.title, [q.cx, 3.35, 0], 24, q.color));
  fixedParts.push(new Line({ start: [q.cx - 3.2, y0, 0], end: [q.cx + 3.2, y0, 0], color: '#555555', strokeWidth: 1 }));
});

let parts = [];
const redraw = () => {
  const t = T.getValue();
  if (parts.length) scene.remove(...parts);
  parts = [];
  panels.forEach((q) => {
    const u = q.vs * v;
    for (let k = 0; k * P <= t + 1e-9; k++) {
      const tk = k * P, r = v * (t - tk);
      if (r < 0.02) continue;
      parts.push(new Circle({ radius: r, color: q.color, strokeWidth: 2, fillOpacity: 0 }).moveTo([q.cx + q.x0 + u * tk, y0, 0]));
    }
    parts.push(new Dot({ point: [q.cx + q.x0 + u * t, y0, 0], color: '#ffffff', radius: 0.08 }));
  });
  scene.add(...parts);
};
const driver = new Dot({ point: [0, 0, 0], radius: 0.01, color: '#000000' });
driver.addUpdater(() => redraw());

await scene.play(...fixedParts.map((m) => new FadeIn(m)));
scene.add(driver);
await scene.play(T.animateTo(Tend, { duration: 9, rateFunc: linear }));
driver.clearUpdaters();
redraw();

// Mark one wavelength (between fronts 3 and 4) ahead of and behind each source.
const front = (q, k, side) => q.cx + q.x0 + q.vs * v * k * P + side * v * (Tend - k * P);
const seg = (q, side) => new Line({ start: [front(q, 3, side), y0 + 0.25, 0], end: [front(q, 4, side), y0 + 0.25, 0], color: '#ffffff', strokeWidth: 6 });
const qr = panels[0], qm = panels[1];
const marks = [
  seg(qm, 1), seg(qm, -1), seg(qr, 1), seg(qr, -1),
  lbl('ahead: λ = (v − vₛ)T, shorter', [qm.cx, -3.25, 0], 20, '#ffffff'),
  lbl('behind: λ = (v + vₛ)T, longer', [qm.cx, -3.65, 0], 20, '#ffffff'),
  lbl('λ = vT in every direction', [qr.cx, -3.45, 0], 20, '#ffffff'),
];
await scene.play(...marks.map((m) => new FadeIn(m)));
await scene.wait(1.5);
```

**Fig. 199a** Wavefronts from a source at rest (left) and from a source that moves to the right at half the wave speed (right). The moving source emits each front from a point farther to the right, so the fronts are closer together ahead of it and farther apart behind it. A listener ahead hears a higher frequency, and a listener behind hears a lower one.

## Exam-review items from the same lecture

These two items come from the exam review at the start of the lecture. They belong to rotational dynamics and to integration over a mass distribution, not to oscillations.

**Pulley torque.** For the solid disk pulley, $\mechanical{\tau}_{\mathrm{net}}=\mechanical{R}\mechanical{T}_1-\mechanical{R}\mechanical{T}_2=-\mechanical{I}\mechanical{\alpha}$. Since $\mechanical{I}=\tfrac12\mechanical{M}\mechanical{R}^2$ and $\mechanical{\alpha}=\mechanical{a}/\mechanical{R}$,

$$
\mechanical{R}\mechanical{T}_1-\mechanical{R}\mechanical{T}_2=-\left(\tfrac12\mechanical{M}\mechanical{R}^2\right)\frac{\mechanical{a}}{\mechanical{R}},
\qquad
\mechanical{T}_2-\mechanical{T}_1=\tfrac12\mechanical{M}\mechanical{a}.
$$

A massive pulley needs different tensions on its two sides to give it angular acceleration. For a massless pulley, the two tensions are equal.

![[Kyle Kabasares - Newtonian Mechanics - Exam Review Pulley Torque.png|**Fig. 200** The tensions, weight, and reaction on the pulley.]]

**Center of mass of a rod.** Find the center of mass of a rod with linear density $\mechanical{\lambda}=\mathrm{d}\mechanical{m}/\mathrm{d}\mechanical{x}=\mechanical{c}\mechanical{x}^2$ from $0$ to $\mechanical{L}$. The page also recalls $\mechanical{I}=\int \mechanical{r}^2\,\mathrm{d}\mechanical{m}$, which becomes $\int \mechanical{x}^2\,\mathrm{d}\mechanical{m}$ for this rod about its end.

![[Kyle Kabasares - Newtonian Mechanics - Rod with Quadratic Density.png|**Fig. 201** A mass element at distance x from the end.]]

$$
\mechanical{x}_{\mathrm{CM}}=\frac{\mechanical{c}}{\mechanical{M}}\int_0^{\mechanical{L}} \mechanical{x}^3\,\mathrm{d}\mechanical{x}=\frac{\mechanical{c}\mechanical{L}^4}{4\mechanical{M}},
\qquad
\mechanical{M}=\mechanical{c}\int_0^{\mechanical{L}} \mechanical{x}^2\,\mathrm{d}\mechanical{x}=\frac{\mechanical{c}\mechanical{L}^3}{3}.
$$

Substitute the mass to get $\mechanical{x}_{\mathrm{CM}}=3\mechanical{L}/4$. The center of mass is beyond the midpoint, because the density increases toward the far end.

## Source

Kyle Kabasares, *Newtonian Mechanics (Physics 8, UC Merced 2013)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{x}$ | $\unit{m}$ | Displacement or position | The displacement from equilibrium, or the position along the rod or the wave axis. |
| $\mechanical{x}_{\mathrm{CM}}$ | $\unit{m}$ | Center of mass | The center-of-mass position of the rod. |
| $\mechanical{y}$ | $\unit{m}$ | Displacement | The transverse displacement of the wave, or the displacement of the vertical spring from its loaded equilibrium. |
| $\mechanical{v}$, $\mechanical{v}_i$ | $\unit{m\,s^{-1}}$ | Velocity | The velocity of the oscillating block, or its initial velocity at equilibrium. |
| $\mechanical{v}$ | $\unit{m\,s^{-1}}$ | Wave speed | The propagation speed of a wave or of sound. |
| $\mechanical{v}_o$, $\mechanical{v}_s$ | $\unit{m\,s^{-1}}$ | Observer and source speeds | The speeds of the observer and the source relative to the medium. |
| $\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Acceleration | The acceleration of the block or of the hanging mass. |
| $\mechanical{m}$, $\mechanical{M}$ | $\unit{kg}$ | Mass | The mass of the block, the rod, the pulley, or the pendulum body. |
| $\mechanical{k}$ | $\unit{N\,m^{-1}}$ | Spring constant | The stiffness of the spring. |
| $\signal{k}$ | $\unit{rad\,m^{-1}}$ | Wave number | The phase change per unit length, equal to $2\pi/\signal{\lambda}$. |
| $\mechanical{\kappa}$ | $\unit{N\,m\,rad^{-1}}$ | Torsion constant | The restoring torque per unit angular displacement. |
| $\signal{\omega}$, $\signal{\omega}_0$, $\signal{\omega}_d$ | $\unit{rad\,s^{-1}}$ | Angular frequency | The angular frequency of the oscillation or wave, the undamped value $\sqrt{\mechanical{k}/\mechanical{m}}$, and the damped value. |
| $\zeta$ | 1 | Damping ratio | The ratio $\mechanical{b}/(2\sqrt{\mechanical{m}\mechanical{k}})$ that separates the damping regimes. |
| $\signal{f}$, $\signal{f}'$ | $\unit{Hz}$ | Frequency | The number of oscillations per second, or the emitted and observed sound frequencies. |
| $\signal{T}$, $\signal{T}_{\mathrm{sphere}}$, $\signal{T}_{\mathrm{point}}$ | $\unit{s}$ | Period | The time for one oscillation. |
| $\mechanical{T}_1$, $\mechanical{T}_2$ | $\unit{N}$ | Rope tensions | The tensions on the two sides of the pulley. |
| $\mechanical{A}$ | $\unit{m}$ | Amplitude | The maximum displacement of the oscillation or wave. |
| $\mechanical{\theta}_0$ | $\unit{rad}$ | Angular amplitude | The maximum angle of the torsional oscillator or pendulum. |
| $\signal{\phi}$ | $\unit{rad}$ | Phase constant | The phase of the oscillation at $t=0$. |
| $\mechanical{b}$ | $\unit{kg\,s^{-1}}$ | Damping coefficient | The ratio of the drag force to the velocity. |
| $\mechanical{c}$ | $\unit{kg\,m^{-3}}$ | Density coefficient | The coefficient in the rod density $\mechanical{c}\mechanical{x}^2$. |
| $\mechanical{\lambda}$ | $\unit{kg\,m^{-1}}$ | Rod linear density | The mass per unit length of the rod. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | The distance between successive points in the same phase. |
| $\mechanical{\mu}$ | $\unit{kg\,m^{-1}}$ | Linear mass density | The mass per unit length of the rope. |
| $\mechanical{F}$, $\mechanical{F}_d$ | $\unit{N}$ | Force | The spring force, the rope tension, or the damping force. |
| $\mechanical{L}$ | $\unit{m}$ | Length | The rod length, or the distance from the pivot to the center of mass. |
| $\mechanical{R}$ | $\unit{m}$ | Radius | The radius of the pulley or of the sphere. |
| $\mechanical{r}$ | $\unit{m}$ | Distance | The distance from a rotation axis, or from the point source. |
| $\mechanical{d}$ | $\unit{m}$ | Equilibrium shift | The downward shift of the equilibrium of the vertical spring. |
| $\mechanical{I}$, $\mechanical{I}_{\mathrm{CM}}$ | $\unit{kg\,m^2}$ | Moment of inertia | The rotational inertia about the pivot or about the center of mass. |
| $\mechanical{\tau}$, $\mechanical{\tau}_{\mathrm{net}}$ | $\unit{N\,m}$ | Torque | The restoring torque or the net torque on the pulley. |
| $\mechanical{\theta}$ | $\unit{rad}$ | Angular displacement | The angle of the torsional oscillator or pendulum from equilibrium. |
| $\mechanical{\alpha}$ | $\unit{rad\,s^{-2}}$ | Angular acceleration | The second time derivative of the angle. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration due to gravity. |
| $\energy{U}$ | $\unit{J}$ | Potential energy | The elastic energy stored in the spring. |
| $\energy{K}$ | $\unit{J}$ | Kinetic energy | The kinetic energy of the block. |
| $\energy{E}_{\mathrm{tot}}$ | $\unit{J}$ | Total energy | The sum of kinetic and potential energy. |
| $t$ | $\unit{s}$ | Time | The time variable. |
| $\energy{P}$ | $\unit{W}$ | Power | The power that the source radiates. |
| $\signal{I}$ | $\unit{W\,m^{-2}}$ | Wave intensity | The power transmitted per unit area. |

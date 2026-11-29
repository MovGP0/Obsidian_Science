---
title: "Free, damped, and driven oscillator calculations"
---

> [!TLDR]
> A linear oscillator can be free, damped, or driven by a sinusoidal force. The complex exponential method gives the damped frequency, the resonance curve, and the transient that the initial conditions add to the steady response.

## Worked lecture material

##### Review of periodic motion

Expand the restoring force about equilibrium:

$$
\mechanical{F}=-\mechanical{k}_1\mechanical{x}-\mechanical{k}_2\mechanical{x}^2-\cdots.
$$

For small displacement $\mechanical{x}$, keep only the linear term $\mechanical{F}=-\mechanical{k}\mechanical{x}$. Newton's second law becomes

$$
\mechanical{m}\frac{d^2\mechanical{x}}{dt^2}+\mechanical{k}\mechanical{x}=0.
$$

A solution is

$$
\mechanical{x}(t)=\mechanical{A}\sin(\signal{\omega}t+\signal{\phi}),
\qquad
\signal{\omega}=\sqrt{\frac{\mechanical{k}}{\mechanical{m}}}.
$$

The system sets the angular frequency $\signal{\omega}$, while the initial conditions set the amplitude $\mechanical{A}$ and the phase constant $\signal{\phi}$. The period and frequency obey $\signal{T}=2\pi/\signal{\omega}=1/\signal{f}$.

![[Kyle Kabasares - Vibrations and Waves - Sinusoidal displacement.png|**Fig. 1** Displacement versus time for simple harmonic motion, with the amplitude marked from equilibrium to a crest.]]

At $t=0$, the displacement and its time derivative are

$$
\mechanical{x}_0=\mechanical{A}\sin\signal{\phi},
\qquad
\mechanical{v}_0=\mechanical{A}\signal{\omega}\cos\signal{\phi}.
$$

Dividing gives $\tan\signal{\phi}=\signal{\omega}\mechanical{x}_0/\mechanical{v}_0$ when $\mechanical{v}_0\ne0$. The signs in the two initial-condition equations determine the quadrant of $\signal{\phi}$.

Use $\sin\signal{\phi}=\mechanical{x}_0/\mechanical{A}$ and $\cos\signal{\phi}=\mechanical{v}_0/(\mechanical{A}\signal{\omega})$. Squaring and adding gives

$$
\frac{\mechanical{x}_0^2}{\mechanical{A}^2}+
\frac{\mechanical{v}_0^2}{\mechanical{A}^2\signal{\omega}^2}=1,
\qquad
\mechanical{A}=\sqrt{\mechanical{x}_0^2+\frac{\mechanical{v}_0^2}{\signal{\omega}^2}}.
$$

When both initial values are zero, the mass stays at equilibrium and the phase is arbitrary.

##### Complex variables

The imaginary unit is written $j$, with $j^2=-1$ and $\sqrt{-4}=2j$. A complex number $z=A+jB$, with $A,B$ real, is represented by the point $(A,B)$ in the complex plane.

![[Kyle Kabasares - Vibrations and Waves - Complex plane.png|**Fig. 2** A complex number shown as a vector with real coordinate A and imaginary coordinate B.]]

In polar form, Euler's formula gives

$$
z=Re^{j\theta}=R(\cos\theta+j\sin\theta),\qquad
\operatorname{Re}z=R\cos\theta,\qquad \operatorname{Im}z=R\sin\theta.
$$

Euler's formula gives $e^{j\pi}=-1$, $e^{j\pi/2}=j$, and $e^{j2\pi}=1$. Equality of complex numbers requires equality of both components. For example, $A+jB=3+j8$ gives $A=3$ and $B=8$, while $A+jB=10$ gives $A=10$ and $B=0$.

Replace the real displacement by a complex extension $z$ satisfying $\mechanical{m}\ddot z+\mechanical{k}z=0$. Take $z=\mechanical{A}e^{j(\signal{\omega}t+\signal{\phi})}$, so that $\dot z=j\signal{\omega}z$ and $\ddot z=-\signal{\omega}^2z$. Substitution gives $(\mechanical{k}-\mechanical{m}\signal{\omega}^2)z=0$. For $\signal{\omega}^2=\mechanical{k}/\mechanical{m}$ the real part is

$$
\mechanical{x}(t)=\operatorname{Re}z
=\mechanical{A}\cos(\signal{\omega}t+\signal{\phi}).
$$

This uses a cosine phase convention, shifted from the sine convention on [[#Review of periodic motion|the section on Review of periodic motion]].

##### Damped oscillator

With a drag force proportional to velocity, the equation of motion is

$$
\mechanical{m}\frac{d^2\mechanical{x}}{dt^2}
+\mechanical{b}\frac{d\mechanical{x}}{dt}
+\mechanical{k}\mechanical{x}=0.
$$

The drag force $-\mechanical{b}\mechanical{\dot x}$ always opposes the motion, so it removes energy. In the oscillatory case the amplitude decreases with time, while the angular frequency stays constant.

![[Kyle Kabasares - Vibrations and Waves - Damped displacement.png|**Fig. 3** The peaks of an oscillatory displacement shrink as the motion is damped.]]

Set $z=\mechanical{A}e^{j(\signal{p}t+\signal{\alpha})}$ with a complex angular frequency

$$
\signal{p}=\signal{\omega}_1+j\signal{\eta}.
$$

This note uses this one pair of symbols for the complex frequency. Because $e^{j\signal{p}t}=e^{j\signal{\omega}_1t}e^{-\signal{\eta}t}$, the real part $\signal{\omega}_1$ is the angular frequency of the oscillation, and the imaginary part $\signal{\eta}$ is the decay rate of the amplitude. Now $\dot z=j\signal{p}z$ and $\ddot z=-\signal{p}^2z$, giving the characteristic equation

$$
-\mechanical{m}\signal{p}^2+j\mechanical{b}\signal{p}+\mechanical{k}=0.
$$

Define the damping rate $\signal{\gamma}=\mechanical{b}/\mechanical{m}$ and the undamped angular frequency $\signal{\omega}_0=\sqrt{\mechanical{k}/\mechanical{m}}$. This note uses $\signal{\gamma}=\mechanical{b}/\mechanical{m}$ throughout. [[04.06 Damped Oscillator]] and the related chapter notes use $\signal{\gamma}=\mechanical{b}/(2\mechanical{m})$, so the factors of $2$ in the formulas differ. Dividing the characteristic equation by $\mechanical{m}$ and separating real and imaginary parts gives

$$
\begin{aligned}
\signal{\eta}^2-\signal{\omega}_1^2-\signal{\gamma}\signal{\eta}+\signal{\omega}_0^2&=0,\\
\signal{\omega}_1(\signal{\gamma}-2\signal{\eta})&=0.
\end{aligned}
$$

For oscillatory motion $\signal{\omega}_1\ne0$, so $\signal{\eta}=\signal{\gamma}/2$. The first equation then gives $\signal{\omega}_1^2=\signal{\omega}_0^2-\signal{\gamma}^2/4$. Taking the positive frequency gives

$$
\begin{aligned}
z(t)&=\mechanical{A}_0e^{-\signal{\gamma}t/2}e^{j(\signal{\omega}_1t+\signal{\alpha})},\\
\mechanical{x}(t)&=\mechanical{A}_0e^{-\signal{\gamma}t/2}\cos(\signal{\omega}_1t+\signal{\alpha}),\\
\signal{\omega}_1&=\sqrt{\signal{\omega}_0^2-\signal{\gamma}^2/4}.
\end{aligned}
$$

The amplitude envelope is $\mechanical{A}(t)=\mechanical{A}_0e^{-t/\signal{\tau}}$, with $\signal{\tau}=2/\signal{\gamma}$. It falls from $\mechanical{A}_0$ to $\mechanical{A}_0/e$ in one time constant. The energy is proportional to the square of the amplitude, so an estimate from the envelope is

$$
\energy{E}_{\mathrm{env}}(t)
=\tfrac12\mechanical{k}\mechanical{A}_0^2e^{-\signal{\gamma}t}.
$$

The energy thus decays at the rate $\signal{\gamma}$, twice as fast as the amplitude. The instantaneous mechanical energy is $\tfrac12\mechanical{m}\dot{\mechanical{x}}^2+\tfrac12\mechanical{k}\mechanical{x}^2$.

##### Damping

Compare the decay rate $\signal{\gamma}/2$ with the natural frequency $\signal{\omega}_0$. For $\signal{\gamma}=\mechanical{b}/\mechanical{m}$, the sign of $\signal{\omega}_0^2-\signal{\gamma}^2/4$ determines the kind of motion.

- **Underdamped.** For $\signal{\gamma}/2<\signal{\omega}_0$, the frequency is real and the motion oscillates inside an exponentially decreasing envelope. With weak damping, $\signal{\omega}_0\gg\signal{\gamma}$ and $\signal{\omega}_1\simeq\signal{\omega}_0$.

![[Kyle Kabasares - Vibrations and Waves - Underdamped motion.png|**Fig. 4** The displacement oscillates with decreasing amplitude.]]

- **Overdamped.** For $\signal{\gamma}/2>\signal{\omega}_0$, set $\signal{\beta}=\sqrt{\signal{\gamma}^2/4-\signal{\omega}_0^2}$. The characteristic frequencies are imaginary and the two modes decay exponentially:

$$
\mechanical{x}(t)
=C_+e^{-(\signal{\gamma}/2+\signal{\beta})t}
+C_-e^{-(\signal{\gamma}/2-\signal{\beta})t}.
$$

The fast mode has the time constant $1/(\signal{\gamma}/2+\signal{\beta})$. The slow mode, with time constant $1/(\signal{\gamma}/2-\signal{\beta})$, controls the late return to equilibrium. Thus very strong damping makes the return slower, not faster.

![[Kyle Kabasares - Vibrations and Waves - Overdamped motion.png|**Fig. 5** An example of a nonoscillatory return toward equilibrium.]]

- **Critically damped.** At $\signal{\omega}_0=\signal{\gamma}/2$, the two roots coincide and the oscillation frequency is zero. The decay time constant is $2/\signal{\gamma}$. A repeated root has a second solution $t\,e^{-\signal{\gamma}t/2}$, so the general solution is

$$
\mechanical{x}(t)=(C_1+C_2t)e^{-\signal{\gamma}t/2}.
$$

Critical damping gives the fastest return to equilibrium without overshoot.

##### Resonance without damping

Drive the spring–mass oscillator with $\mechanical{F}_{\mathrm{ext}}=\mechanical{F}_0\cos(\signal{\omega}t)$, where $\signal{\omega}$ is the driving frequency and $\signal{\omega}_0=\sqrt{\mechanical{k}/\mechanical{m}}$ is the natural frequency.

![[Kyle Kabasares - Vibrations and Waves - Driven mass and spring.png|**Fig. 6** A mass attached to a spring fixed at one end.]]

The early response generally contains both frequencies. With damping, the natural-frequency transient decays, leaving the driven steady state. The following undamped calculation gives the particular solution at the driving frequency. Any homogeneous component persists when drag is exactly zero.

Use the complex equation and trial solution

$$
\mechanical{m}\ddot z+\mechanical{k}z=\mechanical{F}_0e^{j\signal{\omega}t},
\qquad
z=\mechanical{A}e^{j(\signal{\omega}t+\signal{\alpha})}.
$$

Substituting $\ddot z=-\signal{\omega}^2z$ gives

$$
(\signal{\omega}_0^2-\signal{\omega}^2)\mechanical{A}
=\frac{\mechanical{F}_0}{\mechanical{m}}e^{-j\signal{\alpha}}.
$$

The left side is real. Thus the right side must also be real, and $\sin\signal{\alpha}=0$. For positive drive amplitude and $\signal{\omega}\ne\signal{\omega}_0$,

$$
\mechanical{A}
=\left\lvert\frac{\mechanical{F}_0/\mechanical{m}}{\signal{\omega}_0^2-\signal{\omega}^2}\right\rvert,
\qquad
\signal{\alpha}=\begin{cases}
0,&\signal{\omega}<\signal{\omega}_0,\\
\pi,&\signal{\omega}>\signal{\omega}_0.
\end{cases}
$$

The undamped driven amplitude diverges as the driving frequency approaches $\signal{\omega}_0$. The phase changes from $0$ below resonance to $\pi$ above it. These singular features arise in the limit of zero damping.

![[Kyle Kabasares - Vibrations and Waves - Undamped amplitude and phase.png|**Fig. 7** The steady-state amplitude diverges at the natural frequency and the phase jumps by π across it.]]

##### Response when the force is switched on

The driven term by itself would give $\mechanical{x}(0)=C$, where $C=(\mechanical{F}_0/\mechanical{m})/(\signal{\omega}_0^2-\signal{\omega}^2)$ is the signed coefficient of the cosine. For an oscillator initially at rest at equilibrium, this conflicts with the initial position. Add the free solution to satisfy both initial conditions:

$$
\begin{aligned}
\ddot{\mechanical{x}}_1+\signal{\omega}_0^2\mechanical{x}_1&=0,
&\mechanical{x}_1(t)&=\mechanical{B}\cos(\signal{\omega}_0t+\signal{\beta}),\\
\ddot{\mechanical{x}}_2+\signal{\omega}_0^2\mechanical{x}_2
&=\frac{\mechanical{F}_0}{\mechanical{m}}\cos(\signal{\omega}t),
&\mechanical{x}_2(t)&=C\cos(\signal{\omega}t).
\end{aligned}
$$

The total displacement is $\mechanical{x}_T=\mechanical{x}_1+\mechanical{x}_2$, with $\mechanical{x}_T(0)=0$ and $\dot{\mechanical{x}}_T(0)=0$.

The zero initial velocity gives $-\signal{\omega}_0\mechanical{B}\sin\signal{\beta}=0$. The zero initial displacement gives $C+\mechanical{B}\cos\signal{\beta}=0$, where $C$ is the signed driven coefficient defined above. Thus $\signal{\beta}=0$ and $\mechanical{B}=-C$. Combining them yields

$$
\mechanical{x}_T(t)
=C\left[\cos(\signal{\omega}t)-\cos(\signal{\omega}_0t)\right].
$$

Without damping, both terms persist. The free term at $\signal{\omega}_0$ never dies out.

##### Driven oscillator review

The undamped oscillator obeys $\mechanical{m}\ddot{\mechanical{x}}+\mechanical{k}\mechanical{x}=\mechanical{F}_0\cos(\signal{\omega}t)$. The driven response is in phase below resonance and shifted by $\pi$ above resonance if the amplitude is taken positive.

![[Kyle Kabasares - Vibrations and Waves - Undamped resonance review.png|**Fig. 8** The driven amplitude rises toward the natural frequency and falls beyond it.]]

For small $t$, both $\signal{\omega}t$ and $\signal{\omega}_0t$ are small. Use

$$
\cos\theta=1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}+\cdots,\qquad
\sin\theta=\theta-\frac{\theta^3}{3!}+\frac{\theta^5}{5!}+\cdots.
$$

The constant terms in the difference of cosines cancel, leaving the quadratic term as the first nonzero contribution:

$$
\mechanical{x}_T(t)
\simeq C\left[-\frac{(\signal{\omega}t)^2}{2}
+\frac{(\signal{\omega}_0t)^2}{2}\right].
$$

Substitute the driven coefficient into the small-time expansion:

$$
\mechanical{x}_T(t)
\simeq
\frac{\mechanical{F}_0/\mechanical{m}}{\signal{\omega}_0^2-\signal{\omega}^2}
\frac{(\signal{\omega}_0^2-\signal{\omega}^2)t^2}{2}
=\frac{\mechanical{F}_0t^2}{2\mechanical{m}}.
$$

At first the motion is approximately that of a body accelerating from rest under the initial force $\mechanical{F}_0$.

At longer times, rewrite the difference of cosines using $\cos\theta-\cos\phi=-2\sin[(\theta+\phi)/2]\sin[(\theta-\phi)/2]$:

$$
\mechanical{x}_T(t)
=2C
\sin\left(\frac{\signal{\omega}_0-\signal{\omega}}{2}t\right)
\sin\left(\frac{\signal{\omega}+\signal{\omega}_0}{2}t\right).
$$

When the two frequencies are close, the first sine varies slowly and modulates the rapidly oscillating second sine. The resulting amplitude modulation produces beats.

```graph
bounds: [-10, 2.6, 132, -2.75]
height: 380
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:cos(0.9*x)-cos(x), 0, 125.66], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 1.5, numberPointsHigh: 4000}},
  {type: functiongraph, def: [f:2*abs(sin(0.05*x)), 0, 125.66], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:-2*abs(sin(0.05*x)), 0, 125.66], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: text, def: [31.4, 2.35, '±2 sin((ω₀−ω)t/2)'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#dc2626'}},
  {type: text, def: [129, -0.12, 'ω₀t'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [2, 2.5, 'x<sub>T</sub> / C'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top', strokeColor: '#2563eb'}}
]
```

**Fig. 9** The switched-on response $\mechanical{x}_T/C=\cos(\signal{\omega}t)-\cos(\signal{\omega}_0t)$ for $\signal{\omega}=0.9\signal{\omega}_0$ and no damping, over two beat periods. The fast oscillation at $(\signal{\omega}+\signal{\omega}_0)/2$ is modulated by the slow envelope $\pm2\sin[(\signal{\omega}_0-\signal{\omega})t/2]$ (red, dashed). The amplitude returns to zero after each beat period $2\pi/(\signal{\omega}_0-\signal{\omega})$.

##### Driven oscillator with damping

The equation of motion is

$$
\mechanical{m}\ddot{\mechanical{x}}
+\mechanical{b}\dot{\mechanical{x}}
+\mechanical{k}\mechanical{x}
=\mechanical{F}_0\cos(\signal{\omega}t).
$$

For the complex extension, use $\ddot z+\signal{\gamma}\dot z+\signal{\omega}_0^2z=(\mechanical{F}_0/\mechanical{m})e^{j\signal{\omega}t}$. The steady solution has the form $z=\mechanical{A}e^{j(\signal{\omega}t-\signal{\delta})}$, with $\signal{\delta}$ the phase lag. Since $\ddot z=-\signal{\omega}^2z$, factoring out the common time dependence gives

$$
(\signal{\omega}_0^2-\signal{\omega}^2+j\signal{\gamma}\signal{\omega})\mechanical{A}
=\frac{\mechanical{F}_0}{\mechanical{m}}e^{j\signal{\delta}}.
$$

Equate real and imaginary parts:

$$
(\signal{\omega}_0^2-\signal{\omega}^2)\mechanical{A}
=\frac{\mechanical{F}_0}{\mechanical{m}}\cos\signal{\delta},
\qquad
\signal{\gamma}\signal{\omega}\mechanical{A}
=\frac{\mechanical{F}_0}{\mechanical{m}}\sin\signal{\delta}.
$$

Squaring and adding yields

$$
\mechanical{A}(\signal{\omega})
=
\frac{\mechanical{F}_0/\mechanical{m}}{\sqrt{(\signal{\omega}_0^2-\signal{\omega}^2)^2+\signal{\gamma}^2\signal{\omega}^2}}.
$$

The minus sign on $\signal{\omega}^2$ comes from the second derivative. To find a positive driving frequency that maximizes the amplitude, set $d\mechanical{A}/d\signal{\omega}=0$.

Dividing the two amplitude equations gives

$$
\tan\signal{\delta}
=\frac{\signal{\gamma}\signal{\omega}}{\signal{\omega}_0^2-\signal{\omega}^2}.
$$

For positive damping the lag grows from $0$ toward $\pi$ as the drive frequency increases. At $\signal{\omega}=\signal{\omega}_0$, the lag is $\pi/2$ and the amplitude is $(\mechanical{F}_0/\mechanical{m})/(\signal{\gamma}\signal{\omega}_0)$. The positive frequency that maximizes the amplitude, when $\signal{\gamma}^2<2\signal{\omega}_0^2$, is

$$
\signal{\omega}_m=\sqrt{\signal{\omega}_0^2-\frac{\signal{\gamma}^2}{2}}.
$$

![[Kyle Kabasares - Vibrations and Waves - Damped amplitude and phase.png|**Fig. 10** The amplitude peaks below the undamped natural frequency, while the phase lag passes through π/2 at the natural frequency.]]

##### Transient and driven terms

Compare the undamped response, with a persistent free term, to the underdamped response

$$
\mechanical{x}(t)
=\mechanical{B}e^{-\signal{\gamma}t/2}
\cos(\signal{\omega}_1t+\signal{\alpha})
+\mechanical{A}\cos(\signal{\omega}t-\signal{\delta}),
\qquad
\signal{\omega}_1=\sqrt{\signal{\omega}_0^2-\frac{\signal{\gamma}^2}{4}}.
$$

For weak damping, $\signal{\omega}_1\simeq\signal{\omega}_0$. Set the drive to $\signal{\omega}=\signal{\omega}_0$. Then the phase lag is $\signal{\delta}=\pi/2$, and the driven term is $\mechanical{A}\cos(\signal{\omega}_0t-\pi/2)=\mechanical{A}\sin(\signal{\omega}_0t)$. For zero initial position and velocity, the initial position equation is $\mechanical{B}\cos\signal{\alpha}=0$. Take $\signal{\alpha}=\pi/2$ and use the velocity to determine $\mechanical{B}$.

Differentiate the free and driven terms at $t=0$:

$$
\mechanical{v}(0)
=-\frac{\signal{\gamma}}{2}\mechanical{B}\cos\signal{\alpha}
-\signal{\omega}_0\mechanical{B}\sin\signal{\alpha}
+\signal{\omega}_0\mechanical{A}=0.
$$

With $\signal{\alpha}=\pi/2$, this yields $\mechanical{B}=\mechanical{A}$ in the approximation $\signal{\omega}_1\simeq\signal{\omega}_0$. The response grows toward its steady amplitude:

$$
\mechanical{x}(t)
\simeq\mechanical{A}\sin(\signal{\omega}_0t)
\left(1-e^{-\signal{\gamma}t/2}\right).
$$

The free term starts with the same size as the driven term and the opposite sign, so the two cancel at $t=0$. The free term then decays with the time constant $2/\signal{\gamma}$, and the driven term remains.

```graph
bounds: [-7, 1.3, 104, -1.35]
height: 360
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:sin(x)*(1-exp(-0.05*x)), 0, 100], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 1.6, numberPointsHigh: 3000}},
  {type: functiongraph, def: [f:1-exp(-0.05*x), 0, 100], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: functiongraph, def: [f:-(1-exp(-0.05*x)), 0, 100], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2, dash: 2}},
  {type: line, def: [[0, 1], [100, 1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1, dash: 1}},
  {type: line, def: [[20, 1.1], [20, -1.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1, dash: 1}},
  {type: text, def: [21, -1.1, 't = 2/γ'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [99, 1.08, 'steady amplitude A'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'bottom', strokeColor: '#6b7280'}},
  {type: text, def: [102, -0.08, 'ω₀t'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'top'}},
  {type: text, def: [2, 1.25, 'x / A'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top', strokeColor: '#2563eb'}}
]
```

**Fig. 11** Buildup of a weakly damped oscillator driven at resonance, $\mechanical{x}/\mechanical{A}=\sin(\signal{\omega}_0t)\left(1-e^{-\signal{\gamma}t/2}\right)$ for $\signal{\gamma}=0.1\signal{\omega}_0$. The envelope $\pm(1-e^{-\signal{\gamma}t/2})$ (red, dashed) reaches $1-1/e\approx63\,\%$ of the steady amplitude after one time constant $2/\signal{\gamma}$.

##### Oscillator relations

For $\mechanical{x}=\mechanical{A}\cos(2\pit/\signal{T})$, the phase is $\signal{\phi}=\signal{\omega}t$ and $\signal{\omega}=d\signal{\phi}/dt=2\pi\signal{f}=2\pi/\signal{T}$. For a spring–mass oscillator,

$$
\signal{\omega}=\sqrt{\frac{\mechanical{k}}{\mechanical{m}}},
\qquad
\signal{f}=\frac{1}{2\pi}\sqrt{\frac{\mechanical{k}}{\mechanical{m}}},
\qquad
\signal{T}=2\pi\sqrt{\frac{\mechanical{m}}{\mechanical{k}}}.
$$

The maximum speed is $\mechanical{v}_{\max}=\signal{\omega}\mechanical{A}=2\pi\signal{f}\mechanical{A}=2\pi\mechanical{A}/\signal{T}$. At $\mechanical{x}=\pm\mechanical{A}$, the energy is entirely elastic potential energy, $\energy{E}=\energy{U}=\tfrac12\mechanical{k}\mechanical{A}^2$.

For a spring, the force-to-displacement ratio gives the stiffness in $\unit{N\,m^{-1}}$. The signed acceleration relative to equilibrium is $\mechanical{a}_x=-(\mechanical{k}/\mechanical{m})\mechanical{x}$. The wavelength $\signal{\lambda}$ is measured in metres.

A mass hanging at rest from a vertical spring stretches it by $\Delta\mechanical{L}=\mechanical{m}\mechanical{g}/\mechanical{k}$.

![[Kyle Kabasares - Vibrations and Waves - Vertical spring extension.png|**Fig. 12** The unloaded spring and the spring extended by a hanging mass.]]

For a simple pendulum of length $\mechanical{L}$ at small angles,

$$
\signal{\omega}=\sqrt{\frac{\mechanical{g}}{\mechanical{L}}},
\qquad
\signal{T}=2\pi\sqrt{\frac{\mechanical{L}}{\mechanical{g}}}.
$$

## Source

Kyle Kabasares, *Vibrations and Waves (Physics 122, UC Merced 2015)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{F}$ | $\unit{N}$ | Restoring force | Force that vanishes at equilibrium. |
| $\mechanical{k}_2$ | $\unit{N\,m^{-2}}$ | Quadratic force coefficient | Coefficient of the squared displacement in the expansion of the restoring force. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial parameter in the equation of motion. |
| $t$ | $\unit{s}$ | Time | Independent variable for the motion. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | Rate of phase accumulation. |
| $\signal{\phi}$ | $\unit{rad}$ | Phase constant | Phase at the initial time. |
| $\mechanical{v}_0$ | $\unit{m\,s^{-1}}$ | Initial velocity | Time derivative of the displacement at the initial time. |
| $\mechanical{b}$ | $\unit{kg\,s^{-1}}$ | Damping coefficient | Proportionality constant between drag and velocity. |
| $\signal{\gamma}$ | $\unit{s^{-1}}$ | Damping rate | Ratio of the velocity drag coefficient to mass. |
| $\signal{\tau}$ | $\unit{s}$ | Amplitude decay time | Time for the envelope to fall by a factor of $e$. |
| $\signal{\omega}_0$ | $\unit{rad\,s^{-1}}$ | Undamped natural angular frequency | Angular frequency in the absence of drag. |
| $\energy{E}_{\mathrm{env}}$ | $\unit{J}$ | Energy scale from the amplitude envelope | Proportional to the square of the displacement envelope. |
| $\signal{\beta}$ | $\unit{s^{-1}}$ | Overdamped rate offset | Difference between either exponential decay rate and the critical rate $\signal{\gamma}/2$ in magnitude. |
| $\signal{\alpha}$ | $\unit{rad}$ | Response phase | Phase of the displacement relative to the driving cosine. |
| $\signal{\delta}$ | $\unit{rad}$ | Phase lag | Angle by which the steady displacement lags the applied force. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | Spatial distance over one wave cycle. |
| $\mechanical{x},\mechanical{x}_0,\mechanical{A}$ | $\unit{m}$ | Displacement, initial displacement, and amplitude | Position relative to equilibrium and maximum magnitude of displacement. |
| $\mechanical{x}_T,\mechanical{B},C$ | $\unit{m}$ | Total response, free amplitude, and driven coefficient | The sum of the free and driven terms, the amplitude of the free term, and the signed coefficient of the driven cosine. |
| $\mechanical{k},\mechanical{k}_1$ | $\unit{N\,m^{-1}}$ | Linear stiffness | Coefficient of the first-order restoring force. |
| $\signal{T},\signal{f}$ | $\unit{s}$, $\unit{Hz}$ | Period and frequency | Duration of one cycle and number of cycles per unit time. |
| $\signal{p},\signal{\eta}$ | $\unit{s^{-1}}$ | Complex angular frequency and its imaginary part | The real part $\signal{\omega}_1$ gives the oscillation, and the imaginary part $\signal{\eta}=\signal{\gamma}/2$ gives the exponential decay. |
| $\mechanical{F}_{\mathrm{ext}},\mechanical{F}_0$ | $\unit{N}$ | Driving force and force amplitude | Applied periodic force and its peak magnitude. |
| $\signal{\omega}_m,\signal{\omega}_1$ | $\unit{rad\,s^{-1}}$ | Peak-response and damped free frequencies | Frequency maximizing displacement amplitude and frequency of the decaying free oscillation; $\signal{\omega}_1$ is also the real part of $\signal{p}$. |
| $\mechanical{v},\mechanical{v}_{\max}$ | $\unit{m\,s^{-1}}$ | Particle velocity and maximum speed | Time derivative of the displacement and its peak magnitude. |
| $\energy{E},\energy{U}$ | $\unit{J}$ | Mechanical and elastic potential energy | The energies coincide at an undamped oscillator's turning point. |
| $\mechanical{a}_x,\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Acceleration and gravitational acceleration | Oscillator acceleration along the displacement axis and magnitude of local gravitational acceleration. |
| $\mechanical{L},\Delta\mechanical{L}$ | $\unit{m}$ | Pendulum length and spring extension | Length setting the pendulum frequency and the static extension due to a hanging mass. |

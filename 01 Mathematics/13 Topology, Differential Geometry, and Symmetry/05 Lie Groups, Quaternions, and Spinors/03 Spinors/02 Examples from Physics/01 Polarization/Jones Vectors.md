---
title: "Jones Vectors"
---

> [!TLDR]
> A Jones vector is a complex vector with two components. It keeps the amplitudes and phases of the x and y components of a light wave, so one formula describes linear, circular, and elliptical polarization.

## Electromagnetic Field

The *electric field* $\electric{\mathbf E}$ and the *magnetic field* $\magnetic{\mathbf B}$ of light form a **transverse** wave. If the wave travels in the $z$ direction, the fields oscillate in the perpendicular xy plane. They do not oscillate in the $z$ direction.

The **polarization** is the geometric orientation of the electric field $\electric{\mathbf E}$ in this plane.

- If you turn a vertically polarized wave by 90°, it becomes a horizontally polarized wave.
- If you turn a vertically polarized wave by 180°, it stays vertically polarized, but $\electric{\mathbf E}$ changes to $-\electric{\mathbf E}$. This is the same as a phase shift of half a cycle.

The field is a *vector field*: at each location $\mechanical{\mathbf x}$ there is a vector $\electric{\mathbf E}$:

$$
\electric{\mathbf E}(\mechanical{\mathbf x}) = \electric{E^x}\,\mathbf e_x + \electric{E^y}\,\mathbf e_y + \electric{E^z}\,\mathbf e_z = \begin{bmatrix}
\electric{E^x} \\
\electric{E^y} \\
\electric{E^z}
\end{bmatrix}
$$

For a vertically polarized wave that travels in the $z$ direction, the x component (horizontal oscillation) and the z component (longitudinal oscillation) are zero. Only $\electric{E^y}$ remains.

## Travelling Wave

The y component of a vertically polarized wave that travels in the $+z$ direction is

$$
\electric{E^y}(\signal{t}, \mechanical{z}) = \electric{A} \cos(\signal{\omega} \signal{t} - \signal{k} \mechanical{z} + \signal{\varphi})
$$

where

- $\signal{\omega}$ is the *angular frequency*,
- $\mechanical{z}$ is the *position* on the z axis,
- $\signal{k}$ is the *angular wavenumber*,
- $\signal{\varphi}$ is the *phase*, which sets the value at $(\signal{t}, \mechanical{z}) = (0, 0)$, and
- $\electric{A}$ is the *amplitude* of the wave.

> [!note]
> - The *frequency* of the wave is $\signal{f} = \frac{\signal{\omega}}{2\pi}$.
> - The *inverse wavelength* (spatial frequency) of the wave is $\frac{1}{\signal{\lambda}} = \frac{\signal{k}}{2\pi}$.

## Phase Shift

The *phase* $\signal{\varphi}$ moves the wave along the direction of travel.

A phase of $\signal{\varphi} = -\frac{\pi}{2}$ moves the wave by $\frac{1}{4}$ of a cycle. This changes the cosine wave into a sine wave:

$$
\sin\theta = \cos\left(\theta - \frac{\pi}{2}\right)
$$

## Complex Representation of the Electric Field

The physical electric field is real. For calculations, we extend it to a complex field. The added imaginary part has no physical meaning, and the physical field is the real part $\mathrm{Re}\,\electric{E}$:

$$
\electric{E} = \electric{A} \cos(\signal{\omega} \signal{t} - \signal{k} \mechanical{z} + \signal{\varphi}) + i\electric{A} \sin(\signal{\omega} \signal{t} - \signal{k} \mechanical{z} + \signal{\varphi})
$$

[[Euler's Formula]] gives a shorter form:

$$
\electric{E} = \electric{A}\, e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z} + \signal{\varphi})} = \electric{A}\, e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})}\, e^{i \signal{\varphi}}
$$

where

- $\electric{A}$ is the *amplitude* of the wave,
- $e^{i \signal{\varphi}}$ holds the *phase* of the wave, and
- $e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})}$ is the travelling wave itself.

The advantage: a phase shift is now a multiplication by the complex number $e^{i\signal{\varphi}}$. With this form, we write the two basic polarizations as follows.

**Vertical polarization** (oscillation in the y direction)

$$
\electric{\mathbf E} = \begin{bmatrix} 0 \\ \electric{A_y}\, e^{i \signal{\varphi_y}}\, e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})} \\ 0 \end{bmatrix}
$$

**Horizontal polarization** (oscillation in the x direction)

$$
\electric{\mathbf E} = \begin{bmatrix} \electric{A_x}\, e^{i \signal{\varphi_x}}\, e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})} \\ 0 \\ 0 \end{bmatrix}
$$

When we superpose (add) a vertically polarized wave and a horizontally polarized wave with the same frequency, the common travelling-wave factor comes out:

$$
\electric{\mathbf E} = \begin{bmatrix}
\electric{A_x}\,e^{i \signal{\varphi_x}}\,e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})} \\
\electric{A_y}\,e^{i \signal{\varphi_y}}\,e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})} \\
0
\end{bmatrix} = \begin{bmatrix}
\electric{A_x}\,e^{i \signal{\varphi_x}} \\
\electric{A_y}\,e^{i \signal{\varphi_y}} \\
0
\end{bmatrix}\,e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})}
$$

All information about the polarization is in the constant vector in front. The last factor is the same for every polarization.

## Jones Vector

The third component is always 0, so we drop it. The remaining two components are the **Jones vector** $J$. It holds the polarization information of the wave:

$$
J = \begin{bmatrix}
\electric{A_x}\,e^{i \signal{\varphi_x}} \\
\electric{A_y}\,e^{i \signal{\varphi_y}}
\end{bmatrix}
$$

We can write it as a linear combination of the *horizontal polarization* $H$ and the *vertical polarization* $V$:

$$
J =
\electric{A_x}\,e^{i \signal{\varphi_x}} \begin{bmatrix} 1\\0 \end{bmatrix} +
\electric{A_y}\,e^{i \signal{\varphi_y}} \begin{bmatrix} 0\\1 \end{bmatrix}
$$

$$
\left|J\right> = \electric{A_x}\,e^{i \signal{\varphi_x}} \left|H\right> + \electric{A_y}\,e^{i \signal{\varphi_y}} \left|V\right>
$$

Only two things change the shape of the polarization:

- the ratio of the amplitudes $\electric{A_y}/\electric{A_x}$, and
- the phase difference $\signal{\varphi_y} - \signal{\varphi_x}$.

A common factor in both components (the same amplitude scale or the same phase) does not change the polarization. For this reason, we usually normalize $J$ to length 1 and set $\signal{\varphi_x} = 0$.

### Diagonal Polarization

With the amplitudes $\electric{A_x} = \electric{A_y} = 1$ and the phases $\signal{\varphi_x} = \signal{\varphi_y} = 0$ (so $e^{i\,0} = 1$), we get the diagonal polarization $D$. The two components oscillate together, so the field oscillates along the line $y = x$.
The vector $(1, 1)$ has the length $\sqrt{2}$, so we normalize it to the length 1:

$$
\left|D\right> = \frac{1}{\sqrt{2}} \left|H\right> + \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|D\right> = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ 1
\end{bmatrix}
$$

> [!note]
> The factor $\frac{1}{\sqrt{2}}$ is needed for normalization, so that the Jones vector has the length 1.

### Antidiagonal Polarization

With the amplitudes $\electric{A_x} = \electric{A_y} = 1$ and the phases $\signal{\varphi_x} = 0$, $\signal{\varphi_y} = \pi$ (so $e^{i\pi} = -1$), we get the antidiagonal polarization $A$. The two components oscillate in opposite directions, so the field oscillates along the line $y = -x$.

$$
\left|A\right> = \frac{1}{\sqrt{2}} \left|H\right> - \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|A\right> = \frac{1}{\sqrt{2}} \begin{bmatrix}
1 \\ -1
\end{bmatrix}
$$

### Left-Circular Polarization

With the amplitudes $\electric{A_x} = \electric{A_y} = 1$ and the phases $\signal{\varphi_x} = 0$, $\signal{\varphi_y} = \frac{\pi}{2}$, we get:

$$
\left|L\right> = \frac{1}{\sqrt{2}} \left|H\right> + e^{i \frac{\pi}{2}} \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|L\right> = \frac{1}{\sqrt{2}} \left|H\right> + i \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|L\right> = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ i \end{bmatrix}
$$

Now the y component is a quarter cycle out of step with the x component. When one component is at its maximum, the other component is zero. Thus the field vector keeps a constant length and turns in a circle.

The check below shows that, at a fixed position, the field vector turns **clockwise** when you look toward the source (the wave comes toward you). If you point your **left** thumb in the direction of travel, your fingers curl in the direction of the turn. Thus this note calls this state *left-handed*. See [[#Conventions]] for other names.

> [!note]
> The factor $e^{i \frac{\pi}{2}}$ is a quarter turn in the complex plane, which we write simply as $i$.

> [!check]
> Add the travelling wave to the Jones vector:
> $$ \begin{bmatrix} 1 \\ e^{i\pi/2} \end{bmatrix} e^{i(\signal{\omega} \signal{t} - \signal{k}\mechanical{z})} $$
> Use the position $\mechanical{z} = 0$ and the angular frequency $\signal{\omega} = 1$:
> $$ \begin{bmatrix} 1 \\ e^{i\pi/2} \end{bmatrix} e^{i\signal{t}} = \begin{bmatrix} e^{i\signal{t}} \\ e^{i(\signal{t}+\pi/2)} \end{bmatrix}$$
> Euler's formula gives
> $$\begin{bmatrix} \cos\signal{t} + i \sin\signal{t} \\ \cos(\signal{t}+\pi/2) + i \sin(\signal{t}+\pi/2) \end{bmatrix}$$
> The real part of the field is
> $$\begin{bmatrix} \cos\signal{t} \\ \cos(\signal{t}+\pi/2) \end{bmatrix}$$
> which is equal to
> $$ \begin{bmatrix} \cos\signal{t} \\ -\sin\signal{t} \end{bmatrix} $$
>
> The values of this vector at different times are:
> $$\signal{t} = 0,\ 2\pi \Rightarrow \begin{bmatrix}1 \\ 0 \end{bmatrix}$$
> $$\signal{t} = \frac{\pi}{2} \Rightarrow \begin{bmatrix}0 \\ -1 \end{bmatrix}$$
> $$\signal{t} = \pi \Rightarrow \begin{bmatrix}-1 \\ 0 \end{bmatrix}$$
> $$\signal{t} = \frac{3\pi}{2} \Rightarrow \begin{bmatrix}0 \\ 1 \end{bmatrix}$$
>
> The vector goes from $+x$ to $-y$ to $-x$ to $+y$. In the xy plane with $z$ toward the viewer, this is a clockwise turn.

The animation below shows the real field vector $(\cos\signal{t}, \cos(\signal{t}+\signal{\varphi_y}))$ at $\mechanical{z} = 0$ while the phase $\signal{\varphi_y}$ increases from $0$ to $\pi$. The path changes from the line $D$ through ellipses and the circle $L$ to the line $A$.

```manim
const { Line, Arrow, Dot, Text, ParametricFunction, ValueTracker, FadeIn, linear } = manim;

// Real field at z = 0: E(t) = (cos t, cos(t + phi)), amplitude 1 per component.
const C = [-2.6, -0.3, 0], s = 2.1;
const tip = (t, ph) => [C[0] + s * Math.cos(t), C[1] + s * Math.cos(t + ph), 0];

const axes = [
  new Line({ start: [C[0] - 2.8, C[1], 0], end: [C[0] + 2.8, C[1], 0], color: '#888888', strokeWidth: 2 }),
  new Line({ start: [C[0], C[1] - 2.8, 0], end: [C[0], C[1] + 2.8, 0], color: '#888888', strokeWidth: 2 }),
  new Text({ text: 'x', fontSize: 26, color: '#bbbbbb' }).moveTo([C[0] + 3.05, C[1] - 0.3, 0]),
  new Text({ text: 'y', fontSize: 26, color: '#bbbbbb' }).moveTo([C[0] + 0.3, C[1] + 3.0, 0]),
];
const title = new Text({ text: 'Real field vector at z = 0', fontSize: 30, color: '#ffffff' }).moveTo([0, 3.5, 0]);

const T = new ValueTracker(0);
const P = new ValueTracker(0);
const nameOf = (ph) => {
  const q = ph / Math.PI;
  if (q < 0.02) return 'linear: D';
  if (Math.abs(q - 0.5) < 0.02) return 'circular: L';
  if (q > 0.98) return 'linear: A';
  return 'elliptical';
};

let path = null, arrow = null, info = [], lastKey = '';
const redraw = () => {
  const t = T.getValue(), ph = P.getValue();
  if (path) scene.remove(path);
  path = new ParametricFunction({ func: (u) => tip(u, ph), tRange: [0, 2 * Math.PI], numSamples: 120, color: '#38bdf8', strokeWidth: 3 });
  if (arrow) scene.remove(arrow);
  const p = tip(t, ph);
  arrow = Math.hypot(p[0] - C[0], p[1] - C[1]) > 0.1
    ? new Arrow({ start: C, end: p, color: '#f59e0b', buff: 0, strokeWidth: 5 })
    : new Dot({ point: C, color: '#f59e0b', radius: 0.06 });
  scene.add(path, arrow);
  const key = (ph / Math.PI).toFixed(2) + nameOf(ph);
  if (key !== lastKey) {
    lastKey = key;
    if (info.length) scene.remove(...info);
    info = [
      new Text({ text: 'φy = ' + (ph / Math.PI).toFixed(2) + ' π', fontSize: 30, color: '#ffffff' }).moveTo([3.6, 1.2, 0]),
      new Text({ text: nameOf(ph), fontSize: 30, color: '#38bdf8' }).moveTo([3.6, 0.4, 0]),
    ];
    scene.add(...info);
  }
};
const dot = new Dot({ point: tip(0, 0), color: '#f59e0b', radius: 0.07 });
dot.addUpdater((m) => { m.moveTo(tip(T.getValue(), P.getValue())); redraw(); });

scene.add(...axes);
redraw();
await scene.play(new FadeIn(title), new FadeIn(dot));
// 1. phi = 0: the field oscillates along the diagonal.
await scene.play(T.animateTo(2 * Math.PI, { duration: 2.5, rateFunc: linear }));
// 2. phi grows to pi/2: the line opens into an ellipse and then a circle.
await scene.play(P.animateTo(Math.PI / 2, { duration: 4, rateFunc: linear }), T.animateTo(8 * Math.PI, { duration: 4, rateFunc: linear }));
const turn = new Text({ text: 'L turns clockwise (view toward the source)', fontSize: 22, color: '#a3e635' }).moveTo([3.6, -0.5, 0]);
await scene.play(new FadeIn(turn), T.animateTo(10 * Math.PI, { duration: 2.5, rateFunc: linear }));
// 3. phi grows to pi: the circle closes into the antidiagonal line.
await scene.play(P.animateTo(Math.PI, { duration: 4, rateFunc: linear }), T.animateTo(16 * Math.PI, { duration: 4, rateFunc: linear }));
dot.clearUpdaters();
redraw();
await scene.wait(1);
```

**Fig. 1** Real electric field vector $(\cos\signal{t}, \cos(\signal{t}+\signal{\varphi_y}))$ at $\mechanical{z} = 0$ (orange arrow) and its full path (blue). As $\signal{\varphi_y}$ increases from $0$ to $\pi$, the path changes from the diagonal line $D$ through ellipses and the circle $L$ to the antidiagonal line $A$.

### Right-Circular Polarization

With the amplitudes $\electric{A_x} = \electric{A_y} = 1$ and the phases $\signal{\varphi_x} = 0$, $\signal{\varphi_y} = -\frac{\pi}{2}$, we get:

$$
\left|R\right> = \frac{1}{\sqrt{2}} \left|H\right> + e^{-i \frac{\pi}{2}} \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|R\right> = \frac{1}{\sqrt{2}} \left|H\right> - i \frac{1}{\sqrt{2}} \left|V\right>
$$

$$
\left|R\right> = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ -i \end{bmatrix}
$$

The same calculation as in the check above gives the real field $(\cos\signal{t}, \sin\signal{t})$. The vector goes from $+x$ to $+y$, so it turns **counterclockwise** when you look toward the source. With the **right** thumb in the direction of travel, the fingers curl in the direction of the turn, so this note calls it *right-handed*.

## Additional Notes

### Conventions

The sign of $i$ in a circular Jones vector depends on two independent choices:

1. **The time convention.** This note uses $e^{i(\signal{\omega} \signal{t} - \signal{k} \mechanical{z})}$. Many physics texts use $e^{i(\signal{k} \mechanical{z} - \signal{\omega} \signal{t})}$. A change of the time convention changes $i$ to $-i$ for the same physical field.
2. **The name of the handedness.** This note names the handedness with the thumb rule along the direction of travel (helicity). This agrees with the convention of the source view, as in IEEE engineering texts. Many optics texts (for example Born & Wolf and Hecht) name the handedness from the view of the receiver: they call a field that turns clockwise, when you look toward the source, *right-circular*.

With the choices of this note, the result is:

$$
L = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ +i \end{bmatrix} \ \ R = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -i \end{bmatrix}
$$

If you change exactly one of the two choices, the names are interchanged:

$$
L = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -i \end{bmatrix} \ \ R = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ +i \end{bmatrix}
$$

If you change both choices, the original result is correct again. Always check the convention of a text before you compare the signs.

### $SU(2)$ Rotation

Turn a linear polarization in physical space step by step through $V \rightarrow D \rightarrow H \rightarrow A \rightarrow V$. Each step turns the field by 45°. After four steps, the field has turned by only 180°, but the polarization has returned to $V$ (with $J \to -J$, a phase shift of half a cycle).

On the [[Pointcaré Sphere|Poincaré sphere]], each of these steps is a quarter turn, so the same path is a full 360° turn. Thus a full turn in polarization space is only half a turn in physical space. This is the same angle doubling as for [[Spinors]].

### Jones Matrices

Optical elements that act linearly on the field are **Jones matrices**. The output Jones vector is the matrix times the input Jones vector. Two examples are polarizers (they let one linear polarization through) and waveplates (lossless retarders that change the phase difference between the components).

**Polarizers** (horizontal and vertical)

$$
\begin{bmatrix}
1 & 0 \\ 0 & 0
\end{bmatrix}
\qquad
\begin{bmatrix}
0 & 0 \\ 0 & 1
\end{bmatrix}
$$

**[[Waveplates]]** (quarter-wave plate with axes along x and y, and the same plate turned by 45°, without a global phase factor)

$$
\begin{bmatrix}
1 & 0 \\ 0 & i
\end{bmatrix}
\qquad
\frac{1}{\sqrt{2}} \begin{bmatrix}
1 & i \\ i & 1
\end{bmatrix}
$$

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\electric{\mathbf E}$, $\electric{E^x}$, $\electric{E^y}$, $\electric{E^z}$ | $\unit{V/m}$ | Electric field | The electric field vector of the wave and its components. |
| $\magnetic{\mathbf B}$ | $\unit{T}$ | Magnetic flux density | The magnetic field of the wave. |
| $\electric{A}$, $\electric{A_x}$, $\electric{A_y}$ | $\unit{V/m}$ | Amplitude | The amplitude of the field and of its x and y components. |
| $J$ | $\unit{V/m}$ | Jones vector | The complex amplitudes of the x and y components; dimensionless ($1$) after normalization. |
| $\signal{\omega}$ | $\unit{rad/s}$ | Angular frequency | The rate of the oscillation in time. |
| $\signal{f}$ | $\unit{Hz}$ | Frequency | The number of cycles per second, $\signal{\omega}/2\pi$. |
| $\signal{k}$ | $\unit{rad/m}$ | Angular wavenumber | The rate of the oscillation in space. |
| $\signal{\lambda}$ | $\unit{m}$ | Wavelength | The length of one spatial cycle, $2\pi/\signal{k}$. |
| $\signal{\varphi}$, $\signal{\varphi_x}$, $\signal{\varphi_y}$ | $\unit{rad}$ | Phase | The phase of the wave and of its x and y components. |
| $\signal{t}$ | $\unit{s}$ | Time | The time at which the field is evaluated. |
| $\mechanical{z}$, $\mechanical{\mathbf x}$ | $\unit{m}$ | Position | The position along the direction of travel and the position vector. |

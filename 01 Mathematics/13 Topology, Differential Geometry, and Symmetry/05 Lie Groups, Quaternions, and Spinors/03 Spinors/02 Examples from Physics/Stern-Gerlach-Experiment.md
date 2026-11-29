---
title: "Stern–Gerlach Experiment"
---

> [!TLDR]
> In the Stern–Gerlach experiment, an inhomogeneous magnetic field splits a beam of silver atoms into exactly two beams, spin-up and spin-down. The two-component spinor describes the result: opposite spin directions in space are orthogonal state vectors, 90° apart in state space.

## The experiment

In 1922, Otto Stern and Walther Gerlach sent a beam of silver atoms from an oven through a magnet. The pole pieces of the magnet have different shapes, so the magnetic field is **inhomogeneous**: its strength $\magnetic{B_z}$ changes along $z$.

An atom with the magnetic moment $\magnetic{\boldsymbol\mu}$ has the energy $-\magnetic{\boldsymbol\mu}\cdot\magnetic{\mathbf B}$ in the field. In an inhomogeneous field, the atom feels a force along the gradient. The main component is

$$
\mechanical{F_z} = \magnetic{\mu_z}\,\frac{\partial \magnetic{B_z}}{\partial \mechanical{z}} .
$$

A homogeneous field only turns the moment and gives no net force. Thus the gradient is necessary.

**Classical prediction.** The magnetic moments in the oven point in random directions. Thus $\magnetic{\mu_z}$ can have every value between $-|\magnetic{\boldsymbol\mu}|$ and $+|\magnetic{\boldsymbol\mu}|$, and the beam should spread into one continuous band on the screen.

**Observation.** The beam splits into **two separate spots**, one above and one below the original direction. There is nothing in between.

**Interpretation.** A silver atom has one outer electron (5s) with no orbital angular momentum. The magnetic moment comes from the spin of this electron, and its z component has only two values, $\magnetic{\mu_z} \approx \mp\magnetic{\mu_B}$ (spin $+\frac{\mechanical{\hbar}}{2}$ or $-\frac{\mechanical{\hbar}}{2}$ along $z$). The two spots are the two spin states:

- spin-up $\ket{\uparrow}$ (spin $+\frac{\mechanical{\hbar}}{2}$ along $z$), and
- spin-down $\ket{\downarrow}$ (spin $-\frac{\mechanical{\hbar}}{2}$ along $z$).

The measurement along $z$ has only two results, so the spin state is a vector in a space with two complex dimensions (see [[Vector Representation of Spinors in Physics]] and [[Spin Angular Momentum]]).

## 180° in space, 90° in state space

Spin-up and spin-down point in **opposite directions in physical space** (180° apart). But in the **abstract state space** they are **orthogonal vectors** (90° apart):

$$
\braket{\uparrow|\downarrow} = 0 .
$$

Why orthogonal? Use the **Born rule**: the probability to find the system in the state $\ket{\beta}$ when it is in the state $\ket{\alpha}$ is

$$
P = |\braket{\beta|\alpha}|^2 .
$$

An atom from the upper beam never goes into the lower beam of a second z magnet. Thus $P = 0$, and the two states must be orthogonal. The Born rule gives the probability, and orthogonality follows from the experimental fact that the two results exclude each other.

The relation between the two spaces is a **half angle**. A spin that points in the direction at the angle $\signal{\theta}$ from $+z$ (in the x–z plane) has the state

$$
\ket{\signal{\theta}} = \cos\frac{\signal{\theta}}{2}\,\ket{\uparrow} + \sin\frac{\signal{\theta}}{2}\,\ket{\downarrow} .
$$

- $\signal{\theta} = 0$ (up) gives $\ket{\uparrow}$.
- $\signal{\theta} = 90°$ ($+x$) gives $\ket{\uparrow_x} = \frac{1}{\sqrt2}\left(\ket{\uparrow} + \ket{\downarrow}\right)$, at 45° in state space.
- $\signal{\theta} = 180°$ (down) gives $\ket{\downarrow}$, at 90° in state space.

Thus a turn by 180° in space is a turn by only 90° in state space. A full turn by 360° in space gives $\cos(180°)\ket{\uparrow} = -\ket{\uparrow}$: the state changes its sign. This is the characteristic property of [[Spinors]]. The vectors $\ket{\uparrow}$, $\ket{\downarrow}$, $-\ket{\uparrow}$, and $-\ket{\downarrow}$ are 90° apart in state space.

```graph
bounds: [-1.7, 1.75, 5.3, -1.9]
height: 365
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: curve, def: [f:cos(x), f:sin(x), 0, 6.283185307], att: {strokeColor: '#aeb4b8', strokeWidth: 1, dash: 2, fixed: true}},
  {type: curve, def: [f:sin(x), f:cos(x), 0, 3.141592654], att: {strokeColor: '#6b7280', strokeWidth: 2, fixed: true}},
  {type: line, def: [[0, 0], [0, 1]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, 0], [1, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2f9e44', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0, 0], [0, -1]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d9480f', strokeWidth: 3, fixed: true}},
  {type: text, def: [0, 1.55, 'Physical space (x–z plane)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.1, 1.15, '↑  θ = 0°'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [1.1, 0.15, '+x  θ = 90°'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2f9e44'}},
  {type: text, def: [0.1, -1.2, '↓  θ = 180°'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#d9480f'}},
  {type: line, def: [[2.8, -0.9], [4.7, -0.9]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, fixed: true}},
  {type: line, def: [[3.0, -1.1], [3.0, 0.75]], att: {straightFirst: false, straightLast: false, strokeColor: '#aeb4b8', strokeWidth: 1, fixed: true}},
  {type: curve, def: [f:3+1.3*cos(x), f:-0.9+1.3*sin(x), 0, 1.570796327], att: {strokeColor: '#6b7280', strokeWidth: 2, fixed: true}},
  {type: line, def: [[3.0, -0.9], [4.3, -0.9]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[3.0, -0.9], [3.9192, 0.0192]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2f9e44', strokeWidth: 3, fixed: true}},
  {type: line, def: [[3.0, -0.9], [3.0, 0.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d9480f', strokeWidth: 3, fixed: true}},
  {type: text, def: [3.6, 1.55, 'State space'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.35, -1.15, '|↑⟩'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [4.0, 0.15, '|↑ₓ⟩ = (|↑⟩ + |↓⟩)/√2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2f9e44'}},
  {type: text, def: [3.1, 0.6, '|↓⟩'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#d9480f'}}
]
```

**Fig. 1** The map from a physical spin direction at the angle $\signal{\theta}$ (left) to the state vector $(\cos(\signal{\theta}/2), \sin(\signal{\theta}/2))$ (right). The half circle from up to down in physical space (180°) becomes a quarter circle in state space (90°), so $\ket{\uparrow}$ and $\ket{\downarrow}$ are orthogonal.

## Example: three magnets in sequence

Send the atoms through three Stern–Gerlach magnets in sequence: along $z$, then along $x$, then along $z$ again. After each magnet, block one beam.

1. **First magnet (z).** The unpolarized beam splits into $\ket{\uparrow}$ and $\ket{\downarrow}$, each with probability $\frac12$. Block $\ket{\downarrow}$. Only $\ket{\uparrow}$ continues.
2. **Second magnet (x).** Write $\ket{\uparrow}$ in the x basis:
   $$
   \ket{\uparrow} = \frac{1}{\sqrt2}\left(\ket{\uparrow_x} + \ket{\downarrow_x}\right), \qquad \ket{\downarrow_x} = \frac{1}{\sqrt2}\left(\ket{\uparrow} - \ket{\downarrow}\right).
   $$
   The Born rule gives $P(\uparrow_x) = |\braket{\uparrow_x|\uparrow}|^2 = \frac12$ and $P(\downarrow_x) = \frac12$. Block $\ket{\downarrow_x}$. Only $\ket{\uparrow_x}$ continues.
3. **Third magnet (z).** Now the state is $\ket{\uparrow_x} = \frac{1}{\sqrt2}\left(\ket{\uparrow} + \ket{\downarrow}\right)$. Thus $P(\uparrow) = P(\downarrow) = \frac12$.

**Result.** The state $\ket{\downarrow}$ was removed after the first magnet, but it **comes back** after the third magnet. The x measurement prepared the new state $\ket{\uparrow_x}$, which has equal parts of $\ket{\uparrow}$ and $\ket{\downarrow}$. The information about $z$ is lost. Of the atoms that leave the oven, $\frac12 \cdot \frac12 \cdot \frac12 = \frac18$ arrive in each of the two final spots.

Prediction check: if you remove the second magnet, the third magnet gives only $\ket{\uparrow}$, because $|\braket{\downarrow|\uparrow}|^2 = 0$.

```manim
const { Line, Rectangle, Dot, Text, Create, FadeIn } = manim;

// Block diagram: each box measures spin along one axis and has two output ports.
// The end views below show the real orientation of the two spots on a screen.
const lbl = (txt, p, size, color) => new Text({ text: txt, fontSize: size, color: color }).moveTo(p);
const beam = (a, b, color) => new Line({ start: a, end: b, color: color, strokeWidth: 4 });
const box = (x, y, name) => [
  new Rectangle({ width: 1.3, height: 0.9, color: '#9ca3af', fillOpacity: 0.15 }).moveTo([x, y, 0]),
  lbl(name, [x, y, 0], 24, '#ffffff'),
];
const stop = (p) => new Line({ start: [p[0], p[1] - 0.22, 0], end: [p[0], p[1] + 0.22, 0], color: '#ef4444', strokeWidth: 8 });
const screen = (x, title) => [
  new Rectangle({ width: 1.8, height: 1.8, color: '#6b7280', fillOpacity: 0.08 }).moveTo([x, -2.2, 0]),
  lbl(title, [x, -0.95, 0], 20, '#bbbbbb'),
];
const spot = (p) => new Dot({ point: p, color: '#f59e0b', radius: 0.13 });

const y1 = 0.9, y2 = 1.6, y3 = 2.3;
const oven = [new Rectangle({ width: 0.9, height: 0.6, color: '#f97316', fillOpacity: 0.3 }).moveTo([-6.3, y1, 0]), lbl('oven', [-6.3, y1 - 0.6, 0], 20, '#f97316')];
const b1 = box(-4.6, y1, 'SG z'), b2 = box(-1.4, y2, 'SG x'), b3 = box(1.8, y3, 'SG z');
const s1 = screen(-4.2, 'after SG z'), s2 = screen(-0.8, 'after SG x'), s3 = screen(2.6, 'after SG z');

// Stage 1: z magnet splits the beam into up and down.
await scene.play(...oven.map((m) => new FadeIn(m)), ...b1.map((m) => new FadeIn(m)));
await scene.play(new Create(beam([-5.85, y1, 0], [-5.25, y1, 0], '#f59e0b'), { duration: 0.6 }));
await scene.play(
  new Create(beam([-3.95, y1, 0], [-2.75, y2, 0], '#f59e0b')),
  new Create(beam([-3.95, y1, 0], [-2.75, y1 - 0.7, 0], '#f59e0b')),
  ...s1.map((m) => new FadeIn(m)),
);
await scene.play(new FadeIn(spot([-4.2, -1.75, 0])), new FadeIn(spot([-4.2, -2.65, 0])),
  new FadeIn(lbl('z up  ½', [-2.6, -1.75, 0], 20, '#ffffff')), new FadeIn(lbl('z down  ½', [-2.6, -2.65, 0], 20, '#ffffff')));
await scene.play(new FadeIn(stop([-2.7, y1 - 0.7, 0])), new FadeIn(lbl('blocked', [-2.7, y1 - 1.1, 0], 18, '#ef4444')));

// Stage 2: the selected up beam enters an x magnet and splits again.
await scene.play(new Create(beam([-2.75, y2, 0], [-2.05, y2, 0], '#f59e0b'), { duration: 0.5 }), ...b2.map((m) => new FadeIn(m)));
await scene.play(
  new Create(beam([-0.75, y2, 0], [0.45, y3, 0], '#a3e635')),
  new Create(beam([-0.75, y2, 0], [0.45, y2 - 0.7, 0], '#a3e635')),
  ...s2.map((m) => new FadeIn(m)),
);
await scene.play(new FadeIn(spot([-1.25, -2.2, 0])), new FadeIn(spot([-0.35, -2.2, 0])),
  new FadeIn(lbl('−x  ½      +x  ½', [-0.8, -3.4, 0], 20, '#ffffff')));
await scene.play(new FadeIn(stop([0.5, y2 - 0.7, 0])), new FadeIn(lbl('blocked', [0.5, y2 - 1.1, 0], 18, '#ef4444')));

// Stage 3: the +x beam enters a z magnet: spin-down appears again.
await scene.play(new Create(beam([0.45, y3, 0], [1.15, y3, 0], '#a3e635'), { duration: 0.5 }), ...b3.map((m) => new FadeIn(m)));
await scene.play(
  new Create(beam([2.45, y3, 0], [3.65, y3 + 0.7, 0], '#38bdf8')),
  new Create(beam([2.45, y3, 0], [3.65, y3 - 0.7, 0], '#38bdf8')),
  ...s3.map((m) => new FadeIn(m)),
);
await scene.play(new FadeIn(spot([2.6, -1.75, 0])), new FadeIn(spot([2.6, -2.65, 0])),
  new FadeIn(lbl('z up  ½', [4.2, -1.75, 0], 20, '#ffffff')), new FadeIn(lbl('z down  ½', [4.2, -2.65, 0], 20, '#ffffff')));
await scene.play(new FadeIn(lbl('z down returns', [6.0, -2.2, 0], 20, '#38bdf8')));
await scene.wait(1.5);
```

**Fig. 2** Three Stern–Gerlach magnets in sequence (block diagram: each box has one output for each result). The end views below show the spots on a screen: a z magnet splits the beam vertically, and an x magnet, turned by 90°, splits it horizontally. After the z, x, z sequence, the blocked state $\ket{\downarrow}$ appears again with probability $\frac12$.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{F_z}$ | $\unit{N}$ | Force | The z component of the force on an atom in the inhomogeneous field. |
| $\magnetic{\boldsymbol\mu}$, $\magnetic{\mu_z}$ | $\unit{J/T}$ | Magnetic moment | The magnetic moment of the atom and its z component. |
| $\magnetic{\mu_B}$ | $\unit{J/T}$ | Bohr magneton | The natural unit of the magnetic moment of an electron, about $9.27\times10^{-24}\,\unit{J/T}$. |
| $\magnetic{\mathbf B}$, $\magnetic{B_z}$ | $\unit{T}$ | Magnetic flux density | The magnetic field of the magnet and its z component. |
| $\mechanical{z}$ | $\unit{m}$ | Position | The coordinate along the field gradient. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | The unit of angular momentum; the spin components are $\pm\mechanical{\hbar}/2$. |
| $\signal{\theta}$ | $\unit{rad}$ | Spin direction angle | The angle between the spin direction and the $+z$ axis. |
| $P$ | $1$ | Probability | The probability of a measurement result. |

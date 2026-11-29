---
title: "Creation and Annihilation Operators"
---

> [!TLDR]
> Ladder operators turn the harmonic-oscillator problem into operator algebra. The commutator $[\hat a,\hat a^\dagger]=1$, the factorized Hamiltonian, and a lowest state give equally spaced levels $\energy{E_n}=\mechanical{\hbar}\signal{\omega}(n+\tfrac12)$.

A powerful application of commutators is the algebraic solution of the quantum harmonic oscillator. This method does not solve a differential equation. It uses only the canonical commutator $[\hat x,\hat p]=i\mechanical{\hbar}$ and the form of the Hamiltonian

$$
\hat H=\frac{\hat p^2}{2\mechanical{m}}+\frac12\mechanical{m}\signal{\omega}^2\hat x^2 .
$$

## Strategy

The idea is to factor $\hat H$ like $u^2+v^2=(u-iv)(u+iv)$ for numbers. For operators, the factorization is not exact, because $\hat x$ and $\hat p$ do not commute. The commutator gives a constant remainder. The steps are:

1. Define a lowering operator $\hat a$ and its adjoint $\hat a^\dagger$.
2. Write $\hat H$ as a constant times $\hat a^\dagger\hat a$, plus a constant.
3. Show that $\hat a^\dagger$ raises and $\hat a$ lowers the energy by one step $\mechanical{\hbar}\signal{\omega}$.
4. Show that lowering must stop at a lowest state, because a squared norm cannot be negative.

**Assumptions.** The mass $\mechanical{m}$ and the angular frequency $\signal{\omega}$ are positive. The commutators are computed on a common domain of oscillator states. Neither ladder operator is bounded on the full Hilbert space.

The zero-frequency limit is not obtained by substituting $\signal{\omega}=0$ into the ladder definitions. Their coefficients become singular, and the confining oscillator changes into a different spectral problem (the free particle, with a continuous spectrum).

## Ladder operators

Define the **ladder operators**:

$$
\hat a=\sqrt{\frac{\mechanical{m}\signal{\omega}}{2\mechanical{\hbar}}}\hat x
+\frac{i}{\sqrt{2\mechanical{m}\mechanical{\hbar}\signal{\omega}}}\hat p,
$$

$$
\hat a^\dagger=\sqrt{\frac{\mechanical{m}\signal{\omega}}{2\mechanical{\hbar}}}\hat x
-\frac{i}{\sqrt{2\mechanical{m}\mechanical{\hbar}\signal{\omega}}}\hat p.
$$

The two coefficients make both terms dimensionless: $\sqrt{\mechanical{\hbar}/(\mechanical{m}\signal{\omega})}$ is the natural length of the oscillator, and $\sqrt{\mechanical{m}\mechanical{\hbar}\signal{\omega}}$ is its natural momentum. Thus $\hat a$ and $\hat a^\dagger$ are dimensionless. They are not Hermitian, so they are not observables.

The sum and the difference of the two definitions give the inverse relations:

$$
\hat x=\sqrt{\frac{\mechanical{\hbar}}{2\mechanical{m}\signal{\omega}}}\left(\hat a+\hat a^\dagger\right),
\qquad
\hat p=i\sqrt{\frac{\mechanical{m}\mechanical{\hbar}\signal{\omega}}{2}}\left(\hat a^\dagger-\hat a\right).
$$

These relations let you write any function of $\hat x$ and $\hat p$ in terms of ladder operators.

## Example — The commutator [â, â†]

Using the definitions and the canonical relation,

$$
\begin{aligned}
[\hat a,\hat a^\dagger]
&=\frac{\mechanical{m}\signal{\omega}}{2\mechanical{\hbar}}[\hat x,\hat x]
-\frac{i}{2\mechanical{\hbar}}[\hat x,\hat p]
+\frac{i}{2\mechanical{\hbar}}[\hat p,\hat x]
+\frac1{2\mechanical{m}\mechanical{\hbar}\signal{\omega}}[\hat p,\hat p]\\
&=0-\frac{i}{2\mechanical{\hbar}}(i\mechanical{\hbar})
+\frac{i}{2\mechanical{\hbar}}(-i\mechanical{\hbar})+0\\
&=\frac12+\frac12=1.
\end{aligned}
$$

The scalar $1$ here denotes the identity operator, so $[\hat a,\hat a^\dagger]=\hat I$. Each factor of $i$ from the ladder definitions combines with the factor $i$ in $[\hat x,\hat p]=i\mechanical{\hbar}$ to give a real, positive term.

## Example — Factorizing the Hamiltonian

Multiply $\hat a^\dagger$ by $\hat a$ and keep the operator order:

$$
\begin{aligned}
\hat a^\dagger\hat a
&=\frac{\mechanical{m}\signal{\omega}}{2\mechanical{\hbar}}\hat x^2
+\frac{1}{2\mechanical{m}\mechanical{\hbar}\signal{\omega}}\hat p^2
+\frac{i}{2\mechanical{\hbar}}\left(\hat x\hat p-\hat p\hat x\right)\\
&=\frac{\mechanical{m}\signal{\omega}}{2\mechanical{\hbar}}\hat x^2
+\frac{1}{2\mechanical{m}\mechanical{\hbar}\signal{\omega}}\hat p^2
+\frac{i}{2\mechanical{\hbar}}[\hat x,\hat p].
\end{aligned}
$$

The first two terms are $\hat H/(\mechanical{\hbar}\signal{\omega})$. The last term is $\frac{i}{2\mechanical{\hbar}}(i\mechanical{\hbar})=-\frac12$. This is the remainder that the non-commuting factors leave. Thus

$$
\hat a^\dagger\hat a=\frac{\hat H}{\mechanical{\hbar}\signal{\omega}}-\frac12\hat I,
$$

and the Hamiltonian becomes

$$
\hat H=\mechanical{\hbar}\signal{\omega}
\left(\hat a^\dagger\hat a+\frac12\hat I\right).
$$

Define the **number operator** $\hat N=\hat a^\dagger\hat a$. It is Hermitian, and $\hat H=\mechanical{\hbar}\signal{\omega}(\hat N+\tfrac12)$. Therefore an eigenstate of $\hat N$ with eigenvalue $n$ is an energy eigenstate with energy $\mechanical{\hbar}\signal{\omega}(n+\tfrac12)$. The problem is now: which values can $n$ have?

## Ladder steps and the lowest state

**Step 1: commutators with $\hat N$.** With $[\hat A\hat B,\hat C]=\hat A[\hat B,\hat C]+[\hat A,\hat C]\hat B$ and $[\hat a,\hat a^\dagger]=1$,

$$
[\hat N,\hat a]=[\hat a^\dagger,\hat a]\hat a=-\hat a,
\qquad
[\hat N,\hat a^\dagger]=\hat a^\dagger[\hat a,\hat a^\dagger]=\hat a^\dagger .
$$

**Step 2: the ladder action.** Let $\hat N|n\rangle=n|n\rangle$. Then

$$
\hat N\hat a|n\rangle=\left(\hat a\hat N-\hat a\right)|n\rangle=(n-1)\,\hat a|n\rangle,
\qquad
\hat N\hat a^\dagger|n\rangle=\left(\hat a^\dagger\hat N+\hat a^\dagger\right)|n\rangle=(n+1)\,\hat a^\dagger|n\rangle .
$$

So $\hat a|n\rangle$ is either zero or an eigenstate with eigenvalue $n-1$. Similarly, $\hat a^\dagger|n\rangle$ is an eigenstate with eigenvalue $n+1$. Each step changes the energy by exactly $\mechanical{\hbar}\signal{\omega}$. This is why $\hat a$ is the **annihilation** (lowering) operator and $\hat a^\dagger$ is the **creation** (raising) operator.

**Step 3: the eigenvalues are not negative.** For a normalized $|n\rangle$,

$$
\left\lVert\hat a|n\rangle\right\rVert^2=\langle n|\hat a^\dagger\hat a|n\rangle=\langle n|\hat N|n\rangle=n\ge0 .
$$

**Step 4: lowering must stop.** Repeated lowering would give the eigenvalues $n-1, n-2,\ldots$, which eventually become negative. Step 3 forbids this. The only way out is that the sequence reaches a state $|0\rangle$ with

$$
\hat a|0\rangle=0 .
$$

Then the norm in Step 3 is zero, so $n=0$ for this state. If $n$ were not an integer, the sequence would jump from a value between $0$ and $1$ to a negative value without reaching zero. Thus $n$ must be a non-negative integer.

**Step 5: the spectrum.** Starting from $|0\rangle$, the raising operator gives all the higher states. The energy eigenvalues are

$$
\energy{E_n}=\mechanical{\hbar}\signal{\omega}\left(n+\frac12\right),
\qquad n=0,1,2,\ldots.
$$

The spectrum contains infinitely many equally spaced levels with spacing $\mechanical{\hbar}\signal{\omega}$. The lowest level has the **zero-point energy** $\energy{E_0}=\mechanical{\hbar}\signal{\omega}/2$. It comes from the remainder $\tfrac12$ in the factorized Hamiltonian: the norm $\lVert\hat a|0\rangle\rVert^2$ is zero, but the remainder is not.

The commutator alone does not give this spectrum. The derivation also uses the factorized form of $\hat H$, the positivity of $\hat a^\dagger\hat a$, and the condition that physical states are normalizable, which gives a lowest state.

```graph
bounds: [-4.3, 5.6, 4.3, -0.75]
height: 480
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-3.6, 0], [3.7, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: line, def: [[0, 0], [0, 5.3]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#555555', strokeWidth: 1.2}},
  {type: functiongraph, def: [f:0.5*x**2, -3.16, 3.16], att: {strokeColor: '#4b5563', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[-1, 0.5], [1, 0.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 2.5}},
  {type: line, def: [[-1.7321, 1.5], [1.7321, 1.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 2.5}},
  {type: line, def: [[-2.2361, 2.5], [2.2361, 2.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 2.5}},
  {type: line, def: [[-2.6458, 3.5], [2.6458, 3.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 2.5}},
  {type: line, def: [[-3, 4.5], [3, 4.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6a3d9a', strokeWidth: 2.5}},
  {type: line, def: [[0.45, 0.58], [0.45, 1.42]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#25834c', strokeWidth: 2}},
  {type: line, def: [[0.45, 1.58], [0.45, 2.42]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#25834c', strokeWidth: 2}},
  {type: line, def: [[0.45, 2.58], [0.45, 3.42]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#25834c', strokeWidth: 2}},
  {type: line, def: [[0.45, 3.58], [0.45, 4.42]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#25834c', strokeWidth: 2}},
  {type: line, def: [[-0.45, 4.42], [-0.45, 3.58]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b22222', strokeWidth: 2}},
  {type: line, def: [[-0.45, 3.42], [-0.45, 2.58]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b22222', strokeWidth: 2}},
  {type: line, def: [[-0.45, 2.42], [-0.45, 1.58]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b22222', strokeWidth: 2}},
  {type: line, def: [[-0.45, 1.42], [-0.45, 0.58]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b22222', strokeWidth: 2}},
  {type: text, def: [0.58, 3.0, 'â†'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', strokeColor: '#25834c'}},
  {type: text, def: [-0.58, 3.0, 'â'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [3.25, 4.5, 'n = 4'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.9, 3.5, 'n = 3'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.5, 2.5, 'n = 2'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.0, 1.5, 'n = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [1.25, 0.5, 'n = 0'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-1.15, 0.5, 'ℏω/2'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', strokeColor: '#6a3d9a'}},
  {type: text, def: [-3, -0.3, '−3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3, -0.3, '3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.75, 0.3, 'x / √(ℏ/(mω))'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.12, 5.35, 'E / (ℏω)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 10.2** Harmonic-oscillator potential $\energy{V}=\tfrac12x^2$ (gray) in units of $\mechanical{\hbar}\signal{\omega}$ and $\sqrt{\mechanical{\hbar}/(\mechanical{m}\signal{\omega})}$, with the levels $\energy{E_n}=n+\tfrac12$ for $n=0,\ldots,4$ (purple). Each level ends at the classical turning points. The raising operator $\hat a^\dagger$ (green) moves one step up, and the lowering operator $\hat a$ (red) moves one step down. The lowest level lies $\mechanical{\hbar}\signal{\omega}/2$ above the potential minimum.

## Normalized ladder action

The norm in Step 3 also fixes the coefficients. Since $\lVert\hat a|n\rangle\rVert^2=n$ and $\lVert\hat a^\dagger|n\rangle\rVert^2=\langle n|\hat a\hat a^\dagger|n\rangle=\langle n|(\hat N+1)|n\rangle=n+1$, the normalized states satisfy (with a real, positive phase convention)

$$
\hat a|n\rangle=\sqrt{n}\,|n-1\rangle,
\qquad
\hat a^\dagger|n\rangle=\sqrt{n+1}\,|n+1\rangle,
\qquad
|n\rangle=\frac{(\hat a^\dagger)^n}{\sqrt{n!}}|0\rangle .
$$

The factor $\sqrt{n}$ makes $\hat a|0\rangle=0$ automatic: the ladder has no rung below $n=0$.

```manim
const { Axes, Line, Dot, Text, Create, FadeIn, FadeOut, Indicate, Flash } = manim;

const axes = new Axes({
    xRange: [-3.4, 3.4, 1],
    yRange: [0, 5, 1],
    xLength: 7,
    yLength: 5.6,
    tips: false,
});
axes.shift([-1.2, 0, 0]);
const well = axes.plot((x) => 0.5 * x * x, { xRange: [-3.16, 3.16], color: "#9ca3af", strokeWidth: 3 });
scene.add(axes);
await scene.play(new Create(well, { duration: 1 }));

const levels = [];
for (let n = 0; n <= 4; n++) {
    const e = n + 0.5;
    const xt = Math.sqrt(2 * e);
    levels.push(new Line({ start: axes.c2p(-xt, e), end: axes.c2p(xt, e), color: "#a78bfa", strokeWidth: 4 }));
}
await scene.play(...levels.map((l) => new Create(l, { duration: 1 })));

const rungLabel = (n) => new Text({ text: "n = " + n, fontSize: 30, color: "#ffffff" }).moveTo([4.3, axes.c2p(0, n + 0.5)[1], 0]);
const dot = new Dot({ point: axes.c2p(0, 0.5), color: "#facc15", radius: 0.14 });
let label = rungLabel(0);
let op = new Text({ text: "start in |0⟩", fontSize: 30, color: "#facc15" }).moveTo([4.6, 3.2, 0]);
await scene.play(new FadeIn(dot), new FadeIn(label), new FadeIn(op));

const step = async (n, text, color) => {
    const next = rungLabel(n);
    const nextOp = new Text({ text: text, fontSize: 30, color: color }).moveTo([4.6, 3.2, 0]);
    await scene.play(
        dot.animate.moveTo(axes.c2p(0, n + 0.5)),
        new FadeOut(label), new FadeIn(next),
        new FadeOut(op), new FadeIn(nextOp)
    );
    label = next;
    op = nextOp;
};

for (let n = 1; n <= 4; n++) { await step(n, "apply â†: up ℏω", "#4ade80"); }
await scene.wait(0.4);
for (let n = 3; n >= 0; n--) { await step(n, "apply â: down ℏω", "#f87171"); }
await scene.wait(0.4);

const stop = new Text({ text: "â|0⟩ = 0: no lower rung", fontSize: 30, color: "#f87171" }).moveTo([4.3, 3.2, 0]);
const zp = new Text({ text: "E₀ = ℏω/2 > 0", fontSize: 30, color: "#a78bfa" }).moveTo([4.3, 2.4, 0]);
await scene.play(new FadeOut(op), new FadeIn(stop), new Flash(dot, { color: "#f87171" }));
await scene.play(new FadeIn(zp), new Indicate(levels[0]));
await scene.wait(1.5);
```

**Fig. 10.3** Ladder animation. The marker starts in the ground state $|0\rangle$, climbs one level for each application of $\hat a^\dagger$, and descends one level for each application of $\hat a$. At $n=0$ the lowering stops because $\hat a|0\rangle=0$. The lowest level stays $\mechanical{\hbar}\signal{\omega}/2$ above the bottom of the well.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | The oscillator mass. |
| $\signal{\omega}$ | $\unit{s^{-1}}$ | Angular frequency | The oscillator angular frequency. |
| $\mechanical{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | The constant that sets the energy spacing. |
| $\energy{E_n}$ | $\unit{J}$ | Energy | The energy of the oscillator level labelled $n$. |
| $\energy{V}$ | $\unit{J}$ | Potential energy | The oscillator potential $\tfrac12\mechanical{m}\signal{\omega}^2x^2$, plotted in units of $\mechanical{\hbar}\signal{\omega}$. |

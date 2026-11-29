---
title: "Standard Model"
---

> [!TLDR]
> The Standard Model Lagrangian combines the $SU(3)_C\times SU(2)_L\times U(1)_Y$ gauge fields, the quark and lepton fields, the Higgs doublet, and the Yukawa couplings. The Higgs vacuum value breaks the electroweak symmetry and gives masses to the $W$ and $Z$ bosons and to the fermions.

The **Lagrangian of the Standard Model (SM)** is the central object from which all equations of motion and interaction rules for fundamental particles follow. It encodes both the **gauge symmetries** and the **field content** of the model. Gravity is not part of it.

The construction follows one rule. Start with free matter fields. Require that the Lagrangian stays invariant under *local* transformations of the gauge group. This requirement forces gauge fields and fixes how they couple to matter (see [[3.5 Phase Invariance in Field Theory]]). Gauge invariance also forbids explicit mass terms for the gauge bosons and for the chiral fermions. A scalar field with a nonzero vacuum value then supplies these masses (see [[11.9 The Higgs Mechanism]]).

### Structure overview

The SM Lagrangian is typically decomposed as

$$
\energy{\mathcal{L}_{\text{SM}}} =
\energy{\mathcal{L}_{\text{gauge}}} +
\energy{\mathcal{L}_{\text{fermion}}} +
\energy{\mathcal{L}_{\text{Higgs}}} +
\energy{\mathcal{L}_{\text{Yukawa}}}.
\tag{1}
$$

Each term has a clear physical meaning:

| Term | Meaning | Contains |
| --- | --- | --- |
| $\energy{\mathcal{L}_{\text{gauge}}}$ | Dynamics of gauge fields | Field-strength tensors for $SU(3)\times SU(2)\times U(1)$ |
| $\energy{\mathcal{L}_{\text{fermion}}}$ | Kinetic terms of quarks and leptons | Covariant derivatives that couple them to gauge bosons |
| $\energy{\mathcal{L}_{\text{Higgs}}}$ | Scalar field dynamics and symmetry breaking | Higgs potential and kinetic term |
| $\energy{\mathcal{L}_{\text{Yukawa}}}$ | Fermion mass and mixing terms | Couplings between fermions and the Higgs field |

### Gauge symmetry

The Standard Model gauge group is

$$
SU(3)_C \times SU(2)_L \times U(1)_Y,
\tag{2}
$$

with the corresponding gauge fields:

| Group | Gauge field | Field strength | Coupling constant | Force |
| --- | --- | --- | --- | --- |
| $SU(3)_C$ | $G_\mu^a$, $a=1,\dots,8$ | $G_{\mu\nu}^a$ | $g_s$ | Strong (color) |
| $SU(2)_L$ | $W_\mu^i$, $i=1,2,3$ | $W_{\mu\nu}^i$ | $g$ | Weak isospin |
| $U(1)_Y$ | $B_\mu$ | $B_{\mu\nu}$ | $g'$ | Hypercharge |

The number of gauge fields equals the number of generators of each group: $8+3+1=12$.

## Gauge field terms

$$
\energy{\mathcal{L}_{\text{gauge}}} =
- \frac{1}{4} G_{\mu\nu}^a G^{a\mu\nu}
- \frac{1}{4} W_{\mu\nu}^i W^{i\mu\nu}
- \frac{1}{4} B_{\mu\nu} B^{\mu\nu}
\tag{3}
$$

with

$$
\begin{aligned}
G_{\mu\nu}^a &= \partial_\mu G_\nu^a - \partial_\nu G_\mu^a + g_s f^{abc} G_\mu^b G_\nu^c, \\
W_{\mu\nu}^i &= \partial_\mu W_\nu^i - \partial_\nu W_\mu^i + g \epsilon^{ijk} W_\mu^j W_\nu^k, \\
B_{\mu\nu} &= \partial_\mu B_\nu - \partial_\nu B_\mu .
\end{aligned}
\tag{4}
$$

The quadratic parts of (3) describe free massless gauge bosons. In the non-abelian groups, the extra terms $g_sf^{abc}G^bG^c$ and $g\epsilon^{ijk}W^jW^k$ make the gauge bosons interact with each other. Gluons carry color charge, but the hypercharge field $B_\mu$ has no self-interaction.

### Fermion kinetic terms and gauge interactions

Fermions fall into left- and right-handed multiplets. "Left-handed" refers to chirality, not to helicity. One generation contains

$$
Q_L = \begin{pmatrix} u_L \\ d_L \end{pmatrix},\quad u_R,\quad d_R,
\qquad
L_L = \begin{pmatrix} \nu_L \\ e_L \end{pmatrix},\quad e_R .
\tag{5}
$$

The left-handed fields form $SU(2)_L$ doublets. Only they couple to the $W$ bosons. The right-handed fields are $SU(2)_L$ singlets. They couple to the $Z$ boson and the photon through their hypercharge. The SM has three generations with the same structure.

Each multiplet couples to the gauge fields via the **covariant derivative**

$$
D_\mu = \partial_\mu
- i g_s T^a G_\mu^a
- i g \frac{\tau^i}{2} W_\mu^i
- i g' Y B_\mu .
\tag{6}
$$

A term acts only on fields that carry the corresponding charge. The $G$ term acts only on quarks, the $W$ term only on the left-handed doublets, and the $B$ term on every field with hypercharge $Y\ne0$. Then

$$
\energy{\mathcal{L}_{\text{fermion}}} = \sum_{\text{fermions}} \bar{\psi}\, i \gamma^\mu D_\mu \psi .
\tag{7}
$$

This term includes **all gauge–fermion interactions** (photon, $W$, $Z$, and gluon couplings). For example, expand $D_\mu$ in (7). The $-ig'YB_\mu$ part gives the interaction term $g'Y\bar\psi\gamma^\mu\psi B_\mu$, a current times a gauge field, as in quantum electrodynamics.

### Higgs sector

The Higgs field is an $SU(2)_L$ doublet of complex scalar fields with hypercharge $Y = +\frac{1}{2}$:

$$
\phi = \begin{pmatrix} \phi^+ \\ \phi^0 \end{pmatrix}.
\tag{8}
$$

Its Lagrangian is

$$
\energy{\mathcal{L}_{\text{Higgs}}} =
(D_\mu \phi)^\dagger (D^\mu \phi)
- \energy{\mu}^2 \phi^\dagger \phi
- \lambda (\phi^\dagger \phi)^2 ,
\tag{9}
$$

so the potential is $\energy{V}(\phi)=\energy{\mu}^2\phi^\dagger\phi+\lambda(\phi^\dagger\phi)^2$ with $\lambda>0$. The sign of $\energy{\mu}^2$ decides the shape of the potential:

- For $\energy{\mu}^2>0$ the potential is a bowl with its minimum at $\phi=0$. The vacuum has the full symmetry.
- For $\energy{\mu}^2<0$ the point $\phi=0$ is a local maximum. The minima form a continuous set at $\phi^\dagger\phi=-\energy{\mu}^2/(2\lambda)$. In one complex direction this set is a circle at the bottom of a "Mexican hat" (Fig. 1).

```graph3d
bounds: [-5, 4.2, 5, -4.2]
bounds3d: [[-1.7, 1.7], [-1.7, 1.7], [-0.6, 0.45]]
height: 420
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 1.0, visible: false}}
  el: {slider: {start: 0.42, visible: false}}
  depthOrder: {enabled: true}
elements: [
  {type: parametricsurface3d, def: ['f(u,v):u*cos(v)', 'f(u,v):u*sin(v)', 'f(u,v):0.5*u**4-u**2', [0, 1.5], [0, 6.2832]], att: {strokeColor: '#2455e6', strokeWidth: 0.8, stepsU: 12, stepsV: 28, fixed: true}},
  {type: curve3d, def: ['f(t):cos(t)', 'f(t):sin(t)', 'f(t):-0.5', [0, 6.2832]], att: {strokeColor: '#d62828', strokeWidth: 3.5, fixed: true}},
  {type: point3d, def: [0, 0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: line3d, def: [[0, 0, 0], [1.75, 0, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 1.75, 0]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: line3d, def: [[0, 0, 0], [0, 0, 0.4]], att: {strokeColor: '#555555', strokeWidth: 1.5, lastArrow: true, fixed: true}},
  {type: text3d, def: [[1.95, 0, 0], 'Re φ'], att: {fontSize: 14, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: text3d, def: [[0, 1.95, 0], 'Im φ'], att: {fontSize: 14, fixed: true, anchorX: 'middle', anchorY: 'middle'}},
  {type: text3d, def: [[0, 0, 0.43], 'V'], att: {fontSize: 14, fixed: true, anchorX: 'middle', anchorY: 'bottom'}},
  {type: text3d, def: [[0.3, -1.25, -0.55], 'minima |φ| = v/√2'], att: {fontSize: 13, fixed: true, color: '#d62828', anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 1** The Higgs potential $\energy{V}=\energy{\mu}^2\lvert\phi\rvert^2+\lambda\lvert\phi\rvert^4$ over the complex plane of one field component, for $\energy{\mu}^2=-1$ and $\lambda=0.5$ (arbitrary units). The surface is drawn for $\lvert\phi\rvert\le1.5$; the vertical scale is stretched. The origin is a local maximum. The red circle at $\lvert\phi\rvert=\energy{v}/\sqrt2=1$ and $\energy{V}=-\energy{\mu}^4/(4\lambda)=-0.5$ is the set of degenerate minima.

The vacuum must select one point on the circle. Every point is equally good, so the choice breaks the symmetry spontaneously. Fig. 2 shows how the change of sign of $\energy{\mu}^2$ turns the stable bowl into the hat and moves the ground state away from $\phi=0$.

```manim
const { Axes, Dot, Text, DashedLine, ValueTracker, Create, FadeIn, linear, smooth } = manim;

// Cross section V(x) = m2 x^2 + lam x^4 along Re(phi), lam = 0.5; m2 goes from +1 to -1.
const lam = 0.5, Vtop = 1.6;
const V = (x, a) => a * x * x + lam * x ** 4;
const xmax = (a) => Math.sqrt((-a + Math.sqrt(a * a + 4 * lam * Vtop)) / (2 * lam));
const ax = new Axes({ xRange: [-2, 2, 0.5], yRange: [-0.8, 1.6, 0.4], xLength: 9, yLength: 5.2,
  axisConfig: { includeNumbers: false } }).shift([0, -0.6, 0]);
const title = new Text({ text: 'V(φ) = μ²|φ|² + λ|φ|⁴,   λ = 0.5', fontSize: 26, color: '#ffffff' }).moveTo([0, 3.4, 0]);
const xLab = new Text({ text: 'Re φ', fontSize: 22 }).moveTo(ax.c2p(2, 0)).shift([0.1, -0.35, 0]);
const yLab = new Text({ text: 'V', fontSize: 22 }).moveTo(ax.c2p(0, 1.6)).shift([0.35, 0, 0]);

const m2 = new ValueTracker(1);
const xb = new ValueTracker(0);
let curve = null, readout = null;
const draw = () => {
  const a = m2.getValue(), xm = xmax(a);
  if (curve) scene.remove(curve, readout);
  curve = ax.plot((x) => V(x, a), { xRange: [-xm, xm], numSamples: 160, color: '#58c4dd', strokeWidth: 4 });
  readout = new Text({ text: 'μ² = ' + (a >= 0 ? '+' : '−') + Math.abs(a).toFixed(2), fontSize: 26, color: '#f4d345' }).moveTo([-4.6, 2.5, 0]);
  scene.add(curve, readout);
};
const ball = new Dot({ point: ax.c2p(0, 0), radius: 0.13, color: '#fc6255' });
ball.addUpdater((m) => {
  const a = m2.getValue(), x = xb.getValue();
  draw();
  m.moveTo(ax.c2p(x, V(x, a))).shift([0, 0.13, 0]);
});

await scene.play(new Create(ax), new FadeIn(title), new FadeIn(xLab), new FadeIn(yLab));
draw();
scene.add(ball);
await scene.wait(1);
// The bowl turns into the hat; the ball now sits on a maximum.
await scene.play(m2.animateTo(-1, { duration: 5, rateFunc: linear }));
const note = new Text({ text: 'φ = 0 is now unstable', fontSize: 22, color: '#fc6255' }).moveTo([3.6, 2.5, 0]);
await scene.play(new FadeIn(note));
await scene.wait(0.8);
// The ball rolls to the minimum at |φ| = v/√2 = 1.
await scene.play(xb.animateTo(1, { duration: 3, rateFunc: smooth }));
ball.clearUpdaters();
const marks = [
  new DashedLine({ start: ax.c2p(1, 0), end: ax.c2p(1, -0.5), color: '#aaaaaa' }),
  new DashedLine({ start: ax.c2p(-1, 0), end: ax.c2p(-1, -0.5), color: '#aaaaaa' }),
  new Text({ text: '|φ| = v/√2 = 1,   V = −μ⁴/4λ = −0.5', fontSize: 22, color: '#ffffff' }).moveTo(ax.c2p(0, -0.72)),
];
await scene.play(...marks.map((m) => new FadeIn(m)));
await scene.wait(2);
```

**Fig. 2** Cross section of the Higgs potential along $\mathrm{Re}\,\phi$ while $\energy{\mu}^2$ changes from $+1$ to $-1$ at fixed $\lambda=0.5$ (arbitrary units). For $\energy{\mu}^2>0$ the ball rests at the symmetric minimum $\phi=0$. For $\energy{\mu}^2<0$ this point becomes a maximum, and the ball rolls to the minimum at $\lvert\phi\rvert=\energy{v}/\sqrt2=1$. The two minima of the cross section are two points of the circle of minima in Fig. 1.

When $\phi$ acquires a vacuum expectation value (VEV)

$$
\langle \phi \rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 0 \\ \energy{v} \end{pmatrix},\qquad
\energy{v} = \sqrt{\frac{-\energy{\mu}^2}{\lambda}} \approx 246\,\unit{GeV},
\tag{10}
$$

the **electroweak symmetry breaks**:

$$
SU(2)_L \times U(1)_Y \to U(1)_{\text{EM}} .
\tag{11}
$$

The value of $\energy{v}$ follows from $d\energy{V}/d\energy{v}=0$ with $\phi^\dagger\phi=\energy{v}^2/2$. Write $\phi=(0,\ (\energy{v}+h)/\sqrt2)^{\mathsf T}$ in unitary gauge. The term quadratic in the Higgs field $h$ is then $-\lambda\energy{v}^2h^2$, so the Higgs boson has the mass $\mechanical{m_H}=\sqrt{2\lambda}\,\energy{v}=\sqrt{-2\energy{\mu}^2}$. The measured $\mechanical{m_H}\approx125\,\unit{GeV}$ gives $\lambda\approx0.13$. The doublet has four real fields. Three of them become the longitudinal polarizations of $W^+$, $W^-$, and $Z^0$. The fourth is the Higgs boson $h$.

### Electroweak mixing

The kinetic term $(D_\mu\phi)^\dagger(D^\mu\phi)$, evaluated at $\langle\phi\rangle$, gives mass terms for combinations of $W^i_\mu$ and $B_\mu$. The charged bosons are

$$
W^\pm_\mu=\frac{W^1_\mu\mp iW^2_\mu}{\sqrt2}.
\tag{12}
$$

The neutral fields $W^3_\mu$ and $B_\mu$ mix through the weak mixing angle $\theta_W$, defined by $\tan\theta_W=g'/g$:

$$
\begin{aligned}
Z_\mu &= \cos\theta_W\,W^3_\mu-\sin\theta_W\,B_\mu,\\
\magnetic{A_\mu} &= \sin\theta_W\,W^3_\mu+\cos\theta_W\,B_\mu .
\end{aligned}
\tag{13}
$$

The combination $Z_\mu$ gets a mass. The photon field $\magnetic{A_\mu}$ stays massless, because the vacuum (10) is neutral: it is invariant under transformations generated by the electric charge

$$
\electric{Q}=T_3+Y .
\tag{14}
$$

The photon couples to $\electric{Q}$ with the elementary charge

$$
\electric{e}=g\sin\theta_W=g'\cos\theta_W=\frac{gg'}{\sqrt{g^2+g'^2}} .
\tag{15}
$$

For example, $\phi^0$ has $T_3=-\tfrac12$ and $Y=+\tfrac12$, so $\electric{Q}=0$. This is why the VEV sits in the lower component.

### Yukawa couplings

Fermion–Higgs interactions are responsible for the fermion masses:

$$
\energy{\mathcal{L}_{\text{Yukawa}}} =
- \left(\bar{Q}_L Y_d \phi\, d_R
+ \bar{Q}_L Y_u \tilde{\phi}\, u_R
+ \bar{L}_L Y_e \phi\, e_R
+ \text{h.c.}\right),
\tag{16}
$$

where $\tilde{\phi} = i \tau_2 \phi^*$ and $Y_u$, $Y_d$, $Y_e$ are Yukawa matrices in generation space. The conjugate field $\tilde\phi$ has hypercharge $-\tfrac12$. It is needed to give mass to the up-type quarks. A direct mass term $m\bar\psi_L\psi_R$ is not gauge invariant, because $\psi_L$ and $\psi_R$ are in different multiplets. The Yukawa term is invariant.

After spontaneous symmetry breaking, these terms yield

$$
\mechanical{m_f} = \frac{Y_f \energy{v}}{\sqrt{2}} .
\tag{17}
$$

The fermion masses are thus proportional to their couplings to the Higgs field. The top quark, with $\mechanical{m_t}\approx173\,\unit{GeV}$, has $Y_t\approx1$.

### Compact form

Putting it together:

$$
\begin{aligned}
\energy{\mathcal{L}_{\text{SM}}} &=
- \frac{1}{4} G_{\mu\nu}^a G^{a\mu\nu}
- \frac{1}{4} W_{\mu\nu}^i W^{i\mu\nu}
- \frac{1}{4} B_{\mu\nu} B^{\mu\nu} \\
&\quad+ \sum_{\text{fermions}} \bar{\psi}\, i \gamma^\mu D_\mu \psi \\
&\quad+ (D_\mu \phi)^\dagger (D^\mu \phi)
- \energy{\mu}^2 \phi^\dagger \phi
- \lambda (\phi^\dagger \phi)^2 \\
&\quad- \left(
\bar{Q}_L Y_d \phi\, d_R
+ \bar{Q}_L Y_u \tilde{\phi}\, u_R
+ \bar{L}_L Y_e \phi\, e_R
+ \text{h.c.}
\right).
\end{aligned}
\tag{18}
$$

### After symmetry breaking

After the Higgs field gets a VEV, the Lagrangian automatically generates:

**Mass terms:**

- $\mechanical{m_W} = \tfrac{1}{2} g \energy{v}$
- $\mechanical{m_Z} = \tfrac{1}{2}\sqrt{g^2 + g'^2}\,\energy{v}$, so that $\mechanical{m_W}=\mechanical{m_Z}\cos\theta_W$
- $\mechanical{m_H}=\sqrt{2\lambda}\,\energy{v}$
- $\mechanical{m_f} = Y_f \energy{v}/\sqrt{2}$
- The photon and the gluons stay massless.

**Interaction vertices:**

- $W^\pm$ and $Z^0$ couplings to fermions
- Higgs couplings to fermions and gauge bosons, proportional to their masses
- Photon–fermion electromagnetic interactions with strength $\electric{e}\electric{Q}$
- Self-couplings of the gluons and of the electroweak gauge bosons

As a check, $g\approx0.65$ and $\energy{v}\approx246\,\unit{GeV}$ give $\mechanical{m_W}\approx80\,\unit{GeV}$. With $\sin^2\theta_W\approx0.23$, $\mechanical{m_Z}=\mechanical{m_W}/\cos\theta_W\approx91\,\unit{GeV}$.

### Remarks

- **No explicit mass terms** appear before symmetry breaking, because gauge invariance forbids them.
- **Neutrinos** are massless in the minimal SM (no right-handed neutrinos). Extensions, for example the see-saw mechanism, add terms to $\energy{\mathcal{L}_{\text{Yukawa}}}$.
- The total Lagrangian is **renormalizable** and **Lorentz invariant**.
- Interactions arise directly from expanding the covariant derivatives and Yukawa terms.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{\mathcal{L}_{\text{SM}}}$, $\energy{\mathcal{L}_{\text{gauge}}}$, $\energy{\mathcal{L}_{\text{fermion}}}$, $\energy{\mathcal{L}_{\text{Higgs}}}$, $\energy{\mathcal{L}_{\text{Yukawa}}}$ | $\unit{GeV^4}$ | Lagrangian densities | The total Standard Model Lagrangian and its gauge, fermion, Higgs, and Yukawa parts. Gravity is not included. |
| $G_\mu^a$ | $\unit{GeV}$ | Gluon field | The eight gauge fields of the strong interaction, with color index $a=1,\dots,8$. |
| $W_\mu^i$, $W^\pm_\mu$ | $\unit{GeV}$ | Weak gauge fields | The three $SU(2)_L$ gauge fields and the charged combinations that describe the $W^\pm$ bosons. |
| $B_\mu$ | $\unit{GeV}$ | Hypercharge field | The $U(1)_Y$ gauge field that mixes with $W^3_\mu$ to form the photon and the $Z$ boson. |
| $Z_\mu$ | $\unit{GeV}$ | Z-boson field | The massive neutral combination of $W^3_\mu$ and $B_\mu$. |
| $\magnetic{A_\mu}$ | $\unit{GeV}$ | Photon field | The massless neutral combination of $W^3_\mu$ and $B_\mu$. |
| $G_{\mu\nu}^a$, $W_{\mu\nu}^i$, $B_{\mu\nu}$ | $\unit{GeV^2}$ | Field-strength tensors | The space-time derivatives and self-interaction terms of the gauge fields. |
| $g_s$, $g$, $g'$ | $1$ | Gauge couplings | The strengths of the strong, weak-isospin, and hypercharge interactions. |
| $\theta_W$ | $1$ | Weak mixing angle | The angle with $\tan\theta_W=g'/g$ that mixes $W^3_\mu$ and $B_\mu$; $\sin^2\theta_W\approx0.23$. |
| $\electric{e}$ | $1$ | Elementary charge | The photon coupling in natural units, $\electric{e}=g\sin\theta_W$. |
| $\electric{Q}$, $T_3$, $Y$ | $1$ | Charge quantum numbers | Electric charge, third component of weak isospin, and hypercharge, with $\electric{Q}=T_3+Y$. |
| $\psi$, $\bar\psi$ | $\unit{GeV^{3/2}}$ | Fermion field and Dirac adjoint | A general quark or lepton field and its Dirac adjoint. |
| $Q_L$, $L_L$ | $\unit{GeV^{3/2}}$ | Left-handed doublets | The quark doublet $(u_L,d_L)$ and the lepton doublet $(\nu_L,e_L)$ that couple to the $W$ bosons. |
| $u_R$, $d_R$, $e_R$ | $\unit{GeV^{3/2}}$ | Right-handed singlets | Right-chiral quark and lepton fields that do not couple to the $W$ bosons. |
| $\phi$, $\phi^+$, $\phi^0$ | $\unit{GeV}$ | Higgs doublet | The complex scalar doublet and its charged and neutral components. |
| $\tilde\phi$ | $\unit{GeV}$ | Conjugate Higgs doublet | The field $i\tau_2\phi^*$ that couples to up-type quarks. |
| $h$ | $\unit{GeV}$ | Higgs boson field | The real fluctuation of the neutral Higgs component about the vacuum value. |
| $\energy{\mu}^2$ | $\unit{GeV^2}$ | Higgs mass parameter | The quadratic coefficient of the potential; a negative value breaks the symmetry. |
| $\lambda$ | $1$ | Higgs self-coupling | The quartic coefficient that sets the shape of the potential; about $0.13$. |
| $\energy{V}$ | $\unit{GeV^4}$ | Higgs potential | The energy density $\energy{\mu}^2\phi^\dagger\phi+\lambda(\phi^\dagger\phi)^2$. |
| $\energy{v}$ | $\unit{GeV}$ | Vacuum expectation value | The constant value of the Higgs field after symmetry breaking, about $246\,\unit{GeV}$. |
| $Y_u$, $Y_d$, $Y_e$, $Y_f$ | $1$ | Yukawa couplings | Matrices or single couplings between fermions and the Higgs field; distinct from the hypercharge $Y$. |
| $\mechanical{m_W}$, $\mechanical{m_Z}$, $\mechanical{m_H}$, $\mechanical{m_f}$, $\mechanical{m_t}$ | $\unit{GeV}$ | Particle masses | Masses (as rest energies) of the $W$, $Z$, and Higgs bosons, a fermion, and the top quark. |

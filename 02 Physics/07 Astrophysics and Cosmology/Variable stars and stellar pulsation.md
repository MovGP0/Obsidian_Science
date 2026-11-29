---
title: "Variable stars and stellar pulsation"
---

> [!TLDR]
> Many variable stars pulsate because a partial ionization zone traps heat on compression (the κ mechanism). The pulsation period scales as $1/\sqrt{\mechanical{G}\langle\mechanical{\rho}\rangle}$, so large, luminous Cepheids pulsate slowly, which gives the period–luminosity relation used to measure distances.

## Worked lecture material

> [!note]
> The lecture page starts with the end of the neutron-capture topic. The physics of this sketch is in [[Stellar remnants and neutron-capture nucleosynthesis]]. The sketch plots proton number against neutron number and labels Kr and Rb. The path zigzags near Kr, proceeds to the right at fixed proton number, then turns upward and to the left near Rb.

![[Kyle Kabasares - Stellar Astrophysics - neutron capture near krypton and rubidium.png|**Fig. 18** Neutron-capture path sketched near krypton and rubidium in the neutron-number–proton-number plane]]

##### Variable stars

- Mira ($o$ Ceti) varies with a period of about $\quantity{332}{day}$, slightly less than one year. The notes give “wonderful” as the Latin meaning of Mira.
- Algol varies on a time scale of days. The notes give “demon” as the Arabic meaning of Algol.

The notes compare $\tau_{\mathrm{dyn}}\sim1\,\unit{h}$ and $\tau_{\mathrm{nuc}}\sim10^{10}\,\unit{yr}$. They list at least 70 classes of variable stars, including T Tauri, Cepheid ($\delta$ Cephei), FK Comae, Mira, and U Geminorum.

The notes list eclipsing and ellipsoidal variables, and spotted, rotating variables. The accompanying sketch shows a point on an ellipse that passes in front of a circle.

The notes repeat the ellipse-and-circle sketch. The page then lists these topics.

- Spotted variability in spectral classes G, K, and M.
- T Tauri stars.
- FU Orionis stars (FUORs).
- Luminous blue variables.

The notes mention a very late thermal pulse, a final helium-shell flash after the asymptotic giant branch, and count “3–4 stars.” The example is FG Sagittae (written “FG Sag.” in the notes). A curve that stays nearly level before it drops sharply accompanies it. The date “1900” is written next to the curve. R Coronae Borealis (RCB) variables are listed below it.

##### Pulsating variables

The notes link the period $\signal{\Pi}$ to luminosity $\energy{L}$ and identify Type I variables as classical Cepheids, with a reference to section 8.2.3. The scaling at the right is written $\signal{\Pi}\simeq1/(\mechanical{G}\langle\mechanical{\rho}\rangle)$.

> [!note]
> The handwritten density factor has no exponent. The time scale on [[Stellar structure equations, homology, and energy transport#Sound waves|the section on Sound waves]] uses the inverse square root of $\mechanical{G}\langle\mechanical{\rho}\rangle$.

One sketch shows inward and outward radial arrows between a central region and the stellar surface. This is a radial mode: the whole star expands and contracts. The other sketch shows bands and alternating regions on a sphere. This is a nonradial mode: some regions move outward while others move inward. The text says that the Sun has millions of modes.

The bottom diagram shows luminosity increasing upward. Two near-vertical lines mark the Cepheid instability strip. A diagonal labeled ZAMS crosses the diagram.

##### Why some stars pulsate: the κ mechanism

A star in hydrostatic equilibrium is usually stable. If a layer is compressed, it becomes hotter. For most stellar material, the opacity follows a Kramers-type law, $\kappa\propto\mechanical{\rho}\,\thermal{T}^{-3.5}$, so the opacity decreases when the layer heats. More radiation escapes, and the oscillation loses energy. Small pulsations are damped.

A partial ionization zone behaves in the opposite way. The important zone is where singly ionized helium changes to doubly ionized helium (He II to He III), at about $\thermal{T}\approx4\times10^4\,\unit{K}$.

1. **Compression.** The work done on the gas goes mainly into ionization, not into a temperature increase. The density increases but the temperature increases only a little. Thus the opacity $\kappa$ *increases*.
2. **Heat is trapped.** The opaque layer blocks the radiative flux from below. The trapped heat increases the pressure, which pushes the layer outward past its equilibrium position.
3. **Expansion.** The ions recombine and release energy. The opacity decreases, the trapped radiation escapes, and the layer falls back.

The layer acts as a valve that closes on compression and opens on expansion. It adds energy to the oscillation in each cycle, like the piston of a heat engine. This is the κ mechanism, also called the Eddington valve.

The valve works only when the ionization zone is at the correct depth:

- In a star that is too hot, the He II zone is very near the surface. It contains too little mass to drive the whole star.
- In a star that is too cool, convection in the outer layers carries the heat and damps the pulsation.

Between these limits, the driving wins. This narrow band of effective temperature is the instability strip in the Hertzsprung–Russell diagram. Classical Cepheids, RR Lyrae stars, and $\delta$ Scuti stars all lie in it. The hydrogen ionization zone, closer to the surface, also delays the release of the trapped energy. For a Cepheid, maximum light occurs at about maximum outward velocity, roughly a quarter period after minimum radius, not at minimum radius.

```manim
const { Axes, Circle, Dot, DashedLine, Text, ValueTracker, Create, FadeIn, linear } = manim;

// Phase c in cycles. Radius is smallest at c = 0, 1, 2.
// Light is largest a quarter cycle later. The He II layer is most opaque at maximum compression.
const TAU = 2 * Math.PI;
const Rf = (c) => -Math.cos(TAU * c);
const Lf = (c) => Math.sin(TAU * c);
const kap = (c) => 0.5 + 0.5 * Math.cos(TAU * c);

const C = [-4.4, 0.2, 0];
const axR = new Axes({ xRange: [0, 2, 0.25], yRange: [-1.3, 1.3, 1], xLength: 6.4, yLength: 2.2, tips: false });
const axL = new Axes({ xRange: [0, 2, 0.25], yRange: [-1.3, 1.3, 1], xLength: 6.4, yLength: 2.2, tips: false });
axR.moveTo([2.7, 1.55, 0]);
axL.moveTo([2.7, -1.75, 0]);
const curveR = axR.plot(Rf, { color: '#38bdf8', strokeWidth: 3 });
const curveL = axL.plot(Lf, { color: '#facc15', strokeWidth: 3 });

const lineR = new DashedLine({ start: axR.c2p(1, -1.3), end: axR.c2p(1, 1.3), color: '#94a3b8' });
const lineL = new DashedLine({ start: axL.c2p(1.25, -1.3), end: axL.c2p(1.25, 1.3), color: '#94a3b8' });
const texts = [
  new Text({ text: 'radius R', fontSize: 26, color: '#38bdf8' }).moveTo([0.4, 3.0, 0]),
  new Text({ text: 'luminosity L', fontSize: 26, color: '#facc15' }).moveTo([0.6, -0.3, 0]),
  new Text({ text: 'min R', fontSize: 21, color: '#cbd5e1' }).moveTo(axR.c2p(1, 1.55)),
  new Text({ text: 'max L, about 1/4 cycle later', fontSize: 21, color: '#cbd5e1' }).moveTo(axL.c2p(1.25, 1.55)),
  new Text({ text: 'time (pulsation cycles)', fontSize: 21, color: '#cbd5e1' }).moveTo([2.7, -3.25, 0]),
  new Text({ text: 'red ring: He II ionization zone', fontSize: 21, color: '#f87171' }).moveTo([-4.4, -2.55, 0]),
  new Text({ text: 'bright red = opaque, heat trapped', fontSize: 21, color: '#f87171' }).moveTo([-4.4, -3.0, 0]),
];

const tr = new ValueTracker(0);
const dotR = new Dot({ point: axR.c2p(0, Rf(0)), color: '#38bdf8', radius: 0.08 });
const dotL = new Dot({ point: axL.c2p(0, Lf(0)), color: '#facc15', radius: 0.08 });
let star = [];
const draw = () => {
  const c = tr.getValue();
  const R = 1.45 + 0.35 * Rf(c);
  if (star.length) scene.remove(...star);
  const body = new Circle({ radius: R, color: '#fde047', fillOpacity: 0.25 + 0.5 * (Lf(c) + 1) / 2, strokeWidth: 2 }).moveTo(C);
  const layer = new Circle({ radius: 0.8 * R, color: '#ef4444', fillOpacity: 0, strokeWidth: 9 }).moveTo(C);
  layer.setStrokeOpacity(0.15 + 0.85 * kap(c));
  star = [body, layer];
  scene.add(...star);
};
dotR.addUpdater((m) => { m.moveTo(axR.c2p(tr.getValue(), Rf(tr.getValue()))); draw(); });
dotL.addUpdater((m) => { m.moveTo(axL.c2p(tr.getValue(), Lf(tr.getValue()))); });

draw();
await scene.play(new Create(axR, { duration: 2 }), new Create(axL, { duration: 2 }), new Create(curveR, { duration: 2 }), new Create(curveL, { duration: 2 }));
await scene.play(new FadeIn(lineR), new FadeIn(lineL), new FadeIn(dotR), new FadeIn(dotL), ...texts.map((t) => new FadeIn(t)));
await scene.play(tr.animateTo(2, { duration: 12, rateFunc: linear }));
dotR.clearUpdaters();
dotL.clearUpdaters();
await scene.wait(1);
```

**Fig. 18b** Schematic radial pulsation driven by the κ mechanism. The He II ionization zone (red ring) is most opaque at maximum compression and traps heat. The radius curve and the light curve are synchronized; maximum light follows minimum radius by about a quarter cycle. The curves are sinusoidal sketches, not a model of a real star.

##### Period and mean density

A radial pulsation is a standing sound wave in the star. Its period is about the time a sound wave needs to cross the star, $\signal{\Pi}\approx2\mechanical{R}/\mechanical{c}_s$. The sound speed is $\mechanical{c}_s^2=\thermal{\Gamma}_1\mechanical{P}/\mechanical{\rho}$. Hydrostatic equilibrium gives the estimate $\mechanical{P}\sim\mechanical{G}\mechanical{M}\mechanical{\rho}/\mechanical{R}$, so $\mechanical{c}_s^2\sim\thermal{\Gamma}_1\mechanical{G}\mechanical{M}/\mechanical{R}\sim\thermal{\Gamma}_1\mechanical{G}\langle\mechanical{\rho}\rangle\mechanical{R}^2$. The radius cancels:

$$
\signal{\Pi}\propto\frac{1}{\sqrt{\mechanical{G}\langle\mechanical{\rho}\rangle}}.
$$

Astronomers write this as the period–mean-density relation,

$$
\signal{\Pi}\sqrt{\frac{\langle\mechanical{\rho}\rangle}{\langle\mechanical{\rho}\rangle_\odot}}\approx\signal{Q},
\qquad
\signal{Q}\approx0.03\text{–}0.04\,\unit{d}\ \text{for the fundamental mode of Cepheids}.
$$

The pulsation constant $\signal{Q}$ depends only weakly on the stellar structure. A uniform-density model of the Sun with $\thermal{\Gamma}_1=5/3$ gives $\signal{\Pi}=\sqrt{3\pi/(2\thermal{\Gamma}_1\mechanical{G}\langle\mechanical{\rho}\rangle)}\approx\quantity{1.5}{h}$, which agrees with $\tau_{\mathrm{dyn}}\sim1\,\unit{h}$.

**Worked example.** A Cepheid has $\signal{\Pi}=\quantity{10}{d}$. With $\signal{Q}=\quantity{0.035}{d}$ and $\langle\mechanical{\rho}\rangle_\odot=\quantity{1.41}{g\,cm^{-3}}$,

$$
\langle\mechanical{\rho}\rangle=\langle\mechanical{\rho}\rangle_\odot\left(\frac{\signal{Q}}{\signal{\Pi}}\right)^2
=1.41\times\left(\frac{0.035}{10}\right)^2\,\unit{g\,cm^{-3}}
\approx1.7\times10^{-5}\,\unit{g\,cm^{-3}}.
$$

The star is a giant with a very low mean density. A larger and more luminous Cepheid has a lower mean density and thus a longer period. This is the physical origin of the period–luminosity relation.

##### Period–luminosity relation

Henrietta Leavitt found the period–luminosity relation in Cepheids of the Small Magellanic Cloud. For classical Cepheids, a calibration from parallaxes is

$$
\M_V=-2.43\left[\log_{10}\left(\frac{\signal{\Pi}}{\unit{d}}\right)-1\right]-4.05.
$$

Type II Cepheids (W Virginis stars) are older, metal-poor, and of lower mass. At the same period they are about $1.5$ magnitudes fainter. RR Lyrae stars have nearly the same absolute magnitude, $\M_V\approx0.6$, at periods near $\quantity{0.5}{d}$.

```graph
bounds: [-0.95, 7.7, 2.25, -2.35]
height: 460
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[-0.6, -1.5], [2.15, -1.5]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-0.6, -1.5], [-0.6, 7.5]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: functiongraph, def: [f:2.43*(x-1)+4.05, 0, 2], att: {strokeColor: '#b91c1c', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: [f:2.43*(x-1)+2.55, 0, 1.5], att: {strokeColor: '#2563eb', strokeWidth: 3, dash: 2, fixed: true}},
  {type: point, def: [-0.301, -0.6], att: {size: 5, fixed: true, withLabel: false, fillColor: '#16a34a', strokeColor: '#166534'}},
  {type: text, def: [1.05, 5.4, 'classical Cepheids'], att: {fixed: true, fontSize: 15, color: '#b91c1c', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.15, 1.95, 'Type II Cepheids'], att: {fixed: true, fontSize: 15, color: '#2563eb', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.24, -0.6, 'RR Lyrae'], att: {fixed: true, fontSize: 15, color: '#16a34a', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: line, def: [[-0.301, -1.58], [-0.301, -1.42]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, -1.58], [0, -1.42]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1, -1.58], [1, -1.42]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[2, -1.58], [2, -1.42]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [-0.301, -1.8, '0.5'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0, -1.8, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1, -1.8, '10'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2, -1.8, '100'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.775, -2.15, 'period Π (d), logarithmic scale'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: line, def: [[-0.64, 0], [-0.56, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-0.64, 2], [-0.56, 2]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-0.64, 4], [-0.56, 4]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-0.64, 6], [-0.56, 6]], att: {straightFirst: false, straightLast: false, strokeColor: '#64748b', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [-0.68, 0, '0'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.68, 2, '−2'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.68, 4, '−4'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.68, 6, '−6'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.5, 7.3, 'M_V (brighter upward)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 18c** Period–luminosity relations. Classical Cepheids follow $\M_V=-2.43(\log_{10}\signal{\Pi}-1)-4.05$ for $\signal{\Pi}=1$–$\quantity{100}{d}$. Type II Cepheids are drawn about $1.5$ magnitudes fainter with the same slope, which is an approximation. RR Lyrae stars cluster near $\M_V\approx0.6$ at $\signal{\Pi}\approx\quantity{0.5}{d}$. The vertical axis is inverted so that brighter stars are higher.

**Worked example.** A classical Cepheid has $\signal{\Pi}=\quantity{10}{d}$, so $\M_V=-4.05$. If its mean apparent magnitude is $m_V=10.95$, the distance modulus is $m_V-\M_V=15.0$. Without extinction, $\mechanical{d}=10^{(15.0+5)/5}\,\unit{pc}=10^4\,\unit{pc}=\quantity{10}{kpc}$. This is why Cepheids are standard candles on the distance ladder.

| Variable class | Notes |
| --- | --- |
| W Virginis | Type II Cepheids. Metal-poor and lower mass. |
| RR Lyrae | On the horizontal branch. Spectral types A2–F2 and periods from about $\quantity{0.2}{d}$ to $\quantity{1}{d}$. |
| $\beta$ Cephei and $\gamma$ Doradus | The notes distinguish nonradial modes from the radial dynamical time and add “$g$-mode-driven.” Only the $\gamma$ Doradus stars are high-order $g$-mode pulsators. $\beta$ Cephei stars pulsate mainly in low-order $p$ and mixed modes, driven by the $\kappa$ mechanism in the iron opacity bump. |
| $\delta$ Scuti | A–F stars with periods from $\quantity{30}{min}$ to $\quantity{8}{h}$. |
| SX Phoenicis | Described as blue stragglers found in globular clusters. |
| ZZ Ceti | Pulsating white dwarfs with hydrogen atmospheres (DAV). The notes list hydrogen, helium, and CNO atmospheres in this part of the page. The pulsators with helium atmospheres are the DBV (V777 Her) stars, and those with carbon- and oxygen-rich atmospheres are the GW Vir stars. |
| Mira | The notes give periods from $\quantity{100}{day}$ to $\quantity{300}{day}$. Mira variables have periods from about $\quantity{80}{day}$ to $\quantity{1000}{day}$. |
| roAp | Periods of about $\quantity{10}{min}$. |

## Source

Kyle Kabasares, *Stellar Astrophysics (Physics 241B, UC Irvine 2019)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\signal{\Pi}$ | $\unit{d}$ | Pulsation period | The time for one pulsation cycle, about the sound crossing time of the star. |
| $\signal{Q}$ | $\unit{d}$ | Pulsation constant | The period multiplied by the square root of the mean density relative to the Sun. |
| $\energy{L}$ | $\unit{erg\,s^{-1}}$ | Stellar luminosity | The total power that the star radiates. |
| $\mechanical{G}$ | $\unit{cm^3\,g^{-1}\,s^{-2}}$ | Gravitational constant | The proportionality constant in Newton's law of gravitation. |
| $\mechanical{\rho}$ | $\unit{g\,cm^{-3}}$ | Mass density | The mass per unit volume in a stellar layer. |
| $\langle\mechanical{\rho}\rangle$, $\langle\mechanical{\rho}\rangle_\odot$ | $\unit{g\,cm^{-3}}$ | Mean mass density | The mass of the star divided by its volume, and the same value for the Sun. |
| $\mechanical{M}$ | $\unit{g}$ | Stellar mass | The total mass in the hydrostatic estimate. |
| $\mechanical{R}$ | $\unit{cm}$ | Stellar radius | The radius that a sound wave crosses. |
| $\mechanical{P}$ | $\unit{dyn\,cm^{-2}}$ | Pressure | The gas pressure in the sound speed. |
| $\mechanical{c}_s$ | $\unit{cm\,s^{-1}}$ | Sound speed | The adiabatic sound speed in the stellar gas. |
| $\thermal{\Gamma}_1$ | $1$ | First adiabatic exponent | The logarithmic derivative of pressure with respect to density at constant entropy. |
| $\thermal{T}$ | $\unit{K}$ | Temperature | The local temperature of a stellar layer. |
| $\kappa$ | $\unit{cm^2\,g^{-1}}$ | Opacity | The absorption cross section per unit mass of the stellar material. |
| $\tau_{\mathrm{dyn}}$ | $\unit{s}$ | Dynamical time scale | The characteristic time for a dynamical response to gravity. |
| $\tau_{\mathrm{nuc}}$ | $\unit{yr}$ | Nuclear time scale | The duration over which nuclear burning can supply the star's energy. |
| $M_V$ | $1$ | Absolute visual magnitude | The apparent $V$-band magnitude that the star would have at $\quantity{10}{pc}$. |
| $m_V$ | $1$ | Apparent visual magnitude | The observed mean $V$-band magnitude of the star. |
| $\mechanical{d}$ | $\unit{pc}$ | Distance | The distance from the observer to the star. |

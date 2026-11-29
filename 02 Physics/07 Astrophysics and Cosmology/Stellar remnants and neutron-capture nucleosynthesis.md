---
title: "Stellar remnants and neutron-capture nucleosynthesis"
---

> [!TLDR]
> Stars below about 6–10 solar masses end as white dwarfs, and more massive stars burn up to iron and collapse. Fusion stops at the iron peak of the binding energy, so neutron capture in the s- and r-processes makes most heavier nuclei.

## Worked lecture material

The end of a star depends mainly on its initial mass. Below about $6$–$10\,\mechanical{M}_\odot$, the core never becomes hot enough to burn carbon completely, and the star leaves a white dwarf. Above this range, the core burns up to iron and then collapses. The binding energy per nucleon explains why burning stops at iron and why neutron capture must make the heavier elements.

##### Late stages of stars below the 6–10 solar mass range

The notes identify metallicity, rotation, and initial mass as relevant to the late stages. The range $6$ to $10$ solar masses refers to initial masses. Dust obscuration leads to infrared emission.

The notes mention OH maser formation in the cool, dusty outflow. The next points describe the exposed surface and its spectrum, which form a planetary nebula.

- Material blowing off the star exposes a hotter surface.
- The surface temperature given is $\quantity{50000}{K}$.
- Emission lines appear in the stellar spectrum.
- The notes identify forbidden lines of oxygen, nitrogen, and carbon, and distinguish them from ordinary allowed atomic transitions. A forbidden transition has a very small probability. It is visible only in gas so thin that collisions do not de-excite the upper state first.

The oxygen sketch marks three groups read as $^3\mathrm{P}$, $^1\mathrm{S}$, and $^1\mathrm{D}$, from left to right. The lines drop into and rise out of the marked groups. The notes attribute the population of these states to collisions between atoms. In planetary nebulae, collisions with free electrons excite these states.

The notes give a white dwarf remnant mass of $0.55$ to $1.3\mechanical{M}_\odot$ and describe electron degeneracy. The listed compositions are helium in binaries, carbon–oxygen, and oxygen–neon–magnesium.

| Spectral type | Lines noted in the source | Mean mass given |
| --- | --- | --- |
| DA | Hydrogen only | $(0.593\pm0.016)\mechanical{M}_\odot$ |
| DB | Helium only | $(0.711\pm0.009)\mechanical{M}_\odot$ |

The source labels these lines “emission.” White dwarf spectra show these lines in absorption. The source writes a textbook value as “0.6 ± 1” solar masses, which may be an abbreviated range. It also gives $\mechanical{R}\sim10^{-2}\mechanical{R}_\odot$ and $\mechanical{\rho}\sim10^6\,\unit{g\,cm^{-3}}$.

A white dwarf has no nuclear energy source. It only cools, so the faintest white dwarfs in a population give its age.

![[Kyle Kabasares - Stellar Astrophysics - white dwarf cooling sequence.png|**Fig. 13** White dwarf cooling sequence in absolute visual magnitude and color index, with the direction toward dimmer, colder, and older white dwarfs marked]]

The second diagram shows the logarithm of the luminosity function $\Phi$ per cubic parsec per bolometric magnitude, against $\log(\energy{L}/\energy{L}_\odot)$. Points carry error bars. The annotations give $\thermal{T}\sim4600\,\unit{K}$, a luminosity read as $\energy{L}\sim10^{-4.4}\energy{L}_\odot$, and an age of $\quantity{8.5}{Gyr}$ to $\quantity{11}{Gyr}$. The notes attribute the uncertainty to microphysics and the carbon-to-oxygen ratio and refer to Chapter 10.

![[Kyle Kabasares - Stellar Astrophysics - white dwarf luminosity function.png|**Fig. 14** White dwarf luminosity function with error bars and age estimates]]

The page lists SDSS and Kalirai (2012), with Keck observations, then points to the globular cluster M4. The halo white dwarf mass is approximately $(0.551\pm0.005)\mechanical{M}_\odot$. The SDSS disk value is $(0.613\pm0.126)\mechanical{M}_\odot$, with solar masses inferred from the preceding line.

The sketch compares initial and final mass. It marks M4 near a final mass of $0.52$ and a halo sample near $0.56$, with error bars in both directions. The age scale on the right aligns M4 with $\quantity{12.3}{Gyr}$ and the halo point with $\quantity{11.4}{Gyr}$.

![[Kyle Kabasares - Stellar Astrophysics - initial and final white dwarf masses.png|**Fig. 15** Initial and final white dwarf masses for M4 and the halo sample, with age marks]]

##### Late stages above the 6–10 solar mass range

The two shorthand lines read “90% H → He” and “H → Fe.”

The binding energy per nucleon rises rapidly with mass number, peaks near the iron-56 label at $A=56$, and then falls gradually toward the mark at $A=240$. The hand sketch has no numbered vertical scale. Fig. 16 gives the scale from the semi-empirical mass formula,

$$
B=a_V A-a_S A^{2/3}-a_C\frac{Z(Z-1)}{A^{1/3}}-a_A\frac{(A-2Z)^2}{A},
$$

with $a_V=\quantity{15.75}{MeV}$, $a_S=\quantity{17.8}{MeV}$, $a_C=\quantity{0.711}{MeV}$ and $a_A=\quantity{23.7}{MeV}$. The pairing term is omitted, and $Z$ is the most stable proton number for each $A$. The volume term gives the constant level near $\quantity{16}{MeV}$. The surface term reduces $B/A$ for light nuclei, and the Coulomb term reduces it for heavy nuclei. The maximum is about $\quantity{8.8}{MeV}$ near ${}^{56}\mathrm{Fe}$ and ${}^{62}\mathrm{Ni}$.

The consequence for stars: fusion of nuclei lighter than iron releases energy, but fusion beyond iron costs energy. Nuclear burning in a stellar core therefore ends at the iron peak.

```graph
bounds: [-28, 10.4, 255, -1.4]
height: 420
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
  {type: functiongraph, def: [f:(15.75*x-17.8*x**(2/3)-0.711*(x/(2+0.015*x**(2/3)))*(x/(2+0.015*x**(2/3))-1)/x**(1/3)-23.7*(x-2*x/(2+0.015*x**(2/3)))**2/x)/x, 8, 240], att: {strokeColor: '#6a3d9a', strokeWidth: 3}},
  {type: point, def: [2, 1.112], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: point, def: [4, 7.074], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: point, def: [12, 7.680], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: point, def: [16, 7.976], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: point, def: [56, 8.790], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: point, def: [238, 7.570], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: text, def: [9, 1.1, '²H'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [5, 8.25, '⁴He'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [45, 9.4, '⁵⁶Fe / ⁶²Ni: 8.8 MeV'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [236, 7.05, '²³⁸U'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[52, 3.4], [14, 3.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#b45309', strokeWidth: 2, fixed: true}},
  {type: line, def: [[68, 3.4], [200, 3.4]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#1f4e8c', strokeWidth: 2, fixed: true}},
  {type: text, def: [33, 4.0, 'fusion releases energy'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#b45309'}},
  {type: text, def: [134, 4.0, 'fission releases energy'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [125, -0.85, 'mass number A'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [5, 10.05, 'B/A (MeV)'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 16** Binding energy per nucleon $B/A$ from the semi-empirical mass formula for $A=8$ to $240$ (line), with measured values for ${}^2\mathrm{H}$, ${}^4\mathrm{He}$, ${}^{12}\mathrm{C}$, ${}^{16}\mathrm{O}$, ${}^{56}\mathrm{Fe}$ and ${}^{238}\mathrm{U}$ (points). The formula fails for the lightest nuclei; ${}^4\mathrm{He}$ is much more strongly bound than the trend.

The reaction sketch starts with $3\alpha$ leading to carbon-12. The next arrow from two carbon-12 nuclei to magnesium-24 is crossed out and annotated “Parity not conserved.” The direct capture ${}^{12}\mathrm{C}+{}^{12}\mathrm{C}\to{}^{24}\mathrm{Mg}+\gamma$ is possible, but it is very rare: the excited ${}^{24}\mathrm{Mg}$ nucleus almost always emits a particle instead of a photon. The two main carbon burning channels are

$$
\begin{aligned}
{}^{12}\mathrm{C}+{}^{12}\mathrm{C}
&\longrightarrow {}^{20}\mathrm{Ne}+{}^{4}_{2}\alpha,\\
{}^{12}\mathrm{C}+{}^{12}\mathrm{C}
&\longrightarrow {}^{23}\mathrm{Na}+p.
\end{aligned}
$$

The notes label the following as nuclear physicists' notation.

$$
{}^{23}\mathrm{Na}(p,\alpha){}^{20}\mathrm{Ne},
\qquad
{}^{23}\mathrm{Na}(p,\gamma){}^{24}\mathrm{Mg}.
$$

The next line reads “carbon-12, all the way to Zn, Ga.” The bottleneck line shows two silicon-28 nuclei leading to nickel-56 and then to iron-56, with the second arrow labeled “double beta decay.” The source strikes out the first arrow and adds “Doesn't happen.” The step from nickel-56 to iron-56 is not a double beta decay. It is two successive electron-capture or $\beta^+$ decays: nickel-56 to cobalt-56 (half-life $\quantity{6.1}{d}$), then cobalt-56 to iron-56 (half-life $\quantity{77}{d}$). These decays power supernova light curves.

The notes attribute the bottleneck to the Coulomb force: two silicon nuclei with $Z=14$ repel too strongly to fuse directly. Instead, photodisintegration of some nuclei releases helium nuclei, and other nuclei capture them one by one. They give an alpha-capture sequence starting from silicon-28 and helium-4.

$$
{}^{28}\mathrm{Si}+{}^{4}\mathrm{He}
\longrightarrow
{}^{32}\mathrm{S},\quad
{}^{36}\mathrm{Ar},\quad
{}^{40}\mathrm{Ca},\quad
{}^{44}\mathrm{Ti},\quad
{}^{48}\mathrm{Cr},\quad
{}^{52}\mathrm{Fe},\quad
{}^{56}\mathrm{Ni}.
$$

The list is labeled “$\alpha$ nuclei.” The notes put “$n+p$ → nearby nuclei” beside nuclear statistical equilibrium, also labeled the “e process.”

Once burning reaches iron-56, the notes describe energy loss through electron capture onto iron-56 and the onset of electron degeneracy.

The diagram attributed to Arnett (1966) plots mass fractions $X_i$ against enclosed mass $\mechanical{M}_r/\mechanical{M}_\odot$. Iron dominates the inner region. A narrow silicon layer is followed by the oxygen, neon, magnesium, and carbon profiles. The dashed helium profile rises farther out.

![[Kyle Kabasares - Stellar Astrophysics - pre-collapse composition by enclosed mass.png|**Fig. 17** Stellar composition profiles against enclosed mass, with the elements and the Arnett attribution labeled]]

##### Pre-supernova structure

The shell diagram gives the following order from the outside toward the collapsing iron–nickel core.

1. Hydrogen burns to helium.
2. Helium burns to carbon-12 and oxygen-16.
3. Carbon-12 burns to neon-20.
4. Neon-20 burns to oxygen-16.
5. Oxygen-16 burns to silicon-28.
6. Silicon-28 burns to nickel-56.

The outer sequence carries the annotation “$s$ isotopes” near oxygen-16.

The notes list two triggers for collapse.

1. Photodisintegration, written $\gamma+{}^{56}\mathrm{Fe}\to X+Y$, removes energy and thermal pressure.
2. Increasing density forces electrons to higher momentum $\mechanical{\vec{p}}$ and energy $\energy{E}$.

The bottom sketch plots an occupation or distribution $f$ against $\energy{E}$. The curve stays nearly level at low energy, then falls to zero. An arrow points to the right near a marked energy difference, read here as $\delta\mechanical{m}_{np}$.

##### Neutronization

$$
e^-+p\longrightarrow n+\nu_e.
$$

The proton in the sketch is part of a nucleus. Electron capture removes the electrons that supply the degeneracy pressure. The core loses its support and collapses. The neutrinos carry away most of the released energy.

The gravitational potential energy released is about $\quantity{10^{53}}{erg}$ or $\quantity{10^{46}}{J}$. The notes compare it with $2\times10^{36}$ tons of TNT, $2\times10^{32}$ Hiroshima bombs, and $5\times10^{28}$ hydrogen bombs.

The Arnett (1966) plot follows the stellar core in $\log_{10}\thermal{T}$ and $\log_{10}\mechanical{\rho}$, with the numerical temperature in kelvins and density in $\unit{g\,cm^{-3}}$. The track marks helium, carbon, neon, oxygen, and silicon burning. The dashed entropy contours are labeled $\thermal{S}_\gamma/\thermal{k}=1.0$, $0.1$, and $0.01$.

![[Kyle Kabasares - Stellar Astrophysics - core temperature and density during burning.png|**Fig. 18** Core temperature and density during successive burning stages, with entropy contours]]

The notes give $\mechanical{\rho}_c\simeq6\times10^9\,\unit{g\,cm^{-3}}$, $\thermal{T}_c\simeq8\times10^9\,\unit{K}$, and a neutron star density of about $\quantity{10^{15}}{g\,cm^{-3}}$.

$$
\tau_{\mathrm{dyn}}
\simeq\frac1{(\mechanical{G}\langle\mechanical{\rho}\rangle)^{1/2}}
\sim\text{seconds}.
$$

For $\mechanical{\rho}\sim10^9$ to $\quantity{10^{10}}{g\,cm^{-3}}$, this gives $\tau_{\mathrm{dyn}}\approx0.04$ to $\quantity{0.1}{s}$. This is the time scale for core collapse in the notes. They give a Chandrasekhar mass of $1.4\mechanical{M}_\odot$ and put $5$ to $6$ solar masses beside “$n$-degeneracy” and $\mechanical{m}_e\to\mechanical{m}_n$. The Chandrasekhar mass does not depend on the mass of the degenerate particle, but it is proportional to $1/\mu_e^2$, where $\mu_e$ is the mass per degenerate particle in atomic mass units. For electrons in carbon or iron, $\mu_e\approx2$. For neutrons, $\mu=1$, so the Newtonian limit is four times larger, about $\quantity{5.7}{M_\odot}$. The next line emphasizes general relativity: for a neutron star, general relativity and nuclear forces reduce the real maximum mass to about $2$–$2.3\,\mechanical{M}_\odot$. The final estimate converts the equivalent of $0.1\mechanical{M}_\odot$ into energy: $0.1\mechanical{M}_\odot\mechanical{c}^2\approx\quantity{2\times10^{53}}{erg}$, which agrees with the released gravitational energy.

A note headed “Black hole question answer” includes $e^-\to\text{BH phase}$. The accompanying plot shows flux against time. Four points with error bars lie on the early plateau and the start of the decline. An arrow labeled “Black hole forming” points to the steep drop toward zero.

##### Supernova types

Supernovae are classified by their spectra. The presence of hydrogen lines is the first criterion.

| Supernova type | Notes on hydrogen |
| --- | --- |
| II | A hydrogen line is detected. |
| Ia | No hydrogen line. The notes add that Type Ia supernovae were used to discover the acceleration of the universe. |
| Ib/Ic | The progenitor has lost its hydrogen envelope. |

Types II, Ib and Ic are core-collapse supernovae of massive stars. Type Ia is the thermonuclear explosion of a white dwarf.

##### Rapid neutron capture

Fusion cannot build nuclei heavier than the iron peak, because it would cost energy. The Coulomb barrier also grows with $Z$. Neutrons have no charge, so a nucleus can capture them at any energy. Neutron capture followed by $\beta^-$ decay therefore builds the heavy elements. Two time scales decide the path: the time between two neutron captures and the $\beta$-decay time of the new unstable nucleus.

- $s$-process (“slow”): captures are slower than $\beta$ decays. The path stays close to the valley of stable nuclei.
- $r$-process (“rapid”): captures are much faster than $\beta$ decays. The nuclei become very neutron-rich before they decay.

The $r$ in $r$-process stands for “rapid.”

The notes describe neutron star mergers as “gold-mining.” Iron-56, neutrons, and energy lead into a discussion of neutron drip. The notes explain it as a nucleus with so many neutrons that additional ones “drip” off.

The sketch plots proton number $Z$ against neutron number $N$. Two rising lines are offset horizontally: the valley of stability and the $r$-process path near the neutron drip line. An arrow from the left line to the right line shows an increase in neutron number at nearly fixed proton number.

Fig. 19 shows the steps:

1. A seed nucleus, such as ${}^{56}\mathrm{Fe}$, captures neutrons quickly at fixed $Z$ and moves to the right in the chart.
2. Near the drip line, the next capture is quickly reversed by photodisintegration. The nucleus must wait for a $\beta^-$ decay, which moves it one step up and to the left ($Z+1$, $N-1$). Then it captures neutrons again.
3. At the magic neutron numbers $N=50$, $82$ and $126$, closed shells bind the last neutron strongly, and the next one weakly. The path then climbs along constant $N$, with one slow $\beta$ decay after another. These waiting points collect much material.
4. When the neutron flux stops, each nucleus $\beta^-$ decays at constant mass number $A$, diagonally back to the valley of stability. The material at the waiting points becomes the abundance peaks near $A\approx80$, $130$ and $195$.

```manim
const { Dot, Line, Text, Create, FadeIn, Shift, Flash, Indicate, linear } = manim;

// Schematic N-Z chart, same scale on both axes so that beta decays (N-1, Z+1) are diagonal.
const k = 0.15;
const Pt = (N, Z) => [-6 + (N - 20) * k, -3.2 + (Z - 20) * k, 0];
const gray = '#94a3b8';
const seg = (a, b, color, w) => new Line({ start: Pt(a[0], a[1]), end: Pt(b[0], b[1]), color: color, strokeWidth: w });
const dashed = (a, b, color, n) => {
  const out = [];
  for (let i = 0; i < n; i++) {
    const t0 = i / n, t1 = (i + 0.5) / n;
    out.push(seg([a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0], [a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1], color, 2));
  }
  return out;
};
const label = (t, N, Z, size, color) => new Text({ text: t, fontSize: size, color: color }).moveTo(Pt(N, Z));

// Axes and reference lines.
const axes = [seg([20, 20], [103, 20], gray, 2), seg([20, 20], [20, 64], gray, 2)];
const axisLabels = [label('neutron number N', 90, 17.6, 20, gray), label('proton number Z', 30, 66, 20, gray)];
const valleyPts = [[22, 20], [30, 26], [46, 36], [58, 44], [68, 50], [80, 56], [90, 62]];
const valley = [];
for (let i = 0; i < valleyPts.length - 1; i++) valley.push(seg(valleyPts[i], valleyPts[i + 1], '#e5e7eb', 7));
const Nstab = (Z) => {
  for (let i = 0; i < valleyPts.length - 1; i++) {
    const [n0, z0] = valleyPts[i], [n1, z1] = valleyPts[i + 1];
    if (Z <= z1) return n0 + (n1 - n0) * (Z - z0) / (z1 - z0);
  }
  return valleyPts[valleyPts.length - 1][0];
};
const magic = [...dashed([50, 20], [50, 62], '#a78bfa', 14), ...dashed([82, 20], [82, 62], '#a78bfa', 14)];
const magicLabels = [label('N = 50', 50, 63.6, 20, '#a78bfa'), label('N = 82', 82, 63.6, 20, '#a78bfa')];
const drip = dashed([44, 22], [100, 52], '#f87171', 16);
const dripLabel = label('neutron drip line', 97, 43.5, 20, '#f87171');
const stableLabel = label('stable nuclei', 32, 34, 20, '#e5e7eb');

await scene.play(...axes.map((m) => new Create(m)), ...axisLabels.map((m) => new FadeIn(m)));
await scene.play(...valley.map((m) => new Create(m)), new FadeIn(stableLabel),
  ...magic.map((m) => new Create(m)), ...magicLabels.map((m) => new FadeIn(m)),
  ...drip.map((m) => new Create(m)), new FadeIn(dripLabel));

// r-process flow.
let cur = [30, 26];
const dot = new Dot({ point: Pt(cur[0], cur[1]), color: '#ffffff', radius: 0.09 });
const seedLabel = label('⁵⁶Fe seed', 30, 23.6, 20, '#ffffff');
await scene.play(new FadeIn(dot), new FadeIn(seedLabel));
const moveTo = async (N, Z, dur, color) => {
  const line = seg(cur, [N, Z], color, 4);
  await scene.play(new Create(line, { duration: dur, rateFunc: linear }),
    new Shift(dot, { direction: [(N - cur[0]) * k, (Z - cur[1]) * k, 0], duration: dur, rateFunc: linear }));
  cur = [N, Z];
};
await moveTo(46, 26, 1.5, '#f59e0b');
await moveTo(45, 27, 0.35, '#60a5fa');
await moveTo(48, 27, 0.35, '#f59e0b');
await moveTo(47, 28, 0.35, '#60a5fa');
await moveTo(50, 28, 0.35, '#f59e0b');
const wait1 = label('waiting point', 56, 29.5, 20, '#a78bfa');
await scene.play(new FadeIn(wait1), new Indicate(dot));
await moveTo(50, 31, 1.2, '#a78bfa');
await moveTo(82, 44, 3, '#f59e0b');
const wait2 = label('waiting point', 88, 49.5, 18, '#a78bfa');
await scene.play(new FadeIn(wait2), new Indicate(dot));
await moveTo(82, 48, 1, '#a78bfa');

// Freeze-out: beta decays at constant A back to the valley.
const freeze = label('neutron flux ends: β⁻ decays at constant A', 60, 66, 22, '#60a5fa');
const starts = [[50, 30], [66, 37], [82, 48]];
const decays = [], movers = [];
starts.forEach(([N0, Z0]) => {
  let j = 0;
  while (N0 - j > Nstab(Z0 + j)) j += 0.05;
  const end = [N0 - j, Z0 + j];
  decays.push(seg([N0, Z0], end, '#60a5fa', 4));
  const d = new Dot({ point: Pt(N0, Z0), color: '#60a5fa', radius: 0.09 });
  movers.push([d, end, [N0, Z0]]);
});
scene.add(...movers.map((m) => m[0]));
await scene.play(new FadeIn(freeze),
  ...decays.map((m) => new Create(m, { duration: 2, rateFunc: linear })),
  ...movers.map(([d, end, st]) => new Shift(d, { direction: [(end[0] - st[0]) * k, (end[1] - st[1]) * k, 0], duration: 2, rateFunc: linear })));
const peak1 = label('A ≈ 80 peak', 34, 37.5, 22, '#facc15');
const peak2 = label('A ≈ 130 peak', 70, 58, 22, '#facc15');
await scene.play(new FadeIn(peak1), new FadeIn(peak2), new Flash(movers[0][0], { color: '#facc15' }), new Flash(movers[2][0], { color: '#facc15' }));
await scene.wait(1.5);
```

**Fig. 19** Schematic $r$-process path in the chart of nuclides. Rapid neutron captures (orange) move a seed nucleus toward the neutron drip line; $\beta^-$ decays (blue) move it diagonally. At the magic numbers $N=50$ and $N=82$, the flow waits and climbs. When the neutron flux ends, the nuclei decay at constant $A$ to the valley of stability and form the abundance peaks near $A\approx80$ and $A\approx130$.

The sketch for elements with $Z\geq30$ plots abundance relative to hydrogen against proton number $Z$. It shows a steep decline after the first peak, a second peak, and smaller peaks on a gradually declining tail. These peaks are the signatures of the closed neutron shells.

##### Origin of the elements

The table summarizes where each group of nuclei comes from.

| Species in the notes | Origin or process |
| --- | --- |
| Hydrogen and helium | Big Bang nucleosynthesis |
| Lithium, beryllium, and boron | Cosmic-ray spallation. Lithium-7 is also boxed and labeled BBN. |
| Carbon-12 and oxygen-16 | Helium burning |
| Carbon-13, nitrogen-14, oxygen-17 and oxygen-18 (labeled “17 C” and “18 C”), and fluorine-19 | CNO cycle and its high-temperature extension |
| Neon through the iron peak | Carbon, neon, oxygen, and silicon burning |
| $Z\geq30$ | The $s$-, $p$-, and $r$-processes |

A brace on the right links the cosmic-ray note to C, N, and O. The two handwritten labels read as carbon-17 and carbon-18. These are almost certainly oxygen-17 and oxygen-18, which the CNO cycle and its high-temperature extension produce.

##### Slow neutron capture

The $s$-process occurs mainly in the helium-burning shells of AGB stars. The neutron flux is low, so an unstable nucleus usually decays before it captures the next neutron. The path therefore follows the valley of stability. It also produces abundance peaks at the magic neutron numbers, but at higher $Z$ than the $r$-process peaks, for example near barium and lead.

The notes cite B²FH (1957), the paper by Burbidge, Burbidge, Fowler and Hoyle that introduced these processes. The neutron-source reactions shown are

$$
\begin{aligned}
{}^{12}\mathrm{C}(p,\gamma){}^{13}\mathrm{N}
  (e^+,\nu){}^{13}\mathrm{C}(\alpha,n){}^{16}\mathrm{O},\\
{}^{22}\mathrm{Ne}(\alpha,n){}^{25}\mathrm{Mg}.
\end{aligned}
$$

## Source

Kyle Kabasares, *Stellar Astrophysics (Physics 241B, UC Irvine 2019)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{M}_\odot$ | $\unit{g}$ | Solar mass | The mass of the Sun. |
| $\mechanical{R}$ | $\unit{cm}$ | White dwarf radius | The radius of a white dwarf. |
| $\mechanical{R}_\odot$ | $\unit{cm}$ | Solar radius | The radius of the Sun. |
| $\mechanical{\rho}$ | $\unit{g\,cm^{-3}}$ | Mass density | The mass per unit volume of the white dwarf or of the stellar core. |
| $\Phi$ | $\unit{pc^{-3}\,mag^{-1}}$ | White dwarf luminosity function | The number density of white dwarfs per bolometric magnitude. |
| $\energy{L}$ | $\unit{erg\,s^{-1}}$ | Luminosity | The luminosity of a white dwarf. |
| $\energy{L}_\odot$ | $\unit{erg\,s^{-1}}$ | Solar luminosity | The power radiated by the Sun. |
| $\thermal{T}$ | $\unit{K}$ | Temperature | The temperature of a white dwarf or of the stellar core. |
| $A$ | 1 | Mass number | The number of nucleons in a nucleus. |
| $X_i$ | 1 | Mass fraction | The fraction of the gas mass contributed by species $i$. |
| $\mechanical{M}_r$ | $\unit{g}$ | Enclosed mass | The stellar mass within radius $\mechanical{r}$. |
| $\mechanical{\vec{p}}$ | $\unit{g\,cm\,s^{-1}}$ | Electron momentum | The momentum of the electrons in the dense core. |
| $\energy{E}$ | $\unit{MeV}$ | Electron energy | The energy of the electrons, plotted in the collapse sketch. |
| $f$ | — | Electron distribution | The distribution sketched against electron energy, with no stated normalization. |
| $\delta\mechanical{m}_{np}$ | $\unit{MeV\,c^{-2}}$ | Neutron–proton mass difference | The mass-difference scale marked near the end of the energy distribution. |
| $\thermal{S}_\gamma$ | $\unit{erg\,K^{-1}}$ | Radiation entropy | The entropy scale in the plot, expressed in units of the Boltzmann constant. |
| $\thermal{k}$ | $\unit{erg\,K^{-1}}$ | Boltzmann constant | The conversion factor between temperature and energy per particle. |
| $\mechanical{\rho}_c$ | $\unit{g\,cm^{-3}}$ | Central mass density | The density at the center of the core before collapse. |
| $\thermal{T}_c$ | $\unit{K}$ | Central temperature | The temperature at the center of the core before collapse. |
| $\tau_{\mathrm{dyn}}$ | $\unit{s}$ | Dynamical time scale | The characteristic time for core collapse under gravity. |
| $\mechanical{G}$ | $\unit{cm^3\,g^{-1}\,s^{-2}}$ | Gravitational constant | The proportionality constant in Newton's law of gravitation. |
| $\langle\mechanical{\rho}\rangle$ | $\unit{g\,cm^{-3}}$ | Mean mass density | The mean density of the collapsing core. |
| $\mechanical{m}_e$ | $\unit{g}$ | Electron mass | The particle mass on the electron side of the degeneracy comparison. |
| $\mechanical{m}_n$ | $\unit{g}$ | Neutron mass | The particle mass on the neutron side of the degeneracy comparison. |
| $Z$ | 1 | Proton number | The number of protons in the nucleus. |
| $B$ | $\unit{MeV}$ | Nuclear binding energy | The energy needed to separate a nucleus into free nucleons. |
| $a_V$, $a_S$, $a_C$, $a_A$ | $\unit{MeV}$ | Mass-formula coefficients | The volume, surface, Coulomb and asymmetry coefficients of the semi-empirical mass formula. |
| $\mu_e$, $\mu$ | 1 | Mass per degenerate particle | The mass per electron or per neutron in atomic mass units in the Chandrasekhar mass. |
| $\mechanical{c}$ | $\unit{cm\,s^{-1}}$ | Speed of light | Converts the mass equivalent into energy. |
| $N$ | 1 | Neutron number | The number of neutrons in the nucleus in the neutron-drip diagram. |

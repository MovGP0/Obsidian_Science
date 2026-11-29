---
title: "Post-main-sequence evolution, mass loss, and shell burning"
---

> [!TLDR]
> When core hydrogen is exhausted, the helium core contracts and heats while a hydrogen-burning shell makes the envelope expand, so the star becomes a red giant. Helium then ignites quietly or in a flash, depending on the mass, and the star later burns helium and hydrogen in two shells.

## Worked lecture material

The main sequence ends when the core has no more hydrogen to burn. This note follows what happens next. It uses one rule many times: a core without fuel contracts and heats up, and the layers outside it respond. The final section shows the complete path of a $1\,\mechanical{M}_\odot$ star in one animation.

##### 2.3 Leaving the main sequence

The behavior depends first on whether the star is fully convective.

- Stars with $\mechanical{M}<0.3\mechanical{M}_\odot$ are fully convective. Convection mixes fresh hydrogen into the core, so the star can burn almost all its hydrogen. The notes estimate a nuclear time scale $\tau_{\mathrm{nuc}}\sim10^{12}\,\unit{yr}$. This is much longer than the age of the universe, about $\quantity{10^{10}}{yr}$. No such star has left the main sequence yet.
- A star with $\mechanical{M}>0.3\mechanical{M}_\odot$ has a radiative region around the core. The core uses up its own hydrogen, but no new hydrogen arrives.

##### Core contraction

After core hydrogen is exhausted, the core is made of helium and produces no nuclear energy. The star continues to radiate. The core therefore loses energy and contracts.

Why does a contracting core become hotter instead of cooler? The virial theorem gives the answer: for a self-gravitating ideal gas, half of the released gravitational energy goes into heat. The ideal-gas law $\mechanical{P}=n\thermal{k}\thermal{T}$ shows the result: pressure, density and temperature all increase. The notes mark this with upward arrows and the remark that the gravitational potential sets the outcome.

Two outcomes are possible:

- Density “wins”: the electrons become degenerate before the core is hot enough for helium burning. Degeneracy pressure then supports the core, and contraction slows.
- Temperature “wins”: the core reaches about $\quantity{10^8}{K}$ and helium ignites.

As hydrogen becomes helium, the helium core grows. The notes mark increases in central density $\mechanical{\rho}_c$ and temperature $\thermal{T}$. Their arrows form a cycle that repeats for each fuel: core heating, nuclear burning, fuel exhaustion, core contraction, and again core heating.

##### Shell burning and the mirror principle

Hydrogen still exists just outside the helium core. The contracting core heats this layer until hydrogen burns in a thin shell. In this shell, hydrogen burns through the CNO cycle.

When a shell source is active, the star follows an empirical rule called the mirror principle: when the core contracts, the envelope expands, and when the core expands, the envelope contracts. The notes mark the envelope with a decrease in $\mu$ and an increase in $\mechanical{r}$. The outer layers expand and cool, and the star moves to the right in the Hertzsprung–Russell diagram.

The notes compare the two time scales:

$$
t_{\mathrm{KH}}\sim10^7\,\unit{yr},\qquad
\tau_{\mathrm{nuc}}\sim10^{10}\,\unit{yr},\qquad
\frac{t_{\mathrm{KH}}}{\tau_{\mathrm{nuc}}}\sim10^{-3}\sim0.1\%.
$$

Any phase that runs on the Kelvin–Helmholtz time is therefore about $1000$ times shorter than the main sequence. We then expect about $1000$ times fewer stars in that phase.

The notes associate the fast expansion with $\mechanical{M}<1.5\mechanical{M}_\odot$ and label the first red giant phase for $\mechanical{M}\geq1.5\mechanical{M}_\odot$.

> [!note]
> In standard models, the fast crossing on the Kelvin–Helmholtz time occurs in stars above about $1.5$–$2\,\mechanical{M}_\odot$. Their helium core is not degenerate and becomes too massive to support itself (the Schönberg–Chandrasekhar limit), so it contracts quickly. Lower-mass stars have a degenerate core and cross the subgiant branch slowly, on the nuclear time of the shell.

##### Hertzsprung gap

The fast crossing produces a region in the Hertzsprung–Russell diagram with few stars, the Hertzsprung gap. The notes give spectral classes A5–G0 and magnitudes from $+1$ to $-3$ for it. The sketch plots $V$ against $B-V$ for a globular cluster with $10^4$ to $10^6$ stars. A dotted transition joins the lower curved track to the steep segment labeled RGB, or red giant branch.

##### Evolutionary tracks and age indicators

A star cluster contains stars of the same age and composition but different masses. More massive stars leave the main sequence first. The cluster color–magnitude diagram therefore shows the age through:

- the main-sequence turnoff point (T.O.P.);
- the location of the red giant branch (RGB);
- the location of the asymptotic giant branch (AGB).

The notes mark stars with $\mechanical{M}<5.0\mechanical{M}_\odot$ (“A and B stars” on the main sequence) as stars that make a clump of core-helium-burning giants, and more massive stars as stars that do not.

![[Kyle Kabasares - Stellar Astrophysics - stellar evolutionary tracks.png|**Fig. 8** Stellar evolutionary tracks in log luminosity and log effective temperature, with the burning stages and helium flash marked]]

The tracks carry mass labels of $0.5$, $1$, $1.25$, $1.5$, $2.25$, $3$, $5$, $9$, and $15$ solar masses. The dotted $0.5\mechanical{M}_\odot$ track is separate from the solid tracks. The annotations mark hydrogen burning, core contraction, hydrogen shell burning, the RGB, the helium flash, the horizontal branch (HB), and the AGB.

##### Sampling of time

The number of stars in each part of a cluster diagram is proportional to the time that a star spends there. The cluster sketch plots visual magnitude $V$ against $B-V$. Its marked ranges are $2$ to $20$ in $V$ and $-0.2$ to $1.8$ in $B-V$. It compares the young Pleiades (M45) with the older clusters M5 and M67. It labels the subgiant branch (SGB), red giant branch, horizontal branch, and asymptotic giant branch.

![[Kyle Kabasares - Stellar Astrophysics - cluster color-magnitude sequences.png|**Fig. 9** Color–magnitude sequences for the Pleiades, M5, and M67]]

Some cluster stars lie above the turnoff on the main sequence. These blue stragglers are probably the products of mass transfer or mergers in binaries.

##### Globular cluster ages in the 1990s

In the 1990s, globular cluster ages of $\quantity{10}{Gyr}$ to $\quantity{18}{Gyr}$ conflicted with an estimated universe age $t_{\mathrm{univ}}<10\,\unit{Gyr}$. Three changes removed the conflict:

1. Dark energy changed the universe age estimate to $t_{\mathrm{univ}}=\quantity{14}{Gyr}$.
2. Hipparcos increased the estimated distance to globular clusters by $10\%$. The inferred luminosities increased, and brighter turnoff stars are younger.
3. Calculations of stellar atmospheres changed.

For HD 140283, the “Methuselah Star,” H. Bond et al. (2013) give an age of $(14.5\pm0.8)\,\unit{Gyr}$. The present value is $t_{\mathrm{univ}}=\quantity{13.8}{Gyr}$. The two values agree within the uncertainty. Later analyses with improved parallax and composition give about $\quantity{12}{Gyr}$ to $\quantity{13.7}{Gyr}$ for HD 140283, which removes the tension.

##### Mass loss

Stars also lose mass through winds. The notes identify luminosity, terminal wind speed $\mechanical{v}_\infty$, and metallicity $Z$ as relevant. For hot massive stars, radiation pressure on spectral lines drives the wind. More metals give more lines and a stronger wind.

$$
\dot{\mechanical{M}}\propto
\frac{\energy{L}^{1/\alpha_{\mathrm{eff}}}}{\mechanical{v}_\infty\mechanical{R}^{1/2}},
\qquad
\dot{\mechanical{M}}\,\mechanical{v}_\infty\mechanical{R}^{1/2}
\propto\energy{L}^{1/\alpha_{\mathrm{eff}}}.
$$

The product $\dot{\mechanical{M}}\,\mechanical{v}_\infty\mechanical{R}^{1/2}$ is the modified wind momentum. Here $\alpha_{\mathrm{eff}}$ is the effective line-force exponent, and the exponent $1/\alpha_{\mathrm{eff}}$ is about $1.5$–$2$ (Kudritzki and Puls 2000). The notes write a linear dependence on $\energy{L}$.

The sketch shows data scattered around a rising straight line. The axes are unmarked.

For an $80\mechanical{M}_\odot$ star, the notes give $\dot{\mechanical{M}}\sim2\times10^{-5}\mechanical{M}_\odot\,\unit{yr^{-1}}$ and write

$$
\tau_{\dot{\mechanical{M}}}=\frac{\mechanical{M}}{\dot{\mechanical{M}}}
=\quantity{4\times10^6}{yr},
\qquad
t_{\mathrm{nuc}}\simeq\quantity{2\times10^5}{yr}.
$$

> [!note]
> The numerical value and the units of $\tau_{\dot{\mechanical{M}}}$ use $\mechanical{M}/\dot{\mechanical{M}}$. The handwritten fraction is inverted and is corrected here. The notes label this time $t_{\mathrm{MS}}$, but it is the mass-loss time scale, not the main-sequence lifetime. The main-sequence lifetime of an $80\mechanical{M}_\odot$ star is about $\quantity{3\text{–}4}{Myr}$, so the wind removes a large fraction of the mass during this phase. The notes do not explain the value of $t_{\mathrm{nuc}}$.

The upper diagram plots luminosity in solar units against temperature in kelvins. Its luminosity marks run from $10^{-4}$ to $10^6$, and its temperature decreases to the right from $\quantity{50000}{K}$ to $\quantity{3000}{K}$. The black main sequence carries mass labels of $120$, $60$, $30$, $15$, $9$, $5$, $3$, $2$, $1$, $0.4$, and $0.1$ solar masses. Red tracks extend away from the main sequence. The $1\mechanical{M}_\odot$ point is circled.

![[Kyle Kabasares - Stellar Astrophysics - main sequence and post-main-sequence tracks.png|**Fig. 10** Main sequence with mass labels and red tracks that show evolution away from it]]

The lower diagram repeats the cluster sequences in [[#Sampling of time|Fig. 9]], including the Pleiades, M5, M67, and the labeled evolutionary branches.

##### Red giant branch

On the red giant branch, the hydrogen shell adds helium to the core, and the core contracts further. The envelope expands to a large radius, and the luminosity increases strongly.

The core can become degenerate. The uncertainty relation $\Delta\mechanical{x}\,\Delta\mechanical{p}\geq\hbar/2$ explains why: when the electrons are confined in a small volume, their momentum must be large. This gives a pressure that does not depend on temperature. When central density “wins,” degeneracy stops the increase of central density.

The notes associate $\mechanical{M}<0.4\mechanical{M}_\odot$ with a helium white dwarf. Such single stars have not yet evolved, so helium white dwarfs occur only in binaries, where a companion removes the envelope early. When temperature “wins,” helium ignites.

| Mass range in the notes | Helium ignition | Central conditions |
| --- | --- | --- |
| $\mechanical{M}>1.5\mechanical{M}_\odot$ | Slow ignition | $\thermal{T}_c\sim10^8\,\unit{K}$ and $\mechanical{\rho}_c<10^6\,\unit{g\,cm^{-3}}$ |
| $0.4\mechanical{M}_\odot\leq\mechanical{M}\leq1.5\mechanical{M}_\odot$ | Helium flash | $\thermal{T}_c\sim10^8\,\unit{K}$ and $\mechanical{\rho}\sim10^6\,\unit{g\,cm^{-3}}$ |

Current stellar models place the upper mass limit for the helium flash near $2\mechanical{M}_\odot$ (about $1.8$–$2.2\mechanical{M}_\odot$, depending on composition), not at the $1.5\mechanical{M}_\odot$ given in the notes.

Why is ignition in a degenerate core a flash? In partially degenerate helium, $\mechanical{P}\mechanical{V}\ne N\thermal{k}\thermal{T}$: the pressure hardly depends on temperature. When burning starts, the temperature increases, but the pressure does not. The core does not expand and cool, so the burning rate increases further. This is a thermal runaway. It stops only when the temperature is high enough to remove the degeneracy. Then the core expands, and the star settles on the horizontal branch.

##### The Earth and the red giant Sun

A red giant Sun is much more luminous. The equilibrium temperature of a planet at a fixed distance is proportional to $\energy{L}^{1/4}$. The notes assume a luminosity ten times the present value:

$$
\frac{\thermal{T}_{\mathrm{Earth,future}}}{\thermal{T}_{\mathrm{Earth,now}}}
=\left(\frac{\energy{L}_{\odot,f}}{\energy{L}_{\odot,n}}\right)^{1/4}
=10^{1/4}\approx1.78.
$$

The result is $\thermal{T}_\oplus\colon\quantity{290}{K}\to\quantity{517}{K}$. This ratio of ten applies to the lower red giant branch. At the tip of the red giant branch, $\energy{L}\sim2000\,\energy{L}_\odot$ gives a factor $2000^{1/4}\approx6.7$ and a temperature of about $\quantity{1900}{K}$. This simple estimate ignores the growth of the Earth's orbit as the Sun loses mass, and it ignores a possible engulfment of the Earth.

##### Triple-alpha process

Helium burns through the triple-alpha process, $3\,{}^4\mathrm{He}\to{}^{12}\mathrm{C}$. No stable nucleus with mass number $8$ exists. Two helium nuclei form ${}^8\mathrm{Be}$, which decays again after about $\quantity{10^{-16}}{s}$, the contact time given in the notes. A third helium nucleus must arrive within this short time. The sketch shows this third nucleus as it approaches the pair. The process is therefore very sensitive to density and temperature.

Further helium capture turns carbon into oxygen:

$$
{}^{12}\mathrm{C}({}^{4}\mathrm{He},\gamma){}^{16}\mathrm{O}.
$$

For roughly $1.5\mechanical{M}_\odot\leq\mechanical{M}\lesssim6\mechanical{M}_\odot$, the notes say that more massive stars make more oxygen-16. The next capture, from oxygen-16 to neon-20, is slow at helium-burning temperatures. The source crosses this reaction out and adds “Ne doesn't have the right structure”: neon-20 has no resonance at the right energy.

The notes estimate that the Sun will leave a $0.6\mechanical{M}_\odot$ carbon–oxygen white dwarf.

##### Double shell burning

After core helium is exhausted, a carbon–oxygen core is surrounded by an inner helium-burning shell and an outer hydrogen-burning shell. The star climbs the asymptotic giant branch (AGB). The notes give the duration as less than $1\%$ of the main-sequence lifetime.

![[Kyle Kabasares - Stellar Astrophysics - double-shell burning.png|**Fig. 11** Carbon–oxygen core with helium burning in the inner shell and hydrogen burning in the outer shell]]

The second diagram is for a $5\mechanical{M}_\odot$ Population I star. It plots the fractional mass coordinate $\mechanical{m}/\mechanical{M}$ against time in units of $\quantity{10^7}{yr}$. It marks stages A, B, C, F, and G. The red boundaries mark the convective outer layer and regions labeled H–He, He–C, and C.O. The late convective boundary rises steeply near the right side of the diagram.

![[Kyle Kabasares - Stellar Astrophysics - five-solar-mass burning and convection history.png|**Fig. 12** Burning and convection regions over time in a five-solar-mass Population I star]]

##### Summary: the path of a one-solar-mass star

Fig. 13 combines the stages for a $1\,\mechanical{M}_\odot$ star. The left panel shows a schematic track in the Hertzsprung–Russell diagram. The right panel shows a cross-section of the star at each stage (not to scale; the real red giant is about $100$ times larger than the main-sequence star).

1. Main sequence: hydrogen burns in the core.
2. Subgiant: the helium core contracts, and hydrogen burns in a shell.
3. Red giant branch: the envelope expands strongly, and the degenerate core grows.
4. Helium flash at the tip of the red giant branch.
5. Horizontal branch (red clump for solar composition): helium burns in the core, and hydrogen burns in a shell.

```manim
const { Dot, Line, Circle, Text, Create, FadeIn, FadeOut, Transform, Shift, Flash, linear } = manim;

// Schematic 1 M_sun track. Left panel: HR diagram (log Teff decreases to the right).
const X = (lt) => -6.2 + (3.82 - lt) / 0.40 * 6.0;
const Y = (ll) => -2.9 + (ll + 0.5) / 4.0 * 5.6;
const P = (lt, ll) => [X(lt), Y(ll), 0];
const axisColor = '#94a3b8';
const xAxis = new Line({ start: [-6.5, -3.1, 0], end: [0.2, -3.1, 0], color: axisColor, strokeWidth: 2 });
const yAxis = new Line({ start: [-6.5, -3.1, 0], end: [-6.5, 3.0, 0], color: axisColor, strokeWidth: 2 });
const labels = [
  new Text({ text: 'L / L☉', fontSize: 20, color: axisColor }).moveTo([-6.0, 3.35, 0]),
  new Text({ text: 'Teff (K)', fontSize: 20, color: axisColor }).moveTo([-0.6, -3.65, 0]),
];
[[3.778, '6000'], [3.602, '4000'], [3.477, '3000']].forEach(([lt, s]) => {
  labels.push(new Text({ text: s, fontSize: 18, color: axisColor }).moveTo([X(lt), -3.45, 0]));
});
[[0, '1'], [1, '10'], [2, '100'], [3, '1000']].forEach(([ll, s]) => {
  labels.push(new Text({ text: s, fontSize: 18, color: axisColor }).moveTo([-7.0, Y(ll), 0]));
});

const pts = [P(3.755, -0.15), P(3.775, 0.22), P(3.69, 0.45), P(3.665, 0.65), P(3.47, 3.35), P(3.68, 1.65)];
const segColors = ['#facc15', '#fb923c', '#ef4444', '#ef4444', '#60a5fa'];
const segs = [];
for (let i = 0; i < pts.length - 1; i++) {
  segs.push(new Line({ start: pts[i], end: pts[i + 1], color: segColors[i], strokeWidth: 4 }));
}
const dot = new Dot({ point: pts[0], color: '#ffffff', radius: 0.11 });

// Right panel: cross-section of the star.
const C = [4.0, -0.5, 0];
const env = (r, color) => new Circle({ radius: r, color: color, fillOpacity: 0.35, strokeWidth: 2 }).moveTo(C);
const core = (r, color) => new Circle({ radius: r, color: color, fillOpacity: 0.9, strokeWidth: 1 }).moveTo(C);
const shell = (r) => new Circle({ radius: r, color: '#ef4444', fillOpacity: 0, strokeWidth: 6 }).moveTo(C);
const caption = (a, b) => [
  new Text({ text: a, fontSize: 26, color: '#ffffff' }).moveTo([4.0, 3.3, 0]),
  new Text({ text: b, fontSize: 19, color: '#cbd5e1' }).moveTo([4.0, 2.75, 0]),
];

const envelope = env(1.0, '#facc15');
const kern = core(0.35, '#f97316');
const ring = shell(0.33).setStrokeOpacity(0);
let cap = caption('1  Main sequence', 'H → He in the core');

await scene.play(new Create(xAxis), new Create(yAxis), ...labels.map((t) => new FadeIn(t)));
await scene.play(new FadeIn(dot), new FadeIn(envelope), new FadeIn(kern), ...cap.map((t) => new FadeIn(t)));
await scene.play(new Create(segs[0], { duration: 2, rateFunc: linear }),
  new Shift(dot, { direction: [pts[1][0] - pts[0][0], pts[1][1] - pts[0][1], 0], duration: 2, rateFunc: linear }));

const stage = async (i, title, text, envNew, coreNew, ringNew, dur) => {
  const capNew = caption(title, text);
  await scene.play(
    new Create(segs[i], { duration: dur, rateFunc: linear }),
    new Shift(dot, { direction: [pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1], 0], duration: dur, rateFunc: linear }),
    new Transform(envelope, envNew, { duration: dur }),
    new Transform(kern, coreNew, { duration: dur }),
    new Transform(ring, ringNew, { duration: dur }),
    ...cap.map((t) => new FadeOut(t, { duration: 0.5 })),
    ...capNew.map((t) => new FadeIn(t, { duration: 0.5 }))
  );
  cap = capNew;
};

await stage(1, '2  Subgiant', 'He core contracts, H burns in a shell', env(1.3, '#fde047'), core(0.3, '#9ca3af'), shell(0.38), 2);
await stage(2, '3  Red giant branch', 'envelope expands, degenerate core grows', env(2.1, '#f87171'), core(0.27, '#9ca3af'), shell(0.33), 1.5);
await stage(3, '3  Red giant branch', 'envelope expands, degenerate core grows', env(2.6, '#ef4444'), core(0.25, '#d1d5db'), shell(0.31), 3);

const flashCap = caption('4  Helium flash', 'runaway He ignition in the degenerate core');
await scene.play(new Flash(kern, { color: '#fde047' }), new Flash(dot, { color: '#fde047' }),
  ...cap.map((t) => new FadeOut(t, { duration: 0.5 })), ...flashCap.map((t) => new FadeIn(t, { duration: 0.5 })));
cap = flashCap;
await scene.wait(0.5);

await stage(4, '5  Horizontal branch', 'He → C, O in the core, H in a shell', env(1.5, '#fb923c'), core(0.32, '#60a5fa'), shell(0.4), 2);
await scene.wait(1.5);
```

**Fig. 13** Schematic evolution of a $1\,\mechanical{M}_\odot$ star. The dot moves along the track in the Hertzsprung–Russell diagram (left), and the cross-section (right) shows the core, the burning shell (red ring) and the envelope at each stage. The track and the radii are schematic.

## Source

Kyle Kabasares, *Stellar Astrophysics (Physics 241B, UC Irvine 2019)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{M}$ | $\unit{g}$ | Stellar mass | The total mass of the star. |
| $\mechanical{M}_\odot$ | $\unit{g}$ | Solar mass | The mass of the Sun. |
| $\mechanical{r}$ | $\unit{cm}$ | Radial distance | The distance from the center of the star. |
| $\mechanical{R}$ | $\unit{cm}$ | Stellar radius | The radius of the star in the wind-momentum relation. |
| $\mechanical{\rho}$ | $\unit{g\,cm^{-3}}$ | Mass density | The mass per unit volume in the core. |
| $\mechanical{\rho}_c$ | $\unit{g\,cm^{-3}}$ | Central mass density | The density at the center of the star. |
| $\mechanical{V}$ | $\unit{cm^3}$ | Volume | The volume of the gas in the ideal-gas comparison. |
| $\mechanical{P}$ | $\unit{dyn\,cm^{-2}}$ | Pressure | The local force per unit area exerted by the stellar material. |
| $\thermal{T}$ | $\unit{K}$ | Temperature | The local thermodynamic temperature. |
| $\thermal{T}_c$ | $\unit{K}$ | Central temperature | The temperature at the center of the star. |
| $n$ | $\unit{cm^{-3}}$ | Particle number density | The number of gas particles per unit volume. |
| $N$ | 1 | Particle count | The number of particles in the gas volume. |
| $\thermal{k}$ | $\unit{erg\,K^{-1}}$ | Boltzmann constant | The conversion factor between temperature and energy per particle. |
| $\mu$ | 1 | Mean molecular weight | The mean particle mass in atomic mass units. |
| $\energy{L}$ | $\unit{erg\,s^{-1}}$ | Stellar luminosity | The power that the star radiates. |
| $\energy{L}_{\odot,f}$, $\energy{L}_{\odot,n}$ | $\unit{erg\,s^{-1}}$ | Future and present solar luminosity | The two luminosities used in the temperature ratio. |
| $t_{\mathrm{KH}}$ | $\unit{yr}$ | Kelvin–Helmholtz time scale | The time over which contraction can supply the luminosity. |
| $\tau_{\mathrm{nuc}}$ | $\unit{yr}$ | Nuclear time scale | The duration over which nuclear burning can supply the star's energy. |
| $t_{\mathrm{nuc}}$ | $\unit{yr}$ | Nuclear time estimate | The time value that the notes give for the $80\mechanical{M}_\odot$ star. |
| $t_{\mathrm{univ}}$ | $\unit{Gyr}$ | Age of the universe | The cosmological age compared with estimates for globular clusters. |
| — | $\unit{Gyr}$ | Stellar and cluster ages | Age estimates for globular clusters and HD 140283. |
| $Z$ | 1 | Metallicity | The fraction of stellar mass in elements heavier than helium. |
| $V$ | 1 | Visual magnitude | The vertical coordinate in the cluster sketches. |
| $B-V$ | 1 | Color index | The difference between the blue and visual magnitudes. |
| $\dot{\mechanical{M}}$ | $\unit{g\,s^{-1}}$ | Mass-loss rate | The rate at which the star loses mass, expressed as a positive magnitude. |
| $\mechanical{v}_\infty$ | $\unit{cm\,s^{-1}}$ | Terminal wind speed | The speed that the wind approaches far from the star. |
| $\tau_{\dot{\mechanical{M}}}$ | $\unit{yr}$ | Mass-loss time scale | The stellar mass divided by the mass-loss rate. |
| $\alpha_{\mathrm{eff}}$ | 1 | Effective line-force exponent | The exponent that sets the luminosity dependence of the modified wind momentum. |
| $\thermal{T}_\oplus$, $\thermal{T}_{\mathrm{Earth,now}}$, $\thermal{T}_{\mathrm{Earth,future}}$ | $\unit{K}$ | Earth temperature | The present and estimated future temperatures in the red giant example. |
| $\Delta\mechanical{x}$ | $\unit{cm}$ | Position uncertainty | The spatial uncertainty of an electron in the degeneracy argument. |
| $\Delta\mechanical{p}$ | $\unit{g\,cm\,s^{-1}}$ | Momentum uncertainty | The momentum uncertainty in the degeneracy argument. |
| $\hbar$ | $\unit{erg\,s}$ | Reduced Planck constant | The quantum of action in the uncertainty relation. |
| $\mechanical{m}/\mechanical{M}$ | 1 | Fractional mass coordinate | The enclosed mass as a fraction of the total stellar mass. |

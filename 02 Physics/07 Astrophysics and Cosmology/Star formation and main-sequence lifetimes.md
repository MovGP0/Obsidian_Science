---
title: "Star formation and main-sequence lifetimes"
---

> [!TLDR]
> A protostar contracts until hydrogen fusion starts, and then it stays on the main sequence for a time $t_{\mathrm{MS}}\approx\quantity{10}{Gyr}\,(\mechanical{M}/\mechanical{M}_\odot)^{-2.5}$. Objects below about $0.08\,\mechanical{M}_\odot$ never start hydrogen fusion and become brown dwarfs.

## Worked lecture material

This note follows a star from its formation to the main sequence. Mass is the key parameter. It decides whether the object becomes a star or a brown dwarf, how bright the star is, and how long it lives.

##### Stellar evolution

How do we know the internal structure and evolution of a star? We build a model and compare it with observations:

1. Write the differential equations that describe the stellar interior.
2. Include thermonuclear reactions, radiative transport, convection, conduction where applicable, and an equation of state.
3. Choose the boundary conditions.
4. Integrate numerically to obtain $\mechanical{M}$, $\energy{L}$, $\mechanical{R}$, and $\thermal{T}$.
5. Compare the results with observations. The results depend on age and composition.

[[Stellar structure equations, homology, and energy transport]] gives the equations and their homology scalings.

##### Young stellar objects

The notes use YSO for *young stellar object*. A YSO forms when a cold cloud core contracts under its own gravity. Contraction releases gravitational energy and heats the core. As the protostar becomes a star, thermonuclear fusion replaces gravitational contraction as the main energy source.

The classification list gives classes 0, 1, and 2:

- Class 0: the object is still contracting inside its cloud. The sketch shows arrows that point into the cloud.
- Class I and class II (protostars and classical T Tauri stars): the notes call these “stars” with nuclear burning. More precisely, they are pre-main-sequence objects. Accretion and gravitational contraction power them, with some deuterium burning. The two sketches show a star with a bipolar outflow and a star with arrows that point outward in several directions.

Hydrogen fusion starts only at the zero-age main sequence.

##### Signatures of the YSO phase

1. Visible light varies over hours or days. The notes link this to temperature and density irregularities.
2. Emission lines can come from the disk, surfaces, or outflow.
3. YSOs have more infrared luminosity than older stars of the same mass $\mechanical{M}$ and radius $\mechanical{R}$. The surrounding dust absorbs light and emits it again in the infrared.
4. High activity includes flows, starspots, and coronal emission. The notes link rapid rotation to more convection and stronger magnetic fields $\magnetic{\vec{B}}$.

##### Zero-age main sequence

Most stars are on the main sequence in an unbiased (“honest”) sample, because stars spend most of their lives there. Both sketches plot absolute visual magnitude $M_V$ against color index $B-V$.

![[Kyle Kabasares - Stellar Astrophysics - HR diagram for 101 brightest stars.png|**Fig. 6** Color–magnitude sketch of the 101 brightest stars, with Rigel, Sirius A, Betelgeuse, and the red giants labeled]]

![[Kyle Kabasares - Stellar Astrophysics - HR diagram for nearest stars.png|**Fig. 7** Color–magnitude sketch of the nearest stars, with the main sequence and the white dwarf group labeled]]

The two samples look different. The brightest stars include many luminous giants and hot stars that we can see from far away. The nearest stars are mostly faint main-sequence dwarfs and white dwarfs. This is a selection effect.

The nearest-star sketch marks $M_V=0$ near the top and $B-V=0.0$ near $\quantity{10^4}{K}$. Effective temperature increases toward the left. The handwriting marks the upper main sequence with $\quantity{10^3}{yr}$ and “O stars.” The correct main-sequence lifetime of O stars is a few million years, about $\quantity{3\times10^6}{yr}$ to $\quantity{10^7}{yr}$. The handwriting marks the lower main sequence with $\quantity{10^{12}}{yr}$. The upper arrow ends near the Sirius A label.

##### Life on the main sequence

Mass is the primary factor. Composition is secondary. Mass sets the radius, luminosity, and effective temperature. It also sets the types of nuclear reactions and the regions where convection moves the material.

On the main sequence, hydrogen becomes helium through the proton–proton chains or the CNO cycle. In each case, four protons become one helium nucleus with two protons and two neutrons. Two of the original electrons are no longer needed for charge balance. The number of particles therefore decreases. The ideal-gas relation $\mechanical{P}=n\thermal{k}\thermal{T}$ then shows what happens: at lower particle number density $n$, the core must contract and heat up to keep the pressure $\mechanical{P}$ that supports the star.

The notes give $1.5\mechanical{M}_\odot$ as the dividing mass between pp-dominated and CNO-dominated burning in this lecture. CNO burning depends much more strongly on temperature, so it dominates in hotter, more massive cores. The comparison of low-mass and high-mass stars continues:

1. CNO reactions generate energy in a smaller region near the center. The steep energy flux makes the center convective.
2. Stars below about $1.3$–$1.5\mechanical{M}_\odot$ have cool envelopes with more neutral hydrogen and $\mathrm{H}^-$. The high opacity gives them convective envelopes, a redder color, and weaker ultraviolet emission. More massive stars have radiative envelopes. (The handwritten notes put the neutral hydrogen at $\mechanical{M}\geq1.5\mechanical{M}_\odot$, which is the reverse.)
3. Stars above about $1.3$–$1.5\mechanical{M}_\odot$ usually rotate faster. They have no deep convective envelope, so magnetic braking is weak.
4. The notes attribute most of the opacity to metals, represented by $Z$. More metals hide more of the stellar interior and make the star redder. Metal-poor stars are bluer. For clusters and galaxies, an old population and a metal-rich population can both look red. This is the age–metallicity degeneracy.
5. The correlations of luminosity, temperature, radius, and age with mass follow the trends from homology.

Convection occurs only in part of the star. The notes use the absence of nuclear products at the surface as evidence that convection does not mix the whole star.

The lecture also mentions the lithium problem of Big Bang nucleosynthesis: the lithium abundance in old metal-poor stars is about three times lower than the predicted primordial value.

##### Main-sequence lifetime

A star leaves the main sequence when it has burned a fixed fraction of its hydrogen. The fuel is proportional to the mass $\mechanical{M}$, and the rate of fuel use is proportional to the luminosity $\energy{L}$. Therefore

$$
t_{\mathrm{MS}}\propto\frac{\mechanical{M}}{\energy{L}}.
$$

The observed mass–luminosity relation is approximately $\energy{L}\propto\mechanical{M}^{3.5}$. Normalized to the Sun, with a solar main-sequence lifetime of about $\quantity{10}{Gyr}$:

$$
t_{\mathrm{MS}}\approx\quantity{10}{Gyr}\left(\frac{\mechanical{M}}{\mechanical{M}_\odot}\right)^{-2.5}.
$$

A more massive star has more fuel, but it uses the fuel much faster.

Example: a $2\,\mechanical{M}_\odot$ star lives about $\quantity{10}{Gyr}\times2^{-2.5}\approx\quantity{1.8}{Gyr}$. A $10\,\mechanical{M}_\odot$ star lives about $\quantity{30}{Myr}$. A $0.5\,\mechanical{M}_\odot$ star lives about $\quantity{57}{Gyr}$.

Limits of the formula:

- The universe is $\quantity{13.8}{Gyr}$ old. Thus every star below about $0.9\,\mechanical{M}_\odot$ that ever formed is still on the main sequence.
- At high masses, the luminosity increases more slowly than $\mechanical{M}^{3.5}$, approximately as $\mechanical{M}$ near the Eddington limit. Then the formula gives lifetimes that are too short. Real O stars live about $\quantity{3}{Myr}$ to $\quantity{10}{Myr}$, not the $\quantity{0.4}{Myr}$ that the formula gives for $60\,\mechanical{M}_\odot$.
- Low-mass stars are fully convective and can burn almost all of their hydrogen. Their lifetimes are then even longer than the formula gives.

```graph
bounds: [-1.85, 14.1, 2.2, 4.2]
height: 440
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-1.35, 5], [2.05, 5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1, lastArrow: true}},
  {type: line, def: [[-1.35, 5], [-1.35, 13.6]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1, lastArrow: true}},
  {type: polygon, def: [[-1.35, 5], [-1.097, 5], [-1.097, 13.4], [-1.35, 13.4]], att: {fillColor: '#bbbbbb', fillOpacity: 0.35, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[-1, 4.9], [-1, 5.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [-1, 4.6, '0.1'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: line, def: [[0, 4.9], [0, 5.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [0, 4.6, '1'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: line, def: [[1, 4.9], [1, 5.1]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [1, 4.6, '10'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: line, def: [[-1.39, 6], [-1.31, 6]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [-1.43, 6, '10⁶'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-1.39, 8], [-1.31, 8]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [-1.43, 8, '10⁸'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-1.39, 10], [-1.31, 10]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [-1.43, 10, '10¹⁰'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: line, def: [[-1.39, 12], [-1.31, 12]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#64748b', strokeWidth: 1}},
  {type: text, def: [-1.43, 12, '10¹²'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: functiongraph, def: [f:10-2.5*x, -1.097, 1.778], att: {strokeColor: '#4b5563', strokeWidth: 3}},
  {type: line, def: [[-1.35, 10.14], [2.05, 10.14]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#b45309', strokeWidth: 2, dash: 2}},
  {type: line, def: [[-1.097, 5], [-1.097, 13.4]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#555555', strokeWidth: 1.5, dash: 2}},
  {type: point, def: [-0.056, 10.14], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b45309', strokeColor: '#b45309'}},
  {type: point, def: [0, 10], att: {size: 3, fixed: true, withLabel: false, fillColor: '#4b5563', strokeColor: '#4b5563'}},
  {type: text, def: [1.2, 10.45, 'age of universe, 13.8 Gyr'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#b45309'}},
  {type: text, def: [-0.1, 9.65, 'Sun'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.85, 8.6, 't ∝ M^{−2.5}'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#4b5563'}},
  {type: text, def: [-1.05, 6.1, '0.08 M☉'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-1.05, 5.55, '← brown dwarfs'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [2.1, 4.6, 'M / M☉'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-1.3, 13.75, 'lifetime (yr)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 8** Main-sequence lifetime $t_{\mathrm{MS}}=\quantity{10}{Gyr}\,(\mechanical{M}/\mechanical{M}_\odot)^{-2.5}$ for $0.08$ to $60\,\mechanical{M}_\odot$ on logarithmic axes. The dashed horizontal line is the age of the universe; it crosses the lifetime line near $0.9\,\mechanical{M}_\odot$. The shaded region below the hydrogen-burning limit of $0.08\,\mechanical{M}_\odot$ contains brown dwarfs.

##### The young Sun

The Sun also changes on the main sequence. The core contracts and heats up as the number of particles decreases, so the luminosity increases slowly. $\quantity{4.6}{Gyr}$ ago, the Sun was about $25\,\%$ fainter than today.

What does this mean for the Earth? The equilibrium temperature of a planet is proportional to $\energy{L}^{1/4}$. A luminosity of $0.75\,\energy{L}_\odot$ gives a factor $0.75^{1/4}\approx0.93$. For the present equilibrium temperature $\thermal{T}_{\mathrm{eq}}\approx\quantity{255}{K}$, the result is about $\quantity{237}{K}$, approximately $\quantity{20}{K}$ lower. This is the “20 K lower” in the notes. For comparison, the notes give a temperature change of $\quantity{6}{K}$ from the last ice age to the present. Geological evidence shows liquid water on the early Earth, so a stronger greenhouse effect must have compensated. This is the faint young Sun problem.

##### 2.2.2 Brown dwarfs

Brown dwarfs have too little mass to reach the core temperatures needed for significant hydrogen fusion. Electron degeneracy pressure stops their contraction before the core is hot enough. The notes give the hydrogen-burning mass threshold as $0.085\mechanical{M}_\odot$, or $89\mechanical{M}_J$, for solar composition and $0.1\mechanical{M}_\odot$ for metal-poor composition. Fig. 8 uses the rounded value $0.08\,\mechanical{M}_\odot$.

Deuterium burning occurs at about $\quantity{10^6}{K}$. The deuterium-to-hydrogen abundance ratio is $\mathrm{D}/\mathrm{H}\approx10^{-5}$, so this fuel is small. The burning can slow cooling for a short time. The notes give a duration below $\quantity{10^9}{yr}$ for this phase, which they call the brown dwarf main sequence. After that, a brown dwarf cools continuously.

The page puts “70%” beside stars and brown dwarfs with masses $\lesssim0.1\mechanical{M}_\odot$. The population to which the percentage applies is unclear.

The notes list the spectral classes L, T and Y in order of decreasing temperature. Arrows identify L and Y as new categories. The WISE satellite found the first six Y dwarfs in 2011. A Y dwarf found in 2014 has a temperature of about $\quantity{250}{K}$.

Where is the boundary between a brown dwarf and a planet? The IAU working definition uses deuterium burning: an object below about $13\mechanical{M}_J$ cannot burn deuterium and is called a planet.

## Source

Kyle Kabasares, *Stellar Astrophysics (Physics 241B, UC Irvine 2019)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{M}$ | $\unit{g}$ | Stellar mass | The total mass of the star. |
| $\mechanical{M}_\odot$ | $\unit{g}$ | Solar mass | The mass of the Sun. |
| $\mechanical{M}_J$ | $\unit{g}$ | Jupiter mass | The mass of Jupiter, used as a unit for brown dwarfs. |
| $\energy{L}$ | $\unit{erg\,s^{-1}}$ | Stellar luminosity | The energy that the star radiates per unit time. |
| $\energy{L}_\odot$ | $\unit{erg\,s^{-1}}$ | Solar luminosity | The present luminosity of the Sun. |
| $\mechanical{R}$ | $\unit{cm}$ | Stellar radius | The radius of the star. |
| $\thermal{T}$ | $\unit{K}$ | Temperature | The stellar temperature in the model results and the gas law. |
| $\thermal{T}_{\mathrm{eq}}$ | $\unit{K}$ | Equilibrium temperature | The temperature at which a planet radiates the stellar energy that it absorbs. |
| $t_{\mathrm{MS}}$ | $\unit{yr}$ | Main-sequence lifetime | The time that a star burns hydrogen in its core. |
| $\magnetic{\vec{B}}$ | $\unit{G}$ | Magnetic flux density | The magnetic field associated with stellar activity. |
| $M_V$ | 1 | Absolute visual magnitude | The magnitude plotted on the vertical axes of the color–magnitude diagrams. |
| $B-V$ | 1 | Color index | The difference between the blue and visual magnitudes. |
| $Z$ | 1 | Metallicity | The fraction of stellar mass in elements heavier than helium. |
| $\mechanical{P}$ | $\unit{dyn\,cm^{-2}}$ | Pressure | The gas pressure in the ideal-gas relation. |
| $n$ | $\unit{cm^{-3}}$ | Particle number density | The number of gas particles per unit volume. |
| $\thermal{k}$ | $\unit{erg\,K^{-1}}$ | Boltzmann constant | The conversion factor between temperature and energy per particle. |
| $\mathrm{D}/\mathrm{H}$ | 1 | Deuterium-to-hydrogen abundance ratio | The abundance of deuterium relative to hydrogen. |

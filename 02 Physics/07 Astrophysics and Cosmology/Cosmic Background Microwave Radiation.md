---
title: "Cosmic microwave background (CMB)"
---

> [!TLDR]
> The cosmic microwave background (CMB) is the relic thermal radiation of the hot early universe. Today it is an almost perfect blackbody with $\thermal{T}_0=\quantity{2.72548}{K}$ that peaks near $\quantity{160}{GHz}$.

## What the CMB is

The early universe was a hot, dense plasma of photons, electrons and nuclei. Thomson scattering on free electrons kept the photons in thermal equilibrium with the matter, so the radiation had a blackbody spectrum.

When the plasma cooled to about $\quantity{3000}{K}$, electrons and nuclei combined into neutral atoms. Then the photons stopped scattering and moved freely. This event is called decoupling or recombination. It occurred at redshift $z\approx1100$, about $380\,000$ years after the Big Bang. We now observe these photons from all directions as the cosmic microwave background radiation (CMBR, or CMB).

## Present temperature

The COBE FIRAS measurement, as recalibrated by Fixsen (2009), gives

$$
\thermal{T}_0=\quantity{2.72548\pm0.00057}{K}\approx\quantity{-270.425}{^\circ C}.
$$

The spectrum agrees with a Planck blackbody to better than one part in $10^4$. The specific intensity per unit frequency is

$$
B_\nu(\thermal{T})=\frac{2h\signal{\nu}^3}{\mechanical{c}^2}\,\frac{1}{\exp\!\left(\dfrac{h\signal{\nu}}{\thermal{k}_{\mathrm B}\thermal{T}}\right)-1}.
$$

Its maximum is at $h\signal{\nu}_{\mathrm{peak}}\approx2.821\,\thermal{k}_{\mathrm B}\thermal{T}$. For $\thermal{T}_0$ this gives $\signal{\nu}_{\mathrm{peak}}\approx\quantity{160.2}{GHz}$, which is in the microwave band. Fig. 1 shows the spectrum.

```graph
bounds: [-90, 455, 1040, -70]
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
  {type: functiongraph, def: [f:0.0014745*x**3/(exp(0.0176088*x)-1), 1, 1000], att: {strokeColor: '#b45309', strokeWidth: 3}},
  {type: line, def: [[160.2, 0], [160.2, 383.9]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: point, def: [160.2, 383.9], att: {size: 3, fixed: true, withLabel: false, fillColor: '#b45309', strokeColor: '#b45309'}},
  {type: text, def: [185, 395, 'peak: 160.2 GHz, 384 MJy/sr'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [520, 190, 'T₀ = 2.725 K'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#b45309'}},
  {type: text, def: [500, -45, 'frequency ν (GHz)'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-80, 430, 'B_ν (MJy/sr)'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 1** Blackbody intensity $B_\nu$ of the CMB at $\thermal{T}_0=\quantity{2.72548}{K}$ from $1$ to $\quantity{1000}{GHz}$. The dashed line marks the peak at $\quantity{160.2}{GHz}$. One MJy/sr is $10^{-20}\,\unit{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$.

## Temperature at earlier times

Expansion stretches every photon wavelength by the same factor $1+z$. A blackbody spectrum therefore stays a blackbody, but its temperature decreases:

$$
\thermal{T}(z)=\thermal{T}_0\,(1+z)=\frac{\thermal{T}_0}{a}.
$$

Example: at decoupling, $z\approx1100$ gives $\thermal{T}\approx\quantity{2.725}{K}\times1101\approx\quantity{3000}{K}$. This agrees with the temperature at which hydrogen becomes neutral. The scaling holds while the photon number is conserved and the photons do not interact. The section on the $a^{-1}$ scaling in [[Cosmic energy components and thermal equilibrium]] derives it.

## Small deviations

- The largest anisotropy is a dipole of about $\quantity{3.4}{mK}$. It comes from the motion of the Solar System relative to the CMB rest frame.
- After the dipole is removed, the temperature varies by about one part in $10^5$ across the sky. These anisotropies come from density perturbations at decoupling. [[Cosmological horizons, photon multipoles, and density spectra]] describes them.
- Hot electrons in galaxy clusters scatter CMB photons to higher energies. This changes the spectrum in the direction of the cluster. [[Comptonization and the Sunyaev–Zeldovich effect]] describes this effect.

## Related notes

- [[Cosmic energy components and thermal equilibrium]]: radiation energy density and thermal history.
- [[Cosmological horizons, photon multipoles, and density spectra]]: photon multipoles and acoustic physics.
- [[Comptonization and the Sunyaev–Zeldovich effect]]: spectral distortions by hot electrons.
- [[General relativity and the expanding-universe metric]]: the scale factor $a$.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\thermal{T}_0$ | $\unit{K}$ | Present CMB temperature | Blackbody temperature of the CMB today. |
| $\thermal{T}$, $\thermal{T}(z)$ | $\unit{K}$ | CMB temperature | Blackbody temperature at redshift $z$. |
| $B_\nu$ | $\unit{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$ | Specific intensity per unit frequency | Planck spectrum of the radiation. |
| $\signal{\nu}$, $\signal{\nu}_{\mathrm{peak}}$ | $\unit{Hz}$ | Frequency and peak frequency | Photon frequency and the frequency where $B_\nu$ is largest. |
| $z$ | $1$ | Redshift | Fractional stretch of wavelengths since emission. |
| $a$ | $1$ | Scale factor | Size of the universe relative to today, $a=1/(1+z)$. |
| $h$ | $\unit{J\,s}$ | Planck constant | Relates photon energy to frequency. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates temperature to thermal energy. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Enters the Planck law. |

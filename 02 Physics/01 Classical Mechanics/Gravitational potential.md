---
title: "Gravitational potential"
---

> [!TLDR]
> The gravitational potential $\mechanical{\Phi}=-\mechanical{G}\mechanical{M}/\mechanical{r}$ is the potential energy per unit mass near a mass $\mechanical{M}$. Its magnitude sets the escape speed $\mechanical{v}_{\mathrm{esc}}=\sqrt{2|\mechanical{\Phi}|}$.

The **[Gravitational potential](https://en.wikipedia.org/wiki/Gravitational_potential)** or **G-Potential** is given by:

$$
\mechanical{\Phi} = -\frac{\mechanical{G}\mechanical{M}}{\mechanical{r}}
$$

Here $\mechanical{M}$ is the mass of the source, $\mechanical{r}$ is the distance from its center, and $\mechanical{\Phi}$ is zero at infinity. Outside a spherical body this formula is exact. The potential is negative everywhere: a test mass must receive energy to escape to infinity. Note that the magnitude $|\mechanical{\Phi}|$ decreases as $1/\mechanical{r}$ with the radius $\mechanical{r}$. The specific values below are magnitudes $|\mechanical{\Phi}|$.

A mass $\mechanical{m}$ at the position $\mechanical{r}$ has the potential energy $\energy{E_{pot}}=\mechanical{m}\mechanical{\Phi}$. Thus $\mechanical{\Phi}$ has the unit $\unit{J\,kg^{-1}}=\unit{m^2\,s^{-2}}$, the same unit as a speed squared.

## Near the surface: the linear approximation

Close to the Earth's surface, at a small height $\mechanical{h}\ll\mechanical{R_E}$, the potential changes almost linearly:

$$
\Delta\mechanical{\Phi} \approx \mechanical{g}\,\mechanical{h}, \qquad \mechanical{g}=\frac{\mechanical{G}\mechanical{M_E}}{\mechanical{R_E}^2}\approx\quantity{9.8}{m\,s^{-2}}.
$$

This is the familiar potential energy $\mechanical{m}\mechanical{g}\mechanical{h}$ per unit mass. Fig. 1 shows where this approximation is good and where it fails.

```graph
bounds: [-0.7, 1.9, 10.6, -7.3]
height: 400
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:-6.26+6.26*(x-1), 1, 2.25], att: {strokeColor: '#e67e22', strokeWidth: 2, dash: 2, fixed: true, highlight: false}},
  {type: functiongraph, def: [f:-6.26/x, 1, 10], att: {strokeColor: '#1f4e8c', strokeWidth: 3, fixed: true, highlight: false}},
  {type: point, def: [1, -6.26], att: {size: 4, fixed: true, withLabel: false, fillColor: '#1f4e8c', strokeColor: '#1f4e8c'}},
  {type: line, def: [[2, 0], [2, -3.13]], att: {straightFirst: false, straightLast: false, strokeColor: '#c0392b', strokeWidth: 2, fixed: true, highlight: false}},
  {type: text, def: [1.15, -6.55, 'Earth surface, r = R_E'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.0, -2.3, 'Φ(r) = −GM_E/r'], att: {fixed: true, fontSize: 14, strokeColor: '#1f4e8c', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.35, 1.0, 'tangent at R_E: ΔΦ ≈ g·h'], att: {fixed: true, fontSize: 14, strokeColor: '#e67e22', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.15, -1.0, 'error at h = R_E'], att: {fixed: true, fontSize: 14, strokeColor: '#c0392b', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [10.5, 0.45, 'r / R_E'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.15, 1.6, 'Φ (10⁷ m²/s²)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Gravitational potential of the Earth from the surface to $10\,\mechanical{R_E}$. The dashed tangent at $\mechanical{R_E}$ is the linear approximation $\Delta\mechanical{\Phi}\approx\mechanical{g}\mechanical{h}$. The tangent overestimates $\Delta\mechanical{\Phi}$ by the factor $1+\mechanical{h}/\mechanical{R_E}$: by about 1 % at $\mechanical{h}=\quantity{64}{km}$ and by about 10 % at $\mechanical{h}=\quantity{640}{km}$. At $\mechanical{h}=\mechanical{R_E}$ (red segment) the tangent gives zero, but the true potential is still half of its surface value.

## Specific values

| Value                                                      | Description                                |
| ---------------------------------------------------------- | ------------------------------------------ |
| $\mechanical{\Phi_E} \approx \quantity{10^8}{m^2\,s^{-2}}$    | G-Potential of earth on the surface        |
| $\mechanical{\Phi_S} \approx \quantity{10^9}{m^2\,s^{-2}}$    | G-Potential of the Sun at Earth's position |
| $\mechanical{\Phi_M} \approx \quantity{10^{11}}{m^2\,s^{-2}}$ | G-Potential of the Milky Way on earth      |
| $\mechanical{\Phi_U} \approx \quantity{10^{17}}{m^2\,s^{-2}}$ | G-Potential of the matter in the universe  |

> [!example] Worked check of the first two values
> - Earth surface: $\mechanical{G}\mechanical{M_E}\approx\quantity{3.99\times10^{14}}{m^3\,s^{-2}}$ and $\mechanical{R_E}\approx\quantity{6.37\times10^{6}}{m}$ give $|\mechanical{\Phi_E}|=\mechanical{G}\mechanical{M_E}/\mechanical{R_E}\approx\quantity{6.3\times10^{7}}{m^2\,s^{-2}}$. This is of the order $\quantity{10^8}{m^2\,s^{-2}}$.
> - Sun at the Earth's orbit: $\mechanical{G}\mechanical{M_\odot}\approx\quantity{1.33\times10^{20}}{m^3\,s^{-2}}$ and $\quantity{1}{AU}\approx\quantity{1.50\times10^{11}}{m}$ give $|\mechanical{\Phi_S}|\approx\quantity{8.9\times10^{8}}{m^2\,s^{-2}}$.
>
> **Escape speed.** A body escapes when its kinetic energy per unit mass, $\frac12\mechanical{v}^2$, is at least $|\mechanical{\Phi}|$. Thus $\mechanical{v}_{\mathrm{esc}}=\sqrt{2|\mechanical{\Phi}|}$. This gives $\quantity{11.2}{km\,s^{-1}}$ from the Earth's surface and $\quantity{42}{km\,s^{-1}}$ from the Sun's field at the Earth's orbit.

## Calculating the G-Potential

This section estimates the order of magnitude of the potential from all matter in the Universe. It uses Newtonian gravity and rough values. The result is an estimate, not a precise value.

**Hubble Radius** (Radius of the Observable Universe)

$$
\mechanical{r_U} \approx \mechanical{c}\, T_U \approx \frac{\mechanical{c}}{\mechanical{H_0}} \approx \quantity{10^{26}}{m}
$$

- $\mechanical{c}$ is the **Speed of Light**
- $\mechanical{H_0}$ is the **Hubble Constant**
- $T_U$ is the **age of the Universe**

**Note:** the Universe can extend beyond this distance. But light, and with it gravitational influence, can reach us only from matter within the light-travel distance $d$ (inside our past light cone). Thus the estimate includes only this matter:

$$
d = \mechanical{c}\, T_U
$$

Average density of the universe

$$
\mechanical{\rho} = \quantity{10^{-26}}{kg\,m^{-3}}
$$

Magnitude of the G-Potential $|\mechanical{\Phi}|$ using the volume within a distance of $d$: a thin spherical shell with radius $\mechanical{r}$ and thickness $d\mechanical{r}$ has the mass $4\pi\mechanical{r}^2\,d\mechanical{r}\,\mechanical{\rho}$. At its center it contributes

$$
\mathrm{d} |\mechanical{\Phi}| = \frac{\mechanical{G}\left( 4\pi \mechanical{r}^2\, \mathrm{d}\mechanical{r}\, \mechanical{\rho} \right)}{\mechanical{r}}
$$

Integrating over the volume gives:

$$
|\mechanical{\Phi_U}| = \int_{0}^{\mechanical{c}\, T_U} 4\pi\, \mechanical{G}\, \mechanical{\rho}\, \mechanical{r}\, \mathrm{d} \mechanical{r} = 2\pi\, \mechanical{G}\, \mechanical{\rho}\, \mechanical{c}^2\, T_U^2
$$

With $T_U\approx\quantity{4.4\times10^{17}}{s}$ (13.8 billion years), this gives $|\mechanical{\Phi_U}|\approx\quantity{7\times10^{16}}{m^2\,s^{-2}}$, of the order $\quantity{10^{17}}{m^2\,s^{-2}}$.

> [!note] Heuristic, not an established result
> Note that $|\mechanical{\Phi_U}| \approx \mechanical{c}^2\approx\quantity{9\times10^{16}}{m^2\,s^{-2}}$ might suggest an elementary connection. This idea belongs to Mach- and Sciama-type arguments about the origin of inertia. It is an order-of-magnitude coincidence of this rough Newtonian estimate. It depends on the chosen cutoff distance and density, and it is not an established result of general relativity or cosmology.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\Phi},\mechanical{\Phi_E},\mechanical{\Phi_S},\mechanical{\Phi_M},\mechanical{\Phi_U}$ | $\unit{m^2\,s^{-2}}$ | Gravitational potential | Potential energy per unit mass; values for the Earth, Sun, Milky Way and Universe. |
| $\mechanical{G}$ | $\unit{m^3\,kg^{-1}\,s^{-2}}$ | Gravitational constant | Constant in Newton's law of gravitation. |
| $\mechanical{M},\mechanical{M_E},\mechanical{M_\odot}$ | $\unit{kg}$ | Source mass | Mass that causes the potential; mass of the Earth and of the Sun. |
| $\mechanical{m}$ | $\unit{kg}$ | Test mass | Mass in the potential. |
| $\energy{E_{pot}}$ | $\unit{J}$ | Potential energy | Gravitational potential energy of the test mass. |
| $\mechanical{r},\mechanical{R_E},\mechanical{r_U}$ | $\unit{m}$ | Distance, radius | Distance from the source center; Earth radius; Hubble radius. |
| $\mechanical{h}$ | $\unit{m}$ | Height | Height above the Earth's surface. |
| $d$ | $\unit{m}$ | Light-travel distance | Largest distance from which matter can influence us. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | Acceleration of free fall at the Earth's surface. |
| $\mechanical{v},\mechanical{v}_{\mathrm{esc}}$ | $\unit{m\,s^{-1}}$ | Speed, escape speed | Speed of a body; lowest speed to escape to infinity. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Speed of light in vacuum. |
| $\mechanical{H_0}$ | $\unit{s^{-1}}$ | Hubble constant | Present expansion rate of the Universe. |
| $T_U$ | $\unit{s}$ | Age of the Universe | Time since the Big Bang. |
| $\mechanical{\rho}$ | $\unit{kg\,m^{-3}}$ | Average density | Mean mass density of the Universe. |

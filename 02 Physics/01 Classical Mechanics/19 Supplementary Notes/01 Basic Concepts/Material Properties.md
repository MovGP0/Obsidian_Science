---
title: "Material properties"
---

> [!TLDR]
> Young's modulus and Poisson's ratio describe how an elastic material deforms under load. The stress–strain curve shows where the elastic range ends and permanent (plastic) deformation starts.

## Stress and strain

Pull a bar of length $\mechanical{l}_x$ and cross-section area $\mechanical{A}$ with the force $\mechanical{F}$ along $x$. The bar becomes longer by $\Delta\mechanical{l}_x$. Two ratios make the result independent of the size of the bar:

$$
\mechanical{\sigma}=\frac{\mechanical{F}}{\mechanical{A}},\qquad\mechanical{\epsilon}_x=\frac{\Delta\mechanical{l}_x}{\mechanical{l}_x}.
$$

The normal stress $\mechanical{\sigma}$ is the force per area. The normal strain $\mechanical{\epsilon}$ is the relative change in length, so it has no unit.

## [Young's modulus](https://en.wikipedia.org/wiki/Young%27s_modulus) (E)

- Describes the behavior of a material in the elastic range:
  $$
  \mechanical{\sigma}=\mechanical{E}\,\mechanical{\epsilon}
  $$
- This is Hooke's law for a material. $\mechanical{E}$ is the slope of the straight start of the stress–strain curve (Fig. 1).
- Can depend on the direction in some materials (for example, wood and composite materials).
- Elastomers are very flexible and have a very small $\mechanical{E}$ (approximately $\quantity{1}{MPa}$ to $\quantity{100}{MPa}$). Ceramics have a very large $\mechanical{E}$ (approximately $\quantity{100}{GPa}$ to $\quantity{400}{GPa}$).

## [Poisson's ratio](https://en.wikipedia.org/wiki/Poisson%27s_ratio) (ν)

- Describes the ratio of transverse strain to axial strain in the elastic range. The strain along one axis is:
  $$
  \mechanical{\epsilon}_x=\frac{\Delta\mechanical{l}_x}{\mechanical{l}_x}
  $$
- A material expands sideways when you compress it. It becomes narrower when you pull it. For a load along $x$:
  $$
  \mechanical{\nu}=-\frac{\mechanical{\epsilon}_{\mathrm{trans}}}{\mechanical{\epsilon}_{\mathrm{axial}}}=-\frac{\mechanical{\epsilon}_y}{\mechanical{\epsilon}_x}
  $$
- For isotropic materials, the value is in the range $\mechanical{\nu}\in[-1,0.5]$. Most materials have $\mechanical{\nu}\geq0$. The value $\mechanical{\nu}=0.5$ means that the volume does not change; rubber is close to this value.
- Generalized Hooke's law (isotropic material):
  $$
  \mechanical{\epsilon}_x=\frac{1}{\mechanical{E}}\left[\mechanical{\sigma}_x-\mechanical{\nu}\left(\mechanical{\sigma}_y+\mechanical{\sigma}_z\right)\right]
  $$
- For a load along $x$ only ($\mechanical{\sigma}_y=\mechanical{\sigma}_z=0$), this gives back $\mechanical{\sigma}_x=\mechanical{E}\,\mechanical{\epsilon}_x$. The same law with $y$ and $z$ gives $\mechanical{\epsilon}_y=\mechanical{\epsilon}_z=-\mechanical{\nu}\,\mechanical{\sigma}_x/\mechanical{E}=-\mechanical{\nu}\,\mechanical{\epsilon}_x$.

## Stress–strain curve

A tensile test increases the strain slowly and records the stress. Fig. 1 shows the typical shapes for a ductile metal and for rubber.

- **Elastic region.** For a metal, the start of the curve is a steep straight line with slope $\mechanical{E}$. If you remove the load, the bar goes back to its initial length.
- **Yield point.** At the yield strength $\mechanical{\sigma}_{\mathrm{yield}}$, the metal starts to deform permanently (plastic deformation).
- **Plastic region.** The stress increases more slowly (strain hardening) up to the ultimate tensile strength $\mechanical{\sigma}_{\mathrm{UTS}}$. Then the bar becomes locally narrower (necking), and it breaks.
- **Unloading.** If you remove the load in the plastic region, the stress decreases along a line parallel to the elastic line. A permanent strain remains.
- **Rubber.** The curve is not straight, but the deformation is elastic up to very large strains. Rubber has no clear yield point, and its modulus is much smaller than that of steel.

```graph
bounds: [-0.09, 1.0, 1.05, -0.1]
height: 440
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [1.0, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#222222', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, 0], [0, 0.95]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#222222', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [[0, 0.03, 0.08, 0.11, 0.14, 0.17, 0.2, 0.23, 0.26, 0.29, 0.32, 0.35, 0.38, 0.41, 0.44, 0.47, 0.5], [0, 0.55, 0.55, 0.602, 0.649, 0.689, 0.723, 0.751, 0.772, 0.788, 0.797, 0.8, 0.794, 0.776, 0.746, 0.704, 0.65]], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: functiongraph, def: [f:0.6*x-0.9*x**2+0.75*x**3, 0, 0.95], att: {strokeColor: '#e67e22', strokeWidth: 3}},
  {type: line, def: [[0.26, 0.772], [0.2179, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#2455e6', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: point, def: [0.03, 0.55], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0.35, 0.8], att: {size: 4, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0.5, 0.65], att: {size: 4, fixed: true, withLabel: false, face: 'x', fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: text, def: [0.045, 0.52, 'yield point'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'top', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.35, 0.84, 'ultimate tensile strength'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'bottom', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.52, 0.65, 'fracture'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.025, 0.25, 'slope E'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.2179, -0.04, 'permanent strain'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.62, 0.45, 'steel-like metal'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [0.95, 0.43, 'rubber-like'], att: {fixed: true, fontSize: 16, anchorX: 'right', anchorY: 'bottom', useMathJax: false, strokeColor: '#e67e22'}},
  {type: text, def: [1.0, -0.05, 'strain ε'], att: {fixed: true, fontSize: 17, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.02, 0.95, 'stress σ'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** Schematic stress–strain curves (not to scale). Blue: a ductile, steel-like metal with a steep linear elastic region of slope $\mechanical{E}$, the yield point, strain hardening up to $\mechanical{\sigma}_{\mathrm{UTS}}$, necking, and fracture. The dashed line shows unloading from the plastic region, which leaves a permanent strain. Orange: a rubber-like material, which is nonlinear but elastic and much softer. Real rubber reaches strains of several hundred percent at much lower stresses than steel.

## References

- [The Efficient Engineer](https://www.youtube.com/@TheEfficientEngineer)

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\sigma}$, $\mechanical{\sigma}_x$, $\mechanical{\sigma}_y$, $\mechanical{\sigma}_z$ | $\unit{Pa}$ | Normal stress | Normal stress, in total or along the $x$, $y$, or $z$ axis. |
| $\mechanical{\sigma}_{\mathrm{yield}}$ | $\unit{Pa}$ | Yield strength | Stress at which permanent deformation starts. |
| $\mechanical{\sigma}_{\mathrm{UTS}}$ | $\unit{Pa}$ | Ultimate tensile strength | Maximum stress on the stress–strain curve. |
| $\mechanical{\epsilon}$, $\mechanical{\epsilon}_x$, $\mechanical{\epsilon}_y$, $\mechanical{\epsilon}_z$ | $1$ | Normal strain | Relative change in length, in total or along the $x$, $y$, or $z$ axis. |
| $\mechanical{\epsilon}_{\mathrm{trans}}$, $\mechanical{\epsilon}_{\mathrm{axial}}$ | $1$ | Transverse and axial strain | Strain at a right angle to the load and strain along the load. |
| $\mechanical{E}$ | $\unit{Pa}$ | Young's modulus | Ratio of normal stress to normal strain in the elastic range. |
| $\mechanical{\nu}$ | $1$ | Poisson's ratio | Negative ratio of transverse strain to axial strain. |
| $\mechanical{l}_x$, $\Delta\mechanical{l}_x$ | $\unit{m}$ | Length and change in length | Initial length along the $x$ axis and its change under load. |
| $\mechanical{F}$ | $\unit{N}$ | Force | Tensile force on the bar. |
| $\mechanical{A}$ | $\unit{m^2}$ | Cross-section area | Area at a right angle to the load. |

---
title: "Spherical harmonics and magnetic dipole boundary problems"
---

> [!TLDR]
> Bound volume and surface sources of a magnetization or polarization give potentials that the spherical-harmonic expansion of $1/\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert$ evaluates term by term. The same $Y_{10}$ matching gives the field of a magnetic dipole at the center of a permeable sphere.

## Worked lecture material

This homework review solves four short problems. Each one uses the same tool: write the potential as a sum of volume and surface source terms, or as a sum of $\mechanical{r}^{\ell}Y_{\ell m}$ and $\mechanical{r}^{-\ell-1}Y_{\ell m}$ terms, and keep only the terms that the source allows. For dipole sources, only $\ell=1$ survives. The general method is in [[Magnetic materials, bound currents, and interface problems]].

##### Magnetic potential of a uniformly magnetized block

**Problem 1.** For the magnetized block, $\nabla\cdot\magnetic{\mathbf M}=0$ in the volume. Only the surface term contributes to the magnetic scalar potential.

![[Kyle Kabasares - Electrodynamics - Uniformly magnetized block homework sketch.png|**Fig. 114** Magnetized block with a uniform interior magnetization.]]

$$
\magnetic{\phi}_{\mathrm m}(\mechanical{\mathbf x})
=\frac{1}{4\pi}\int_S
\frac{\magnetic{\mathbf M}(\mechanical{\mathbf x}')\cdot\hat{\mathbf n}'}
{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,dA'.
$$

The two faces perpendicular to $\magnetic{\mathbf M}$ carry magnetic surface charges $+\magnetic{M}$ and $-\magnetic{M}$. The side faces carry none, because $\magnetic{\mathbf M}\cdot\hat{\mathbf n}'=0$ there. The block therefore acts like a pair of oppositely charged plates, like a parallel-plate capacitor.

##### Problem 5-1

For the rectangular current loop, start with the Biot–Savart or vector-potential integral. The line-current delta functions reduce the volume integral to an integral along the wire. A segment of length $\mechanical{L}$ can be parametrized from $-\mechanical{L}/2$ to $+\mechanical{L}/2$.

![[Kyle Kabasares - Electrodynamics - Rectangular current loop homework sketch.png|**Fig. 115** Directions of the current on the four sides of a rectangular loop.]]

##### Problem 6-2(a): radially magnetized sphere

Take radial magnetization $\magnetic{\mathbf M}=\magnetic{M}_0\hat{\mathbf r}$ in a sphere of radius $\mechanical{R}$. The bound volume current $\nabla\times\magnetic{\mathbf M}$ and the bound surface current $\magnetic{\mathbf M}\times\hat{\mathbf n}$ both vanish. With no current of any kind, the vector potential is $\magnetic{\mathbf A}=0$, so

$$
\magnetic{\mathbf B}=0\quad\text{everywhere}.
$$

The field $\magnetic{\mathbf H}$ is not zero everywhere. From $\magnetic{\mathbf H}=\magnetic{\mathbf B}/\magnetic{\mu}_0-\magnetic{\mathbf M}$,

$$
\magnetic{\mathbf H}=-\magnetic{M}_0\hat{\mathbf r}\quad(\mechanical{r}<\mechanical{R}),
\qquad
\magnetic{\mathbf H}=0\quad(\mechanical{r}>\mechanical{R}).
$$

The scalar-potential picture gives the same result. The magnetic volume charge is $-\nabla\cdot\magnetic{\mathbf M}=-2\magnetic{M}_0/\mechanical{r}$, and the surface charge is $\magnetic{\mathbf M}\cdot\hat{\mathbf n}=\magnetic{M}_0$. A Gauss sphere of radius $\mechanical{r}<\mechanical{R}$ encloses the charge $-4\pi\magnetic{M}_0\mechanical{r}^2$, so $\magnetic{H}_r=-\magnetic{M}_0$. The total charge, volume plus surface, is $-4\pi\magnetic{M}_0\mechanical{R}^2+4\pi\magnetic{M}_0\mechanical{R}^2=0$, so there is no field outside.

##### Problem 6-2(b): sphere with a polarization profile

The second part uses a radial polarization that vanishes outside a sphere.

![[Kyle Kabasares - Electrodynamics - Polarization discontinuity at a sphere.png|**Fig. 116** Polarization inside the sphere and zero polarization outside.]]

Read the profile as $\electric{\mathbf P}=\electric{P}_0\mechanical{r}^2\cos\theta\,\hat{\mathbf r}\,\Theta(\mechanical{R}-\mechanical{r})$, with the polarization inside the sphere. The volume and surface terms in SI are

$$
\electric{\phi}(\mechanical{\mathbf x})
=-\frac{1}{4\pi\electric{\varepsilon}_0}\int_V
\frac{\nabla'\cdot\electric{\mathbf P}(\mechanical{\mathbf x}')}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,d^3\mechanical{x}'
+\frac{1}{4\pi\electric{\varepsilon}_0}\int_S
\frac{\electric{\mathbf P}(\mechanical{\mathbf x}')\cdot\hat{\mathbf n}'}
{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,dA'.
$$

For a radial vector, the divergence includes the spherical area factor $\mechanical{r}^2$. Do not differentiate only the profile. With $\electric{P}_r=\electric{P}_0\mechanical{r}^2\cos\theta$ inside,

$$
\nabla\cdot\electric{\mathbf P}
=\frac{1}{\mechanical{r}^2}\frac{\partial}{\partial\mechanical{r}}\bigl(\mechanical{r}^2\electric{P}_r\bigr)
=4\electric{P}_0\mechanical{r}\cos\theta,
\qquad
\electric{\mathbf P}\cdot\hat{\mathbf n}\big|_{\mechanical{R}}=\electric{P}_0\mechanical{R}^2\cos\theta.
$$

Both sources have the angular dependence $\cos\theta\propto Y_{10}$. Expand the Coulomb kernel,

$$
\frac{1}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}
=\sum_{\ell,m}\frac{4\pi}{2\ell+1}\frac{\mechanical{r}_<^{\ell}}{\mechanical{r}_>^{\ell+1}}Y_{\ell m}^*(\theta',\varphi')Y_{\ell m}(\theta,\varphi).
$$

Orthogonality keeps only $(4\pi/3)Y_{10}(\theta,\varphi)Y_{10}^*(\theta',\varphi')\mechanical{r}_{<}/\mechanical{r}_{>}^2$. With $\cos\theta'=\sqrt{4\pi/3}\,Y_{10}(\theta',\varphi')$, each angular integral gives $(4\pi/3)\cos\theta$. The volume integral then has the radial factor $(\mechanical{r}')^3\mechanical{r}_{<}/\mechanical{r}_{>}^2$.

![[Kyle Kabasares - Electrodynamics - Observation radius outside a polarized sphere.png|**Fig. 117** For an exterior observation point, every source radius is smaller than the observation radius.]]

For volume sources, $0<\mechanical{r}'<\mechanical{R}$. Outside, $\mechanical{r}_{>}=\mechanical{r}$ and $\mechanical{r}_{<}=\mechanical{r}'$ throughout. Inside, split the radial integral at $\mechanical{r}'=\mechanical{r}$. For $\mechanical{r}'<\mechanical{r}$ the source radius is smaller. For $\mechanical{r}'>\mechanical{r}$ it is larger. In the surface integral $\mechanical{r}'=\mechanical{R}$ is fixed, so $\mechanical{r}_{<}=\min(\mechanical{r},\mechanical{R})$ and $\mechanical{r}_{>}=\max(\mechanical{r},\mechanical{R})$.

The radial integrals are

$$
\int_0^{\mechanical{R}}(\mechanical{r}')^3\frac{\mechanical{r}_<}{\mechanical{r}_>^2}\,d\mechanical{r}'
=\begin{cases}
\dfrac{\mechanical{r}^3}{5}+\dfrac{\mechanical{r}}{2}(\mechanical{R}^2-\mechanical{r}^2)=\dfrac{\mechanical{R}^2\mechanical{r}}{2}-\dfrac{3\mechanical{r}^3}{10},&\mechanical{r}<\mechanical{R},\\[2mm]
\dfrac{\mechanical{R}^5}{5\mechanical{r}^2},&\mechanical{r}>\mechanical{R}.
\end{cases}
$$

Thus the volume term is $-\dfrac{4\electric{P}_0\cos\theta}{3\electric{\varepsilon}_0}$ times this integral, and the surface term is $\dfrac{\electric{P}_0\mechanical{R}^4\cos\theta}{3\electric{\varepsilon}_0}\dfrac{\mechanical{r}_<}{\mechanical{r}_>^2}$. Add them:

$$
\electric{\phi}_{\mathrm{in}}=\frac{\electric{P}_0\cos\theta}{\electric{\varepsilon}_0}\left(\frac{2\mechanical{r}^3}{5}-\frac{\mechanical{R}^2\mechanical{r}}{3}\right),
\qquad
\electric{\phi}_{\mathrm{out}}=\frac{\electric{P}_0\mechanical{R}^5\cos\theta}{15\electric{\varepsilon}_0\mechanical{r}^2}.
$$

Three checks confirm the result:

- Both expressions give $\electric{P}_0\mechanical{R}^3\cos\theta/(15\electric{\varepsilon}_0)$ at $\mechanical{r}=\mechanical{R}$, so the potential is continuous.
- The exterior potential is that of a point dipole, $\electric{p}\cos\theta/(4\pi\electric{\varepsilon}_0\mechanical{r}^2)$, with $\electric{p}=4\pi\electric{P}_0\mechanical{R}^5/15$.
- The total dipole moment is $\int\electric{P}_z\,d^3\mechanical{x}=\electric{P}_0\int_0^{\mechanical{R}}\mechanical{r}^4\,d\mechanical{r}\int\cos^2\theta\,d\Omega=\electric{P}_0(\mechanical{R}^5/5)(4\pi/3)$, which is the same value.

**Problem 6-3**

A point magnetic dipole sits at the center of a sphere of radius $\mechanical{R}$. Instead of the free-space dipole expression for $\magnetic{\mathbf A}$, represent the central dipole by a delta-function magnetization.

![[Kyle Kabasares - Electrodynamics - Point magnetic dipole inside a sphere.png|**Fig. 118** Point magnetic dipole at the center of a sphere.]]

Take $\magnetic{\mathbf M}_{\mathrm{dip}}=\magnetic{\mathbf m}_0\delta^{(3)}(\mechanical{\mathbf x})$ as a prescribed, permanent magnetization. It contributes to the volume term of $\magnetic{\phi}_{\mathrm m}$ through its divergence and has no contribution at the outer surface.

##### Spherical-harmonic solution for a central magnetic dipole

Assume that the sphere is a linear medium with permeability $\magnetic{\mu}$ and that the outside is vacuum. This is the case that the boundary condition below describes.

Away from the origin and the interface, $\nabla^2\magnetic{\phi}_{\mathrm m}=0$. Treat the source at the origin as a condition on the singular part of the solution. The general radial factors are $\mechanical{r}^{\ell}$ and $\mechanical{r}^{-\ell-1}$. A dipole has $\ell=1$. Choose the polar axis along the dipole, so that only $Y_{10}$ contributes.

$$
\begin{aligned}
\magnetic{\phi}_{\mathrm m,\mathrm{out}}&=(A\mechanical{r}+B/\mechanical{r}^2)Y_{10},\\
\magnetic{\phi}_{\mathrm m,\mathrm{in}}&=(C\mechanical{r}+D/\mechanical{r}^2)Y_{10}.
\end{aligned}
$$

Decay at infinity gives $A=0$. At $\mechanical{r}=\mechanical{R}$, continuity of $\magnetic{H}_{\parallel}$ matches the angular derivatives, while continuity of $\magnetic{B}_{\perp}$ matches the permeability-weighted radial derivatives.

$$
\begin{aligned}
A\mechanical{R}+\frac{B}{\mechanical{R}^2}&=C\mechanical{R}+\frac{D}{\mechanical{R}^2},\\
\left.\magnetic{\mu}\frac{\partial\magnetic{\phi}_{\mathrm m,\mathrm{in}}}{\partial\mechanical{r}}\right|_{\mechanical{R}}
&=\left.\magnetic{\mu}_0\frac{\partial\magnetic{\phi}_{\mathrm m,\mathrm{out}}}{\partial\mechanical{r}}\right|_{\mechanical{R}}.
\end{aligned}
$$

![[Kyle Kabasares - Electrodynamics - Centered dipole source boundary condition.png|**Fig. 119** The dipole at the center sets the singular part of the interior potential.]]

Near the origin, the interior solution must reproduce the dipole's $\cos\theta/\mechanical{r}^2$ behavior. In vacuum, in the convention of the scalar-potential integral in [[Magnetic materials, bound currents, and interface problems#Magnetic scalar potential at an interface|the section on Magnetic scalar potential at an interface]], a delta-function magnetization gives

$$
\magnetic{\phi}_{\mathrm{dip}}
=\frac{\magnetic{\mathbf m}_0\cdot\mechanical{\mathbf x}}{4\pi\lvert\mechanical{\mathbf x}\rvert^3}
=\frac{\magnetic{m}_0\cos\theta}{4\pi\mechanical{r}^2}.
$$

Inside the medium, the induced magnetization adds to the permanent one: $\magnetic{\mathbf B}=\magnetic{\mu}\magnetic{\mathbf H}+\magnetic{\mu}_0\magnetic{\mathbf M}_{\mathrm{dip}}$. Then $\nabla\cdot\magnetic{\mathbf B}=0$ gives $\nabla^2\magnetic{\phi}_{\mathrm m}=(\magnetic{\mu}_0/\magnetic{\mu})\nabla\cdot\magnetic{\mathbf M}_{\mathrm{dip}}$. The medium reduces the singular part by $\magnetic{\mu}_0/\magnetic{\mu}$. With $\cos\theta=\sqrt{4\pi/3}\,Y_{10}$,

$$
D=\frac{\magnetic{\mu}_0}{\magnetic{\mu}}\frac{\magnetic{m}_0}{4\pi}\sqrt{\frac{4\pi}{3}}.
$$

Now solve the two matching conditions with $A=0$. The first gives $B=C\mechanical{R}^3+D$. Insert this into the second, $\magnetic{\mu}(C-2D/\mechanical{R}^3)=-2\magnetic{\mu}_0B/\mechanical{R}^3$:

$$
C=\frac{2(\magnetic{\mu}-\magnetic{\mu}_0)}{\magnetic{\mu}+2\magnetic{\mu}_0}\frac{D}{\mechanical{R}^3},
\qquad
B=\frac{3\magnetic{\mu}}{\magnetic{\mu}+2\magnetic{\mu}_0}D=\frac{3\magnetic{\mu}_0}{\magnetic{\mu}+2\magnetic{\mu}_0}\frac{\magnetic{m}_0}{4\pi}\sqrt{\frac{4\pi}{3}}.
$$

Interpret the three terms:

- The interior term $D/\mechanical{r}^2$ is the dipole itself, screened by the medium. Its $\magnetic{\mathbf B}=\magnetic{\mu}\magnetic{\mathbf H}$ is the vacuum dipole field, because $\magnetic{\mu}D$ does not depend on $\magnetic{\mu}$.
- The interior term $C\mechanical{r}Y_{10}\propto\mechanical{z}$ is a uniform field from the bound surface charge on the sphere. For $\magnetic{\mu}>\magnetic{\mu}_0$ it points opposite to $\magnetic{\mathbf m}_0$: the return flux of the dipole runs through the permeable sphere.
- Outside, the field is a pure dipole with the effective moment $\magnetic{m}_{\mathrm{eff}}=3\magnetic{\mu}_0\magnetic{m}_0/(\magnetic{\mu}+2\magnetic{\mu}_0)$. A permeable sphere shields the dipole.

Check the limit $\magnetic{\mu}=\magnetic{\mu}_0$: then $C=0$ and $B=D=(\magnetic{m}_0/4\pi)\sqrt{4\pi/3}$, the free dipole. For $\magnetic{\mu}\gg\magnetic{\mu}_0$, $\magnetic{m}_{\mathrm{eff}}\to0$. The result is the magnetic copy of an electric dipole $\electric{p}$ at the center of a dielectric sphere, whose exterior moment is $3\electric{p}/(\electric{\varepsilon}_r+2)$.

On the axis ($\theta=0$), $\magnetic{B}_r=-\magnetic{\mu}\,\partial_r\magnetic{\phi}_{\mathrm m,\mathrm{in}}$ inside and $-\magnetic{\mu}_0\,\partial_r\magnetic{\phi}_{\mathrm m,\mathrm{out}}$ outside. In units of $\magnetic{\mu}_0\magnetic{m}_0/(4\pi\mechanical{R}^3)$, with $\rho=\mechanical{r}/\mechanical{R}$ and $\magnetic{\mu}_r=\magnetic{\mu}/\magnetic{\mu}_0$,

$$
\magnetic{B}_{r,\mathrm{in}}=\frac{2}{\rho^3}-\frac{2(\magnetic{\mu}_r-1)}{\magnetic{\mu}_r+2},
\qquad
\magnetic{B}_{r,\mathrm{out}}=\frac{3}{\magnetic{\mu}_r+2}\,\frac{2}{\rho^3}.
$$

Both expressions give $6/(\magnetic{\mu}_r+2)$ at $\rho=1$, so $\magnetic{B}_\perp$ is continuous.

```graph
bounds: [-0.3, 4.6, 3.15, -0.8]
height: 380
width: 660
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, -0.7], [1, -0.7], [1, 4.4], [0, 4.4]], att: {fixed: true, fillColor: '#fde68a', fillOpacity: 0.25, borders: {strokeWidth: 0}, vertices: {visible: false}}},
  {type: line, def: [[1, -0.7], [1, 4.4]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#6b7280', strokeWidth: 1}},
  {type: functiongraph, def: ['f:2/x**3', 0.5, 3], att: {fixed: true, strokeColor: '#374151', strokeWidth: 3}},
  {type: functiongraph, def: ['f:2/x**3-1.5', 0.5, 1], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: ['f:0.5/x**3', 1, 3], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: ['f:2/x**3-1.9608', 0.5, 1], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: functiongraph, def: ['f:0.058824/x**3', 1, 3], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: text, def: [0.5, -0.4, 'inside the sphere'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', strokeColor: '#92400e'}},
  {type: text, def: [1.9, 1.4, 'μ/μ₀ = 1 (free dipole)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#374151'}},
  {type: text, def: [1.9, 0.95, 'μ/μ₀ = 10'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [1.9, 0.55, 'μ/μ₀ = 100'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [3.1, -0.32, 'r / R'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.25, 4.4, 'B_r on the axis'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 119a** Radial flux density $\magnetic{B}_r$ on the dipole axis, in units of $\magnetic{\mu}_0\magnetic{m}_0/(4\pi\mechanical{R}^3)$, for a permanent point dipole at the center of a sphere with $\magnetic{\mu}/\magnetic{\mu}_0=1$, $10$, and $100$. Inside (shaded), the vacuum dipole field is shifted down by the uniform term from $C$. Outside, the dipole field is reduced by $3/(\magnetic{\mu}_r+2)$. The curves are continuous at $\mechanical{r}=\mechanical{R}$.

## Source

Kyle Kabasares, *Electrodynamics (Physics 213A, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\magnetic{\phi}_{\mathrm m}$, $\magnetic{\phi}_{\mathrm{dip}}$ | $\unit{A}$ | Magnetic scalar potential | Scalar whose negative gradient is $\magnetic{\mathbf H}$ where there is no free current; $\magnetic{\phi}_{\mathrm{dip}}$ is the potential of the point dipole alone. |
| $\magnetic{\mathbf M}$, $\magnetic{M}$, $\magnetic{M}_0$ | $\unit{A\,m^{-1}}$ | Magnetization | Magnetic dipole moment per unit volume, and its uniform magnitude. |
| $\magnetic{\mathbf M}_{\mathrm{dip}}$ | $\unit{A\,m^{-2}}$ | Point-dipole magnetization | Delta-function magnetization $\magnetic{\mathbf m}_0\delta^{(3)}(\mechanical{\mathbf x})$ that represents the central dipole. |
| $\magnetic{\mathbf m}_0$, $\magnetic{m}_0$ | $\unit{A\,m^2}$ | Magnetic dipole moment | Moment of the permanent dipole at the center of the sphere. |
| $\magnetic{m}_{\mathrm{eff}}$ | $\unit{A\,m^2}$ | Effective dipole moment | Dipole moment that an observer outside the permeable sphere sees. |
| $\magnetic{\mathbf B}$, $\magnetic{B}_r$ | $\unit{T}$ | Magnetic flux density | Magnetic field, and its radial component. |
| $\magnetic{\mathbf H}$, $\magnetic{H}_r$ | $\unit{A\,m^{-1}}$ | Magnetic field strength | Auxiliary field $\magnetic{\mathbf B}/\magnetic{\mu}_0-\magnetic{\mathbf M}$, and its radial component. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Field whose curl is $\magnetic{\mathbf B}$. |
| $\magnetic{\mu}$, $\magnetic{\mu}_0$ | $\unit{H\,m^{-1}}$ | Permeability | Permeability of the sphere material and of vacuum. |
| $\magnetic{\mu}_r$ | 1 | Relative permeability | Ratio $\magnetic{\mu}/\magnetic{\mu}_0$. |
| $A$, $C$ | $\unit{A\,m^{-1}}$ | Regular-term coefficients | Coefficients of $\mechanical{r}Y_{10}$ in the exterior and interior scalar potentials. |
| $B$, $D$ | $\unit{A\,m^2}$ | Dipole-term coefficients | Coefficients of $Y_{10}/\mechanical{r}^2$ in the exterior and interior scalar potentials. |
| $\electric{\mathbf P}$, $\electric{P}_r$ | $\unit{C\,m^{-2}}$ | Polarization | Electric dipole moment per unit volume, and its radial component. |
| $\electric{P}_0$ | $\unit{C\,m^{-4}}$ | Polarization coefficient | Coefficient in $\electric{\mathbf P}=\electric{P}_0\mechanical{r}^2\cos\theta\,\hat{\mathbf r}$. |
| $\electric{p}$ | $\unit{C\,m}$ | Electric dipole moment | Total dipole moment of the polarized sphere. |
| $\electric{\phi}$, $\electric{\phi}_{\mathrm{in}}$, $\electric{\phi}_{\mathrm{out}}$ | $\unit{V}$ | Electric potential | Potential of the polarized sphere inside and outside. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | Constant in the Coulomb integral. |
| $\electric{\varepsilon}_r$ | 1 | Relative permittivity | Permittivity of a dielectric sphere relative to vacuum, used in the analogy. |
| $\mechanical{R}$ | $\unit{m}$ | Sphere radius | Radius of the magnetized, polarized, or permeable sphere. |
| $\mechanical{L}$ | $\unit{m}$ | Segment length | Length of one side of the rectangular current loop. |
| $\mechanical{\mathbf x}$, $\mechanical{r}$ | $\unit{m}$ | Position | Field or source position and its radius; $\mechanical{r}_<$ and $\mechanical{r}_>$ are the smaller and larger of two radii. |
| $\rho$ | 1 | Normalized radius | Ratio $\mechanical{r}/\mechanical{R}$ in the axis plot. |

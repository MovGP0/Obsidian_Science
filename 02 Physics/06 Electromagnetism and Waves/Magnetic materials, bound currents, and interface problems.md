---
title: "Magnetic materials, bound currents, and interface problems"
---

> [!TLDR]
> Magnetization acts like bound currents, or like magnetic surface and volume "charges" $-\nabla\cdot\magnetic{\mathbf M}$ and $\hat{\mathbf n}\cdot\magnetic{\mathbf M}$ for a scalar potential. With the interface conditions on $\magnetic{B}_\perp$ and $\magnetic{\mathbf H}_\parallel$, this gives the fields of magnetized spheres and cylinders and of a permeable sphere in a uniform field.

## Worked lecture material

##### Magnetostatics in materials

In vacuum, $\nabla\cdot\magnetic{\mathbf B}=0$ and $\nabla\times\magnetic{\mathbf B}=\magnetic{\mu}_0\circuit{\mathbf J}$. Write $\magnetic{\mathbf B}=\nabla\times\magnetic{\mathbf A}$, with gauge freedom $\magnetic{\mathbf A}'=\magnetic{\mathbf A}+\nabla\chi$. In the gauge $\nabla\cdot\magnetic{\mathbf A}=0$, solve $\nabla^2\magnetic{\mathbf A}=-\magnetic{\mu}_0\circuit{\mathbf J}$ with the free-space integral from [[Steady currents, vector potentials, and magnetic multipoles#Integral solution for steady currents|the section on Integral solution for steady currents]].

A material can respond to a magnetic field through magnetization $\magnetic{\mathbf M}$, the magnetic dipole moment per unit volume. Define the auxiliary field

$$
\magnetic{\mathbf H}=\frac{\magnetic{\mathbf B}}{\magnetic{\mu}_0}-\magnetic{\mathbf M}.
$$

As polarization in electrostatics is associated with bound charges, magnetization is associated with bound currents. The total current density is the sum of the supplied free current $\circuit{\mathbf J}$ and the bound current $\circuit{\mathbf J}_{\mathrm b}$. The two curl equations distinguish these sources.

$$
\nabla\times\magnetic{\mathbf B}=\magnetic{\mu}_0\circuit{\mathbf J}_{\mathrm{tot}},
\qquad
\nabla\times\magnetic{\mathbf H}=\circuit{\mathbf J},
\qquad
\nabla\cdot\magnetic{\mathbf B}=0.
$$

A material relation between $\magnetic{\mathbf B}$ and $\magnetic{\mathbf H}$ is needed. One can write a constant term $\magnetic{\mathbf H}_0$, a term linear in the components of $\magnetic{\mathbf B}$, quadratic terms, and higher orders. Whereas $\electric{\mathbf D}\propto\electric{\mathbf E}$ is a common electrostatic approximation, higher terms in the magnetic response can be important. The notes write a general constitutive relation $\magnetic{\mathbf H}=\magnetic{\mathbf H}(\magnetic{\mathbf B})$.

##### Hysteresis and two simple material models

The magnetic response can depend on how the field was reached. The notes sketch a hysteresis loop and indicate rate dependence schematically as $\magnetic{\mathbf H}=f(\magnetic{\mathbf B},\partial\magnetic{\mathbf B}/\partial t)$.

![[Kyle Kabasares - Electrodynamics - Magnetic hysteresis loop.png|**Fig. 86** The field traces different branches when swept in opposite directions.]]

The lecture considers two simpler cases.

- A hard magnet has its own magnetization, $\magnetic{\mathbf M}\ne0$ even at zero applied field. The notes represent the zero-field term by $\magnetic{\mathbf H}_0$.
- A linear isotropic medium obeys $\magnetic{\mathbf H}=\magnetic{\mathbf B}/\magnetic{\mu}$, analogous to the linear electrostatic constitutive relation.

##### Bound currents in a hard magnet

Aligned microscopic magnetic moments contribute to a macroscopic magnetization. Their equivalent bound currents produce the magnetic field.

![[Kyle Kabasares - Electrodynamics - Aligned magnetic dipoles in a hard magnet.png|**Fig. 87** Microscopic moments drawn with a common direction in a hard magnet.]]

$$
\circuit{\mathbf J}_{\mathrm b}=\nabla\times\magnetic{\mathbf M},
\qquad
\magnetic{\mathbf A}(\mechanical{\mathbf r})
=\frac{\magnetic{\mu}_0}{4\pi}\int
\frac{\circuit{\mathbf J}_{\mathrm b}(\mechanical{\mathbf r}')}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}'\rvert}\,d^3\mechanical{r}'
=\frac{\magnetic{\mu}_0}{4\pi}\int
\frac{\nabla'\times\magnetic{\mathbf M}(\mechanical{\mathbf r}')}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}'\rvert}\,d^3\mechanical{r}'.
$$

An alternative starts from the equations with zero free current. Then $\nabla\cdot\magnetic{\mathbf B}=0$ and $\nabla\times\magnetic{\mathbf H}=0$, while the magnetization still contributes to the field.

##### Magnetic scalar potential for a hard magnet

With zero free current, set $\magnetic{\mathbf H}=-\nabla\magnetic{\phi}_{\mathrm m}$ in a simply connected region. Then $\magnetic{\mathbf B}=\magnetic{\mu}_0(-\nabla\magnetic{\phi}_{\mathrm m}+\magnetic{\mathbf M})$. Taking the divergence gives

$$
\nabla^2\magnetic{\phi}_{\mathrm m}=\nabla\cdot\magnetic{\mathbf M}.
$$

This is a Poisson equation with effective source $-\nabla\cdot\magnetic{\mathbf M}$ in the Coulomb integral. For a localized magnet,

$$
\magnetic{\phi}_{\mathrm m}(\mechanical{\mathbf r})
=-\frac{1}{4\pi}\int
\frac{\nabla'\cdot\magnetic{\mathbf M}(\mechanical{\mathbf r}')}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}'\rvert}
\,d^3\mechanical{r}'.
$$

The vector-potential approach uses the bound-current integral from [[#Bound currents in a hard magnet]], followed by $\magnetic{\mathbf B}=\nabla\times\magnetic{\mathbf A}$ and $\magnetic{\mathbf H}=(\nabla\times\magnetic{\mathbf A})/\magnetic{\mu}_0-\magnetic{\mathbf M}$. In the scalar approach the factor $\magnetic{\mu}_0$ multiplies both $-\nabla\magnetic{\phi}_{\mathrm m}$ and $\magnetic{\mathbf M}$ in the expression for $\magnetic{\mathbf B}$.

The scalar method is the magnetic copy of electrostatics. The quantity $-\nabla\cdot\magnetic{\mathbf M}$ plays the role of a charge density $\electric{\rho}/\electric{\varepsilon}_0$, and $\magnetic{\mathbf H}$ plays the role of $\electric{\mathbf E}$. Thus every electrostatic technique in the next section also applies to $\magnetic{\phi}_{\mathrm m}$.

##### Electrostatics review

For a Dirichlet Green's function normalized by $\nabla'^2G=-4\pi\delta^3(\mechanical{\mathbf r}-\mechanical{\mathbf r}')$, the potential is given by a volume integral over the charge and a surface integral over the prescribed boundary potential (Jackson, Eq. 1.44).

$$
\electric{\phi}(\mechanical{\mathbf r})
=\frac{1}{4\pi\electric{\varepsilon}_0}\int_V
\electric{\rho}(\mechanical{\mathbf r}')G(\mechanical{\mathbf r},\mechanical{\mathbf r}')\,d^3\mechanical{r}'
-\frac{1}{4\pi}\int_{\partial V}\electric{\phi}(\mechanical{\mathbf r}')
\frac{\partial G(\mechanical{\mathbf r},\mechanical{\mathbf r}')}{\partial n'}\,dA'.
$$

The normal derivative points outward from the domain. With no boundary other than infinity, the solution for a localized charge is the ordinary Coulomb integral. For a plane or sphere, the method of images gives $G$.

![[Kyle Kabasares - Electrodynamics - Plane with prescribed boundary potential.png|**Fig. 88** Prescribed potential on a planar boundary.]]

For a charge-free half-space with a prescribed planar boundary potential, the volume integral vanishes. The planar kernel is the difference of the source and reflected-source terms.

$$
G(\mechanical{\mathbf r},\mechanical{\mathbf r}')
=\frac{1}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}'\rvert}
-\frac{1}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}''\rvert}.
$$

##### Approximate solutions

- Truncate a separated series, for example terms of the form $\sin(\alpha\mechanical{x})e^{\gamma\mechanical{z}}$ or $R_{\ell m}(\mechanical{r})Y_{\ell m}(\theta,\varphi)$.
- At large radius, keep the lowest orders in the inverse-radius multipole series.

An exact free-space solution can be expanded to extract its large-radius behavior. In the SI convention used on [[Electrostatic multipoles and matching at charge sources#Multipole expansion|the section on Multipole expansion]],

$$
\begin{aligned}
\electric{\phi}(\mechanical{\mathbf r})
&=\frac{1}{4\pi\electric{\varepsilon}_0}\int
\frac{\electric{\rho}(\mechanical{\mathbf r}')}{\lvert\mechanical{\mathbf r}-\mechanical{\mathbf r}'\rvert}\,d^3\mechanical{r}'
=\frac{1}{\electric{\varepsilon}_0}\sum_{\ell,m}
\frac{\electric{q}_{\ell m}}{2\ell+1}
\frac{Y_{\ell m}(\theta,\varphi)}{\mechanical{r}^{\ell+1}},\\
\electric{q}_{\ell m}
&=\int\electric{\rho}(\mechanical{\mathbf r}')(\mechanical{r}')^\ell
Y_{\ell m}^*(\theta',\varphi')\,d^3\mechanical{r}'.
\end{aligned}
$$

Even without a closed form for the potential, one can compute the multipole coefficients directly from boundary data. For example, match $\sum_{\ell,m}B_{\ell m}Y_{\ell m}/\mechanical{r}^{\ell+1}$ to $\electric{V}_0\sin\theta$ at $\mechanical{r}=\mechanical{R}$.

![[Kyle Kabasares - Electrodynamics - Sphere with sine boundary potential.png|**Fig. 89** Sphere with prescribed boundary potential $\electric{V}_0\sin\theta$.]]

##### Energy of two separated charge distributions

The notes return to two charge distributions $\electric{\rho}_1$ and $\electric{\rho}_2$ supported in volumes $V_1$ and $V_2$, with center-to-center distance $\mechanical{d}$.

![[Kyle Kabasares - Electrodynamics - Separated charge distributions.png|**Fig. 90** Two localized charge distributions at separation $\mechanical{d}$.]]

The total electrostatic energy is $\energy{W}=\frac12\int\electric{\rho}\electric{\phi}\,d^3\mechanical{r}$. Discard the two self energies to isolate the interaction.

$$
\energy{W}_{\mathrm{int}}
=\frac12\left(
\int_{V_1}\electric{\rho}_1(\mechanical{\mathbf r})\electric{\phi}_2(\mechanical{\mathbf r})\,d^3\mechanical{r}
+\int_{V_2}\electric{\rho}_2(\mechanical{\mathbf r})\electric{\phi}_1(\mechanical{\mathbf r})\,d^3\mechanical{r}
\right).
$$

The factor of $1/2$ applies to the sum of both cross terms. At large separation, one can expand $\electric{\phi}_2$ in monopole, dipole, and higher terms of orders $\mechanical{d}^{-1}$, $\mechanical{d}^{-2}$, $\mechanical{d}^{-3}$, and so on, then integrate against $\electric{\rho}_1$.

Equivalently, the two cross integrals are equal by symmetry of the Coulomb kernel, giving

$$
\energy{W}_{\mathrm{int}}
=\frac{1}{4\pi\electric{\varepsilon}_0}\int_{V_1}d^3\mechanical{r}_1
\int_{V_2}d^3\mechanical{r}_2\,
\frac{\electric{\rho}_1(\mechanical{\mathbf r}_1)\electric{\rho}_2(\mechanical{\mathbf r}_2)}
{\lvert\mechanical{\mathbf r}_1-\mechanical{\mathbf r}_2\rvert}.
$$

Place the origin at the first distribution and resolve the position in the second distribution into the center-to-center displacement and a local coordinate. This prepares the inverse-distance expansion for large $\mechanical{d}$.

![[Kyle Kabasares - Electrodynamics - Local coordinates for two charge distributions.png|**Fig. 91** The separation vector is decomposed using coordinates local to the two distributions.]]

Write $\mechanical{\mathbf x}_2=\mechanical{\mathbf d}+\mechanical{\mathbf y}_2$, where $\mechanical{\mathbf d}$ joins the centers and $\lvert\mechanical{\mathbf y}_2\rvert\ll\mechanical{d}$. With the first distribution also small compared with the separation,

$$
\frac{1}{\lvert\mechanical{\mathbf x}_1-\mechanical{\mathbf x}_2\rvert}
=\frac{1}{\lvert\mechanical{\mathbf d}+(\mechanical{\mathbf y}_2-\mechanical{\mathbf x}_1)\rvert}
=\frac{1}{\mechanical{d}}
-\frac{(\mechanical{\mathbf y}_2-\mechanical{\mathbf x}_1)\cdot\mechanical{\mathbf d}}{\mechanical{d}^3}
+\cdots.
$$

##### Magnetostatics review

The next lecture repeats the setup of [[#Magnetostatics in materials]] and [[#Bound currents in a hard magnet]]. It uses the same two special cases as [[#Hysteresis and two simple material models]]:

- A permanent magnet has a prescribed magnetization $\magnetic{\mathbf M}=\magnetic{\mathbf M}_0$ that does not depend on $\magnetic{\mathbf B}$. Its bound current $\circuit{\mathbf J}_{\mathrm b}=\nabla\times\magnetic{\mathbf M}$ goes into the vector-potential integral.
- A linear isotropic medium has $\magnetic{\mathbf H}=\magnetic{\mathbf B}/\magnetic{\mu}$, with the material permeability $\magnetic{\mu}$. Then $\magnetic{\mathbf M}$ is also linear in $\magnetic{\mathbf B}$.

With bound currents alone, $\nabla\times\magnetic{\mathbf H}=0$ and $\nabla\cdot\magnetic{\mathbf B}=0$. The examples below use the scalar potential, because it turns each problem into an electrostatics problem.

##### Magnetic scalar potential at an interface

With only bound currents, set $\magnetic{\mathbf H}=-\nabla\magnetic{\phi}_{\mathrm m}$. Then $\magnetic{\mathbf B}=\magnetic{\mu}_0(-\nabla\magnetic{\phi}_{\mathrm m}+\magnetic{\mathbf M})$ and $\nabla^2\magnetic{\phi}_{\mathrm m}=\nabla\cdot\magnetic{\mathbf M}$. For a magnetization that drops to zero across the surface, the divergence has a singular contribution there.

![[Kyle Kabasares - Electrodynamics - Magnetization ending at a boundary.png|**Fig. 92** A magnetization that ends at the surface has a boundary contribution to its divergence.]]

Separate the scalar-potential integral into volume and surface sources, with $\hat{\mathbf n}'$ the outward normal of the material.

$$
\magnetic{\phi}_{\mathrm m}(\mechanical{\mathbf x})
=-\frac{1}{4\pi}\int_V
\frac{\nabla'\cdot\magnetic{\mathbf M}(\mechanical{\mathbf x}')}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,d^3\mechanical{x}'
+\frac{1}{4\pi}\int_S
\frac{\hat{\mathbf n}'\cdot\magnetic{\mathbf M}(\mechanical{\mathbf x}')}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,dA'.
$$

The surface term comes from the jump of $\magnetic{\mathbf M}$ to zero at the boundary. It acts like a magnetic surface charge $\hat{\mathbf n}'\cdot\magnetic{\mathbf M}$: positive where the magnetization points out of the material (a "north" face) and negative where it points in. The vector potential admits a similar separation into volume and surface currents.

##### Infinitely long magnetized cylinder

Let a cylinder extending along $\mechanical{z}$ have uniform axial magnetization $\magnetic{\mathbf M}_0$.

![[Kyle Kabasares - Electrodynamics - Infinitely long axially magnetized cylinder.png|**Fig. 93** The magnetization runs parallel to the axis of the infinitely long cylinder.]]

The interior divergence is zero, and $\hat{\mathbf n}\cdot\magnetic{\mathbf M}_0=0$ on the cylindrical side. Both terms in $\magnetic{\phi}_{\mathrm m}$ vanish. Thus $\magnetic{\mathbf H}=0$, $\magnetic{\mathbf B}_{\mathrm{in}}=\magnetic{\mu}_0\magnetic{\mathbf M}_0$, and $\magnetic{\mathbf B}_{\mathrm{out}}=0$.

##### Transversely magnetized cylinder

Turn the uniform magnetization to $\magnetic{\mathbf M}=\magnetic{M}_0\hat{\mathbf x}$, perpendicular to the cylinder axis. The volume divergence still vanishes, but the side surface contributes.

![[Kyle Kabasares - Electrodynamics - Transversely magnetized cylinder axes.png|**Fig. 94** The cylinder axis is along $\mechanical{z}$ and the magnetization is along $\mechanical{x}$.]]

![[Kyle Kabasares - Electrodynamics - Top view of transverse magnetization.png|**Fig. 95** The outward normal makes an angle $\theta'$ with the magnetization.]]

On the cylindrical wall, $\hat{\mathbf n}'\cdot\magnetic{\mathbf M}=\magnetic{M}_0\cos\theta'$ and $dA'=\mechanical{R}\,d\theta'\,d\mechanical{z}'$. The resulting scalar potential is

$$
\magnetic{\phi}_{\mathrm m}
=\frac{1}{4\pi}\int
\frac{\magnetic{M}_0\cos\theta'\,\mechanical{R}\,d\theta'\,d\mechanical{z}'}
{\sqrt{(\mechanical{x}-\mechanical{R}\cos\theta')^2+(\mechanical{y}-\mechanical{R}\sin\theta')^2+(\mechanical{z}-\mechanical{z}')^2}}.
$$

Do the $\mechanical{z}'$ integral first. It turns the kernel into the two-dimensional kernel $-2\ln\rho_\perp$, where $\rho_\perp$ is the distance in the $xy$ plane. The divergent constant drops out because $\int_0^{2\pi}\cos\theta'\,d\theta'=0$. The remaining problem is the two-dimensional copy of the uniformly magnetized sphere: a surface charge $\magnetic{M}_0\cos\theta'$ on a circle. With $\rho$ and $\varphi$ the cylindrical radius and angle, the result is

$$
\magnetic{\phi}_{\mathrm m}
=\begin{cases}
\magnetic{M}_0\rho\cos\varphi/2=\magnetic{M}_0\mechanical{x}/2,&\rho<\mechanical{R},\\
\magnetic{M}_0\mechanical{R}^2\cos\varphi/(2\rho),&\rho>\mechanical{R}.
\end{cases}
$$

Check the interface: the potential is continuous at $\rho=\mechanical{R}$, and the jump of $-\partial_\rho\magnetic{\phi}_{\mathrm m}$ is $\magnetic{M}_0\cos\varphi$, equal to the surface charge. Inside the cylinder,

$$
\magnetic{\mathbf H}_{\mathrm{in}}=-\frac{\magnetic{M}_0}{2}\hat{\mathbf x},
\qquad
\magnetic{\mathbf B}_{\mathrm{in}}=\magnetic{\mu}_0(\magnetic{\mathbf H}_{\mathrm{in}}+\magnetic{\mathbf M})=\frac{\magnetic{\mu}_0\magnetic{M}_0}{2}\hat{\mathbf x}.
$$

Compare the three uniform shapes. The interior field is $\magnetic{\mathbf H}_{\mathrm{in}}=-N\magnetic{\mathbf M}$, with the demagnetizing factor $N=0$ for the axially magnetized long cylinder, $N=1/2$ for the transversely magnetized cylinder, and $N=1/3$ for the sphere below.

##### Uniformly magnetized sphere

For a sphere with $\magnetic{\mathbf M}=\magnetic{M}_0\hat{\mathbf z}$, the volume divergence again vanishes. On the sphere, $\hat{\mathbf r}'\cdot\hat{\mathbf z}=\cos\theta'$.

![[Kyle Kabasares - Electrodynamics - Uniformly magnetized sphere.png|**Fig. 96** Spherical volume with uniform magnetization along $\mechanical{z}$.]]

The surface element is $\mechanical{R}^2\sin\theta'\,d\theta'\,d\varphi'=\mechanical{R}^2\,d\Omega'$.

$$
\magnetic{\phi}_{\mathrm m}(\mechanical{\mathbf x})
=\frac{1}{4\pi}\int
\frac{\magnetic{M}_0\cos\theta'\,\mechanical{R}^2}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,d\Omega',
\qquad
\mechanical{\mathbf x}'=\mechanical{R}(\sin\theta'\cos\varphi',\sin\theta'\sin\varphi',\cos\theta').
$$

Use the spherical-harmonic expansion of the inverse distance. Orthogonality leaves only the term proportional to

$$
\frac{4\pi}{3}Y_{10}(\theta,\varphi)Y_{10}^*(\theta',\varphi')\,
\frac{\mechanical{r}_{<}}{\mechanical{r}_{>}^2}.
$$

Substitute $\cos\theta'=\sqrt{4\pi/3}\,Y_{10}(\theta',\varphi')$ into the surface integral. The angular integral of $Y_{10}Y_{10}^*$ is one, giving

$$
\magnetic{\phi}_{\mathrm m}
=\frac{\magnetic{M}_0\mechanical{R}^2\cos\theta}{3}
\frac{\mechanical{r}_{<}}{\mechanical{r}_{>}^2}
=\begin{cases}
\magnetic{M}_0\mechanical{z}/3,&\mechanical{r}<\mechanical{R},\\
\magnetic{M}_0\mechanical{R}^3\cos\theta/(3\mechanical{r}^2),&\mechanical{r}>\mechanical{R}.
\end{cases}
$$

Inside, $\magnetic{\mathbf H}_{\mathrm{in}}=-\magnetic{M}_0\hat{\mathbf z}/3$ and $\magnetic{\mathbf B}_{\mathrm{in}}=(2/3)\magnetic{\mu}_0\magnetic{M}_0\hat{\mathbf z}$. Outside, the negative gradient gives $\magnetic{\mathbf H}_{\mathrm{out}}$, and vacuum contributes the factor $\magnetic{\mu}_0$ to $\magnetic{\mathbf B}_{\mathrm{out}}$.

$$
\magnetic{\mathbf B}_{\mathrm{out}}
=-\magnetic{\mu}_0\left(
\frac{\partial\magnetic{\phi}_{\mathrm m}}{\partial\mechanical{r}}\hat{\mathbf r}
+\frac{1}{\mechanical{r}}\frac{\partial\magnetic{\phi}_{\mathrm m}}{\partial\theta}\hat{\boldsymbol\theta}
\right)
=\frac{\magnetic{\mu}_0\magnetic{M}_0\mechanical{R}^3}{3\mechanical{r}^3}
\left(2\cos\theta\,\hat{\mathbf r}+\sin\theta\,\hat{\boldsymbol\theta}\right).
$$

This is the field of a point dipole with moment $\magnetic{m}=\tfrac{4\pi}{3}\mechanical{R}^3\magnetic{M}_0$, which is the total moment of the sphere. On the $\mechanical{z}$ axis, $\magnetic{B}_z=2\magnetic{\mu}_0\magnetic{M}_0\mechanical{R}^3/(3\mechanical{z}^3)$ outside. Fig. 96a compares $\magnetic{B}_z$ and $\magnetic{H}_z$ along this axis. At the pole the normal component $\magnetic{B}_z$ is continuous, but $\magnetic{H}_z$ jumps by $\magnetic{M}_0$, because the magnetization ends there.

```graph
bounds: [-0.35, 0.95, 3.2, -0.55]
height: 360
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
  {type: polygon, def: [[0, -0.5], [1, -0.5], [1, 0.9], [0, 0.9]], att: {fixed: true, fillColor: '#93c5fd', fillOpacity: 0.18, borders: {strokeWidth: 0}, vertices: {visible: false}}},
  {type: line, def: [[1, -0.5], [1, 0.9]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#6b7280', strokeWidth: 1}},
  {type: line, def: [[0, 0.6667], [1, 0.6667]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#2563eb', strokeWidth: 4}},
  {type: functiongraph, def: ['f:(2/3)/x**3', 1, 3], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 4}},
  {type: line, def: [[0, -0.3333], [1, -0.3333]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 3, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: functiongraph, def: ['f:(2/3)/x**3', 1, 3], att: {fixed: true, dash: 3, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[1, -0.3333], [1, 0.6667]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 1, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: text, def: [0.5, 0.78, 'B_z / (μ₀M₀) = 2/3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [0.5, -0.43, 'H_z / M₀ = −1/3'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [1.08, -0.15, 'H_z jumps by M₀'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [1.55, 0.4, 'outside: B_z/(μ₀M₀) = H_z/M₀ = (2/3)(R/z)³'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#374151'}},
  {type: text, def: [0.5, 0.1, 'inside the sphere'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', strokeColor: '#1e3a8a'}},
  {type: text, def: [3.15, -0.13, 'z / R'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}}
]
```

**Fig. 96a** Axial field of a uniformly magnetized sphere. Blue: $\magnetic{B}_z/(\magnetic{\mu}_0\magnetic{M}_0)$, continuous at the pole $\mechanical{z}=\mechanical{R}$. Red dashed: $\magnetic{H}_z/\magnetic{M}_0$, which points opposite to $\magnetic{\mathbf M}$ inside and jumps by one at the pole. Outside, the two normalized curves coincide because $\magnetic{\mathbf B}=\magnetic{\mu}_0\magnetic{\mathbf H}$ in vacuum.

##### Sphere with radially varying magnetization

Now take $\magnetic{\mathbf M}=\magnetic{M}_0\mechanical{r}^2\hat{\mathbf z}$. Find $\magnetic{\mathbf H}$ and $\magnetic{\mathbf B}$ using both terms of the scalar-potential integral. The divergence is easiest in Cartesian coordinates because the magnetization has only a $\mechanical{z}$ component.

$$
\nabla\cdot\magnetic{\mathbf M}
=\frac{\partial}{\partial\mechanical{z}}\left[\magnetic{M}_0(\mechanical{x}^2+\mechanical{y}^2+\mechanical{z}^2)\right]
=2\magnetic{M}_0\mechanical{z},
\qquad
\hat{\mathbf n}\cdot\magnetic{\mathbf M}\big|_{\mechanical{R}}
=\magnetic{M}_0\mechanical{R}^2\cos\theta.
$$

$$
\magnetic{\phi}_{\mathrm m}
=-\frac{1}{4\pi}\int_V\frac{2\magnetic{M}_0\mechanical{r}'\cos\theta'}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,d^3\mechanical{x}'
+\frac{1}{4\pi}\int_S\frac{\magnetic{M}_0\mechanical{R}^2\cos\theta'}{\lvert\mechanical{\mathbf x}-\mechanical{\mathbf x}'\rvert}\,dA'.
$$

Expand the inverse distance in spherical harmonics again. Both sources have the angular dependence of $Y_{10}$.

For the sphere with $\magnetic{\mathbf M}=\magnetic{M}_0\mechanical{r}^2\hat{\mathbf z}$, project the volume source onto $Y_{10}$. The volume part of the potential is

$$
\magnetic{\phi}_{\mathrm m}^{(V)}
=-\frac{2\magnetic{M}_0\cos\theta}{3}
\int_0^{\mechanical{R}}(\mechanical{r}')^3
\frac{\mechanical{r}_{<}}{\mechanical{r}_{>}^2}\,d\mechanical{r}'.
$$

Outside, the integral is $\int_0^{\mechanical{R}}(\mechanical{r}')^4\,d\mechanical{r}'/\mechanical{r}^2=\mechanical{R}^5/(5\mechanical{r}^2)$. Inside, split the integral at $\mechanical{r}'=\mechanical{r}$.

$$
\int_0^{\mechanical{r}}\frac{(\mechanical{r}')^4}{\mechanical{r}^2}\,d\mechanical{r}'
+\int_{\mechanical{r}}^{\mechanical{R}}\mechanical{r}\mechanical{r}'\,d\mechanical{r}'
=\frac{\mechanical{r}^3}{5}+\frac{\mechanical{r}}{2}(\mechanical{R}^2-\mechanical{r}^2).
$$

Thus the two volume contributions are

$$
\begin{aligned}
\magnetic{\phi}_{\mathrm m,\mathrm{out}}^{(V)}
&=-\frac{2\magnetic{M}_0\cos\theta}{3}\frac{\mechanical{R}^5}{5\mechanical{r}^2},\\
\magnetic{\phi}_{\mathrm m,\mathrm{in}}^{(V)}
&=-\frac{2\magnetic{M}_0\cos\theta}{3}
\left[\frac{\mechanical{r}^3}{5}+\frac{\mechanical{r}}{2}(\mechanical{R}^2-\mechanical{r}^2)\right].
\end{aligned}
$$

Simplify the interior bracket: $\tfrac{\mechanical{r}^3}{5}+\tfrac{\mechanical{r}}{2}(\mechanical{R}^2-\mechanical{r}^2)=\tfrac{\mechanical{R}^2\mechanical{r}}{2}-\tfrac{3\mechanical{r}^3}{10}$, so $\magnetic{\phi}_{\mathrm m,\mathrm{in}}^{(V)}=-\magnetic{M}_0\cos\theta\left(\tfrac{\mechanical{R}^2\mechanical{r}}{3}-\tfrac{\mechanical{r}^3}{5}\right)$.

The surface term has the same form as for the uniformly magnetized sphere, with $\magnetic{M}_0$ replaced by the surface value $\magnetic{M}_0\mechanical{R}^2$:

$$
\magnetic{\phi}_{\mathrm m}^{(S)}
=\frac{\magnetic{M}_0\mechanical{R}^4\cos\theta}{3}\frac{\mechanical{r}_<}{\mechanical{r}_>^2}
=\begin{cases}
\magnetic{M}_0\mechanical{R}^2\mechanical{r}\cos\theta/3,&\mechanical{r}<\mechanical{R},\\
\magnetic{M}_0\mechanical{R}^5\cos\theta/(3\mechanical{r}^2),&\mechanical{r}>\mechanical{R}.
\end{cases}
$$

Add the volume and surface parts. Inside, the terms in $\mechanical{R}^2\mechanical{r}$ cancel. Outside, $-\tfrac{2}{15}+\tfrac13=\tfrac15$:

$$
\magnetic{\phi}_{\mathrm m,\mathrm{in}}=\frac{\magnetic{M}_0\mechanical{r}^3\cos\theta}{5},
\qquad
\magnetic{\phi}_{\mathrm m,\mathrm{out}}=\frac{\magnetic{M}_0\mechanical{R}^5\cos\theta}{5\mechanical{r}^2}.
$$

Consistency check: a point dipole $\magnetic{m}$ along $\mathbf{\hat z}$ has $\magnetic{\phi}_{\mathrm m}=\magnetic{m}\cos\theta/(4\pi\mechanical{r}^2)$, so the exterior potential is a dipole with $\magnetic{m}=4\pi\magnetic{M}_0\mechanical{R}^5/5$. The total moment is also $\int\magnetic{\mathbf M}\,d^3\mechanical{x}=\magnetic{M}_0\int_0^{\mechanical{R}}\mechanical{r}^2\,4\pi\mechanical{r}^2\,d\mechanical{r}\,\hat{\mathbf z}=\tfrac{4\pi}{5}\magnetic{M}_0\mechanical{R}^5\hat{\mathbf z}$, so the two results agree.

Inside, $\magnetic{\phi}_{\mathrm m,\mathrm{in}}=\magnetic{M}_0\mechanical{r}^2\mechanical{z}/5$, so

$$
\magnetic{\mathbf H}_{\mathrm{in}}=-\frac{\magnetic{M}_0}{5}\left(2\mechanical{x}\mechanical{z},\,2\mechanical{y}\mechanical{z},\,\mechanical{r}^2+2\mechanical{z}^2\right),
\qquad
\magnetic{\mathbf B}_{\mathrm{in}}=\magnetic{\mu}_0(\magnetic{\mathbf H}_{\mathrm{in}}+\magnetic{\mathbf M})=\frac{\magnetic{\mu}_0\magnetic{M}_0}{5}\left(-2\mechanical{x}\mechanical{z},\,-2\mechanical{y}\mechanical{z},\,4\mechanical{r}^2-2\mechanical{z}^2\right).
$$

On the axis at the pole, $\magnetic{B}_z=2\magnetic{\mu}_0\magnetic{M}_0\mechanical{R}^2/5$ from inside and $\magnetic{\mu}_0\cdot2\magnetic{m}/(4\pi\mechanical{R}^3)=2\magnetic{\mu}_0\magnetic{M}_0\mechanical{R}^2/5$ from outside, as continuity of $\magnetic{B}_\perp$ requires.

##### Linear magnetic media

In a linear material, use $\nabla\times\magnetic{\mathbf H}=\circuit{\mathbf J}$, $\nabla\cdot\magnetic{\mathbf B}=0$, and $\magnetic{\mathbf H}=\magnetic{\mathbf B}/\magnetic{\mu}$. In a region of constant permeability these give the vacuum magnetostatic equations with $\magnetic{\mu}$ in place of $\magnetic{\mu}_0$.

$$
\nabla\times\magnetic{\mathbf B}=\magnetic{\mu}\circuit{\mathbf J},
\qquad
\nabla\cdot\magnetic{\mathbf B}=0.
$$

The constitutive relation changes at an interface between media.

![[Kyle Kabasares - Electrodynamics - Interface between two magnetic permeabilities.png|**Fig. 97** Interface separating media with permeabilities $\magnetic{\mu}_1$ and $\magnetic{\mu}_2$.]]

At a magnetic interface with no free surface current, $\magnetic{\mathbf H}_{\parallel}$ is continuous. The absence of magnetic monopoles gives continuity of $\magnetic{B}_{\perp}$.

##### A current on the axis of a cylindrical shell

Find $\magnetic{\mathbf B}$ and $\magnetic{\mathbf H}$ for a straight current $\circuit{I}$ on the axis of a cylindrical shell with permeability $\magnetic{\mu}$. The cavity and exterior have permeability $\magnetic{\mu}_0$.

![[Kyle Kabasares - Electrodynamics - Axial current through a magnetic shell.png|**Fig. 98** A straight current through the axis of the shell produces a circulating magnetic field.]]

In the cavity, Ampère's law gives $2\pi\mechanical{r}\magnetic{B}_{\varphi}=\magnetic{\mu}_0\circuit{I}$. Within the shell, use $\nabla\times\magnetic{\mathbf H}=\circuit{\mathbf J}$, so $\oint\magnetic{\mathbf H}\cdot d\mechanical{\mathbf l}=\circuit{I}_{\mathrm{enc}}$. The same free current is enclosed in all three regions.

$$
\magnetic{H}_\varphi=\frac{\circuit{I}}{2\pi\mechanical{r}},
\qquad
\magnetic{B}_\varphi=
\begin{cases}
\magnetic{\mu}_0\circuit{I}/(2\pi\mechanical{r}),&\text{cavity and exterior},\\
\magnetic{\mu}\circuit{I}/(2\pi\mechanical{r}),&\text{shell}.
\end{cases}
$$

In the shell, $\magnetic{\mathbf B}=\magnetic{\mu}\magnetic{\mathbf H}$, so $\magnetic{\mu}$ multiplies. The field $\magnetic{\mathbf H}$ depends only on the free current, while $\magnetic{\mathbf B}$ is larger by $\magnetic{\mu}/\magnetic{\mu}_0$ in the shell. Both interface conditions hold: $\magnetic{B}_\varphi$ and $\magnetic{H}_\varphi$ are tangential, and $\magnetic{H}_\varphi$ is continuous at both shell surfaces.

##### Magnetostatics in media

Consider a linear medium with $\magnetic{\mathbf H}=\magnetic{\mathbf B}/\magnetic{\mu}$, for example a sphere placed in an applied magnetic field. The vector potential is available, but the scalar formulation makes the connection to electrostatics more direct.

![[Kyle Kabasares - Electrodynamics - Sphere in a uniform magnetic field.png|**Fig. 99** Sphere of permeability $\magnetic{\mu}$ in an applied field.]]

With zero free current, write $\magnetic{\mathbf H}=-\nabla\magnetic{\phi}_{\mathrm m}$. Far from the sphere, $\magnetic{\mathbf H}\to(\magnetic{B}_0/\magnetic{\mu}_0)\hat{\mathbf z}$ and

$$
\magnetic{\phi}_{\mathrm m}\sim-\frac{\magnetic{B}_0}{\magnetic{\mu}_0}\mechanical{z}
=-\frac{\magnetic{B}_0}{\magnetic{\mu}_0}\mechanical{r}\cos\theta.
$$

At the spherical surface, $\magnetic{\mathbf H}_{\parallel}$ and $\magnetic{B}_{\perp}$ are continuous. In each homogeneous region, $\nabla\cdot\magnetic{\mathbf B}=0$ with $\magnetic{\mathbf B}=-\magnetic{\mu}\nabla\magnetic{\phi}_{\mathrm m}$ or $-\magnetic{\mu}_0\nabla\magnetic{\phi}_{\mathrm m}$ gives Laplace's equation. Since the far boundary data are proportional to $Y_{10}$ and the interface is spherical, the solution uses only this harmonic.

$$
\begin{aligned}
\magnetic{\phi}_{\mathrm m,\mathrm{in}}&=(a_{\mathrm{in}}\mechanical{r}+b_{\mathrm{in}}/\mechanical{r}^2)Y_{10},\\
\magnetic{\phi}_{\mathrm m,\mathrm{out}}&=(a_{\mathrm{out}}\mechanical{r}+b_{\mathrm{out}}/\mechanical{r}^2)Y_{10}.
\end{aligned}
$$

The potential inside must stay finite at the origin, so regularity requires $b_{\mathrm{in}}=0$. Continuity of $\magnetic{\mathbf H}_{\parallel}$ implies continuity of $\partial_\theta\magnetic{\phi}_{\mathrm m}$. If the azimuthal component is present, $\partial_\varphi\magnetic{\phi}_{\mathrm m}$ is continuous as well. At radius $\mechanical{R}$, matching the coefficient of the angular derivative gives

$$
a_{\mathrm{in}}\mechanical{R}
=a_{\mathrm{out}}\mechanical{R}+\frac{b_{\mathrm{out}}}{\mechanical{R}^2}.
$$

The second condition is continuity of $\magnetic{B}_\perp=\magnetic{B}_r$. With $\magnetic{B}_r=-\magnetic{\mu}\,\partial_r\magnetic{\phi}_{\mathrm m}$ inside and $-\magnetic{\mu}_0\,\partial_r\magnetic{\phi}_{\mathrm m}$ outside,

$$
\magnetic{\mu}\,\partial_r\magnetic{\phi}_{\mathrm m,\mathrm{in}}=\magnetic{\mu}_0\,\partial_r\magnetic{\phi}_{\mathrm m,\mathrm{out}}
\quad\Longrightarrow\quad
\magnetic{\mu}a_{\mathrm{in}}=\magnetic{\mu}_0\left(a_{\mathrm{out}}-\frac{2b_{\mathrm{out}}}{\mechanical{R}^3}\right).
$$

The far-field condition fixes $a_{\mathrm{out}}Y_{10}=-(\magnetic{B}_0/\magnetic{\mu}_0)\cos\theta$. Eliminate $b_{\mathrm{out}}=\mechanical{R}^3(a_{\mathrm{in}}-a_{\mathrm{out}})$ from the first condition:

$$
a_{\mathrm{in}}=\frac{3\magnetic{\mu}_0}{\magnetic{\mu}+2\magnetic{\mu}_0}a_{\mathrm{out}},
\qquad
b_{\mathrm{out}}=\frac{\magnetic{\mu}_0-\magnetic{\mu}}{\magnetic{\mu}+2\magnetic{\mu}_0}\mechanical{R}^3a_{\mathrm{out}}.
$$

The interior potential is proportional to $\mechanical{r}\cos\theta=\mechanical{z}$, so the interior field is uniform:

$$
\magnetic{\mathbf H}_{\mathrm{in}}=\frac{3\magnetic{B}_0}{\magnetic{\mu}+2\magnetic{\mu}_0}\hat{\mathbf z},
\qquad
\magnetic{\mathbf B}_{\mathrm{in}}=\frac{3\magnetic{\mu}\magnetic{B}_0}{\magnetic{\mu}+2\magnetic{\mu}_0}\hat{\mathbf z}.
$$

Outside, the applied field is joined by a dipole field with $\magnetic{\phi}_{\mathrm m}\propto\cos\theta/\mechanical{r}^2$ and coefficient $\mechanical{R}^3(\magnetic{B}_0/\magnetic{\mu}_0)(\magnetic{\mu}-\magnetic{\mu}_0)/(\magnetic{\mu}+2\magnetic{\mu}_0)$. Check the limits:

- For $\magnetic{\mu}=\magnetic{\mu}_0$, $\magnetic{\mathbf B}_{\mathrm{in}}=\magnetic{B}_0\hat{\mathbf z}$ and the dipole term vanishes: the sphere is not there magnetically.
- For $\magnetic{\mu}\gg\magnetic{\mu}_0$, $\magnetic{\mathbf B}_{\mathrm{in}}\to3\magnetic{B}_0\hat{\mathbf z}$. A soft iron sphere draws the field lines into itself, but $\magnetic{\mathbf H}_{\mathrm{in}}\to0$.
- The result has the same form as a dielectric sphere in a uniform field, $\electric{\mathbf E}_{\mathrm{in}}=3\electric{\mathbf E}_0/(\electric{\varepsilon}_r+2)$, with $\magnetic{\mathbf H}$ in place of $\electric{\mathbf E}$ and $\magnetic{\mu}/\magnetic{\mu}_0$ in place of $\electric{\varepsilon}_r$.

## Source

Kyle Kabasares, *Electrodynamics (Physics 213A, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{W}$ | $\unit{J}$ | Electrostatic energy | Energy of the charge configuration or of its electric field. |
| $\magnetic{\mathbf B}$ | $\unit{T}$ | Magnetic flux density | Field given by the curl of the magnetic vector potential. |
| $\magnetic{\mu}_0$ | $\unit{H\,m^{-1}}$ | Vacuum permeability | Constant relating magnetic circulation to enclosed steady current. |
| $\circuit{\mathbf J}$ | $\unit{A\,m^{-2}}$ | Current density | Current per unit area normal to the flow. |
| $\magnetic{\mathbf H}$ | $\unit{A\,m^{-1}}$ | Magnetic field strength | Auxiliary field whose curl equals the free current density in magnetostatics. |
| $\magnetic{\mathbf M}$ | $\unit{A\,m^{-1}}$ | Magnetization | Magnetic dipole moment per unit volume. |
| $\circuit{\mathbf J}_{\mathrm b}$ | $\unit{A\,m^{-2}}$ | Bound current density | Volume current associated with magnetization. |
| $\magnetic{\mu}$ | $\unit{H\,m^{-1}}$ | Material permeability | Ratio of magnetic flux density to field strength in a linear isotropic medium. |
| $\magnetic{\phi}_{\mathrm m}$ | $\unit{A}$ | Magnetic scalar potential | Scalar whose negative gradient gives the magnetic field strength where free current vanishes. |
| $\magnetic{\mathbf A}$ | $\unit{T\,m}$ | Magnetic vector potential | Field whose curl gives the magnetic flux density. |
| $\magnetic{\mathbf H}_0$ | $\unit{A\,m^{-1}}$ | Zero-field term | Constant term in the constitutive relation that represents a hard magnet. |
| $\magnetic{M}_0$, $\magnetic{\mathbf M}_0$ | $\unit{A\,m^{-1}}$ | Uniform magnetization | Magnitude and vector of a uniform magnetization. |
| $\magnetic{M}_0$ | $\unit{A\,m^{-3}}$ | Magnetization coefficient | Coefficient in $\magnetic{\mathbf M}=\magnetic{M}_0\mechanical{r}^2\hat{\mathbf z}$ for the radially varying sphere. |
| $\magnetic{m}$ | $\unit{A\,m^2}$ | Magnetic dipole moment | Total moment of the magnetized sphere. |
| $\magnetic{B}_0$ | $\unit{T}$ | Applied flux density | Uniform field far from the permeable sphere. |
| $\magnetic{\mu}_1$, $\magnetic{\mu}_2$ | $\unit{H\,m^{-1}}$ | Permeabilities at an interface | Permeabilities of the two media on each side of the interface. |
| $\circuit{I}$, $\circuit{I}_{\mathrm{enc}}$ | $\unit{A}$ | Current | Free current on the shell axis, or the free current enclosed by an Ampère loop. |
| $\mechanical{R}$ | $\unit{m}$ | Radius | Radius of the sphere or of the cylinder. |
| $\mechanical{\mathbf r}$, $\mechanical{\mathbf x}$, $\mechanical{r}$, $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Position | Field or source position and its components; $\mechanical{r}_<$ and $\mechanical{r}_>$ are the smaller and larger of two radii. |
| $\mechanical{\mathbf d}$, $\mechanical{d}$ | $\unit{m}$ | Separation | Vector and distance between the centers of two charge distributions. |
| $\mechanical{\mathbf y}_2$ | $\unit{m}$ | Local coordinate | Position in the second distribution relative to its center. |
| $\electric{\rho}$, $\electric{\rho}_1$, $\electric{\rho}_2$ | $\unit{C\,m^{-3}}$ | Charge density | Volume charge density of a distribution. |
| $\electric{\phi}$, $\electric{\phi}_1$, $\electric{\phi}_2$ | $\unit{V}$ | Electric potential | Electrostatic potential, or the potential of one distribution. |
| $\electric{V}_0$ | $\unit{V}$ | Boundary potential amplitude | Amplitude of the prescribed potential $\electric{V}_0\sin\theta$ on the sphere. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | Constant in the Coulomb integral. |
| $\electric{\varepsilon}_r$ | 1 | Relative permittivity | Permittivity of a dielectric sphere relative to vacuum, used in the analogy. |
| $\electric{\mathbf E}$, $\electric{\mathbf E}_0$, $\electric{\mathbf E}_{\mathrm{in}}$ | $\unit{V\,m^{-1}}$ | Electric field | Electric field, applied field, and field inside a dielectric sphere in the analogy. |
| $\electric{\mathbf D}$ | $\unit{C\,m^{-2}}$ | Electric displacement | Field that is proportional to $\electric{\mathbf E}$ in a linear dielectric. |
| $\electric{q}_{\ell m}$ | $\unit{C\,m^{\ell}}$ | Multipole moment | Spherical multipole moment of the charge density. |
| $G$ | $\unit{m^{-1}}$ | Green's function | Kernel with $\nabla'^2G=-4\pi\delta^3(\mechanical{\mathbf r}-\mechanical{\mathbf r}')$ that solves the boundary-value problem. |
| $\energy{W}_{\mathrm{int}}$ | $\unit{J}$ | Interaction energy | Electrostatic energy of two distributions without their self energies. |

---
title: "Thermodynamic equilibrium, work, and the fundamental postulates"
---

> [!TLDR]
> Equilibrium states of large systems are described by a few averages. The first and second laws, quasistatic work $-\mechanical{P}\,d\mechanical{V}$, and the entropy postulates show why an adiabatic compression needs more work than an isothermal compression and why spontaneous processes increase the total entropy.

## Worked lecture material

##### Statistical thermodynamics with C. Martens

The first lecture separates equilibrium thermodynamics from nonequilibrium thermodynamics. Classical and quantum dynamics give equations of motion such as

$$
\mechanical{\vec F}=\mechanical{m}\mechanical{\vec a},
\qquad
i\energy{\hbar}\frac{\partial\psi}{\partial t}=\energy{\hat H}\psi.
$$

For $10^{23}$ molecules, it is not practical to solve these equations directly. Thermodynamics uses a different approach: it describes the system with a small number of averages.

##### Molecular dynamics of liquid argon

Consider $N$ argon atoms in a simulation. The total kinetic energy $\energy{E}_k$ fluctuates with time about its time average $\langle\energy{E}_k\rangle$, because the atoms continuously exchange kinetic and potential energy in collisions. The distribution $P(\energy{E}_k)$ is narrow. Its width grows as $\energy{\sigma}\propto\sqrt N$, but at fixed temperature the mean grows as $N$:

$$
\langle\energy{E}_k\rangle=\frac32 N\thermal{k}_{\mathrm B}\thermal{T},
\qquad
\frac{\energy{\sigma}}{\langle\energy{E}_k\rangle}\sim\frac{1}{\sqrt N}.
$$

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Kinetic energy fluctuations in liquid argon.png|**Fig. 1** The time series fluctuates around its mean. The distribution underneath shows the typical scale of those fluctuations.]]

For $N\sim10^{23}$, the relative fluctuation is about $10^{-11}$. Thus a macroscopic system has sharp values of a few averages, and equilibrium thermodynamics describes the system with these averages only.

##### First law of thermodynamics

The internal energy $\energy{U}$ of an isolated system is constant, $\Delta\energy{U}=0$. The universe is an isolated system, so $\Delta\energy{U}_{\mathrm{univ}}=0$.

##### Second law of thermodynamics

The entropy of an isolated system does not decrease, $\Delta\thermal{S}\geq0$. It increases in an irreversible spontaneous process. For the universe, $\Delta\thermal{S}_{\mathrm{univ}}\geq0$.

When heat $\thermal{Q}_{\mathrm{rev}}$ enters a system reversibly at constant temperature $\thermal{T}$, the entropy change is $\Delta\thermal{S}=\thermal{Q}_{\mathrm{rev}}/\thermal{T}$. If the temperature changes along the reversible path, integrate $\delta\thermal{Q}_{\mathrm{rev}}/\thermal{T}$ from the initial state to the final state.

##### Heat, work, and spontaneous processes

A system that exchanges energy with its surroundings can change its internal energy by heat or by work:

$$
\Delta\energy{U}=\thermal{Q}+\energy{W},
$$

where $\thermal{Q}$ is the heat into the system and $\energy{W}$ is the work done on the system.

**Example: two reservoirs in contact.** Take a hot reservoir at $\thermal{T}_h$ and a cold reservoir at $\thermal{T}_c<\thermal{T}_h$, with internal energies $\energy{U}_1,\energy{U}_2$ and entropies $\thermal{S}_1,\thermal{S}_2$. Put them in thermal contact, and let heat $\thermal{Q}>0$ flow from hot to cold. The first law gives

$$
\Delta\energy{U}=\Delta\energy{U}_1+\Delta\energy{U}_2
=-\thermal{Q}+\thermal{Q}=0.
$$

The total entropy change is

$$
\begin{aligned}
\Delta\thermal{S}&=\Delta\thermal{S}_1+\Delta\thermal{S}_2
=-\frac{\thermal{Q}}{\thermal{T}_h}+\frac{\thermal{Q}}{\thermal{T}_c}\\
&=\thermal{Q}\left(\frac{1}{\thermal{T}_c}-\frac{1}{\thermal{T}_h}\right)>0.
\end{aligned}
$$

The energy is conserved, but the entropy increases. This is why heat flows from hot to cold and not in the opposite direction. The lecture summarizes this tendency as “Nature abhors a gradient.” Other examples have the same direction: particles spread from a dense region into a sparse region, an electron moves toward a positive plate, and the reaction $2\mathrm{H}_2+\mathrm{O}_2\rightleftharpoons 2\mathrm{H}_2\mathrm{O}$ goes in the direction of negative $\Delta\energy{G}$. For each spontaneous irreversible change, the entropy production is $\dot{\thermal{S}}_{\mathrm{univ}}>0$.

**Why is there a preferred direction?** The microscopic laws are reversible. A trajectory with position $\mechanical{\vec r}(t)$ and momentum $\mechanical{\vec p}(t)$ has a reversed trajectory with $\mechanical{\vec r}(-t)$ and $-\mechanical{\vec p}(-t)$, which is also a solution. The preferred direction comes from counting. A configuration with the particles spread over the full volume can occur in many more ways than a configuration with all particles in one corner. Thus the evolution from an ordered configuration to a spread configuration is much more probable than the reverse.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Particle configurations in connected chambers.png|**Fig. 2** A configuration with all particles in the left chamber is compared with one in which they occupy both chambers.]]

The probability difference becomes overwhelming in the **thermodynamic limit**, $N\to\infty$.

##### Steady states and simple systems

The Earth receives radiation from the hot Sun and emits radiation to colder space. In an idealized steady state, the energy and entropy stored on Earth are constant:

$$
\frac{d\energy{U}_{\mathrm{Earth}}}{dt}=\dot{\energy{U}}_{\mathrm{Earth}}=0,
\qquad
\frac{d\thermal{S}_{\mathrm{Earth}}}{dt}=\dot{\thermal{S}}_{\mathrm{Earth}}=0.
$$

The total entropy still increases, $\dot{\thermal{S}}_{\mathrm{univ}}>0$, because the Earth emits more entropy than it absorbs. A steady state is therefore not an equilibrium state.

A fluid layer that is heated from below and cooled from above is a second example. At a small temperature difference, heat moves by conduction. At a larger difference, convection cells form. The cells are ordered, low-entropy structures, but the convecting fluid has a higher rate of entropy production $\dot{\thermal{S}}_{\mathrm{univ}}$ than the conducting fluid.

##### Origin of life

Living systems are also driven steady states. One model of the origin of life puts an iron-rich interior and a crust in contact with water and carbon dioxide, so that electrons can flow outward. In cells today, protons cross a lipid membrane through the protein F1 ATPase, and this proton flow converts ADP and inorganic phosphate into ATP.

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Origin of life and proton driven ATP synthesis.png|**Fig. 3** The sketches connect the origin-of-life discussion to a membrane proton gradient that can drive ATP synthesis.]]

##### Thermodynamics of simple systems

A simple system is homogeneous and isotropic and has a fixed chemical composition. The model ignores electromagnetic and gravitational effects. Volume $\mechanical{V}$ is the only mechanical variable. Internal energy $\energy{U}$ is conserved for an isolated system.

For a box that contains two species, $A$ and $B$, the independent variables are $(\energy{U},\mechanical{V},N_A,N_B)$, where $N_A$ and $N_B$ are the particle numbers of each species. These are extensive parameters.

- Extensive parameters scale with the system size. If you double the system, they double.
- Intensive parameters, such as $\thermal{T}$ and $\mechanical{P}$, do not change with the system size.

##### Thermodynamic equilibrium

Equilibrium thermodynamics describes macroscopic systems at equilibrium. Mixing is an everyday example: after you pour rum into cola and wait, the mixture is uniform and does not change further.

##### System and surroundings

The surroundings enclose two subsystems, $A$ and $B$, which a wall separates. The wall can impose two different types of constraint:

- **Mechanical constraint.** A rigid wall keeps the volume fixed. A movable wall, such as a piston, lets the volume change and transfers work.
- **Thermal constraint.** An adiabatic wall prevents heat transfer, $\thermal{Q}=0$. A diathermal wall lets heat flow.

Work can enter in many forms, for example a motor that turns a stirrer or a tool that bores a cannon. For a process from state $A$ to state $B$,

$$
\Delta\energy{U}=\energy{U}_B-\energy{U}_A=\thermal{Q}+\energy{W}.
$$

For a displacement $d\mechanical{x}$ against the force $\mechanical{F}$ that the system exerts, the work done on the system is $\delta\energy{W}=-\mechanical{F}\,d\mechanical{x}$.

**Example: lifting a mass.** Lift an object from $\mechanical{x}=0$ to $\mechanical{x}=\mechanical{h}$ against gravity. The force that the object exerts along the upward axis is $\mechanical{F}=-\mechanical{m}\mechanical{g}$, so the supplied work is $\energy{W}=\mechanical{m}\mechanical{g}\mechanical{h}$.

##### Zeroth law of thermodynamics

If $A$ is in thermal equilibrium with $B$, and $B$ is in thermal equilibrium with $C$, then $A$ is in thermal equilibrium with $C$. This law lets a thermometer $B$ compare the temperatures of $A$ and $C$.

##### Quasistatic compression of an ideal gas

A piston of area $\mechanical{A}$ separates the gas pressure $\mechanical{P}_{\mathrm{int}}$ from the applied external pressure $\mechanical{P}_{\mathrm{ext}}$. In a quasistatic compression, the forces are different only by an infinitesimal amount, $\mechanical{F}_{\mathrm{ext}}=\mechanical{F}_{\mathrm{int}}+\delta\mechanical{F}$. The gas thus passes through a sequence of equilibrium states. In the quasistatic limit, $\mechanical{P}_{\mathrm{ext}}=\mechanical{P}_{\mathrm{int}}=\mechanical{P}$, with $\mechanical{F}_{\mathrm{int}}=\mechanical{A}\mechanical{P}$.

Let $\mechanical{x}$ be positive in the direction that increases the volume, so $d\mechanical{V}=\mechanical{A}\,d\mechanical{x}$. The work done on the gas is

$$
\delta\energy{W}
=-\mechanical{F}_{\mathrm{ext}}\,d\mechanical{x}
\longrightarrow-\mechanical{F}_{\mathrm{int}}\,d\mechanical{x}
=-\mechanical{P}\,d\mechanical{V}.
$$

Compression has $d\mechanical{V}<0$, so the work done on the gas is positive.

##### Isothermal compression

Compress $n$ moles of a monatomic ideal gas from $\mechanical{V}_0$ to $\mechanical{V}_0/2$ at constant $\thermal{T}$. State the assumptions first: a fixed amount of gas, a quasistatic path, and a constant temperature. The ideal gas law is $\mechanical{P}\mechanical{V}=n\thermal{R}\thermal{T}$, and a monatomic ideal gas has $\energy{U}=\tfrac32n\thermal{R}\thermal{T}$. Because $n$ and $\thermal{T}$ are constant, they move outside the integral:

$$
\begin{aligned}
\energy{W}_{\mathrm{iso}}
&=-\int_{\mechanical{V}_0}^{\mechanical{V}_0/2}
\mechanical{P}(\mechanical{V},\thermal{T})\,d\mechanical{V}\\
&=-n\thermal{R}\thermal{T}\int_{\mechanical{V}_0}^{\mechanical{V}_0/2}\frac{d\mechanical{V}}{\mechanical{V}}
=-n\thermal{R}\thermal{T}\ln\left(\frac{\mechanical{V}_0/2}{\mechanical{V}_0}\right)
=n\thermal{R}\thermal{T}\ln 2.
\end{aligned}
$$

The work is positive. On the isotherm, $\energy{U}$ does not change, so $\Delta\energy{U}=0$ and

$$
\thermal{Q}=-\energy{W}_{\mathrm{iso}}=-n\thermal{R}\thermal{T}\ln 2.
$$

The negative sign means that heat leaves the gas. The surroundings receive the heat $-\thermal{Q}$, so their entropy changes by $\Delta\thermal{S}_{\mathrm{surr}}=-\thermal{Q}/\thermal{T}=n\thermal{R}\ln2$. In a reversible process, the gas entropy changes by the opposite amount, so $\Delta\thermal{S}_{\mathrm{univ}}=0$.

The statistical form of the entropy is $\thermal{S}=\thermal{k}_{\mathrm B}\ln\Omega$, where $\Omega$ is the multiplicity. Some texts write $W$ for the multiplicity. This note uses $\Omega$ because $\energy{W}$ is the work. The gas has less volume after the compression, so it has fewer microstates and less entropy.

##### State functions and pressure–volume work

The first law in differential form is

$$
d\energy{U}=\delta\thermal{Q}+\delta\energy{W}.
$$

The internal energy is a state function. Its differential $d\energy{U}$ is exact, and its change depends only on the end points in the space of thermodynamic states. Heat and work are not state functions. They depend on the path, and a state has no “amount of heat” or “amount of work”. Thus there is no $\Delta\thermal{Q}$ and no $\Delta\energy{W}$. The symbol $\delta$ marks an inexact differential, and $\thermal{Q}$ and $\energy{W}$ are amounts transferred along a path.

For pressure–volume work only, $\energy{W}=\energy{W}_{PV}=-\int\mechanical{P}_{\mathrm{ext}}\,d\mechanical{V}$. In the quasistatic limit, $\mechanical{P}_{\mathrm{ext}}=\mechanical{P}_{\mathrm{gas}}$, and the ideal gas gives $\energy{W}=-\int(n\thermal{R}\thermal{T}/\mechanical{V})\,d\mechanical{V}$. You can move $n$ and $\thermal{T}$ outside the integral only for a fixed amount of gas on an isothermal path, as in the [[#Isothermal compression|isothermal compression]].

##### Differentials and heat capacity

For a fixed amount of substance, write $\energy{U}=\energy{U}(\thermal{T},\mechanical{V})$. Its differential is

$$
d\energy{U}=
\left(\frac{\partial\energy{U}}{\partial\thermal{T}}\right)_V d\thermal{T}+
\left(\frac{\partial\energy{U}}{\partial\mechanical{V}}\right)_T d\mechanical{V}.
$$

The coefficient $\thermal{C}_V=(\partial\energy{U}/\partial\thermal{T})_V$ is the heat capacity at constant volume. Along a reversible path, $d\thermal{S}=\delta\thermal{Q}_{\mathrm{rev}}/\thermal{T}$. Put $\delta\thermal{Q}_{\mathrm{rev}}=\thermal{T}\,d\thermal{S}$ and $\delta\energy{W}_{PV}=-\mechanical{P}\,d\mechanical{V}$ into the first law. This combines the first and second laws:

$$
d\energy{U}=\thermal{T}\,d\thermal{S}-\mechanical{P}\,d\mechanical{V},
\qquad
\energy{U}=\energy{U}(\thermal{S},\mechanical{V}).
$$

All quantities in this equation are state functions, so it applies to any change between equilibrium states, not only to reversible paths. It also identifies the partial derivatives

$$
\left(\frac{\partial\energy{U}}{\partial\thermal{S}}\right)_V=\thermal{T},
\qquad
\left(\frac{\partial\energy{U}}{\partial\mechanical{V}}\right)_S=-\mechanical{P}.
$$

##### Enthalpy and a Maxwell relation

The Legendre transform $\energy{H}=\energy{U}+\mechanical{P}\mechanical{V}$ defines the enthalpy:

$$
\begin{aligned}
d\energy{H}&=d\energy{U}+\mechanical{P}\,d\mechanical{V}+\mechanical{V}\,d\mechanical{P}\\
&=\thermal{T}\,d\thermal{S}+\mechanical{V}\,d\mechanical{P}.
\end{aligned}
$$

Thus $\energy{H}=\energy{H}(\thermal{S},\mechanical{P})$ at fixed composition. The transform replaces the variable $\mechanical{V}$ with $\mechanical{P}$, which is easier to control in a laboratory.

The mixed second derivatives of a smooth state function are equal. For $\energy{U}(\thermal{S},\mechanical{V})$,

$$
\frac{\partial^2\energy{U}}{\partial\mechanical{V}\,\partial\thermal{S}}
=\frac{\partial^2\energy{U}}{\partial\thermal{S}\,\partial\mechanical{V}}.
$$

Insert the first derivatives $\thermal{T}$ and $-\mechanical{P}$ from the previous section. The result is a Maxwell relation:

$$
\left(\frac{\partial\thermal{T}}{\partial\mechanical{V}}\right)_S=-\left(\frac{\partial\mechanical{P}}{\partial\thermal{S}}\right)_V.
$$

The same step applied to $\energy{H}(\thermal{S},\mechanical{P})$ gives $(\partial\thermal{T}/\partial\mechanical{P})_S=(\partial\mechanical{V}/\partial\thermal{S})_P$. For the full set, see [[01.06 Maxwell Relations]].

##### Isothermal and adiabatic compression

The [[#Isothermal compression|isothermal compression]] above from $\mechanical{V}_0$ to $\mechanical{V}_0/2$ gave

$$
\energy{W}_{\mathrm{iso}}=n\thermal{R}\thermal{T}\ln 2,\qquad
\Delta\energy{U}=0,\qquad
\thermal{Q}=-n\thermal{R}\thermal{T}\ln 2.
$$

Now compress the same gas to the same final volume reversibly and adiabatically. No heat flows, so $\thermal{Q}=0$ and $\Delta\thermal{S}_{\mathrm{univ}}=0$. All the work stays in the gas as internal energy, so the gas becomes hotter. The temperature then changes along the path:

$$
\Delta\energy{U}=\energy{W}_{\mathrm{ad}}=-\int_{\mechanical{V}_0}^{\mechanical{V}_0/2}
\mechanical{P}(\thermal{T},\mechanical{V})\,d\mechanical{V}
=-n\thermal{R}\int_{\mechanical{V}_0}^{\mechanical{V}_0/2}
\frac{\thermal{T}(\mechanical{V})}{\mechanical{V}}\,d\mechanical{V}.
$$

To do this integral, you need $\thermal{T}(\mechanical{V})$ on the adiabat. Use the first law on a reversible adiabatic path with fixed $n$:

$$
d\energy{U}=-\mechanical{P}\,d\mechanical{V}
=\frac32n\thermal{R}\,d\thermal{T}.
$$

Substitute $\mechanical{P}=n\thermal{R}\thermal{T}/\mechanical{V}$ and separate the variables:

$$
\frac32\frac{d\thermal{T}}{\thermal{T}}=-\frac{d\mechanical{V}}{\mechanical{V}},
\qquad
\frac32\int_{\thermal{T}_0}^{\thermal{T}}\frac{d\thermal{T}'}{\thermal{T}'}
=-\int_{\mechanical{V}_0}^{\mechanical{V}}\frac{d\mechanical{V}'}{\mechanical{V}'}.
$$

Combine the logarithms with $a\ln b=\ln b^a$:

$$
\frac32\ln\left(\frac{\thermal{T}}{\thermal{T}_0}\right)+\ln\left(\frac{\mechanical{V}}{\mechanical{V}_0}\right)
=\ln\left[\left(\frac{\thermal{T}}{\thermal{T}_0}\right)^{3/2}
\frac{\mechanical{V}}{\mechanical{V}_0}\right]=0.
$$

Take the exponential. The result is $\thermal{T}^{3/2}\mechanical{V}=\thermal{T}_0^{3/2}\mechanical{V}_0$, or

$$
\thermal{T}(\mechanical{V})=\thermal{T}_0\left(\frac{\mechanical{V}_0}{\mechanical{V}}\right)^{2/3}.
$$

![[Kyle Kabasares - Thermodynamics and Statistical Mechanics - Temperature along a monatomic ideal gas adiabat.png|**Fig. 4** Temperature decreases as the volume increases along a reversible adiabat and equals the initial temperature at the initial volume.]]

Put this temperature into the ideal gas law to get the pressure along the adiabat:

$$
\begin{aligned}
\mechanical{P}(\mechanical{V})
&=\frac{n\thermal{R}\thermal{T}_0}{\mechanical{V}}
\left(\frac{\mechanical{V}_0}{\mechanical{V}}\right)^{2/3}\\
&=\frac{n\thermal{R}\thermal{T}_0}{\mechanical{V}_0}
\left(\frac{\mechanical{V}_0}{\mechanical{V}}\right)^{5/3}
=\mechanical{P}_0\left(\frac{\mechanical{V}_0}{\mechanical{V}}\right)^{5/3}.
\end{aligned}
$$

The pressure rises faster than on the isotherm, $\mechanical{P}\propto\mechanical{V}^{-1}$, because the temperature also rises. Now integrate with the dimensionless variable $\xi=\mechanical{V}/\mechanical{V}_0$ and the power rule $\int \xi^\alpha\,d\xi=\xi^{\alpha+1}/(\alpha+1)+C$ for $\alpha\ne-1$:

$$
\begin{aligned}
\energy{W}_{\mathrm{ad}}
&=-\mechanical{P}_0\int_{\mechanical{V}_0}^{\mechanical{V}_0/2}
\left(\frac{\mechanical{V}_0}{\mechanical{V}}\right)^{5/3}d\mechanical{V}\\
&=-\mechanical{P}_0\mechanical{V}_0\int_1^{1/2}\xi^{-5/3}\,d\xi\\
&=\frac32\mechanical{P}_0\mechanical{V}_0\left[(1/2)^{-2/3}-1\right]
=\frac32\mechanical{P}_0\mechanical{V}_0(2^{2/3}-1).
\end{aligned}
$$

Because $\mechanical{P}_0\mechanical{V}_0=n\thermal{R}\thermal{T}_0$,

$$
\Delta\energy{U}
=\frac32n\thermal{R}\thermal{T}_0(2^{2/3}-1)
=\energy{U}_{\mathrm f}-\energy{U}_0
=\frac32n\thermal{R}(\thermal{T}_{\mathrm f}-\thermal{T}_0).
$$

This energy balance gives the final temperature $\thermal{T}_{\mathrm f}=2^{2/3}\thermal{T}_0\approx1.59\,\thermal{T}_0$. As a check, $\thermal{T}_{\mathrm f}^{3/2}(\mechanical{V}_0/2)=2\thermal{T}_0^{3/2}\mechanical{V}_0/2=\thermal{T}_0^{3/2}\mechanical{V}_0$, which agrees with the adiabat relation.

**Comparison.** With $\thermal{T}=\thermal{T}_0$ on the isotherm, both works are multiples of $\mechanical{P}_0\mechanical{V}_0$:

$$
\energy{W}_{\mathrm{iso}}=\ln2\,\mechanical{P}_0\mechanical{V}_0\approx0.693\,\mechanical{P}_0\mechanical{V}_0,
\qquad
\energy{W}_{\mathrm{ad}}=\tfrac32(2^{2/3}-1)\,\mechanical{P}_0\mechanical{V}_0\approx0.881\,\mechanical{P}_0\mechanical{V}_0.
$$

The work is the area under the curve in the $\mechanical{P}$–$\mechanical{V}$ diagram. The adiabat lies above the isotherm for $\mechanical{V}<\mechanical{V}_0$, so the adiabatic compression needs more work. On the isotherm, the gas gives its energy to the surroundings as heat. On the adiabat, the energy stays in the gas and raises its temperature and pressure.

```graph
bounds: [0.33, 3.65, 1.14, -0.42]
height: 460
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: polygon, def: [[0.5, 0], [0.5, 2], [0.525, 1.9048], [0.55, 1.8182], [0.575, 1.7391], [0.6, 1.6667], [0.625, 1.6], [0.65, 1.5385], [0.675, 1.4815], [0.7, 1.4286], [0.725, 1.3793], [0.75, 1.3333], [0.775, 1.2903], [0.8, 1.25], [0.825, 1.2121], [0.85, 1.1765], [0.875, 1.1429], [0.9, 1.1111], [0.925, 1.0811], [0.95, 1.0526], [0.975, 1.0256], [1, 1], [1, 0]], att: {fillColor: '#1f4e8c', fillOpacity: 0.22, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[0.5, 3.1748], [0.525, 2.9269], [0.55, 2.7085], [0.575, 2.5151], [0.6, 2.3429], [0.625, 2.1888], [0.65, 2.0503], [0.675, 1.9253], [0.7, 1.812], [0.725, 1.7091], [0.75, 1.6152], [0.775, 1.5293], [0.8, 1.4505], [0.825, 1.378], [0.85, 1.3111], [0.875, 1.2493], [0.9, 1.192], [0.925, 1.1388], [0.95, 1.0892], [0.975, 1.0431], [1, 1], [0.975, 1.0256], [0.95, 1.0526], [0.925, 1.0811], [0.9, 1.1111], [0.875, 1.1429], [0.85, 1.1765], [0.825, 1.2121], [0.8, 1.25], [0.775, 1.2903], [0.75, 1.3333], [0.725, 1.3793], [0.7, 1.4286], [0.675, 1.4815], [0.65, 1.5385], [0.625, 1.6], [0.6, 1.6667], [0.575, 1.7391], [0.55, 1.8182], [0.525, 1.9048], [0.5, 2]], att: {fillColor: '#b22222', fillOpacity: 0.25, borders: {strokeWidth: 0}, vertices: {visible: false}, fixed: true}},
  {type: line, def: [[0.42, 0], [1.11, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: line, def: [[0.42, 0], [0.42, 3.5]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#4b5563', strokeWidth: 1.5}},
  {type: functiongraph, def: [f:1/x, 0.46, 1.06], att: {strokeColor: '#1f4e8c', strokeWidth: 2.5, dash: 2}},
  {type: functiongraph, def: [f:x**(-5/3), 0.475, 1.06], att: {strokeColor: '#b22222', strokeWidth: 2.5, dash: 2}},
  {type: functiongraph, def: [f:1/x, 0.5, 1], att: {strokeColor: '#1f4e8c', strokeWidth: 3}},
  {type: functiongraph, def: [f:x**(-5/3), 0.5, 1], att: {strokeColor: '#b22222', strokeWidth: 3}},
  {type: point, def: [1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#ffffff', strokeColor: '#444444'}},
  {type: point, def: [0.5, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#1f4e8c', strokeColor: '#1f4e8c'}},
  {type: point, def: [0.5, 3.1748], att: {size: 4, fixed: true, withLabel: false, fillColor: '#b22222', strokeColor: '#b22222'}},
  {type: text, def: [1.01, 1.2, 'start (1, 1)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [0.6, 2.75, 'adiabat (V₀/V)⁵ᐟ³'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: text, def: [0.53, 1.35, 'isotherm V₀/V'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [0.75, 0.62, 'W(iso) = ln 2 · P₀V₀ ≈ 0.693 P₀V₀'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [0.75, 0.32, '(blue area)'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle', strokeColor: '#1f4e8c'}},
  {type: text, def: [0.78, 2.25, 'red area: W(ad) − W(iso) ≈ 0.188 P₀V₀'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#b22222'}},
  {type: line, def: [[0.8, 2.12], [0.67, 1.72]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#b22222', strokeWidth: 1.5}},
  {type: text, def: [0.5, -0.17, '0.5'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.75, -0.17, '0.75'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1, -0.17, '1'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.405, 1, '1'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.405, 2, '2'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.405, 3, '3'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.78, -0.33, 'Volume V/V₀'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.47, 3.45, 'Pressure P/P₀'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 5** Isotherm $\mechanical{P}/\mechanical{P}_0=\mechanical{V}_0/\mechanical{V}$ (blue) and adiabat $\mechanical{P}/\mechanical{P}_0=(\mechanical{V}_0/\mechanical{V})^{5/3}$ (red) of a monatomic ideal gas from $\mechanical{V}_0$ to $\mechanical{V}_0/2$. The blue area is the isothermal work $\ln2\,\mechanical{P}_0\mechanical{V}_0$. The blue and red areas together are the adiabatic work $0.881\,\mechanical{P}_0\mechanical{V}_0$.

```manim
const { Axes, Dot, Line, Polygon, Text, ValueTracker, Create, FadeIn, linear } = manim;

// Monatomic ideal gas, quasistatic compression from V0 to V0/2. Units: V/V0, P/P0, T/T0.
const ax = new Axes({ xRange: [0, 1.1, 0.25], yRange: [0, 3.5, 1], xLength: 5.6, yLength: 5, tips: false }).shift([3.2, -0.6, 0]);
const isoCurve = ax.plot((x) => 1 / x, { xRange: [0.5, 1], color: '#58c4dd', strokeWidth: 4 });
const adCurve = ax.plot((x) => x ** (-5 / 3), { xRange: [0.5, 1], color: '#fc6255', strokeWidth: 4 });
const xLab = new Text({ text: 'V/V0', fontSize: 24, color: '#dddddd' }).moveTo(ax.c2p(1.0, -0.45));
const yLab = new Text({ text: 'P/P0', fontSize: 24, color: '#dddddd' }).moveTo(ax.c2p(0.18, 3.4));

// Cylinder: the gas length is proportional to V.
const xL = -6.4, L0 = 4.2, yB = -1.8, yT = -0.2;
const walls = [
  new Line({ start: [xL, yT, 0], end: [xL + L0 + 0.6, yT, 0], color: '#cccccc', strokeWidth: 3 }),
  new Line({ start: [xL, yB, 0], end: [xL + L0 + 0.6, yB, 0], color: '#cccccc', strokeWidth: 3 }),
  new Line({ start: [xL, yB, 0], end: [xL, yT, 0], color: '#cccccc', strokeWidth: 3 }),
];
const v = new ValueTracker(1);
let mode = 'iso';
const P = (x) => (mode === 'iso' ? 1 / x : x ** (-5 / 3));
const T = (x) => (mode === 'iso' ? 1 : x ** (-2 / 3));
const gasColor = () => (mode === 'iso' ? '#58c4dd' : '#fc6255');
const gas = () => {
  const xp = xL + L0 * v.getValue();
  return new Polygon({ vertices: [[xL, yB, 0], [xp, yB, 0], [xp, yT, 0], [xL, yT, 0]], color: gasColor(), fillOpacity: 0.15 + 0.25 * (T(v.getValue()) - 1), strokeWidth: 0 });
};
const piston = () => {
  const xp = xL + L0 * v.getValue();
  return new Polygon({ vertices: [[xp, yB, 0], [xp + 0.25, yB, 0], [xp + 0.25, yT, 0], [xp, yT, 0]], color: '#bbbbbb', fillOpacity: 0.9, strokeWidth: 1 });
};
const gasM = gas();
const pistonM = piston();
gasM.addUpdater((m) => m.become(gas()));
pistonM.addUpdater((m) => m.become(piston()));

let readout = [];
const showReadout = () => {
  const x = v.getValue();
  if (readout.length) scene.remove(...readout);
  readout = [
    new Text({ text: 'V/V0 = ' + x.toFixed(2), fontSize: 26, color: '#ffffff' }).moveTo([-4.4, 2.0, 0]),
    new Text({ text: 'P/P0 = ' + P(x).toFixed(2), fontSize: 26, color: '#ffffff' }).moveTo([-4.4, 1.5, 0]),
    new Text({ text: 'T/T0 = ' + T(x).toFixed(2), fontSize: 26, color: gasColor() }).moveTo([-4.4, 1.0, 0]),
  ];
  scene.add(...readout);
};
const dot = new Dot({ point: ax.c2p(1, 1), color: '#ffffff', radius: 0.09 });
dot.addUpdater((m) => { m.moveTo(ax.c2p(v.getValue(), P(v.getValue()))); showReadout(); });

const title1 = new Text({ text: 'Isothermal: heat leaves, T constant', fontSize: 26, color: '#58c4dd' }).moveTo([-3.6, 3.2, 0]);
const ticks = [[0.5, -0.25, '0.5'], [1, -0.25, '1'], [-0.08, 1, '1'], [-0.08, 2, '2'], [-0.08, 3, '3']].map(([x, y, s]) => new Text({ text: s, fontSize: 22, color: '#bbbbbb' }).moveTo(ax.c2p(x, y)));
await scene.play(new Create(ax), new FadeIn(xLab), new FadeIn(yLab), ...ticks.map((m) => new FadeIn(m)), ...walls.map((w) => new Create(w)));
await scene.play(new Create(isoCurve), new Create(adCurve));
scene.add(gasM, pistonM, dot);
await scene.play(new FadeIn(title1));
await scene.play(v.animateTo(0.5, { duration: 4, rateFunc: linear }));
const wIso = new Text({ text: 'W(iso) = 0.693 P0V0', fontSize: 24, color: '#58c4dd' }).moveTo([-4.4, -2.6, 0]);
await scene.play(new FadeIn(wIso));
await scene.wait(1);

dot.clearUpdaters();
showReadout();
const endIso = new Dot({ point: ax.c2p(0.5, 2), color: '#58c4dd', radius: 0.08 });
scene.add(endIso);
mode = 'ad';
v.setValue(1);
dot.addUpdater((m) => { m.moveTo(ax.c2p(v.getValue(), P(v.getValue()))); showReadout(); });
scene.remove(title1);
const title2 = new Text({ text: 'Adiabatic: Q = 0, T rises', fontSize: 26, color: '#fc6255' }).moveTo([-3.6, 3.2, 0]);
await scene.play(new FadeIn(title2));
await scene.play(v.animateTo(0.5, { duration: 4, rateFunc: linear }));
dot.clearUpdaters();
showReadout();
gasM.clearUpdaters();
pistonM.clearUpdaters();
gasM.become(gas());
pistonM.become(piston());
const wAd = new Text({ text: 'W(ad) = 0.881 P0V0', fontSize: 24, color: '#fc6255' }).moveTo([-4.4, -3.1, 0]);
await scene.play(new FadeIn(wAd));
await scene.wait(1.5);
```

**Fig. 6** A piston compresses the gas slowly from $\mechanical{V}_0$ to $\mechanical{V}_0/2$. The state point first follows the isotherm (blue), where the temperature stays constant. It then follows the adiabat (red), where $\thermal{T}$ rises to $2^{2/3}\thermal{T}_0$ and the pressure ends higher.

##### The central problem of thermodynamics

The central problem is this: a closed composite system is at equilibrium under an internal constraint. Remove the constraint. What is the new equilibrium state?

Take two subsystems with parameters $(\energy{U}_1,\mechanical{V}_1,N_1)$ and $(\energy{U}_2,\mechanical{V}_2,N_2)$. A partition constrains the initial state. After you remove the partition, the combined system passes through nonequilibrium states and reaches a new equilibrium with the combined parameters $(\energy{U},\mechanical{V},N)$. The postulates below give the rule that selects this new state.

##### Postulates of thermodynamics

Four postulates replace the laws as the logical base of equilibrium thermodynamics. They follow Callen's formulation.

##### Postulate I

Equilibrium states exist. For a simple system, the extensive parameters $\energy{U},\mechanical{V},N_1,\ldots,N_r$ characterize each equilibrium state uniquely.

##### Postulate II

There is a real-valued state function $\thermal{S}(\energy{U},\mechanical{V},N_1,\ldots,N_r)$, the entropy. In equilibrium, the unconstrained internal parameters take the values that make the entropy a maximum, subject to the imposed constraints. As a picture, think of the entropy as a peaked surface over two parameters, and of a constraint as a line of fixed $y$ on that surface. The equilibrium is the highest point on the permitted line.

For processes at fixed $\thermal{T}$ and $\mechanical{P}$, the Gibbs free energy $\energy{G}=\energy{H}-\thermal{T}\thermal{S}$ is more convenient. Informally, it is the energy that is left “after taxes”. At constant temperature, $\Delta\energy{G}=\Delta\energy{H}-\thermal{T}\Delta\thermal{S}$. At fixed $\thermal{T}$ and $\mechanical{P}$, a spontaneous process has $\Delta\energy{G}_{\mathrm{sys}}<0$. This is equal to the entropy statement $\Delta\thermal{S}_{\mathrm{univ}}=-\Delta\energy{G}_{\mathrm{sys}}/\thermal{T}>0$, which is the [[#Second law of thermodynamics|second law]] for the system and its surroundings together.

##### Postulate III

The entropy of a composite system is the sum of the entropies of its parts. The entropy is continuous and differentiable, and it increases monotonically with energy at fixed volume and composition. Its energy derivative is the inverse temperature:

$$
\left(\frac{\partial\thermal{S}}{\partial\energy{U}}\right)_{V,N}
=\frac{1}{\thermal{T}}>0.
$$

A function is homogeneous of degree $n$ if $f(\lambda x,\lambda y,\lambda z)=\lambda^n f(x,y,z)$. Additivity makes the entropy homogeneous of degree one in the extensive parameters:

$$
\thermal{S}(\lambda\energy{U},\lambda\mechanical{V},\lambda N)
=\lambda\thermal{S}(\energy{U},\mechanical{V},N).
$$

This property leads to Euler's relation. Because the entropy increases with energy, you can invert the fundamental relation $\thermal{S}(\energy{U},\mechanical{V},N)$ in the **entropy representation** to $\energy{U}(\thermal{S},\mechanical{V},N)$ in the **energy representation**.

Choose $\lambda=1/N$ to get the entropy per unit amount:

$$
\thermal{S}\left(\frac{\energy{U}}{N},\frac{\mechanical{V}}{N},1\right)
=\frac{\thermal{S}(\energy{U},\mechanical{V},N)}{N}.
$$

Define the lowercase quantities $\energy{u}=\energy{U}/N$, $\mechanical{v}=\mechanical{V}/N$, and $\thermal{s}=\thermal{S}/N$. They are per-particle quantities if $N$ counts particles, and molar quantities if $N$ is in moles. The scaled relation is $\thermal{S}(\energy{u},\mechanical{v},1)=\thermal{s}(\energy{u},\mechanical{v})$, so $\thermal{S}=N\thermal{s}$.

##### Postulate IV

The entropy is zero in a state for which

$$
\left(\frac{\partial\energy{U}}{\partial\thermal{S}}\right)_{V,N}=\thermal{T}=0.
$$

In a plot of $\energy{U}$ against $\thermal{S}$, the curve starts at zero entropy with a horizontal tangent, because its slope is $\thermal{T}=0$ there.

## Source

Kyle Kabasares, *Thermodynamics and Statistical Mechanics (Chem 232A - Physics 214A, UC Irvine 2018)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec F}$ | $\unit{N}$ | Force | Net force in the classical equation of motion. |
| $\mechanical{m}$ | $\unit{kg}$ | Mass | Inertial mass of a particle or of the lifted object. |
| $\mechanical{\vec a}$ | $\unit{m\,s^{-2}}$ | Acceleration | Time rate of change of velocity. |
| $\energy{\hbar}$ | $\unit{J\,s}$ | Reduced Planck constant | Planck constant divided by $2\pi$. |
| $\psi$ | — | Wavefunction | Quantum state amplitude with units that depend on the representation. |
| $\energy{\hat H}$ | $\unit{J}$ | Hamiltonian | Energy operator that determines quantum time evolution. |
| $t$ | $\unit{s}$ | Time | Time coordinate for the dynamics. |
| $N$ | 1 | Particle count | Number of atoms or molecules. |
| $\energy{E}_k$ | $\unit{J}$ | Kinetic energy | Total kinetic energy of the particles. |
| $P(\energy{E}_k)$ | $\unit{J^{-1}}$ | Kinetic energy distribution | Probability density for the total kinetic energy. |
| $\energy{\sigma}$ | $\unit{J}$ | Kinetic energy standard deviation | Width of the energy distribution. |
| $\thermal{k}_{\mathrm B}$ | $\unit{J\,K^{-1}}$ | Boltzmann constant | Relates absolute temperature to a microscopic energy scale. |
| $\thermal{T}$, $\thermal{T}_0$, $\thermal{T}_{\mathrm f}$ | $\unit{K}$ | Absolute temperature | Temperature of the system or reservoir, with initial and final values on the adiabat. |
| $\thermal{T}_h$, $\thermal{T}_c$ | $\unit{K}$ | Reservoir temperatures | Temperatures of the hot and cold reservoirs. |
| $\energy{U}$ | $\unit{J}$ | Internal energy | Total microscopic energy of the system. |
| $\dot{\energy{U}}$ | $\unit{J\,s^{-1}}$ | Internal energy rate | Rate of change of energy stored in a system. |
| $\thermal{S}$ | $\unit{J\,K^{-1}}$ | Entropy | State function whose change along a reversible path is the integral of reversible heat divided by temperature. |
| $\dot{\thermal{S}}$ | $\unit{J\,K^{-1}\,s^{-1}}$ | Entropy production rate | Rate of change of the entropy of the Earth or of the universe. |
| $\thermal{Q}$, $\thermal{Q}_{\mathrm{rev}}$ | $\unit{J}$ | Heat | Energy transferred by heating, with the subscript for a reversible path. |
| $\energy{W}$, $\energy{W}_{\mathrm{iso}}$, $\energy{W}_{\mathrm{ad}}$ | $\unit{J}$ | Work | Energy transferred by work, positive when done on the system, for the isothermal and adiabatic paths. |
| $\energy{G}$ | $\unit{J}$ | Gibbs free energy | Thermodynamic potential whose change gives the spontaneous direction at fixed temperature and pressure. |
| $\energy{H}$ | $\unit{J}$ | Enthalpy | Internal energy plus the pressure–volume product. |
| $\mechanical{\vec r}$ | $\unit{m}$ | Position | Spatial position on a particle trajectory. |
| $\mechanical{\vec p}$ | $\unit{kg\,m\,s^{-1}}$ | Momentum | Particle momentum, which changes sign under time reversal. |
| $\mechanical{V}$, $\mechanical{V}_0$ | $\unit{m^3}$ | Volume | Volume of a simple system, with the initial volume $\mechanical{V}_0$. |
| $N_A$, $N_B$ | 1 | Species populations | Numbers of particles of the two chemical species. |
| $\mechanical{x}$, $\mechanical{h}$ | $\unit{m}$ | Position and height | Coordinate along the displacement and height reached in the lifting example. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | Magnitude of the local acceleration due to gravity. |
| $\mechanical{F}$, $\mechanical{F}_{\mathrm{int}}$, $\mechanical{F}_{\mathrm{ext}}$ | $\unit{N}$ | Forces | Force exerted by the system, and forces on the piston from the gas and from the external load. |
| $\mechanical{A}$ | $\unit{m^2}$ | Piston area | Area over which the gas pressure acts. |
| $\mechanical{P}$, $\mechanical{P}_0$, $\mechanical{P}_{\mathrm{int}}$, $\mechanical{P}_{\mathrm{ext}}$ | $\unit{Pa}$ | Pressure | Force per unit area, including the initial pressure and the internal and external pressure at the piston. |
| $n$ | $\unit{mol}$ | Amount of substance | Number of moles in the gas. |
| $\thermal{R}$ | $\unit{J\,mol^{-1}\,K^{-1}}$ | Molar gas constant | Proportionality constant in the ideal gas law. |
| $\thermal{C}_V$ | $\unit{J\,K^{-1}}$ | Heat capacity at constant volume | Temperature derivative of internal energy at fixed volume and composition. |
| $\Omega$ | 1 | Multiplicity | Number of microstates compatible with the macrostate. |
| $\xi$ | 1 | Reduced volume | Volume divided by the initial volume, $\mechanical{V}/\mechanical{V}_0$. |
| $\energy{u}$ | $\unit{J}$ per particle or $\unit{J\,mol^{-1}}$ | Internal energy per unit amount | Internal energy divided by the particle count or mole amount. |
| $\mechanical{v}$ | $\unit{m^3}$ per particle or $\unit{m^3\,mol^{-1}}$ | Volume per unit amount | Volume divided by the particle count or mole amount. |
| $\thermal{s}$ | $\unit{J\,K^{-1}}$ per particle or $\unit{J\,K^{-1}\,mol^{-1}}$ | Entropy per unit amount | Entropy divided by the particle count or mole amount. |

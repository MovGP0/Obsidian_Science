---
title: "Electric potential, capacitors, and Kirchhoff calculations"
---

> [!TLDR]
> Electric potential is potential energy per unit charge, and the field points downhill in potential. The note applies this to capacitors, dielectrics, Kirchhoff's rules, and the exponential charging and discharging of an RC circuit.

## Worked lecture material

The lecture starts with a short question: how do you show that a quantity oscillates? The mathematical test is

$$
\frac{\mathrm{d}^2 f}{\mathrm{d}x^2}=-\signal{\omega}^2 f,
$$

where $\signal{\omega}^2>0$ is a constant. Its solutions are $f=a\cos(\signal{\omega}x)+b\sin(\signal{\omega}x)$, so $f$ repeats with period $2\pi/\signal{\omega}$ in the variable $x$. The variable can be time, an angle $\theta$, or another coordinate. The physical test starts at a stable equilibrium: a small displacement causes a restoring effect that is proportional to the displacement, and this gives the equation above.

##### Electric potential

With the reference at infinity,

$$
\Delta\energy{U}=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}},
\qquad
\electric{V}=\frac{\electric{k}\electric{q}}{\mechanical{r}}.
$$

Electric potential is $\electric{V}=\energy{U}_{\mathrm{source}}/\electric{q}$, measured in volts. A charge moving through a potential difference changes its potential energy by $\Delta\energy{U}=\electric{q}\,\Delta\electric{V}$. To integrate over a distribution, express $\mathrm{d}\electric{q}$ in terms of a line, area, or volume element.

The electric field points from high potential to low potential. A positive charge that starts at rest moves toward lower potential and loses potential energy.

> [!note]
> The electric force on a negative charge is opposite the field, so a negative charge moves toward higher potential. Its potential energy $\electric{q}\electric{V}$ still decreases, because $\electric{q}<0$.

##### Potential on the axis of a charged disk

This is a short version of the derivation. The full derivation, with the field and the limiting cases, is in [[Electric potential on the axis of a charged disk]].

The disk of radius $\mechanical{R}$ with total charge $\electric{Q}$. Point P is at axial coordinate $\mechanical{z}$. A ring of radius $\mechanical{r}$ and thickness $\mathrm{d}\mechanical{r}$ has area $2\pi\mechanical{r}\,\mathrm{d}\mechanical{r}$. Its distance to P is $\sqrt{\mechanical{r}^2+\mechanical{z}^2}$.

$$
\electric{\eta}=\frac{\electric{Q}}{\pi\mechanical{R}^2}
=\frac{\mathrm{d}\electric{q}}{2\pi\mechanical{r}\,\mathrm{d}\mechanical{r}},
\qquad
\mathrm{d}\electric{q}=\frac{2\electric{Q}}{\mechanical{R}^2}
 \mechanical{r}\,\mathrm{d}\mechanical{r}.
$$

$$
\electric{V}=\int\mathrm{d}\electric{V}
=\frac{2\electric{k}\electric{Q}}{\mechanical{R}^2}
 \int_0^{\mechanical{R}}
 \frac{\mechanical{r}\,\mathrm{d}\mechanical{r}}
      {\sqrt{\mechanical{r}^2+\mechanical{z}^2}}.
$$

Use substitution to obtain

$$
\boxed{\electric{V}=\frac{2\electric{k}\electric{Q}}{\mechanical{R}^2}
\left(\sqrt{\mechanical{R}^2+\mechanical{z}^2}-|\mechanical{z}|\right)}.
$$

Two limits check the result. Far from the disk, $|\mechanical{z}|\gg\mechanical{R}$, the bracket is about $\mechanical{R}^2/(2|\mechanical{z}|)$ and $\electric{V}\to\electric{k}\electric{Q}/|\mechanical{z}|$, the point-charge potential. At the center, $\mechanical{z}=0$, the potential is finite: $\electric{V}=2\electric{k}\electric{Q}/\mechanical{R}$.

For a point charge, $\electric{E}=\electric{k}\electric{q}/\mechanical{r}^2$ and its radial antiderivative is $-\electric{k}\electric{q}/\mechanical{r}$. This expression is singular at $\mechanical{r}=0$, so a potential integral must not cross the charge.

If points $a$ and $b$ are on the same equipotential, $\Delta\electric{V}_{ab}=0$. The notes conclude that $\Delta\electric{V}_{bc}=\Delta\electric{V}_{ac}$ because $\electric{V}_a=\electric{V}_b$. When the final potential is lower than the initial potential, the change is negative.

##### Field and potential

The electric field is perpendicular to equipotentials and points in the direction of steepest decrease of potential. Think of the potential as a landscape: a positive test charge rolls downhill. In the point-charge potential of [[#Electric potential|the section on Electric potential]], positive charges give hills and negative charges give wells.

In one dimension, $\electric{E}_x=-\mathrm{d}\electric{V}/\mathrm{d}\mechanical{x}$. The derivative gives the steepness, and the minus sign makes the field point downhill. In three dimensions,

$$
\begin{aligned}
\electric{\vec E}&=\electric{E}_x\hat{\imath}
 +\electric{E}_y\hat{\jmath}+\electric{E}_z\hat{k},\\
\electric{E}_x&=-\frac{\partial\electric{V}(\mechanical{x},\mechanical{y},\mechanical{z})}{\partial\mechanical{x}},\\
\electric{E}_y&=-\frac{\partial\electric{V}(\mechanical{x},\mechanical{y},\mechanical{z})}{\partial\mechanical{y}},\\
\nabla&=\hat{\imath}\frac{\partial}{\partial\mechanical{x}}
       +\hat{\jmath}\frac{\partial}{\partial\mechanical{y}}
       +\hat{k}\frac{\partial}{\partial\mechanical{z}},\\
\electric{\vec E}&=-\nabla\electric{V}.
\end{aligned}
$$

Hold the other two coordinates constant in each partial derivative.

The worked line-integral example uses $\electric{\vec E}=(500\mechanical{x}\mechanical{y}^2\hat{\imath}+30\hat{\jmath})\,\unit{V\,m^{-1}}$. The displacement element is $\mathrm{d}\mechanical{\vec s}=\mathrm{d}\mechanical{x}\,\hat{\imath}+\mathrm{d}\mechanical{y}\,\hat{\jmath}+\mathrm{d}\mechanical{z}\,\hat{k}$, so $\mathrm{d}\electric{V}=-\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec s}=-500\mechanical{x}\mechanical{y}^2\,\mathrm{d}\mechanical{x}-30\,\mathrm{d}\mechanical{y}$. This field has $\nabla\times\electric{\vec E}=-1000\mechanical{x}\mechanical{y}\,\hat{k}\neq0$. Thus it is not an electrostatic field, and $\Delta\electric{V}$ depends on the path. The final line treats $\mechanical{y}$ as fixed during the $x$ integral. For the path that first goes from $x_i$ to $x_f$ at $\mechanical{y}=y_i$ and then from $y_i$ to $y_f$ at fixed $\mechanical{x}$,

$$
\Delta\electric{V}
=-500y_i^2\int_{x_i}^{x_f}\mechanical{x}\,\mathrm{d}\mechanical{x}
-30\int_{y_i}^{y_f}\mathrm{d}\mechanical{y}.
$$

The minus sign comes from $\electric{\vec E}=-\nabla\electric{V}$. An additive constant in $\electric{V}$ cancels in $\Delta\electric{V}=\electric{V}(x_f)-\electric{V}(x_i)$.

##### Charge separation and a parallel-plate capacitor

Connect two separate plates to a source. The source moves charge from one plate to the other. The left plate is at zero potential and the right is at $+\electric{V}$. The electric field points left, from the positive plate to the negative plate. A plate and its connected source terminal are at the same potential.

For a displacement along the uniform field between the plates,

$$
\Delta\electric{V}
=-\int\electric{E}_x\,\mathrm{d}\mechanical{x}
=-\electric{E}_x\Delta\mechanical{x}
=-\frac{\electric{Q}}{\mechanical{A}\electric{\varepsilon}_0}\mechanical{d},
$$

where $\mechanical{d}$ is the plate separation. Capacitance is defined as a positive quantity, so it uses the magnitude of the voltage.

$$
\circuit{C}=\frac{\electric{Q}}{|\Delta\electric{V}|},
\qquad
\circuit{C}=\frac{\electric{\varepsilon}_0\mechanical{A}}{\mechanical{d}}
\quad\text{for parallel plates}.
$$

Capacitance depends only on the size, shape, and arrangement of the conductors and on the material between them. It does not depend on the charge.

The potential difference at an intermediate charge $\electric{q}$ during charging is $\electric{q}/\circuit{C}$. The change in stored energy is

$$
\Delta\energy{U}
=\int_0^{\electric{Q}}\frac{\electric{q}}{\circuit{C}}\,\mathrm{d}\electric{q}
=\frac{\electric{Q}^2}{2\circuit{C}}
=\frac12\circuit{C}\electric{V}^2
=\frac12\electric{Q}\electric{V}.
$$

For the parallel-plate capacitor, use the voltage magnitude $\electric{V}=\electric{E}\mechanical{d}$.

$$
\Delta\energy{U}
=\frac12\frac{\electric{\varepsilon}_0\mechanical{A}}{\mechanical{d}}
     (\electric{E}\mechanical{d})^2
=\frac{\electric{\varepsilon}_0\electric{E}^2}{2}
     (\mechanical{A}\mechanical{d}).
$$

The last factor is the volume between the plates.

##### Dielectrics

A dielectric is a nonconducting material with dielectric constant $\electric{K}$ and permittivity $\electric{\varepsilon}=\electric{K}\electric{\varepsilon}_0$. Dry air breaks down at a field of about $3\times10^6\,\unit{V\,m^{-1}}$. Above this field, free electrons gain enough energy to ionize air molecules, and the air conducts. Good dielectric materials can withstand a stronger field before they break down, so they also raise the maximum voltage of a capacitor.

##### Molecular view

1. Connect an empty capacitor to a battery for a long time.
2. Disconnect the battery.
3. Insert a dielectric between the plates.
4. Determine whether the field changes.

The free plate charge stays constant after disconnection, because the charge has no path to leave. The field in the capacitor becomes smaller. Take the positive plate on the right, so the field points left. The molecules align their dipole moments with the field (to the left). This puts positive bound charge on the left dielectric face, next to the negative plate, and negative bound charge on the right face, next to the positive plate.

The field of the free charge alone is $\electric{E}_0=\electric{\eta}/\electric{\varepsilon}_0$. The bound surface charge makes its field in the same way as free charge in vacuum, so $\electric{E}_{\mathrm{induced}}=\electric{\eta}_{\mathrm{induced}}/\electric{\varepsilon}_0$. The field $\electric{\vec E}_0$ points left and $\electric{\vec E}_{\mathrm{induced}}$ points right, so the bound charge partly cancels the field.

$$
\electric{\vec E}_{\mathrm{net}}
=\electric{\vec E}_0+\electric{\vec E}_{\mathrm{induced}}.
$$

The notes use the capacitor energy in the form

$$
\energy{U}=\tfrac12\circuit{C}\electric{V}^2
=\tfrac12\circuit{C}(\electric{E}\mechanical{d})^2.
$$

Before insertion, $\energy{U}_0=\tfrac12\circuit{C}_0\electric{E}_0^2\mechanical{d}^2$. After insertion, $\energy{U}_{\mathrm{now}}=\tfrac12\circuit{C}\electric{E}_{\mathrm{net}}^2\mechanical{d}^2$, with $\circuit{C}=\electric{K}\circuit{C}_0$ and $\electric{E}_{\mathrm{net}}=\electric{E}_0/\electric{K}$. Thus $\energy{U}_{\mathrm{now}}=\energy{U}_0/\electric{K}$. The same result follows from $\energy{U}=\electric{Q}^2/(2\circuit{C})$ at constant $\electric{Q}$. The stored energy decreases because the field pulls the dielectric into the gap and does work on it.

##### Capacitors in series and parallel

In a series connection, $\circuit{C}_1$ and $\circuit{C}_2$ are in one loop with the battery. The inner plates form an isolated conductor with zero net charge, so both capacitors carry equal charge magnitudes, $\electric{Q}_1=\electric{Q}_2=\electric{Q}$. The voltage differences add.

$$
\Delta\electric{V}_{\mathrm{bat}}
=\Delta\electric{V}_1+\Delta\electric{V}_2
=\frac{\electric{Q}_1}{\circuit{C}_1}+\frac{\electric{Q}_2}{\circuit{C}_2}
=\electric{Q}\left(\frac1{\circuit{C}_1}+\frac1{\circuit{C}_2}\right).
$$

$$
\frac1{\circuit{C}_{\mathrm{eq}}}
=\frac1{\circuit{C}_1}+\frac1{\circuit{C}_2}.
$$

The equivalent capacitor stores the same charge $\electric{Q}$ at the battery voltage, so $\Delta\electric{V}_{\mathrm{bat}}=\electric{Q}/\circuit{C}_{\mathrm{eq}}$. Comparison with the sum above gives the reciprocal rule. The equivalent capacitance is smaller than each individual capacitance.

For a parallel connection,

$$
\electric{Q}_{\mathrm{tot}}=\electric{Q}_1+\electric{Q}_2+\cdots,
\qquad
\circuit{C}_{\mathrm{eq}}=\circuit{C}_1+\circuit{C}_2+\cdots.
$$

Each parallel capacitor is connected across the same two nodes, so each has the battery voltage. The voltages do not add; the charges add.

##### Energy in two parallel capacitors. Example problem

Two capacitors are connected in parallel across a battery. Each is an air-gap capacitor with $\circuit{C}=\quantity{2}{\mu F}$, and the battery voltage is $\electric{V}=\quantity{12}{V}$.

$$
\electric{Q}=\electric{V}\circuit{C}
=(12\,\unit{V})(2\,\unit{\mu F})=\quantity{24}{\mu C}.
$$

For two such capacitors,

$$
\energy{U}=2\left(\tfrac12\circuit{C}\electric{V}^2\right)
=\circuit{C}\electric{V}^2=\quantity{288}{\mu J}.
$$

The problem also gives a dielectric constant $\electric{K}_E=\electric{\varepsilon}/\electric{\varepsilon}_0=2.50$, but the part shown in the lecture stops here. As an extension, suppose the dielectric fills one capacitor while the battery stays connected. Its capacitance becomes $\electric{K}_E\circuit{C}=\quantity{5}{\mu F}$ and its charge becomes $\quantity{60}{\mu C}$. The total energy becomes $\tfrac12(2+5)\,\unit{\mu F}\,(12\,\unit{V})^2=\quantity{504}{\mu J}$.

##### Electrostatic equilibrium and current

The equilibrium sketch shows excess charge on the conductor's surface and a dashed Gaussian surface inside it. The conductor model shows fixed ionic cores and valence electrons that can move.

The wire sketch marks high potential on the left and low potential on the right. The field and conventional current point right. Electrons drift left. The notes distinguish the microscopic picture from the macroscopic description of current.

##### Drift speed and current

The notes give an electron drift speed of order $10^{-2}\,\unit{mm\,s^{-1}}=10^{-5}\,\unit{m\,s^{-1}}$ through a wire. Conventional current is measured in amperes, with $1\,\unit{A}=1\,\unit{C\,s^{-1}}$.

The notes use $\electric{i}_e$ for the number of electrons crossing a section per second. If $N_e$ electrons occupy volume $\mechanical{V}$, the electron number density is $n_e=N_e/\mechanical{V}$.

$$
\electric{i}_e
=\frac{n_e\mechanical{V}}{\Delta t}
=\frac{n_e\mechanical{A}\Delta\mechanical{x}}{\Delta t}
=n_e\mechanical{A}\mechanical{v}_d.
$$

Electrons drift opposite the direction of conventional current. Conventional current follows positive charge flow, so $\electric{I}=\electric{Q}/\Delta t$ and $\electric{Q}=\electric{I}\Delta t$ for steady current.

##### Current density

$$
\electric{J}=n_e\electric{e}\mechanical{v}_d
=\electric{\sigma}\electric{E}
=\frac{\electric{I}}{\mechanical{A}}.
$$

These are scalar magnitudes in the notes. The three forms use the drift speed, the field and conductivity, or the current and cross-sectional area.

Current $\electric{I}$ is measured in amperes, or coulombs per second. The electron flow rate is labeled $\electric{i}_e$.

##### Macroscopic circuits

Circuit elements include wires, resistors, capacitors, batteries, and inductors. DC circuits in this note use the first four. Inductors matter mainly when currents change, as in AC circuits.

##### Ohm's law and power

A potential difference across a resistive element drives a current. For an ohmic material,

$$
\Delta\electric{V}=\electric{I}\circuit{R},
\qquad
\energy{P}=\electric{I}\electric{V}
=\electric{I}^2\circuit{R}
=\frac{\electric{V}^2}{\circuit{R}}.
$$

##### Adding resistors

$$
\circuit{R}_{\mathrm{eq}}=\circuit{R}_1+\circuit{R}_2+\circuit{R}_3+\cdots
\qquad\text{in series}.
$$

For parallel resistors, the reciprocals add:

$$
\frac{1}{\circuit{R}_{\mathrm{eq}}}=\frac{1}{\circuit{R}_1}+\frac{1}{\circuit{R}_2}+\frac{1}{\circuit{R}_3}+\cdots
\qquad\text{in parallel}.
$$

Resistors and capacitors follow opposite rules: series resistances add, but parallel capacitances add.

##### Kirchhoff's rules

Kirchhoff's two rules are enough to find every current in a DC network.

- Junction rule. $\sum\electric{I}=0$, with entering current positive and leaving current negative. This is conservation of charge.
- Loop rule. $\sum\Delta\electric{V}=0$. This is conservation of energy, with $\electric{q}\Delta\electric{V}=\Delta\energy{U}$.

Sign rule for the loop sum: crossing a resistor in the direction of its current gives a drop $-\electric{I}\circuit{R}$. Crossing a battery from its negative to its positive terminal gives a rise $+\electric{\mathcal{E}}$. For example, if a $\quantity{12}{V}$ source sets the top node at $\quantity{12}{V}$ and the bottom node at $\quantity{0}{V}$, the resistor drops along any return path add up to $\quantity{12}{V}$.

##### Kirchhoff's rules. Worked example

The circuit has two junctions, A and B, sources of $\quantity{12}{V}$ and $\quantity{15}{V}$, and three $\quantity{22}{\Omega}$ resistors. The indicated current $\electric{I}_1$ enters A from the left. Currents $\electric{I}_2$ and $\electric{I}_3$ leave A through the right branch and middle branch.

![[Kyle Kabasares - Electricity and Magnetism - Kirchhoff two-battery example.png|**Fig. 4** Two-battery Kirchhoff example with three branch currents and loop directions]]

$$
\electric{I}_1-\electric{I}_2-\electric{I}_3=0. \tag{1}
$$

The equation at B is the negative of equation (1). For the two interior loops,

$$
12\,\unit{V}-\electric{I}_3\circuit{R}-\electric{I}_1\circuit{R}=0, \tag{2}
$$

$$
\electric{I}_3\circuit{R}-15\,\unit{V}-\electric{I}_2\circuit{R}=0. \tag{3}
$$

The outer loop gives $12\,\unit{V}-15\,\unit{V}-\electric{I}_2\circuit{R}-\electric{I}_1\circuit{R}=0$. It is the sum of the two interior loop equations.

$$
\electric{I}_3=\electric{I}_1-\electric{I}_2,\qquad
\electric{I}_1=\frac{12\,\unit{V}-\electric{I}_3\circuit{R}}{\circuit{R}},\qquad
\electric{I}_2=\frac{\electric{I}_3\circuit{R}-15\,\unit{V}}{\circuit{R}}.
$$

$$
\electric{I}_3=\frac{27\,\unit{V}-2\electric{I}_3\circuit{R}}{\circuit{R}},
\qquad
3\electric{I}_3=\frac{27\,\unit{V}}{\circuit{R}},
\qquad
\electric{I}_3=\frac{9\,\unit{V}}{\circuit{R}}.
$$

With $\circuit{R}=\quantity{22}{\Omega}$, keep the exact ratios until the end:

$$
\electric{I}_3=\frac{9\,\unit{V}}{22\,\unit{\Omega}}\simeq\quantity{0.409}{A},
\qquad
\electric{I}_1=\frac{3\,\unit{V}}{22\,\unit{\Omega}}\simeq\quantity{0.136}{A},
\qquad
\electric{I}_2=-\frac{6\,\unit{V}}{22\,\unit{\Omega}}\simeq-0.273\,\unit{A}.
$$

Check the junction rule: $0.136-(-0.273)-0.409=0$. The negative sign of $\electric{I}_2$ means that this current flows opposite to the arrow in Fig. 4.

##### Discharging a capacitor

Initially $\electric{Q}_0=\electric{Q}_{\max}$ and $\Delta\electric{V}_0=\Delta\electric{V}_{\max}$. Closing the switch connects the charged capacitor across the resistor. The capacitor then drives current through the resistor until its charge is gone. Prediction: the current is largest at the start, because the capacitor voltage is largest then, and it decreases as the charge decreases.

$$
\Delta\electric{V}_C+\Delta\electric{V}_R=0,
\qquad
\frac{\electric{Q}}{\circuit{C}}=-\electric{I}\circuit{R}
=-\circuit{R}\frac{\mathrm{d}\electric{Q}}{\mathrm{d}t}.
$$

$$
-\int_0^t\frac{\mathrm{d}t'}{\circuit{C}\circuit{R}}
=\int_{\electric{Q}_{\max}}^{\electric{Q}(t)}\frac{\mathrm{d}\electric{Q}'}{\electric{Q}'},
\qquad
-\frac{t}{\circuit{C}\circuit{R}}
=\ln\left(\frac{\electric{Q}(t)}{\electric{Q}_{\max}}\right).
$$

With $\signal{\tau}=\circuit{R}\circuit{C}$,

$$
\electric{Q}(t)=\electric{Q}_{\max}\mathrm{e}^{-t/\signal{\tau}},
\qquad
\electric{I}(t)
=-\frac{\electric{Q}_{\max}}{\signal{\tau}}\mathrm{e}^{-t/\signal{\tau}}
=-\electric{I}_{\max}\mathrm{e}^{-t/\signal{\tau}}.
$$

The current is opposite to the charging direction.

##### Charging a capacitor

An emf source, a switch, a resistor, and an initially empty capacitor are in series. The charging loop gives $\electric{\mathcal{E}}-\electric{I}\circuit{R}-\electric{V}_C=0$. Differentiate at constant emf and use $\electric{I}=\mathrm{d}\electric{Q}/\mathrm{d}t$.

$$
-\circuit{R}\frac{\mathrm{d}\electric{I}}{\mathrm{d}t}
=\frac{\electric{I}}{\circuit{C}},
\qquad
\int\frac{\mathrm{d}\electric{I}}{\electric{I}}=-\int\frac{\mathrm{d}t}{\signal{\tau}}.
$$

$$
\ln\left(\frac{\electric{I}}{\electric{I}_0}\right)=-\frac{t}{\signal{\tau}},
\qquad
\electric{I}(t)=\electric{I}_0\mathrm{e}^{-t/\signal{\tau}}.
$$

The loop rule then gives $\electric{V}_C=\electric{\mathcal{E}}-\electric{I}\circuit{R}=\electric{\mathcal{E}}-\electric{I}_{\max}\circuit{R}\mathrm{e}^{-t/\signal{\tau}}$, with $\electric{I}_0=\electric{I}_{\max}$. For an initially empty capacitor the full emf is across the resistor at $t=0$, so $\electric{I}_{\max}\circuit{R}=\electric{\mathcal{E}}$ and

$$
\electric{Q}(t)=\circuit{C}\electric{V}_C=\circuit{C}\electric{\mathcal{E}}\left(1-\mathrm{e}^{-t/\signal{\tau}}\right).
$$

##### Time constant

The time constant $\signal{\tau}=\circuit{R}\circuit{C}$ sets the time scale of both processes. After one time constant, a discharging capacitor keeps $\mathrm{e}^{-1}\simeq37\,\%$ of its charge, and a charging capacitor reaches $1-\mathrm{e}^{-1}\simeq63\,\%$ of its final charge. After $5\signal{\tau}$, the process is more than $99\,\%$ complete. A larger resistance limits the current, and a larger capacitance needs more charge, so both make the process slower.

```graph
bounds: [-0.55, 1.18, 5.3, -0.14]
height: 340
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
  {type: line, def: [[0, 1], [5, 1]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#9ca3af', strokeWidth: 1}},
  {type: functiongraph, def: ['f:exp(-x)', 0, 5], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: functiongraph, def: ['f:1-exp(-x)', 0, 5], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[1, 0], [1, 0.632]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#6b7280', strokeWidth: 1}},
  {type: line, def: [[0, 0.368], [1, 0.368]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#2563eb', strokeWidth: 1}},
  {type: line, def: [[0, 0.632], [1, 0.632]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 2, strokeColor: '#dc2626', strokeWidth: 1}},
  {type: point, def: [1, 0.368], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2563eb', strokeColor: '#2563eb'}},
  {type: point, def: [1, 0.632], att: {size: 3, fixed: true, withLabel: false, fillColor: '#dc2626', strokeColor: '#dc2626'}},
  {type: text, def: [1.12, 0.42, '37 % at t = τ'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [1.12, 0.6, '63 % at t = τ'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [2.6, 0.2, 'discharging: Q/Q_max = e^(−t/τ)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2563eb'}},
  {type: text, def: [2.6, 0.8, 'charging: Q/(Cℰ) = 1 − e^(−t/τ)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#dc2626'}},
  {type: text, def: [5.25, -0.08, 't / τ'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.45, 1.12, 'Q (normalized)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 4a** Normalized capacitor charge for discharging (blue) and charging (red) through a resistor. At $t=\signal{\tau}$ the discharging charge has fallen to $37\,\%$ and the charging charge has risen to $63\,\%$. The two curves add to one at every time.

## Source

Kyle Kabasares, *Electricity and Magnetism (Physics 9H, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\energy{U}$, $\Delta\energy{U}$, $\energy{U}_{\mathrm{source}}$ | $\unit{J}$ | Electric potential energy | The interaction energy of the charges or the energy stored in a capacitor. |
| $\energy{U}_0$, $\energy{U}_{\mathrm{now}}$ | $\unit{J}$ | Capacitor energy | The stored energy before and after the dielectric is inserted. |
| $\electric{\vec E}$, $\electric{E}_x$, $\electric{E}_y$, $\electric{E}_z$ | $\unit{V\,m^{-1}}$ | Electric field | The electric force per unit test charge and its components. |
| $\electric{E}_0$, $\electric{\vec E}_0$ | $\unit{V\,m^{-1}}$ | Field without dielectric | The field between the plates from the free plate charge alone. |
| $\electric{\vec E}_{\mathrm{induced}}$ | $\unit{V\,m^{-1}}$ | Induced field | The field of the bound surface charge on the dielectric faces. |
| $\electric{\vec E}_{\mathrm{net}}$ | $\unit{V\,m^{-1}}$ | Net field | The field in the capacitor with the dielectric in place. |
| $\electric{V}$, $\electric{V}_a$, $\electric{V}_b$ | $\unit{V}$ | Electric potential | The potential energy per unit test charge, or the voltage across a capacitor or source. |
| $\Delta\electric{V}$, $\Delta\electric{V}_{ab}$, $\Delta\electric{V}_{bc}$, $\Delta\electric{V}_{ac}$ | $\unit{V}$ | Potential difference | The change in potential between two points. |
| $\Delta\electric{V}_1$, $\Delta\electric{V}_2$, $\Delta\electric{V}_{\mathrm{bat}}$ | $\unit{V}$ | Series voltages | The voltages across the two series capacitors and across the battery. |
| $\Delta\electric{V}_C$, $\Delta\electric{V}_R$, $\electric{V}_C$ | $\unit{V}$ | Element voltages | The potential changes across the capacitor and the resistor in the RC loop. |
| $\Delta\electric{V}_0$, $\Delta\electric{V}_{\max}$ | $\unit{V}$ | Initial capacitor voltage | The capacitor voltage before discharge starts. |
| $\electric{q}$, $\electric{q}_1$, $\electric{q}_2$ | $\unit{C}$ | Electric charge | The test or source charge, or the intermediate charge during charging. |
| $\electric{Q}$, $\electric{Q}_1$, $\electric{Q}_2$, $\electric{Q}_{\mathrm{tot}}$ | $\unit{C}$ | Charge | The total disk charge, the plate charge of a capacitor, or the total charge in a parallel connection. |
| $\electric{Q}_0$, $\electric{Q}_{\max}$ | $\unit{C}$ | Initial capacitor charge | The capacitor charge before discharge starts. |
| $\mechanical{r}$ | $\unit{m}$ | Radial distance | The distance from a point charge or the radius of a ring on the disk. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Position coordinates | The coordinates in the spatial derivatives and on the disk axis. |
| $\electric{k}$ | $\unit{N\,m^2\,C^{-2}}$ | Coulomb constant | The coefficient in the inverse-square force law. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | The constant that sets the strength of the electric interaction in vacuum. |
| $\mechanical{d}$ | $\unit{m}$ | Plate separation | The distance between the capacitor plates. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | The magnitude of the charge of an electron. |
| $\mechanical{A}$ | $\unit{m^2}$ | Area | The plate area of the capacitor or the cross-sectional area of the wire. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | The volume that contains the mobile electrons. |
| $\electric{\eta}$ | $\unit{C\,m^{-2}}$ | Surface charge density | The free charge per unit area on the disk or plate. |
| $\mechanical{R}$ | $\unit{m}$ | Disk radius | The radius of the charged disk. |
| $\mathrm{d}\mechanical{\vec s}$ | $\unit{m}$ | Path displacement | The directed displacement element in the field integral. |
| $\signal{\omega}$ | $\unit{rad\,s^{-1}}$ | Angular frequency | The constant in the oscillation test $f''=-\signal{\omega}^2f$; its unit is the inverse unit of the variable $x$ (shown here for time). |
| $\circuit{C}_0$ | $\unit{F}$ | Capacitance without dielectric | The capacitance of the empty capacitor before the dielectric is inserted. |
| $\circuit{C}$, $\circuit{C}_1$, $\circuit{C}_2$ | $\unit{F}$ | Capacitance | The charge magnitude per unit voltage across a capacitor. |
| $\circuit{C}_{\mathrm{eq}}$ | $\unit{F}$ | Equivalent capacitance | The capacitance of a single element that gives the same terminal charge–voltage relation. |
| $\electric{K}$, $\electric{K}_E$ | 1 | Dielectric constant | The permittivity of the dielectric relative to vacuum. |
| $\electric{\varepsilon}$ | $\unit{F\,m^{-1}}$ | Permittivity | The permittivity of the dielectric. |
| $\electric{\eta}_{\mathrm{induced}}$ | $\unit{C\,m^{-2}}$ | Induced surface charge density | The bound charge per area on a dielectric face. |
| $\mechanical{v}_d$ | $\unit{m\,s^{-1}}$ | Drift speed | The mean directed speed of the charge carriers along the wire. |
| $\Delta\mechanical{x}$ | $\unit{m}$ | Drift distance | The distance that the electrons drift in the time $\Delta t$. |
| $\electric{i}_e$ | $\unit{s^{-1}}$ | Electron flow rate | The number of electrons crossing a section per second. |
| $N_e$ | 1 | Electron count | The number of electrons in the specified volume. |
| $n_e$ | $\unit{m^{-3}}$ | Electron number density | The number of mobile electrons per unit volume. |
| $t$, $\Delta t$ | $\unit{s}$ | Time and elapsed time | The time coordinate or the duration of a process. |
| $\electric{J}$ | $\unit{A\,m^{-2}}$ | Current density | The conventional current per unit cross-sectional area. |
| $\electric{\sigma}$ | $\unit{S\,m^{-1}}$ | Electrical conductivity | The proportionality constant between current density and electric field. |
| $\electric{I}$, $\electric{I}_1$, $\electric{I}_2$, $\electric{I}_3$ | $\unit{A}$ | Current | The conventional current, or the branch currents in the Kirchhoff example. |
| $\electric{I}_0$, $\electric{I}_{\max}$ | $\unit{A}$ | Initial current | The current at the start of charging or discharging. |
| $\circuit{R}$, $\circuit{R}_1$, $\circuit{R}_2$, $\circuit{R}_3$ | $\unit{\Omega}$ | Resistance | The resistance of a resistor in the circuit. |
| $\circuit{R}_{\mathrm{eq}}$ | $\unit{\Omega}$ | Equivalent resistance | The single resistance with the same terminal relation as the resistor network. |
| $\energy{P}$ | $\unit{W}$ | Electrical power | The rate of electrical energy transfer in the resistive element. |
| $\signal{\tau}$ | $\unit{s}$ | Circuit time constant | The exponential time scale, equal to $\circuit{R}\circuit{C}$. |
| $\electric{\mathcal{E}}$ | $\unit{V}$ | Electromotive force | The source voltage in the charging loop. |

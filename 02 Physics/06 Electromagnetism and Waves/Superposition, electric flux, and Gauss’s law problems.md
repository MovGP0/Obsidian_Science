---
title: "Superposition, electric flux, and Gauss’s law problems"
---

> [!TLDR]
> Electric fields add as vectors, so the field of any charge distribution is a sum or integral of point-charge fields. When symmetry fixes the direction and magnitude of the field on a closed surface, Gauss’s law gives the field from the enclosed charge alone.

## Worked lecture material

The lecture first reviews Coulomb's law and the superposition of point-charge fields. It then integrates over continuous distributions and finally uses Gauss's law, which replaces the integral by a symmetry argument.

##### Order of material

1. Electrostatics
2. Direct-current electricity
3. Magnetism
4. Electromagnetism
5. Alternating-current electricity
6. Maxwell's equations
7. Wave optics and geometric optics

##### Electrostatics

Four quantities describe electrostatics. Force and potential energy belong to a pair of charges. Field and potential belong to one source charge and are the force and the energy per unit test charge. For point charges,

$$
\begin{aligned}
\mechanical{\vec F}
 &=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}^2}\hat r,
&\energy{U}
 &=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}},\\
\electric{\vec E}
 &=\frac{\electric{k}\electric{q}_1}{\mechanical{r}^2}\hat r,
&\electric{V}
 &=\frac{\electric{k}\electric{q}_1}{\mechanical{r}}.
\end{aligned}
$$

$$
\mechanical{\vec F}=\electric{q}\,\electric{\vec E},
\qquad
\mechanical{F}_x=-\frac{\mathrm{d}\energy{U}}{\mathrm{d}\mechanical{x}},
\qquad
\electric{E}_x=-\frac{\mathrm{d}\electric{V}}{\mathrm{d}\mechanical{x}}.
$$

In vector form, the force is the negative gradient of the potential energy.

$$
\mechanical{\vec F}=-\nabla\energy{U}=
-\frac{\partial\energy{U}}{\partial\mechanical{x}}\hat{\imath}
-\frac{\partial\energy{U}}{\partial\mechanical{y}}\hat{\jmath}
-\frac{\partial\energy{U}}{\partial\mechanical{z}}\hat{k}.
$$

The minus signs are necessary: the force pushes the charge toward lower potential energy, as the one-dimensional relation above shows.

The charge of an electron is $-1.60\times10^{-19}\,\unit{C}$ and the charge of a proton is $+1.60\times10^{-19}\,\unit{C}$. The electron mass is $9.11\times10^{-31}\,\unit{kg}$.

For two charges of the same sign, $\mechanical{\vec F}_{2,1}$ on charge $\electric{q}_1$ points away from charge 2, and $\mechanical{\vec F}_{1,2}$ on charge $\electric{q}_2$ points away from charge 1. The two forces are equal and opposite, as Newton's third law requires. The unit vector $\hat r_{1,2}$ points from charge 1 toward charge 2.

$$
\mechanical{\vec F}_{1,2}
=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}^2}\hat r_{1,2},
\qquad
\electric{k}=9\times10^9\,\unit{N\,m^2\,C^{-2}}
=\frac1{4\pi\electric{\varepsilon}_0}.
$$

Here $\electric{\varepsilon}_0$ is the permittivity of free space. Coulomb's law has the same inverse-square form as Newton's law of gravity, but charge can have either sign, so the electric force can attract or repel.

##### Electric and gravitational forces between protons

For two protons separated by $\mechanical{d}$, compare

$$
\begin{aligned}
\mechanical{F}_{\mathrm{el}}
&=\frac{(1.6\times10^{-19}\,\unit{C})^2(9\times10^9\,\unit{N\,m^2\,C^{-2}})}
        {\mechanical{d}^2},\\
\mechanical{F}_g
&=\frac{(1.7\times10^{-27}\,\unit{kg})^2
        (6.7\times10^{-11}\,\unit{N\,m^2\,kg^{-2}})}
        {\mechanical{d}^2}.
\end{aligned}
$$

Both forces fall off as $1/\mechanical{d}^2$, so their ratio does not depend on the separation. The ratio $\mechanical{F}_{\mathrm{el}}/\mechanical{F}_g$ is about $1.2\times10^{36}$. The corresponding proton accelerations are $\mechanical{a}_{pe}=\mechanical{F}_{\mathrm{el}}/\mechanical{m}_p$ and $\mechanical{a}_{pg}=\mechanical{F}_g/\mechanical{m}_p$. The proton mass cancels, so the acceleration ratio equals the force ratio. Gravity is negligible for charged particles at atomic scales.

##### Force on charge 2 due to charge 1

$$
\mechanical{\vec F}_{12}
=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}_{12}^2}\hat r_{12}.
$$

The direction is $+\hat r_{12}$ for charges of the same sign and $-\hat r_{12}$ for opposite signs. Alternatively, calculate the absolute value of the scalar coefficient and state the direction separately.

$$
\electric{k}=8.99\times10^9\,\unit{N\,m^2\,C^{-2}}
=\frac1{4\pi\electric{\varepsilon}_0},
\qquad
\electric{\varepsilon}_0=8.85\times10^{-12}\,\unit{C^2\,N^{-1}\,m^{-2}}.
$$

##### Example with three charges

Charges $\electric{q}_A=\electric{q}_B=\quantity{2.0}{nC}$ are at the bottom vertices of an equilateral triangle. Charge $\electric{q}_C=\quantity{1.0}{nC}$ is at the top. Each side is $\quantity{1}{cm}$. The forces $\mechanical{\vec F}_{AC}$ and $\mechanical{\vec F}_{BC}$ on $C$ point up and away from the other charges. Their horizontal components cancel. The vertical components are equal, with $\mechanical{F}_{AC,y}=\mechanical{F}_{AC}\sin 60^\circ$.

$$
\mechanical{\vec F}_{C,\mathrm{net}}
=2\left|\frac{\electric{k}\electric{q}_A\electric{q}_C}{\mechanical{r}_{AC}^2}\right|
  \sin 60^\circ\,\hat{\jmath}
=3.11\times10^{-4}\,\unit{N}\,\hat{\jmath}.
$$

The result uses $\electric{k}=8.99\times10^9\,\unit{N\,m^2\,C^{-2}}$. Each force has magnitude $\electric{k}(2.0\,\unit{nC})(1.0\,\unit{nC})/(0.01\,\unit{m})^2=1.80\times10^{-4}\,\unit{N}$.

How much mass could this upward force support against gravity? Set the weight equal to the electric force:

$$
3.11\times10^{-4}\,\unit{N}-\mechanical{m}\mechanical{g}=0,
\qquad
\mechanical{m}
=\frac{3.11\times10^{-4}\,\unit{N}}{9.8\,\unit{m\,s^{-2}}}
=3.17\times10^{-5}\,\unit{kg}.
$$

A charge of $\quantity{1.0}{nC}=10^{-9}\,\unit{C}$ is still about $6\times10^{9}$ elementary charges, ten orders of magnitude above the electron charge $-\electric{e}=-1.60\times10^{-19}\,\unit{C}$.

Two objects, each of mass $\quantity{0.120}{kg}$, hang from a common point on $\quantity{30}{cm}$ strings. When they are neutral, they hang together. After charging, the strings each make $10^\circ$ with the vertical. Each horizontal displacement is $0.30\cos80^\circ\,\unit{m}\simeq0.052\,\unit{m}$, and the separation is $\mechanical{r}=\quantity{10.4}{cm}$.

The two repulsive forces have equal magnitude and point away from one another. On the left object, the tension points along the string at $80^\circ$ above the horizontal, the electric force points left, and gravity points down.

$$
\begin{aligned}
\sum\mechanical{F}_x&=\mechanical{T}\cos80^\circ-\mechanical{F}_{21}=0,\\
\sum\mechanical{F}_y&=\mechanical{T}\sin80^\circ-\mechanical{m}\mechanical{g}=0.
\end{aligned}
$$

$$
\mechanical{T}=\frac{\mechanical{m}\mechanical{g}}{\sin80^\circ}
=\quantity{1.2}{N}.
$$

$$
\mechanical{T}\cos80^\circ
=\left|\frac{\electric{k}\electric{q}_2\electric{q}_1}{\mechanical{r}^2}\right|
=\frac{\electric{k}\electric{q}^2}{\mechanical{r}^2},
\qquad \electric{q}_1=\electric{q}_2=\electric{q}.
$$

Solve for the charge:

$$
\electric{q}=\sqrt{\frac{\mechanical{T}\cos80^\circ\,\mechanical{r}^2}{\electric{k}}},
\qquad
2\electric{q}=2\sqrt{\frac{\mechanical{T}\cos80^\circ\,\mechanical{r}^2}{\electric{k}}}.
$$

With $\mechanical{T}\cos80^\circ=0.207\,\unit{N}$ and $\mechanical{r}=0.104\,\unit{m}$, each object has $\electric{q}\simeq5.0\times10^{-7}\,\unit{C}$, and the pair has about $1.0\times10^{-6}\,\unit{C}$. Note that $\mechanical{F}_{21}=\mechanical{m}\mechanical{g}\cot80^\circ$: the electric force is only about $18\,\%$ of the weight, which is why the strings stay close to vertical.

**Problem 2**

The problem gives a $15^\circ$ incline, radius $\mechanical{r}=\quantity{0.1}{m}$, mass $\mechanical{m}=\quantity{0.025}{kg}$, and charge $\electric{q}=\quantity{800}{\mu C}=8\times10^{-4}\,\unit{C}$. The force diagram resolves the normal force and the weight into components along and perpendicular to the $15^\circ$ incline.

The field at the center of a semicircular arc is a sum of contributions from small slices. Slices at $\theta$ and $\pi-\theta$ have equal and opposite $x$ components, so only the $y$ components add. With total arc charge $\electric{Q}$,

$$
\electric{\lambda}=\frac{\electric{Q}}{\pi\mechanical{r}},
\qquad
\mathrm{d}\electric{q}=\electric{\lambda}\mechanical{r}\,\mathrm{d}\theta,
\qquad
\mathrm{d}\electric{E}=\frac{\electric{k}\,\mathrm{d}\electric{q}}{\mechanical{r}^2}.
$$

The components are $\mathrm{d}\electric{E}_x=\mathrm{d}\electric{E}\cos\theta$ and $\mathrm{d}\electric{E}_y=\mathrm{d}\electric{E}\sin\theta$. Using the slice charge in the integrals gives

$$
\begin{aligned}
\electric{E}_x
&=\frac{\electric{k}\electric{\lambda}}{\mechanical{r}}
  \int_0^\pi\cos\theta\,\mathrm{d}\theta=0,\\
\electric{E}_y
&=\frac{\electric{k}\electric{\lambda}}{\mechanical{r}}
  \int_0^\pi\sin\theta\,\mathrm{d}\theta
 =\frac{2\electric{k}\electric{\lambda}}{\mechanical{r}}.
\end{aligned}
$$

In terms of the total charge, $\electric{E}_y=2\electric{k}\electric{Q}/(\pi\mechanical{r}^2)$. This is $2/\pi\approx0.64$ times the field of the same charge concentrated at one point on the arc, because the slices near the ends point partly sideways and their $x$ components cancel.

The example places charge $\electric{Q}_1=-2\electric{e}$ at the origin and $\electric{Q}_2=+2\electric{e}$ to its right. The unit vector $\hat r_{21}$ points from charge 2 to charge 1, so $\hat r_{21}=-\hat{\imath}$.

$$
\mechanical{\vec F}_{21}
=\frac{\electric{k}(-2\electric{e})(+2\electric{e})}
       {\mechanical{r}_{21}^2}(-\hat{\imath}).
$$

The two negative signs cancel, so $\mechanical{\vec F}_{21}$ points along $+\hat{\imath}$. The force on charge 1 points toward charge 2, as expected for opposite charges. For a separation of $\quantity{4}{cm}=0.04\,\unit{m}$, the magnitude is $\electric{k}(2\electric{e})^2/(0.04\,\unit{m})^2\simeq5.8\times10^{-25}\,\unit{N}$.

If the direction is clear from the charge signs, calculate the magnitude from $\mechanical{F}=|\electric{k}\electric{q}_1\electric{q}_2/\mechanical{r}^2|$ and state the direction separately.

##### Order of magnitude of a distant electric field

$$
\electric{\vec E}=\frac{\electric{k}\electric{q}}{\mechanical{r}^2}\hat r
=\frac{1}{4\pi\electric{\varepsilon}_0}\frac{\electric{q}}{\mechanical{r}^2}\hat r.
$$

For a charge of magnitude $1.6\times10^{-19}\,\unit{C}$ at $\mechanical{r}=\quantity{10}{m}$, the field is $(9\times10^9)(1.6\times10^{-19})/10^2\simeq1.4\times10^{-11}\,\unit{N\,C^{-1}}$.

The field is radially inward for a negative source and outward for a positive source. To find the direction, ask which way the force on a proton would point. Field lines start on positive charges and end on negative charges. Field lines do not cross, because the field has only one direction at each point. Use superposition to combine fields.

$$
\electric{\vec E}_{\mathrm{net}}
=\electric{\vec E}_1+\electric{\vec E}_2+\cdots.
$$

For a positive charge above a negative charge, the lines leave the upper charge and curve downward to the lower charge.

Excess charge on a conductor is on the surface. A positive charge has $\mechanical{\vec F}=+\electric{q}\electric{\vec E}$, along the field. A negative charge has $\mechanical{\vec F}=-\electric{q}\electric{\vec E}$, opposite the field.

Ions $\mathrm{Na}^+$ and $\mathrm{K}^+$ that enter a uniform downward electric field curve downward like projectiles. Both ions have the same charge. Potassium has more mass and therefore less acceleration in the field.

$$
\mechanical{F}=\mechanical{m}\mechanical{a},
\qquad
\mechanical{a}=\frac{\mechanical{F}}{\mechanical{m}}.
$$

Compare $\mechanical{m}\mechanical{g}=\mechanical{m}\mechanical{a}$ for gravity with $\electric{q}\electric{E}=\mechanical{m}\mechanical{a}$ for an electric field. In gravity the mass cancels and all bodies fall alike. In an electric field the acceleration $\electric{q}\electric{E}/\mechanical{m}$ depends on the charge-to-mass ratio.

##### Calculating the electric field

The observation point is the top left corner of a rectangle, $\quantity{4}{cm}$ wide and $\quantity{3}{cm}$ high. Charges at the bottom left, top right, and bottom right corners are $\electric{q}_1=-5\,\unit{nC}$, $\electric{q}_2=+10\,\unit{nC}$, and $\electric{q}_3=+10\,\unit{nC}$, respectively.

$$
\begin{aligned}
\electric{\vec E}_1
&=\frac{\electric{k}(5\times10^{-9}\,\unit{C})}{(0.03\,\unit{m})^2}(-\hat{\jmath}),\\
\electric{\vec E}_2
&=\frac{\electric{k}(10\times10^{-9}\,\unit{C})}{(0.04\,\unit{m})^2}(-\hat{\imath}),\\
\electric{\vec E}_3
&=\frac{\electric{k}(10\times10^{-9}\,\unit{C})}{(0.05\,\unit{m})^2}
  \left[\frac{0.04}{0.05}(-\hat{\imath})+\frac{0.03}{0.05}\hat{\jmath}\right].
\end{aligned}
$$

With $\electric{k}=8.99\times10^9\,\unit{N\,m^2\,C^{-2}}$, the three magnitudes are $4.99\times10^4$, $5.62\times10^4$, and $3.60\times10^4\,\unit{N\,C^{-1}}$. The field $\electric{\vec E}_1$ points down toward the negative charge, $\electric{\vec E}_2$ points left away from $\electric{q}_2$, and $\electric{\vec E}_3$ points up and to the left away from $\electric{q}_3$. Add the components:

$$
\electric{\vec E}_{\mathrm{net}}
\simeq\left(-8.50\,\hat{\imath}-2.84\,\hat{\jmath}\right)\times10^4\,\unit{N\,C^{-1}},
\qquad
|\electric{\vec E}_{\mathrm{net}}|\simeq8.96\times10^4\,\unit{N\,C^{-1}}.
$$

The net field points about $18^\circ$ below the $-\hat{\imath}$ direction.

The electric field is tangent to its field lines. Fig. 1 shows a $+3.0\,\unit{nC}$ charge above a $-3.0\,\unit{nC}$ charge, each $\quantity{5}{cm}$ from the midpoint. The arrow at the marked point is tangent to the curved line. Fig. 2 shows two positive charges with a rightward net field at a point on the perpendicular bisector.

![[Kyle Kabasares - Electricity and Magnetism - opposite charges and field tangent.png|**Fig. 1** Field lines of opposite charges and the tangent field direction at a marked point]]

![[Kyle Kabasares - Electricity and Magnetism - field of two positive charges.png|**Fig. 2** Field direction on the perpendicular bisector of two positive charges]]

A dipole consists of equal and opposite charges separated by a distance $\mechanical{s}$. The dipole moment $\electric{\vec p}$ points from the negative charge to the positive charge and has magnitude $\electric{p}=\electric{q}\mechanical{s}$.

##### Electric field of a dipole

Put the charges at $\mechanical{y}=\pm\mechanical{s}/2$, with the positive charge above the origin. For a point on the positive axis above both charges,

$$
\begin{aligned}
\electric{\vec E}_{\mathrm{net}}
&=\electric{k}\electric{q}\left[
\frac1{(\mechanical{y}-\mechanical{s}/2)^2}
-\frac1{(\mechanical{y}+\mechanical{s}/2)^2}\right]\hat{\jmath}\\
&=\frac{2\electric{k}\electric{q}\mechanical{y}\mechanical{s}}
 {(\mechanical{y}+\mechanical{s}/2)^2(\mechanical{y}-\mechanical{s}/2)^2}
 \hat{\jmath}.
\end{aligned}
$$

For $\mechanical{y}\gg\mechanical{s}$, the denominator is approximately $\mechanical{y}^4$, so

$$
\electric{\vec E}_{\mathrm{net}}\simeq
\frac{2\electric{k}\electric{q}\mechanical{s}}{\mechanical{y}^3}\hat{\jmath}
=\frac{2\electric{k}\electric{\vec p}}{\mechanical{y}^3}.
$$

The dipole field falls off as $1/\mechanical{y}^3$, one power faster than a point-charge field. Far away, the two opposite charges almost cancel, and only their small separation leaves a net field.

At a point on the perpendicular bisector of the dipole, the two vertical field components add and point down. For one component,

$$
|\electric{E}_y|
=\electric{E}\sin\theta
=\frac{\electric{k}\electric{q}}{\mechanical{x}^2+(\mechanical{s}/2)^2}
 \frac{\mechanical{s}/2}{\sqrt{\mechanical{x}^2+(\mechanical{s}/2)^2}}.
$$

Multiplying by two gives the net magnitude $\electric{k}\electric{q}\mechanical{s}/(\mechanical{x}^2+\mechanical{s}^2/4)^{3/2}$. With $\mechanical{x}\gg\mechanical{s}$,

$$
\boxed{\electric{\vec E}_{\mathrm{net}}\simeq
-\frac{\electric{k}\electric{\vec p}}{\mechanical{x}^3}}.
$$

At the same distance, the field on the axis is twice as strong as the field on the bisector and points the other way relative to $\electric{\vec p}$.

##### Dipole in an electric field

In a uniform field, the forces on the two charges of a dipole are equal and opposite, so the net force is zero. They do exert a torque $\mechanical{\vec\tau}=\electric{\vec p}\times\electric{\vec E}$, which turns the dipole toward alignment with the field. In the aligned orientation, the negative charge is on the left, the positive charge is on the right, and both $\electric{\vec p}$ and $\electric{\vec E}$ point right.

##### Electric fields of charge distributions

Divide the distribution into elements and add their field contributions.

$$
\electric{\vec E}_{\mathrm{net}}
=\sum_i\frac{\electric{k}\Delta\electric{q}_i}{\mechanical{r}_i^2}\hat r_i
\quad\longrightarrow\quad
\int\frac{\electric{k}\,\mathrm{d}\electric{q}}{\mechanical{r}^2}\hat r.
$$

##### Charge density

| Distribution | Density | Element |
| --- | --- | --- |
| Line | $\electric{\lambda}=\electric{Q}/\mechanical{L}=\mathrm{d}\electric{Q}/\mathrm{d}\mechanical{L}$ | $\mathrm{d}\electric{q}=(\electric{Q}/\mechanical{L})\,\mathrm{d}\mechanical{L}$ |
| Surface | $\electric{\eta}=\electric{Q}/\mechanical{A}=\mathrm{d}\electric{Q}/\mathrm{d}\mechanical{A}$ | $\mathrm{d}\mechanical{A}=\mathrm{d}\mechanical{x}\,\mathrm{d}\mechanical{y}$ in Cartesian coordinates |
| Volume | $\electric{\rho}=\electric{Q}/\mechanical{V}=\mathrm{d}\electric{q}/\mathrm{d}\mechanical{V}$ | $\mathrm{d}\mechanical{V}=\mathrm{d}\mechanical{x}\,\mathrm{d}\mechanical{y}\,\mathrm{d}\mechanical{z}$ |

The ratios using total charge apply only to uniform distributions.

A line of length $\mechanical{L}$ and total charge $\electric{Q}$ lies along the $y$ axis from $-\mechanical{L}/2$ to $+\mechanical{L}/2$. The field is evaluated at a point a fixed distance $\mechanical{x}$ to the right of its midpoint. For a line element at $\mechanical{y}$,

$$
\mechanical{r}^2=\mechanical{x}^2+\mechanical{y}^2,\qquad
\cos\theta=\frac{\mechanical{x}}{\sqrt{\mechanical{x}^2+\mechanical{y}^2}},
\qquad
\mathrm{d}\mechanical{L}=\mathrm{d}\mechanical{y}.
$$

The $y$ components cancel by symmetry. Thus

$$
\electric{E}_x
=\frac{\electric{k}\electric{Q}\mechanical{x}}{\mechanical{L}}
 \int_{-\mechanical{L}/2}^{+\mechanical{L}/2}
 \frac{\mathrm{d}\mechanical{y}}{(\mechanical{x}^2+\mechanical{y}^2)^{3/2}}.
$$

The integral review starts with the small line element $\mathrm{d}\electric{q}$ and its field.

$$
\mathrm{d}\electric{\vec E}
=\frac{\electric{k}\,\mathrm{d}\electric{q}}{\mechanical{r}^2}\hat r
=\frac{\electric{k}\,\mathrm{d}\electric{q}}{\mechanical{x}^2+\mechanical{y}^2}\hat r.
$$

Use the definition of linear charge density to replace $\mathrm{d}\electric{q}$.

$$
\electric{\lambda}=\frac{\electric{Q}}{\mechanical{L}}
=\frac{\mathrm{d}\electric{q}}{\mathrm{d}\mechanical{y}},
\qquad
\mathrm{d}\electric{q}=\frac{\electric{Q}}{\mechanical{L}}\mathrm{d}\mechanical{y}.
$$

The surviving component and its integrated magnitude are

$$
\begin{aligned}
\mathrm{d}\electric{E}_x
 &=\frac{\electric{k}(\electric{Q}/\mechanical{L})\mechanical{x}\,\mathrm{d}\mechanical{y}}
        {(\mechanical{x}^2+\mechanical{y}^2)^{3/2}},\\
|\electric{E}_x|
 &=\frac{\electric{k}|\electric{Q}|}
        {|\mechanical{x}|\sqrt{(\mechanical{L}/2)^2+\mechanical{x}^2}}.
\end{aligned}
$$

The magnitude holds on both sides of the line. Choose the direction according to the sign of the line charge and the side of the line.

Two limits check the result. Far away, $|\mechanical{x}|\gg\mechanical{L}$, it becomes $\electric{k}\electric{Q}/\mechanical{x}^2$: the line looks like a point charge. Close to a long line, $|\mechanical{x}|\ll\mechanical{L}$, it becomes $2\electric{k}\electric{\lambda}/|\mechanical{x}|$, the field of an infinite line that Gauss's law gives below.

##### A plane of charge

For a positively charged infinite plane, the field is normal to the plane and points away from it on both sides. Its magnitude does not depend on the distance.

$$
(\electric{E}_{\mathrm{plane}})_z=
\begin{cases}
+\electric{\eta}/(2\electric{\varepsilon}_0),&\mechanical{z}>0,\\
-\electric{\eta}/(2\electric{\varepsilon}_0),&\mechanical{z}<0.
\end{cases}
$$

In a parallel-plate capacitor, the fields of the two plates add between the plates to $\electric{\eta}/\electric{\varepsilon}_0$, from the positive plate to the negative plate, and cancel outside.

##### Gauss's law

Gauss's law is one of Maxwell's equations. It relates electric field to charge and gives another way to calculate the field. Flux measures how much field passes through a surface. For a flat area in a uniform field,

$$
\electric{\Phi}
=\electric{E}_\perp\mechanical{A}
=\electric{\vec E}\cdot\mechanical{\vec A}
=\electric{E}\mechanical{A}\cos\theta.
$$

The area vector is normal to the surface. For a completely closed surface,

$$
\electric{\Phi}_{E,\mathrm{net}}
=\oint\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec A}
=\oint\electric{E}_\perp\,\mathrm{d}\mechanical{A}
=\frac{\electric{Q}_{\mathrm{inside}}}{\electric{\varepsilon}_0}.
$$

Useful closed-surface areas: a cube has $6\mechanical{L}^2$, of a sphere as $4\pi\mechanical{r}^2$, and of the curved side of a cylinder as $2\pi\mechanical{r}\mechanical{H}$.

Gauss's law uses a closed imaginary surface called a Gaussian surface. Choose a surface on which the normal field component is constant, if the symmetry permits.

$$
\frac{\electric{Q}_{\mathrm{enc}}}{\electric{\varepsilon}_0}
=\oint\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec A}
=\oint\electric{E}_\perp\,\mathrm{d}\mechanical{A}
=\electric{E}_\perp\oint\mathrm{d}\mechanical{A}
$$

The last equality assumes the same normal component on the part under consideration.

##### Infinite line of charge

Use a cylinder of radius $\mechanical{r}$ and length $\mechanical{H}$ around the line. By symmetry, the field is radial, so it crosses the curved surface at right angles. The flux through the ends is zero because the field is parallel to those surfaces.

$$
\oint\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec A}
=\underbrace{\int_{\mathrm{ends}}\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec A}}_{0}
+\int_{\mathrm{side}}\electric{\vec E}\cdot\mathrm{d}\mechanical{\vec A}.
$$

For constant $\electric{\lambda}$, the cylinder encloses $\electric{Q}_{\mathrm{enc}}=\electric{\lambda}\mechanical{H}$.

$$
\frac{\mechanical{H}\electric{\lambda}}{\electric{\varepsilon}_0}
=\electric{E}_\perp(2\pi\mechanical{r}\mechanical{H}),
\qquad
\electric{\vec E}=\frac{\electric{\lambda}}{2\pi\electric{\varepsilon}_0\mechanical{r}}\hat r.
$$

##### Uniformly charged sphere

The sphere has radius $\mechanical{R}$ and total charge $\electric{Q}$. Use a concentric Gaussian surface of radius $\mechanical{r}<\mechanical{R}$. For a uniform volume charge density, the enclosed charge is the fraction of total charge given by the ratio of volumes.

$$
\electric{Q}_{\mathrm{enc}}
=\electric{Q}\frac{(4/3)\pi\mechanical{r}^3}{(4/3)\pi\mechanical{R}^3}
=\electric{Q}\frac{\mechanical{r}^3}{\mechanical{R}^3},
\qquad
\frac{\electric{Q}_{\mathrm{enc}}}{\electric{\varepsilon}_0}
=\oint\electric{E}_\perp\,\mathrm{d}\mechanical{A}.
$$

Apply Gauss's law to the concentric sphere. The radial field has the same value over the entire Gaussian surface.

$$
\frac{\electric{Q}_{\mathrm{tot}}}{\electric{\varepsilon}_0}
 \frac{\mechanical{r}^3}{\mechanical{R}^3}
=\electric{E}\oint\mathrm{d}\mechanical{A}
=\electric{E}(4\pi\mechanical{r}^2).
$$

$$
\electric{E}=
\frac{\electric{Q}_{\mathrm{tot}}}{4\pi\electric{\varepsilon}_0\mechanical{R}^3}\mechanical{r},
\qquad \mechanical{r}<\mechanical{R}.
$$

Outside the sphere, $\mechanical{r}>\mechanical{R}$, the Gaussian surface encloses all of the charge, so $\electric{E}=\electric{k}\electric{Q}_{\mathrm{tot}}/\mechanical{r}^2$, the field of a point charge at the center. The two results agree at $\mechanical{r}=\mechanical{R}$, where the field has its maximum $\electric{k}\electric{Q}_{\mathrm{tot}}/\mechanical{R}^2$. Inside, the field grows linearly because the enclosed charge grows as $\mechanical{r}^3$ while the area grows only as $\mechanical{r}^2$.

```graph
bounds: [-0.35, 1.25, 4.2, -0.2]
height: 330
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
  {type: polygon, def: [[0, 0], [1, 0], [1, 1.12], [0, 1.12]], att: {fixed: true, fillColor: '#fecaca', fillOpacity: 0.25, borders: {strokeWidth: 0}, vertices: {visible: false}}},
  {type: functiongraph, def: ['f:1/x**2', 0.86, 1], att: {fixed: true, dash: 2, strokeColor: '#9ca3af', strokeWidth: 2}},
  {type: functiongraph, def: ['f:x', 1, 1.12], att: {fixed: true, dash: 2, strokeColor: '#9ca3af', strokeWidth: 2}},
  {type: functiongraph, def: ['f:x', 0, 1], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: functiongraph, def: ['f:1/x**2', 1, 4], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[1, 0], [1, 1]], att: {straightFirst: false, straightLast: false, fixed: true, dash: 1, strokeColor: '#6b7280', strokeWidth: 1}},
  {type: point, def: [1, 1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#dc2626', strokeColor: '#dc2626'}},
  {type: text, def: [0.5, 0.25, 'E ∝ r'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#b91c1c'}},
  {type: text, def: [1.7, 0.55, 'E = kQ/r² (outside, like a point charge)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#b91c1c'}},
  {type: text, def: [1.2, 1.0, 'maximum kQ/R² at r = R'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#374151'}},
  {type: text, def: [4.15, -0.14, 'r / R'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.3, 1.18, 'E / (kQ/R²)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 2a** Field magnitude of a uniformly charged sphere of radius $\mechanical{R}$ and charge $\electric{Q}$. Inside (shaded) it rises linearly; outside it falls as $1/\mechanical{r}^2$. The gray dashed curves continue each formula past $\mechanical{r}=\mechanical{R}$, where it no longer applies.

The electric field points perpendicular to the surface in the spherical example. Recall Coulomb's force and potential energy.

$$
\mechanical{\vec F}
=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}^2}\hat r,
\qquad
\energy{U}=\frac{\electric{k}\electric{q}_1\electric{q}_2}{\mechanical{r}}.
$$

For a conservative force, the work is the negative change in potential energy.

$$
\energy{W}=-\Delta\energy{U}
=\int \mechanical{\vec F}\cdot\mathrm{d}\mechanical{\vec r}.
$$

For constant force and angle, the dot product gives $\mechanical{F}\,\Delta\mechanical{r}\cos\theta$. Gravity does positive work when $\theta=0^\circ$ and negative work when $\theta=180^\circ$. For a conservative force, two different paths between the same points A and B give the same work. Energy put into the system can therefore be recovered without loss.

$$
\mechanical{F}_x=-\frac{\partial\energy{U}}{\partial\mechanical{x}},
\qquad
\mechanical{F}_y=-\frac{\partial\energy{U}}{\partial\mechanical{y}}.
$$

For point charges, the reference at which the electric potential energy is zero is infinity.

For three charges separated by the distances $\mechanical{r}_1$, $\mechanical{r}_2$, and $\mechanical{r}_{12}$, the total force and field are vector sums. The total potential energy is a sum over distinct pairs.

$$
\mechanical{\vec F}_{\mathrm{net}}=\sum_i\mechanical{\vec F}_i,\qquad
\electric{\vec E}_{\mathrm{net}}=\sum_i\electric{\vec E}_i,\qquad
\energy{U}_{\mathrm{net}}=\sum_{i<j}\energy{U}_{ij}.
$$

##### Kirchhoff's laws

The net change in potential around a loop is zero, $\Delta\electric{V}_{\mathrm{loop}}=0$. At a junction, $\electric{I}_{\mathrm{in}}=\electric{I}_{\mathrm{out}}$.

![[Kyle Kabasares - Electricity and Magnetism - six-resistor bridge sketch.png|**Fig. 3** Source and six-resistor bridge with branch currents and loop directions labeled]]

Let $\electric{I}_4$ flow through $\circuit{R}_4$ from the node between $\circuit{R}_2$ and $\circuit{R}_5$ to the node between $\circuit{R}_3$ and $\circuit{R}_6$. Then the junction relations are

$$
\electric{I}=\electric{I}_2+\electric{I}_3,\qquad
\electric{I}_2=\electric{I}_4+\electric{I}_5,\qquad
\electric{I}_3+\electric{I}_4=\electric{I}_6.
$$

The loop relations are

$$
\begin{aligned}
\electric{V}_0-\electric{I}\circuit{R}_1-\electric{I}_2\circuit{R}_2-\electric{I}_5\circuit{R}_5&=0,\\
0&=\electric{I}_3\circuit{R}_3-\electric{I}_4\circuit{R}_4-\electric{I}_2\circuit{R}_2,\\
0&=\electric{I}_5\circuit{R}_5-\electric{I}_4\circuit{R}_4-\electric{I}_6\circuit{R}_6.
\end{aligned}
$$

Each current must enter one node and leave another. For this reason $\electric{I}_4$ leaves the node between $\circuit{R}_2$ and $\circuit{R}_5$ and enters the node between $\circuit{R}_3$ and $\circuit{R}_6$. Six unknown currents need six independent equations: the three junction relations and the three loop relations above.

##### Hollow sphere

The exercise gives inner and outer radii of $\quantity{6}{cm}$ and $\quantity{10}{cm}$. It prescribes surface charge densities of $-100\,\unit{nC\,m^{-2}}$ on the inner sphere and $+100\,\unit{nC\,m^{-2}}$ on the outer sphere. Point A lies inside the cavity, B between the two surfaces, and C outside. The given quantities are surface charge densities, so they have units per area.

The inner surface charge is

$$
\electric{Q}_{\mathrm{inner}}
=(-100\,\unit{nC\,m^{-2}})\,4\pi(0.06\,\unit{m})^2
=-4.52\,\unit{nC}.
$$

and the outer surface charge is

$$
\electric{Q}_{\mathrm{outer}}
=(+100\,\unit{nC\,m^{-2}})\,4\pi(0.10\,\unit{m})^2
=+12.57\,\unit{nC}.
$$

Apply Gauss's law with a concentric sphere through each point. Each answer depends only on the charge inside that sphere.

- **Point A** ($\mechanical{r}<6\,\unit{cm}$): the Gaussian sphere encloses no charge, so $\electric{E}_A=0$.
- **Point B** ($6<\mechanical{r}<10\,\unit{cm}$): the sphere encloses only the inner surface, $-4.52\,\unit{nC}$. Thus $\electric{E}_B=\electric{k}(4.52\,\unit{nC})/\mechanical{r}^2$, pointing inward.
- **Point C** ($\mechanical{r}>10\,\unit{cm}$): the sphere encloses $12.57-4.52=8.04\,\unit{nC}$. Thus $\electric{E}_C=\electric{k}(8.04\,\unit{nC})/\mechanical{r}^2$, pointing outward.

A common mistake is to put the whole inner charge into the field at A, for example at $\mechanical{r}=\quantity{4}{cm}$. That gives $\electric{k}(4.52\,\unit{nC})/(0.04\,\unit{m})^2=2.54\times10^4\,\unit{N\,C^{-1}}$, which is wrong: the inner surface lies outside the Gaussian surface for A, and a uniform spherical shell produces no field inside itself.

## Source

Kyle Kabasares, *Electricity and Magnetism (Physics 9H, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{\vec F}$ | $\unit{N}$ | Force | The force on a charge. |
| $\energy{U}$ | $\unit{J}$ | Electric potential energy | The interaction energy of the two charges. |
| $\electric{\vec E}$ | $\unit{V\,m^{-1}}$ | Electric field | The electric force per unit test charge. |
| $\electric{V}$ | $\unit{V}$ | Electric potential | The potential energy per unit test charge. |
| $\electric{q}$, $\electric{q}_1$, $\electric{q}_2$, $\electric{q}_3$ | $\unit{C}$ | Electric charge | The test or source charge in the electrostatic relations and examples. |
| $\electric{q}_A$, $\electric{q}_B$, $\electric{q}_C$ | $\unit{C}$ | Triangle charges | The charges at the vertices $A$, $B$, and $C$ of the equilateral triangle. |
| $\electric{Q}_1$, $\electric{Q}_2$ | $\unit{C}$ | Point charges | The charges $-2\electric{e}$ and $+2\electric{e}$ in the force example. |
| $\mechanical{r}$ | $\unit{m}$ | Radial distance | The distance from a source, axis, or center. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Position coordinates | The coordinates in the spatial derivatives. |
| $\electric{k}$ | $\unit{N\,m^2\,C^{-2}}$ | Coulomb constant | The coefficient in the inverse-square force law. |
| $\electric{\varepsilon}_0$ | $\unit{F\,m^{-1}}$ | Vacuum permittivity | The constant that sets the strength of the electric interaction in vacuum. |
| $\mechanical{d}$ | $\unit{m}$ | Proton separation | The distance between the two protons. |
| $\mechanical{m}_p$ | $\unit{kg}$ | Proton mass | The mass in the gravitational force and acceleration estimates. |
| $\mechanical{a}_{pe}$, $\mechanical{a}_{pg}$ | $\unit{m\,s^{-2}}$ | Proton accelerations | The accelerations due to the electric and gravitational forces. |
| $\mechanical{\vec F}_{C,\mathrm{net}}$ | $\unit{N}$ | Net force on charge C | The sum of the forces due to charges A and B. |
| $\mechanical{m}$ | $\unit{kg}$ | Object mass | The mass supported by the electric force or suspended by the string. |
| $\mechanical{g}$ | $\unit{m\,s^{-2}}$ | Gravitational acceleration | The acceleration used for weight and gravitational potential energy. |
| $\electric{e}$ | $\unit{C}$ | Elementary charge | The magnitude of the charge of an electron or proton. |
| $\mechanical{T}$ | $\unit{N}$ | String tension | The force exerted by the string on each suspended object. |
| $\electric{Q}$, $\electric{Q}_{\mathrm{tot}}$ | $\unit{C}$ | Total charge | The charge of the semicircular arc, the line, or the sphere. |
| $\electric{\lambda}$ | $\unit{C\,m^{-1}}$ | Linear charge density | The electric charge per unit length of the arc. |
| $\theta$ | $\unit{rad}$ | Angle | A geometric angle used for field components, flux, and work. |
| $\mechanical{a}$ | $\unit{m\,s^{-2}}$ | Acceleration | The force per unit mass of the ion or test object. |
| $\electric{\vec p}$ | $\unit{C\,m}$ | Electric dipole moment | The product of the positive charge magnitude and the displacement from the negative to the positive charge. |
| $\mechanical{s}$ | $\unit{m}$ | Dipole separation | The distance between the two charges of the dipole. |
| $\mechanical{L}$ | $\unit{m}$ | Length | The length of the line charge, or the edge length of the cube. |
| $\mechanical{A}$ | $\unit{m^2}$ | Area | The area of a charged surface or of the surface in the flux integral. |
| $\mechanical{V}$ | $\unit{m^3}$ | Volume | The volume over which the charge is distributed. |
| $\electric{\eta}$ | $\unit{C\,m^{-2}}$ | Surface charge density | The charge per unit area. |
| $\electric{\rho}$ | $\unit{C\,m^{-3}}$ | Volume charge density | The charge per unit volume. |
| $\electric{\Phi}$, $\electric{\Phi}_{E,\mathrm{net}}$ | $\unit{N\,m^2\,C^{-1}}$ | Electric flux | The surface integral of the normal electric field. |
| $\mechanical{\vec A}$ | $\unit{m^2}$ | Area vector | A vector normal to the surface with magnitude equal to the area. |
| $\electric{Q}_{\mathrm{inside}}$, $\electric{Q}_{\mathrm{enc}}$ | $\unit{C}$ | Enclosed charge | The net charge within the closed surface. |
| $\electric{Q}_{\mathrm{inner}}$, $\electric{Q}_{\mathrm{outer}}$ | $\unit{C}$ | Shell surface charges | The total charges on the inner and outer surfaces of the hollow sphere. |
| $\electric{E}_A$, $\electric{E}_B$, $\electric{E}_C$ | $\unit{N\,C^{-1}}$ | Hollow-sphere fields | The field magnitudes in the cavity, between the surfaces, and outside the hollow sphere. |
| $\electric{\vec E}_1$, $\electric{\vec E}_2$, $\electric{\vec E}_3$, $\electric{\vec E}_{\mathrm{net}}$ | $\unit{N\,C^{-1}}$ | Superposed fields | The fields of the individual charges and their vector sum. |
| $\mechanical{\vec\tau}$ | $\unit{N\,m}$ | Torque | The torque of a uniform field on a dipole. |
| $\mechanical{H}$ | $\unit{m}$ | Cylinder height | The axial length in the formula for the curved surface area. |
| $\mechanical{R}$ | $\unit{m}$ | Sphere radius | The radius of the uniformly charged sphere. |
| $\energy{W}$ | $\unit{J}$ | Work | The integral of force along the displacement. |
| $\mechanical{\vec r}$ | $\unit{m}$ | Position vector | Its differential gives the displacement along the work path. |
| $\electric{I}$, $\electric{I}_2$–$\electric{I}_6$ | $\unit{A}$ | Circuit currents | The current in the feed and each bridge branch. |
| $\circuit{R}_1$–$\circuit{R}_6$ | $\unit{\Omega}$ | Resistances | The resistances of the six elements in the bridge. |
| $\electric{V}_0$ | $\unit{V}$ | Source potential difference | The voltage across the source in the bridge sketch. |
| $\Delta\mechanical{r}$ | $\unit{m}$ | Displacement | The displacement along the path for a constant force. |

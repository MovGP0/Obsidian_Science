---
title: "Green’s theorem, surface integrals, and flux"
---

> [!TLDR]
> Relate planar circulation to curl, compute flux through surfaces, and apply the divergence theorem to closed boundaries.

## Worked lecture material

### 16.4 Green's theorem

For a positively oriented, simple, closed, piecewise smooth curve $C$ enclosing a region $D$, let $\mathbf F=\langle F_1,F_2\rangle$ have continuous first derivatives on an open set containing $D$ and its boundary. Green's theorem gives
$$
\oint_C\mathbf F\cdot d\mathbf r
=\iint_D\left(\frac{\partial F_2}{\partial x}-\frac{\partial F_1}{\partial y}\right)dA.
$$
The positive orientation of an outer boundary is counterclockwise. Reversing it changes the sign of the integral. The scalar expression under the double integral is the vorticity of a plane velocity field, or local circulation per unit area.

![[Kyle Kabasares - Calculus III - Vector Calculus - Green theorem rectangle boundary.png|**Fig. 142** A rectangular region has a boundary formed by four directed segments.]]

For a small rectangle, the boundary circulation is approximately its area $\Delta x\,\Delta y$ times the vorticity. Add the circulations of the rectangles in a partition. Each shared edge is traversed twice with opposite directions, so only the outer boundary contributes. The sum of the area contributions tends to the double integral.

![[Kyle Kabasares - Calculus III - Vector Calculus - Cancellation of interior edges.png|**Fig. 143** The interior edges cancel when the circulations of the three rectangles are added.]]

Green's theorem applies to nonconservative fields and needs a closed boundary. The next two examples compute each line integral in two ways: with Green's theorem and with a direct parametrization. The agreement of the two results is a check of the theorem.

#### Example 1: the field ⟨−y, x⟩ on the unit circle

Let $\mathbf F=\langle-y,x\rangle$ and let $C$ be the counterclockwise unit circle.

![[Kyle Kabasares - Calculus III - Vector Calculus - Unit circle circulation path.png|**Fig. 145** The unit circle is positively oriented for Green's theorem.]]

**Green's theorem.** The partial derivatives are $(F_2)_x=1$ and $(F_1)_y=-1$, so the vorticity is $1-(-1)=2$. Integrate it over the unit disk in polar coordinates:

$$
\oint_C\mathbf F\cdot d\mathbf r
=\int_0^{2\pi}\int_0^1 2r\,dr\,d\theta=2\pi.
$$

This is twice the area of the disk.

**Direct parametrization.** Use $\mathbf r(t)=\langle\cos t,\sin t\rangle$ for $0\le t\le2\pi$. Then $\mathbf F(\mathbf r(t))=\mathbf r'(t)=\langle-\sin t,\cos t\rangle$, so the field is tangent to the circle everywhere. Hence

$$
\oint_C\mathbf F\cdot d\mathbf r=\int_0^{2\pi}(\sin^2 t+\cos^2 t)\,dt=2\pi.
$$

Both methods give $2\pi$.

#### Example 2: an arc closed by a diameter

Let $\mathbf F=\langle-yx^2,y^2x\rangle$ and let $C_1$ be the upper unit semicircle from $(1,0)$ to $(-1,0)$. This curve is not closed, so Green's theorem does not apply to it directly.

![[Kyle Kabasares - Calculus III - Vector Calculus - Green theorem semicircle.png|**Fig. 144** The upper arc is traversed counterclockwise from angle zero to angle $\pi$.]]

**Green's theorem after closing the curve.** Add the diameter $C_2$ from $(-1,0)$ to $(1,0)$. Then $C_1$ and $C_2$ together are the positively oriented boundary of the upper half disk $D$. The scalar curl is $y^2-(-x^2)=x^2+y^2=r^2$. The field vanishes on $C_2$ because $y=0$ there. Thus

$$
\int_{C_1}\mathbf F\cdot d\mathbf r
=\iint_D(x^2+y^2)\,dA-\int_{C_2}\mathbf F\cdot d\mathbf r
=\int_0^\pi\int_0^1 r^3\,dr\,d\theta-0=\frac{\pi}{4}.
$$

In general, after closing an arc, subtract the line integral along the added path. Here that integral is zero, which makes the method fast.

![[Kyle Kabasares - Calculus III - Vector Calculus - Arc closed by diameter.png|**Fig. 146** The diameter $C_2$ closes the arc $C_1$ to form the boundary of the upper half disk.]]

**Direct parametrization.** Parametrize $C_1$ by $\mathbf r(t)=\langle\cos t,\sin t\rangle$ for $0\leq t\leq\pi$. Along the arc,

$$
\mathbf F(\mathbf r(t))=\langle-\sin t\cos^2 t,\ \sin^2 t\cos t\rangle,\qquad
\mathbf r'(t)=\langle-\sin t,\cos t\rangle.
$$

The dot product is $\sin^2t\cos^2t+\sin^2t\cos^2t=2\sin^2 t\cos^2 t=\tfrac12\sin^2(2t)$. Its integral on $[0,\pi]$ is $\tfrac12\cdot\tfrac{\pi}{2}=\pi/4$, the same result.

#### Curl and divergence

The two-dimensional curl is
$$
\begin{vmatrix}\partial_x&\partial_y\\F_1&F_2\end{vmatrix}
=(F_2)_x-(F_1)_y.
$$
In three dimensions,
$$
\nabla\times\mathbf F
=\langle (F_3)_y-(F_2)_z,\ (F_1)_z-(F_3)_x,\ (F_2)_x-(F_1)_y\rangle.
$$

The curl describes the local tendency of a velocity field to rotate a small marker placed in the flow. The divergence is the scalar
$$
\nabla\cdot\mathbf F
=\frac{\partial F_1}{\partial x}
+\frac{\partial F_2}{\partial y}
+\frac{\partial F_3}{\partial z}.
$$

At a point $(x_0,y_0,z_0)$, interpret $\mathbf F$ as a velocity field. Positive divergence indicates net local outflow, negative divergence indicates net local inflow, and zero divergence indicates that the two balance to first order.

#### Parametrized surfaces

Represent a surface by $\mathbf r(u,v)=\langle x(u,v),y(u,v),z(u,v)\rangle$. Holding one parameter fixed and varying the other traces a curve on the surface. The corresponding tangent vectors are
$$
\mathbf r_u=\langle x_u,y_u,z_u\rangle,\qquad
\mathbf r_v=\langle x_v,y_v,z_v\rangle.
$$
Where they are linearly independent, a normal is $\mathbf n=\mathbf r_u\times\mathbf r_v$. A unit normal is $\mathbf n/\lVert\mathbf n\rVert$. The magnitude of the cross product also determines the surface area element.

The order of the factors sets the direction of the normal: $\mathbf r_v\times\mathbf r_u=-\mathbf r_u\times\mathbf r_v$. Thus a parametrization can give an inward normal. Check the direction at one convenient point before a flux calculation.

![[Kyle Kabasares - Calculus III - Vector Calculus - Surface parameter curves.png|**Fig. 147** The two families of parameter curves trace a grid across the surface.]]

For an ellipsoid with semiaxes $1,3,3$, choose
$$
\mathbf r(u,v)=\langle\cos u\sin v,\ 3\sin u\sin v,\ 3\cos v\rangle.
$$
Then
$$
\begin{aligned}
\mathbf r_u&=\langle-\sin u\sin v,\ 3\cos u\sin v,\ 0\rangle,\\
\mathbf r_v&=\langle\cos u\cos v,\ 3\sin u\cos v,\ -3\sin v\rangle,\\
\mathbf r_u\times\mathbf r_v
&=\langle-9\cos u\sin^2v,\ -3\sin u\sin^2v,\ -3\sin v\cos v\rangle.
\end{aligned}
$$
At $(u,v)=(0,0)$ the cross product is zero because the parametrization is singular at the pole. At $(\pi/2,\pi/2)$ the surface point is $(0,3,0)$ and the cross product is $\langle0,-3,0\rangle$, directed along the negative $y$-axis. It points toward the center, so $\mathbf r_u\times\mathbf r_v$ is the **inward** normal for this parametrization. The reason is the angle convention: $v$ is measured down from the $z$-axis, so the pair $(u,v)$ has the opposite orientation to the usual (longitude, latitude) pair.

![[Kyle Kabasares - Calculus III - Vector Calculus - Ellipsoid surface example.png|**Fig. 148** The ellipsoid extends one unit along its short semiaxis and three along each of the other two semiaxes.]]

A parameter rectangle with sides $\Delta u$ and $\Delta v$ maps to a small surface patch. Its area is approximately $\lVert\mathbf r_u\times\mathbf r_v\rVert\,\Delta u\,\Delta v$. In the limit the surface element and the total area are
$$
dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv,\qquad
\iint_S dS=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv,
$$
where $D$ is the parameter domain for a parametrization that covers the surface once.

For a graph $z=f(x,y)$, take $\mathbf r(u,v)=\langle u,v,f(u,v)\rangle$. Then
$$
\mathbf r_u=\langle1,0,f_u\rangle,\qquad
\mathbf r_v=\langle0,1,f_v\rangle,\qquad
\mathbf r_u\times\mathbf r_v=\langle-f_u,-f_v,1\rangle.
$$
The area is $\iint_D\sqrt{1+f_u^2+f_v^2}\,du\,dv$.

### 16.7 Surface integrals

The double integral $\iint_D f(x,y)\,dx\,dy$ integrates over a flat domain. The same idea extends to curved surfaces using the surface area element.

Surface integrals can add population density over Earth to obtain total population, integrate over the ocean to find its area and fraction of the surface, or compute the area-weighted average of atmospheric pressure. A scalar surface integral $\iint_S f\,dS$ is the limit of sums of $f$ sampled on each surface patch times the local patch area $\Delta S$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Spherical surface partition.png|**Fig. 149** A grid divides the sphere into small patches whose areas weight the sampled values.]]

To compute the integral, parametrize the surface by $\mathbf r(u,v)$, substitute $(x(u,v),y(u,v),z(u,v))$ into $f$, and express $dS$ in terms of $u$ and $v$:
$$
\iint_S f\,dS
=\iint_D f(\mathbf r(u,v))\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.
$$

For the example $f(x,y,z)=x^2$ on the sphere of radius 3, take the spherical angles $u=\theta$ and $v=\phi$:
$$
\mathbf r(u,v)=\langle3\cos u\sin v,\ 3\sin u\sin v,\ 3\cos v\rangle,
\qquad 0\leq u\leq2\pi,\quad 0\leq v\leq\pi.
$$

For the sphere of radius 3, the parameter derivatives are
$$
\begin{aligned}
\mathbf r_u&=\langle-3\sin u\sin v,\ 3\cos u\sin v,\ 0\rangle,\\
\mathbf r_v&=\langle3\cos u\cos v,\ 3\sin u\cos v,\ -3\sin v\rangle.
\end{aligned}
$$
As in the next section, $\lVert\mathbf r_u\times\mathbf r_v\rVert=9\sin v$, and $x^2=9\cos^2u\sin^2v$. Thus

$$
\iint_S x^2\,dS=\int_0^\pi\int_0^{2\pi}81\cos^2u\sin^3v\,du\,dv
=81\cdot\pi\cdot\frac43=108\pi.
$$

A symmetry argument confirms this. On the sphere $x^2+y^2+z^2=9$, and the three coordinates are equivalent, so $\iint_S x^2\,dS$ is one third of $\iint_S 9\,dS=9\cdot36\pi$. This gives $\tfrac13\cdot9\cdot36\pi=108\pi$.

### Review of surfaces

For sections 16.6–16.7, parametrize the surface by $\mathbf r(u,v)=\langle x(u,v),y(u,v),z(u,v)\rangle$. The area element is $dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv$. The corresponding unit normal is
$$
\widehat{\mathbf n}
=\frac{\mathbf r_u\times\mathbf r_v}{\lVert\mathbf r_u\times\mathbf r_v\rVert}
$$
for the orientation determined by that cross product.

A scalar surface integral is $\iint_S f(x,y,z)\,dS$, and taking $f=1$ gives the area. The flux of a vector field is $\iint_S \mathbf F\cdot\widehat{\mathbf n}\,dS$. In each case, parametrize the surface and substitute its coordinates into the scalar or vector field. Compute $dS$ in terms of $u,v$ and choose the appropriate normal for a flux.

A scalar surface integral can give the total amount of a pollutant from its density per unit area on Earth's surface. On a sphere of radius $R$, choose
$$
\mathbf r(\theta,\phi)
=\langle R\cos\theta\sin\phi,\ R\sin\theta\sin\phi,\ R\cos\phi\rangle.
$$
The parameter derivatives are
$$
\begin{aligned}
\mathbf r_\theta&=\langle-R\sin\theta\sin\phi,\ R\cos\theta\sin\phi,\ 0\rangle,\\
\mathbf r_\phi&=\langle R\cos\theta\cos\phi,\ R\sin\theta\cos\phi,\ -R\sin\phi\rangle.
\end{aligned}
$$
Their cross product is
$$
\mathbf r_\theta\times\mathbf r_\phi
=-R^2\langle\cos\theta\sin^2\phi,\ \sin\theta\sin^2\phi,\ \sin\phi\cos\phi\rangle
=-R^2\sin\phi\,\frac{\mathbf r}{R}.
$$
The vector in angle brackets is $\sin\phi$ times the outward unit vector $\mathbf r/R$. Because of the minus sign, $\mathbf r_\theta\times\mathbf r_\phi$ points **inward**. The reversed product $\mathbf r_\phi\times\mathbf r_\theta$ points outward. The solar-wind example below uses it for this reason.

Its magnitude is $R^2\sin\phi$ for $0\leq\phi\leq\pi$, so $dS=R^2\sin\phi\,d\theta\,d\phi$. For the example $f(x,y,z)=z^2$, the integrand on the sphere is $R^2\cos^2\phi$ and the integral is
$$
\iint_S z^2\,dS=\int_0^\pi\int_0^{2\pi}
(R^2\cos^2\phi)(R^2\sin\phi)\,d\theta\,d\phi
=2\pi R^4\left[-\frac{\cos^3\phi}{3}\right]_0^\pi=\frac{4\pi R^4}{3}.
$$
The symmetry argument gives the same value: $\tfrac13R^2\cdot4\pi R^2$.

### 16.7 Flux

Flux measures how much of a vector field passes through a surface. For a field $\mathbf F=\langle F_1,F_2,F_3\rangle$ and a chosen unit normal $\widehat{\mathbf n}$, the relevant component is $\mathbf F\cdot\widehat{\mathbf n}$. The parametrization provides both the normal $\widehat{\mathbf n}=(\mathbf r_u\times\mathbf r_v)/\lVert\mathbf r_u\times\mathbf r_v\rVert$ and the area element $dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv$.

The flux through an oriented surface is $\iint_S \mathbf F\cdot\widehat{\mathbf n}\,dS$. The dot product gives flux per unit area. For a compatible parametrization, the oriented area element $\widehat{\mathbf n}\,dS$ equals the corresponding cross product of the two tangent derivatives times the parameter area element.

In the solar-wind example, take $\mathbf F=\langle-x+y,-x-y,z\rangle$ and model Earth by a sphere of radius 7:
$$
\begin{aligned}
\mathbf r(\theta,\phi)&=7\langle\cos\theta\sin\phi,\sin\theta\sin\phi,\cos\phi\rangle,\\
\mathbf r_\theta&=7\langle-\sin\theta\sin\phi,\cos\theta\sin\phi,0\rangle,\\
\mathbf r_\phi&=7\langle\cos\theta\cos\phi,\sin\theta\cos\phi,-\sin\phi\rangle.
\end{aligned}
$$
The outward oriented cross product is $\mathbf r_\phi\times\mathbf r_\theta$. On the sphere the field is
$$
7\langle(-\cos\theta+\sin\theta)\sin\phi,\ -(\cos\theta+\sin\theta)\sin\phi,\ \cos\phi\rangle.
$$
The mixed terms cancel in the dot product, giving the outward flux
$$
\int_0^\pi\int_0^{2\pi}7^3\sin\phi(\cos^2\phi-\sin^2\phi)\,d\theta\,d\phi
=-\frac{4\pi 7^3}{3}.
$$
The flux is negative, so the net flow is into the sphere: the inward flux is $4\pi 7^3/3$. The divergence theorem below confirms this value. Here $\nabla\cdot\mathbf F=-1-1+1=-1$, so the outward flux is $-\operatorname{vol}(V)=-\tfrac43\pi7^3$.

For a sphere of arbitrary radius $R$, the same angular parametrization gives the outward unit normal $\langle\cos\theta\sin\phi,\sin\theta\sin\phi,\cos\phi\rangle$ and $dS=R^2\sin\phi\,d\theta\,d\phi$.

On the side of a cylinder of radius $R$,
$$
\mathbf r(\theta,z)=\langle R\cos\theta,R\sin\theta,z\rangle,\qquad
\widehat{\mathbf n}=\langle\cos\theta,\sin\theta,0\rangle,\qquad
dS=R\,d\theta\,dz.
$$
For the graph $z=f(x,y)$, the parametrization $\mathbf r(x,y)=\langle x,y,f(x,y)\rangle$ has upward normal $\langle-f_x,-f_y,1\rangle$ before normalization and area element $dS=\sqrt{1+f_x^2+f_y^2}\,dx\,dy$.

### Divergence theorem

The divergence $\nabla\cdot\mathbf F=(F_1)_x+(F_2)_y+(F_3)_z$ measures net outward flux per unit volume in the limit near a point.

Computing the flux through a box face by face requires six double integrals. In the sketch, the six outward unit normals, in order, are
$$
\langle-1,0,0\rangle,\quad \langle0,1,0\rangle,\quad
\langle1,0,0\rangle,\quad \langle0,-1,0\rangle,\quad
\langle0,0,1\rangle,\quad \langle0,0,-1\rangle.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Outward normals of a box.png|**Fig. 150** Each of the six faces contributes a flux with its own outward normal.]]

For a box centered at the origin, face 1 lies at $x=-\Delta x/2$, with outward normal $\langle-1,0,0\rangle$. Its flux element is $-F_1(-\Delta x/2,y,z)\,dy\,dz$.

The flux through the negative $x$ face of the centered box is
$$
\int_{-\Delta z/2}^{\Delta z/2}\int_{-\Delta y/2}^{\Delta y/2}
-F_1(-\Delta x/2,y,z)\,dy\,dz.
$$
It is approximately the normal component at a sample point times $\Delta y\,\Delta z$.

If $\mathbf F$ is continuously differentiable on a neighborhood of a solid $V$ bounded by a closed piecewise smooth surface $S$, the divergence theorem gives
$$
\iiint_V\nabla\cdot\mathbf F\,dV
=\iint_S\mathbf F\cdot\widehat{\mathbf n}\,dS
$$
with the outward orientation.

![[Kyle Kabasares - Calculus III - Vector Calculus - Closed surface outward direction.png|**Fig. 151** The normal on the boundary of the solid points outward.]]

Find the outward flux through the sphere of radius 2 centered at the origin for
$$
\mathbf F(x,y,z)=\langle x^2+x+1+y,\ 3y-2xy+4z,\ z^2+e^{xy}\rangle.
$$
The divergence is $(1+2x)+(3-2x)+2z=4+2z$. The $2z$ contribution integrates to zero by reflection symmetry. Hence
$$
\iiint_V(4+2z)\,dV=4\left(\frac{4\pi}{3}\cdot2^3\right)=\frac{128\pi}{3}.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Divergence theorem sphere.png|**Fig. 152** The sphere encloses the ball used for the volume integral.]]

For the curved hemisphere $S$ on $x^2+y^2+z^2=9$ with $y\leq0$, close the surface with the disk $D$ in the plane $y=0$. The divergence theorem gives
$$
\iint_S\mathbf F\cdot\widehat{\mathbf n}\,dS
=\iiint_V\nabla\cdot\mathbf F\,dV-\iint_D\mathbf F\cdot\widehat{\mathbf n}\,dS.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Hemisphere closed by disk.png|**Fig. 153** The curved hemisphere and a flat disk together enclose the half-ball.]]

The field is $\mathbf F=\langle4x-z^2,(y-1)^2,\sin y+z\rangle$, with divergence $4+2(y-1)+1=3+2y$. The constant part integrates to $3\operatorname{vol}(V)=54\pi$. The angular bounds are $0\leq\phi\leq\pi$, $\pi\leq\theta\leq2\pi$, and $0\leq\rho\leq3$. The $2y$ part contributes
$$
\int_\pi^{2\pi}\int_0^\pi\int_0^3 2\rho^3\sin\theta\sin^2\phi\,d\rho\,d\phi\,d\theta
=-\frac{81\pi}{2}.
$$
Thus the closed surface has flux $27\pi/2$. The disk's outward normal is $\langle0,1,0\rangle$, so its flux is $\iint_D(0-1)^2\,dA=9\pi$. The curved hemisphere contributes the difference $9\pi/2$. The disk lies in the plane $y=0$, where $x^2+z^2\le9$. (The sketch labels this plane $x=0$.)

```graph3d
bounds: [-1.6, 1.15, 1.6, -1.15]
bounds3d: [[-4.4, 4.4], [-4.4, 4.4], [-4.4, 4.4]]
height: 460
width: 640
axis: false
drag: true
showNavigation: false
keepAspectRatio: false
att3d:
  projection: parallel
  axesPosition: none
  xPlaneRear: {visible: false}
  yPlaneRear: {visible: false}
  zPlaneRear: {visible: false}
  az: {slider: {start: 0.75, visible: false}, pointer: {enabled: true}}
  el: {slider: {start: 0.3, visible: false}, pointer: {enabled: true}}
elements: [
  {"type": "line3d", "def": [[0, 0, 0], [4.2, 0, 0]], "att": {"strokeColor": "#555555", "strokeWidth": 1.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[0, 0, 0], [0, 4.2, 0]], "att": {"strokeColor": "#555555", "strokeWidth": 1.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[0, 0, 0], [0, 0, 4.2]], "att": {"strokeColor": "#555555", "strokeWidth": 1.5, "lastArrow": true, "fixed": true}},
  {"type": "curve3d", "def": [[3.0, 2.9886, 2.9544, 2.8978, 2.8191, 2.7189, 2.5981, 2.4575, 2.2981, 2.1213, 1.9284, 1.7207, 1.5, 1.2679, 1.0261, 0.7765, 0.5209, 0.2615, 0.0, -0.2615, -0.5209, -0.7765, -1.0261, -1.2679, -1.5, -1.7207, -1.9284, -2.1213, -2.2981, -2.4575, -2.5981, -2.7189, -2.8191, -2.8978, -2.9544, -2.9886, -3.0, -2.9886, -2.9544, -2.8978, -2.8191, -2.7189, -2.5981, -2.4575, -2.2981, -2.1213, -1.9284, -1.7207, -1.5, -1.2679, -1.0261, -0.7765, -0.5209, -0.2615, -0.0, 0.2615, 0.5209, 0.7765, 1.0261, 1.2679, 1.5, 1.7207, 1.9284, 2.1213, 2.2981, 2.4575, 2.5981, 2.7189, 2.8191, 2.8978, 2.9544, 2.9886, 3.0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0.0, 0.2615, 0.5209, 0.7765, 1.0261, 1.2679, 1.5, 1.7207, 1.9284, 2.1213, 2.2981, 2.4575, 2.5981, 2.7189, 2.8191, 2.8978, 2.9544, 2.9886, 3.0, 2.9886, 2.9544, 2.8978, 2.8191, 2.7189, 2.5981, 2.4575, 2.2981, 2.1213, 1.9284, 1.7207, 1.5, 1.2679, 1.0261, 0.7765, 0.5209, 0.2615, 0.0, -0.2615, -0.5209, -0.7765, -1.0261, -1.2679, -1.5, -1.7207, -1.9284, -2.1213, -2.2981, -2.4575, -2.5981, -2.7189, -2.8191, -2.8978, -2.9544, -2.9886, -3.0, -2.9886, -2.9544, -2.8978, -2.8191, -2.7189, -2.5981, -2.4575, -2.2981, -2.1213, -1.9284, -1.7207, -1.5, -1.2679, -1.0261, -0.7765, -0.5209, -0.2615, -0.0]], "att": {"strokeColor": "#16a34a", "strokeWidth": 2.5, "fillColor": "#86efac", "fillOpacity": 0.35, "fixed": true}},
  {"type": "curve3d", "def": [[0.0, 0.1962, 0.3916, 0.5853, 0.7765, 0.9643, 1.1481, 1.3269, 1.5, 1.6667, 1.8263, 1.978, 2.1213, 2.2555, 2.3801, 2.4944, 2.5981, 2.6906, 2.7716, 2.8408, 2.8978, 2.9424, 2.9743, 2.9936, 3.0], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[0.0, 0.1387, 0.2769, 0.4138, 0.549, 0.6819, 0.8118, 0.9382, 1.0607, 1.1785, 1.2914, 1.3987, 1.5, 1.5949, 1.683, 1.7638, 1.8371, 1.9026, 1.9598, 2.0087, 2.049, 2.0806, 2.1032, 2.1168, 2.1213], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [0.0, 0.1387, 0.2769, 0.4138, 0.549, 0.6819, 0.8118, 0.9382, 1.0607, 1.1785, 1.2914, 1.3987, 1.5, 1.5949, 1.683, 1.7638, 1.8371, 1.9026, 1.9598, 2.0087, 2.049, 2.0806, 2.1032, 2.1168, 2.1213]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [0.0, 0.1962, 0.3916, 0.5853, 0.7765, 0.9643, 1.1481, 1.3269, 1.5, 1.6667, 1.8263, 1.978, 2.1213, 2.2555, 2.3801, 2.4944, 2.5981, 2.6906, 2.7716, 2.8408, 2.8978, 2.9424, 2.9743, 2.9936, 3.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[-0.0, -0.1387, -0.2769, -0.4138, -0.549, -0.6819, -0.8118, -0.9382, -1.0607, -1.1785, -1.2914, -1.3987, -1.5, -1.5949, -1.683, -1.7638, -1.8371, -1.9026, -1.9598, -2.0087, -2.049, -2.0806, -2.1032, -2.1168, -2.1213], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [0.0, 0.1387, 0.2769, 0.4138, 0.549, 0.6819, 0.8118, 0.9382, 1.0607, 1.1785, 1.2914, 1.3987, 1.5, 1.5949, 1.683, 1.7638, 1.8371, 1.9026, 1.9598, 2.0087, 2.049, 2.0806, 2.1032, 2.1168, 2.1213]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[-0.0, -0.1962, -0.3916, -0.5853, -0.7765, -0.9643, -1.1481, -1.3269, -1.5, -1.6667, -1.8263, -1.978, -2.1213, -2.2555, -2.3801, -2.4944, -2.5981, -2.6906, -2.7716, -2.8408, -2.8978, -2.9424, -2.9743, -2.9936, -3.0], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[-0.0, -0.1387, -0.2769, -0.4138, -0.549, -0.6819, -0.8118, -0.9382, -1.0607, -1.1785, -1.2914, -1.3987, -1.5, -1.5949, -1.683, -1.7638, -1.8371, -1.9026, -1.9598, -2.0087, -2.049, -2.0806, -2.1032, -2.1168, -2.1213], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [-0.0, -0.1387, -0.2769, -0.4138, -0.549, -0.6819, -0.8118, -0.9382, -1.0607, -1.1785, -1.2914, -1.3987, -1.5, -1.5949, -1.683, -1.7638, -1.8371, -1.9026, -1.9598, -2.0087, -2.049, -2.0806, -2.1032, -2.1168, -2.1213]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[-0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0, -0.0], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [-0.0, -0.1962, -0.3916, -0.5853, -0.7765, -0.9643, -1.1481, -1.3269, -1.5, -1.6667, -1.8263, -1.978, -2.1213, -2.2555, -2.3801, -2.4944, -2.5981, -2.6906, -2.7716, -2.8408, -2.8978, -2.9424, -2.9743, -2.9936, -3.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[0.0, 0.1387, 0.2769, 0.4138, 0.549, 0.6819, 0.8118, 0.9382, 1.0607, 1.1785, 1.2914, 1.3987, 1.5, 1.5949, 1.683, 1.7638, 1.8371, 1.9026, 1.9598, 2.0087, 2.049, 2.0806, 2.1032, 2.1168, 2.1213], [-3.0, -2.9936, -2.9743, -2.9424, -2.8978, -2.8408, -2.7716, -2.6906, -2.5981, -2.4944, -2.3801, -2.2555, -2.1213, -1.978, -1.8263, -1.6667, -1.5, -1.3269, -1.1481, -0.9643, -0.7765, -0.5853, -0.3916, -0.1962, -0.0], [-0.0, -0.1387, -0.2769, -0.4138, -0.549, -0.6819, -0.8118, -0.9382, -1.0607, -1.1785, -1.2914, -1.3987, -1.5, -1.5949, -1.683, -1.7638, -1.8371, -1.9026, -1.9598, -2.0087, -2.049, -2.0806, -2.1032, -2.1168, -2.1213]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[1.5, 1.4918, 1.4672, 1.4266, 1.3703, 1.299, 1.2135, 1.1147, 1.0037, 0.8817, 0.75, 0.6101, 0.4635, 0.3119, 0.1568, 0.0, -0.1568, -0.3119, -0.4635, -0.6101, -0.75, -0.8817, -1.0037, -1.1147, -1.2135, -1.299, -1.3703, -1.4266, -1.4672, -1.4918, -1.5, -1.4918, -1.4672, -1.4266, -1.3703, -1.299, -1.2135, -1.1147, -1.0037, -0.8817, -0.75, -0.6101, -0.4635, -0.3119, -0.1568, -0.0, 0.1568, 0.3119, 0.4635, 0.6101, 0.75, 0.8817, 1.0037, 1.1147, 1.2135, 1.299, 1.3703, 1.4266, 1.4672, 1.4918, 1.5], [-2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981, -2.5981], [0.0, 0.1568, 0.3119, 0.4635, 0.6101, 0.75, 0.8817, 1.0037, 1.1147, 1.2135, 1.299, 1.3703, 1.4266, 1.4672, 1.4918, 1.5, 1.4918, 1.4672, 1.4266, 1.3703, 1.299, 1.2135, 1.1147, 1.0037, 0.8817, 0.75, 0.6101, 0.4635, 0.3119, 0.1568, 0.0, -0.1568, -0.3119, -0.4635, -0.6101, -0.75, -0.8817, -1.0037, -1.1147, -1.2135, -1.299, -1.3703, -1.4266, -1.4672, -1.4918, -1.5, -1.4918, -1.4672, -1.4266, -1.3703, -1.299, -1.2135, -1.1147, -1.0037, -0.8817, -0.75, -0.6101, -0.4635, -0.3119, -0.1568, -0.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "curve3d", "def": [[2.5981, 2.5838, 2.5413, 2.4709, 2.3735, 2.25, 2.1019, 1.9307, 1.7385, 1.5271, 1.299, 1.0567, 0.8028, 0.5402, 0.2716, 0.0, -0.2716, -0.5402, -0.8028, -1.0567, -1.299, -1.5271, -1.7385, -1.9307, -2.1019, -2.25, -2.3735, -2.4709, -2.5413, -2.5838, -2.5981, -2.5838, -2.5413, -2.4709, -2.3735, -2.25, -2.1019, -1.9307, -1.7385, -1.5271, -1.299, -1.0567, -0.8028, -0.5402, -0.2716, -0.0, 0.2716, 0.5402, 0.8028, 1.0567, 1.299, 1.5271, 1.7385, 1.9307, 2.1019, 2.25, 2.3735, 2.4709, 2.5413, 2.5838, 2.5981], [-1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5, -1.5], [0.0, 0.2716, 0.5402, 0.8028, 1.0567, 1.299, 1.5271, 1.7385, 1.9307, 2.1019, 2.25, 2.3735, 2.4709, 2.5413, 2.5838, 2.5981, 2.5838, 2.5413, 2.4709, 2.3735, 2.25, 2.1019, 1.9307, 1.7385, 1.5271, 1.299, 1.0567, 0.8028, 0.5402, 0.2716, 0.0, -0.2716, -0.5402, -0.8028, -1.0567, -1.299, -1.5271, -1.7385, -1.9307, -2.1019, -2.25, -2.3735, -2.4709, -2.5413, -2.5838, -2.5981, -2.5838, -2.5413, -2.4709, -2.3735, -2.25, -2.1019, -1.9307, -1.7385, -1.5271, -1.299, -1.0567, -0.8028, -0.5402, -0.2716, -0.0]], "att": {"strokeColor": "#2455e6", "strokeWidth": 1.2, "fixed": true}},
  {"type": "line3d", "def": [[0.0, -3.0, 0.0], [0.0, -4.3, 0.0]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[1.5, -2.1213, 1.5], [2.15, -3.0406, 2.15]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[-1.5, -2.1213, -1.5], [-2.15, -3.0406, -2.15]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[-1.8371, -1.5, 1.8371], [-2.6332, -2.15, 2.6332]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[0, 0, 0], [0, 1.3, 0]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[1.6, 0, 1.2], [1.6, 1.3, 1.2]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "line3d", "def": [[-1.4, 0, -1.4], [-1.4, 1.3, -1.4]], "att": {"strokeColor": "#dc2626", "strokeWidth": 2.5, "lastArrow": true, "fixed": true}},
  {"type": "text3d", "def": [[0, -4.6, 0.25], "n"], "att": {"fontSize": 16, "fixed": true, "strokeColor": "#dc2626"}},
  {"type": "text3d", "def": [[0, 1.5, 0.3], "n"], "att": {"fontSize": 16, "fixed": true, "strokeColor": "#dc2626"}},
  {"type": "text3d", "def": [[2.0, 0.2, -2.9], "D (y = 0)"], "att": {"fontSize": 15, "fixed": true, "strokeColor": "#16a34a"}},
  {"type": "text3d", "def": [[3.3, -2.4, 0.8], "S (y ≤ 0)"], "att": {"fontSize": 15, "fixed": true, "strokeColor": "#2455e6"}},
  {"type": "text3d", "def": [[4.35, 0, 0], "x"], "att": {"fontSize": 15, "fixed": true}},
  {"type": "text3d", "def": [[0, 4.35, 0], "y"], "att": {"fontSize": 15, "fixed": true}},
  {"type": "text3d", "def": [[0, 0, 4.35], "z"], "att": {"fontSize": 15, "fixed": true}}
]
```

**Fig. 153b** The curved hemisphere $S$ ($x^2+y^2+z^2=9$, $y\le0$, blue) and the disk $D$ in the plane $y=0$ (green) enclose the half-ball. The outward normals (red) point away from the center on $S$ and in the $+y$ direction on $D$. Drag to rotate the plot.

### Midterm review

Problem 2 asks for the absolute maximum of $f(x,y)=2x+2y-x^2-3y^2$ on the triangle bounded by $y=x$, $y=0$, and $x=3$. The equations $f_x=2-2x=0$ and $f_y=2-6y=0$ give $(1,1/3)$. For the second derivative test, $D=f_{xx}f_{yy}-f_{xy}^2$. If $D>0$, the sign of $f_{xx}$ distinguishes a local minimum from a local maximum. If $D<0$, the point is a saddle, and if $D=0$, the test is inconclusive. Here $D=12$ and $f_{xx}=-2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Triangular optimization domain.png|**Fig. 154** The triangle has vertices $(0,0)$, $(3,0)$, and $(3,3)$.]]

On the edge $y=0$, $f(x,0)=2x-x^2$ has its critical point at $(1,0)$, with $f(1,0)=1$. On $x=3$, $f(3,y)=-3+2y-3y^2$ has its critical point at $y=1/3$, with $f(3,1/3)=-8/3$. On $y=x$, $f(x,x)=4x-4x^2$ has its critical point at $x=1/2$, with $f(1/2,1/2)=1$. The vertices give $f(0,0)=0$, $f(3,0)=-3$, and $f(3,3)=-24$. The largest candidate is the interior point: the absolute maximum is $f(1,1/3)=4/3$. It also follows by writing $f=4/3-(x-1)^2-3(y-1/3)^2$.

Problem 5 sets up the mass integral for the part of the unit ball above the cone $z=r$, with density $3-z^2-r^2$. The cone meets the sphere where $r=\sqrt{1-r^2}$, so the cylindrical setup is
$$
\mechanical{M}
=\int_0^{2\pi}\int_0^{1/\sqrt2}\int_r^{\sqrt{1-r^2}}r(3-z^2-r^2)\,dz\,dr\,d\theta.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Unit sphere and cone section.png|**Fig. 155** A cross-section shows the cone below the spherical boundary.]]

For the mass example in spherical coordinates, the bounds are $0\leq\rho\leq1$, $0\leq\phi\leq\pi/4$, and $0\leq\theta\leq2\pi$. The density becomes $3-\rho^2$, so
$$
\mechanical{M}
=\int_0^{\pi/4}\int_0^{2\pi}\int_0^1
(3-\rho^2)\rho^2\sin\phi\,d\rho\,d\theta\,d\phi.
$$

![[Kyle Kabasares - Calculus III - Vector Calculus - Spherical angle of the cone.png|**Fig. 156** The inclination $\phi$ is measured from the vertical axis to the ray within the cone.]]

### Change of variables

#### Worksheet 11, problem 3

Integrate $f(x,y)=(y-3x)(2x+y)^2$ over the quadrilateral with vertices $(0,0)$, $(1,3)$, $(0,5)$, and $(-1,2)$ using a change of variables.

![[Kyle Kabasares - Calculus III - Vector Calculus - Worksheet quadrilateral.png|**Fig. 157** The four edges lie on $y=3x$, $y=3x+5$, $y=-2x$, and $y=-2x+5$.]]

Choose $u=y+2x$ and $v=y-3x$. The pairs of opposite sides become $u=0,5$ and $v=0,5$. The transformed integrand before the area factor is $vu^2$.

![[Kyle Kabasares - Calculus III - Vector Calculus - Worksheet transformed square.png|**Fig. 158** The quadrilateral maps to the square $[0,5]\times[0,5]$.]]

Solve for $x$ and $y$: subtracting gives $u-v=5x$, and then $y=u-2x$. Thus

$$
x=\frac{u-v}{5},\qquad y=\frac{3u+2v}{5},\qquad
J=\begin{vmatrix}x_u&x_v\\y_u&y_v\end{vmatrix}
=\begin{vmatrix}1/5&-1/5\\3/5&2/5\end{vmatrix}=\frac{2}{25}+\frac{3}{25}=\frac15.
$$

With $dA=|J|\,du\,dv=\tfrac15\,du\,dv$,

$$
\iint_D(y-3x)(2x+y)^2\,dA=\frac15\int_0^5\int_0^5vu^2\,dv\,du
=\frac15\cdot\frac{25}{2}\cdot\frac{125}{3}=\frac{625}{6}.
$$

#### Cofactor expansion of a $3\times3$ determinant

The cofactor signs form a checkerboard:
$$
\begin{pmatrix}
+&-&+\\
-&+&-\\
+&-&+
\end{pmatrix}.
$$
Expanding along the first row gives
$$
J=\begin{vmatrix}
1&2&3\\
4&5&6\\
7&8&9
\end{vmatrix}
=1(5\cdot9-6\cdot8)-2(4\cdot9-6\cdot7)+3(4\cdot8-5\cdot7)=0.
$$

## Source

Kyle Kabasares, *Calculus III - Vector Calculus (Math 23, UC Merced 2014)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\mechanical{M}$ | $\unit{kg}$ | Total mass | Integral of the density over the solid. |

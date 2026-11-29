---
title: "Metric tensor of the universe"
---

> [!TLDR]
> In a homogeneous, isotropic and spatially flat universe, the metric is $g_{00}=-\mechanical{c}^2$ and $g_{ij}=a(t)^2\delta_{ij}$. The scale factor $a(t)$ stretches all distances between fixed comoving points by the same factor.

## Why a scale factor

On large scales, the universe looks the same at every place (homogeneity) and in every direction (isotropy). Galaxies move away from each other, and the recession speed is proportional to the distance. The simplest metric that agrees with these facts uses one function of time, the scale factor $a(t)$. It multiplies all spatial distances by the same amount.

Assumptions:

- The spatial sections are flat (no curvature term).
- The coordinates are $x^0=t$ (cosmic time, in seconds) and comoving Cartesian coordinates $x^1,x^2,x^3$ (in metres). A galaxy without peculiar motion keeps constant comoving coordinates.
- The sign convention is $(-,+,+,+)$.

## The metric

The **metric tensor of the universe** has the components

$$
g_{00}=-\mechanical{c}^2,\qquad g_{0i}=0,\qquad g_{ij}=a(t)^2\,\delta_{ij}.
$$

The Kronecker delta $\delta_{ij}$ is $1$ for $i=j$ and $0$ otherwise. In three dimensions it is the identity matrix:

$$
\delta=\begin{pmatrix}
1&0&0\
0&1&0\
0&0&1
\end{pmatrix}.
$$

Therefore the full metric is diagonal:

$$
g=\begin{pmatrix}
-\mechanical{c}^2 & 0 & 0 & 0\
0 & a(t)^2 & 0 & 0\
0 & 0 & a(t)^2 & 0\
0 & 0 & 0 & a(t)^2
\end{pmatrix}.
$$

The line element $ds^2=g_{\mu\nu}\,dx^\mu dx^\nu$ is then

$$
ds^2=-\mechanical{c}^2\,dt^2+a(t)^2\left(d\mechanical{x}^2+d\mechanical{y}^2+d\mechanical{z}^2\right).
$$

Interpretation:

- At a fixed time ($dt=0$), the physical distance between two comoving points is $a(t)$ times their comoving distance. When $a$ doubles, all such distances double.
- For a clock at rest in comoving coordinates ($d\mechanical{x}=d\mechanical{y}=d\mechanical{z}=0$), $ds^2=-\mechanical{c}^2dt^2$. Thus $t$ is the proper time of comoving observers.
- In units with $\mechanical{c}=1$, or with $x^0=\mechanical{c}t$, the time component becomes $g_{00}=-1$. [[General relativity and the expanding-universe metric#Metric of the expanding universe]] uses this convention. Use one convention in a calculation and do not mix them.

## Scale factor near today

The scale factor is normalized so that $a=1$ today. The Hubble parameter is the fractional expansion rate, $H(t)=\dot a/a$. Its present value is $H_0$. Near the present time, a first-order Taylor expansion gives

$$
a(t)\approx1+H_0\,t=1+\frac{t}{\tau}.
$$

Here $t$ is measured from now, so $a(0)=1$. This linear form is valid only for $|t|\ll\tau$. It is not the general expansion law, because $H$ changes with time. The Friedmann equations give the full $a(t)$.

The Hubble time is $\tau=1/H_0$. For $H_0\approx\quantity{70}{km\,s^{-1}\,Mpc^{-1}}$:

$$
\tau=\frac{1}{H_0}\approx\quantity{13.97\times10^{9}}{yr}.
$$

Example: $\quantity{1}{Mpc}=\quantity{3.086\times10^{19}}{km}$. Thus $H_0=70/(3.086\times10^{19})\,\unit{s^{-1}}=\quantity{2.27\times10^{-18}}{s^{-1}}$, and $1/H_0=\quantity{4.41\times10^{17}}{s}\approx\quantity{13.97}{Gyr}$.

The Hubble time is close to the measured age of the universe, about $\quantity{13.8}{Gyr}$. This agreement depends on the present mixture of matter and dark energy. It is not a general identity.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $g_{\mu\nu}$ | — | Metric tensor | Components that convert coordinate differentials into the spacetime interval. $g_{00}$ has unit $\unit{m^2\,s^{-2}}$ and $g_{ij}$ is dimensionless here. |
| $ds^2$ | $\unit{m^2}$ | Squared spacetime interval | Invariant interval between two nearby events. |
| $t$ | $\unit{s}$ | Cosmic time | Proper time of comoving observers. In the Taylor expansion, it is measured from today. |
| $\mechanical{x}$, $\mechanical{y}$, $\mechanical{z}$ | $\unit{m}$ | Comoving coordinates | Spatial coordinates that stay constant for a galaxy without peculiar motion. |
| $a(t)$ | $1$ | Scale factor | Ratio of a physical distance between comoving points to its present value. |
| $H$, $H_0$ | $\unit{s^{-1}}$ | Hubble parameter and its present value | Fractional expansion rate $\dot a/a$, often given in $\unit{km\,s^{-1}\,Mpc^{-1}}$. |
| $\tau$ | $\unit{s}$ | Hubble time | Reciprocal of the present Hubble parameter. |
| $\mechanical{c}$ | $\unit{m\,s^{-1}}$ | Speed of light | Converts the time coordinate into a length in the interval. |

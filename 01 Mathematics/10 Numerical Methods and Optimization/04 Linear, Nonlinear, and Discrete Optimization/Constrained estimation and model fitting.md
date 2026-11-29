---
title: "Constrained estimation and model fitting"
---

> [!TLDR]
> At a constrained extremum the objective gradient is a multiple of the constraint gradient (Lagrange multipliers). Use this condition and the likelihood score equation to fit ratings in paired-comparison models.

## Worked lecture material

The gradient $\nabla f$ points in the direction of fastest increase where it is nonzero.

![[Kyle Kabasares - Mathematical Modeling - Objective gradients along a circular constraint.png|**Fig. 52** Arrows show possible directions of $\nabla f$ at points of the constraint curve $g(\vec x)=0$.]]

Suppose that you can only move along a smooth constraint curve. At a point where $\nabla f$ has a component along the curve, a small step in that direction increases $f$, and a step in the opposite direction decreases $f$. Thus such a point is not a constrained maximum or minimum. At a local maximum or minimum of $f$ on the curve, the derivative along the curve is zero, so $\nabla f$ is perpendicular to the tangent of the curve. The notes assume that $f$ is twice differentiable.

##### Constrained optimization

**Problem.** Maximize or minimize $f(\vec x)$ subject to $g(\vec x)=0$.

The gradient $\nabla g$ is normal to the level curve $g(\vec x)=0$ wherever $\nabla g\ne\vec 0$. At a constrained extremum, $\nabla f$ is also normal to the curve. In two dimensions both gradients are then parallel: their cross product is zero, or one vector is a scalar multiple of the other. Thus a regular constrained extremum $\vec x^*$ satisfies

$$
\nabla f(\vec x^*)=\lambda\nabla g(\vec x^*),
\qquad
g(\vec x^*)=0.
$$

The scalar $\lambda$ is the Lagrange multiplier. The condition is necessary, not sufficient: it gives candidate points. Compare the values of $f$ at the candidates to find the maximum and the minimum.

**Example.** Find the extrema of $f(x,y)=x^2-2y^2$ subject to $x^2+y^2=1$.

![[Kyle Kabasares - Mathematical Modeling - Unit-circle constraint for the quadratic example.png|**Fig. 53** The feasible points lie on the unit circle.]]

Form $P(\vec x,\lambda)=f(\vec x)-\lambda g(\vec x)$ and find its critical points. In two variables the equations are

$$
P_x=f_x-\lambda g_x=0,\qquad
P_y=f_y-\lambda g_y=0,\qquad
P_\lambda=-g(\vec x)=0.
$$

The first two equations give $\nabla f=\lambda\nabla g$, and the last equation recovers the constraint.

Write the constraint as $g(x,y)=1-x^2-y^2=0$. This choice has the same zero set as $x^2+y^2-1=0$. Then

$$
P(x,y,\lambda)=x^2-2y^2-\lambda(1-x^2-y^2).
$$

The conditions are

$$
2x(1+\lambda)=0,\qquad 2y(\lambda-2)=0,\qquad x^2+y^2=1.
$$

The first equation gives $x=0$ or $\lambda=-1$.

- If $\lambda=-1$, the second equation gives $y=0$, and the constraint gives $x=\pm1$.
- If $x=0$, the constraint gives $y=\pm1$, and the second equation then gives $\lambda=2$.

Evaluate $f$ at the four candidates:

| Candidate | $(1,0)$ | $(-1,0)$ | $(0,1)$ | $(0,-1)$ |
| --- | --- | --- | --- | --- |
| $f(x,y)$ | $1$ | $1$ | $-2$ | $-2$ |

On the unit circle, $x^2-2y^2$ has the maximum $1$ at $(\pm1,0)$ and the minimum $-2$ at $(0,\pm1)$. A direct check confirms this: on the circle $y^2=1-x^2$, so $f=3x^2-2$ with $0\le x^2\le1$.

```graph
bounds: [-2.2, 1.6, 2.2, -1.6]
height: 436
width: 600
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: curve, def: ['f(t):cosh(t)', 'f(t):sinh(t)/sqrt(2)', -1.5, 1.5], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: curve, def: ['f(t):-cosh(t)', 'f(t):sinh(t)/sqrt(2)', -1.5, 1.5], att: {fixed: true, strokeColor: '#dc2626', strokeWidth: 2}},
  {type: line, def: [[-2.2, -1.5556], [2.2, 1.5556]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[-2.2, 1.5556], [2.2, -1.5556]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: curve, def: ['f(t):sinh(t)', 'f(t):cosh(t)/sqrt(2)', -1.6, 1.6], att: {fixed: true, strokeColor: '#60a5fa', strokeWidth: 2}},
  {type: curve, def: ['f(t):sinh(t)', 'f(t):-cosh(t)/sqrt(2)', -1.6, 1.6], att: {fixed: true, strokeColor: '#60a5fa', strokeWidth: 2}},
  {type: curve, def: ['f(t):sqrt(2)*sinh(t)', 'f(t):cosh(t)', -1.2, 1.2], att: {fixed: true, strokeColor: '#1d4ed8', strokeWidth: 2}},
  {type: curve, def: ['f(t):sqrt(2)*sinh(t)', 'f(t):-cosh(t)', -1.2, 1.2], att: {fixed: true, strokeColor: '#1d4ed8', strokeWidth: 2}},
  {type: circle, def: [[0, 0], 1], att: {fixed: true, strokeColor: '#111827', strokeWidth: 3}},
  {type: point, def: [1, 0], att: {fixed: true, withLabel: false, size: 4, fillColor: '#dc2626', strokeColor: '#7f1d1d'}},
  {type: point, def: [-1, 0], att: {fixed: true, withLabel: false, size: 4, fillColor: '#dc2626', strokeColor: '#7f1d1d'}},
  {type: point, def: [0, 1], att: {fixed: true, withLabel: false, size: 4, fillColor: '#1d4ed8', strokeColor: '#1e3a8a'}},
  {type: point, def: [0, -1], att: {fixed: true, withLabel: false, size: 4, fillColor: '#1d4ed8', strokeColor: '#1e3a8a'}},
  {type: text, def: [1.2, 0.08, 'f = 1 (max)'], att: {fixed: true, fontSize: 14, color: '#dc2626', anchorX: 'left', anchorY: 'bottom', useMathJax: false}},
  {type: text, def: [0, 1.3, 'f = −2 (min)'], att: {fixed: true, fontSize: 14, color: '#1d4ed8', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2.1, -0.12, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [0.1, 1.5, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 53a** Level curves of $f(x,y)=x^2-2y^2$ and the unit circle (black). The level curve $f=1$ (red) touches the circle at $(\pm1,0)$, and the level curve $f=-2$ (dark blue) touches it at $(0,\pm1)$. The light blue curve is $f=-1$, and the dashed gray lines are $f=0$. At the four marked points the level curves are tangent to the circle, so $\nabla f$ is parallel to $\nabla g$.

##### Return to the two-team model

Team 1 has rating $p_1$ and $w_1$ wins, and team 2 has rating $p_2$ and $w_2$ wins. In each game, team 1 wins with probability $p_1/(p_1+p_2)$. The probability of the observed win counts is

$$
\binom{w_1+w_2}{w_1}
\left(\frac{p_1}{p_1+p_2}\right)^{w_1}
\left(\frac{p_2}{p_1+p_2}\right)^{w_2}.
$$

Only the ratio $p_1/p_2$ changes this probability. Thus fix the scale with the constraint $p_1+p_2=1$. Then maximize $\binom{w_1+w_2}{w_1}p_1^{w_1}p_2^{w_2}$.

The logarithm is an increasing function, so the logarithm has the same maximizer and is easier to differentiate:

$$
f(p_1,p_2)=\log\Pr(\text{observed win counts}\mid p_1,p_2)
=w_1\log p_1+w_2\log p_2+\log\binom{w_1+w_2}{w_1}.
$$

The equality constraint is $g(p_1,p_2)=1-p_1-p_2=0$, so $\nabla g=(-1,-1)$. The Lagrange condition $\nabla f=\lambda\nabla g$ gives

$$
\frac{w_1}{p_1}=-\lambda,\qquad \frac{w_2}{p_2}=-\lambda .
$$

Thus $p_1/p_2=w_1/w_2$. With $p_1+p_2=1$, the maximum-likelihood ratings are

$$
\widehat p_1=\frac{w_1}{w_1+w_2},\qquad \widehat p_2=\frac{w_2}{w_1+w_2}.
$$

Each rating is the observed win fraction. For example, if team 1 wins $3$ of $4$ games, then $\widehat p_1=3/4$ and $\widehat p_2=1/4$. For $0<w_1<w_1+w_2$ this is the maximum, because $f$ tends to $-\infty$ at both ends of the segment $p_1+p_2=1$.

##### Rating a new team

With many teams, the likelihood is maximized where all partial derivatives of the log-likelihood are zero, for example $\partial F/\partial p_1=0$ and $\partial F/\partial p_2=0$. These equations are usually nonlinear. Fixed-point iteration or Newton's method can solve them.

Suppose $N$ teams have known ratings $p_1,\ldots,p_N$. A new “Dream Team” with unknown rating $p$ beats the first $k$ teams and loses to the rest. Its win probability against team $i$ is $p/(p+p_i)$. The win fraction $k/N$ is a rough starting value for $p$. The new rating is estimated on the existing scale, so no new sum constraint is necessary.

For independent results the likelihood is

$$
f(p)=\prod_{i=1}^k\frac{p}{p+p_i}
\prod_{i=k+1}^N\frac{p_i}{p+p_i}.
$$

The log-likelihood is

$$
\log f(p)=\sum_{i=1}^k\log\left(\frac{p}{p+p_i}\right)
+\sum_{i=k+1}^N\log\left(\frac{p_i}{p+p_i}\right).
$$

An interior maximum requires $d(\log f(p))/dp=0$. Differentiate the log-likelihood:

$$
\begin{aligned}
\frac{d}{dp}\log f(p)
&=\sum_{i=1}^k\left(\frac1p-\frac1{p+p_i}\right)
-\sum_{i=k+1}^N\frac1{p+p_i}\\
&=\frac{k}{p}-\sum_{i=1}^N\frac1{p+p_i}.
\end{aligned}
$$

An interior estimate solves the score equation $k/p=\sum_{i=1}^N 1/(p+p_i)$. Multiply both sides by $p$ to see its meaning:

$$
k=\sum_{i=1}^N\frac{p}{p+p_i}.
$$

The left side is the observed number of wins. The right side is the expected number of wins for rating $p$. Thus the estimate is the rating for which the expected number of wins equals the observed number.

The model uses the strength of the schedule: stronger opponents give a higher estimate for the same number of wins. The likelihood depends on which teams were beaten. But if you change only which teams were beaten and keep the schedule and the win total, only a factor that does not depend on $p$ changes. Thus the estimate does not change.

There is no maximum-likelihood estimate if $k=N$ or $k=0$. For positive opponent ratings and $p>0$, there is no interior maximum in either case:

- With all wins, the likelihood increases for all $p$, and its supremum is approached as $p\to\infty$.
- With all losses, the likelihood decreases for all $p$, and its supremum is approached as $p\to0^+$. The endpoint $p=0$ attains it if that endpoint is allowed.

##### Equal opponent ratings

If $p_i=p_0$ for every $i$ and $0<k<N$, the score equation gives

$$
\frac{k}{p}=\frac{N}{p+p_0},\qquad
1+\frac{p_0}{p}=\frac Nk,\qquad
\widehat p=\frac{kp_0}{N-k}.
$$

Check: $\widehat p/(\widehat p+p_0)=k/N$, so the fitted win probability against each opponent is the observed win fraction. This agrees with the two-team result.

**Example.** The new team wins $k=2$ of $N=3$ games against opponents rated $p_1=1/4$, $p_2=1/2$, and $p_3=3/4$. Its rating $p$ satisfies

$$
\frac{2}{p}
=\frac{1}{p+1/4}+\frac{1}{p+1/2}+\frac{1}{p+3/4}.
$$

Multiply by $p(p+1/4)(p+1/2)(p+3/4)$ and collect terms:

$$
p^3-\frac{11}{16}p-\frac{3}{16}=0,
\qquad
\widehat p\approx0.94161.
$$

The constant term is $-2(1/4)(1/2)(3/4)=-3/16$. Newton's method on this cubic, started at the win fraction $k/N=2/3$, gives the iterates $1.20789$, $1.00613$, $0.94684$, $0.94165$, and $0.94161$.

```graph
bounds: [-0.3, 0.2, 3.2, -1]
height: 380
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
  {type: functiongraph, def: [f:log(x/(x+0.25))+log(x/(x+0.5))+log(0.75/(x+0.75))+1.4747569, 0.2, 3], att: {fixed: true, strokeColor: '#2563eb', strokeWidth: 3}},
  {type: line, def: [[0.94161, 0], [0.94161, -0.9]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#6b7280', strokeWidth: 1.5, dash: 2}},
  {type: point, def: [0.94161, 0], att: {fixed: true, withLabel: false, size: 4, fillColor: '#dc2626', strokeColor: '#7f1d1d'}},
  {type: text, def: [1.02, 0.08, 'p̂ ≈ 0.9416'], att: {fixed: true, fontSize: 15, color: '#dc2626', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.1, -0.07, 'p'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [1.6, -0.6, 'log f(p) − log f(p̂)'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 53b** Log-likelihood of the new team's rating, shifted so that its maximum is zero. The maximum is at $\widehat p\approx0.9416$. The curve is flat near the maximum: ratings between about $0.6$ and $1.5$ change the log-likelihood by less than $0.1$, so three games give only a rough estimate.

The likelihood varies weakly with $p$, as Fig. 53b shows. Is the fitted expected win fraction equal to the observed $2/3$? Yes: at $\widehat p$ the score equation gives

$$
\frac13\sum_{i=1}^3\frac{\widehat p}{\widehat p+p_i}=\frac23.
$$

The notes connect this question to unbiasedness. These are two different properties. The fitted expected win fraction follows directly from the score equation. Unbiasedness concerns the expectation of the rating estimator over repeated samples.

##### Lagrange multipliers

To optimize $f(x,y,z)$ subject to $g(x,y,z)=k$, form $F(x,y,z,\lambda)=f(x,y,z)-\lambda(g(x,y,z)-k)$ and solve

$$
F_x=F_y=F_z=F_\lambda=0.
$$

Evaluate $f$ at the resulting candidate points.

**Example.** Find the constrained extremum of $C(x,y)=6x^2+12y^2$ subject to $x+y=90$. Define

$$
F(x,y,\lambda)=6x^2+12y^2-\lambda(x+y-90)
=6x^2+12y^2-\lambda x-\lambda y+90\lambda.
$$

The stationarity equations are

$$
\begin{aligned}
F_x&=12x-\lambda=0, & x&=\frac{\lambda}{12},\\
F_y&=24y-\lambda=0, & y&=\frac{\lambda}{24},\\
F_\lambda&=-x-y+90=0.
\end{aligned}
$$

Substitute the first two expressions into the third equation.

$$
-\frac{\lambda}{12}-\frac{\lambda}{24}+90
=-\frac{3\lambda}{24}+90=0.
$$

It follows that $\lambda/24=30$, so $\lambda=720$, $x=720/12=60$, and $y=720/24=30$. Substitution into the objective gives $C(60,30)=6(60)^2+12(30)^2=32{,}400$. This is a minimum. For comparison, the nearby feasible point $(61,29)$ gives the larger value $32{,}418$. Along the constraint, $C(x,90-x)=18(x-60)^2+32{,}400$, which confirms the minimum.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

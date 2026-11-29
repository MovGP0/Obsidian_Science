---
title: "Trapezoidal, Simpson, and Gaussian quadrature"
---

> [!TLDR]
> Integrating an interpolating polynomial gives the trapezoidal and Simpson rules and their error terms. Gaussian quadrature also chooses the nodes, at the zeros of Legendre polynomials, and is exact for polynomials of degree up to $2n+1$.

## Worked lecture material

All rules in this note follow one idea: replace $f$ by a polynomial that is easy to integrate. The rules differ in the degree of the polynomial and in the choice of nodes. This note keeps the full derivations. Short summaries of the same rules are in [[Quadrature from interpolation]] and [[Gaussian and Romberg quadrature]].

##### Dr. Kim. Numerical integration

The aim is to compute a definite integral $I=\int_a^b f(x)\,dx$. If $f=F'$, the fundamental theorem of calculus gives $I=F(b)-F(a)$. Numerical integration is useful when the antiderivative is unknown or inconvenient to evaluate.

For example, take the initial-value problem $y'+2ty=\sin t$, $y(0)=y_0$. Multiplying by the integrating factor $e^{\int 2t\,dt}=e^{t^2}$ gives

$$
(ye^{t^2})'=e^{t^2}\sin t.
$$

Integrating from $0$ to $t$ and dividing by $e^{t^2}$ gives

$$
y(t)=y_0e^{-t^2}+e^{-t^2}\int_0^t e^{\tau^2}\sin\tau\,d\tau.
$$

In particular, computing $y(2)$ requires $\int_0^2 e^{\tau^2}\sin\tau\,d\tau$. **Numerical quadrature** approximates definite integrals such as this one.

Replace $f$ with a polynomial interpolant, then integrate that polynomial exactly. For the linear Lagrange interpolant on $[x_0,x_1]$,

$$
P_1(x)=\frac{x-x_1}{x_0-x_1}f(x_0)+\frac{x-x_0}{x_1-x_0}f(x_1).
$$

Using $\int (u-c)\,du=\tfrac12(u-c)^2+C$, we get

$$
\begin{aligned}
\int_{x_0}^{x_1}f(x)\,dx
&\approx\int_{x_0}^{x_1}P_1(x)\,dx\\
&=\frac{f(x_0)}{x_0-x_1}\left[\tfrac12(x-x_1)^2\right]_{x_0}^{x_1}
+\frac{f(x_1)}{x_1-x_0}\left[\tfrac12(x-x_0)^2\right]_{x_0}^{x_1}\\
&=\frac{x_1-x_0}{2}\bigl[f(x_0)+f(x_1)\bigr].
\end{aligned}
$$

This is the **trapezoid rule**, the average of the left- and right-endpoint rectangle rules.

![[Kyle Kabasares - Numerical Analysis - Trapezoid rule area.png|**Fig. 22** The trapezoid uses the line joining the function values at $a$ and $b$.]]

##### Simpson's rule from the quadratic interpolant

Approximate $\int_{x_0}^{x_2}f(x)\,dx$ by the integral of $P_2(x)$ through $x_0,x_1,x_2$.

![[Kyle Kabasares - Numerical Analysis - Simpson rule area.png|**Fig. 23** The sketch marks the three nodes for quadrature using a quadratic interpolant.]]

With the Lagrange basis written explicitly, the integral is

$$
\begin{aligned}
\int_{x_0}^{x_2}P_2(x)\,dx
={}&\frac{f(x_0)}{(x_0-x_1)(x_0-x_2)}
\int_{x_0}^{x_2}(x-x_1)(x-x_2)\,dx\\
&+\frac{f(x_1)}{(x_1-x_0)(x_1-x_2)}
\int_{x_0}^{x_2}(x-x_0)(x-x_2)\,dx\\
&+\frac{f(x_2)}{(x_2-x_0)(x_2-x_1)}
\int_{x_0}^{x_2}(x-x_0)(x-x_1)\,dx.
\end{aligned}
$$

For each integral, use $\int (x-a)(x-b)\,dx=x^3/3-(a+b)x^2/2+abx+C$. The respective pairs $(a,b)$ are $(x_1,x_2)$, $(x_0,x_2)$ and $(x_0,x_1)$. Evaluate each antiderivative at $x_2$ and $x_0$ and take the difference.

The coefficient of $f(x_0)$ in the quadratic quadrature formula is

$$
\begin{aligned}
\int_{x_0}^{x_2}L_0(x)\,dx
&=\frac{\left[x^3/3-(x_1+x_2)x^2/2+x_1x_2x\right]_{x_0}^{x_2}}
{(x_0-x_1)(x_0-x_2)}\\
&=\frac{-x_2^3/6+x_1x_2^2/2-x_0^3/3
+(x_1+x_2)x_0^2/2-x_0x_1x_2}
{(x_0-x_1)(x_0-x_2)}.
\end{aligned}
$$

Choosing equally spaced nodes with $x_1-x_0=x_2-x_1=h$ simplifies the expressions and gives Simpson's rule. For example, put $x_0=-h$, $x_1=0$ and $x_2=h$. Then $\int_{-h}^{h}x(x-h)\,dx/(2h^2)=h/3$ is the weight of $f(x_0)$. By symmetry the weight of $f(x_2)$ is also $h/3$, and the weights must add up to $2h$, so the weight of $f(x_1)$ is $4h/3$.

##### Trapezoidal rule: example and error

Replace $f$ by a polynomial and integrate the polynomial to approximate $I[f]=\int_a^b f(x)\,dx$.

![[Kyle Kabasares - Numerical Analysis - Trapezoid under a concave curve.png|**Fig. 24** The area under the straight interpolant approximates the area under the curve on $[a,b]$.]]

For example, $\int_0^{\pi/2}\sin x\,dx$ could be approximated by integrating a truncated Taylor series. The Taylor polynomial uses the function and its derivatives at one point. The Lagrange interpolant uses function values at multiple nodes.

![[Kyle Kabasares - Numerical Analysis - Taylor and Lagrange input data.png|**Fig. 25** Taylor approximation uses data at $x_0$, and Lagrange interpolation uses values at $x_0,x_1,x_2$.]]

The degree-one Lagrange interpolant through $(a,f(a))$ and $(b,f(b))$ is

$$
P_1(x)=\frac{(b-x)f(a)+(x-a)f(b)}{b-a}.
$$

Integrating it gives the trapezoidal rule.

The trapezoidal approximation is $I_T[f]=\tfrac12(b-a)(f(a)+f(b))$. For the sine example,

$$
I_T[\sin]=\frac\pi4\bigl(\sin(\pi/2)+\sin0\bigr)=\frac\pi4\approx0.785398.
$$

The exact integral is $[-\cos x]_0^{\pi/2}=1$, so the error is $1-\pi/4\approx0.215$.

A more accurate approximation can use both endpoint values and the midpoint value $f((a+b)/2)$. These are the three values used to construct the quadratic interpolant for Simpson's rule.

![[Kyle Kabasares - Numerical Analysis - Endpoint and midpoint quadrature nodes.png|**Fig. 26** The three nodes are the two endpoints and the midpoint.]]

The second numerical example uses the **composite trapezoid rule** on two equal subintervals. Its weights are $1,2,1$, so it is not Simpson's rule, although the notes label its error $I_S$.

$$
\frac\pi8\bigl[\sin0+2\sin(\pi/4)+\sin(\pi/2)\bigr]\approx0.948059.
$$

The absolute error is about $0.0519$, about one quarter of the single-panel error $0.215$. Halving the step divides the trapezoid error by about $4$, as the $h^2$ error term below predicts. With the same three nodes, Simpson's weights $1,4,1$ give

$$
\frac{\pi}{12}\bigl[\sin0+4\sin(\pi/4)+\sin(\pi/2)\bigr]\approx1.002280,
$$

with error about $0.0023$, more than twenty times smaller.

##### Error of the trapezoidal rule

For $f\in C^2[a,b]$, the single-panel error is

$$
E_T[f]=I[f]-I_T[f]=-\frac{(b-a)^3}{12}f''(\mu)
$$

for some $\mu\in(a,b)$. With $x_0=a$, $x_1=b$, integrate the linear interpolation error to obtain

$$
E_T[f]=\int_a^b \frac{(x-a)(x-b)}2 f''(\xi(x))\,dx.
$$

The factor $(x-a)(x-b)/2$ has fixed sign on the interval. The weighted average of the second-derivative values therefore lies between the minimum and maximum of $f''$. By continuity it equals $f''(\mu)$ for an intermediate $\mu$. The weight integrates to

$$
\frac12\left[\frac{x^3}{3}-\frac{a+b}{2}x^2+abx\right]_a^b
=-\frac{(b-a)^3}{12}.
$$

##### Composite integration

Split $[a,b]$ into subintervals and apply a low-order rule, such as the trapezoidal rule, on each one. For $x_0=a$, $x_n=b$ and equally spaced nodes with $h=(x_n-x_0)/n$,

$$
I[f]=\sum_{i=1}^n\int_{x_{i-1}}^{x_i}f(x)\,dx
\approx\sum_{i=1}^n\frac h2\bigl[f(x_{i-1})+f(x_i)\bigr].
$$

Combining repeated interior nodes gives the **composite trapezoidal rule**.

$$
T_n[f]=\frac h2\left[f(x_0)+2\sum_{i=1}^{n-1}f(x_i)+f(x_n)\right].
$$

##### Composite Simpson's rule

Let $n$ be even, $h=(b-a)/n$ and $x_i=a+ih$, $i=0,\ldots,n$. Apply the single-panel rule $\tfrac h3[f(x_0)+4f(x_1)+f(x_2)]$ to each pair of subintervals.

![[Kyle Kabasares - Numerical Analysis - Composite Simpson panels.png|**Fig. 27** Each Simpson panel spans two subintervals. Adjacent panels share their endpoints.]]

Thus

$$
S_n[f]=\frac h3\left[
f(x_0)+4\sum_{j=1}^{n/2}f(x_{2j-1})
+2\sum_{j=1}^{n/2-1}f(x_{2j})+f(x_n)\right].
$$

##### Error theorem

If $f\in C^4[a,b]$, then for some $\xi_n\in(a,b)$,

$$
E_n^S[f]=I[f]-S_n[f]=-\frac{h^4(b-a)}{180}f^{(4)}(\xi_n).
$$

This is a fourth-order method.

##### Deriving quadrature error formulas

Start from the Lagrange interpolant and its remainder.

$$
f(x)=P_n(x)+E_n(x)
=\sum_{i=0}^n f(x_i)L_i(x)
+\left(\prod_{i=0}^n(x-x_i)\right)\frac{f^{(n+1)}(\xi(x))}{(n+1)!}.
$$

Integrating the Lagrange formula separates the quadrature approximation and its error.

$$
\begin{aligned}
I[f]&=\sum_{i=0}^n f(x_i)\int_a^b L_i(x)\,dx+E_n^I,\\
E_n^I&=\int_a^b
\left(\prod_{i=0}^n(x-x_i)\right)\frac{f^{(n+1)}(\xi(x))}{(n+1)!}\,dx.
\end{aligned}
$$

For the trapezoidal rule, $n=1$, $x_0=a$ and $x_1=b$. The product has one sign on the interval, so the weighted mean value argument gives

$$
E_1^{I_T}=\frac{f''(\mu)}2\int_a^b(x-x_0)(x-x_1)\,dx
=-\frac{h^3}{12}f''(\mu),\qquad h=b-a.
$$

##### Simpson's rule

![[Kyle Kabasares - Numerical Analysis - Single Simpson panel nodes.png|**Fig. 28** One Simpson panel has endpoints $x_0=a$ and $x_2=b$ and midpoint $x_1=(a+b)/2$.]]

For $h=(b-a)/2$, the rule is $\int_{x_0}^{x_2} f(x)\,dx\approx \tfrac h3[f(x_0)+4f(x_1)+f(x_2)]$. Its interpolation error is

$$
E_2^{I_S}=\frac16\int_{x_0}^{x_2}(x-x_0)(x-x_1)(x-x_2) f^{(3)}(\xi(x))\,dx.
$$

Taking absolute values gives an $O(h^4)$ bound. The cubic weight changes sign at $x_1$, so the trapezoid mean value argument cannot be used to factor out a single third derivative. A Taylor expansion about $x_1$ reveals the sharper $O(h^5)$ local error.

$$
f(x)=f(x_1)+(x-x_1)f'(x_1)
+\frac{(x-x_1)^2}{2}f''(x_1)
+\frac{(x-x_1)^3}{3!}f^{(3)}(x_1)
+\frac{(x-x_1)^4}{4!}f^{(4)}(\xi(x)).
$$

On integration from $x_1-h$ to $x_1+h$, the odd terms cancel. The first-power integral contains the difference $h^2-(-h)^2=0$. The quadratic term instead contains $h^3-(-h)^3=2h^3$.

With $x_0=x_1-h$ and $x_2=x_1+h$, the fourth-order Taylor remainder integrates to $h^5 f^{(4)}(\mu)/60$. This follows from the nonnegative weight $(x-x_1)^4/4!$ and its integral $2h^5/120$. The integrated expansion is

$$
\int_{x_0}^{x_2}f(x)\,dx=2hf(x_1)+\frac{h^3}{3}f''(x_1)
+\frac{h^5}{60}f^{(4)}(\mu).
$$

The centered difference for the second derivative gives

$$
f''(x_1)=\frac{f(x_0)-2f(x_1)+f(x_2)}{h^2}-\frac{h^2}{12}f^{(4)}(\xi).
$$

Substitution yields

$$
\int_{x_0}^{x_2}f(x)\,dx
=\frac h3\bigl[f(x_0)+4f(x_1)+f(x_2)\bigr]
-\frac{h^5}{36}f^{(4)}(\xi)+\frac{h^5}{60}f^{(4)}(\mu).
$$

This establishes a local error of $O(h^5)$ for bounded $f^{(4)}$. The notes then use the sharper single-panel remainder $-h^5 f^{(4)}(\xi_1)/90$ in the composite formula. Combining the two derivative terms into one at an intermediate point requires a separate argument because their coefficients have opposite signs.

For even $n$ with $x_0=a$ and $x_n=b$, sum the single-panel expressions.

$$
\int_a^b f(x)\,dx=
\sum_{j=1}^{n/2}\left[
\frac h3\bigl(f(x_{2j-2})+4f(x_{2j-1})+f(x_{2j})\bigr)
-\frac{h^5}{90}f^{(4)}(\xi_j)
\right].
$$

![[Kyle Kabasares - Numerical Analysis - First and last Simpson panels.png|**Fig. 29** The first panel runs from $x_0$ to $x_2$, and the last runs from $x_{n-2}$ to $x_n$.]]

The sum of the approximations is the composite Simpson formula. Its error is $-h^5/90$ times the sum of the panel values $f^{(4)}(\xi_j)$. Their average lies between the minimum and maximum of $f^{(4)}$ on $[a,b]$.

$$
\min_{[a,b]} f^{(4)}\le
\frac2n\sum_{j=1}^{n/2} f^{(4)}(\xi_j)
\le\max_{[a,b]} f^{(4)}.
$$

Continuity gives a point $\xi^*$ where $f^{(4)}$ equals this average. Substituting $n=(b-a)/h$ gives

$$
I[f]-S_n[f]=-\frac{h^5}{90}\frac n2 f^{(4)}(\xi^*)
=-\frac{h^4(b-a)}{180}f^{(4)}(\xi^*).
$$

##### Quadrature weights

Approximate $\int_a^b f(x)\,dx$ by $\sum_{j=0}^n c_jf(x_j)$ for $x_j=a+jh$, with $x_0=a$ and $x_n=b$. In the trapezoidal rule, $n=1$ and $c_0=c_1=(b-a)/2$.

The trapezoidal rule is exact for a linear function because its second derivative vanishes. For example,

$$
\int_2^6(-3x+\tfrac12)\,dx
=\left[-\tfrac32x^2+\tfrac12x\right]_2^6
=(-54+3)-(-6+1)=-46.
$$

Simpson's rule is exact for cubics because the fourth derivative vanishes. The margin gives $\int_{-1}^1(3x^3+2x^2)\,dx$ as an example. The exact value is $0+4/3=4/3$, and Simpson's rule gives $\tfrac13[(-3+2)+4\cdot0+(3+2)]=4/3$.

Can a two-node quadrature rule gain precision by choosing nodes other than the endpoints? On $[-1,1]$, take $\widetilde x_0=-\sqrt3/3$, $\widetilde x_1=\sqrt3/3$ and $c_0=c_1=1$. Then

$$
\int_{-1}^1 f(x)\,dx\approx f(-\sqrt3/3)+f(\sqrt3/3).
$$

This is exact for every polynomial of degree at most three. Check the monomials $1,x,x^2,x^3$. For $1$, both the integral and the weighted sum are $2$. For $x$, both are zero because the nodes are opposites.

For the remaining two monomials, the two-node rule gives

$$
\begin{aligned}
\int_{-1}^1 x^2\,dx&=(-\sqrt3/3)^2+(\sqrt3/3)^2=\tfrac23,\\
\int_{-1}^1 x^3\,dx&=(-\sqrt3/3)^3+(\sqrt3/3)^3=0.
\end{aligned}
$$

To find the nodes and weights for higher-order rules, the notes refer to textbook Table 4.12 or to their construction using Legendre polynomials.

Two functions $P$ and $Q$ are orthogonal on $[a,b]$ with unit weight if $\int_a^b P(x)Q(x)\,dx=0$. For example, $P(x)=1$ and $Q(x)=x$ are orthogonal on $[-1,1]$ because $\int_{-1}^1 x\,dx=0$.

##### Legendre polynomials

The normalization used here is monic. The polynomial $P_k$ has degree $k$ and leading coefficient $1$, and $\int_{-1}^1 P_k(x)P_j(x)\,dx=0$ for $j\ne k$. The first five are

$$
\begin{aligned}
P_0(x)&=1,\\
P_1(x)&=x,\\
P_2(x)&=x^2-\tfrac13,\\
P_3(x)&=x^3-\tfrac35x,\\
P_4(x)&=x^4-\tfrac67x^2+\tfrac3{35}.
\end{aligned}
$$

The notes refer to Math 132 for deriving these polynomials.

For example, $P_1$ and $P_2$ are orthogonal because

$$
\int_{-1}^1 x(x^2-\tfrac13)\,dx
=\left[\frac{x^4}{4}-\frac{x^2}{6}\right]_{-1}^1=0.
$$

```graph
bounds: [-1.25, 1.1, 1.3, -1.1]
height: 400
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:x, -1, 1], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x**2-1/3, -1, 1], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x**3-0.6*x, -1, 1], att: {strokeColor: '#e76f51', strokeWidth: 2.5}},
  {type: functiongraph, def: [f:x**4-6/7*x**2+3/35, -1, 1], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: text, def: [0.35, -0.45, 'P₁ = x'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [0.35, -0.6, 'P₂ = x² − 1/3'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [0.35, -0.75, 'P₃ = x³ − 3x/5'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [0.35, -0.9, 'P₄ = x⁴ − 6x²/7 + 3/35'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [1.25, 0.04, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: point, def: [-0.5774, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [0.5774, 0], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: point, def: [-0.7746, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [0, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [0.7746, 0], att: {size: 3, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}}
]
```

**Fig. 29a** The monic Legendre polynomials $P_1,\ldots,P_4$ on $[-1,1]$. The zeros of $P_2$ (dots, $\pm0.577$) and of $P_3$ (crosses, $0$ and $\pm0.775$) are the nodes of the two- and three-point Gaussian rules. The zeros of $P_4$ are $\pm0.340$ and $\pm0.861$.

##### Gaussian quadrature

By choosing both the weights $c_j$ and the nodes $\widetilde x_j$ for $j=0,\ldots,n$, Gaussian quadrature can make

$$
\int_a^b f(x)\,dx\approx\sum_{j=0}^n c_j f(\widetilde x_j)
$$

exact for polynomials of degree at most $2n+1$. The count of free parameters explains this degree: $n+1$ weights and $n+1$ nodes give $2n+2$ parameters, and a polynomial of degree $2n+1$ has $2n+2$ coefficients.

To construct the rule for $[-1,1]$, follow these six steps.

1. **Expand in the Legendre basis.** Any polynomial $Q$ of degree at most $n$ can be written as $\sum_{j=0}^n\alpha_jP_j(x)$. For example, $3x^2+x-4=3P_2(x)+P_1(x)-3P_0(x)$.
2. **Use orthogonality.** $P_{n+1}$ is orthogonal to every such $Q$, since
   $$
   \int_{-1}^1 P_{n+1}(x)Q(x)\,dx
   =\sum_{j=0}^n\alpha_j\int_{-1}^1P_{n+1}(x)P_j(x)\,dx=0.
   $$
3. **Divide by $P_{n+1}$.** For a polynomial $f$ of degree $2n+1$, divide by the monic Legendre polynomial $P_{n+1}$ to write $f=P_{n+1}Q+R$, where $\deg Q=n$ and $\deg R\le n$. For example, $P_2(x)(x+1)=(x^2-\tfrac13)(x+1)=x^3+x^2-\tfrac13 x-\tfrac13$, of degree $3=2(1)+1$. The notes start another division with $n=2$, $f(x)=5x^5+3x^4-8x+1$ and divisor $P_3(x)=x^3-\tfrac35 x$. With the constant $+1$ of this definition, the quotient is $5x^2+3x+3$ and the remainder is $\tfrac95 x^2-\tfrac{31}5x+1$.
4. **Integrate.** Orthogonality gives
   $$
   \int_{-1}^1 f(x)\,dx=\int_{-1}^1 P_{n+1}(x)Q(x)\,dx+\int_{-1}^1R(x)\,dx
   =\int_{-1}^1R(x)\,dx.
   $$
5. **Evaluate at the zeros.** Let $\widetilde x_0,\ldots,\widetilde x_n$ be the roots of $P_{n+1}$. At each root, $f(\widetilde x_j)=R(\widetilde x_j)$ because the product $P_{n+1}Q$ vanishes there.
6. **Interpolate the remainder.** Since $\deg R\le n$, recover $R$ from its $n+1$ values at these nodes using Lagrange interpolation.

The Lagrange representation at the roots of $P_{n+1}$ is

$$
R(x)=\sum_{j=0}^n R(\widetilde x_j)
\prod_{\substack{0\le i\le n\\i\ne j}}\frac{x-\widetilde x_i}{\widetilde x_j-\widetilde x_i}.
$$

Integrate $R$ and use $R(\widetilde x_j)=f(\widetilde x_j)$. For $f$ of degree at most $2n+1$, this gives

$$
\int_{-1}^1 f(x)\,dx=\sum_{j=0}^n c_j f(\widetilde x_j),
\qquad
c_j=\int_{-1}^1\prod_{\substack{0\le i\le n\\i\ne j}}
\frac{x-\widetilde x_i}{\widetilde x_j-\widetilde x_i}\,dx.
$$

| $n$ | Monic Legendre polynomial $P_{n+1}(x)$ | Nodes |
| ---: | --- | --- |
| $0$ | $x$ | $0$ |
| $1$ | $x^2-\tfrac13$ | $-\sqrt3/3$, $\sqrt3/3$ |
| $2$ | $x^3-\tfrac35 x$ | $-\sqrt{3/5}$, $0$, $\sqrt{3/5}$ |

Apply the two- and three-point Gaussian rules to $\int_{-1}^1[x\cos(3x)-\cos x]\,dx$.

Let $f(x)=x\cos(3x)-\cos x$. Its odd part integrates to zero on $[-1,1]$, so the exact integral is $-2\sin1\approx-1.682942$. The approximations in the notes are

$$
\begin{aligned}
f(-\sqrt3/3)+f(\sqrt3/3)&\approx-1.675824,\\
\tfrac59 f(-\sqrt{3/5})+\tfrac89f(0)+\tfrac59 f(\sqrt{3/5})
&\approx-1.683003,\\
\tfrac13 f(-1)+\tfrac43 f(0)+\tfrac13 f(1)&\approx-1.69353487.
\end{aligned}
$$

The first two are Gaussian quadrature with two and three points. The last is Simpson's rule. The two-point Gaussian error is about $7.1\times10^{-3}$, the three-point Gaussian error is about $6.1\times10^{-5}$, and the Simpson error is about $1.1\times10^{-2}$.

Simpson's rule and the three-point Gaussian rule both use three function values. The Gaussian rule is about $170$ times more accurate, because its nodes are placed at the zeros of $P_3$ instead of at the endpoints. Even the two-point Gaussian rule is more accurate than Simpson's rule here.

```graph
bounds: [-1.25, 0.75, 1.3, -2.35]
height: 420
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:x*cos(3*x)-cos(x), -1, 1], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[-0.5774, 0], [-0.5774, -0.7452]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [-0.5774, -0.7452], att: {size: 4, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: line, def: [[0.5774, 0], [0.5774, -0.9306]], att: {straightFirst: false, straightLast: false, strokeColor: '#2a9d8f', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [0.5774, -0.9306], att: {size: 4, face: 'o', fixed: true, withLabel: false, fillColor: '#2a9d8f', strokeColor: '#2a9d8f'}},
  {type: line, def: [[-0.7746, 0], [-0.7746, -0.185]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [-0.7746, -0.185], att: {size: 4, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: line, def: [[0, 0], [0, -1]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [0, -1], att: {size: 4, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: line, def: [[0.7746, 0], [0.7746, -1.2444]], att: {straightFirst: false, straightLast: false, strokeColor: '#e76f51', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: point, def: [0.7746, -1.2444], att: {size: 4, face: 'x', fixed: true, withLabel: false, fillColor: '#e76f51', strokeColor: '#e76f51'}},
  {type: point, def: [-1, 0.4497], att: {size: 4, face: '[]', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [0, -1], att: {size: 4, face: '[]', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: point, def: [1, -1.5303], att: {size: 4, face: '[]', fixed: true, withLabel: false, fillColor: '#7b3fa0', strokeColor: '#7b3fa0'}},
  {type: text, def: [-0.95, -1.75, '● 2-point Gauss  ±0.577'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [-0.95, -1.95, '× 3-point Gauss  0, ±0.775'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [-0.95, -2.15, '■ Simpson  0, ±1'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#7b3fa0', useMathJax: false}},
  {type: text, def: [0.25, 0.4, 'f(x) = x cos 3x − cos x'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [1.25, 0.06, 'x'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}}
]
```

**Fig. 29b** The integrand $f(x)=x\cos3x-\cos x$ on $[-1,1]$ with the nodes of the two-point Gaussian rule (dots), the three-point Gaussian rule (crosses) and Simpson's rule (squares). The three-point Gaussian rule and Simpson's rule share the node $x=0$.

For a general interval $[a,b]$, set $x=(a+b+(b-a)t)/2$. Then $t=-1$ gives $x=a$, $t=1$ gives $x=b$, and $dx=(b-a)\,dt/2$. Thus

$$
\int_a^b g(x)\,dx=\frac{b-a}{2}\int_{-1}^1g\!\left(\frac{a+b+(b-a)t}{2}\right)\,dt.
$$

For example,

$$
\int_2^7 x\cos x\,dx=\frac52\int_{-1}^1\frac{9+5t}{2}\cos\!\left(\frac{9+5t}{2}\right)\,dt.
$$

With $g(t)=\tfrac12(9+5t)\cos((9+5t)/2)$, two-point Gaussian quadrature gives

$$
\int_2^7 x\cos x\,dx\approx\frac52\bigl[g(-\sqrt3/3)+g(\sqrt3/3)\bigr]\approx6.3948.
$$

The antiderivative $x\sin x+\cos x$ gives the exact value $7\sin7+\cos7-2\sin2-\cos2\approx3.9504$. The two-point error, about $2.44$, is large because the interval has length $5$ and the integrand oscillates on it. The three-point rule gives about $3.7449$, with error about $0.21$. For long intervals, apply the rule on subintervals, as in composite integration.

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

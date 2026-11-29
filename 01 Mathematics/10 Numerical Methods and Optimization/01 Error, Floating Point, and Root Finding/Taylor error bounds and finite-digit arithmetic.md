---
title: "Taylor error bounds and finite-digit arithmetic"
---

> [!TLDR]
> Taylor's theorem gives a polynomial approximation and a bound for its error. Finite-digit arithmetic adds round-off error, which limits how small a useful step size can be.

## Worked lecture material

This note has two parts. The first part builds Taylor polynomials and uses the remainder term to bound their error. The second part shows how a computer stores numbers with finite precision and how round-off error combines with approximation error.

##### Mathematical preliminaries and error analysis

Approximate a function $f$ by an easily evaluated function $\widehat f$. The lecture lists $\cos x$, $e^x$, and $\sqrt x$ as examples of functions to approximate. Polynomials, including Taylor polynomials, are a common choice.

For $f(x)=e^x$, take $P_1(x)=b_0+b_1x$. Match the value and slope at zero:

$$
P_1(0)=f(0)=1,\qquad P_1'(0)=f'(0)=1.
$$

It follows that $b_0=b_1=1$, so $P_1(x)=1+x$. The remaining questions are how to improve the approximation and how to measure the error.

![[Kyle Kabasares - Numerical Analysis - Linear Taylor approximation to the exponential.png|**Fig. 1** The linear Taylor polynomial matches the exponential and its slope at zero.]]

Suppose information about a function and its derivatives at $x=a$ is available, including $f(a)$ and $f''(a)$. The aim is to approximate $f$ at other points by a polynomial of degree at most two, $P_2(x)=b_0+b_1x+b_2x^2$. The next step is to choose the coefficients by matching at $a$.

Choose $b_0,b_1,b_2$ so that $P_2(x)=b_0+b_1x+b_2x^2$ agrees with $f$, $f'$ and $f''$ at $x=a$. Since $P_2'(x)=b_1+2b_2x$ and $P_2''(x)=2b_2$, the matching conditions form the linear system

$$
\begin{aligned}
b_0+b_1a+b_2a^2&=f(a),\\
b_1+2b_2a&=f'(a),\\
2b_2&=f''(a).
\end{aligned}
$$

Solve from the last equation upward.

$$
\begin{aligned}
b_2&=\tfrac12 f''(a),\\
b_1&=f'(a)-2b_2a=f'(a)-f''(a)a,\\
b_0&=f(a)-b_1a-b_2a^2=f(a)-f'(a)a+\tfrac12 f''(a)a^2.
\end{aligned}
$$

Substitution and collection by derivative give the quadratic Taylor polynomial.

$$
\begin{aligned}
P_2(x)&=f(a)+f'(a)(x-a)+\tfrac12 f''(a)(a^2-2xa+x^2)\\
&=f(a)+f'(a)(x-a)+\tfrac12 f''(a)(x-a)^2.
\end{aligned}
$$

The order of each derivative matches the power of $x-a$. The degree-one Taylor polynomial is $P_1(x)=f(a)+f'(a)(x-a)$. In general, knowing $f(a)$ and the derivative values $f^{(j)}(a)$ for $j=1,\ldots,n$ gives the data for a degree-$n$ Taylor polynomial.

The degree-$n$ Taylor polynomial at $a$ is

$$
P_n(x)=f(a)+f'(a)(x-a)+\cdots+\frac{f^{(n)}(a)}{n!}(x-a)^n.
$$

For $f(x)=e^x$ and $a=0$, every derivative at the center equals $1$, so $P_n(x)=1+x+\tfrac12 x^2+\cdots+x^n/n!$.

For $f(x)=\log x$ and $a=1$, the first derivative is $1/x$, the second is $-1/x^2$, and the general formula is $f^{(n)}(x)=(-1)^{n-1}(n-1)!/x^n$ for $n\ge 1$. Thus

$$
P_1(x)=x-1,\qquad P_2(x)=x-1-\tfrac12(x-1)^2.
$$

##### Taylor's theorem

Suppose $f\in C^n[a,b]$ and $f^{(n+1)}$ exists on $(a,b)$. Let $x_0\in[a,b]$. For $x\in[a,b]$ distinct from $x_0$, there is a point $\xi$ between $x_0$ and $x$ such that

$$
\begin{aligned}
f(x)&=P_n(x)+r_n(x),\\
P_n(x)&=\sum_{j=0}^{n}\frac{f^{(j)}(x_0)}{j!}(x-x_0)^j,\\
r_n(x)&=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}.
\end{aligned}
$$

The remainder $r_n$ is the error of the degree-$n$ Taylor approximation. The point $\xi$ is not known, so the remainder cannot be evaluated exactly. To bound it, replace $|f^{(n+1)}(\xi)|$ by its largest value between $x_0$ and $x$. This gives the standard recipe used in all examples below:

1. Write $r_n$ with the correct derivative and power.
2. Bound $|f^{(n+1)}|$ on the interval that contains $\xi$.
3. Bound $|x-x_0|^{n+1}$ on the interval of interest.

For $f(x)=e^x$, $x_0=0$, $n=2$ and $0<x\le 1$, the polynomial is $P_2(x)=1+x+\tfrac12 x^2$, and the remainder is $e^\xi x^3/3!$ for $0<\xi<x$. At $x=0$ the error is zero.

![[Kyle Kabasares - Numerical Analysis - Quadratic Taylor error.png|**Fig. 2** Sketch of the gap between a function and its Taylor approximation.]]

The exponential example gives $|r_2(x)|\le e/6\approx 0.453$ for $0\le x\le 1$, using $x^3\le 1$ and $e^\xi\le e$.

One example asks for a quadratic approximation to $f(x)=\sin x$ around $x_0=\pi/2$.

![[Kyle Kabasares - Numerical Analysis - Sine function.png|**Fig. 3** The sine function, with its maximum at the Taylor expansion center $\pi/2$.]]

At $\pi/2$, the value is $1$, the first derivative is $0$, and the second derivative is $-1$. Therefore

$$
\begin{aligned}
P_2(x)&=1-\tfrac12(x-\pi/2)^2\\
&=-\tfrac12 x^2+\tfrac{\pi}{2}x+1-\tfrac{\pi^2}{8}.
\end{aligned}
$$

The error to plot is

$$
R_2(x)=-\frac{(x-\pi/2)^3}{6}\cos\xi,
$$

where $\xi$ lies between $\pi/2$ and $x$.

For $f(x)=e^x$ expanded about zero and evaluated at $x=1$, how large must $n$ be to guarantee $R_n(1)\le 10^{-9}$? Since $0<\xi<1$ and $1<e^\xi<3$,

$$
\frac{1}{(n+1)!}<R_n(1)=\frac{e^\xi}{(n+1)!}<\frac{3}{(n+1)!}.
$$

The upper bound is below $10^{-9}$ when $n\ge 12$.

##### More remainder bounds

Use the triangle inequality $|x+y|\le |x|+|y|$ when bounding a remainder. For $f(x)=e^x\sin x$ about $x_0=0$, the derivatives are $f'(x)=e^x(\sin x+\cos x)$, $f''(x)=2e^x\cos x$ and $f'''(x)=2e^x(\cos x-\sin x)$. The quadratic remainder is therefore

$$
|R_2(x)|=\left|\frac{f'''(\xi)}{3!}x^3\right|=\left|\frac{x^3e^\xi}{3}\right||\cos\xi-\sin\xi|.
$$

Since $-\sin\xi=\sin(-\xi)$, the trigonometric factor is at most $|\cos\xi|+|\sin(-\xi)|\le2$. The expansion center is $0$ and $\xi$ lies between $0$ and $x$. Thus for $x\in[-\pi/4,\pi/4]$,

$$
|R_2(x)|\le\frac23 e^{\pi/4}|x|^3\le\frac23 e^{\pi/4}\left(\frac\pi4\right)^3.
$$

The final bound is about $0.71$. A sharper bound uses $|\cos\xi-\sin\xi|\le\sqrt2$, but the triangle inequality is simpler and is enough here.

For $f(x)=e^x$ expanded at $a=1$, find $n$ so that $|R_n(x)|\le 10^{-3}$ throughout $[0,1]$. Since $f^{(n+1)}(\xi)=e^\xi\le e$ and $|x-1|^{n+1}\le1$ regardless of the parity of $n+1$, it suffices that

$$
|R_n(x)|=\frac{e^\xi |x-1|^{n+1}}{(n+1)!}\le\frac e{(n+1)!}\le10^{-3}.
$$

The exponential remainder bound requires $(n+1)!\ge e/10^{-3}\approx2718.28$. This first holds at $n=6$, since $6!=720$ and $7!=5040$.

For another example, bound $\frac{e^\xi}{5!}(\cos\xi-2\sin\xi)$ for $\xi\in[2,6]$. The triangle inequality gives $|\cos\xi-2\sin\xi|\le|\cos\xi|+2|\sin\xi|\le3$, and $e^\xi/5!\le e^6/5!$. The absolute value of the product is at most $3e^6/5!$.

##### Taylor polynomial example 1

The exercise has four parts.

1. Find $P_4(x)$ for $e^x$ about $x_0=0$ on $[-1,1]$.
2. Write the remainder term.
3. Use the remainder to bound the error of $P_4(-0.5)$ as an approximation to $e^{-0.5}$.
4. Use a calculator to find the absolute error.

At $x_0=0$, the exponential has $f^{(j)}(0)=1$ for all $j$. Therefore

$$
P_4(x)=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!},
\qquad
R_4(x)=\frac{f^{(5)}(\xi)(x-x_0)^5}{5!}=\frac{e^\xi x^5}{5!}.
$$

The remainder point $\xi$ lies between the evaluation point $x$ and the expansion center $x_0$. At $x=-0.5$, this gives $-0.5\le \xi\le 0$, so $e^\xi\le1$ and

$$
|R_4(-0.5)|\le\frac{(0.5)^5}{120}\approx2.60\times10^{-4}.
$$

The polynomial gives $P_4(-0.5)=1-0.5+0.125-0.0208333+0.0026042\approx0.6067708$, and $e^{-0.5}\approx0.6065307$. The absolute error is about $2.40\times10^{-4}$, which is below the bound, as it must be.

##### 1.2 Round-off errors and computer arithmetic

Mathematically, $(\sqrt{3})^2=3$. A computer may return a nearby value because the intermediate value $\sqrt{3}$ is represented with finite precision. The resulting approximation error is called **round-off error**.

##### Decimal machine numbers

Write the significand in normalized form, $y=0.d_1d_2d_3\ldots\times10^n$ with $d_1\ne0$. For example, $3/62=0.048387\ldots=0.48387\ldots\times10^{-1}$. The floating-point representation $\operatorname{fl}(y)$ retains $k$ digits.

- **Chopping** discards the digits after $d_k$.
- **Rounding** adds one unit in the last retained place if $d_{k+1}\ge 5$, carrying as needed. If $d_{k+1}<5$, it gives the same result as chopping.

For example, $\pi=0.314159265\ldots\times10^1$. Five-digit chopping yields $0.31415\times10^1$, and five-digit rounding yields $0.31416\times10^1$ because the sixth digit is $9$.

##### Approximation errors

For an approximation $p^*$ to $p$, the signed error is $p-p^*$, the absolute error is $|p-p^*|$, and the relative error is $|p-p^*|/|p|$ when $p\ne 0$.

The absolute error $|p-p^*|$ depends on the scale and units of the quantity. The relative error $|p-p^*|/|p|$, for $p\ne 0$, is invariant under a change of units.

- **Modeling and input errors** arise when approximating real applications and from errors in the input data. The margin mentions Monte Carlo methods for diagnosing errors.
- **Approximation errors in computation** include interpolation, integration, discretization and convergence errors. Discretization replaces a continuous problem with a discrete one. The notes describe convergence errors as tending to behave more monotonically.
- **Round-off errors** arise from finite-precision representation of real numbers.

The working assumption is that approximation errors dominate round-off errors. The derivative example below shows where this assumption fails.

##### Finite-digit arithmetic

The machine first represents each operand as a floating-point number, then represents the result of the operation in the same format.

$$
\begin{aligned}
x\oplus y&=\operatorname{fl}(\operatorname{fl}(x)+\operatorname{fl}(y)),\\
x\ominus y&=\operatorname{fl}(\operatorname{fl}(x)-\operatorname{fl}(y)),\\
x\otimes y&=\operatorname{fl}(\operatorname{fl}(x)\times\operatorname{fl}(y)),\\
x\oslash y&=\operatorname{fl}(\operatorname{fl}(x)\div\operatorname{fl}(y)).
\end{aligned}
$$

Take $x=5/7=0.714285\ldots$ and $y=1/3=0.33333\ldots$. With five-digit chopping, $\operatorname{fl}(x)=0.71428$ and $\operatorname{fl}(y)=0.33333$. With five-digit rounding, $\operatorname{fl}(5/7)=0.71429$ and $\operatorname{fl}(1/3)=0.33333$.

Using the chopped inputs, machine addition gives

$$
x\oplus y=\operatorname{fl}(0.71428+0.33333)=0.10476\times10^1=1.0476.
$$

The exact sum is $22/21$, so the relative error is about $0.18\times10^{-4}$.

Example 3 asks for the second- and third-order Taylor polynomials of $f(x)=\cos x$ about $x_0=0$. Check the hypotheses of Taylor's theorem first, including continuity of derivatives through order $n$, existence of $f^{(n+1)}$, and inclusion of the center in the interval. Cosine is smooth on $\mathbb R$. Its successive derivatives are $-\sin x$, $-\cos x$, $\sin x$ and $\cos x$.

Using $f^{(j)}(x_0)(x-x_0)^j/j!$ for the term of order $j$, the second-order formula gives

$$
\cos x=\cos 0-x\sin 0-\frac{x^2}{2}\cos 0+\frac{x^3}{6}\sin\xi
=1-\frac{x^2}{2}+\frac{x^3}{6}\sin\xi,
$$

where $\xi$ lies between $0$ and $x$. The third-order polynomial is also $1-x^2/2$ because $f^{(3)}(0)=\sin 0=0$. The third-order remainder is $R_3(x)=x^4\cos\xi/24$, with $\xi$ again between $0$ and $x$.

##### Error analysis for cosine

At $x=0.01$, the second-order approximation is $1-\tfrac12(0.01)^2=0.99995$. For some $\xi$ between $0$ and $0.01$,

$$
\begin{aligned}
\cos(0.01)&=0.99995+\frac{10^{-6}}6\sin\xi,\\
|\cos(0.01)-0.99995|&=\frac{10^{-6}}6|\sin\xi|\le\frac{10^{-6}}6\approx1.67\times10^{-7}.
\end{aligned}
$$

The third-order remainder gives a sharper bound with the same polynomial: $|R_3(0.01)|\le10^{-8}/24\approx4.2\times10^{-10}$.

##### Choosing a degree for sine

Find the smallest integer $n$ for which the Taylor remainder of $\sin x$ about $x_0=\pi/4$ can be bounded by $10^{-6}$ throughout $[0,\pi/4]$. The remainder is

$$
R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-\pi/4)^{n+1}
$$

with $\xi$ between $x$ and $\pi/4$. All derivatives of sine are bounded in absolute value by $1$. When $n+1$ is even, the absolute value of the power is $(x-\pi/4)^{n+1}$. When $n+1$ is odd, it is $(\pi/4-x)^{n+1}$. Both are bounded by $(\pi/4)^{n+1}$. Try successive values of $n$ in

$$
|R_n(x)|\le\frac{(\pi/4)^{n+1}}{(n+1)!}\le 10^{-6}.
$$

The preceding bound has order of magnitude $10^{-6}$ at $n=7$, $10^{-7}$ at $n=8$, and $10^{-8}$ at $n=9$. The notes underline $n=9$. Direct evaluation gives about $3.6\times10^{-6}$ at $n=7$ and $3.13\times10^{-7}$ at $n=8$, so $n=8$ is the first degree that meets the target using this bound.

##### Discretization error in a derivative

Approximate $f'(x_0)$ for $f(x)=\sin x$ at $x_0=1.2$. The function value is $\sin(1.2)\approx 0.932$. Discretize the interval $[a,b]$ and use a neighboring point $x_0+h$.

![[Kyle Kabasares - Numerical Analysis - Forward discretization grid.png|**Fig. 4** Discretization of $[a,b]$ with a forward step $h$ from $x_0$.]]

Let $h>0$. Substitute $x=x_0+h$ into the Taylor formula, so $x-x_0=h$.

$$
f(x_0+h)=f(x_0)+hf'(x_0)+\frac{h^2}{2}f''(x_0)+\cdots
+\frac{h^n}{n!}f^{(n)}(x_0)+\frac{h^{n+1}}{(n+1)!}f^{(n+1)}(\xi_+),
\tag{2}
$$

where $x_0<\xi_+<x_0+h$. Substituting $x=x_0-h$ gives $x-x_0=-h$ and

$$
f(x_0-h)=f(x_0)-hf'(x_0)+\frac{h^2}{2}f''(x_0)+\cdots,
\tag{3}
$$

with the remainder evaluated at a point between $x_0-h$ and $x_0$.

Rearrange (2) to isolate the derivative.

$$
f'(x_0)=\underbrace{\frac{f(x_0+h)-f(x_0)}{h}}_{f_h'(x_0)}
-\left(\frac h2 f''(x_0)+\frac{h^2}{6}f^{(3)}(x_0)+\cdots\right).
$$

The **forward difference** $f_h'(x_0)$ approximates the derivative. Its absolute error is $|f'(x_0)-f_h'(x_0)|$, whose leading term for small $h$ and $f''(x_0)\ne 0$ is $h|f''(x_0)|/2$. A bounded second derivative near $x_0$ ensures an $O(h)$ error.

![[Kyle Kabasares - Numerical Analysis - Forward difference slope.png|**Fig. 5** The forward difference uses the secant slope from $x_0$ to $x_0+h$ to approximate the tangent slope at $x_0$.]]

For $f(x)=\sin x$ and $x_0=1.2$, the exact derivative is $\cos(1.2)=0.3623\ldots$. At $h=0.1$ the forward difference gives $0.315\ldots$. Since $|f''(x_0)|/2=\sin(1.2)/2\approx0.466$, the predicted absolute discretization error is about $0.466h$.

| Step size $h$ | Observed absolute error |
| ---: | ---: |
| $10^{-1}$ | $4.71\times10^{-2}$ |
| $10^{-2}$ | $4.66\times10^{-3}$ |
| $10^{-3}$ | $4.66\times10^{-4}$ |
| $10^{-4}$ | $4.66\times10^{-5}$ |
| $10^{-7}$ | $4.62\times10^{-8}$ |
| $10^{-8}$ | $4.36\times10^{-10}$ |
| $10^{-9}$ | $5.59\times10^{-8}$ |
| $10^{-10}$ | $1.67\times10^{-7}$ |
| $10^{-11}$ | $7.93\times10^{-6}$ |

The observed error begins to grow as round-off dominates. To aim for

$$
\left|\cos(1.2)-\frac{\sin(1.2+h)-\sin(1.2)}h\right|<10^{-10},
$$

the first-order estimate alone suggests trying $h=10^{-10}/0.466\approx 10^{-9}/4$. That choice falls in the regime where the round-off term matters.

![[Kyle Kabasares - Numerical Analysis - Round-off crossover.png|**Fig. 6** Log-log sketch of the absolute error against $h$. The line represents the first-order discretization error and the irregular curve marks the small-step regime where round-off dominates. The sketch labels the crossover near $10^{-9}$.]]

A simple model explains the crossover. In double precision, each function value has a relative rounding error of about $\varepsilon=2^{-52}\approx2.2\times10^{-16}$. The difference $\sin(1.2+h)-\sin(1.2)$ then has an absolute error of about $\varepsilon$, and division by $h$ gives a round-off error of about $\varepsilon/h$. The total error is approximately

$$
E(h)\approx0.466\,h+\frac{\varepsilon}{h}.
$$

The first term decreases with $h$ and the second term increases. Setting $E'(h)=0$ gives $h_{\mathrm{opt}}=\sqrt{\varepsilon/0.466}\approx2\times10^{-8}$ and $E(h_{\mathrm{opt}})=2\sqrt{0.466\,\varepsilon}\approx2\times10^{-8}$. Thus the target $10^{-10}$ is out of reach for this formula in double precision. The value $4.36\times10^{-10}$ at $h=10^{-8}$ is a lucky cancellation of rounding errors, not a reliable result.

```graph
bounds: [-13.6, 1, 0.2, -12.4]
height: 440
width: 700
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-12, -11], [-0.5, -11]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[-12, -11], [-12, 0.4]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[-12, -11], [-12, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12, -11.399, '10⁻¹²'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-10, -11], [-10, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-10, -11.399, '10⁻¹⁰'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-8, -11], [-8, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-8, -11.399, '10⁻⁸'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-6, -11], [-6, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-6, -11.399, '10⁻⁶'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-4, -11], [-4, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-4, -11.399, '10⁻⁴'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-2, -11], [-2, -10.829]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-2, -11.399, '10⁻²'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, -10], [-11.862, -10]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, -10, '10⁻¹⁰'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, -8], [-11.862, -8]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, -8, '10⁻⁸'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, -6], [-11.862, -6]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, -6, '10⁻⁶'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, -4], [-11.862, -4]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, -4, '10⁻⁴'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, -2], [-11.862, -2]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, -2, '10⁻²'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-12, 0], [-11.862, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-12.138, 0, '10⁰'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [-6.25, -11.75, 'step size h'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [-11.85, 0.45, 'absolute error'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: curve, def: [[-10.6, -10.5, -10.4, -10.3, -10.2, -10.1, -10, -9.9, -9.8, -9.7, -9.6, -9.5, -9.4, -9.3, -9.2, -9.1, -9, -8.9, -8.8, -8.7, -8.6, -8.5, -8.4, -8.3, -8.2, -8.1, -8, -7.9, -7.8, -7.7, -7.6, -7.5, -7.4, -7.3, -7.2, -7.1, -7, -6.9, -6.8, -6.7, -6.6, -6.5, -6.4, -6.3, -6.2, -6.1, -6, -5.9, -5.8, -5.7, -5.6, -5.5, -5.4, -5.3, -5.2, -5.1, -5, -4.9, -4.8, -4.7, -4.6, -4.5, -4.4, -4.3, -4.2, -4.1, -4, -3.9, -3.8, -3.7, -3.6, -3.5, -3.4, -3.3, -3.2, -3.1, -3, -2.9, -2.8, -2.7, -2.6, -2.5, -2.4, -2.3, -2.2, -2.1, -2, -1.9, -1.8, -1.7, -1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1], [-10.9316, -10.8316, -10.7316, -10.6316, -10.5316, -10.4316, -10.3316, -10.2316, -10.1316, -10.0316, -9.9316, -9.8316, -9.7316, -9.6316, -9.5316, -9.4316, -9.3316, -9.2316, -9.1316, -9.0316, -8.9316, -8.8316, -8.7316, -8.6316, -8.5316, -8.4316, -8.3316, -8.2316, -8.1316, -8.0316, -7.9316, -7.8316, -7.7316, -7.6316, -7.5316, -7.4316, -7.3316, -7.2316, -7.1316, -7.0316, -6.9316, -6.8316, -6.7316, -6.6316, -6.5316, -6.4316, -6.3316, -6.2316, -6.1316, -6.0316, -5.9316, -5.8316, -5.7316, -5.6316, -5.5316, -5.4316, -5.3316, -5.2316, -5.1316, -5.0316, -4.9316, -4.8316, -4.7316, -4.6316, -4.5316, -4.4316, -4.3316, -4.2316, -4.1316, -4.0316, -3.9316, -3.8316, -3.7316, -3.6316, -3.5316, -3.4316, -3.3316, -3.2316, -3.1316, -3.0316, -2.9316, -2.8316, -2.7316, -2.6316, -2.5316, -2.4316, -2.3316, -2.2316, -2.1316, -2.0316, -1.9316, -1.8316, -1.7316, -1.6316, -1.5316, -1.4316, -1.3316]], att: {strokeColor: '#2455e6', strokeWidth: 2, dash: 2}},
  {type: curve, def: [[-12, -11.9, -11.8, -11.7, -11.6, -11.5, -11.4, -11.3, -11.2, -11.1, -11, -10.9, -10.8, -10.7, -10.6, -10.5, -10.4, -10.3, -10.2, -10.1, -10, -9.9, -9.8, -9.7, -9.6, -9.5, -9.4, -9.3, -9.2, -9.1, -9, -8.9, -8.8, -8.7, -8.6, -8.5, -8.4, -8.3, -8.2, -8.1, -8, -7.9, -7.8, -7.7, -7.6, -7.5, -7.4, -7.3, -7.2, -7.1, -7, -6.9, -6.8, -6.7, -6.6, -6.5, -6.4, -6.3, -6.2, -6.1, -6, -5.9, -5.8, -5.7, -5.6, -5.5, -5.4, -5.3, -5.2, -5.1, -5, -4.9, -4.8, -4.7], [-3.6536, -3.7536, -3.8536, -3.9536, -4.0536, -4.1536, -4.2536, -4.3536, -4.4536, -4.5536, -4.6536, -4.7536, -4.8536, -4.9536, -5.0536, -5.1536, -5.2536, -5.3536, -5.4536, -5.5536, -5.6536, -5.7536, -5.8536, -5.9536, -6.0536, -6.1536, -6.2536, -6.3536, -6.4536, -6.5536, -6.6536, -6.7536, -6.8536, -6.9536, -7.0536, -7.1536, -7.2536, -7.3536, -7.4536, -7.5536, -7.6536, -7.7536, -7.8536, -7.9536, -8.0536, -8.1536, -8.2536, -8.3536, -8.4536, -8.5536, -8.6536, -8.7536, -8.8536, -8.9536, -9.0536, -9.1536, -9.2536, -9.3536, -9.4536, -9.5536, -9.6536, -9.7536, -9.8536, -9.9536, -10.0536, -10.1536, -10.2536, -10.3536, -10.4536, -10.5536, -10.6536, -10.7536, -10.8536, -10.9536]], att: {strokeColor: '#e76f51', strokeWidth: 2, dash: 2}},
  {type: curve, def: [[-12, -11.9, -11.8, -11.7, -11.6, -11.5, -11.4, -11.3, -11.2, -11.1, -11, -10.9, -10.8, -10.7, -10.6, -10.5, -10.4, -10.3, -10.2, -10.1, -10, -9.9, -9.8, -9.7, -9.6, -9.5, -9.4, -9.3, -9.2, -9.1, -9, -8.9, -8.8, -8.7, -8.6, -8.5, -8.4, -8.3, -8.2, -8.1, -8, -7.9, -7.8, -7.7, -7.6, -7.5, -7.4, -7.3, -7.2, -7.1, -7, -6.9, -6.8, -6.7, -6.6, -6.5, -6.4, -6.3, -6.2, -6.1, -6, -5.9, -5.8, -5.7, -5.6, -5.5, -5.4, -5.3, -5.2, -5.1, -5, -4.9, -4.8, -4.7, -4.6, -4.5, -4.4, -4.3, -4.2, -4.1, -4, -3.9, -3.8, -3.7, -3.6, -3.5, -3.4, -3.3, -3.2, -3.1, -3, -2.9, -2.8, -2.7, -2.6, -2.5, -2.4, -2.3, -2.2, -2.1, -2, -1.9, -1.8, -1.7, -1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1], [-3.6536, -3.7536, -3.8536, -3.9536, -4.0536, -4.1536, -4.2536, -4.3536, -4.4536, -4.5536, -4.6536, -4.7536, -4.8536, -4.9536, -5.0536, -5.1536, -5.2536, -5.3536, -5.4536, -5.5536, -5.6536, -5.7535, -5.8535, -5.9535, -6.0535, -6.1535, -6.2534, -6.3533, -6.4532, -6.553, -6.6526, -6.7521, -6.8513, -6.9499, -7.0478, -7.1445, -7.2393, -7.3312, -7.4187, -7.4996, -7.5708, -7.6289, -7.6697, -7.6898, -7.6873, -7.6624, -7.6175, -7.5562, -7.4825, -7.4, -7.3114, -7.2187, -7.1235, -7.0264, -6.9283, -6.8295, -6.7303, -6.6308, -6.5311, -6.4313, -6.3314, -6.2315, -6.1315, -6.0316, -5.9316, -5.8316, -5.7316, -5.6316, -5.5316, -5.4316, -5.3316, -5.2316, -5.1316, -5.0316, -4.9316, -4.8316, -4.7316, -4.6316, -4.5316, -4.4316, -4.3316, -4.2316, -4.1316, -4.0316, -3.9316, -3.8316, -3.7316, -3.6316, -3.5316, -3.4316, -3.3316, -3.2316, -3.1316, -3.0316, -2.9316, -2.8316, -2.7316, -2.6316, -2.5316, -2.4316, -2.3316, -2.2316, -2.1316, -2.0316, -1.9316, -1.8316, -1.7316, -1.6316, -1.5316, -1.4316, -1.3316]], att: {strokeColor: '#d1495b', strokeWidth: 3}},
  {type: point, def: [-1, -1.327], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-2, -2.3316], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-3, -3.3316], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-4, -4.3316], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-7, -7.3354], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-8, -9.3605], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-9, -7.2526], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-10, -6.7773], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: point, def: [-11, -5.1007], att: {size: 3, face: 'o', fixed: true, withLabel: false, fillColor: '#111111', strokeColor: '#111111'}},
  {type: line, def: [[-7.661, -11], [-7.661, -7.6916]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true, dash: 2}},
  {type: text, def: [-2, -3.1, 'truncation 0.466 h'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'top', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [-11.7, -3.6, 'round-off ≈ ε/h'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#e76f51', useMathJax: false}},
  {type: text, def: [-4.6, -6.6, 'sum of both'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'top', strokeColor: '#d1495b', useMathJax: false}},
  {type: text, def: [-7.55, -10.3, 'h ≈ 2×10⁻⁸'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555', useMathJax: false}},
  {type: text, def: [-3.5, -9.2, '● observed (table)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#111111', useMathJax: false}}
]
```

**Fig. 6a** Forward-difference error for $\sin x$ at $x_0=1.2$ on log-log axes. The dashed lines are the truncation error $0.466h$ (slope $1$) and the round-off estimate $\varepsilon/h$ (slope $-1$). The solid curve is their sum, with its minimum near $h\approx2\times10^{-8}$. The points are the table values. Below the minimum, the observed errors scatter under the round-off estimate.

##### Algorithms and their properties

**Accuracy** is one feature of a good numerical algorithm. Its design should make it possible to determine the magnitude of the error.

**Efficiency** means reaching an acceptable error tolerance in a reasonable amount of computation time. It depends on the rate of convergence, storage requirements and the number of floating-point operations (FLOPs).

Consider $P(x)=c_0+c_1x+c_2x^2+\cdots+c_nx^n$. One approach builds the partial sums $c_0$, $c_0+c_1x$, $(c_0+c_1x)+c_2x^2$, and so forth. If each term $c_kx^k$ is computed from scratch, the multiplications sum to $1+2+\cdots+n=n(n+1)/2$, of order $O(n^2)$. Repeated work can be avoided by retaining intermediate products, such as $x^2$ when forming $x^3$, or by writing the polynomial in nested form.

$$
P(x)=c_0+x\bigl(c_1+x(c_2+\cdots+x(c_{n-1}+xc_n)\cdots)\bigr).
$$

The nested evaluation costs $O(n)$ operations.

**Robustness** means reaching the correct result within an acceptable tolerance or terminating with a warning when the method cannot achieve that accuracy. A problem is **ill-conditioned** if small perturbations in the input can produce large changes in the result.

An algorithm is **backward stable** if its computed result is the exact solution of a slightly perturbed problem.

##### Error accumulation

For initial error $e_0$, the model $e_n=c_0ne_0$ with constant $c_0$ describes linear growth. The model $e_n=c_1^ne_0$ with $c_1>1$ describes exponential growth.

For example, compute

$$
y_n=\int_0^1\frac{x^n}{x+10}\,dx,\qquad n=1,2,\ldots,30.
$$

Combining integrands gives

$$
y_n+10y_{n-1}=\int_0^1\frac{x^n+10x^{n-1}}{x+10}\,dx
=\int_0^1x^{n-1}\,dx=\frac1n.
$$

The forward recurrence is $y_n=1/n-10y_{n-1}$ with $y_0=\ln(11)-\ln(10)$. Thus $y_1=1-10(\ln(11)-\ln(10))$ and $y_2=\tfrac12-10y_1$. Each step multiplies the contribution from the initial value by $-10$. Its magnitude grows as $10^n|y_0|$ within the expanded expression, and a perturbation in $y_0$ is amplified by the same factor $10^n$.

This is exponential growth with $c_1=10$. A rounding error of about $10^{-16}$ in $y_0$ becomes an error of about $10^{14}$ in $y_{30}$, although the true values satisfy $0<y_n<1/(10(n+1))$. The recurrence run backward, $y_{n-1}=(1/n-y_n)/10$, divides errors by $10$ at each step and is stable.

The root-finding problems and stopping tests that follow this material are in [[Bisection, fixed-point, Newton, and secant iterations]].

##### Review topics for Chapters 1 and 2

- **Chapter 1.** Taylor polynomials and approximation error. Review chopping, rounding, finite-digit arithmetic, types of error and the damaging effects of round-off. Review accuracy, efficiency, robustness and stability of algorithms.
- **Chapter 2.** Root finding. For bisection, review assumptions, algorithm, advantages and disadvantages. For fixed-point (Picard) iteration, also review existence and uniqueness and convergence. For Newton's method and the secant method, review derivation, algorithm, convergence and error estimation.

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

---
title: "Finite differences and Richardson calculations"
---

> [!TLDR]
> Taylor expansions give difference formulas for derivatives and their error orders. Richardson extrapolation combines two step sizes to cancel the leading error term.

## Worked lecture material

A difference quotient replaces the limit in the definition of the derivative by a finite step $h$. Taylor's theorem tells how large the resulting error is. Once the form of the error is known, two estimates with different steps can be combined so that the leading error term cancels. This is Richardson extrapolation.

##### Approximating derivatives

Numerical derivatives help solve differential equations when a closed form is unavailable. As motivation, suppose the position $\mechanical{s}(t)$ of a particle moving along a line is known at several times $t$. Estimate the signed velocity at $t=1.2$ from the two recorded positions. The speed is the magnitude of that velocity.

$$
\mechanical{s}'(1.2)\approx\frac{\mechanical{s}(1.2)-\mechanical{s}(1.1)}{1.2-1.1}.
$$

The notes give no units for these sample times or positions.

For a general function, put $x=a+h$ in the definition of the derivative.

$$
f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}
=\lim_{h\to0}\frac{f(a+h)-f(a)}h.
$$

The second-degree Taylor formula is

$$
f(a+h)=f(a)+hf'(a)+\frac{h^2}{2!}f''(a)+\frac{h^3}{3!}f^{(3)}(\xi).
$$

Here $\xi$ is between $a$ and $a+h$. Using the first-degree formula with its second-derivative remainder instead gives

$$
\frac{f(a+h)-f(a)}h=f'(a)+\frac h2 f''(\xi).
$$

The absolute error in the two-point difference is

$$
\left|f'(a)-\frac{f(a+h)-f(a)}{h}\right|=\frac{|h|}{2}|f''(\xi)|.
$$

For the position example, $f=\mechanical{s}$, $a=1.2$ and $h=-0.1$, so the backward difference has first-order error, with magnitude bounded by $0.1$ times half a bound on the second derivative.

For a better approximation, take the centered difference. Expand $f(a+h)$ and $f(a-h)$ about $a$, with $\xi_+$ and $\xi_-$ in the respective intervals. Subtraction cancels the constant and quadratic terms.

$$
\begin{aligned}
f(a+h)-f(a-h)&=2hf'(a)+\frac{h^3}{3!}\bigl[f^{(3)}(\xi_+)+f^{(3)}(\xi_-)\bigr],\\
f'(a)-\frac{f(a+h)-f(a-h)}{2h}
&=-\frac{h^2}{12}\bigl[f^{(3)}(\xi_+)+f^{(3)}(\xi_-)\bigr].
\end{aligned}
$$

The centered difference is second order when the third derivative is bounded. The symmetry is the reason: the $h^2f''(a)/2$ terms of the two expansions are equal and cancel. The notes distinguish the two-point forward formula ($h>0$) and backward formula ($h<0$), the three-point midpoint formula, and the three-point endpoint formula.

##### Richardson extrapolation

What if the data are unequally spaced? The lecture uses samples of $f(x)=e^{1.5x}$. The exact derivative at $1.2$ is therefore known, $M=f'(1.2)=1.5e^{1.8}\approx9.074471$, so every error below can be checked.

| $x$ | $1.15$ | $1.2$ | $1.225$ | $1.3$ | $1.4$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $f(x)=e^{1.5x}$ | $5.612521$ | $6.049647$ | $6.280817$ | $7.0286876$ | $8.166170$ |

![[Kyle Kabasares - Numerical Analysis - Unequally spaced derivative samples.png|**Fig. 30** Samples at $1.2$, $1.225$ and $1.3$ provide two forward step sizes from the first node.]]

Let $N(h)=[f(1.2+h)-f(1.2)]/h$. A negative $h$ gives a backward difference. The four available steps give these first-order estimates.

| Step $h$ | $N(h)$ | Error $M-N(h)$ |
| ---: | ---: | ---: |
| $0.025$ | $9.246764$ | $-0.172293$ |
| $0.1$ | $9.790401$ | $-0.715930$ |
| $-0.05$ | $8.742529$ | $0.331943$ |
| $0.2$ | $10.582612$ | $-1.508141$ |

The errors are roughly proportional to $h$, as the first-order theory predicts. Their signs follow the sign of $h$.

**The error expansion.** Taylor expansion about $1.2$ gives

$$
f(1.2+h)=f(1.2)+hf'(1.2)+\frac{h^2}{2!}f''(1.2)+\frac{h^3}{3!}f^{(3)}(1.2)+\cdots.
$$

Subtract $f(1.2)$ and divide by $h$. This gives

$$
M-N(h)=K_1h+K_2h^2+K_3h^3+\cdots,\qquad K_1=-\frac{f''(1.2)}{2!},\quad K_2=-\frac{f^{(3)}(1.2)}{3!}.
$$

The constants $K_i$ do not depend on $h$. This is the property that Richardson extrapolation uses.

**One rule for first-order methods.** Take a second step $h/r$, where $r\ne0,1$ can be any real number, also a negative one. Then

$$
M-N(h/r)=K_1\frac hr+K_2\frac{h^2}{r^2}+O(h^3).
$$

Multiply this equation by $r$ and subtract the equation for $h$. The $K_1h$ terms cancel, and division by $r-1$ gives

$$
M=\frac{rN(h/r)-N(h)}{r-1}-\frac{K_2}{r}h^2+O(h^3).
\tag{R}
$$

The combination is second order, although each estimate is only first order. Three cases occur in the lecture.

1. **Shorter step on the same side, $r=4$.** With $h=0.1$ and $h/4=0.025$,

   $$
   M\approx\frac{4N(h/4)-N(h)}3
   =\frac13\left[4\frac{f(1.225)-f(1.2)}{0.025}-\frac{f(1.3)-f(1.2)}{0.1}\right]\approx9.065552,
   $$

   with error $0.008919$ and remainder $-K_2h^2/4$. The error drops from $0.172$ for the better single estimate to $0.009$.

2. **Step on the opposite side, $r=-2$.** With $h=0.1$ and $-h/2=-0.05$,

   $$
   M\approx\frac{2N(-h/2)+N(h)}3=\frac{2(8.742529)+9.790401}{3}\approx9.091820,
   $$

   with error $-0.017348$ and remainder $K_2h^2/2$. Here the squared step $(-h/2)^2$ is positive, which explains the sign of the remainder.

3. **Half step, $r=2$.** For a general point $x_0$ and $D(h)=[f(x_0+h)-f(x_0)]/h$,

   $$
   f'(x_0)\approx2D(h/2)-D(h),
   $$

   with remainder $-K_2h^2/2$. This is the standard textbook form of the rule. Burden and Faires write it as $N_2(h)=2N_1(h/2)-N_1(h)$.

The original derivations of cases 1 and 2 are kept below in the notation of the lecture, as a check of rule (R).

$$
\begin{aligned}
3M-4N(h/4)+N(h)&=K_2(h^2/4-h^2)+O(h^3), &\qquad M-\frac{4N(h/4)-N(h)}3&=-\frac{K_2}{4}h^2+O(h^3),\\
3M-2N(-h/2)-N(h)&=\tfrac32 K_2 h^2+O(h^3), &\qquad M-\frac{2N(-h/2)+N(h)}3&=O(h^2).
\end{aligned}
$$

```graph
bounds: [-3.55, 1.1, 0.25, -8]
height: 440
width: 640
axis: false
drag: false
showNavigation: false
keepAspectRatio: false
elements: [
  {type: line, def: [[-3, -7], [-0.2, -7]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[-3, -7], [-3, 0.5]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, lastArrow: true}},
  {type: line, def: [[-3, -7], [-3, -6.8875]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3, -7.2625, '10⁻³'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-2, -7], [-2, -6.8875]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-2, -7.2625, '10⁻²'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-1, -7], [-1, -6.8875]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-1, -7.2625, '10⁻¹'], att: {fixed: true, fontSize: 12, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -7], [-2.9664, -7]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -7, '10⁻⁷'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -6], [-2.9664, -6]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -6, '10⁻⁶'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -5], [-2.9664, -5]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -5, '10⁻⁵'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -4], [-2.9664, -4]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -4, '10⁻⁴'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -3], [-2.9664, -3]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -3, '10⁻³'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -2], [-2.9664, -2]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -2, '10⁻²'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, -1], [-2.9664, -1]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, -1, '10⁻¹'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: line, def: [[-3, 0], [-2.9664, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1, fixed: true}},
  {type: text, def: [-3.0336, 0, '10⁰'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'middle', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [-1.6, -7.5, 'step size h'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top', strokeColor: '#222222', useMathJax: false}},
  {type: text, def: [-2.95, 0.55, 'absolute error'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'bottom', strokeColor: '#222222', useMathJax: false}},
  {type: curve, def: [[-3, -2.9559, -2.9118, -2.8677, -2.8236, -2.7795, -2.7354, -2.6913, -2.6472, -2.6031, -2.559, -2.5149, -2.4708, -2.4267, -2.3826, -2.3385, -2.2944, -2.2503, -2.2062, -2.162, -2.1179, -2.0738, -2.0297, -1.9856, -1.9415, -1.8974, -1.8533, -1.8092, -1.7651, -1.721, -1.6769, -1.6328, -1.5887, -1.5446, -1.5005, -1.4564, -1.4123, -1.3682, -1.3241, -1.28, -1.2359, -1.1918, -1.1477, -1.1036, -1.0595, -1.0154, -0.9713, -0.9272, -0.8831, -0.839, -0.7949, -0.7508, -0.7067, -0.6626, -0.6185, -0.5744, -0.5302, -0.4861, -0.442, -0.3979], [-2.1669, -2.1228, -2.0786, -2.0345, -1.9904, -1.9462, -1.9021, -1.858, -1.8138, -1.7697, -1.7255, -1.6813, -1.6372, -1.593, -1.5488, -1.5046, -1.4604, -1.4162, -1.3719, -1.3277, -1.2834, -1.2391, -1.1948, -1.1505, -1.1062, -1.0618, -1.0174, -0.973, -0.9285, -0.884, -0.8395, -0.7949, -0.7502, -0.7055, -0.6607, -0.6159, -0.571, -0.526, -0.4809, -0.4356, -0.3903, -0.3448, -0.2992, -0.2534, -0.2075, -0.1613, -0.1149, -0.0682, -0.0213, 0.026, 0.0735, 0.1215, 0.17, 0.2189, 0.2683, 0.3184, 0.3691, 0.4206, 0.4729, 0.5263]], att: {strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [[-3, -2.9559, -2.9118, -2.8677, -2.8236, -2.7795, -2.7354, -2.6913, -2.6472, -2.6031, -2.559, -2.5149, -2.4708, -2.4267, -2.3826, -2.3385, -2.2944, -2.2503, -2.2062, -2.162, -2.1179, -2.0738, -2.0297, -1.9856, -1.9415, -1.8974, -1.8533, -1.8092, -1.7651, -1.721, -1.6769, -1.6328, -1.5887, -1.5446, -1.5005, -1.4564, -1.4123, -1.3682, -1.3241, -1.28, -1.2359, -1.1918, -1.1477, -1.1036, -1.0595, -1.0154, -0.9713, -0.9272, -0.8831, -0.839, -0.7949, -0.7508, -0.7067, -0.6626, -0.6185, -0.5744, -0.5302, -0.4861, -0.442, -0.3979], [-5.4681, -5.3799, -5.2917, -5.2035, -5.1153, -5.0271, -4.9389, -4.8507, -4.7625, -4.6743, -4.5861, -4.4979, -4.4097, -4.3215, -4.2333, -4.1451, -4.0569, -3.9687, -3.8804, -3.7922, -3.704, -3.6158, -3.5276, -3.4394, -3.3512, -3.263, -3.1748, -3.0866, -2.9984, -2.9102, -2.822, -2.7338, -2.6455, -2.5573, -2.4691, -2.3809, -2.2927, -2.2045, -2.1162, -2.028, -1.9398, -1.8515, -1.7633, -1.675, -1.5867, -1.4984, -1.4101, -1.3218, -1.2334, -1.1451, -1.0566, -0.9681, -0.8796, -0.7909, -0.7022, -0.6134, -0.5244, -0.4352, -0.3459, -0.2562]], att: {strokeColor: '#d1495b', strokeWidth: 2.5}},
  {type: curve, def: [[-3, -2.9559, -2.9118, -2.8677, -2.8236, -2.7795, -2.7354, -2.6913, -2.6472, -2.6031, -2.559, -2.5149, -2.4708, -2.4267, -2.3826, -2.3385, -2.2944, -2.2503, -2.2062, -2.162, -2.1179, -2.0738, -2.0297, -1.9856, -1.9415, -1.8974, -1.8533, -1.8092, -1.7651, -1.721, -1.6769, -1.6328, -1.5887, -1.5446, -1.5005, -1.4564, -1.4123, -1.3682, -1.3241, -1.28, -1.2359, -1.1918, -1.1477, -1.1036, -1.0595, -1.0154, -0.9713, -0.9272, -0.8831, -0.839, -0.7949, -0.7508, -0.7067, -0.6626, -0.6185, -0.5744, -0.5302, -0.4861, -0.442, -0.3979], [-5.7689, -5.6807, -5.5925, -5.5042, -5.416, -5.3277, -5.2395, -5.1512, -5.063, -4.9747, -4.8864, -4.7982, -4.7099, -4.6216, -4.5333, -4.445, -4.3566, -4.2683, -4.18, -4.0916, -4.0032, -3.9148, -3.8264, -3.7379, -3.6495, -3.5609, -3.4724, -3.3838, -3.2952, -3.2066, -3.1179, -3.0291, -2.9403, -2.8514, -2.7625, -2.6734, -2.5843, -2.4951, -2.4058, -2.3163, -2.2267, -2.137, -2.0471, -1.957, -1.8667, -1.7762, -1.6854, -1.5944, -1.5031, -1.4114, -1.3193, -1.2268, -1.1338, -1.0404, -0.9463, -0.8516, -0.7561, -0.6599, -0.5628, -0.4646]], att: {strokeColor: '#2a9d8f', strokeWidth: 2.5}},
  {type: line, def: [[-1.5, -6.7], [-0.5, -5.7]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: text, def: [-0.45, -5.7, 'slope 1'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'middle', strokeColor: '#555555', useMathJax: false}},
  {type: line, def: [[-1.5, -6.7], [-1, -5.7]], att: {straightFirst: false, straightLast: false, strokeColor: '#555555', strokeWidth: 1.5, fixed: true, dash: 2}},
  {type: text, def: [-1.05, -5.6, 'slope 2'], att: {fixed: true, fontSize: 12, anchorX: 'right', anchorY: 'bottom', strokeColor: '#555555', useMathJax: false}},
  {type: text, def: [-0.95, -0.35, 'forward'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'top', strokeColor: '#2455e6', useMathJax: false}},
  {type: text, def: [-0.6, -2.4, 'Richardson'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [-0.6, -2.85, '2N(h/2) − N(h)'], att: {fixed: true, fontSize: 12, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f', useMathJax: false}},
  {type: text, def: [-1.95, -3, 'centered'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'bottom', strokeColor: '#d1495b', useMathJax: false}}
]
```

**Fig. 30a** Absolute error of three derivative estimates for $e^{1.5x}$ at $x=1.2$ against the step $h$, on log-log axes. The forward difference has slope $1$. The centered difference and the Richardson combination $2N(h/2)-N(h)$ have slope $2$. Each tenfold decrease in $h$ reduces their error a hundredfold.

##### Adding a third step size

The sample at $x=1.4$ gives a step of $0.2=2h$. With three estimates, both the $K_1h$ and the $K_2h^2$ terms can be cancelled. Combine the three errors $M-N(2h)$, $a(M-N(h))$ and $b(M-N(-h/2))$. To cancel the terms in $K_1h$ and $K_2h^2$, require

$$
2+a-\tfrac12b=0,\qquad 4+a+\tfrac14b=0.
$$

Solve the system to obtain

$$
\begin{bmatrix}a\\b\end{bmatrix}
=\frac43\begin{bmatrix}1/4&1/2\\-1&1\end{bmatrix}
\begin{bmatrix}-2\\-4\end{bmatrix}
=\begin{bmatrix}-10/3\\-8/3\end{bmatrix}.
$$

The combined coefficient of $M$ is $1+a+b=-5$. Dividing by it gives the third-order approximation

$$
M=-\tfrac15\left[N(2h)-\tfrac{10}{3}N(h)-\tfrac83N(-h/2)\right]+O(h^3).
$$

With $N(2h)\approx10.582612$, this gives $M\approx9.073094$, with error $0.001378$. Each additional step size removes one more power of $h$.

| Estimate | Value | Absolute error |
| --- | ---: | ---: |
| Forward difference, $h=0.025$ | $9.246764$ | $0.172293$ |
| Richardson, $r=4$ | $9.065552$ | $0.008919$ |
| Richardson, $r=-2$ | $9.091820$ | $0.017348$ |
| Three steps, $2h$, $h$, $-h/2$ | $9.073094$ | $0.001378$ |

##### Finite differences

The derivative is the limit of the forward quotient as $h\to0$. Substitute the Taylor expansion of $f(x_0+h)$ about $x_0$ and cancel $f(x_0)$. Retaining the remainder after the first derivative gives

$$
\frac{f(x_0+h)-f(x_0)}h=f'(x_0)+\frac h2 f''(\xi),
$$

where $\xi$ lies between $x_0$ and $x_0+h$. Thus the forward difference has error of order $h$.

For $h>0$, the backward and centered approximations are

$$
f'(x_0)\approx\frac{f(x_0)-f(x_0-h)}h,\qquad
f'(x_0)\approx\frac{f(x_0+h)-f(x_0-h)}{2h},
$$

respectively.

To use four nodes, interpolate $f$ at $x_0-h$, $x_0$, $x_0+h$ and $x_0+2h$ with a cubic $P_3$, then approximate $f'(x_0)$ by $P_3'(x_0)$. This has the form

$$
a_1 f(x_0-h)+a_2f(x_0)+a_3f(x_0+h)+a_4f(x_0+2h).
$$

The first term of $P_3(x)$ in the Lagrange representation is

$$
f(x_0-h)\frac{(x-x_0)(x-x_0-h)(x-x_0-2h)}{(-h)(-2h)(-3h)}.
$$

With $u=x-x_0$, the three remaining terms of the Lagrange interpolant are

$$
f(x_0)\frac{(u+h)(u-h)(u-2h)}{2h^3}
-f(x_0+h)\frac{(u+h)u(u-2h)}{2h^3}
+f(x_0+2h)\frac{(u+h)u(u-h)}{6h^3}.
$$

Differentiate each numerator and evaluate at $u=0$. In node order $x_0-h,x_0,x_0+h,x_0+2h$, the numerator derivatives are $2h^2,-h^2,-2h^2,-h^2$. Dividing by the denominators gives

$$
f'(x_0)\approx P_3'(x_0)
=\frac{-\tfrac13 f(x_0-h)-\tfrac12 f(x_0)+f(x_0+h)-\tfrac16 f(x_0+2h)}{h}.
$$

The weights sum to zero, so the formula gives $0$ for a constant function, as it must. For $f(x)=x$, it gives $(\tfrac13+1-\tfrac13)h/h=1$.

##### Quadrature fragments

The same lecture pages also start the topic of numerical integration. The full treatment is in [[Trapezoidal, Simpson, and Gaussian quadrature]], [[Quadrature from interpolation]] and [[Gaussian and Romberg quadrature]].

The review note labeled “Gaussian Quadrature” here shows the endpoint **trapezoidal rule**, $\int_{x_0}^{x_0+h} f(x)\,dx\approx (h/2)[f(x_0)+f(x_0+h)]$.

![[Kyle Kabasares - Numerical Analysis - Endpoint trapezoid.png|**Fig. 31** A trapezoid based on the function values at the two endpoints.]]

**Closed Newton–Cotes formulas.** Approximate $\int_a^b f(x)\,dx$ by integrating the Lagrange interpolant on equally spaced nodes that include $a$ and $b$. Five nodes give an interpolant of degree at most four.

![[Kyle Kabasares - Numerical Analysis - Five closed Newton-Cotes nodes.png|**Fig. 32** Five equally spaced interpolation nodes with $x_0=a$ and $x_4=b$.]]

## Source

Kyle Kabasares, *Numerical Analysis (Math 130, UC Merced 2016)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $t$ | $\unit{s}$ | Time | Independent variable in the particle example. The recorded values have no specified unit. |
| $\mechanical{s}(t)$ | $\unit{m}$ | Position | Signed position along the particle's line of motion. |

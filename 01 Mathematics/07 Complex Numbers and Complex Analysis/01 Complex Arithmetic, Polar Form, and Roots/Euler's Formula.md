---
title: "Euler’s formula – exponential notation"
---

> [!TLDR]
> Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ gives the point on the unit circle at angle $\theta$. With it, multiplication of complex numbers adds their angles.

## Exponential notation of [[Complex Numbers]]

**Euler's formula** gives an alternative notation for [[Complex Numbers]]:

$$
e^{i\theta} = \cos\theta + i\sin\theta.
$$

Read the formula geometrically. The real part $\cos\theta$ is the horizontal coordinate and the imaginary part $\sin\theta$ is the vertical coordinate. Because $\cos^2\theta+\sin^2\theta=1$, the point $e^{i\theta}$ is always on the unit circle, at the angle $\theta$ (in radians) from the positive real axis. A positive angle turns counterclockwise.

```graph
bounds: [-1.75, 1.4, 1.75, -1.4]
height: 480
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
  {type: circle, def: [[0, 0], 1], att: {fixed: true, strokeColor: '#2455e6', strokeWidth: 2.5}},
  {type: curve, def: [f:0.25*cos(x), f:0.25*sin(x), 0, 1], att: {strokeColor: '#555555', strokeWidth: 1.5}},
  {type: line, def: [[0, 0], [0.5403, 0.8415]], att: {straightFirst: false, straightLast: false, strokeColor: '#222222', strokeWidth: 2, fixed: true}},
  {type: line, def: [[0, 0], [0.5403, 0]], att: {straightFirst: false, straightLast: false, strokeColor: '#c0392b', strokeWidth: 4, fixed: true}},
  {type: line, def: [[0.5403, 0], [0.5403, 0.8415]], att: {straightFirst: false, straightLast: false, strokeColor: '#1e8449', strokeWidth: 4, fixed: true}},
  {type: line, def: [[0, 0.8415], [0.5403, 0.8415]], att: {straightFirst: false, straightLast: false, strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: point, def: [0.5403, 0.8415], att: {size: 4, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: point, def: [1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0.7071, 0.7071], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0, 1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [-1, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: point, def: [0, -1], att: {size: 3, fixed: true, withLabel: false, fillColor: '#2455e6', strokeColor: '#2455e6'}},
  {type: text, def: [0.58, 0.95, 'eⁱᶿ, θ = 1'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.3, 0.13, 'θ'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.27, -0.1, 'cos θ'], att: {fixed: true, fontSize: 14, color: '#c0392b', anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.58, 0.4, 'sin θ'], att: {fixed: true, fontSize: 14, color: '#1e8449', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, -0.12, 'θ = 0, 2π: 1'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.79, 0.78, 'θ = π/4'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-0.06, 1.1, 'θ = π/2: i'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [-1.05, 0.11, 'θ = π: −1'], att: {fixed: true, fontSize: 13, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.06, -1.12, 'θ = 3π/2: −i'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.68, 0.1, 'Re'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.06, 1.33, 'Im'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 1** The point $e^{i\theta}$ for $\theta=1\ \mathrm{rad}$ lies on the unit circle. Its projection on the real axis is $\cos\theta$ (red) and its height is $\sin\theta$ (green). The blue points mark the special values in the list below.

A complex number with modulus $r$ and argument $\theta$ is then $z=r(\cos\theta+i\sin\theta)=re^{i\theta}$. For the derivation of the formula from the power series, see [[06.05 Euler’s formula]].

## Multiplication of Complex Numbers using Exponential notation

For multiplication we get the relation:

$$
e^{i\theta} e^{i\varphi} = e^{i\theta + i\varphi} = e^{i(\theta + \varphi)} = \cos(\theta + \varphi) + i \sin(\theta + \varphi).
$$

Thus multiplication by $e^{i\varphi}$ rotates a point by the angle $\varphi$. If you expand the left side with Euler's formula, you get the addition formulas for cosine and sine.

## Important Values

Each value is the point on the unit circle at the given angle (Fig. 1).

No rotation ($\theta=0$)

$$
e^{i 0} = 1
$$

Rotation by $\theta=\pi/4$ ($45^\circ$)

$$
e^{i\frac{\pi}{4}} = \frac{1}{\sqrt{2}} + \frac{i}{\sqrt{2}} = \frac{1}{\sqrt{2}} (1+i)
$$

Rotation by $\theta=\pi/2$ ($90^\circ$)

$$
e^{i\frac{\pi}{2}} = i
$$

Rotation by $\theta=\pi$ ($180^\circ$)

$$
e^{i\pi} = -1
$$

Rotation by $\theta=3\pi/2$ ($270^\circ$)

$$
e^{i \frac{3\pi}{2}} = -i
$$

Rotation by $\theta=2\pi$ ($360^\circ$)

$$
e^{i2\pi} = 1
$$

> [!note]
> These values follow from Euler's formula and do not depend on a convention. Only the drawing orientation is a convention: a positive angle turns counterclockwise.

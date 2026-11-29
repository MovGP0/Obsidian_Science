---
title: "Father and mother wavelets"
---

> [!TLDR]
> The father wavelet (scaling function) $\varphi$ is built from low-pass filter coefficients $h_k$, and the mother wavelet $\psi$ from high-pass coefficients $g_k = (-1)^k h_{N-1-k}$. The two filters split the band at $\omega = \pi/2$ and satisfy $|H(\omega)|^2 + |G(\omega)|^2 = 2$.

> [!note]
> - The **father wavelet** (scaling function) captures **approximation**.
>   It behaves like a **low-pass filter**: it keeps the slow, smooth, large-scale parts of the signal (approximations, trends).
> - The **mother wavelet** captures **detail**.
>   It acts like a **high-pass filter**: it keeps the sharp changes, edges, or fine details in the signal.

The mother wavelet can be derived from the father wavelet.

----

The **father wavelet** $\varphi(t)$ is given using the **low-pass filter coefficients** $h_k$:
$$\varphi(t) = \sqrt{2} \sum_{k} h_k \, \varphi(2t - k)$$

----

The **mother wavelet** $\psi(t)$ is given using the **high-pass filter coefficients** $g_{k}$:
$$\psi(t) = \sqrt{2} \sum_{k} g_k \, \varphi(2t - k)$$

## Derivation

Given the father wavelet $\varphi(t)$ and the filter coefficients $h_{k}$, we can construct the mother wavelet $\psi(t)$ with the coefficients $g_k$ using the relation:
$$g_k=(−1)^k  h_{1−k}$$

Other texts use $g_k = (-1)^k h_{N-1-k}$ (see below). For even $N$, the two index conventions differ only by a shift of $N-2$ in $k$.

> [!caution]
> The father wavelet is **not uniquely** derivable from the mother wavelet.

----
## Low-pass filter coefficients $h_{k}$ ↔ low-pass filter transfer function $H(ω)$

Let the **low-pass filter coefficients** be $h_k$, for $k=0,1,…,N−1$.

### from Time $t$ to Frequency $\omega$ domain

$$H(z) = \sum_{k=0}^{N-1} h_k z^{-k}$$

On the unit circle $z = e^{i\omega}$:

$$H(\omega) = \sum_{k=0}^{N-1} h_k e^{-i\omega k}$$

###  from Frequency $\omega$ to Time $t$ domain

$$h_k = \frac{1}{2\pi} \int_{-\pi}^{\pi} H(\omega) e^{i\omega k} \, d\omega$$

The **low-pass coefficients** $h_k$ are the _time-domain impulse response_ of the low-pass filter transfer function $H(\omega)$.

----

## High-pass filter coefficients $g_{k}$ ↔ high-pass filter transfer function $G(z)$

This uses the alternating-flip relation of the **conjugate quadrature filter** (CQF, Smith–Barnwell), which enforces orthogonality in wavelets. The classic quadrature mirror filter (QMF) relation $g_k = (-1)^k h_k$ does not give orthogonal wavelets for $N > 2$.

Transform from low-pass $h_k$ to high-pass $g_k$:
$$g_k = (-1)^k \, h_{N-1-k}$$

> [!example] Example using the [[Haar Wavelet (Db1)]]
> Low-pass: $h = \left[\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{2}} \right]$
> High-pass: $g = \left[\tfrac{1}{\sqrt{2}}, -\tfrac{1}{\sqrt{2}} \right]$

----

### From low-pass transfer function $H(z)$ to high-pass transfer function $G(z)$

$$G(z) = (-1)^{N-1} z^{-(N-1)} H(-z^{-1}) = -z^{-(N-1)} H(-z^{-1}) \quad (N \text{ even})$$

On the unit circle:

$$G(\omega) = -e^{-i\omega(N-1)} \, \overline{H(\omega+\pi)}$$

> [!info] Intuitively
>  We shift the low-pass response by $\pi$ (i.e., swap low/high frequency bands), take the complex conjugate, and apply a phase factor.

### Mirror symmetry and power complementarity

The magnitude of the phase factor is 1, and conjugation does not change a magnitude. Thus

$$
|G(\omega)| = |H(\omega + \pi)| .
$$

The high-pass response is the low-pass response mirrored about $\omega = \pi/2$: what $H$ passes near $\omega = 0$, $G$ passes near $\omega = \pi$. For an orthogonal wavelet, the low-pass filter also satisfies $|H(\omega)|^2 + |H(\omega+\pi)|^2 = 2$. With the mirror relation this becomes

$$
|H(\omega)|^2 + |G(\omega)|^2 = 2 .
$$

The two filters together keep all of the signal energy: every frequency goes either to the approximation or to the detail, or partly to both.

For the [[Haar Wavelet (Db1)]], $|H(\omega)| = \sqrt2\,|\cos(\omega/2)|$ and $|G(\omega)| = \sqrt2\,|\sin(\omega/2)|$. For the 4-tap [[Daubechies‑4 (Db4)]] filter, $|H(\omega)|^2 = 2\cos^4(\omega/2)\,\bigl(1 + 2\sin^2(\omega/2)\bigr)$ and $|G(\omega)|^2 = 2\sin^4(\omega/2)\,\bigl(1 + 2\cos^2(\omega/2)\bigr)$. Fig. 1 compares them.

```graph
bounds: [-0.42, 1.76, 3.55, -0.22]
height: 380
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[0, 0], [3.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, 0], [0, 1.6]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.5708, 0], [1.5708, 1.5]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: line, def: [[0, 1.41421], [3.1416, 1.41421]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: functiongraph, def: ['f:sqrt(2)*cos(x/2)', 0, 3.1416], att: {strokeColor: '#2455e6', strokeWidth: 2, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:sqrt(2)*sin(x/2)', 0, 3.1416], att: {strokeColor: '#d62828', strokeWidth: 2, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:sqrt(2*cos(x/2)**4*(1+2*sin(x/2)**2))', 0, 3.1416], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:sqrt(2*sin(x/2)**4*(1+2*cos(x/2)**2))', 0, 3.1416], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text, def: [0, -0.07, '0'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [1.5708, -0.07, 'π/2'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [3.1416, -0.07, 'π'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [3.45, 0.08, 'ω'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'bottom'}},
  {type: text, def: [-0.06, 1.41421, '√2'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [-0.06, 1, '1'], att: {fixed: true, fontSize: 14, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [0.25, 1.55, '|H(ω)|'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [2.9, 1.55, '|G(ω)|'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [1.5708, 1.66, 'solid: Db4 (4 taps), dashed: Haar'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 1** Magnitude responses of the low-pass filter H (blue) and the high-pass filter G (red) for Haar (dashed) and Db4 (solid). Each pair is mirror-symmetric about ω = π/2, where both curves pass through 1, and |H|² + |G|² = 2 at every ω. Db4 is flatter at ω = 0 and ω = π and has a sharper transition than Haar.

### From high-pass transfer function $G(z)$ to low-pass transfer function $H(z)$

$$h_k = -(-1)^k \, g_{N-1-k} \quad (N \text{ even})$$

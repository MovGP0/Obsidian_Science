---
title: "Shannon (sinc-based) wavelet"
---

> [!TLDR]
> The Shannon wavelet is an ideal band-pass filter: its spectrum is exactly 1 on $\pi \le |\omega| \le 2\pi$ and 0 elsewhere. In time it is the difference of two sinc functions, $\psi(t) = 2\,\mathrm{sinc}(2t) - \mathrm{sinc}(t)$, which decays only like $1/t$.

![[shannon wavelet.png|**Fig. 1** Shannon mother wavelet without the shift, 2 sinc(2t) − sinc(t), plotted over the horizontal coordinate πt|400]]

## Idea: two ideal low-pass filters

The Shannon wavelet is the simplest wavelet to understand in the frequency domain. Its two functions are ideal filters with box-shaped spectra:

- The **father wavelet** $\phi$ keeps all frequencies $|\omega| \le \pi$ and removes all others. It is an ideal **low-pass** filter.
- The **mother wavelet** $\psi$ keeps the frequencies $\pi \le |\omega| \le 2\pi$ and removes all others. It is an ideal **band-pass** filter.

A band-pass box is a wide low-pass box minus a narrow low-pass box:

$$
\underbrace{\mathbf 1_{\pi \le |\omega| \le 2\pi}}_{\text{band-pass}}
= \underbrace{\mathbf 1_{|\omega| \le 2\pi}}_{\text{low-pass, cutoff } 2\pi}
- \underbrace{\mathbf 1_{|\omega| \le \pi}}_{\text{low-pass, cutoff } \pi}.
$$

The inverse Fourier transform of a low-pass box with cutoff $a$ is a sinc function. With the convention of [[#Fourier-domain formulation]],

$$
\int_{-a}^{a} \frac{1}{2\pi}\,e^{i\omega t}\,d\omega = \frac{\sin(a t)}{\pi t} = \frac{a}{\pi}\,\mathrm{sinc}\!\left(\frac{a t}{\pi}\right),
\qquad \mathrm{sinc}(u) = \frac{\sin(\pi u)}{\pi u}.
$$

For $a = \pi$ this gives $\mathrm{sinc}(t)$, and for $a = 2\pi$ it gives $2\,\mathrm{sinc}(2t)$. The difference is the mother wavelet:

$$
\psi(t) = 2\,\mathrm{sinc}(2t) - \mathrm{sinc}(t) = \frac{\sin(2\pi t) - \sin(\pi t)}{\pi t}.
$$

```graph
bounds: [-7.6, 1.35, 7.6, -1.1]
height: 320
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[-7.3, 0], [-0.6, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-4, -0.95], [-4, 1.2]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0.6, 0], [7.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[4, -0.05], [4, 1.2]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: functiongraph, def: ['f:2/(PI*abs((x+4)/0.4))', -7.2, -4.32], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:-2/(PI*abs((x+4)/0.4))', -7.2, -4.32], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:2/(PI*abs((x+4)/0.4))', -3.68, -0.8], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:-2/(PI*abs((x+4)/0.4))', -3.68, -0.8], att: {strokeColor: '#888888', strokeWidth: 1.5, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:abs((x+4)/0.4)<1e-9 ? 1 : (sin(2*PI*(x+4)/0.4)-sin(PI*(x+4)/0.4))/(PI*(x+4)/0.4)', -7.2, -0.8], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: polygon, def: [[1.6, 0], [1.6, 1], [2.8, 1], [2.8, 0]], att: {fillColor: '#d62828', fillOpacity: 0.3, borders: {strokeColor: '#d62828', strokeWidth: 2.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[5.2, 0], [5.2, 1], [6.4, 1], [6.4, 0]], att: {fillColor: '#d62828', fillOpacity: 0.3, borders: {strokeColor: '#d62828', strokeWidth: 2.5}, vertices: {visible: false}, fixed: true}},
  {type: text, def: [-6.4, -0.3, '−6'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-5.2, -0.3, '−3'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-2.8, -0.3, '3'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-1.6, -0.3, '6'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-0.7, -0.22, 't'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [-3.85, 1.15, 'ψ(t)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [-1.5, 0.7, '±2/(π|t|)'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle', color: '#666666'}},
  {type: text, def: [1.6, -0.12, '−2π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [2.8, -0.12, '−π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [5.2, -0.12, 'π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [6.4, -0.12, '2π'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [7.3, -0.22, 'ω'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [4.15, 1.15, '2π|Ψ(ω)|'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#d62828'}}
]
```

**Fig. 2** Left: the Shannon mother wavelet ψ(t) = 2 sinc(2t) − sinc(t) and the slow envelope ±2/(π|t|). Right: its spectrum, two boxes on π ≤ |ω| ≤ 2π. The wavelet is perfectly localized in frequency but only poorly localized in time.

Fig. 2 shows the trade-off of this wavelet. In frequency, the support is exact: no energy leaks out of the band. In time, the oscillations decay only like $1/|t|$, so a coefficient depends on signal values far away from its center. Smoother wavelets, for example [[Daubechies‑4 (Db4)]], give up the sharp band edges and get a much faster decay in time.

## Father wavelet / Scaling Function $\phi(t)$

Scaling function (father wavelet)

$$\phi(t) = \frac{\sin(\pi t)}{\pi t} = \mathrm{sinc}(t)$$

Its family of dilated and translated versions:

$$\phi^n_k(t) = 2^{n/2}\,\phi(2^n t - k)$$

This forms an ideal low-pass (band-limited) scaling basis. The integer translates $\phi(t - k)$ are the interpolation functions of the sampling theorem for signals with $|\omega| \le \pi$.

## Mother wavelet $\psi(t)$

The derivation above gives the unshifted wavelet $\psi(t) = 2\,\mathrm{sinc}(2t) - \mathrm{sinc}(t)$. Many texts use the version shifted by $1$:

$$\psi(t) = 2\;\mathrm{sinc}\bigl(2(t-1)\bigr)\;-\;\mathrm{sinc}(t-1)$$

Both versions keep exactly the frequencies between $\pi$ and $2\pi$ (and symmetrically over negatives), and both give an orthonormal wavelet basis. The shift changes only the phase of the spectrum, not its magnitude.

## Scaled and shifted wavelets

This generates a complete orthonormal wavelet basis for the signal space.

$$\psi_{n,k}(t) = 2^{n/2}\;\psi(2^n t - k)$$

The scale $n$ moves the band: $\psi_{n,k}$ keeps the frequencies $2^n\pi \le |\omega| \le 2^{n+1}\pi$. Bands with different $n$ do not overlap, so wavelets at different scales are orthogonal.

## Fourier-domain formulation

The shifted mother wavelet has the spectrum

$$
\Psi(\omega)
  = \frac{1}{2\pi} e^{-i\omega}\left[
      \Pi\!\left(\frac{\omega}{\pi} - \tfrac{3}{2}\right)
      + \Pi\!\left(\frac{\omega}{\pi} + \tfrac{3}{2}\right)
    \right]
$$

which transforms to

$$\psi(t) = 2\;\mathrm{sinc}\bigl(2(t-1)\bigr)\;-\;\mathrm{sinc}(t-1)$$

where

$$
\Pi(x) =
\begin{cases}
1, & |x| \le \tfrac12,\\
0, & \text{otherwise}
\end{cases}
$$

The first box $\Pi(\omega/\pi - 3/2)$ is 1 for $\pi \le \omega \le 2\pi$, and the second box is 1 for $-2\pi \le \omega \le -\pi$.

This uses the Fourier convention $\Psi(\omega) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\psi(t)\,e^{-i\omega t}\,dt$ and $\psi(t) = \int_{-\infty}^{\infty}\Psi(\omega)\,e^{i\omega t}\,d\omega$. The phase factor $e^{-i\omega}$ shifts the wavelet by $1$. Without it, $\psi(t) = 2\,\mathrm{sinc}(2t) - \mathrm{sinc}(t)$, which also gives an orthonormal wavelet basis.

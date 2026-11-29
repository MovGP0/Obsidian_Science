---
title: "Fourier Transformation"
---

> [!TLDR]
> The Fourier transform measures how much of each frequency $f$ a signal contains: it correlates the signal with the rotating phasor $e^{i2\pi ft}$ for every $f$. The tables compare the continuous, discrete, windowed, and wavelet versions of this idea.

## Idea: correlate the signal with a rotating phasor

The Fourier transform of a signal $\signal{x}(t)$ is

$$
\signal{X}(\signal{f}) = \int_{-\infty}^{\infty} \signal{x}(t)\,e^{-i2\pi \signal{f} t}\,dt .
\tag{1}
$$

Read this equation as a test that you do once for each frequency $\signal{f}$:

1. Multiply the signal by the phasor $e^{-i2\pi \signal{f} t}$. This phasor turns once around the unit circle in each period $1/\signal{f}$.
2. Add up (integrate) the products.

If $\signal{x}(t)$ contains an oscillation at the frequency $\signal{f}$, the signal and the phasor stay in step. The products then point in the same direction and add up to a large value. If $\signal{x}(t)$ has no component at $\signal{f}$, the products point in all directions and cancel. Thus $|\signal{X}(\signal{f})|$ tells how strong the frequency $\signal{f}$ is in the signal, and $\arg \signal{X}(\signal{f})$ is its phase.

A useful picture is **winding**: draw $\signal{x}(t)\,e^{-i2\pi \signal{f} t}$ in the complex plane. This winds the graph of $\signal{x}(t)$ around the origin, with $\signal{f}$ turns per second. The center of mass of the wound curve is proportional to $\signal{X}(\signal{f})$. Fig. 1 shows the winding for the signal $\signal{x}(t) = 1 + \cos(2\pi \cdot 2\,\mathrm{Hz}\cdot t)$ over a window of $4\,\mathrm{s}$.

```manim
const { Axes, Circle, Dot, Line, Text, DecimalNumber, ParametricFunction, ValueTracker, Create, FadeIn, linear, smooth } = manim;

const f0 = 2, Tw = 4, N = 400, S = 1.4, C = [-3.4, -0.4];
const g = (t) => 1 + Math.cos(2 * Math.PI * f0 * t);
const com = (f) => {
  let re = 0, im = 0;
  for (let k = 0; k < N; k++) {
    const t = (k + 0.5) * Tw / N;
    re += g(t) * Math.cos(-2 * Math.PI * f * t);
    im += g(t) * Math.sin(-2 * Math.PI * f * t);
  }
  return [re / N, im / N];
};
const fT = new ValueTracker(0.5);

const ring = new Circle({ radius: 2 * S, color: '#555555', strokeWidth: 1 }).moveTo([C[0], C[1], 0]);
const hAxis = new Line({ start: [C[0] - 3.0, C[1], 0], end: [C[0] + 3.0, C[1], 0], color: '#777777', strokeWidth: 1 });
const vAxis = new Line({ start: [C[0], C[1] - 3.0, 0], end: [C[0], C[1] + 3.0, 0], color: '#777777', strokeWidth: 1 });
const wound = (f) => new ParametricFunction({
  func: (t) => [C[0] + S * g(t) * Math.cos(-2 * Math.PI * f * t), C[1] + S * g(t) * Math.sin(-2 * Math.PI * f * t)],
  tRange: [0, Tw], numSamples: 600, color: '#f2c94c', strokeWidth: 2,
});
const curve = wound(fT.getValue());
curve.addUpdater((m) => m.become(wound(fT.getValue())));
const comDot = new Dot({ point: [C[0], C[1], 0], color: '#eb5757', radius: 0.12 });
comDot.addUpdater((m) => { const c = com(fT.getValue()); m.moveTo([C[0] + S * c[0], C[1] + S * c[1], 0]); });

const axes = new Axes({ xRange: [0.5, 3, 0.5], yRange: [0, 0.6, 0.2], xLength: 4.4, yLength: 3, tips: false }).moveTo([3.6, -0.6, 0]);
const spec = (fmax) => new ParametricFunction({
  func: (f) => { const c = com(f); const p = axes.c2p(f, Math.hypot(c[0], c[1])); return [p[0], p[1]]; },
  tRange: [0.5, Math.max(fmax, 0.51)], numSamples: 160, color: '#eb5757', strokeWidth: 3,
});
const trace = spec(0.5);
trace.addUpdater((m) => m.become(spec(fT.getValue())));
const xLab = new Text({ text: 'f (Hz)', fontSize: 22, color: '#ffffff' }).moveTo([3.6, -2.75, 0]);
const yLab = new Text({ text: '|center of mass|', fontSize: 22, color: '#eb5757' }).moveTo([3.6, 1.35, 0]);
const title = new Text({ text: 'x(t) = 1 + cos(2π·2t) wound with f turns per second', fontSize: 24, color: '#ffffff' }).moveTo([0, 3.4, 0]);
const fName = new Text({ text: 'f (Hz) =', fontSize: 26, color: '#f2c94c' }).moveTo([C[0] - 0.7, 2.75, 0]);
const fText = new DecimalNumber({ value: 0.5, numDecimalPlaces: 2, fontSize: 26, color: '#f2c94c' }).moveTo([C[0] + 0.35, 2.75, 0]);
fText.addUpdater((m) => m.setValue(fT.getValue()));
const ticks = [1, 2, 3].map((v) => new Text({ text: String(v), fontSize: 20, color: '#ffffff' }).moveTo([axes.c2p(v, 0)[0], axes.c2p(v, 0)[1] - 0.3, 0]));

scene.add(ring, hAxis, vAxis);
await scene.play(new FadeIn(title), new Create(axes), new FadeIn(xLab), new FadeIn(yLab));
scene.add(curve, comDot, trace, fName, fText, ...ticks);
await scene.wait(0.5);
await scene.play(fT.animateTo(1.8, { duration: 4, rateFunc: linear }));
await scene.play(fT.animateTo(2.2, { duration: 4, rateFunc: linear }));
await scene.play(fT.animateTo(3.0, { duration: 3, rateFunc: linear }));
trace.clearUpdaters();
await scene.play(fT.animateTo(2.0, { duration: 2, rateFunc: smooth }));
const note = new Text({ text: 'f = 2 Hz matches the signal: the center of mass leaves the origin', fontSize: 22, color: '#ffffff' }).moveTo([0, -3.4, 0]);
await scene.play(new FadeIn(note));
curve.clearUpdaters(); comDot.clearUpdaters(); fText.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** Winding picture of the Fourier transform. Left: the curve x(t)·e^(−i2πft) in the complex plane and its center of mass (red dot) while f sweeps from 0.5 Hz to 3 Hz. Right: the distance of the center of mass from the origin. It is almost zero, except near f = 2 Hz, where the winding is in step with the signal.

> [!note]
> The center of mass is $\frac{1}{T_w}\int_0^{T_w} \signal{x}(t)\,e^{-i2\pi \signal{f} t}\,dt$. This is Eq. (1) for the signal cut to the window $[0, T_w]$, divided by the window length $T_w$. At $\signal{f} = 2\,\mathrm{Hz}$ its value is $0.5$: half the amplitude of the cosine, because a cosine is the sum of two phasors at $\pm 2\,\mathrm{Hz}$. At $\signal{f} = 0$ it is $1$, the mean value of the signal.

The inverse transform adds the phasors back together, each with its complex amplitude $\signal{X}(\signal{f})$:

$$
\signal{x}(t) = \int_{-\infty}^{\infty} \signal{X}(\signal{f})\,e^{i2\pi \signal{f} t}\,d\signal{f} .
$$

## Example: short signals have wide spectra

A rectangular pulse with height 1 and duration $\signal{T}$ is $\signal{x}(t) = 1$ for $|t| \le \signal{T}/2$ and $0$ otherwise. Eq. (1) gives

$$
\signal{X}(\signal{f}) = \int_{-\signal{T}/2}^{\signal{T}/2} e^{-i2\pi \signal{f} t}\,dt
= \frac{\sin(\pi \signal{f} \signal{T})}{\pi \signal{f}}
= \signal{T}\,\mathrm{sinc}(\signal{f}\signal{T}),
\qquad \mathrm{sinc}(u) = \frac{\sin(\pi u)}{\pi u}.
$$

The first zeros of the spectrum are at $\signal{f} = \pm 1/\signal{T}$. Thus a pulse of $1\,\mathrm{ms}$ has a main lobe that is $2\,\mathrm{kHz}$ wide, and a pulse of $1\,\mu\mathrm{s}$ has a main lobe that is $2\,\mathrm{MHz}$ wide.

```graph
bounds: [-7.3, 1.55, 7.6, -0.42]
height: 300
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[-6.7, 0], [-1.3, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-4, -0.05], [-4, 1.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0.7, 0], [7.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[4, -0.05], [4, 1.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [[-6.4, -4.8, -4.8, -3.2, -3.2, -1.6], [0, 0, 1, 1, 0, 0]], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:abs((x-4)/0.6)<1e-9 ? 1 : abs(sin(PI*(x-4)/0.6)/(PI*(x-4)/0.6))', 1, 7], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: text, def: [-5.6, -0.15, '−1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-4.8, -0.15, '−T/2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-3.2, -0.15, 'T/2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-2.4, -0.15, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-1.5, -0.32, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-3.85, 1.3, 'x(t)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [1.6, -0.15, '−4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2.8, -0.15, '−2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.4, -0.15, '−1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4.6, -0.15, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [5.2, -0.15, '2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [6.4, -0.15, '4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [7.5, -0.32, 'f (Hz)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [4.15, 1.3, '|X(f)| = |T sinc(fT)|'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#d62828'}}
]
```

**Fig. 2** Rectangular pulse with height 1 and duration T = 1 s (left) and the magnitude of its spectrum, with the peak value T = 1 (right). The main lobe is between the first zeros at f = ±1/T.

The Gaussian pulse is a special case: its transform is also a Gaussian,

$$
\signal{x}(t) = e^{-\pi (t/\tau)^2}
\quad\Longleftrightarrow\quad
\signal{X}(\signal{f}) = \tau\, e^{-\pi (\signal{f}\tau)^2}.
$$

The width in time is proportional to $\tau$, and the width in frequency is proportional to $1/\tau$. If you make the pulse two times shorter, its spectrum becomes two times wider (Fig. 3). This **time–bandwidth trade-off** applies to all signals: the product of the duration and the bandwidth (both measured as standard deviations) cannot be smaller than $1/(4\pi)$, and only the Gaussian reaches this limit.

```graph
bounds: [-7.3, 1.55, 7.6, -0.42]
height: 300
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
axis: false
elements: [
  {type: line, def: [[-6.7, 0], [-1.3, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-4, -0.05], [-4, 1.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0.7, 0], [7.4, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[4, -0.05], [4, 1.35]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: functiongraph, def: ['f:exp(-PI*((x+4)/1.6)**2)', -6.4, -1.6], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:exp(-4*PI*((x+4)/1.6)**2)', -6.4, -1.6], att: {strokeColor: '#2455e6', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: functiongraph, def: ['f:exp(-PI*((x-4)/0.6)**2)', 1, 7], att: {strokeColor: '#d62828', strokeWidth: 3, fixed: true}},
  {type: functiongraph, def: ['f:0.5*exp(-0.25*PI*((x-4)/0.6)**2)', 1, 7], att: {strokeColor: '#d62828', strokeWidth: 2.5, dash: 2, fixed: true}},
  {type: text, def: [-5.6, -0.15, '−1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-2.4, -0.15, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-1.5, -0.32, 't (s)'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-3.85, 1.3, 'x(t)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#2455e6'}},
  {type: text, def: [1.6, -0.15, '−4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2.8, -0.15, '−2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [5.2, -0.15, '2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [6.4, -0.15, '4'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [7.5, -0.32, 'f (Hz)'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle'}},
  {type: text, def: [4.15, 1.3, '|X(f)|'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', color: '#d62828'}},
  {type: text, def: [-6.9, 1.1, 'solid: τ = 1 s'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-6.9, 0.9, 'dashed: τ = 0.5 s'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 3** Gaussian pulses with peak value 1 and τ = 1 s (solid) or τ = 0.5 s (dashed), left, and their Gaussian spectra with the peak value τ, right. The shorter pulse has the wider and lower spectrum.

## Overview

| Transform Name                                  | Time Domain            | Time Length   | Amplitude            | Frequency Domain         | Frequency Length  | Notes                                       |
| ----------------------------------------------- | ---------------------- | ------------- | -------------------- | ------------------------ | ----------------- | ------------------------------------------- |
| **Fourier Transform (FT)**                      | Continuous             | Infinite      | Continuous           | Continuous               | Infinite          | Idealized, continuous signals               |
| **Inverse Fourier Transform (IFT)**             | ^^                     | ^^            | ^^                   | ^^                       | ^^                | Recovers signal from FT                     |
| **Discrete-Time Fourier Transform (DTFT)**      | Discrete               | Infinite      | Continuous           | Continuous (periodic)    | Infinite          | Theoretical for sampled signals             |
| **Discrete Fourier Transform (DFT)**            | Discrete               | Finite        | Continuous           | Discrete                 | Finite            | Assumes periodicity over window             |
| **Quantized Discrete Fourier Transform (QDFT)** | Discrete               | Finite        | Discrete (quantized) | Discrete                 | Finite            | Adds quantization noise floor               |
| **Short-Time Fourier Transform (STFT)**         | Continuous or Discrete | Finite window | Continuous           | Continuous or Discrete   | Finite per window | Time–frequency analysis                     |
| **Continuous Wavelet Transform (CWT)**          | Continuous             | Infinite      | Continuous           | Continuous (scale+shift) | Infinite          | Uses scalable wavelets instead of sinusoids |
| **Discrete Wavelet Transform (DWT)**            | Discrete               | Finite        | Continuous           | Discrete (scale+shift)   | Finite            | Often implemented via filter banks          |
| **Quantized Discrete Wavelet Transform (QDWT)** | Discrete               | Finite        | Discrete (quantized) | Discrete (scale+shift)   | Finite            | Used in compression (e.g., JPEG2000)        |
> [!note] Quantized transforms
> "Quantized DFT" (QDFT) and "Quantized DWT" (QDWT) are not standard transform names. They are the ordinary DFT or DWT applied to quantized samples $Q(\signal{x}[n])$, as in an A/D converter or a compression codec. Quantization adds an error to the samples, which shows up as a noise floor in the spectrum. The transform itself does not change.

## Forward and Inverse Formulas

| Transform Name                              | Time → Frequency                                                                                    | Frequency → Time                                                                                                                  | Notes                                                                                                                            |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Fourier Transform (FT)                      | $X(f) = \int_{-\infty}^\infty x(t)\,e^{-i 2\pi f t}\, dt$                                           | $x(t) = \int_{-\infty}^\infty X(f)\,e^{i 2\pi f t}\, df$                                                                          |                                                                                                                                  |
| Discrete-Time Fourier Transform (DTFT)      | $X(e^{i\omega}) = \sum_{n=-\infty}^\infty x[n]\,e^{-i \omega n}$                                    | $x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{i\omega})\,e^{i \omega n} \, d\omega$                                               |                                                                                                                                  |
| Discrete Fourier Transform (DFT)            | $X[k] = \sum_{n=0}^{N-1} x[n]\,e^{-i \frac{2\pi}{N} k n}$                                           | $x[n] = \frac{1}{N} \sum_{k=0}^{N-1} X[k]\,e^{i \frac{2\pi}{N} k n}$                                                              |                                                                                                                                  |
| Quantized Discrete Fourier Transform (QDFT) | $X_Q[k] = \sum_{n=0}^{N-1} Q(x[n])\,e^{-i \frac{2\pi}{N} k n}$                                      | $x_Q[n] = Q\left( \frac{1}{N} \sum_{k=0}^{N-1} X_Q[k]\,e^{i \frac{2\pi}{N} k n} \right)$                                          | $Q(\cdot)$ is a quantization function<br>(e.g., rounding to nearest fixed step)                                                  |
| Short-Time Fourier Transform (STFT)         | $X(t, f) = \int_{-\infty}^\infty x(\tau)\,w(\tau-t)\,e^{-i 2\pi f \tau}\, d\tau$                    | $x(t) = \frac{1}{C_w} \int_{-\infty}^\infty \int_{-\infty}^\infty X(\tau, f)\,w(t-\tau)\,e^{i 2\pi f t} \, df \, d\tau$           | $C_w = \int_{-\infty}^\infty w(t)^2\, dt$ (real window $w$) |
| Continuous Wavelet Transform (CWT)          | $W(a,b) = \frac{1}{\sqrt{\|a\|}} \int_{-\infty}^\infty x(t)\,\psi^*\!\left(\frac{t-b}{a}\right) dt$ | $x(t) = \frac{1}{C_\psi} \int_{-\infty}^\infty \int_{-\infty}^\infty W(a,b)\,\frac{1}{\sqrt{\|a\|}}\,\psi\!\left(\frac{t-b}{a}\right) \frac{da\,db}{a^2}$ | $C_\psi = \int_{-\infty}^\infty \frac{\|\hat\psi(\omega)\|^2}{\|\omega\|}\, d\omega < \infty$, with $\hat\psi(\omega) = \int_{-\infty}^\infty \psi(t)\,e^{-i\omega t}\, dt$ |
| Discrete Wavelet Transform (DWT)            | $c_{j,k} = \langle x, \varphi_{j,k} \rangle$, $d_{j,k} = \langle x, \psi_{j,k} \rangle$ | $x[n] = \sum_k c_{J,k}\,\varphi_{J,k}[n] + \sum_{j=1}^{J} \sum_k d_{j,k}\,\psi_{j,k}[n]$ | Similar to CWT but evaluated at discrete scales and positions; often via filter banks.<br>Inverse DWT via synthesis filter bank. Inverse as shown for orthogonal wavelets. See [[Wavelet Transformation]]. |
| Quantized Discrete Wavelet Transform (QDWT) | $W_Q(j,k) = \text{DWT}\left( Q(x[n]) \right)$                                                       | $x_Q[n] = Q\left( \text{IDWT}(W_Q(j,k)) \right)$                                                                                  | Same as DWT but input samples $x[n]$ are quantized                                                                           |

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $t$ | $\mathrm{s}$ | Time | Time variable of the continuous signal. |
| $\signal{f}$ | $\mathrm{Hz}$ | Frequency | Frequency at which the transform tests the signal. |
| $\omega$ | $\mathrm{rad}$ | Normalized angular frequency | Angular frequency per sample in the DTFT, $\omega \in [-\pi, \pi]$. |
| $\signal{x}(t)$, $x[n]$ | — | Signal | Continuous-time or sampled signal. Its unit depends on the measured quantity. |
| $\signal{X}(\signal{f})$ | — | Spectrum | Fourier transform of the signal. Its unit is the signal unit times seconds. |
| $\signal{T}$ | $\mathrm{s}$ | Pulse duration | Duration of the rectangular pulse. |
| $\tau$ | $\mathrm{s}$ | Gaussian width | Width parameter of the Gaussian pulse. |
| $T_w$ | $\mathrm{s}$ | Window length | Length of the time window in the winding picture. |

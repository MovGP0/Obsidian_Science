---
title: "Vector representation of spinors in physics"
---

> [!TLDR]
> A spin-½ state is a normalized column vector of two complex amplitudes. The squared magnitudes of the amplitudes give the probabilities for spin up and spin down along $z$.

## From the ket to a column vector

Choose the two spin states along the $z$ axis, $\ket{\uparrow}$ and $\ket{\downarrow}$, as a basis. These states are orthonormal: $\braket{\uparrow|\uparrow}=\braket{\downarrow|\downarrow}=1$ and $\braket{\uparrow|\downarrow}=0$. Each spin-½ state is a linear combination of them. The spinor

$$
\ket{\phi} = \alpha \ket{\uparrow} + \beta \ket{\downarrow}
$$

with complex numbers $\alpha$ and $\beta$ and the normalization $|\alpha|^2 + |\beta|^2 = 1$ is represented by the column vector of its two components:

$$
\phi = \begin{bmatrix} \alpha \ \beta \end{bmatrix},\qquad
\ket{\uparrow} \mapsto \begin{bmatrix} 1 \ 0 \end{bmatrix},\qquad
\ket{\downarrow} \mapsto \begin{bmatrix} 0 \ 1 \end{bmatrix}.
$$

The vector depends on the basis. The same state has other components in a basis along $x$ or $y$.

## Bra vector and normalization

The bra $\bra{\phi}$ is the conjugate transpose of the column vector, a row vector of the complex conjugates:

$$
\bra{\phi} = \begin{bmatrix} \alpha^* & \beta^* \end{bmatrix}.
$$

The inner product is a row-times-column product:

$$
\braket{\phi|\phi} = \begin{bmatrix} \alpha^* & \beta^* \end{bmatrix}\begin{bmatrix} \alpha \ \beta \end{bmatrix} = |\alpha|^2 + |\beta|^2 = 1.
$$

Thus the normalization condition says that the total probability is one. By the Born rule (see [[Stern-Gerlach-Experiment]]), a measurement along $z$ gives spin up with probability $|\braket{\uparrow|\phi}|^2=|\alpha|^2$ and spin down with probability $|\braket{\downarrow|\phi}|^2=|\beta|^2$.

## Worked example: spin up along $x$

The state with spin up along the $x$ axis is

$$
\ket{\uparrow_x} = \frac{1}{\sqrt{2}}\left(\ket{\uparrow} + \ket{\downarrow}\right) \mapsto \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \ 1 \end{bmatrix}.
$$

Here $\alpha=\beta=1/\sqrt2$. The check of normalization gives $\tfrac12+\tfrac12=1$. A measurement along $z$ gives spin up with probability $|\alpha|^2=\tfrac12$ and spin down with probability $|\beta|^2=\tfrac12$. Thus a spin that points along $x$ has no preferred direction along $z$: the result is $50\,\%$ up and $50\,\%$ down.

The state $\ket{\downarrow_x}=\tfrac{1}{\sqrt2}(\ket{\uparrow}-\ket{\downarrow})$ gives the same $z$ probabilities. The relative sign between $\alpha$ and $\beta$ is not visible in a $z$ measurement, but it is visible along $x$: $\braket{\uparrow_x|\downarrow_x}=\tfrac12(1-1)=0$.

> [!note]
> A common phase factor does not change the physical state: $\ket{\phi}$ and $e^{i\chi}\ket{\phi}$ give the same probabilities for every measurement. A relative phase between $\alpha$ and $\beta$ does change the state.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $\ket{\phi}$, $\phi$ | 1 | Spinor | The normalized spin-½ state, as a ket or as a column vector of two complex components. |
| $\alpha$ | 1 | Spin-up amplitude | The complex probability amplitude of the spin-up state along $z$. The probability is $\lvert\alpha\rvert^2$. |
| $\beta$ | 1 | Spin-down amplitude | The complex probability amplitude of the spin-down state along $z$. The probability is $\lvert\beta\rvert^2$. |

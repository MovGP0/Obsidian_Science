---
aliases:
  - Rotation Matrix
  - Rotation Matrices
title: "Rotation using matrices"
---

> [!TLDR]
> Rotation matrices are the orthogonal matrices with determinant $+1$; they form the groups $SO(2)$ and $SO(3)$. The group $SU(2)$ of complex $2\times2$ matrices covers $SO(3)$ twice: a $360°$ turn gives $U=-I$, and only a $720°$ turn gives $U=I$.

A rotation matrix can be constructed from the [[Rotation using Axis-Angle Vector]].

## Rotation matrices in $SO(2)$

In the 2d-space, the rotation matrices are given by:

$$
R_{θ} = \begin{pmatrix}
\cos{θ} & -\sin{θ} \\
\sin{θ} & \cos{θ}
\end{pmatrix}
$$

The columns of $R_θ$ are the images of the basis vectors: $\hat x$ goes to $(\cosθ,\sinθ)$ and $\hat y$ goes to $(-\sinθ,\cosθ)$. Both columns have length 1 and are perpendicular. This gives the two properties below.

The inverse of the rotation matrix is the transpose of the matrix:

$$
R^{-1} = R^T
$$

$$
R\,R^T = R^T\,R = I
$$

Also, a rotation matrix has a [[Determinant of a Matrix|determinant]] equal to 1, meaning that it does not scale the rotated objects and does not reflect them.

> [!check]
> When we take the [[Determinant of a Matrix|determinant]] of $$R^T\,R = I$$ we get
> $$\det(R^T R) = \det{I}$$
> with $\det(AB) = \det(A) \det(B)$ and $\det{I} = 1$ we get
> $$\det(R^T) \det(R) = 1$$
> because of $\det{R^T} = \det{R}$ we get
> $$\det(R) \det(R) = 1$$
> $$(\det(R))^2 = 1$$
> $$\det{R} = \pm 1$$
> Orthogonality alone thus allows $\det R=\pm1$. The rotations are the matrices with $\det R=+1$.

When a matrix has these properties, the rotation matrix in 2d-space is called a **special orthogonal 2×2 matrix** or $SO(2)$-matrix.

- **Orthogonal** means matrices that represent rotations and/or reflections ($\det{R} = \pm 1$)
- **Special** means matrices that represent rotations only (without reflections; $\det{R} = +1$)

| Group   | Name                                     | Description                                                                                              |
| ------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| $O(2)$  | Orthogonal Group of 2×2 Matrices         | - contains Rotations and Reflections in 2D space<br>- no change in the length of the rotated vectors     |
| $O(3)$  | Orthogonal Group of 3×3 Matrices         | - contains Rotations and Reflections in 3D space<br>- no change in the length of the rotated vectors     |
| $SO(2)$ | Special Orthogonal Group of 2×2 Matrices | - contains Rotations in 2D space<br>- no reflections<br>- no change in the length of the rotated vectors |
| $SO(3)$ | Special Orthogonal Group of 3×3 Matrices | - contains Rotations in 3D space<br>- no reflections<br>- no change in the length of the rotated vectors |

An **Orthogonal Group** is defined by:

$$
O(n)=\{R∈ℝ^{n×n}∣R^TR=I\},
$$

which means that the transpose of a matrix $R$ is also its inverse:

$$
R^{-1} = R^T
$$

The **Special Orthogonal Group** is further restricted by the [[Determinant of a Matrix|determinant]]:

$$
SO(n)=\{R∈O(n)∣\det R=1\}.
$$

> [!note]
> In other metrics (e.g. Lorentzian instead of Euclidean), the orthogonality condition becomes
> $$Λ^T η Λ = η$$
> for a metric tensor $η$ instead of the identity matrix.

## Scaling matrices

If the matrix is modified such that the [[Determinant of a Matrix|determinant]] is no longer equal to 1 (rotation + scaling of the vector field), it is no longer an $SO(2)$ matrix and therefore not a *rotation matrix*.

If the determinant is negative, the map includes a **reflection** of the object. In the special case of an orthogonal matrix $M$ with determinant $\det{M} = -1$, it is in the set $O(n)\setminus SO(n)$. This set is not a group, because the product of two such matrices has determinant $+1$.

> [!seealso]
> [[Scaling Matrices]]

## Skewing matrices

If the matrix skews (shears) a vector field, for example $\begin{pmatrix}1&k\\0&1\end{pmatrix}$ with a shear factor $k\ne0$, it is not an orthogonal matrix. Its determinant is 1, but it changes lengths and angles: $\hat y$ goes to $(k,1)$, which is longer than 1.

> [!seealso]
> [[Skewing Matrices]]

## Rotation matrices in $SO(3)$

An [[Rotation using Axis-Angle Vector|axis–angle vector]] $θ\,\hat e$ in 3D-space can be transformed into a rotation matrix $R$ using the [Rodrigues formula](https://en.wikipedia.org/wiki/Rodrigues%27_rotation_formula):

$$
R = I + (\sin{θ})\,K + (1-\cos{θ})\,K^2
$$

where $θ$ is the rotation angle,

$$
I=\begin{bmatrix}
1&0&0 \\
0&1&0 \\
0&0&1
\end{bmatrix}
$$

and $K$ is the cross-product matrix of the unit axis $\hat e$, so that $K\vec v=\hat e\times\vec v$:

$$
K = \begin{bmatrix}
0 & -\hat{e}_{z} & \hat{e}_{y} \\
\hat{e}_{z} & 0 & -\hat{e}_{x} \\
-\hat{e}_{y} & \hat{e}_{x} & 0
\end{bmatrix}
$$

**Example.** For $\hat e=\hat z$ and $θ=90°$, $R=I+K+K^2$ maps $\hat x$ to $\hat y$; the full calculation is in [[Rotation using Axis-Angle Vector]].

## Rotation matrices in $SU(2)$

$SU(2)$ is the complex analog of $SO(2)$, built from [[Complex Numbers]]:

|                           $SO(2)$                            |                           $SU(2)$                           |
| :----------------------------------------------------------: | :---------------------------------------------------------: |
|     $R = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$      | $U = \begin{bmatrix} α & -β^{*} \\ β & α^{*} \end{bmatrix}$ |
|                          $a,b∈ℝ$                           |                          $α,β∈ℂ$                          |
|                         $a^2+b^2=1$                          |                   $\|α\|^2 + \|β\|^2 = 1$                   |
|                    $\det{R}=1$ (Special)                     |                   $\det{U} = 1$ (Special)                   |
|                 $R^{-1} = R^T$ (Orthogonal)                  |              $U^{-1} = U^{\dagger}$ (Unitary)               |
|                    $\vec{v}' = R\vec{v}$                     |                           $s'=Us$                           |
| $\vec{v} = \begin{bmatrix}v_{1}\\v_{2}\end{bmatrix} ∈ ℝ^2$ |    $s=\begin{bmatrix}s_{1}\\s_{2}\end{bmatrix} ∈ ℂ^2$     |

The value $s$ is the [[Spinors|Spinor]].

The **magnitude** of the spinor $s$ is calculated using the [Pythagorean theorem](https://en.wikipedia.org/wiki/Pythagorean_theorem)

$$
|s|^2 = |s_{1}|^2 + |s_{2}|^2 = \mathrm{Re}(s_{1})^2 + \mathrm{Im}(s_{1})^2 + \mathrm{Re}(s_{2})^2 + \mathrm{Im}(s_{2})^2
$$

The group $SU(2)$ **double covers** the group $SO(3)$: for every possible rotation in $SO(3)$ we have *exactly two* matrices in $SU(2)$, related by a $\pm$ sign:

$$
v_i = s^{\dagger} σ_i\, s
$$

$$
R \leftrightarrow \pm U
$$

Here $σ_i$ are the Pauli matrices, and $s$ and $-s$ give the same vector $\vec{v}$.
$SO(3)$ is not a subgroup of $SU(2)$. It is the quotient $SU(2)/\{\pm I\}$ of a 2-to-1 homomorphism. Because of this homomorphism, we can use $SU(2)$ to represent rotations in $SO(3)$.

**Explicit form.** The turn by $θ$ about the unit axis $\hat e$ corresponds to

$$
U=\cos\frac{θ}{2}\,I-i\sin\frac{θ}{2}\,(\hat e_x σ_x+\hat e_y σ_y+\hat e_z σ_z),
$$

and $R$ follows from $U(\vec v\cdot\vec σ)U^\dagger=(R\vec v)\cdot\vec σ$. The half angle $θ/2$ is the origin of the double cover. At $θ=2\pi$ the rotation is $R=I$, but $U=\cos\pi\,I=-I$. Only at $θ=4\pi$ is $U=I$ again. The matrices $U$ and $-U$ give the same $R$, because the two signs cancel in $U(\cdot)U^\dagger$.

```manim
const { Axes, Line, Polygon, Dot, Text, MathTex, VGroup, ValueTracker, Create, FadeIn, linear } = manim;

async function tex(s, size, pos, color) {
  const m = new MathTex({ latex: s, fontSize: size, color: color || '#ffffff' });
  await m.waitForRender();
  m.moveTo(pos);
  return m;
}

const H = [1.0, 0.55, 0.3];
const S = 1.15;
const cB = [-3.9, -0.3, 0];
const proj = (p, c) => [c[0] + S * (p[1] - 0.6 * p[0]), c[1] + S * (p[2] - 0.45 * p[0]), 0];
const app = (A, v) => A.map((r) => r[0] * v[0] + r[1] * v[1] + r[2] * v[2]);
const nn = Math.hypot(0.5, 0.3, 1);
const n = [0.5 / nn, 0.3 / nn, 1 / nn];
const Km = [[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]];
const K2 = Km.map((r) => [0, 1, 2].map((j) => r[0] * Km[0][j] + r[1] * Km[1][j] + r[2] * Km[2][j]));
const th = new ValueTracker(0);
const Rf = () => {
  const t = th.getValue();
  return [0, 1, 2].map((i) => [0, 1, 2].map((j) => (i === j ? 1 : 0) + Math.sin(t) * Km[i][j] + (1 - Math.cos(t)) * K2[i][j]));
};

const corners = [];
for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) corners.push([sx * H[0], sy * H[1], sz * H[2]]);
const edges = [];
for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) {
  let d = 0;
  for (let k = 0; k < 3; k++) if (corners[i][k] !== corners[j][k]) d++;
  if (d === 1) edges.push([i, j]);
}
const faceX = [[H[0], -H[1], -H[2]], [H[0], H[1], -H[2]], [H[0], H[1], H[2]], [H[0], -H[1], H[2]]];
const faceZ = [[-H[0], -H[1], H[2]], [H[0], -H[1], H[2]], [H[0], H[1], H[2]], [-H[0], H[1], H[2]]];
const box = new VGroup();
const fx = () => new Polygon({ vertices: faceX.map((p) => proj(app(Rf(), p), cB)), color: '#e5534b', fillOpacity: 0.55, strokeWidth: 1 });
const fz = () => new Polygon({ vertices: faceZ.map((p) => proj(app(Rf(), p), cB)), color: '#5b8def', fillOpacity: 0.55, strokeWidth: 1 });
const px = fx();
px.addUpdater((m) => m.become(fx()));
const pz = fz();
pz.addUpdater((m) => m.become(fz()));
box.add(px, pz);
for (const [i, j] of edges) {
  const mk = () => new Line({ start: proj(app(Rf(), corners[i]), cB), end: proj(app(Rf(), corners[j]), cB), color: '#dddddd', strokeWidth: 2 });
  const l = mk();
  l.addUpdater((m) => m.become(mk()));
  box.add(l);
}
const axisLine = new Line({ start: proj(n.map((v) => -1.7 * v), cB), end: proj(n.map((v) => 1.7 * v), cB), color: '#4cc38a', strokeWidth: 3 });

const axes = new Axes({ xRange: [0, 4 * Math.PI, Math.PI], yRange: [-1.2, 1.2, 1], xLength: 6, yLength: 3.6, tips: false }).shift([2.9, -0.3, 0]);
const gR = axes.plot((x) => Math.cos(x), { color: '#5b8def', strokeWidth: 3 });
const gU = axes.plot((x) => Math.cos(x / 2), { color: '#f2c94c', strokeWidth: 3 });
const lR = await tex(String.raw`\cos\theta=\tfrac12(\operatorname{tr}R-1)`, 30, [2.9, 2.75, 0], '#5b8def');
const lU = await tex(String.raw`\cos\tfrac{\theta}{2}=\tfrac12\operatorname{tr}U`, 30, [2.9, 2.05, 0], '#f2c94c');
const t2 = await tex(String.raw`2\pi`, 28, axes.c2p(2 * Math.PI, -1.5));
const t4 = await tex(String.raw`4\pi`, 28, axes.c2p(4 * Math.PI, -1.5));
const dR = new Dot({ point: axes.c2p(0, 1), color: '#5b8def' });
const dU = new Dot({ point: axes.c2p(0, 1), color: '#f2c94c' });
dR.addUpdater((m) => m.moveTo(axes.c2p(th.getValue(), Math.cos(th.getValue()))));
dU.addUpdater((m) => m.moveTo(axes.c2p(th.getValue(), Math.cos(th.getValue() / 2))));

await scene.play(new FadeIn(box), new Create(axisLine), new Create(axes), new FadeIn(t2), new FadeIn(t4));
await scene.play(new Create(gR), new Create(gU), new FadeIn(lR), new FadeIn(lU), new FadeIn(dR), new FadeIn(dU));

await scene.play(th.animateTo(2 * Math.PI, { duration: 5, rateFunc: linear }));
const m1 = await tex(String.raw`\theta=2\pi:\ R=I,\ U=-I`, 32, [-3.9, -2.8, 0]);
await scene.play(new FadeIn(m1));
await scene.wait(1);
await scene.play(th.animateTo(4 * Math.PI, { duration: 5, rateFunc: linear }));
const m2 = await tex(String.raw`\theta=4\pi:\ R=I,\ U=I`, 32, [-3.9, -3.45, 0]);
await scene.play(new FadeIn(m2));
for (const m of [...box.submobjects, dR, dU]) m.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** A box turns about a tilted axis (green) while $θ$ increases from $0$ to $4\pi$, with $R=I+\sinθ\,K+(1-\cosθ)K^2$. The plot shows $\cosθ=(\operatorname{tr}R-1)/2$ (blue) and $\cos(θ/2)=\tfrac12\operatorname{tr}U$ (yellow). At $θ=2\pi$ the box is back in its original orientation and $R=I$, but $U=-I$. Only at $θ=4\pi$ is $U=I$ again.

> [!Note]
> $SU(2)$ is necessary where the path of rotations matters, not only the final orientation: it distinguishes a $360°$ turn ($U=-I$) from a $720°$ turn ($U=I$); refer to [[Homotopology classes in the Axis-Angle Space]].
> This applies also to physical problems, like the wave function of an electron.

> [!info]
> For computations, the [[Rotation using Quaternions|quaternion representation]] of $SU(2)$ is often preferred.
> A unit quaternion has 4 real numbers instead of the 9 entries of a $3\times3$ matrix, and products of quaternions need fewer operations than matrix products.

> [!tip]
> $SO(3)$ is typically easier to think with when handling rotations in $ℝ^3$, since it does not involve rotations on a hypersphere.

> [!warning]
> Euler-angle parametrizations of $SO(3)$ have the potential issue of [Gimbal Lock](https://en.wikipedia.org/wiki/Gimbal_lock).
> Rotation matrices and unit quaternions are both free of Gimbal Lock. Use them instead of Euler angles where Gimbal Lock might be an issue.

## Closure

When multiplying two rotation matrices in a given group, the result is part of the same group:

$$
R_1, R_2 ∈ SO(n)\ \Rightarrow\ R_1 R_2 ∈ SO(n)
$$

This follows from $(R_1R_2)^T(R_1R_2)=R_2^TR_1^TR_1R_2=I$ and $\det(R_1R_2)=\det R_1\det R_2=1$.

## Associative

Matrix multiplication, and thus the composition of rotations, is associative:

$$
(R_{1} R_{2}) R_{3} = R_{1} (R_{2} R_{3})
$$

## Not Commutative

Rotation matrices in $SO(n)$ with $n\ge3$ are not commutative in general:

$$
R_{1}R_{2} \ne R_{2}R_{1}
$$

$SO(2)$ is commutative: $R_{θ}R_{ϑ}=R_{θ+ϑ}=R_{ϑ}R_{θ}$. For an example in 3D, refer to [[Rotation using Axis-Angle Vector#Axis–angle vectors do not add]].

## Length Preservation

Rotation matrices do not change the length of a vector:

$$
x∈ℝ^n,\ R∈SO(n):\quad \Vert Rx \Vert = \Vert x \Vert
$$

This follows from $\Vert Rx\Vert^2=x^TR^TRx=x^Tx=\Vert x\Vert^2$.

## Usages

Rotation matrices can be used to
- represent an orientation in a given [[Reference Frame]]
- change between Reference Frames
- rotate a vector field or frame

## Product rule

Given a rotation matrix $R_{AB}$ that transforms a vector from reference frame A to reference frame B, and another rotation matrix $R_{BC}$ that transforms a vector from reference frame B to C, then the product of those rotations is the rotation that transforms a vector from reference frame A to C:

$$
R_{BC} \cdot R_{AB} = R_{AC}
$$

The matrix that acts first stands on the right. Note that inverting matrices of the orthogonal group $O(n)$ swaps the order of the indices:

$$
R_{AB}^{-1} = R_{AB}^T= R_{BA}
$$

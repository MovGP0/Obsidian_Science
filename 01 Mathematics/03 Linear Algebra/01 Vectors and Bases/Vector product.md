---
title: "Geometric product ab"
aliases:
  - Geometric product
---

> [!TLDR]
> The geometric product $ab=a\cdot b+a\wedge b$ of two vectors adds a scalar (the dot product) and a bivector (the wedge product). In 2D the result acts like a complex number, and in 3D it acts like a quaternion.

> [!note]
> This note is about the **geometric product** $ab$ of geometric (Clifford) algebra. In standard vector algebra, "vector product" means the [[Cross product]] $a\times b$. For both products, refer to [[Vector calculations and geometric products]].

The ordinary vector algebra has two separate products: the dot product gives a scalar, and the cross product gives a vector. Geometric algebra combines both into one product, the geometric product:

$$ab = a\cdot b + a\wedge b$$

- The **scalar part** $a\cdot b$ is the dot product. It measures how parallel $a$ and $b$ are.
- The **bivector part** $a\wedge b$ is the wedge product. It is an oriented plane area: its size is the area of the parallelogram with the sides $a$ and $b$, and its orientation is the turning direction from $a$ to $b$.

The product needs only one rule: a vector times itself gives its squared length, $aa=|a|^2$. For an orthonormal basis this gives

$$e_xe_x = e_ye_y = e_ze_z = 1, \qquad e_xe_y = -e_ye_x \quad\text{(distinct basis vectors anticommute)}.$$

Assuming the basis vectors have a length of 1 and are orthogonal to each other, then
- 1D vector multiplication returns a scalar
- 2D vector multiplication returns a complex number
- 3D vector multiplication returns a quaternion

## Example in three dimensions

$$(a_x e_x + a_y e_y + a_z e_z) (b_x e_x + b_y e_y + b_z e_z) = \\
a_x b_x e_x e_x + a_x b_y e_x e_y + a_x b_z e_x e_z + \\
a_y b_x e_y e_x + a_y b_y e_y e_y + a_y b_z e_y e_z + \\
a_z b_x e_z e_x + a_z b_y e_z e_y + a_z b_z e_z e_z $$

with $e_xe_y = -e_ye_x$ (distinct basis vectors) and $e_xe_x = 1$ follows:

$$\overbrace{
    a_xb_x + a_yb_y + a_zb_z
}^{\text{dot product}} +
\overbrace{
    e_ye_z (a_y b_z - a_z b_y) +
    e_ze_x (a_z b_x - a_x b_z) +
    e_xe_y (a_x b_y - a_y b_x)
}^{\text{wedge product } a\wedge b}$$

The three bivector coefficients are the components of the cross product $a\times b$. The wedge product is the Hodge dual of the cross product: $a\wedge b = I\,(a\times b)$ with $I = e_xe_ye_z$.

using the following bivector basis

$$e_x e_y = -(e_y e_x) = i$$
$$e_z e_x = -e_x e_z = j$$
$$e_y e_z = -e_z e_y = k$$

we get a quaternion:

$$(a_xb_x + a_yb_y + a_zb_z) +\\
(a_x b_y - a_y b_x)i +\\
(a_z b_x - a_x b_z)j +\\
(a_y b_z - a_z b_y)k$$

These bivectors obey the quaternion rules. For example, $i^2 = e_xe_ye_xe_y = -e_xe_xe_ye_y = -1$, and $ij = e_xe_ye_ze_x = e_ye_z = k$.

## Why the 2D product is a complex number

In 2D, the product of $a=a_xe_x+a_ye_y$ and $b=b_xe_x+b_ye_y$ has only one bivector term:

$$ab = (a_xb_x + a_yb_y) + (a_xb_y - a_yb_x)\,e_xe_y .$$

The bivector $e_xe_y$ squares to $-1$:

$$(e_xe_y)^2 = e_xe_ye_xe_y = -e_xe_xe_ye_y = -1 .$$

Thus $e_xe_y$ behaves exactly like the imaginary unit $i$, and $ab$ has the form of a complex number. For two unit vectors with the angle $\theta$ from $a$ to $b$, the product is $ab=\cos\theta+\sin\theta\,e_xe_y$, the analog of $e^{i\theta}$.

This object is a **rotor**. Multiply a vector $v=xe_x+ye_y$ from the right:

$$v\,(\cos\theta + \sin\theta\,e_xe_y) = (x\cos\theta - y\sin\theta)\,e_x + (x\sin\theta + y\cos\theta)\,e_y .$$

The result is $v$ rotated counterclockwise by $\theta$, the same as the complex product $(x+iy)(\cos\theta+i\sin\theta)$. For $\theta=90^\circ$ the rotor is $e_xe_y$ itself: $e_x(e_xe_y)=e_y$ and $e_y(e_xe_y)=-e_x$. Two such quarter turns give $v(e_xe_y)^2=-v$. Figure 1 shows this rotation.

```manim
const { Axes, Arrow, Arc, MathTex, FadeIn, GrowArrow, Create, Write, Rotate, ValueTracker, linear } = manim;

const axes = new Axes({
  xRange: [-3, 3, 1],
  yRange: [-3, 3, 1],
  xLength: 6,
  yLength: 6,
  tips: false,
}).shift([-3.2, 0, 0]);

const vx = 2, vy = 1;
const phi0 = Math.atan2(vy, vx);
const O = axes.c2p(0, 0);

const v = new Arrow({ start: O, end: axes.c2p(vx, vy), color: '#5b8def' });
const vLabel = new MathTex({ latex: String.raw`v`, color: '#5b8def', fontSize: 40 });
await vLabel.waitForRender();
vLabel.moveTo(axes.c2p(2.35, 1.25));

await scene.play(new Create(axes));
await scene.play(new GrowArrow(v), new FadeIn(vLabel));

const formula = new MathTex({ latex: String.raw`v' = v\,(\cos\theta + \sin\theta\,e_xe_y)`, fontSize: 40 });
await formula.waitForRender();
formula.moveTo([3.4, 2.2, 0]);
await scene.play(new Write(formula));

const theta = new ValueTracker(0.001);
const w = new Arrow({ start: O, end: axes.c2p(vx, vy), color: '#f2c94c' });
const arc = new Arc({ radius: 0.7, startAngle: phi0, angle: 0.001, color: '#f2c94c' }).shift(O);
arc.addUpdater((m) => {
  m.become(new Arc({ radius: 0.7, startAngle: phi0, angle: theta.getValue(), color: '#f2c94c' }).shift(O));
});
scene.add(arc, w);

await scene.play(
  theta.animateTo(Math.PI / 2, { duration: 3, rateFunc: linear }),
  new Rotate(w, { angle: Math.PI / 2, aboutPoint: O, duration: 3, rateFunc: linear })
);
const quarter = new MathTex({ latex: String.raw`\theta = 90^\circ:\ v' = v\,e_xe_y`, fontSize: 36, color: '#f2c94c' });
await quarter.waitForRender();
quarter.moveTo([3.4, 0.9, 0]);
await scene.play(new FadeIn(quarter));
await scene.wait(1);

await scene.play(
  theta.animateTo(Math.PI, { duration: 3, rateFunc: linear }),
  new Rotate(w, { angle: Math.PI / 2, aboutPoint: O, duration: 3, rateFunc: linear })
);
const half = new MathTex({ latex: String.raw`\theta = 180^\circ:\ v' = v\,(e_xe_y)^2 = -v`, fontSize: 36, color: '#f2c94c' });
await half.waitForRender();
half.moveTo([3.4, -0.4, 0]);
await scene.play(new FadeIn(half));
arc.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** Right multiplication by the rotor $\cos\theta+\sin\theta\,e_xe_y$ rotates the vector $v=(2,1)$ counterclockwise. At $\theta=90^\circ$ the rotor is the bivector $e_xe_y$. Two quarter turns reverse the vector, because $(e_xe_y)^2=-1$, as for the imaginary unit $i$.

## Multivector components

VGA (vanilla geometric algebra) is the geometric algebra of ordinary Euclidean space. A general element, the **multivector**, is a sum of parts of different grade.

### 2D VGA Multivector
$$(1, x, y, xy)$$

Mapping:
- 2D Vector (x,y) $\Leftrightarrow$ (x,y) 2D Vector
- Pseudoscalar (1) $\Leftrightarrow$ (xy) 2D Bivector
- Complex Number (1,i) $\Leftrightarrow$ (1,xy) 2D Rotor

### 3D VGA Multivector
$$(\underbrace{1}_\text{scalar}, \underbrace{x, y, z}_\text{vector}, \underbrace{yz, zx, xy}_\text{bivector}, \underbrace{xyz}_\text{trivector})$$

Mapping:
- 3D Vector (x, y, z) $\Leftrightarrow$ (x, y, z) 3D Vector
- Pseudovector (x, y, z) $\Leftrightarrow$ (yz, zx, xy) 3D Bivector
- Quaternion (1, i, j, k) $\Leftrightarrow$ (1, xy, zx, yz) 3D Rotor
- Pseudoscalar (1) $\Leftrightarrow$ (xyz) 3D Trivector

## Sources

- [Freya Holmér, Why can't you multiply vectors?](https://www.youtube.com/watch?v=htYh-Tq7ZBI)

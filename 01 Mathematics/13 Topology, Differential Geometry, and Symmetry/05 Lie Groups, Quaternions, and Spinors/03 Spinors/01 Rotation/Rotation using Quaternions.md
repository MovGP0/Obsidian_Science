---
title: "Rotation using quaternions"
---

> [!TLDR]
> A unit quaternion $q=\cos(θ/2)+\sin(θ/2)(n_xi+n_yj+n_zk)$ rotates a vector by $θ$ about the axis $\hat n$ through $v'=q\,v\,q^{*}$. Unit quaternions are the same group as $SU(2)$, and $q$ and $-q$ give the same rotation.

## Rotation in $SU(2)$

A matrix $U \in SU(2)$ can be represented as a [[Quaternions|quaternion]]:

$$
q = a + bi + cj + dk,\qquad a^2 + b^2 + c^2 + d^2 = 1,
$$

$$
U = aI-i\,(bσ_x+cσ_y+dσ_z)=\begin{bmatrix}
a - di & -c-bi \\
c-bi & a+di
\end{bmatrix}.
$$

The condition $a^2+b^2+c^2+d^2=1$ describes the unit hypersphere $S^3\subset ℝ^4$. It is the same condition as $\det U=1$.

The map $q\mapsto U$ is a **group isomorphism** from the unit quaternions to $SU(2)$: it is one-to-one and onto, and the product of quaternions becomes the product of matrices. You can check this on the units: $i\mapsto -iσ_x$, $j\mapsto -iσ_y$, $k\mapsto -iσ_z$, and these matrices satisfy the same rules $i^2=j^2=k^2=ijk=-1$. In the form $U=\begin{bmatrix}α&-β^*\\β&α^*\end{bmatrix}$ of [[Rotation using Matrices]], $α=a-di$ and $β=c-bi$.

> [!Note]
> Rotations are represented as quaternions where computational performance is an issue.

## Rotating a vector

Write the vector $\vec v=(v_x,v_y,v_z)$ as the pure quaternion $v=v_xi+v_yj+v_zk$. The rotation by the angle $θ$ about the unit axis $\hat n$ uses the unit quaternion

$$
q=\cos\frac{θ}{2}+\sin\frac{θ}{2}\,(n_xi+n_yj+n_zk),
$$

and the rotated vector is

$$
v'=q\,v\,q^{*},
$$

where $q^{*}=\cos\frac{θ}{2}-\sin\frac{θ}{2}\,(n_xi+n_yj+n_zk)$ is the conjugate. For a unit quaternion, $q^{*}=q^{-1}$.

**Why the half angle.** The vector is multiplied by $q$ on the left and by $q^{*}$ on the right. Each factor turns the part of $v$ perpendicular to $\hat n$ by $θ/2$, so together they turn it by $θ$. The part of $v$ along $\hat n$ commutes with $q$ and does not change.

### Example: 90° about $z$

Take $θ=90°$ and $\hat n=\hat z$. With $c=\cos45°=\sin45°=1/\sqrt2$, $q=c\,(1+k)$ and $q^{*}=c\,(1-k)$. Rotate $v=i$:

$$
\begin{aligned}
q\,i\,q^{*}&=c^2\,(1+k)\,i\,(1-k)=c^2\,(i+ki)(1-k)\\
&=c^2\,(i+j)(1-k)=c^2\,(i-ik+j-jk)\\
&=c^2\,(i+j+j-i)=2c^2\,j=j.
\end{aligned}
$$

Here $ki=j$, $ik=-j$, and $jk=i$. Thus the rotation maps $\hat x$ to $\hat y$, the same result as the rotation matrix in [[Rotation using Axis-Angle Vector]].

### Double cover

Replace $q$ by $-q$. The two minus signs in $(-q)\,v\,(-q)^{*}=q\,v\,q^{*}$ cancel, so $q$ and $-q$ give the same rotation. Each rotation thus has exactly two unit quaternions. Follow a full turn about a fixed axis:

- at $θ=2\pi$, $q=\cos\pi=-1$: the object is back in its original orientation, but $q$ is not;
- at $θ=4\pi$, $q=\cos2\pi=+1$: both are back.

This is the same double cover as $SU(2)\to SO(3)$; refer to [[Rotation using Matrices]] and [[Homotopology classes in the Axis-Angle Space]].

```manim
const { Circle, Line, Arrow, Dot, Text, MathTex, ValueTracker, Create, FadeIn, linear } = manim;

async function tex(s, size, pos) {
  const m = new MathTex({ latex: s, fontSize: size });
  await m.waitForRender();
  m.moveTo(pos);
  return m;
}

const th = new ValueTracker(0);
const cO = [-3.5, -0.3, 0];
const cQ = [3.5, -0.3, 0];
const L = 2.0;
const R = 2.0;

const ring = new Circle({ radius: L, color: '#555555' }).moveTo(cO);
const objArrow = () => {
  const t = th.getValue();
  return new Arrow({ start: cO, end: [cO[0] + L * Math.cos(t), cO[1] + L * Math.sin(t), 0], color: '#5b8def', strokeWidth: 5 });
};
const obj = objArrow();
obj.addUpdater((m) => m.become(objArrow()));
const zDot = new Dot({ point: cO, color: '#4cc38a' });
const tO = new Text({ text: 'object: turn by θ about z', fontSize: 22 }).moveTo([-3.5, 3.3, 0]);

const circ = new Circle({ radius: R, color: '#f2c94c' }).moveTo(cQ);
const ax1 = new Line({ start: [cQ[0] - 2.5, cQ[1], 0], end: [cQ[0] + 2.5, cQ[1], 0], color: '#777777', strokeWidth: 1.5 });
const axk = new Line({ start: [cQ[0], cQ[1] - 2.5, 0], end: [cQ[0], cQ[1] + 2.5, 0], color: '#777777', strokeWidth: 1.5 });
const l1 = await tex('1', 30, [cQ[0] + 2.8, cQ[1], 0]);
const lm1 = await tex('-1', 30, [cQ[0] - 2.85, cQ[1], 0]);
const lk = await tex('k', 30, [cQ[0], cQ[1] + 2.8, 0]);
const tQ = await tex(String.raw`q=\cos\tfrac{\theta}{2}+\sin\tfrac{\theta}{2}\,k`, 32, [3.5, 3.3, 0]);
const qDot = new Dot({ point: [cQ[0] + R, cQ[1], 0], color: '#f2c94c', radius: 0.12 });
qDot.addUpdater((m) => {
  const h = th.getValue() / 2;
  m.moveTo([cQ[0] + R * Math.cos(h), cQ[1] + R * Math.sin(h), 0]);
});
const qLine = new Line({ start: cQ, end: [cQ[0] + R, cQ[1], 0], color: '#f2c94c', strokeWidth: 3 });
qLine.addUpdater((m) => {
  const h = th.getValue() / 2;
  m.become(new Line({ start: cQ, end: [cQ[0] + R * Math.cos(h), cQ[1] + R * Math.sin(h), 0], color: '#f2c94c', strokeWidth: 3 }));
});

await scene.play(new Create(ring), new FadeIn(zDot), new FadeIn(tO), new Create(ax1), new Create(axk), new Create(circ), new FadeIn(l1), new FadeIn(lm1), new FadeIn(lk), new FadeIn(tQ));
scene.add(qLine);
await scene.play(new FadeIn(obj), new FadeIn(qDot));

await scene.play(th.animateTo(2 * Math.PI, { duration: 5, rateFunc: linear }));
const m1 = await tex(String.raw`\theta=2\pi:\ \text{object back},\ q=-1`, 32, [0, -3.0, 0]);
await scene.play(new FadeIn(m1));
await scene.wait(1);
await scene.play(th.animateTo(4 * Math.PI, { duration: 5, rateFunc: linear }));
const m2 = await tex(String.raw`\theta=4\pi:\ \text{object back},\ q=+1`, 32, [0, -3.6, 0]);
await scene.play(new FadeIn(m2));
obj.clearUpdaters();
qDot.clearUpdaters();
qLine.clearUpdaters();
await scene.wait(2);
```

**Fig. 1** Left: an object (blue arrow) seen from the $+z$ direction turns by $θ$ about the $z$ axis. Right: the corresponding unit quaternion $q=\cos(θ/2)+\sin(θ/2)\,k$ moves on a great circle of $S^3$, drawn in the plane spanned by $1$ and $k$. It turns at half the speed: after $θ=2\pi$ the object is back, but $q=-1$; only after $θ=4\pi$ is $q=+1$ again.

## References

- [Quaternions and 3d rotation, explained interactively](https://youtu.be/zjMuIxRvygQ?si=dbsYMgzKPiKI1zeU)
- [Visualizing quaternions (4d numbers) with stereographic projection](https://youtu.be/d4EgbgTm0Bg?si=0VVeyhoIGGvSZMTa)

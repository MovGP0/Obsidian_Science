---
title: "Degrees of Freedom (DoF)"
aliases:
  - DoF
---

> [!TLDR]
> The degrees of freedom (DoF) of a mechanism are the minimum count of numbers that specify its configuration. Grübler's formula counts them from the bodies and joints, but it gives only a lower bound when constraints are dependent.

The DoF answer one question: how many numbers must you know to draw every part of the mechanism? A door has 1 DoF (its hinge angle). A coin that slides on a table has 3 DoF ($x$, $y$, and its rotation angle). The DoF are also the dimension of the [[Configuration Space]].

- Describes the count of numbers (i.e. angles, lengths) that is necessary to specify the configuration of a system (velocities are not included).
- Easier to calculate in rigid bodies, since rigid bodies are assumed to not change their configuration (i.e. bending or squishing).

## Joint types

![[Pasted image 20251207110304.png|**Fig. 1** The six common joint types: revolute, prismatic, helical, cylindrical, universal, and spherical]]

A joint removes freedom between the two bodies that it connects. A revolute joint between two planar bodies leaves 1 of 3 freedoms, so it adds $c = 3 - 1 = 2$ constraints. Between two spatial bodies it leaves 1 of 6 freedoms, so $c = 6 - 1 = 5$.

|   Joint type    | DoF | Constraints *c* between<br>two planar rigid bodies | Constraints *c* between<br>two spatial rigid bodies |
| :-------------: | :-: | :------------------------------------------------: | :-------------------------------------------------: |
|  Revolute (R)   |  1  |                         2                          |                          5                          |
|  Prismatic (P)  |  1  |                         2                          |                          5                          |
|   Helical (H)   |  1  |                        N/A                         |                          5                          |
| Cylindrical (C) |  2  |                        N/A                         |                          4                          |
|  Universal (U)  |  2  |                        N/A                         |                          4                          |
|  Spherical (S)  |  3  |                        N/A                         |                          3                          |

## Grübler’s formula

Grübler's formula counts freedoms and then subtracts constraints:

1. Without joints, each of the $N - 1$ moving bodies has $m$ freedoms. The ground has none.
2. Each joint $i$ removes $m - f_i$ freedoms.

So $\text{DoF} = m\,(N-1) - \sum_{i=1}^{J} (m - f_i)$, which is the same as the formula below.

For *independent constraints*, we can use the following formula:
$$
\text{DoF} = m\,(N - 1 - J) + \sum_{i=1}^{J} f_i
$$

| Variable | Meaning                                                         | Typical Values          |
| -------- | --------------------------------------------------------------- | ----------------------- |
| DoF      | Total degrees of freedom (mobility) of the mechanism            | ≥ 0                     |
| m        | Degrees of freedom of a single free rigid body                  | 3 (planar), 6 (spatial) |
| N        | Total number of rigid bodies including the ground (fixed frame) | ≥ 1                     |
| J        | Total number of joints (kinematic pairs)                        | ≥ 0                     |
| fᵢ       | Degrees of freedom of the *i*-th joint                          | 1–3 typically           |
| Σ        | Summation over all joints                                       |                         |
| i        | Joint index in the summation                                    | 1 … J                   |
- The formula **assumes all constraints are independent**.
  If geometric or kinematic dependencies exist (parallel constraints), Grübler counts the dependent constraints as independent and subtracts too many. The result then **underestimates mobility** and is only a lower bound: actual DoF $\ge$ Grübler’s result.
- For **planar mechanisms**, use:
    - `m = 3` (x, y, rotation)
- For **spatial mechanisms**, use:
    - `m = 6` (x, y, z, roll, pitch, yaw)
- Each joint contributes its own **local mobility `fᵢ`**

### Examples

- The **four-bar chain mechanism** has $N = 4$ bodies (including the ground) and $J = 4$ revolute joints. Grübler gives $3\,(4 - 1 - 4) + 4 = 1$ DoF, which agrees with the actual mobility (all constraints are independent):

![[Pasted image 20251207114915.png|**Fig. 2** Four-bar chain: ground, two cranks, and a coupler connected by four revolute joints]]

- This mechanism is an example of **dependent constraints**. It has $N = 5$ bodies (ground, 3 parallel links, coupler) and $J = 6$ revolute joints. Grübler gives $3\,(5 - 1 - 6) + 6 = 0$ DoF, but the mechanism moves with 1 DoF, because the third parallel link adds a redundant constraint:

![[Pasted image 20251207115034.png|**Fig. 3** Parallelogram linkage with three parallel links of equal length between the ground and the coupler]]

  Why is the third link redundant? The two outer links already make a parallelogram, so the coupler only translates on a circular path and does not rotate. Every point of the coupler then moves on a circle with the link length as radius. The middle link forces its upper pivot to stay on such a circle, and this pivot already moves on that circle. The middle link adds one body (3 freedoms) and two revolute joints (4 constraints), so the count drops by 1. But the middle link removes no motion. Fig. 4 shows this: the Grübler count changes from 0 to 1 when the middle link is removed, but the motion stays the same.

```manim
const { Line, Dot, Text, ValueTracker, Create, FadeIn, FadeOut, Transform, smooth } = manim;

const L = 2.4, y0 = -2.2, xs = [-3.2, 0, 3.2];
const th = new ValueTracker(Math.PI / 2);
const top = (x) => [x + L * Math.cos(th.getValue()), y0 + L * Math.sin(th.getValue()), 0];

const ground = new Line({ start: [-4.6, y0, 0], end: [4.6, y0, 0], color: '#9aa0a6', strokeWidth: 6 });
const links = xs.map((x) => {
  const l = new Line({ start: [x, y0, 0], end: top(x), color: '#5b8def', strokeWidth: 6 });
  l.addUpdater((m) => m.become(new Line({ start: [x, y0, 0], end: top(x), color: '#5b8def', strokeWidth: 6 })));
  return l;
});
const coupler = new Line({ start: top(xs[0]), end: top(xs[2]), color: '#f2994a', strokeWidth: 8 });
coupler.addUpdater((m) => m.become(new Line({ start: top(xs[0]), end: top(xs[2]), color: '#f2994a', strokeWidth: 8 })));
const baseDots = xs.map((x) => new Dot({ point: [x, y0, 0], color: '#ffffff' }));
const topDots = xs.map((x) => {
  const d = new Dot({ point: top(x), color: '#ffffff' });
  d.addUpdater((m) => m.moveTo(top(x)));
  return d;
});

const g1 = new Text({ text: 'Grübler: 3(5 − 1 − 6) + 6 = 0', fontSize: 30, color: '#f2c94c' }).moveTo([0, 3.1, 0]);
const obs = new Text({ text: 'Observed motion: 1 DoF', fontSize: 30, color: '#ffffff' }).moveTo([0, 2.4, 0]);

await scene.play(new Create(ground));
scene.add(...links, coupler, ...baseDots, ...topDots);
await scene.play(new FadeIn(g1));
await scene.play(th.animateTo(Math.PI * 0.3, { duration: 1.6, rateFunc: smooth }));
await scene.play(th.animateTo(Math.PI * 0.7, { duration: 2.2, rateFunc: smooth }));
await scene.play(new FadeIn(obs));
await scene.play(th.animateTo(Math.PI / 2, { duration: 1.2, rateFunc: smooth }));

links[1].clearUpdaters();
topDots[1].clearUpdaters();
const note = new Text({ text: 'Middle link removed', fontSize: 26, color: '#eb5757' }).moveTo([0, -3.0, 0]);
await scene.play(new FadeOut(links[1]), new FadeOut(topDots[1]), new FadeOut(baseDots[1]), new FadeIn(note));
const g2 = new Text({ text: 'Grübler: 3(4 − 1 − 4) + 4 = 1', fontSize: 30, color: '#f2c94c' }).moveTo([0, 3.1, 0]);
await scene.play(new Transform(g1, g2));
await scene.play(th.animateTo(Math.PI * 0.3, { duration: 1.6, rateFunc: smooth }));
await scene.play(th.animateTo(Math.PI * 0.62, { duration: 2.0, rateFunc: smooth }));
await scene.wait(1);
```

**Fig. 4** Parallelogram linkage. With three parallel links, Grübler's formula predicts 0 DoF, but the linkage moves with 1 DoF. After the redundant middle link is removed, the formula gives 1 DoF and the motion is the same.

- A [Stewart platform](https://en.wikipedia.org/wiki/Stewart_platform) has $N = 14$ bodies (ground, platform, 6 legs with 2 bodies each) and $J = 18$ joints (6 universal, 6 prismatic, 6 spherical). Grübler gives $6\,(14 - 1 - 18) + (6 \cdot 2 + 6 \cdot 1 + 6 \cdot 3) = 6$ DoF:

![[Hexapod_general_Anim.gif|**Fig. 5** Stewart platform with six legs between the ground and the moving platform]]

## See also

- [Wikipedia: Degrees of Freedom (Mechanics)](https://en.wikipedia.org/wiki/Degrees_of_freedom_(mechanics))

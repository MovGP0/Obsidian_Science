---
title: "Category"
---

> [!TLDR]
> A category consists of objects, morphisms (arrows) between them, an associative composition of morphisms, and an identity morphism for each object.

A **category** $C$ is a structure that consists of:
- Objects
- Morphisms
- Compositions
- Identities

The composition must be associative, and the identities must be neutral for composition (see [[#Rules]]). A first example: in $\mathbf{Set}$, the objects are sets, the morphisms are functions, the composition is the usual composition of functions, and the identity of a set $A$ is the function $x\mapsto x$.

## Objects

Objects are abstract. They do not have to be sets, and they do not have to contain elements. The collection of all objects does not have to be a set (for example, all sets in $\mathbf{Set}$ do not form a set).

Examples:
- $\mathbf{Set}$: the objects are sets, and the morphisms are functions.
- $\mathbf{Grp}$: the objects are groups, and the morphisms are group homomorphisms.
- $\mathbf{Vect}$: the objects are vector spaces, and the morphisms are linear maps.
- A partially ordered set $(P, \le)$: the objects are the elements of $P$, and there is exactly one morphism $a \rightarrow b$ when $a \le b$.

## Morphisms

A morphism $f : A \rightarrow B$ is an arrow from an object $A$ (its *domain*) to an object $B$ (its *codomain*). A morphism does not have to be a function between sets.
A morphism has a direction. A morphism $A\rightarrow B$ does not mean that there is a morphism $B\rightarrow A$. For example, in a partially ordered set with $a<b$ there is a morphism $a\rightarrow b$ but no morphism $b\rightarrow a$.

Morphisms can be visualized using a **commutative diagram**. Objects are points, and morphisms are arrows. The diagram *commutes* when all paths of arrows with the same start and end give the same composite morphism. Fig. 1 shows the simplest case.

```graph
bounds: [-0.5, 2.0, 4.5, -0.6]
height: 260
width: 500
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: line, def: [[0.2, 0.16], [1.8, 1.44]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[2.2, 1.44], [3.8, 0.16]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[0.3, 0], [3.7, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#d1495b', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [0, 0, 'A'], att: {fixed: true, fontSize: 22, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [2, 1.6, 'B'], att: {fixed: true, fontSize: 22, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4, 0, 'C'], att: {fixed: true, fontSize: 22, anchorX: 'middle', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.84, 1.0, 'f'], att: {fixed: true, fontSize: 19, anchorX: 'middle', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [3.16, 1.0, 'g'], att: {fixed: true, fontSize: 19, anchorX: 'middle', anchorY: 'middle', useMathJax: false, strokeColor: '#2455e6'}},
  {type: text, def: [2, -0.3, 'g ∘ f'], att: {fixed: true, fontSize: 19, anchorX: 'middle', anchorY: 'middle', useMathJax: false, strokeColor: '#d1495b'}}
]
```

**Fig. 1** Commutative triangle. The path $A\xrightarrow{f}B\xrightarrow{g}C$ along the two blue arrows gives the same morphism as the direct red arrow $g\circ f: A\rightarrow C$.

More about commutative diagrams:
- [Wolfram MathWorld: Commutative Diagram](https://mathworld.wolfram.com/CommutativeDiagram.html)
- [Wikipedia: Commutative Diagram](https://en.wikipedia.org/wiki/Commutative_diagram)
- [Math3ma: Commutative Diagrams Explained](https://www.math3ma.com/blog/commutative-diagrams-explained)

## Compositions

Morphisms can be combined when the codomain of the first morphism is the domain of the second.

If there is a morphism $f : A \rightarrow B$ and a morphism $g : B \rightarrow C$, then the category must contain a composite morphism
$$
h = g ∘ f,\qquad h : A \rightarrow C.
$$
Read $g∘f$ as "first $f$, then $g$". If the codomain of $f$ is not the domain of $g$, then $g∘f$ is not defined.

In a partially ordered set, composition is transitivity: from $a\le b$ and $b\le c$ follows $a\le c$.

## Identities

Each object $A$ has an identity morphism $\mathrm{id}_A : A \rightarrow A$ from the object to itself.
The identity morphism is required. In $\mathbf{Set}$ it is the identity function; in a partially ordered set it is the morphism that comes from $a\le a$ (reflexivity).

## Rules

Identity morphisms must follow the **identity law**. Composing a morphism $f : A \rightarrow B$ with an identity morphism on either side returns the same morphism:

$$
f ∘ \mathrm{id}_A = f = \mathrm{id}_B ∘ f
$$

Composition must follow the **associativity law** for all composable $f : A \rightarrow B$, $g : B \rightarrow C$, and $h : C \rightarrow D$:

$$
(h∘g)∘f = h∘(g∘f) = h∘g∘f
$$

Because of associativity, the parentheses can be left out. If the identity law or the associativity law is not met, then the structure is not a category.

Maps between categories are called [[Functor|functors]]. An overview of the subject is in [[Category Theory]].

---
title: "Equivalence of categories"
---

> [!TLDR]
> Two categories are equivalent when functors in both directions compose to functors that are naturally isomorphic to the identities. Equivalent categories have the same structure up to isomorphic copies of objects.

## Why isomorphism of categories is too strict

An isomorphism of categories needs functors $F$ and $G$ with $G∘F = 1_C$ and $F∘G = 1_D$ exactly. This condition is rarely true in practice. A category often contains many objects that are isomorphic but not equal, for example all two-dimensional real vector spaces. An equivalence ignores these duplicate copies: it requires only that $G∘F$ and $F∘G$ are *naturally isomorphic* to the identities.

## Definition

Two categories $C$ and $D$ are equivalent ($C \simeq D$) when there are [[Functor|functors]] $F : C \rightarrow D$ and $G : D \rightarrow C$ such that the compositions of the functors are *naturally isomorphic* to the identity functors:

$$
G∘F \cong 1_C
$$
$$
F∘G \cong 1_D
$$

Thus each object $X$ of $C$ is not necessarily equal to $G(F(X))$, but it is [[Isomorphism|isomorphic]] to it, and these isomorphisms are compatible with all morphisms.

## Natural transformations

A natural transformation $\nu : F \Rightarrow G$ between two functors $F, G : C \rightarrow D$ is a family of morphisms $\nu_X : F(X) \rightarrow G(X)$, one for each object $X$ of $C$, such that for every morphism $f : X \rightarrow Y$:

$$
G(f) ∘ \nu_X = \nu_Y ∘ F(f)
$$

Both sides are morphisms $F(X)\rightarrow G(Y)$. The condition says that it does not matter whether we first apply $\nu$ and then $G(f)$, or first $F(f)$ and then $\nu$. In other words, the square of these four morphisms commutes.

A natural transformation is a natural isomorphism when every $\nu_X$ is invertible. Then the inverse is also a natural transformation:

$$
\nu^{-1} : G \Rightarrow F
$$

## A useful test

A functor $F : C \rightarrow D$ is part of an equivalence if and only if it has these two properties (with the axiom of choice to select the inverse functor):

- **Fully faithful**: for all objects $X, Y$ of $C$, $F$ gives a bijection between the morphisms $X\rightarrow Y$ and the morphisms $F(X)\rightarrow F(Y)$.
- **Essentially surjective**: every object of $D$ is isomorphic to $F(X)$ for some object $X$ of $C$.

## Example: vector spaces and matrices

Let $\mathbf{FinVect}_{\mathbb R}$ be the category of finite-dimensional real vector spaces and linear maps. Let $\mathbf{Mat}_{\mathbb R}$ be the category with:

- objects: the natural numbers $n\in\mathbb N$;
- morphisms $n\rightarrow m$: real $m\times n$ matrices;
- composition: matrix multiplication, $B∘A = BA$;
- identity of $n$: the $n\times n$ unit matrix.

The functor $F:\mathbf{Mat}_{\mathbb R}\rightarrow\mathbf{FinVect}_{\mathbb R}$ sends $n$ to $\mathbb R^n$ and a matrix $A$ to the linear map $x\mapsto Ax$.

- $F$ is fully faithful, because each linear map $\mathbb R^n\rightarrow\mathbb R^m$ is multiplication by exactly one $m\times n$ matrix.
- $F$ is essentially surjective, because a choice of basis gives an isomorphism $V\cong\mathbb R^{\dim V}$ for each finite-dimensional space $V$.

Thus $\mathbf{FinVect}_{\mathbb R}\simeq\mathbf{Mat}_{\mathbb R}$. The inverse functor $G$ chooses a basis in each space and sends a linear map to its matrix in these bases. This is the precise form of the statement "linear algebra in finite dimensions is matrix algebra".

The two categories are **not isomorphic**. In $\mathbf{Mat}_{\mathbb R}$, two isomorphic objects are equal, because an invertible $m\times n$ matrix needs $m=n$. In $\mathbf{FinVect}_{\mathbb R}$, the spaces $\mathbb R^2$ and the polynomials of degree at most one are isomorphic but different objects. An isomorphism of categories would keep the property "isomorphic objects are equal", so it cannot exist.

## See also

* [[Category Theory]]
* [[Functor]]
* [[Isomorphism]]

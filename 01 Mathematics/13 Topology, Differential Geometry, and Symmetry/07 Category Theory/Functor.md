---
title: "Functor"
---

> [!TLDR]
> A functor maps the objects and morphisms of one category to those of another category. It keeps identities and composition, so commutative diagrams stay commutative.

## Definition

A functor $F : C \rightarrow D$ between two [[Category|categories]] $C$ and $D$ consists of:
- A function on objects: each object $X$ of $C$ goes to an object $F(X)$ of $D$.
- A function on morphisms: each morphism $f : X \rightarrow Y$ of $C$ goes to a morphism $F(f) : F(X) \rightarrow F(Y)$ of $D$. Thus $F$ keeps the start and end of each arrow.

These two functions must obey two rules:
- **Identities**: the identity of each object goes to the identity of its image, $F(\mathrm{id}_X) = \mathrm{id}_{F(X)}$.
- **Composition**: for all composable $f : X \rightarrow Y$ and $g : Y \rightarrow Z$, $F(g ∘ f) = F(g) ∘ F(f)$.

Because of these rules, a functor sends each commutative diagram in $C$ to a commutative diagram in $D$. This property lets a functor turn a problem in one area into a problem in another area; [[Category Theory]] shows an example with the fundamental group.

## Forgetful functor $U$

A forgetful functor removes some of the structure of the objects and keeps the rest.

For example, $U : \mathbf{Grp} \rightarrow \mathbf{Set}$ sends a group $(G,\cdot)$ to its set of elements $G$, and it sends a group homomorphism $\varphi : G \rightarrow H$ to the same map, now seen only as a function between sets. Both rules hold trivially, because the identities and the composition of maps do not change.

## Free group functor

The **free group functor** $F : \mathbf{Set} \rightarrow \mathbf{Grp}$ makes a [[Group]] from any set $S$ with no relations other than the group axioms:

1. For each element $s\in S$, add a formal inverse $s^{-1}$.
2. The elements of $F(S)$ are the *reduced words* in $S\cup S^{-1}$: finite sequences of letters in which no letter is directly next to its inverse. The empty word is the neutral element.
3. To multiply two words, concatenate them. Then remove all adjacent pairs $s\,s^{-1}$ and $s^{-1}s$ until the word is reduced.

A function $h : S \rightarrow T$ becomes the homomorphism $F(h) : F(S) \rightarrow F(T)$ that replaces each letter $s$ by $h(s)$ and $s^{-1}$ by $h(s)^{-1}$.

Examples: $F(\varnothing)$ is the trivial group. $F(\{a\})$ contains the words $a^n$ with $n\in\mathbb Z$, so $F(\{a\})\cong\mathbb Z$. $F(\{a,b\})$ is not commutative, because $ab$ and $ba$ are different reduced words.

The free group functor is **left adjoint** to the forgetful functor $U$. This means that for every set $S$ and every group $G$ there is a natural bijection

$$
\mathrm{Hom}_{\mathbf{Grp}}\big(F(S), G\big) \cong \mathrm{Hom}_{\mathbf{Set}}\big(S, U(G)\big).
$$

In words: a homomorphism from the free group $F(S)$ to $G$ is the same as an arbitrary choice of an element of $G$ for each generator $s\in S$.

## See also

* [[Equivalence]]
* [[Category of Categories]]

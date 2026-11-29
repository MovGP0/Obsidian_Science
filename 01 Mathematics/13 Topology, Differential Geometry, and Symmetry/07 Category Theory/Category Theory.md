---
title: "Category theory"
---

> [!TLDR]
> Category theory studies mathematical objects through the structure-preserving maps between them. Functors move problems from one area of mathematics to another, where they can be easier to solve.

## The main idea

Many areas of mathematics have the same pattern: objects with some structure, and maps that keep that structure.

- Set theory: sets and functions.
- Group theory: groups and group homomorphisms.
- Linear algebra: vector spaces and linear maps.
- Topology: topological spaces and continuous maps.

Category theory makes this pattern precise. A [[Category]] is a collection of objects and arrows (morphisms) between them, with a composition of arrows that is associative and has identities. The theory does not look inside the objects. It describes objects only by their arrows to and from other objects.

A [[Functor]] is a map between categories. It sends objects to objects and arrows to arrows, and it keeps composition and identities. Thus a functor translates a problem in one category into a problem in another category. If the translated problem has no solution, the original problem has no solution.

## Example: a topology problem becomes an algebra problem

Question: Is there a continuous map $r: D^2\to S^1$ from the closed disk to its boundary circle that keeps each point of the circle fixed (a *retraction*)? With the inclusion $\iota: S^1\to D^2$, the condition is $r\circ\iota=\mathrm{id}_{S^1}$.

Apply the fundamental-group functor $\pi_1$ (see [[27.04 Loops and homotopies]]). It gives $\pi_1(S^1)\cong\mathbb Z$ and $\pi_1(D^2)\cong 0$, because the disk is convex. Because $\pi_1$ is a functor, it keeps composition and identities:

$$
\pi_1(r)\circ\pi_1(\iota) = \pi_1(r\circ\iota) = \pi_1(\mathrm{id}_{S^1}) = \mathrm{id}_{\mathbb Z}.
$$

Thus the identity of $\mathbb Z$ must factor as $\mathbb Z\to 0\to\mathbb Z$. Every homomorphism through the trivial group $0$ sends all elements to $0$, but $\mathrm{id}_{\mathbb Z}(1)=1\ne0$. This is impossible, so no retraction exists. This fact is the key step in a proof of the Brouwer fixed-point theorem in two dimensions.

The functor did the work: a hard question about continuous maps became an easy question about group homomorphisms.

## Notes in this folder

- [[Category]]: objects, morphisms, composition, identities, and the two laws.
- [[Functor]]: structure-preserving maps between categories, for example forgetful and free functors.
- [[Isomorphism]]: morphisms with an inverse, and objects with the same structure.
- [[Equivalence]]: categories that are the same up to natural isomorphism.
- [[Category of Categories]]: the category $\mathbf{Cat}$ of small categories and functors.

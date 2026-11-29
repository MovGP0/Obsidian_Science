---
title: "Isomorphism"
---

> [!TLDR]
> An isomorphism is a morphism that has an inverse morphism. Isomorphic objects have the same structure in their category.

A morphism $f : A \rightarrow B$ is an **isomorphism**, when there is a morphism $g : B \rightarrow A$, such that $g ∘ f = \mathrm{id}_A$ and $f ∘ g = \mathrm{id}_B$. Then $g$ is unique, and it is written $f^{-1}$. Uniqueness follows from the identity and associativity laws: if $g'$ is a second inverse, then $g'=g'∘\mathrm{id}_B=g'∘(f∘g)=(g'∘f)∘g=\mathrm{id}_A∘g=g$.

If an isomorphism between two objects $A$ and $B$ of a category exists, then the objects are isomorphic (indicated using the operator $\cong$):
$$A \cong B$$

Examples:
- In $\mathbf{Set}$, the isomorphisms are the bijections.
- In $\mathbf{Grp}$, the isomorphisms are the group isomorphisms.
- In $\mathbf{Top}$, the isomorphisms are the homeomorphisms.

> [!note]
> An isomorphism needs an inverse *in the same category*. In $\mathbf{Top}$, the map $t\mapsto(\cos t,\sin t)$ from $[0,2\pi)$ to the circle $S^1$ is continuous and bijective, but its inverse is not continuous at the point $(1,0)$. Thus it is not an isomorphism in $\mathbf{Top}$, although it is an isomorphism in $\mathbf{Set}$.

## See also

* [[Category]]
* [[Equivalence]]
* [[Category Theory]]

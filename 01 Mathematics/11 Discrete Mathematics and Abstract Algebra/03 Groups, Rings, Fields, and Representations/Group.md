---
title: "Group"
---

> [!TLDR]
> A group is a set with one closed, associative operation that has an identity element and an inverse for each element. This short note gives the definition; [[25.01 Group axioms]] and [[25.02 Subgroups and homomorphisms]] explain it in full.

## Definition

A group $(G,\cdot)$ is a set $G$ with a binary operation $\cdot:G\times G\to G$. The operation gives one element $a\cdot b\in G$ for each ordered pair $a,b\in G$ (closure). The operation must also meet these three rules:

1. **Associativity:** for all $a,b,c\in G$,

   $$
   a\cdot(b\cdot c)=(a\cdot b)\cdot c.
   $$

   Because the grouping does not change the result, you can write $a\cdot b\cdot c$ without parentheses.

2. **Identity element:** there is an element $e\in G$ such that, for all $a\in G$,

   $$
   e\cdot a=a\cdot e=a.
   $$

3. **Inverse element:** for each $a\in G$, there is an element $a^{-1}\in G$ such that

   $$
   a\cdot a^{-1}=a^{-1}\cdot a=e.
   $$

The rules do not require $a\cdot b=b\cdot a$. A group in which this is true for all elements is **commutative** (abelian).

**Examples.** The integers with addition, $(\mathbb Z,+)$, form a group with identity $0$ and inverse $-a$. The nonzero real numbers with multiplication form a group with identity $1$ and inverse $1/a$. The natural numbers with addition do not form a group, because $1$ has no inverse in $\mathbb N$.

For a full treatment with proofs of the uniqueness of the identity and of inverses, see [[25.01 Group axioms]].

## Group homomorphisms

A group homomorphism is a map between two groups that keeps the group operation. A map $f:(G,\cdot)\to(H,\ast)$ is a homomorphism if

$$
f(a\cdot b)=f(a)\ast f(b)\qquad\text{for all }a,b\in G.
$$

The operation on the left is the operation of $G$, and the operation on the right is the operation of $H$. It follows that $f$ sends the identity of $G$ to the identity of $H$ and that $f(a^{-1})=f(a)^{-1}$.

**Example.** The exponential map $f(x)=e^x$ from $(\mathbb R,+)$ to $(\mathbb R_{>0},\cdot)$ is a homomorphism, because $e^{a+b}=e^a\,e^b$.

Subgroups, kernels, and images of homomorphisms are in [[25.02 Subgroups and homomorphisms]].

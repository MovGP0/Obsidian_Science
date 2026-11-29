---
title: "Note Improvement Tracker – 01 Mathematics/07 Complex Numbers and Complex Analysis"
---

> [!TLDR]
> This note tracks the review of the 36 notes in `01 Mathematics/07 Complex Numbers and Complex Analysis`. It lists possible errors, the review status of each note, and the improvement suggestions.

Back to the index: [[Note Improvement Tracker]]

## Correctness findings

The review found 8 possible errors or notation conflicts. 8 of them are verified (7 fixed, 1 partly); the other 0 are not verified yet. Each item links to the full suggestion entry.

- [[#N0361|N0361]] Complex arithmetic and polar form problems: Exercise 4 is circular: the middle expression already replaces $\overline{(2-5i)+(3+2i)}$ by $(2+5i)+(3-2i)$, i.e. it assumes the sum rule it should check; compute $\overline{5-3i}=5+3i$ and compare with $(2+5i)+(3-2i)=5+3i$. **Fixed:** Middle step now computes the conjugate of the sum as conj(5-3i)=5+3i and compares it with (2+5i)+(3-2i)=5+3i.
- [[#N0361|N0361]] Complex arithmetic and polar form problems: Symbol clash: $u$ is the temperature/harmonic function ($\thermal{u}$, listed in the table) but also the real part of $z^{-1}=u+iv$ in both inverse derivations; rename the inverse components (for example $p+iq$). **Fixed:** Renamed inverse components u+iv to s+it in all three inverse derivations (p,q were already used for rationals).
- [[#N0364|N0364]] Euler's Formula: The callout "The +/- depends on the chosen coordinate system" is wrong: $e^{i\pi/2}=i$, $e^{i3\pi/2}=-i$ etc. follow from Euler's formula and do not depend on any convention; only the drawing orientation (counterclockwise = positive angle) is conventional. **Fixed:** Callout now says the values follow from Euler's formula and only the drawing orientation (counterclockwise positive) is a convention.
- [[#N0364|N0364]] Euler's Formula: The image line "[![obsidian|300](https://upload.wikimedia.org/...)]" is malformed (extra outer brackets, alt text used as size) and does not render as intended; use a valid embed, preferably a local file in `Attachements`. **Partly:** 300 width works in Obsidian); removed brackets and set alt text; no local copy made because downloading the image needs user approval.
- [[#N0371|N0371]] Complex analysis - Catalogue Guide: "\[\[Planned Topics#14. Complex analysis|the detailed catalogue\]\]" is a broken link: no note "Planned Topics" exists in the vault (only a backup copy under `.temp`); remove it or point it to the current catalogue note. **Fixed:** Removed the sentence with the broken link, as already done in other catalogue guides; converted file to LF without BOM.
- [[#N0375|N0375]] Complex line integrals and primitives: "Components of a curve": defining a smooth curve only as "one with continuous derivative" is incomplete. A smooth arc also needs $z'(t)\ne0$, and without that condition a $C^1$ parametrization can trace the cusp shown in Fig. 92, which the note presents as non-smooth. **Fixed:** Added that a smooth arc also needs gamma'(t)!=0 and that a C1 parametrization without it can trace a cusp.
- [[#N0383|N0383]] Residues and real integrals by contour deformation: Symbol clash: $b_n$ are the principal-part Laurent coefficients throughout, but in "Removable singularities" the Taylor coefficients of $g=(z-z_0)^2f$ are also called $b_0,b_1,b_2,\ldots$ (so "$f(z_0)=b_2$" collides with the pole-order coefficient $b_2$); likewise $c_n$ is the two-sided Laurent coefficient in (4) but the Taylor coefficient of $H$ in "Computing residues", where "$\operatorname{Res}=c_{m-1}$" then conflicts with (4) ($c_{-1}$ is the residue). Rename the Taylor coefficients, for example $h_k$, and keep one residue notation ($\operatorname{Res}_{z=z_0}f$) instead of mixing in $\operatorname{Res}[f,r_k]$ and $\operatorname{Res}(f;z_k)$. **Fixed:** Renamed Taylor coefficients of g to g_k and of H to h_k; replaced Res[f,a] and Res(f;a) with Res_{z=a} f(z) (or Res_{z=a}(P/Q), (F/G)).
- [[#N0384|N0384]] Taylor expansions and Laurent annuli: In "Region $D_2$" the sentence "combine it with the inverse-power expansion from \[\[#Region $D_1$|the section on Region $D_1$\]\]" points to the wrong place: Region $D_1$ contains only nonnegative-power expansions; the inverse-power expansion of $1/(z-1)$ is the display immediately above in Region $D_2$, so drop the link or say "with the expansion of $1/(z-1)$ above". **Fixed:** Replaced the link with "the inverse-power expansion of 1/(z-1) above".

## Tracking table

Legend: **Status** is Rewritten when the suggestions were applied to the note. **Priority** shows how much a note gains from a rewrite. **Graph** and **Manim** show whether a plot or an animation is recommended.

| ID | Note | Status | Priority | Graph | Manim | Suggestions |
| --- | --- | --- | --- | --- | --- | --- |
| N0350 | [[06.01 Complex arithmetic\|01 Complex Arithmetic, Polar Form, and Roots/06.01 Complex arithmetic]] | Analyzed | low | no | no | [[#N0350\|View]] |
| N0351 | [[06.02 The complex plane\|01 Complex Arithmetic, Polar Form, and Roots/06.02 The complex plane]] | Analyzed | low | no | yes | [[#N0351\|View]] |
| N0352 | [[06.03 Conjugation and modulus\|01 Complex Arithmetic, Polar Form, and Roots/06.03 Conjugation and modulus]] | Analyzed | low | yes | no | [[#N0352\|View]] |
| N0353 | [[06.04 Polar representation\|01 Complex Arithmetic, Polar Form, and Roots/06.04 Polar representation]] | Analyzed | low | yes | yes | [[#N0353\|View]] |
| N0354 | [[06.05 Euler’s formula\|01 Complex Arithmetic, Polar Form, and Roots/06.05 Euler’s formula]] | Analyzed | low | yes | yes | [[#N0354\|View]] |
| N0355 | [[06.06 Rotations and products\|01 Complex Arithmetic, Polar Form, and Roots/06.06 Rotations and products]] | Analyzed | low | no | yes | [[#N0355\|View]] |
| N0356 | [[06.07 Roots\|01 Complex Arithmetic, Polar Form, and Roots/06.07 Roots]] | Analyzed | low | no | no | [[#N0356\|View]] |
| N0357 | [[06.08 Complex-valued functions\|01 Complex Arithmetic, Polar Form, and Roots/06.08 Complex-valued functions]] | Analyzed | low | yes | no | [[#N0357\|View]] |
| N0358 | [[All roots of complex numbers\|01 Complex Arithmetic, Polar Form, and Roots/All roots of complex numbers]] | Analyzed | low | no | no | [[#N0358\|View]] |
| N0359 | [[Complex Numbers\|01 Complex Arithmetic, Polar Form, and Roots/Complex Numbers]] | Analyzed | medium | no | no | [[#N0359\|View]] |
| N0360 | [[Complex arithmetic and conjugates\|01 Complex Arithmetic, Polar Form, and Roots/Complex arithmetic and conjugates]] | Analyzed | low | no | no | [[#N0360\|View]] |
| N0361 | [[Complex arithmetic and polar form problems\|01 Complex Arithmetic, Polar Form, and Roots/Complex arithmetic and polar form problems]] | Rewritten | high | no | no | [[#N0361\|View]] |
| N0362 | [[Complex numbers - Overview\|01 Complex Arithmetic, Polar Form, and Roots/Complex numbers - Overview]] | Analyzed | low | no | no | [[#N0362\|View]] |
| N0363 | [[Complex numbers and the plane\|01 Complex Arithmetic, Polar Form, and Roots/Complex numbers and the plane]] | Analyzed | low | no | no | [[#N0363\|View]] |
| N0364 | [[Euler's Formula\|01 Complex Arithmetic, Polar Form, and Roots/Euler's Formula]] | Rewritten | high | yes | no | [[#N0364\|View]] |
| N0365 | [[Exponential form of complex numbers\|01 Complex Arithmetic, Polar Form, and Roots/Exponential form of complex numbers]] | Analyzed | low | no | no | [[#N0365\|View]] |
| N0366 | [[Integer powers of complex numbers\|01 Complex Arithmetic, Polar Form, and Roots/Integer powers of complex numbers]] | Analyzed | low | yes | no | [[#N0366\|View]] |
| N0367 | [[Polar form of complex numbers\|01 Complex Arithmetic, Polar Form, and Roots/Polar form of complex numbers]] | Analyzed | low | no | no | [[#N0367\|View]] |
| N0368 | [[Branches of complex elementary functions\|02 Holomorphic Functions and Contour Integration/Branches of complex elementary functions]] | Rewritten | high | yes | yes | [[#N0368\|View]] |
| N0369 | [[Cauchy theorems and integral formulas\|02 Holomorphic Functions and Contour Integration/Cauchy theorems and integral formulas]] | Analyzed | medium | no | yes | [[#N0369\|View]] |
| N0370 | [[Cauchy’s theorem and integral formula problems\|02 Holomorphic Functions and Contour Integration/Cauchy’s theorem and integral formula problems]] | Rewritten | high | no | yes | [[#N0370\|View]] |
| N0371 | [[Complex analysis - Catalogue Guide\|02 Holomorphic Functions and Contour Integration/Complex analysis - Catalogue Guide]] | Analyzed | low | no | no | [[#N0371\|View]] |
| N0372 | [[Complex branches and elementary functions\|02 Holomorphic Functions and Contour Integration/Complex branches and elementary functions]] | Analyzed | medium | yes | yes | [[#N0372\|View]] |
| N0373 | [[Complex limits and derivatives\|02 Holomorphic Functions and Contour Integration/Complex limits and derivatives]] | Analyzed | low | yes | no | [[#N0373\|View]] |
| N0374 | [[Complex limits, derivatives, and analyticity\|02 Holomorphic Functions and Contour Integration/Complex limits, derivatives, and analyticity]] | Rewritten | high | yes | yes | [[#N0374\|View]] |
| N0375 | [[Complex line integrals and primitives\|02 Holomorphic Functions and Contour Integration/Complex line integrals and primitives]] | Rewritten | high | yes | no | [[#N0375\|View]] |
| N0376 | [[Contour integrals and primitives\|02 Holomorphic Functions and Contour Integration/Contour integrals and primitives]] | Analyzed | low | no | no | [[#N0376\|View]] |
| N0377 | [[Holomorphic functions and their consequences\|02 Holomorphic Functions and Contour Integration/Holomorphic functions and their consequences]] | Analyzed | low | yes | no | [[#N0377\|View]] |
| N0378 | [[Complex series and analytic continuation\|03 Laurent Series, Residues, and Conformal Maps/Complex series and analytic continuation]] | Analyzed | low | yes | no | [[#N0378\|View]] |
| N0379 | [[Conformal maps and harmonic functions\|03 Laurent Series, Residues, and Conformal Maps/Conformal maps and harmonic functions]] | Analyzed | medium | yes | yes | [[#N0379\|View]] |
| N0380 | [[Elliptic integrals and Jacobi functions\|03 Laurent Series, Residues, and Conformal Maps/Elliptic integrals and Jacobi functions]] | Analyzed | medium | yes | no | [[#N0380\|View]] |
| N0381 | [[Laurent series and residues\|03 Laurent Series, Residues, and Conformal Maps/Laurent series and residues]] | Analyzed | low | no | no | [[#N0381\|View]] |
| N0382 | [[Real integrals by contour methods\|03 Laurent Series, Residues, and Conformal Maps/Real integrals by contour methods]] | Analyzed | low | yes | no | [[#N0382\|View]] |
| N0383 | [[Residues and real integrals by contour deformation\|03 Laurent Series, Residues, and Conformal Maps/Residues and real integrals by contour deformation]] | Rewritten | high | yes | yes | [[#N0383\|View]] |
| N0384 | [[Taylor expansions and Laurent annuli\|03 Laurent Series, Residues, and Conformal Maps/Taylor expansions and Laurent annuli]] | Rewritten | high | yes | no | [[#N0384\|View]] |
| N0385 | [[Theta and Weierstrass functions\|03 Laurent Series, Residues, and Conformal Maps/Theta and Weierstrass functions]] | Analyzed | medium | yes | no | [[#N0385\|View]] |

## Suggestions

### N0350

Note: [[06.01 Complex arithmetic|06.01 Complex arithmetic]]  
Priority: low · Graph: no · Manim: no

Clear, correct entry note (rechecked the quotient $(3+2i)/(1-i)=\tfrac12+\tfrac52i$ and both practice answers); it largely duplicates "Complex arithmetic and conjugates".

- [Structure] The division derivation, the $\sqrt{xy}$ pitfall and the inverse statement are repeated almost verbatim in \[\[Complex arithmetic and conjugates\]\]; decide which note is the primary lesson and let the other link to it instead of restating.
- [Intuition] In "Addition and multiplication" add one forward sentence that multiplication also has a geometric meaning (scale and rotate), linking \[\[06.06 Rotations and products\]\], so the rule $(ac-bd)+(ad+bc)i$ does not look arbitrary.

### N0351

Note: [[06.02 The complex plane|06.02 The complex plane]]  
Priority: low · Graph: no · Manim: yes

Clear and correct (midpoint, distances and the circle practice check out); the figure already supports the head-to-tail rule.

- [Simplify] In "A geometric bound", "Equality holds when the nonzero displacements point in the same direction" should also cover the trivial case where one displacement is zero (equality iff one is a nonnegative real multiple of the other).
- [Manim] Animate $z=2+i$ and $w=-1+2i$: translate $w$ to the head of $z$, then $z$ to the head of $w$, so both paths visibly meet at $1+3i$ and close the parallelogram (commutativity); end by drawing $z-w$ as the arrow from $w$ to $z$.

### N0352

Note: [[06.03 Conjugation and modulus|06.03 Conjugation and modulus]]  
Priority: low · Graph: yes · Manim: no

Correct and well-structured (rechecked $zw=5+10i$, $w/z=(-11+2i)/25$, and the practice answers); it lacks a picture of the reciprocal.

- [Intuition] After $1/z=\overline z/|z|^2$, add the geometric reading: $1/z$ is $\overline z$ rescaled to length $1/|z|$, i.e. reflection in the real axis plus inversion in the unit circle.
- [Graph] 2D plot with the unit circle and the points $z=3-4i$, $\overline z=3+4i$ and $1/z=(3+4i)/25$ (arrows from the origin), showing that $\overline z$ and $1/z$ share a direction and that $|1/z|=1/5$.

### N0353

Note: [[06.04 Polar representation|06.04 Polar representation]]  
Priority: low · Graph: yes · Manim: yes

Clear and correct conversion lesson with a good quadrant warning; the continuity section would benefit from a visual.

- [Structure] The worked example ($-\sqrt3+i$, $5\pi/6$, the wrong $-\pi/6$) is identical to the one in \[\[Polar form of complex numbers\]\]; use a different point here (for example $-3-3i$ or $1-\sqrt3 i$) so the two notes complement each other.
- [Graph] 2D plot of the principal argument $\operatorname{Arg}(e^{it})$ (sawtooth with jumps at $t=\pi,3\pi$) together with the continuous phase $\phi(t)=t$ for $t\in[0,4\pi]$, illustrating "Phase changes and continuity".
- [Manim] Move a point once around the unit circle while a readout shows $\operatorname{Arg}z$ jumping from $\pi$ to $-\pi$ at the negative real axis and a continuous angle counter rising to $2\pi$.

### N0354

Note: [[06.05 Euler’s formula|06.05 Euler’s formula]]  
Priority: low · Graph: yes · Manim: yes

Rigorous and clear series-based derivation; correct throughout, but the link between the series and the circle remains purely algebraic.

- [Intuition] Add the differential-equation view: $\gamma(\theta)=e^{i\theta}$ satisfies $\gamma'=i\gamma$, so the velocity is always perpendicular to the position with unit speed, which is why the point moves around the unit circle at angular speed one.
- [Graph] 2D plot of the partial sums $S_N(i\theta)=\sum_{n\le N}(i\theta)^n/n!$ for $\theta=\pi$ and $N=0,\dots,10$ as a polygonal path in the plane spiralling into $-1$, with the unit circle drawn.
- [Manim] A point $e^{i\theta}$ circles the origin while its horizontal and vertical projections trace $\cos\theta$ and $\sin\theta$ as waves to the right and below.

### N0355

Note: [[06.06 Rotations and products|06.06 Rotations and products]]  
Priority: low · Graph: no · Manim: yes

Correct and clear (matrix form, De Moivre, $(1+i)^6=-8i$ and practice answers check out).

- [Structure] The worked example $(1+i)^6$ and practice $(\sqrt3+i)^3$ are the same as in \[\[Integer powers of complex numbers\]\]; replace one, e.g. use $(1-\sqrt3 i)^5$ here.
- [Manim] Show a small triangle or grid multiplied by $w=1.5e^{i\pi/6}$ repeatedly: each step rotates by $30^\circ$ and scales by $1.5$, contrasted with $w=e^{i\pi/6}$ (pure rotation) and with conjugation (reflection, not a multiplication).

### N0356

Note: [[06.07 Roots|06.07 Roots]]  
Priority: low · Graph: no · Manim: no

Correct, compact derivation of all $n$th roots with a good completeness argument; nearly identical to "All roots of complex numbers".

- [Structure] The cube roots of $-8$ and both practice problems (fourth roots of $16$, square roots of $3+4i$) are repeated verbatim in \[\[All roots of complex numbers\]\]; keep one primary note or give this one different examples (for example the fifth roots of $1+i$).
- [Intuition] Add one sentence that the roots of $z$ form the regular $n$-gon obtained by rotating one root $w_0$ by $2\pi/n$, which is exactly the statement $w_k=w_0\omega_k$ in geometric form.

### N0357

Note: [[06.08 Complex-valued functions|06.08 Complex-valued functions]]  
Priority: low · Graph: yes · Manim: no

Clear and correct (the circle $(u-\tfrac12)^2+v^2=\tfrac14$ and the phase $-\arctan t$ check out); the worked example begs for a plot.

- [Graph] Two plots for $f(t)=1/(1+it)$, $t\in[-5,5]$: (a) $u(t)$, $v(t)$, $R(t)$ and $\phi(t)=-\arctan t$ against $t$; (b) the parametric curve $(u(t),v(t))$ on the circle centred at $(1/2,0)$ with arrows showing the direction of increasing $t$.
- [Intuition] Point out that the whole circle except the origin is traversed once, clockwise as $t$ increases, from near $0$ through $1$ (at $t=0$) back to near $0$, so the origin is a limit point but not in the range, linking to the "range restrictions" remark.

### N0358

Note: [[All roots of complex numbers|All roots of complex numbers]]  
Priority: low · Graph: no · Manim: no

Clear and correct (the explicit cube of $1+i\sqrt3$ and the $3+4i$ roots check out), but it duplicates 06.07 almost line for line.

- [Structure] Same worked example and same two practice problems as \[\[06.07 Roots\]\]; merge the two or differentiate them (this one as the entry-level lesson, 06.07 with the roots-of-unity generator and new examples).
- [Intuition] In "Zero, principal values, and a useful distinction", show the real cube root $-2$ and the principal complex value $1+i\sqrt3$ on a small plot of the three cube roots of $-8$, so the convention clash is visible.

### N0359

Note: [[Complex Numbers|Complex Numbers]]  
Priority: medium · Graph: no · Manim: no

Legacy stub without TLDR whose only formula, $e=(1,i)$, is unexplained, and which duplicates the role of "Complex numbers - Overview".

- [Structure] The frontmatter title "ℂ Complex Numbers" contains a non-ASCII character but is not quoted, and the note has no TLDR; follow the skill format or turn the note into a redirect to \[\[Complex numbers - Overview\]\].
- [Simplify] Explain or remove the displayed "$e=(1,i)$": presumably the basis $(1,i)$ of $\mathbb C$ as a real vector space, but the letter $e$ clashes with Euler's number used in the linked \[\[Euler's Formula\]\] note.

### N0360

Note: [[Complex arithmetic and conjugates|Complex arithmetic and conjugates]]  
Priority: low · Graph: no · Manim: no

Clear, correct entry lesson (rechecked $(2+3i)(1-4i)=14-5i$, $A=\tfrac72+\tfrac12i$ and both practice answers); overlaps strongly with 06.01 and 06.03.

- [Structure] Division, the inverse $\overline z/|z|^2$ and the $\sqrt{xy}$ warning are restated from \[\[06.01 Complex arithmetic\]\]; keep this as the elementary lesson and trim 06.01, or vice versa, to avoid two parallel versions drifting apart.

### N0361

Note: [[Complex arithmetic and polar form problems|Complex arithmetic and polar form problems]]  
Priority: high · Graph: no · Manim: no

The mathematics rechecks correctly ($(1+2i)(-2+i)$, $(-\sqrt3-i)^{-6}=-1/64$, $(\sqrt3-i)^6=-64$, $(1-i)^6=8i$, the inverse and triangle-inequality proofs), but it is a page-by-page transcript with course administration, handwriting comments and unrelated topics (sets of numbers, induction, sequence limits).

- [Correctness] Exercise 4 is circular: the middle expression already replaces $\overline{(2-5i)+(3+2i)}$ by $(2+5i)+(3-2i)$, i.e. it assumes the sum rule it should check; compute $\overline{5-3i}=5+3i$ and compare with $(2+5i)+(3-2i)=5+3i$.
- [Correctness] Symbol clash: $u$ is the temperature/harmonic function ($\thermal{u}$, listed in the table) but also the real part of $z^{-1}=u+iv$ in both inverse derivations; rename the inverse components (for example $p+iq$).
- [Structure] Remove the instructors' names, e-mail addresses, office hours, grading, due dates and exam dates (in "Complex numbers" and after the inverse derivation) and the date remarks ("The handwritten date gives 2015"); they are not mathematics and expose personal contact data.
- [Simplify] Delete the handwriting meta-comments ("appears to repeat $y_2$", "appears to write a plus sign", "appears to omit the $i$", "The handwritten line ... reads $r_1r_2$") and state only the correct expression; collapse the duplicate inverse derivations (start of note and "Additive and multiplicative inverses") into one.
- [Structure] Move "Sets of numbers", "Limits of sequences", "Proof by induction" and "Induction example" to the foundations/sequence notes, or group them under one "Background" heading, so the note matches its title.

**Rewrite applied:** removed instructor names, e-mail addresses, office hours, grading, homework and exam dates, CatCourses and date remarks; removed all handwriting meta-comments and kept only the correct expressions; merged the two inverse derivations into one (linear-system solution without division, cross-checked with the conjugate formula); reorganized into Why complex variables -> arithmetic -> conjugate -> modulus -> polar form -> regions, with sets of numbers, sequence limits and induction grouped under one "Background" section at the end; completed the open steps (sqrt(2) irrationality proof, induction for the conjugate of a product, Exercise 3 product of unit exponentials, quadrant warning for arctan); added short intuition (multiplication by i as 90 degree turn, equality case of triangle inequality); figures renumbered 1-15 in reading order (all 15 images kept); TLDR extended  
**Skipped:** moving sets/limits/induction to other notes (edit scope is this batch only; grouped under "Background" instead, as the suggestion allows)  
**New graphs:** 0 · **New animations:** 0

### N0362

Note: [[Complex numbers - Overview|Complex numbers - Overview]]  
Priority: low · Graph: no · Manim: no

Concise hub; all eight topic links and the three prerequisite overviews resolve.

- [Links] Also list the parallel entry lessons in this folder (\[\[Complex numbers and the plane\]\], \[\[Complex arithmetic and conjugates\]\], \[\[Polar form of complex numbers\]\], \[\[Exponential form of complex numbers\]\], \[\[Integer powers of complex numbers\]\], \[\[All roots of complex numbers\]\]) and the transcript \[\[Complex arithmetic and polar form problems\]\], so the hub covers the whole folder.

### N0363

Note: [[Complex numbers and the plane|Complex numbers and the plane]]  
Priority: low · Graph: no · Manim: no

Clear, correct beginner lesson with a worked example and checked practice answers.

- [Example] "What the picture does not imply" only shows that $2+i$ and $1+2i$ have equal moduli; add the one-line $i^2=-1$ argument from \[\[06.01 Complex arithmetic\]\] (or link it), since equal moduli alone does not prove that no compatible ordering exists.

### N0364

Note: [[Euler's Formula|Euler's Formula]]  
Priority: high · Graph: yes · Manim: no

Legacy stub without frontmatter or TLDR, with a broken image embed and a misleading closing note; its content is fully covered by 06.05 and "Exponential form of complex numbers".

- [Correctness] The callout "The +/- depends on the chosen coordinate system" is wrong: $e^{i\pi/2}=i$, $e^{i3\pi/2}=-i$ etc. follow from Euler's formula and do not depend on any convention; only the drawing orientation (counterclockwise = positive angle) is conventional.
- [Correctness] The image line "[![obsidian|300](https://upload.wikimedia.org/...)]" is malformed (extra outer brackets, alt text used as size) and does not render as intended; use a valid embed, preferably a local file in `Attachements`.
- [Structure] Add quoted-title frontmatter and a TLDR, write $\theta$, $\varphi$ as LaTeX macros instead of Unicode θ, φ inside math, and give the "Rotation by 45°" headings in radians to match the formulas; or replace the note by a link to \[\[06.05 Euler’s formula\]\].
- [Graph] Replace the external Wikimedia image with a native 2D plot: unit circle, the point $e^{i\theta}$ for $\theta=1$ rad with $\cos\theta$ and $\sin\theta$ drawn as projections, and the six listed special values marked.

**Rewrite applied:** added quoted frontmatter title "Euler’s formula – exponential notation" and a TLDR; replaced Unicode theta/phi in math by \theta and \varphi; special-value labels now give the angle in radians with degrees in brackets; added geometric reading of the formula and a link to \[\[06.05 Euler’s formula\]\] for the derivation; replaced the external Wikimedia image embed (no local file existed, nothing deleted on disk) with a native unit-circle graph  
**Skipped:** replacing the note by a link only (kept the note, since other notes link to \[\[Euler's Formula\]\])  
**New graphs:** 1 (Fig. 1: unit circle, e^{i theta} for theta = 1 rad with cos/sin projections, six special values marked) · **New animations:** 0

### N0365

Note: [[Exponential form of complex numbers|Exponential form of complex numbers]]  
Priority: low · Graph: no · Manim: no

Clear and correct; it carefully separates the notation definition from the series theorem, and the worked product checks out.

- [Example] Close the worked example by reading off $\cos(5\pi/12)=(\sqrt6-\sqrt2)/4$ and $\sin(5\pi/12)=(\sqrt6+\sqrt2)/4$ from the two forms, a practical payoff of exponential form.

### N0366

Note: [[Integer powers of complex numbers|Integer powers of complex numbers]]  
Priority: low · Graph: yes · Manim: no

Clear and correct (De Moivre, $(1+i)^{-2}=-i/2$, $i^{2026}=-1$, $(1-i)^{-4}=-1/4$ check out); the modulus discussion at the end would benefit from a picture.

- [Graph] 2D plot of the powers $z^n$, $n=0,\dots,12$, for $z=1.1e^{i\pi/6}$, $z=e^{i\pi/6}$ and $z=0.9e^{i\pi/6}$ as connected points: an outward spiral, a regular 12-gon and an inward spiral, illustrating the last paragraph.
- [Structure] The $(1+i)^6$ example and the $(\sqrt3+i)^3$ practice are duplicated in \[\[06.06 Rotations and products\]\]; vary one of them.

### N0367

Note: [[Polar form of complex numbers|Polar form of complex numbers]]  
Priority: low · Graph: no · Manim: no

Clear and correct; the quadrant table is a good, safe conversion method.

- [Structure] The worked example $-\sqrt3+i$ is identical to the one in \[\[06.04 Polar representation\]\]; keep it here (with the table) and give 06.04 a different point.

### N0368

Note: [[Branches of complex elementary functions|Branches of complex elementary functions]]  
Priority: high · Graph: yes · Manim: yes

All computations check out (harmonic conjugate, CR exercises 1(a)-2(b), $\operatorname{Arg}(-1-i\sqrt3)=-2\pi/3$, $i^i$, $\log e^z$, $\sin(\pi/2-100i)=\cosh100$), but most of the note is about harmonic functions and Cauchy-Riemann exercises, while the branch material its title and TLDR promise is only a few lines.

- [Structure] The TLDR promises branches of logarithms, powers, and inverse functions, but the note has no branch of $z^c$ (for example $z^{1/2}$ with its two values and cut), no inverse trigonometric functions, and no nonprincipal logarithm branch; either add these or narrow the TLDR, and move "Harmonic functions", "Finding a harmonic conjugate", the CR exercises 1-3, and "Sufficient conditions for differentiability" to the Cauchy-Riemann/harmonic-function note.
- [Intuition] Replace the definition "a branch point is a point common to all such cuts" with the operational one: going once around the point changes the value of the function (for $\log z$ by $2\pi i$, for $z^{1/2}$ by a sign), so every cut must start there; add $\frac{d}{dz}\operatorname{Log}z=1/z$ off the cut, which the opening polar-CR section essentially proves but never states.
- [Example] For the opening section with $0\le\theta<2\pi$, compare explicitly with the principal branch ($-\pi<\theta\le\pi$): $\log(-1)=i\pi$ in both, but $\log(-i)$ is $3\pi i/2$ in the first and $-\pi i/2$ in the second, showing that a branch is a choice of cut; for the harmonic conjugate also state the resulting function $f(z)=iz^2+2z$.
- [Structure] Delete the stray "integral reversal reminder" paragraph in the exponential section and the handwriting-commentary sentences (dropped $-2$, reciprocal tangent ratio, supplied minus sign) or collect them in one collapsed callout.
- [Graph] 3D surface plot of $v=\operatorname{Arg}(x+iy)$ over $-2\le x,y\le2$, showing the jump of $2\pi$ across the negative real axis (the principal cut); optionally overlay the shifted sheet $\operatorname{Arg}+2\pi$ to suggest the helicoid of $\operatorname{Im}\log z$.
- [Manim] Animate a point moving once around the unit circle in the $z$-plane while the corresponding value $\log z=\ln r+i\theta$ moves continuously upward in the $w$-plane, ending at $\operatorname{Log}z+2\pi i$; then show the principal branch forcing a jump when the path crosses the negative real axis.

**Rewrite applied:** restructured so the branch material comes first (exponential -> logarithm -> branches/cuts/branch points -> powers -> sine/cosine -> inverse trig) and moved harmonic functions, harmonic conjugate, CR exercises 1-3 and sufficient conditions into a "Related exercises" section at the end with links to the CR and harmonic notes; operational branch-point definition (log changes by 2 pi i, z^{1/2} by a sign); derivative d/dz Log z = 1/z from the polar CR equations; comparison table of the 0<=theta<2pi branch and the principal branch (log(-1), log(-i)); principal branch of z^{1/2} with its sign jump, number of values of z^c; new inverse sine formula with its two sources of multivaluedness; primitive z log z - z for the integral example; harmonic conjugate result f(z)=iz^2+2z; completed 2(a) (f=(3-i)z), 2(b) and 3 (polar Laplace derivation); deleted the stray integral-reversal reminder and all handwriting commentary; figures renumbered within 57-61 in reading order, new figures use suffixes 59a/59b to avoid collisions with the global sequence  
**Skipped:** moving the harmonic/CR material to other notes (out of batch scope; collected in an end section instead)  
**New graphs:** 1 (Fig. 59a: graph3d of Arg z over |z|<=2 with the next sheet Arg z + 2 pi, cut marked) · **New animations:** 1 (Fig. 59b: point once around the unit circle; continuous log z climbs to 2 pi i, principal Log jumps from pi i to -pi i at the cut)

### N0369

Note: [[Cauchy theorems and integral formulas|Cauchy theorems and integral formulas]]  
Priority: medium · Graph: no · Manim: yes

Correct and careful about hypotheses and orientation (rechecked $\pi i e$, the exterior example $1/a$ and both practice answers), but the cut argument in the last section is described in words only.

- [Structure] Move "Cancel the two traversals of each cut" directly after "Cauchy's theorem for multiply connected domains", since it is the proof of that statement, and drop the repeated sentence about orientations.
- [Example] Add a two-pole example for the multiply connected formula, e.g. $\oint_{|z|=3}dz/(z^2-1)=\oint_{|z-1|=1/2}+\oint_{|z+1|=1/2}=\pi i-\pi i=0$, which shows how the deformation formula is used in practice.
- [Links] The source link "\[\[Complex line integrals and primitives|Math 122\]\]" points to the line-integral transcript; the Cauchy-theorem material from the same course is in \[\[Cauchy’s theorem and integral formula problems\]\], which is the better target.
- [Manim] Animate the annulus with two connecting cuts: the region splits into two simply connected pieces, each boundary is traversed, and the cut segments traversed in opposite directions fade out, leaving the CCW outer and CW inner circles.

### N0370

Note: [[Cauchy’s theorem and integral formula problems|Cauchy’s theorem and integral formula problems]]  
Priority: high · Graph: no · Manim: yes

All rechecked results are correct (Green example $-24\pi$, $8\pi i$, $-4\pi/(3e)$, $\pi i/4$, $-\pi i/2$, $\pi/2$, mean value $-1$), but the note is a page-by-page transcript: contour deformation, the Cauchy–Goursat statement, CIF and the derivative formula each appear two or three times, and it is full of "the handwriting drops..." remarks.

- [Structure] Merge the duplicates into one sequence: Cauchy–Goursat (Green proof, then Goursat remark) → deformation (keep one of "Deformation of contours"/"Contour deformation", then "Several exceptional points" and the multiply connected formula) → $\int dz/(z-z_0)^n$ → CIF and proof → derivative formula → Cauchy inequality → Liouville/linear growth → mean value; delete the empty headings "Cauchy integral formula", "Fundamental theorem of algebra" (twice) and the exam/guest-speaker/office-hours lines.
- [Simplify] Remove the transcription meta-comments ("The handwriting drops the factor of 2", "The opening line of the page omits $i$", "the handwritten line ... omits $i$", "Lecture 15, page 10") and simply state the correct expressions.
- [Example] Complete the dangling problems: Discussion problem 1 ($|z-1|\ge2$ on $|z|=3$ gives the ML bound $\tfrac32\cdot6\pi=9\pi$, while CIF gives the exact value $2\pi i$, a good comparison), 3(a) (name the contour), 3(b) ($\tan z$ has its poles at $\pm\pi/2,\dots$), and finish Liouville by letting $R\to\infty$ to get $f'\equiv0$.
- [Intuition] In Example 1 ($\int dz/(z^2-z)$ on a figure-eight), state the orientation of loop $C_2$ explicitly: the two lobes of one traversed figure-eight usually have opposite senses, and the result $-2\pi i$ assumes $C_2$ is counterclockwise.
- [Manim] Animate contour deformation: an outer contour $C_2$ shrinks continuously onto a small circle around $z_0$ while staying in the analytic region, with the integral value $2\pi i f(z_0)$ held fixed on screen. Also show the keyhole cut with the two connecting segments that cancel.

**Rewrite applied:** merged the duplicates into one sequence (path independence -> Cauchy-Goursat with Green proof and Goursat remark -> ML -> one contour-deformation derivation -> several singular points -> multiply connected formula -> int dz/(z-z0)^n -> CIF and proof -> derivative formula and lemma -> Cauchy inequality -> Liouville -> linear growth -> fundamental theorem of algebra -> mean value); deleted empty headings, exam/guest-speaker/office-hours lines and all transcription meta-comments; completed Discussion problem 1 (ML bound 9 pi vs exact 2 pi i), 3(a) (contour not recorded in source; stated for |z|=1), 3(b) (poles of tan at pi/2 + k pi), Liouville with R -> infinity, and a proof sketch of the fundamental theorem of algebra; added the figure-eight orientation note for Example 1 and a partial-fraction check; key statements in note callouts; figures renumbered within 101-119 in reading order (all 19 images kept), new animation uses suffix 105a  
**Skipped:** none  
**New graphs:** 0 · **New animations:** 1 (Fig. 105a: contour C shrinks onto a small circle around z0 with 2 pi i f(z0) held fixed, then the keyhole cut with two cancelling segments)

### N0371

Note: [[Complex analysis - Catalogue Guide|Complex analysis - Catalogue Guide]]  
Priority: low · Graph: no · Manim: no

Clear learning guide whose prerequisite links resolve, but the catalogue link is broken and the lesson index omits the transcript notes.

- [Correctness] "\[\[Planned Topics#14. Complex analysis|the detailed catalogue\]\]" is a broken link: no note "Planned Topics" exists in the vault (only a backup copy under `.temp`); remove it or point it to the current catalogue note.
- [Links] The "Complete lesson index" omits the Kabasares transcript notes in these folders (\[\[Complex limits, derivatives, and analyticity\]\], \[\[Complex line integrals and primitives\]\], \[\[Cauchy’s theorem and integral formula problems\]\], \[\[Branches of complex elementary functions\]\], \[\[Taylor expansions and Laurent annuli\]\], \[\[Residues and real integrals by contour deformation\]\]); add them as worked-problem companions.

### N0372

Note: [[Complex branches and elementary functions|Complex branches and elementary functions]]  
Priority: medium · Graph: yes · Manim: yes

Correct and precise (rechecked the $\operatorname{Log}(zw)$ counterexample, all values of $i^i$, $(1+it)^2$ and the semicircle image), but dense; the curve-parametrization section is off-topic and the branch idea has no visual.

- [Structure] "What a branch cut does to the logarithm" repeats the principal-log content of "Elementary transcendental functions"; merge it there, and move "Description of curves in complex form" to \[\[Contour integrals and primitives\]\], where parametrized curves are used.
- [Intuition] Before the implicit-function-theorem paragraph, give the concrete loop calculation: along $z=e^{it}$, the continuous root $e^{it/2}$ goes from $1$ to $-1$ as $t$ runs from $0$ to $2\pi$, which is the sign change that forbids a global branch.
- [Graph] 3D surface of $\operatorname{Im}\operatorname{Log}z=\operatorname{Arg}z$ over $-2\le x,y\le2$, showing the $2\pi$ jump across the negative real axis, optionally with $\operatorname{Re}\sqrt z$ as a second surface showing its sign jump across the same cut.
- [Manim] Move $z$ once around the unit circle while the continuous square root $w=e^{it/2}$ traces only a half circle in the $w$-plane, ending at $-1$; a second loop returns it to $1$.

### N0373

Note: [[Complex limits and derivatives|Complex limits and derivatives]]  
Priority: low · Graph: yes · Manim: no

Clear, correct introduction (path test, Cauchy–Riemann derivation, $|z|^2$ differentiable only at $0$, practice answers check out).

- [Example] After the Cauchy–Riemann test, verify it once on a holomorphic example, e.g. $z^2$ with $u=x^2-y^2$, $v=2xy$: $u_x=2x=v_y$, $u_y=-2y=-v_x$, and $f'=u_x+iv_x=2z$, before the counterexample $|z|^2$.
- [Graph] 3D surface of $\operatorname{Re}(\overline z/z)=(x^2-y^2)/(x^2+y^2)$ on $[-1,1]^2$, showing value $1$ along the real axis and $-1$ along the imaginary axis, which makes the "no limit at zero" example visible.

### N0374

Note: [[Complex limits, derivatives, and analyticity|Complex limits, derivatives, and analyticity]]  
Priority: high · Graph: yes · Manim: yes

The mathematics checks out (affine image circle center $-3+8i$ radius 5, $(z+i)^2\to4$, the derivation of the Cartesian and polar Cauchy–Riemann equations, $g(\zeta)=(\zeta+\zeta^3)/(2-\zeta^3)$), but the note is a long unordered transcript that repeats the limits-at-infinity theorem three times, the $\bar z$ derivative twice, and the $z/\bar z$ example twice, and it includes office-hours and handwriting remarks.

- [Structure] Reorder into topology of $\mathbb C$ → functions and mappings → limits (definition, uniqueness, components, infinity) → continuity → derivative → Cauchy–Riemann (necessary, then sufficient, then polar) → analytic/entire/singular; merge the repeated blocks ("Theorem on infinite limits", "Theorem 1", "Theorems on limits", "Limits at infinity"; the two $\bar z$ quotients; the two $z/\bar z$ examples) and move the Arg-product proof to the complex-numbers note.
- [Simplify] Delete the meta-comments about the handwriting (for example "The handwritten grouped expression ... use $y^3$", "appears to use $-z+i$", "calls these negative quantities magnitudes", "maps onto every point") and the office-hours announcement in "Mappings"; state only the correct mathematics.
- [Example] Finish the $\epsilon$–$\delta$ estimate for $g(z)=(z+z^3)/(2-z^3)$: for $r<1$, $|g|\le(r+r^3)/(2-r^3)\le2r$, so $\delta=\min(1,\epsilon/2)$. Also complete the stub "Next example" $f=\ln r+i\theta$ with the polar CR equations just derived ($ru_r=1=v_\theta$, $u_\theta=0=-rv_r$, $f'(z)=1/z$ on $r>0$, $-\pi<\theta<\pi$).
- [Intuition] After the CR derivation, add one sentence that CR means the Jacobian of $(u,v)$ is a rotation-scaling matrix $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, which ties directly to the "Question" example $3x+2y+i(2x+5y)$, whose Jacobian is real-differentiable but not of that form.
- [Graph] 3D surface of $\operatorname{Re}(z/\bar z)=\cos2\theta=(x^2-y^2)/(x^2+y^2)$ on $[-1,1]^2$, showing the different values along different rays toward $0$ (no limit); optionally a 2D plot of the circle $|z-(1+i)|=1$ and its image $|w-(-3+8i)|=5$.
- [Manim] Animate $w=(3+4i)z+(-2+i)$ acting on the circle centered at $1+i$ as rotate by $\arg(3+4i)\approx53.13^\circ$, scale by 5, then translate by $-2+i$, landing on the circle of radius 5 centered at $-3+8i$.

**Rewrite applied:** reordered into distance -> sets (neighborhoods, interior/boundary, open/closed, accumulation, connected/bounded/domains, worksheet 4, sequences) -> functions and mappings -> limits (real, complex, epsilon-delta proofs, nonexistence, uniqueness, components, infinity) -> continuity -> derivative and rules -> Cauchy-Riemann (derivation, Jacobian meaning, examples, sufficient conditions, polar form) -> analytic/entire/singular; merged the three limit-at-infinity listings, the two z-bar quotients and the two z/z-bar examples; moved the Arg-product proof to an appendix (with a counterexample); removed office-hours and handwriting remarks; finished the epsilon-delta estimate for g (delta = min(1, eps/2)), completed f = ln r + i theta with polar CR and f' = 1/z, added the polar derivative formula, the Jacobian rotation-scaling sentence tied to the 3x+2y+i(2x+5y) example, the extra-credit proof that |z|^2 is differentiable at 0, and the geometric decomposition of the affine map; figures renumbered within 16-56 in reading order (all 41 images kept), new figures use suffixes 39a/46a  
**Skipped:** optional 2D plot of the circle and its affine image (the existing Fig. 39 and the new animation show it); moving the Arg-product proof to the complex-numbers note (out of batch scope; appendix instead)  
**New graphs:** 1 (Fig. 46a: graph3d of Re(z/z-bar) = cos 2 theta over the punctured unit disk with the rays theta = 0, pi/4, pi/2 marked) · **New animations:** 1 (Fig. 39a: w = (3+4i)z + (-2+i) on the circle about 1+i as rotate 53.13 deg, scale 5, translate, ending on |w-(-3+8i)|=5)

### N0375

Note: [[Complex line integrals and primitives|Complex line integrals and primitives]]  
Priority: high · Graph: yes · Manim: no

The rechecked integrals are correct ($2+3i$, $4\pi i$, $-2\sqrt3(1+i)$, $-8i/3$, $-4+2\pi i$, $\tfrac83(1+i)$, $(\sqrt3+i)/4$, $\int_0^\pi e^{(1+i)x}dx$), but about half the note covers elementary functions (exp, Log, branches, $i^i$, trig) that belong in the sibling elementary-functions note, and the $\bar z$ semicircle example and the Log branch material are repeated.

- [Correctness] "Components of a curve": defining a smooth curve only as "one with continuous derivative" is incomplete. A smooth arc also needs $z'(t)\ne0$, and without that condition a $C^1$ parametrization can trace the cusp shown in Fig. 92, which the note presents as non-smooth.
- [Structure] Move "Elementary functions", "Logarithm", "Exponential function", "Solve $w=e^z$", "Mapping by $e^z$", "Another cut", "Logarithm and complex powers", "Defining a branch", "Trigonometric functions", "Branches and derivatives", Discussion 1–2 and Homework 5 (a limit proof) and Problem 5 (harmonicity of $\ln(x^2+y^2)$) to the elementary-functions/branches or limits notes. Keep one copy of the $\int_C\bar z\,dz=4\pi i$ example, and order the rest as parametrized integrals → modulus inequality → contour integral and properties → ML → antiderivative/FTC → path-independence theorem.
- [Example] In the antiderivative section, cross-check the $(z+2)/z$ semicircle result with the primitive $F=z+2\log z$ on a branch containing the upper half plane: $F(-2)-F(2)=-4+2\pi i$. This shows why the section is titled "Antiderivative". Likewise check the quarter-circle $z^2$ result with $[z^3/3]_{-2}^{-2i}=\tfrac83(1+i)$.
- [Simplify] In "Theorem" the hypothesis "open and simply connected" is stronger than needed: the three-way equivalence holds on any domain, and simple connectivity only enters through Cauchy–Goursat. State it as in the companion note and add the counterexample $1/z$ on $\mathbb C\setminus\{0\}$, with $\oint dz/z=2\pi i$ and no global primitive. Also delete the handwriting remarks ("drops the factor $e^x$", "instead gives $i(8\pi/3-1)$", "Under Pretend") and finish Problems 3 and 5 with their final statements.
- [Graph] 2D plot of the ML example: the bound $g(R)=\pi R(2R^2+1)/((R^2-1)(R^2-4))$ for $R\in(2,20]$ together with the numerically computed $|\int_{C_R}|$, showing that both decay like $1/R$ (bound $\approx2\pi/R$, true value $\approx4/R$).

**Rewrite applied:** ordered the integral material as real-parameter integrals (with FTC, Problem 3 and the e^{2it} example) -> modulus inequality -> curves -> contour integral and properties -> ML -> antiderivatives/path independence; kept one copy of the z-bar semicircle example (both images kept); moved exp/Log/branches/i^i/trig, Discussion 1-2, Homework 5 and Problem 5 into a "Related exercises" section at the end with a link to the branches note; theorem now stated for any domain with the 1/z counterexample and the remark that simple connectivity enters through Cauchy-Goursat; added the primitive check z + 2 log z (branch with cut on the negative imaginary axis) giving -4 + 2 pi i and the lower-semicircle contrast, and the [z^3/3] check of the quarter-circle result; finished the square-root example (both methods), Problem 3 (both methods agree), Problem 5 (harmonic), dz vs ds note; removed handwriting remarks ("drops e^x", "i(8 pi/3 - 1)", "Pretend" typo); figures renumbered within 62-100 in reading order (all 39 images kept), new graph uses suffix 79a  
**Skipped:** moving the elementary-function material to other notes (out of batch scope; collected in an end section instead)  
**New graphs:** 1 (Fig. 79a: ML bound g(R) and numerically computed |integral over C_R| for 2<R<=20, both ~1/R) · **New animations:** 0

### N0376

Note: [[Contour integrals and primitives|Contour integrals and primitives]]  
Priority: low · Graph: no · Manim: no

Clear and correct (segment integral $i$, $\oint dz/z=2\pi i$, $\oint\overline z\,dz=8\pi i$ and the ML bound check out).

- [Example] Contrast two paths with the same endpoints for a non-holomorphic integrand: $\int\overline z\,dz$ from $0$ to $1+i$ is $1$ along the straight segment but $1+i$ along $0\to1\to1+i$, which shows concretely why path independence needs a primitive.

### N0377

Note: [[Holomorphic functions and their consequences|Holomorphic functions and their consequences]]  
Priority: low · Graph: yes · Manim: no

Clear survey of the main theorems with correct examples; the theorems are stated without proofs, as announced.

- [Intuition] Add one sentence why Liouville follows from Cauchy's derivative formula ($|f'(a)|\le M/R\to0$ as $R\to\infty$), which makes the strongest-sounding theorem feel natural.
- [Graph] 3D surface of $|z^2+1|$ over the disk $|z|\le2$ (or the square $[-2,2]^2$), showing zeros at $\pm i$, no interior maximum, and the maximum $5$ on the boundary at $z=\pm2$, matching the worked example.

### N0378

Note: [[Complex series and analytic continuation|Complex series and analytic continuation]]  
Priority: low · Graph: yes · Manim: no

Clear and correct (the $1/(1+z^2)$ error $1/80$, the tail bound and both practice answers check out).

- [Graph] 2D plot on $x\in[-1.5,1.5]$ of $1/(1+x^2)$ with Taylor partial sums of degree $2,6,10,20$ (y clipped to $[-1,2]$), showing convergence only on $(-1,1)$ although the real function is smooth everywhere.
- [Example] In "Principle of analytic continuation", write the series at $a=-1$ explicitly, $1/(1-z)=\sum_{n\ge0}(z+1)^n/2^{n+1}$ on $|z+1|<2$, and name a point (e.g. $z=-2$) that it reaches but the series at $0$ does not.

### N0379

Note: [[Conformal maps and harmonic functions|Conformal maps and harmonic functions]]  
Priority: medium · Graph: yes · Manim: yes

Correct and well organized (Möbius disk check, Jacobian form, harmonic conjugate of $x^2-y^2+x$, practice answers check out); the Möbius and Schwarz parts would gain from visuals and an example.

- [Example] For the Möbius map $(z-i)/(z+i)$, add images of specific points ($i\mapsto0$, $0\mapsto-1$, $\infty\mapsto1$, $1\mapsto-i$) so the reader sees how the half-plane boundary wraps onto the unit circle.
- [Graph] 2D plot of the images under $z^2$ of the lines $x=c$ and $y=c$ for $c=0.5,1,1.5$ (parametric curves $(c^2-t^2,2ct)$ and $(t^2-c^2,2ct)$, $t\in[-2,2]$), showing orthogonal families of parabolas; this complements Fig. C.ch14.1.
- [Manim] Animate a square grid in the upper half-plane deforming under $w=(z-i)/(z+i)$ into a grid of circular arcs filling the unit disk, keeping right angles at every crossing.

### N0380

Note: [[Elliptic integrals and Jacobi functions|Elliptic integrals and Jacobi functions]]  
Priority: medium · Graph: yes · Manim: no

Correct and carefully sourced (identities, derivatives, $y''=-(1+k^2)y+2k^2y^3$, periods $4K$, $2iK'$ and the $k\to1$ limits check out), but abstract for its audience; the functions are never plotted or given a physical motivation.

- [Intuition] Motivate with the pendulum: for a pendulum of amplitude $\theta_0$, $\sin(\theta/2)=k\operatorname{sn}(\omega t,k)$ with $k=\sin(\theta_0/2)$ and period $4K(k)/\omega$, which shows why $K$ matters and how it reduces to $2\pi/\omega$ as $k\to0$.
- [Graph] 2D plot of $\operatorname{sn}$, $\operatorname{cn}$, $\operatorname{dn}$ for $k=0.8$ on $u\in[0,4K]$ ($K\approx1.995$), with $\sin u$ for comparison, showing the stretched period $4K$ and that $\operatorname{dn}$ oscillates between $k'=0.6$ and $1$.
- [Example] Give a numeric value of $K$ (e.g. $K(3/5)\approx1.7508$ for the practice modulus, $K(0)=\pi/2$) so the practice problem connects to an actual number.

### N0381

Note: [[Laurent series and residues|Laurent series and residues]]  
Priority: low · Graph: no · Manim: no

Clear and correct (both expansions of $1/[z(1-z)]$, the double-pole residue $-4/9$, the three-annulus check and practice answers verify).

- [Example] Add one essential-singularity residue, e.g. $\operatorname{Res}(z^2e^{1/z},0)=1/6$ from the coefficient of $z^{-1}$ in $z^2\sum z^{-n}/n!$, showing that the derivative formula cannot be used there and the Laurent coefficient is the only route.
- [Intuition] In "Two poles and three annuli", state the rule explicitly: the $z^{-1}$ coefficient of the expansion valid on an annulus equals the sum of the residues inside the inner circle ($0$, $1$ and $1-1=0$ for the three annuli).

### N0382

Note: [[Real integrals by contour methods|Real integrals by contour methods]]  
Priority: low · Graph: yes · Manim: no

Clear and correct (rechecked $\pi$, $\pi/\sqrt2$, $2\pi/3$, the Jordan bound $\pi M_R/a$ and $\pi e^{-ab}/b$, and both practice answers).

- [Intuition] In "Jordan's lemma", say why one must take $e^{iaz}$ instead of $\cos(az)$: $\cos(az)$ grows like $e^{a|\operatorname{Im}z|}/2$ in both half-planes, so the arc estimate fails, while $e^{iaz}$ decays in the upper half-plane.
- [Graph] 2D plot on $\theta\in[0,\pi]$ of $\sin\theta$ and the lower bound $2\theta/\pi$ (mirrored on $[\pi/2,\pi]$), together with $e^{-aR\sin\theta}$ for $aR=1,5,20$, showing how the decay concentrates near the endpoints and gives the $\pi/(aR)$ bound.

### N0383

Note: [[Residues and real integrals by contour deformation|Residues and real integrals by contour deformation]]  
Priority: high · Graph: yes · Manim: yes

The individual computations are correct (rechecked: table residues, $\pi/3$, $\pi/4$, 7(b), 7(c), Laurent regions, $z^2\sin(1/z^2)$), but the note is a page-by-page transcript in which the residue theorem appears four times, the pole-residue formula five times, Laurent's theorem comes after its applications, and many lines only comment on handwriting slips.

- [Correctness] Symbol clash: $b_n$ are the principal-part Laurent coefficients throughout, but in "Removable singularities" the Taylor coefficients of $g=(z-z_0)^2f$ are also called $b_0,b_1,b_2,\ldots$ (so "$f(z_0)=b_2$" collides with the pole-order coefficient $b_2$); likewise $c_n$ is the two-sided Laurent coefficient in (4) but the Taylor coefficient of $H$ in "Computing residues", where "$\operatorname{Res}=c_{m-1}$" then conflicts with (4) ($c_{-1}$ is the residue). Rename the Taylor coefficients, for example $h_k$, and keep one residue notation ($\operatorname{Res}_{z=z_0}f$) instead of mixing in $\operatorname{Res}[f,r_k]$ and $\operatorname{Res}(f;z_k)$.
- [Structure] Reorder as Laurent series (theorem, coefficients, D1/D2/D3 example) -> isolated singularities and their classification (removable/pole/essential with proofs) -> residue and residue theorem (one statement, one proof) -> computing residues (one formula $g^{(m-1)}(z_0)/(m-1)!$ plus the $p/q'$ rule) -> real integrals (rational functions, then indentation/PV); delete the duplicated restatements, the orphan opener "In the preceding example $1/\sin(\pi/z)$" (that example lives in the Taylor note), the fragment "**1.** $(1+z)^3$ has a zero at $z=-1$", and the dangling "Residue at $z_0$" section; move the handwriting-error remarks to one collapsed callout or drop them.
- [Example] Finish the started computations: $\operatorname{Res}_{z=-2i}\sin z/(z^2+4)^2=g'(-2i)=(\sinh2-2\cosh2)/32\approx-0.1218$, and give the final principal value $\operatorname{PV}\int_{-\infty}^{\infty}x/(x^3-8)\,dx=2\pi i\,\frac{-1-i\sqrt3}{12}+\frac{\pi i}{6}=\frac{\pi}{2\sqrt3}\approx0.907$ (checked numerically); also simplify 7(b) to $\pi(e^i-e^{-i})=2\pi i\sin1$ and 7(c) to $-\frac{\pi i}{3}\cosh1$.
- [Intuition] In "Limit around a boundary pole" add one sentence: a full small circle picks up $2\pi i B_0$, a half circle picks up half of it, and the clockwise direction gives the sign, which is why the pole on the axis counts with $\pi i$ in the boxed PV rule.
- [Graph] 2D plot of $x/(x^3-8)$ on $-6\le x\le10$ (y clipped to $[-3,3]$) with the vertical asymptote at $x=2$, shading the symmetric interval $[2-\rho,2+\rho]$ removed in the principal value, to show why the positive and negative spikes cancel.
- [Manim] Animate the contour for the PV example: $[-R,R]$ plus $C_R$ with the indentation $C_\rho$ around $2$, then let $R$ grow and $\rho$ shrink while the arc contributions are displayed tending to $0$ and $-\pi i\operatorname{Res}[f,2]$; a second short scene can shrink the outer contour $C$ onto small circles $C_k$ around the poles for the residue-theorem proof.

**Rewrite applied:** reordered as Laurent series (theorem, forms (1)/(4), examples incl. D1/D2/D3, z^2 sin(1/z^2), e^z/(z+1)^2) -> isolated singularities (classification, boundedness test, infinite-limit test, poles and zeros, p/q theorem) -> residue and one residue theorem with one proof -> computing residues (one H^{(m-1)}/(m-1)! formula with proof and limit form, p/q' rule) -> real integrals (rational, double pole, boundary-pole lemma, principal value); deleted the duplicated restatements, the orphan 1/sin(pi/z) opener (now used as the non-isolated example in the definition), the dangling "(1+z)^3" fragment (now an example of a zero of order 3) and the "Residue at z0" stub, and all handwriting-error remarks; finished Res_{-2i} sin z/(z^2+4)^2 = (sinh 2 - 2 cosh 2)/32 ~ -0.1218, the PV value pi/(2 sqrt 3) ~ 0.907 (checked numerically), 7(b) = 2 pi i sin 1, 7(c) = -(pi i/3) cosh 1; added the half-circle intuition sentence and a boxed principal-value rule; figures renumbered within 135-147 in reading order (all 13 images kept), new figures use suffixes 145a/147a  
**Skipped:** second animation (shrinking C onto small circles C_k), because the Cauchy note already animates contour deformation  
**New graphs:** 1 (Fig. 145a: x/(x^3-8) on -6<=x<=10, clipped to |y|<=3, asymptote x=2 and the removed interval [2-rho, 2+rho] shaded) · **New animations:** 1 (Fig. 147a: indented PV contour with R growing and rho shrinking; numerically computed arc integrals tend to 0 and -pi i/6)

### N0384

Note: [[Taylor expansions and Laurent annuli|Taylor expansions and Laurent annuli]]  
Priority: high · Graph: yes · Manim: no

The mathematics is correct (rechecked Examples 1-3, the Taylor remainder bound, the $z_0=3$ expansion and all three regions of $-1/((z-1)(z-2))$), but the note mixes sequence limits, Liouville, a worksheet, and two copies of Laurent's theorem, and the D1/D2/D3 example is interrupted by unrelated material.

- [Correctness] In "Region $D_2$" the sentence "combine it with the inverse-power expansion from \[\[#Region $D_1$|the section on Region $D_1$\]\]" points to the wrong place: Region $D_1$ contains only nonnegative-power expansions; the inverse-power expansion of $1/(z-1)$ is the display immediately above in Region $D_2$, so drop the link or say "with the expansion of $1/(z-1)$ above".
- [Structure] Merge the two Laurent-theorem statements ("Laurent's theorem" and "Laurent series"/"Laurent coefficients"), and move "Expansion about $z_0=3$" and the repeated $1/(1-z)$ coefficient paragraph out from between Region $D_2$ and Region $D_3$ so the three regions form one continuous worked example; the Liouville/FTA/mean-value bullets, the worksheet, and the sequences section do not match the title and fit better in a sequences-and-series or Cauchy-formula note.
- [Structure] Remove the placeholder "**2.** The line for $z^k-z_0^k$ ends after the equals sign." and the many handwriting-correction remarks (boxed $n\to0$, unclear denominator, reversed kernel, dropped minus) or collect them in one collapsed callout.
- [Example] Worksheet 3 stops after expanding the product; finish it in one line: $\cos(\cos\theta)\cosh(\sin\theta)=\operatorname{Re}\cos(e^{i\theta})$, so the mean value theorem gives $\int_0^{2\pi}\ldots\,d\theta=2\pi\cos0=2\pi$; also state the contour for 1(b) (for example $|z|=2$, inside which $\tan(z/2)$ is analytic since its poles are at $\pm\pi,\pm3\pi,\ldots$).
- [Intuition] Under "Remarks" add one sentence tying the rule to the examples: the series about $z_0$ converges up to the nearest singularity, which is why $1/(1-z)$ has radius $1$ about $0$ and radius $2$ about $3$, and why $-1/((z-1)(z-2))$ needs three different series about $0$.
- [Graph] 2D plot on $-1\le x\le 6$ of $1/(1-x)$ together with Taylor partial sums $N=2,5,10$ about $0$ and about $3$ (y clipped to $[-4,4]$), showing convergence on $(-1,1)$ and $(1,5)$ and divergence beyond the distance to the pole at $1$.

**Rewrite applied:** regrouped the note into five numbered parts (sequences and series; power series; Taylor series; consequences of the Cauchy formula; Laurent series) with a short roadmap intro and links to \[\[Cauchy theorems and integral formulas\]\] and \[\[Laurent series and residues\]\]; merged the two Laurent-theorem statements and the two coefficient statements into one section (both figures kept); merged the duplicate Taylor statement into the proof section; moved the 1/(1-z) coefficient paragraph and the expansion about z0=3 into the Taylor section, so Regions D1, D2, D3 now form one continuous worked example, followed by a summary table of the three series; moved Example 3 and the exterior 1/(1-z) series into the Laurent section; collected all handwriting-correction remarks and the placeholder worksheet problem 2 into one collapsed note callout; finished worksheet 3 via Re cos(e^{iθ}) and the mean value theorem (=2π, checked numerically); stated the contour |z|=2 for 1(b) with the pole locations of tan(z/2); added the intuition sentence under Remarks (radius 1 about 0, radius 2 about 3, three regions for -1/((z-1)(z-2))); added short proof-strategy sentences, radius explanations for Examples 1 and 3, explicit closed form in D2, large-|z| check in D3; updated TLDR; renumbered image captions Fig. 120-134 to follow the new order (no image removed). All three regional series rechecked numerically.  
**Skipped:** moving the sequences section, the Liouville/FTA/mean-value bullets and the worksheet into other notes - the brief allows editing only this note and forbids deleting content, so they stay here, grouped under their own headings instead.  
**New graphs:** 1 (Fig. 129a: 1/(1-x) with Taylor partial sums N=2,5,10 about 0 and about 3, convergence intervals marked; numbered 129a because the next note in the folder starts at Fig. 135; render-checked in headless Edge with the graphcheck page) · **New animations:** 0

### N0385

Note: [[Theta and Weierstrass functions|Theta and Weierstrass functions]]  
Priority: medium · Graph: yes · Manim: no

Correct and consistent with DLMF (rechecked $\vartheta_3(0\mid i)\approx1.0864348$, the quasiperiod factor, the sn quotient and $a=g_2/20$, $b=g_3/28$), but compressed for a reader new to the topic.

- [Example] Make the quasiperiodicity calculation explicit: substitute $v+\pi\tau$, use $e^{i\pi\tau n^2+2in\pi\tau}=q^{-1}e^{i\pi\tau(n+1)^2}$ and shift $n\to n-1$; the note currently only asserts the result.
- [Graph] 2D plot of $\vartheta_1,\dots,\vartheta_4(v\mid i)$ for real $v\in[0,2\pi]$ ($q=e^{-\pi}$), showing that $\vartheta_3,\vartheta_4\approx1\pm2q\cos2v$ are nearly constant and $\vartheta_1,\vartheta_2\approx2q^{1/4}\sin v,\,2q^{1/4}\cos v$ (amplitude $\approx0.91$) are nearly pure sinusoids, i.e. how fast the series converge.
- [Intuition] Add one sentence on why the subtraction $-1/\omega^2$ is needed: $\sum|\omega|^{-2}$ diverges like a harmonic sum over a 2D lattice, while the corrected terms behave like $|\omega|^{-3}$.

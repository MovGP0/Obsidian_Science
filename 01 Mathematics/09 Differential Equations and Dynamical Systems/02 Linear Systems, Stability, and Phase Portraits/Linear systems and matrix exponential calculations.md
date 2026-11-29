---
title: "Linear systems and matrix exponential calculations"
---

> [!TLDR]
> A linear system $\mathbf x'=A\mathbf x+\mathbf F(t)$ with constant $A$ has the solution $e^{At}\mathbf x_0$ plus a variation-of-constants integral. Compute $e^{At}$ by diagonalization when $A$ has enough eigenvectors, or by a finite series when $A-\lambda I$ is nilpotent.

A scalar equation $x'=ax$ has the solution $x=e^{at}x_0$. This note shows that the same formula works for a system $\mathbf x'=A\mathbf x$ when the number $a$ is replaced by a matrix $A$ and the exponential is defined by its power series. The main practical problem is then to compute $e^{At}$. Eigenvectors solve this problem, because in an eigenvector basis the system separates into independent scalar equations.

## Linear systems in matrix form

**Example 1.** The system $x'=2x-3y+t$, $y'=x+2y+e^t$ (see [[Higher-order equations and initial-value data]]) is linear. Write $\mathbf x=(x_1,\ldots,x_n)^{\mathsf T}$, $A(t)=(a_{ij}(t))_{i,j=1}^n$, and $\mathbf F=(f_1,\ldots,f_n)^{\mathsf T}$. Solving the $n$ component equations is equivalent to solving

$$
\mathbf x'=A(t)\mathbf x+\mathbf F(t). \tag{III}
$$

For Example 1, $A=\begin{pmatrix}2&-3\\1&2\end{pmatrix}$, $\mathbf x=(x,y)^{\mathsf T}$, and $\mathbf F=(t,e^t)^{\mathsf T}$. When $\mathbf F(t)=0$, the system is homogeneous.

**Example 2.** The system $x'=2x^2-3y+t$, $y'=x+2y+\cos y$ is nonlinear, because of $x^2$ and $\cos y$. Linearity requires that the unknowns enter only to the first power in linear combinations. The coefficients and the forcing can depend nonlinearly on the independent variable $t$.

**Example 3.** The third-order equation $y'''+2y''+3y'+4y=0$ has auxiliary polynomial $\lambda^3+2\lambda^2+3\lambda+4$. It can also be written as a first-order system. Set $x_1=y$, $x_2=y'$, and $x_3=y''$; in general the last state is $x_n=y^{(n-1)}$. Then $x_1'=x_2$, $x_2'=x_3$, and the equation gives $x_3'$:

$$
\mathbf x'=\begin{pmatrix}x_2\\x_3\\-4x_1-3x_2-2x_3\end{pmatrix}
=\begin{pmatrix}0&1&0\\0&0&1\\-4&-3&-2\end{pmatrix}\mathbf x.
$$

The coefficients of the equation appear, with reversed sign, in the last row of this "companion" matrix. In the same way, an equation such as $y^{(10)}+2y-t=0$ becomes a system $\mathbf x'=A\mathbf x+\mathbf F(t)$ with ten components.

Solving a scalar equation of order $n$ is thus equivalent to solving a first-order system with $n$ state components and an initial vector $\mathbf x(t_0)=\mathbf x_0$. If $A(t)$ and $\mathbf F(t)$ are continuous on an interval $I$ that contains $t_0$, the IVP $\mathbf x'=A(t)\mathbf x+\mathbf F(t)$, $\mathbf x(t_0)=\mathbf x_0$, has a unique vector solution on all of $I$.

## Fundamental sets and the Wronskian

For a homogeneous system of $n$ equations, a fundamental set on $I$ consists of $n$ linearly independent solution vectors $\mathbf X_1,\ldots,\mathbf X_n$. Write the components of column $j$ as $x_{1j}(t),\ldots,x_{nj}(t)$. The general solution is

$$
\mathbf x=c_1\mathbf X_1+c_2\mathbf X_2+\cdots+c_n\mathbf X_n.
$$

To test independence, put the $n$ solution vectors as the columns of a square matrix. The Wronskian is

$$
W(\mathbf X_1,\ldots,\mathbf X_n)=\det[\mathbf X_1\ \cdots\ \mathbf X_n].
$$

Its entries are the components themselves, so this determinant needs no differentiation. A nonzero determinant at one point gives linear independence. For solutions of the same continuous linear system, the converse also holds: independent solutions have a Wronskian that is nonzero at every point. Abel's formula shows why: $W(t)=W(t_0)\exp\int_{t_0}^t\operatorname{tr}A(s)\,ds$, and the exponential is never zero.

### Section 8.1, exercise 14

Verify that

$$
A=\begin{pmatrix}2&1\\-1&0\end{pmatrix},\qquad
\mathbf x=\begin{pmatrix}1\\3\end{pmatrix}e^t+\begin{pmatrix}4\\-4\end{pmatrix}te^t
$$

give $\mathbf x'=A\mathbf x$. Differentiation yields

$$
\mathbf x'
=\begin{pmatrix}1\\3\end{pmatrix}e^t+\begin{pmatrix}4\\-4\end{pmatrix}(1+t)e^t
=\begin{pmatrix}5+4t\\-1-4t\end{pmatrix}e^t.
$$

Multiplying each constant vector by $A$ gives $(5,-1)^{\mathsf T}$ and $(4,-4)^{\mathsf T}$, respectively. So $A\mathbf x=\bigl((5,-1)^{\mathsf T}+(4,-4)^{\mathsf T}t\bigr)e^t$, which equals the derivative.

### Section 8.1, exercise 25

Prove that the general solution of $\mathbf x'=A\mathbf x$ on $\mathbb R$ for $A=\begin{pmatrix}0&6&0\\1&0&1\\1&1&0\end{pmatrix}$ is

$$
\mathbf x=c_1\begin{pmatrix}6\\-1\\-5\end{pmatrix}e^{-t}
+c_2\begin{pmatrix}-3\\1\\1\end{pmatrix}e^{-2t}
+c_3\begin{pmatrix}2\\1\\1\end{pmatrix}e^{3t}.
$$

Each term is a solution, because each constant vector is an eigenvector of $A$ with the eigenvalue in the exponent. For example, $A(6,-1,-5)^{\mathsf T}=(-6,1,5)^{\mathsf T}=-(6,-1,-5)^{\mathsf T}$, and $A(2,1,1)^{\mathsf T}=(6,3,3)^{\mathsf T}=3(2,1,1)^{\mathsf T}$. Then $\frac{d}{dt}(\mathbf ve^{\lambda t})=\lambda\mathbf ve^{\lambda t}=A\mathbf ve^{\lambda t}$.

For independence, evaluate the Wronskian at $t=0$ and expand along the first row:

$$
W(0)=\begin{vmatrix}6&-3&2\\-1&1&1\\-5&1&1\end{vmatrix}
=6(1-1)+3(-1+5)+2(-1+5)=20.
$$

Since $\operatorname{tr}A=0$, Abel's formula gives $W(t)=20$ for all $t$. (Directly: $W(t)=e^{-t}e^{-2t}e^{3t}\,W(0)=W(0)$.) The three solutions are independent on $\mathbb R$, so they form a fundamental set and the displayed sum is the general solution.

## The matrix exponential

For $y'=ay$ with $y(t_0)=y_0$, the solution is $y_0e^{a(t-t_0)}$. Is $\mathbf x=e^{At}\mathbf x_0$ similarly a solution of $\mathbf x'=A\mathbf x$? First, $e^{At}$ must be defined. Extend the scalar power series to an $n\times n$ matrix $A$, with $A^0=I_n$, $A^2=AA$, and $A^k=AA^{k-1}$:

$$
e^A=\sum_{k=0}^\infty\frac{A^k}{k!},\qquad
e^{At}=I_n+At+\frac{A^2t^2}{2!}+\frac{A^3t^3}{3!}+\cdots
=\sum_{k=0}^\infty\frac{t^kA^k}{k!}.
$$

The series converges for every square matrix. Termwise differentiation gives

$$
\frac{d}{dt}e^{At}=\sum_{k=1}^\infty\frac{A^k t^{k-1}}{(k-1)!}=Ae^{At}.
$$

So the matrix $X(t)=e^{At}$ solves $X'=AX$ with $X(0)=I$, and each of its columns solves the homogeneous system. The main properties are:

1. $e^{A0}=I$.
2. $\frac{d}{dt}e^{At}=Ae^{At}$.
3. The initial-value problem $\mathbf{x}'=A\mathbf{x}$, $\mathbf{x}(t_0)=\mathbf{x}_0$ has the solution $\mathbf{x}(t)=e^{(t-t_0)A}\mathbf{x}_0$.
4. If $A=\operatorname{diag}(a_1,a_2,\ldots,a_n)$, then $e^{At}=\operatorname{diag}(e^{a_1t},e^{a_2t},\ldots,e^{a_nt})$. For example, $\operatorname{diag}(-3,5)$ gives $\operatorname{diag}(e^{-3t},e^{5t})$.

The order of multiplication matters. The column vector belongs on the right, and even for square matrices of the same size, $AB$ need not equal $BA$. For this reason $e^{A+B}=e^Ae^B$ holds in general only when $AB=BA$.

**Example 4 (diagonal matrix).** For $x'=x$, $y'=2y$ with $x(0)=1$ and $y(0)=2$, take

$$
\mathbf{x}'=A\mathbf{x},\qquad
A=\begin{bmatrix}1&0\\0&2\end{bmatrix},\qquad
\mathbf{x}(0)=\begin{bmatrix}1\\2\end{bmatrix}.
$$

The matrix powers stay diagonal. For instance, $A^2t^2=\operatorname{diag}(t^2,4t^2)$, and the exponential series becomes

$$
e^{At}
=I+At+\frac{A^2t^2}{2!}+\cdots
=\begin{bmatrix}
1+t+\frac{t^2}{2!}+\cdots&0\\
0&1+2t+\frac{(2t)^2}{2!}+\cdots
\end{bmatrix}
=\begin{bmatrix}e^t&0\\0&e^{2t}\end{bmatrix}.
$$

Thus $\mathbf{x}(t)=e^{At}\mathbf{x}(0)$ gives $x(t)=e^t$ and $y(t)=2e^{2t}$. The equations are not coupled, so this is no surprise. The next section reduces coupled systems to this case.

## Diagonalization

### Eigenvalues and eigenvectors

Think of a matrix as a transformation from an input vector $\mathbf r$ to an output $\mathbf R=A\mathbf r$. A nonzero $\mathbf r$ is an eigenvector if $\mathbf R=\lambda\mathbf r$ for some scalar $\lambda$: the matrix only stretches it.

For $A=\begin{pmatrix}5&-2\\-2&2\end{pmatrix}$, the component equations for $A(x,y)^{\mathsf T}=\lambda(x,y)^{\mathsf T}$ are $(5-\lambda)x-2y=0$ and $-2x+(2-\lambda)y=0$. A nonzero solution requires the secular determinant to vanish,

$$
\begin{vmatrix}5-\lambda&-2\\-2&2-\lambda\end{vmatrix}
=(5-\lambda)(2-\lambda)-4
=\lambda^2-7\lambda+6=(\lambda-1)(\lambda-6)=0.
$$

For $\lambda=1$, substitution gives $4x-2y=0$, so $y=2x$. For $\lambda=6$, it gives $-x-2y=0$, so $y=-x/2$.

### Similarity

A square matrix $A$ is **diagonalizable** if it is similar to a diagonal matrix. Two square matrices $A$ and $B$ are **similar** if there is an invertible matrix $T$ such that $B=T^{-1}AT$. Multiplying on the left by $T$ gives $TB=AT$. Multiplying on the right by $T^{-1}$ then gives $A=TBT^{-1}$, so similarity is symmetric.

Similar matrices have the same characteristic polynomial and therefore the same eigenvalues: $\det(B-\lambda I)=\det\bigl(T^{-1}(A-\lambda I)T\bigr)=\det(A-\lambda I)$. With the convention $p_A(\lambda)=\det(A-\lambda I)$, a short example is

$$
p_A(\lambda)=
\begin{vmatrix}1-\lambda&2\\3&4-\lambda\end{vmatrix}
=(1-\lambda)(4-\lambda)-6.
$$

If $B=T^{-1}AT$ is diagonal, its diagonal entries are the eigenvalues of $A$. The problem is to find $T$ so that

$$
T^{-1}AT=D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n),
$$

or equivalently $AT=TD$.

### Finding the change of basis

Write $T=[\mathbf{v}_1\ \mathbf{v}_2\ \cdots\ \mathbf{v}_n]$, where each $\mathbf{v}_i$ is a column. The equation $AT=TD$ reads

$$
[A\mathbf{v}_1\ A\mathbf{v}_2\ \cdots\ A\mathbf{v}_n]
=[\lambda_1\mathbf{v}_1\ \lambda_2\mathbf{v}_2\ \cdots\ \lambda_n\mathbf{v}_n].
$$

Thus $A\mathbf{v}_i=\lambda_i\mathbf{v}_i$ for each $i$. The columns are eigenvectors, and $T$ is invertible exactly when these columns are linearly independent.

1. Find the eigenvalues of $A$.
2. Find $n$ linearly independent eigenvectors $\mathbf{v}_1,\ldots,\mathbf{v}_n$, if they exist. They exist if the $n$ eigenvalues are distinct, but this condition is only sufficient.
3. Use the eigenvectors as the columns of $T$. The diagonal entries of $D=T^{-1}AT$ are the corresponding eigenvalues in the same order.

Since $A=TDT^{-1}$, every power is $A^k=TDT^{-1}TDT^{-1}\cdots=TD^kT^{-1}$, because the inner factors $T^{-1}T$ cancel. Apply this to each term of the series:

$$
e^{At}=Te^{Dt}T^{-1}
=T\operatorname{diag}(e^{\lambda_1t},\ldots,e^{\lambda_nt})T^{-1}.
$$

**Why this decouples the system.** Write $\mathbf{x}=T\mathbf{y}$, so $\mathbf y$ holds the coordinates of $\mathbf x$ in the eigenvector basis. Then $T\mathbf y'=AT\mathbf y$, so $\mathbf{y}'=T^{-1}AT\mathbf y=D\mathbf{y}$. The coupled equations $x_i'=\sum_{j}a_{ij}x_j$ become independent scalar equations $y_i'=\lambda_iy_i$, with solutions $y_i=y_i(0)e^{\lambda_it}$.

### Example 5: solving a coupled system

Consider $x'=4x-2y$, $y'=x+y$ with $x(0)=1$, $y(0)=2$:

$$
\mathbf{x}'=A\mathbf{x},\qquad
A=\begin{bmatrix}4&-2\\1&1\end{bmatrix},\qquad
\mathbf{x}(0)=\begin{bmatrix}1\\2\end{bmatrix}.
$$

**Eigenvalues.** The determinant condition for $(A-\lambda I)\mathbf v=\mathbf 0$ is

$$
\begin{vmatrix}4-\lambda&-2\\1&1-\lambda\end{vmatrix}
=(4-\lambda)(1-\lambda)+2
=\lambda^2-5\lambda+6=(\lambda-2)(\lambda-3)=0.
$$

The eigenvalues are $\lambda_1=2$ and $\lambda_2=3$. They are distinct, so $A$ is diagonalizable.

**Eigenvectors.** For $\lambda_1=2$, the first row gives $2x-2y=0$, so $\mathbf{v}_1=(1,1)^{\mathsf T}$. For $\lambda_2=3$, it gives $x-2y=0$, so $\mathbf{v}_2=(2,1)^{\mathsf T}$. Check: $A\mathbf v_1=(2,2)^{\mathsf T}=2\mathbf v_1$ and $A\mathbf v_2=(6,3)^{\mathsf T}=3\mathbf v_2$.

**Inverse of $T$.** For a $2\times2$ matrix, $T^{-1}=\operatorname{adj}T/\det T$, where the adjugate swaps the diagonal entries and changes the sign of the off-diagonal entries. Here $\det T=1-2=-1$ and

$$
T=\begin{bmatrix}1&2\\1&1\end{bmatrix},\qquad
\operatorname{adj}T=\begin{bmatrix}1&-2\\-1&1\end{bmatrix},\qquad
T^{-1}=\begin{bmatrix}-1&2\\1&-1\end{bmatrix}.
$$

**Exponential and solution.** With $D=\operatorname{diag}(2,3)$,

$$
e^{At}
=\begin{bmatrix}1&2\\1&1\end{bmatrix}
\begin{bmatrix}e^{2t}&0\\0&e^{3t}\end{bmatrix}
\begin{bmatrix}-1&2\\1&-1\end{bmatrix}.
$$

Apply the factors to $\mathbf x(0)$ from right to left. First $T^{-1}\mathbf x(0)=(3,-1)^{\mathsf T}$: these are the coordinates of $(1,2)$ in the eigenvector basis, $(1,2)^{\mathsf T}=3\mathbf v_1-\mathbf v_2$. Each coordinate then grows with its own exponential, and $T$ converts back:

$$
\mathbf{x}(t)=3e^{2t}\mathbf v_1-e^{3t}\mathbf v_2=
\begin{bmatrix}3e^{2t}-2e^{3t}\\3e^{2t}-e^{3t}\end{bmatrix}.
$$

At $t=0$ this gives $(1,2)$, as required.

If the eigenvalues are ordered as $\lambda_1=3$, $\lambda_2=2$, then $D=\operatorname{diag}(3,2)$ and $T=\begin{bmatrix}2&1\\1&1\end{bmatrix}$. The column order in $T$ must match the order in $D$. The same factorization also gives powers quickly: $A^{10}=TD^{10}T^{-1}$ with $D^{10}=\operatorname{diag}(2^{10},3^{10})$.

```graph
bounds: [-3.3, 3.3, 3.3, -3.3]
height: 560
width: 560
drag: false
showNavigation: false
keepAspectRatio: true
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: line, def: [[-3, -3], [3, 3]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: line, def: [[-3.3, -1.65], [3.3, 1.65]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [f:1*exp(2*x)+0.8*exp(3*x), f:1*exp(2*x)+0.4*exp(3*x), -8, 0.33], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.518, 1.194], [1.663, 1.300]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:1*exp(2*x)+-0.8*exp(3*x), f:1*exp(2*x)+-0.4*exp(3*x), -8, 0.81], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.683, 0.886], [-1.862, 0.867]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-1*exp(2*x)+0.8*exp(3*x), f:-1*exp(2*x)+0.4*exp(3*x), -8, 0.81], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.683, -0.886], [1.862, -0.867]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-1*exp(2*x)+-0.8*exp(3*x), f:-1*exp(2*x)+-0.4*exp(3*x), -8, 0.33], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.518, -1.194], [-1.663, -1.300]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:1*exp(2*x)+0.16*exp(3*x), f:1*exp(2*x)+0.08*exp(3*x), -8, 0.57], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.407, 1.302], [1.541, 1.422]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-1*exp(2*x)+-0.16*exp(3*x), f:-1*exp(2*x)+-0.08*exp(3*x), -8, 0.57], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.407, -1.302], [-1.541, -1.422]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:1*exp(2*x)+-3*exp(3*x), f:1*exp(2*x)+-1.5*exp(3*x), -8, 0.21], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.865, -0.452], [-2.034, -0.512]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-1*exp(2*x)+3*exp(3*x), f:-1*exp(2*x)+1.5*exp(3*x), -8, 0.21], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.865, 0.452], [2.034, 0.512]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:0.15*exp(2*x)+2*exp(3*x), f:0.15*exp(2*x)+1*exp(3*x), -8, 0.22], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.701, 0.914], [1.860, 0.998]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-0.15*exp(2*x)+-2*exp(3*x), f:-0.15*exp(2*x)+-1*exp(3*x), -8, 0.22], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.701, -0.914], [-1.860, -0.998]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:0.15*exp(2*x)+-2*exp(3*x), f:0.15*exp(2*x)+-1*exp(3*x), -8, 0.26], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-1.739, -0.798], [-1.902, -0.875]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:-0.15*exp(2*x)+2*exp(3*x), f:-0.15*exp(2*x)+1*exp(3*x), -8, 0.26], att: {strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[1.739, 0.798], [1.902, 0.875]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 6}, strokeColor: '#7a8ca3', strokeWidth: 1.5, fixed: true}},
  {type: curve, def: [f:3*exp(2*x)-2*exp(3*x), f:3*exp(2*x)-exp(3*x), -8, 0.7], att: {strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0.573, 0.738], [0.678, 0.909]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: line, def: [[0.831, 2.653], [0.727, 2.824]], att: {straightFirst: false, straightLast: false, lastArrow: {type: 2, size: 7}, strokeColor: '#d1495b', strokeWidth: 3, fixed: true}},
  {type: point, def: [1, 2], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#222222', strokeColor: '#222222'}},
  {type: text, def: [1.12, 2.0, '(1, 2)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#d1495b'}},
  {type: line, def: [[0.9, -2.3], [1.4, -2.3]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [1.5, -2.3, 'y = x (λ = 2)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: line, def: [[0.9, -2.75], [1.4, -2.75]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#2a9d8f', strokeWidth: 2.5, fixed: true}},
  {type: text, def: [1.5, -2.75, 'y = x/2 (λ = 3)'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', strokeColor: '#2a9d8f'}},
  {type: text, def: [3.15, -0.2, 'x'], att: {fixed: true, fontSize: 17, anchorX: 'middle', anchorY: 'top'}},
  {type: text, def: [0.12, 3.1, 'y'], att: {fixed: true, fontSize: 17, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 1** Phase portrait of $x'=4x-2y$, $y'=x+y$. Both eigenvalues are positive, so the origin is an unstable node and all trajectories move away from it. The dashed lines are the eigenlines $y=x$ ($\lambda=2$) and $y=x/2$ ($\lambda=3$). The red curve is the solution through $(1,2)$.

Read the portrait with the formula $\mathbf x=c_1e^{2t}\mathbf v_1+c_2e^{3t}\mathbf v_2$. Near the origin ($t\to-\infty$) the slower term $e^{2t}$ is larger, so trajectories leave the origin tangent to $y=x$. Far from the origin the faster term $e^{3t}$ wins, so trajectories turn parallel to $y=x/2$. The red solution has $c_2=-1<0$, so it finally moves toward the lower left.

## Repeated eigenvalue

An $n\times n$ matrix $A$ is diagonalizable when it has $n$ linearly independent eigenvectors. With a repeated eigenvalue this can fail.

**Example 6.** Consider $A=\begin{bmatrix}4&1\\-1&2\end{bmatrix}$. The characteristic equation is

$$
\begin{vmatrix}4-\lambda&1\\-1&2-\lambda\end{vmatrix}
=(4-\lambda)(2-\lambda)+1
=\lambda^2-6\lambda+9
=(\lambda-3)^2=0.
$$

The two eigenvalues coincide at $\lambda=3$. The matrix cannot be diagonalized. A diagonal matrix with both entries equal to $3$ would be $3I$, and any matrix similar to $3I$ is $T(3I)T^{-1}=3I$, but $A\ne3I$.

The exponential still exists and is easy to compute. Write $A=3I+N$ with

$$
N=A-3I=\begin{bmatrix}1&1\\-1&-1\end{bmatrix},\qquad
N^2=\begin{bmatrix}0&0\\0&0\end{bmatrix}.
$$

The matrices $3I$ and $N$ commute, so $e^{At}=e^{3t}e^{Nt}$. The series for $e^{Nt}$ stops after two terms because $N^2=0$:

$$
e^{At}=e^{3t}\bigl(I+tN\bigr)
=e^{3t}\begin{bmatrix}1+t&t\\-t&1-t\end{bmatrix}.
$$

The factor $t$ in front of $e^{3t}$ is the matrix version of the solution $te^{\lambda t}$ for a repeated root of a scalar equation. Exercise 14 above shows a solution of exactly this form $(\mathbf a+\mathbf bt)e^{t}$.

## Variation of constants

For a constant matrix $A$, the nonhomogeneous initial-value problem $\mathbf{x}'=A\mathbf{x}+\mathbf{F}(t)$ with $\mathbf{x}(t_0)=\mathbf{x}_0$ has the solution

$$
\mathbf{x}(t)=e^{A(t-t_0)}\mathbf{x}_0
+\int_{t_0}^t e^{A(t-s)}\mathbf{F}(s)\,ds.
$$

This is the **variation of constants** or **variation of parameters** formula. To derive it, multiply the equation by $e^{-At}$: $(e^{-At}\mathbf x)'=e^{-At}\mathbf F$. Integrate from $t_0$ to $t$ and multiply by $e^{At}$. The first term is the free response to the initial state. The integral adds the response to the forcing at each earlier time $s$, carried forward by $e^{A(t-s)}$. This is the same structure "homogeneous plus particular" as for scalar equations. For example, $(D^2+5D+4)y=\cos 2x$ has $y=Ae^{-x}+Be^{-4x}+\frac{1}{10}\sin 2x$.

**Example 7.** Let $A=\operatorname{diag}(1,2)$, $\mathbf{F}(t)=(t,e^{4t})^{\mathsf T}$, and $\mathbf{x}(0)=(1,2)^{\mathsf T}$. With $e^{At}$ from Example 4,

$$
\begin{aligned}
\mathbf{x}(t)
&=\begin{bmatrix}e^t&0\\0&e^{2t}\end{bmatrix}
\begin{bmatrix}1\\2\end{bmatrix}
+\int_0^t
\begin{bmatrix}e^{t-s}&0\\0&e^{2(t-s)}\end{bmatrix}
\begin{bmatrix}s\\e^{4s}\end{bmatrix}\,ds\\
&=\begin{bmatrix}e^t\\2e^{2t}\end{bmatrix}
+\int_0^t \begin{bmatrix}se^{t-s}\\e^{2t+2s}\end{bmatrix}\,ds\\
&=\begin{bmatrix}
2e^t-t-1\\
2e^{2t}+\frac{1}{2}(e^{4t}-e^{2t})
\end{bmatrix}.
\end{aligned}
$$

The first entry uses integration by parts, $\int_0^t se^{t-s}\,ds=e^t\bigl[-(s+1)e^{-s}\bigr]_0^t=e^t-t-1$. The second uses $\int_0^te^{2t+2s}\,ds=\frac12e^{2t}(e^{2t}-1)$.

## Related notes

- Scalar forcing methods (undetermined coefficients, variation of parameters): [[Power-series solutions and forcing methods]].
- Laplace transform: [[Laplace Transform Example]].
- Classification of equilibria of 2D systems and nonlinear systems: [[Linearization, phase portraits, and nonlinear maps]].

## Source

Kyle Kabasares, *Intermediate Ordinary Differential Equations (Math 125, UC Merced 2016)*.

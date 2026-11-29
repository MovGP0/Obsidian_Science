---
title: "Linear programming and gradient-search problems"
---

> [!TLDR]
> A linear program has a convex feasible polygon, and its optimum is at a corner; the simplex method moves from corner to corner until no move improves the objective. For smooth nonlinear objectives, gradient steps, line searches, and Newton's method search for the optimum instead.

## Worked lecture material

The lecture compares two kinds of search. A gradient search follows the local slope of a smooth objective. A vertex search (the simplex method) uses the fact that a linear objective has its optimum at a corner of the feasible region. Convexity connects the two: on a convex domain, local searches cannot be trapped by the shape of the domain.

##### Gradient ascent and the projected gradient

The gradient-ascent iteration is $\vec P_{n+1}=\vec P_n+h\nabla f(\vec P_n)$. For sufficiently small $h>0$ and a nonzero gradient, the step increases $f$. The iteration moves toward a maximum. Very small steps make progress slow.

For a restricted domain $D$, the iteration can reach the boundary. Then follow the projection of the gradient onto the boundary. If $\hat n$ is a unit normal and $\vec u$ is the tangential component, then

$$
\vec u+(\nabla f\cdot\hat n)\hat n=\nabla f,
\qquad
\vec P_{n+1}=\vec P_n+h\vec u.
$$

![[Kyle Kabasares - Mathematical Modeling - Gradient projection onto the boundary.png|**Fig. 86** The gradient splits into a tangential component along the boundary and a component along the normal.]]

Stop the boundary iteration when $\nabla f$ is parallel to $\hat n$ or when it reaches a corner. If $\nabla f$ is parallel to $\hat n$, the tangential component is zero, so the point is a stationary candidate along the smooth boundary. At a corner, check the feasible directions on the adjacent sides.

To maximize $f(\vec x)$ numerically, start at a point in the domain and calculate the gradient again after each step.

![[Kyle Kabasares - Mathematical Modeling - Successive gradient ascent directions.png|**Fig. 87** The two arrows show the gradients at successive points.]]

![[Kyle Kabasares - Mathematical Modeling - Box shaped domain sketch.png|**Fig. 88** A box-shaped domain with a path drawn near one face.]]

##### Convex domains

A nonconvex domain can prevent a gradient path from reaching the global maximum from some starting points.

![[Kyle Kabasares - Mathematical Modeling - Gradient ascent in a nonconvex domain.png|**Fig. 89** The asterisk marks the global maximum in the sketch. The gradient steps from the left approach a different part of the boundary.]]

There are two remedies. Try several starting points; it is not clear in advance how many are necessary. Or, when possible, formulate the problem with a convex domain.

A domain in $\mathbb R^n$ is convex if the straight line segment joining any two points of the domain lies entirely in it. In symbols, a domain $D$ is convex if every pair $\vec x,\vec y\in D$ satisfies

$$
\vec r(\lambda)=\lambda\vec x+(1-\lambda)\vec y\in D
\qquad\text{for all }\lambda\in[0,1].
$$

The segment is parametrized from $\vec r(0)=\vec y$ to $\vec r(1)=\vec x$.

![[Kyle Kabasares - Mathematical Modeling - Segment joining two points.png|**Fig. 90** The straight segment $\vec r(\lambda)$ joins $\vec y$ and $\vec x$.]]

**Example.** Is the closed unit disk $D=\{(x,y):x^2+y^2\le1\}$ convex? Take $P_1=(x_1,y_1)$ and $P_2=(x_2,y_2)$ in $D$, so $x_i^2+y_i^2\le1$ for $i=1,2$.

![[Kyle Kabasares - Mathematical Modeling - Two points in the closed unit disk.png|**Fig. 91** Two points are marked in the disk. The question is whether their entire connecting segment lies inside it.]]

The segment is

$$
\vec r(\lambda)=\lambda P_1+(1-\lambda)P_2
=\begin{pmatrix}\lambda x_1+(1-\lambda)x_2\\
\lambda y_1+(1-\lambda)y_2\end{pmatrix}.
$$

To check whether $\vec r(\lambda)\in D$, expand the sum of the squares of its components.

$$
\begin{aligned}
\|\vec r(\lambda)\|^2
&=\bigl(\lambda x_1+(1-\lambda)x_2\bigr)^2+
\bigl(\lambda y_1+(1-\lambda)y_2\bigr)^2\\
&=\lambda^2(x_1^2+y_1^2)+(1-\lambda)^2(x_2^2+y_2^2)
+2\lambda(1-\lambda)(x_1x_2+y_1y_2).
\end{aligned}
$$

The last term contains the dot product $x_1x_2+y_1y_2=P_1\cdot P_2$. For nonzero vectors this is $\|P_1\|\|P_2\|\cos\theta$, where $\theta$ is the angle between them. The Cauchy–Schwarz inequality gives $P_1\cdot P_2\le\|P_1\|\|P_2\|\le1$, also when the dot product is negative. With $2\lambda(1-\lambda)\ge0$,

$$
\|\vec r(\lambda)\|^2
\le\lambda^2+(1-\lambda)^2+2\lambda(1-\lambda)
=\bigl(\lambda+(1-\lambda)\bigr)^2=1.
$$

Therefore $\vec r(\lambda)$ stays in the disk and $D$ is convex.

##### Linear programs

A linear program maximizes a linear objective $f(\vec x)=\vec c^{\,T}\vec x=\sum_{i=1}^n c_ix_i$ subject to linear constraints of the forms $A\vec x\le\vec b$, $A\vec x\ge\vec b$, or $A\vec x=\vec b$, together with $x_i\ge0$ for $i=1,\ldots,n$. These constraints define a feasible domain $D$ over real variables. If the variables must also be integers ($x_i=0,1,2,\ldots$), the feasible set is discrete and the problem is an integer program. The convexity argument below concerns the real domain.

**The feasible domain of a linear program is convex.** For the case $A\vec x\le\vec b$, take $\vec x_1,\vec x_2\in D$, so $A\vec x_1\le\vec b$ and $A\vec x_2\le\vec b$. Does $\vec z=\lambda\vec x_1+(1-\lambda)\vec x_2$ also satisfy $A\vec z\le\vec b$? For $0\le\lambda\le1$, both $\lambda$ and $1-\lambda$ are nonnegative, so linearity gives

$$
A\vec z=\lambda A\vec x_1+(1-\lambda)A\vec x_2
\le\lambda\vec b+(1-\lambda)\vec b=\vec b.
$$

The inequality holds componentwise, so the feasible region is convex. The cases $\ge$ and $=$ follow in the same way.

![[Kyle Kabasares - Mathematical Modeling - Feasible region bounded by linear inequalities.png|**Fig. 92** The shaded region illustrates a feasible set cut out by linear inequalities.]]

##### Bakery example

A bakery sells boxes of croissants for 10 dollars and boxes of cupcakes for 5 dollars. Each box of croissants requires 8 units of butter and 4 units of flour. Each box of cupcakes requires 5 units of butter and 1 unit of flour. There are 30 units of butter and 10 units of flour in stock.

Let $x$ and $y$ be the numbers of croissant and cupcake boxes, respectively. If their unit prices are $c_1$ and $c_2$, the revenue is

$$
f(\vec x)=c_1x+c_2y=f(x,y)=10x+5y.
$$

The objective is to choose production quantities that maximize this revenue. The butter and flour limits are

$$
8x+5y\le30,\qquad 4x+y\le10.
$$

In matrix form, $A\vec x\le\vec b$ with

$$
A=\begin{pmatrix}8&5\\4&1\end{pmatrix},
\qquad
\vec b=\begin{pmatrix}30\\10\end{pmatrix}.
$$

The feasible production quantities also satisfy $x,y\ge0$.

![[Kyle Kabasares - Mathematical Modeling - Bakery feasible polygon and revenue contours.png|**Fig. 93** The revenue contours shift parallel to themselves as revenue increases. The last feasible contour touches the intersection of the two resource limits.]]

**Graphical solution.** The revenue $10x+5y=R$ is constant along parallel lines. For example, draw the lines for $R=5$ and $R=10$ dollars. A larger $R$ moves the line away from the origin. The largest feasible revenue is on the last line that still touches the feasible polygon. Here that line touches the corner where both ingredient constraints are active. From $4x+y=10$, get $y=10-4x$. Substitution into $8x+5y=30$ gives $8x+50-20x=30$, or $12x=20$. Hence

$$
x=\frac53,\qquad y=\frac{10}3,\qquad f(x,y)=\frac{50}3+\frac{50}3=\frac{100}3
$$

in dollars. For comparison, the other corners give $f(0,0)=0$, $f(5/2,0)=25$, and $f(0,6)=30$.

```graph
bounds: [-0.7, 7.4, 4.3, -0.9]
height: 440
width: 620
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, 0], [2.5, 0], [1.6667, 3.3333], [0, 6]], att: {fixed: true, fillColor: '#93c5fd', fillOpacity: 0.35, borders: {strokeColor: '#2563eb', strokeWidth: 1}, vertices: {visible: false}}},
  {type: line, def: [[0, 6], [3.75, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#b45309', strokeWidth: 2.5}},
  {type: line, def: [[0.65, 7.4], [2.5, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#15803d', strokeWidth: 2.5}},
  {type: line, def: [[0, 2], [1, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#7c3aed', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 4], [2, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#7c3aed', strokeWidth: 1.5, dash: 2}},
  {type: line, def: [[0, 6.6667], [3.3333, 0]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#7c3aed', strokeWidth: 2.5, dash: 2}},
  {type: point, def: [1.6667, 3.3333], att: {fixed: true, withLabel: false, size: 4, fillColor: '#dc2626', strokeColor: '#7f1d1d'}},
  {type: text, def: [1.85, 3.55, '(5/3, 10/3)'], att: {fixed: true, fontSize: 15, color: '#dc2626', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.0, 1.75, 'butter: 8x + 5y = 30'], att: {fixed: true, fontSize: 14, color: '#b45309', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.0, 6.4, 'flour: 4x + y = 10'], att: {fixed: true, fontSize: 14, color: '#15803d', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.55, 1.15, 'R = 10'], att: {fixed: true, fontSize: 13, color: '#7c3aed', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.05, 2.15, 'R = 20'], att: {fixed: true, fontSize: 13, color: '#7c3aed', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.05, 6.82, 'R = 100/3'], att: {fixed: true, fontSize: 13, color: '#7c3aed', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [4.2, -0.3, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [0.08, 7.3, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'left', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 93a** Bakery feasible polygon (blue) with the butter limit (brown), the flour limit (green), and revenue lines $10x+5y=R$ (purple, dashed). The line $R=100/3$ touches the polygon only at the optimum $(5/3,10/3)$, where both ingredient limits are active.

The optimum of a linear program is at a corner of the feasible region. A whole edge can share the optimal value if the revenue lines are parallel to that edge. Here $\nabla f=(10,5)$ is constant and nonzero, so the continuous problem has no interior stationary point.

A linear program has one of three outcomes:

1. It has an optimal solution at a corner (possibly shared by an edge).
2. The objective is unbounded above, so no maximum exists.
3. The feasible domain is empty.

The simplex method looks for the best corner without trying all of them.

##### Standard form of a linear program

A general linear program maximizes $f(\vec x)=\vec c^{\,T}\vec x$ under linear constraints of types $\le$, $=$, and $\ge$, with $x_i\ge0$ for $i=1,\ldots,n$. In the standard form used here, all constraints other than nonnegativity are equalities.

$$
\text{Maximize }\vec c^{\,T}\vec x
\qquad\text{subject to}\qquad A\vec x=\vec b,\quad \vec x\ge0.
$$

The unknown $\vec x$ is $n\times1$, and $A$ is $m\times n$, with $m$ equations in $n$ variables. The interesting case is $m\ll n$. Then, if the equality system is consistent, it has infinitely many real solutions before the nonnegativity restriction is applied.

Convert any linear program to standard form with these rules:

1. To minimize $g(\vec x)=\vec d^{\,T}\vec x$, maximize $f(\vec x)=-g(\vec x)$ over the same feasible set. Then $\vec c=-\vec d$.
2. For $\vec s_i^{\,T}\vec y\le b_i$, introduce a slack variable $t_i\ge0$ and impose $\vec s_i^{\,T}\vec y+t_i=b_i$. For example, $x\le5$ is equivalent to $x+t=5$ with $t\ge0$. The augmented equation has the form $\vec r_i^{\,T}\vec x=b_i$.
3. For $\vec s_i^{\,T}\vec y\ge b_i$, introduce a surplus variable $t_i\ge0$ and impose $\vec s_i^{\,T}\vec y-t_i=b_i$. With $\vec x=(\vec y,t_i)^T$ in block notation, the augmented row is $\vec r_i^{\,T}=(\vec s_i^{\,T},-1)$.
4. For $y_i\ge c$, use $x_i=y_i-c\ge0$.
5. For $y_i\le c$, use $x_i=c-y_i\ge0$.

An unrestricted $y_i$ can be written as $x_i-x_{i+1}$ with both new variables nonnegative.

**Example.** Write a standard linear program for a mixture of onion soup and chicken stock. Onion soup costs 3 cents per ounce and chicken stock costs 2 cents per ounce. Each ounce of onion soup contains 5 grams of protein and 10 units of iron. Each ounce of chicken stock contains 7 grams of protein and 4 units of iron.

Each serving of the mixture must contain at least 35 grams of protein and 40 units of iron. Let $x$ and $y$ be the amounts of onion soup and chicken stock, respectively, in ounces per serving. (The lecture first writes $S$ and $C$ for them.)

$$
5x+7y\ge35,\qquad 10x+4y\ge40.
$$

Minimize the cost $3x+2y$ in cents, with coefficient vector $(3,2)^T$. In standard form, maximize its negative, $-3x-2y$. Introduce nonnegative surplus variables $u,w$ for the two nutrient requirements.

$$
5x+7y-u=35,\qquad 10x+4y-w=40,
\qquad x,y,u,w\ge0.
$$

Thus

$$
\vec x=\begin{pmatrix}x\\y\\u\\w\end{pmatrix},
\qquad
\vec c=\begin{pmatrix}-3\\-2\\0\\0\end{pmatrix},
\qquad
A=\begin{pmatrix}5&7&-1&0\\10&4&0&-1\end{pmatrix},
\qquad
\vec b=\begin{pmatrix}35\\40\end{pmatrix}.
$$

For the soup mixture, the cost contours have equation $3x+2y=c$, or $y=c/2-3x/2$. The sketch marks contours for $c=0$ and $c=15$ and identifies the corner where both nutrient constraints are active.

![[Kyle Kabasares - Mathematical Modeling - Soup mixture feasible region and cost lines.png|**Fig. 94** The arrow marks the minimum-cost corner at the intersection of the two nutrient constraints. The line intercepts and cost levels are sketched approximately.]]

The solution is $(x,y,u,w)^T=(14/5,3,0,0)^T$, with cost $3(14/5)+2(3)=14.4$ cents per serving. Substitution gives $5(14/5)+7(3)=35$ and $10(14/5)+4(3)=40$, so both requirements are met exactly. The other corners of this unbounded region, $(0,10)$ and $(7,0)$, cost $20$ and $21$ cents.

The general objective is $P=\sum_i c_ix_i$ with $A\vec x\le\vec b$ and all decision variables nonnegative.

##### Jewelry example

Let $x$ count pairs of earrings and $y$ count necklaces. Maximize $g(x,y)=15x+20y$ subject to

$$
\frac12x+y\le10,\qquad x+y\le15,\qquad x,y\ge0.
$$

The first constraint is a time limit. Its equality form is $\tfrac12x+y+s=10$ with slack $s\ge0$. In matrix form the original inequalities are

$$
\begin{pmatrix}0.5&1\\1&1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
\le\begin{pmatrix}10\\15\end{pmatrix}.
$$

The feasible region has the corners $(0,0)$, $(15,0)$, $(10,5)$, and $(0,10)$. The corner $(10,5)$ is the intersection of the two constraint lines: subtracting the first equation from the second gives $\tfrac12x=5$. The objective values are

| Corner | $(0,0)$ | $(15,0)$ | $(10,5)$ | $(0,10)$ |
| --- | --- | --- | --- | --- |
| $g(x,y)$ | $0$ | $225$ | $250$ | $200$ |

The optimum is $10$ pairs of earrings and $5$ necklaces, with value $250$.

**Example 2.** Let $x$ count sofas and $y$ count chairs. Maximize $75x+90y$ under the following limits.

$$
\begin{aligned}
2x+3y&\le66 &&\text{(carpentry)},\\
4x+9y&\le180 &&\text{(finishing)},\\
10x+2y&\le200 &&\text{(upholstery)}.
\end{aligned}
$$

The feasible region has the corners $(0,0)$, $(20,0)$, $(18,10)$, $(9,16)$, and $(0,20)$. For example, $(18,10)$ is the intersection of the carpentry and upholstery lines, and $(9,16)$ is the intersection of the carpentry and finishing lines.

| Corner | $(0,0)$ | $(20,0)$ | $(18,10)$ | $(9,16)$ | $(0,20)$ |
| --- | --- | --- | --- | --- | --- |
| $75x+90y$ | $0$ | $1500$ | $2250$ | $2115$ | $1800$ |

The optimum is $18$ sofas and $10$ chairs, with value $2250$. At this corner the carpentry and upholstery limits are active, and finishing has $180-162=18$ units of slack.

##### Applying the simplex method

Software can solve linear programs directly, for example MATLAB's `linprog`. This section shows what such a solver does geometrically.

A linear program with objective $f(\vec y)=\vec d^{\,T}\vec y$ and constraints $B\vec y\le\vec g$ can be written in standard form with objective $f(\vec x)=\vec c^{\,T}\vec x$, constraints $A\vec x=\vec b$, and nonnegative variables. Here $A$ represents $m$ equations and $\vec x$ has $n$ unknowns, with $n\gg m$ in the cases considered.

The equality system has infinitely many solutions when it is consistent and $n>m$. To find a corner (an extreme feasible solution), set $n-m$ nonbasic variables to zero and use the remaining $m$ basic variables to satisfy $A\vec x=\vec b$. There are $\binom nm=n!/[m!(n-m)!]$ ways to choose the candidate basic variables.

For seven variables and three basic positions, there are $\binom73=7!/(3!4!)=35$ choices. The number of candidate bases grows quickly with $n$, so it is important to choose which ones to examine.

![[Kyle Kabasares - Mathematical Modeling - Illustrative polygon and corner points.png|**Fig. 95** Several vertices are marked on the boundary of a feasible polygon.]]

The geometric idea is that a vertex in $\mathbb R^m$ is the intersection of $m$ linearly independent active constraints. In two dimensions, each vertex is the intersection of two constraint lines.

##### Simplex example

Maximize $f(x,y)=x+y$ subject to $x,y\ge0$ and

$$
\begin{aligned}
-2x+y&\le7 &&\Longleftrightarrow & y&\le7+2x,\\
-x+y&\ge-10 &&\Longleftrightarrow & y&\ge-10+x,\\
x+4y&\le40 &&\Longleftrightarrow & y&\le10-x/4.
\end{aligned}
$$

The three constraint lines have $y$-intercepts 7, $-10$, and 10. The feasible region has five corners: $(0,0)$, $(10,0)$, $(16,6)$, $(4/3,29/3)$, and $(0,7)$. Start at the origin.

![[Kyle Kabasares - Mathematical Modeling - Five corner feasible region for the simplex example.png|**Fig. 96** The axes and the three numbered constraint lines enclose a pentagon. The arrow at the origin marks the starting point.]]

For standard form, add the nonnegative variables $s_1$ (slack), $s_2$ (surplus), and $s_3$ (slack). The objective stays $f(x,y,s_1,s_2,s_3)=x+y$. The constraints become

$$
-2x+y+s_1=7,\qquad -x+y-s_2=-10,\qquad x+4y+s_3=40,
$$

with $x,y,s_1,s_2,s_3\ge0$. In the variable order $(x,y,s_1,s_2,s_3)$,

$$
\vec c=\begin{pmatrix}1\\1\\0\\0\\0\end{pmatrix},
\qquad
A=\begin{pmatrix}
-2&1&1&0&0\\
-1&1&0&-1&0\\
1&4&0&0&1
\end{pmatrix},
\qquad
\vec b=\begin{pmatrix}7\\-10\\40\end{pmatrix}.
$$

Assemble the objective and constraints in a tableau with first row $(1,\vec c^{\,T},0)$ and lower block $(0,A,\vec b)$.

$$
T=\begin{pmatrix}
1&1&1&0&0&0&0\\
0&-2&1&1&0&0&7\\
0&-1&1&0&-1&0&-10\\
0&1&4&0&0&1&40
\end{pmatrix}.
$$

Use row operations to bring the tableau to the form

$$
\begin{pmatrix}
1&\vec c_H^{\,T}&\vec c_B^{\,T}&0\\
0&H&I&\vec b'
\end{pmatrix}.
$$

The columns that form $I$ are the basic columns. The variables of the $H$ columns are nonbasic and are set to zero. Then each basic variable equals its entry in $\vec b'$. The method changes the basis step by step to increase the objective.

Here the operation $R_3\gets-R_3$ makes the three columns for $s_1,s_2,s_3$ into an identity block in the constraint rows:

$$
T=\begin{pmatrix}
1&1&1&0&0&0&0\\
0&-2&1&1&0&0&7\\
0&1&-1&0&1&0&10\\
0&1&4&0&0&1&40
\end{pmatrix}.
$$

Start with the nonbasic variables $x=y=0$. The basic values are $s_1=7$, $s_2=10$, and $s_3=40$, and $f=0$.

Each simplex step has three parts:

1. **Entering variable.** Choose a nonbasic variable with a positive coefficient in the objective row, usually the largest. Increasing it increases $f$. If no coefficient is positive, the current corner is optimal.
2. **Leaving variable (ratio test).** For each constraint row with a positive entry $a_{ij}$ in the entering column $j$, calculate $b_i/a_{ij}$. The row with the smallest ratio is the pivot row. Its basic variable is the first one to reach zero. A row with $a_{ij}\le0$ gives no limit.
3. **Pivot.** Divide the pivot row by the pivot entry. Then subtract multiples of it from all other rows, including the objective row, to make the rest of the entering column zero. The top-right entry then equals $-f$.

**Step 1.** The coefficients of $x$ and $y$ in the objective row are equal, so either can enter. Choose $y$, the third column of the full tableau. The ratios are $7/1=7$ in row 2 and $40/4=10$ in row 4. The entry $-1$ in row 3 gives no upper limit on $y$. Thus row 2 is the pivot row, and $s_1$ leaves the basis. After the pivot,

$$
T=\begin{pmatrix}
1&3&0&-1&0&0&-7\\
0&-2&1&1&0&0&7\\
0&-1&0&1&1&0&17\\
0&9&0&-4&0&1&12
\end{pmatrix}.
$$

The new corner is $(x,y)=(0,7)$ with $f=7$.

**Step 2.** Only $x$ has a positive objective coefficient ($3$). Only row 4 has a positive entry in the $x$ column, with ratio $12/9=4/3$. Thus $s_3$ leaves. After the pivot,

$$
T=\begin{pmatrix}
1&0&0&\tfrac13&0&-\tfrac13&-11\\
0&0&1&\tfrac19&0&\tfrac29&\tfrac{29}3\\
0&0&0&\tfrac59&1&\tfrac19&\tfrac{55}3\\
0&1&0&-\tfrac49&0&\tfrac19&\tfrac43
\end{pmatrix}.
$$

The new corner is $(x,y)=(4/3,29/3)$ with $f=11$.

**Step 3.** Now $s_1$ has the positive coefficient $1/3$, so $s_1$ enters. The ratios are $(29/3)/(1/9)=87$ in row 2 and $(55/3)/(5/9)=33$ in row 3. Row 4 has a negative entry. Thus row 3 is the pivot row, and $s_2$ leaves. After the pivot,

$$
T=\begin{pmatrix}
1&0&0&0&-\tfrac35&-\tfrac25&-22\\
0&0&1&0&-\tfrac15&\tfrac15&6\\
0&0&0&1&\tfrac95&\tfrac15&33\\
0&1&0&0&\tfrac45&\tfrac15&16
\end{pmatrix}.
$$

No coefficient in the objective row is positive, so this corner is optimal. The solution is $x=16$, $y=6$, $s_1=33$, $s_2=s_3=0$, with the maximum value $f=22$. The method visited only four of the five corners and did not test the remaining bases.

```graph
bounds: [-2.5, 13, 20.5, -2.5]
height: 440
width: 650
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[0, 0], [10, 0], [16, 6], [1.3333, 9.6667], [0, 7]], att: {fixed: true, fillColor: '#93c5fd', fillOpacity: 0.35, borders: {strokeColor: '#2563eb', strokeWidth: 1}, vertices: {visible: false}}},
  {type: line, def: [[-1.5, 4], [2.75, 12.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#b45309', strokeWidth: 2}},
  {type: line, def: [[8, -2], [20, 10]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#15803d', strokeWidth: 2}},
  {type: line, def: [[-2, 10.5], [20.5, 4.875]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#0f766e', strokeWidth: 2}},
  {type: line, def: [[9.5, 12.5], [20.5, 1.5]], att: {straightFirst: false, straightLast: false, fixed: true, strokeColor: '#7c3aed', strokeWidth: 2, dash: 2}},
  {type: line, def: [[0, 0], [0, 6.8]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[0, 7], [1.25, 9.5]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: line, def: [[1.3333, 9.6667], [15.8, 6.05]], att: {straightFirst: false, straightLast: false, lastArrow: true, fixed: true, strokeColor: '#dc2626', strokeWidth: 3}},
  {type: point, def: [0, 0], att: {fixed: true, withLabel: false, size: 3, fillColor: '#ffffff', strokeColor: '#dc2626'}},
  {type: point, def: [0, 7], att: {fixed: true, withLabel: false, size: 3, fillColor: '#ffffff', strokeColor: '#dc2626'}},
  {type: point, def: [1.3333, 9.6667], att: {fixed: true, withLabel: false, size: 3, fillColor: '#ffffff', strokeColor: '#dc2626'}},
  {type: point, def: [16, 6], att: {fixed: true, withLabel: false, size: 4, fillColor: '#dc2626', strokeColor: '#7f1d1d'}},
  {type: text, def: [0.5, 1.2, 'f = 0'], att: {fixed: true, fontSize: 13, color: '#dc2626', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [0.5, 6.4, 'f = 7'], att: {fixed: true, fontSize: 13, color: '#dc2626', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [1.9, 10.6, 'f = 11'], att: {fixed: true, fontSize: 13, color: '#dc2626', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [14.6, 5.2, '(16, 6), f = 22'], att: {fixed: true, fontSize: 13, color: '#dc2626', anchorX: 'right', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [3.0, 12.3, '(1)'], att: {fixed: true, fontSize: 14, color: '#b45309', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [19.4, 8.0, '(2)'], att: {fixed: true, fontSize: 14, color: '#15803d', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [19.0, 5.9, '(3)'], att: {fixed: true, fontSize: 14, color: '#0f766e', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [10.6, 12.3, 'x + y = 22'], att: {fixed: true, fontSize: 13, color: '#7c3aed', anchorX: 'left', anchorY: 'middle', useMathJax: false}},
  {type: text, def: [20.2, -0.6, 'x'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'top', useMathJax: false}},
  {type: text, def: [-0.5, 12.6, 'y'], att: {fixed: true, fontSize: 15, anchorX: 'right', anchorY: 'middle', useMathJax: false}}
]
```

**Fig. 96a** Feasible pentagon of the simplex example, bounded by the axes and the constraint lines (1) $-2x+y=7$, (2) $-x+y=-10$, and (3) $x+4y=40$. The red arrows show the simplex path $(0,0)\to(0,7)\to(4/3,29/3)\to(16,6)$, with objective values $0$, $7$, $11$, and $22$. The dashed line $x+y=22$ touches the region only at the optimum.

##### Search paths

The lecture also sketches a search problem: find a lost drone in a rectangular region, and then in a circular region of radius 1.

![[Kyle Kabasares - Mathematical Modeling - Rectangular search area sketches.png|**Fig. 97** The upper sketch shows a drone-like object and a square with arrows. The lower sketch marks a shaded corner of a rectangular region.]]

![[Kyle Kabasares - Mathematical Modeling - Unit circular search area.png|**Fig. 98** The circular region has radius 1.]]

A searcher sees a disk of radius $R$ around its center. Let $(x(t),y(t))$ be the trajectory of the center, with $(x(0),y(0))=(0,0)$. A proposed trajectory is

$$
x(t)=2Rt\cos(2\pi t),\qquad y(t)=2Rt\sin(2\pi t).
$$

Each unit of $t$ is one full turn, and the radius grows by $2R$ per turn. Thus neighboring turns are $2R$ apart, and the disks of radius $R$ on neighboring turns just touch.

![[Kyle Kabasares - Mathematical Modeling - Spiral search path with turn spacing.png|**Fig. 99** The proposed spiral starts at the origin and increases in radius by $2R$ each turn.]]

To assess the trajectory, compute its efficiency as a function of arc length and the probability of finding the drone within a given distance traveled.

One proposal integrates the target-location density $p(x,y)$ over the moving disk of radius $R$, centered at $(x(t),y(t))$. In polar coordinates around the center, the expression is

$$
\int_0^T\int_0^{2\pi}\int_0^R
p\bigl(x(t)+r\cos\theta,y(t)+r\sin\theta\bigr)
\,r\,dr\,d\theta\,dt.
$$

The lecture calls this the probability of finding the drone within $T$. But this expression integrates the instantaneous coverage over time, so it counts a location again each time the disk passes over it. For a fixed target and certain detection on contact, the probability is the density integral over the union of the searched disks, with each location counted once.

##### Nonlinear optimization

For a nonlinear objective the optimum is usually not at a corner, so the simplex method does not apply. The lecture gives three methods.

**Method 1: gradient step.** The lecture calls the method steepest descent, but the update and the acceptance test below maximize $f$.

$$
\vec x^{\,n+1}=\vec x^{\,n}+\tau\nabla f(\vec x^{\,n}),
$$

where $\tau$ is the step length. One option is to fix $\tau$. Another option is to try $\tau_n$ and compare the objective values. If $f(\vec x^{\,n+1})<f(\vec x^{\,n})$, reject the step and try $\tau_n/2$. If the objective increases, accept the step and try the longer step $1.1\tau_n$ next.

**Method 2: line search.** Choose $\tau$ to maximize the objective along the current gradient direction. With $\vec d=\nabla f(\vec x^{\,n})$ and $g(\tau)=f(\vec x^{\,n}+\tau\vec d)$, an interior maximizing step satisfies

$$
g'(\tau)=\nabla f(\vec x^{\,n}+\tau\vec d)\cdot\vec d=0.
$$

![[Kyle Kabasares - Mathematical Modeling - Line search steps and orthogonality.png|**Fig. 100** The sketch marks the point where the gradient has zero dot product with the search direction.]]

An exact interior line search makes the new gradient orthogonal to the old one, so the path zigzags. Finding $\tau$ can still be difficult, although the search is one-dimensional.

**Method 3: solve the stationarity equations.** Find a point where $\nabla f=\vec 0$. In $n$ variables this gives $n$ equations $\partial f/\partial x_i=0$ for $i=1,\ldots,n$. For a general system $\vec h(\vec x)=\vec 0$, Newton's method iterates

$$
\vec x^{\,n+1}=\vec x^{\,n}-J_h(\vec x^{\,n})^{-1}\vec h(\vec x^{\,n}),
\qquad
(J_h)_{ij}=\frac{\partial h_i}{\partial x_j}.
$$

When $\vec h=\nabla f$, the Jacobian is the Hessian of $f$. In two variables,

$$
H(x,y)=\begin{pmatrix}
\partial^2 f/\partial x^2&\partial^2 f/(\partial x\partial y)\\
\partial^2 f/(\partial y\partial x)&\partial^2 f/\partial y^2
\end{pmatrix}.
$$

Use this method when you can calculate and invert the Hessian.

**Example.** Maximize $f(x,y)=-x^2-y^2/9$ from $\vec x_0=(1,3)$. The maximum is at the origin. Its gradient is $\nabla f=(-2x,-2y/9)$, so $\nabla f(1,3)=(-2,-2/3)$.

![[Kyle Kabasares - Mathematical Modeling - Quadratic contours and initial gradient.png|**Fig. 101** Elliptical level curves around the origin and the initial search direction from $\vec x_0$.]]

*Line search.* From $(1,3)$ the search follows

$$
\vec x(\tau)=(1,3)+\tau(-2,-2/3)
=\left(1-2\tau,3-\frac23\tau\right).
$$

Maximizing $f(\vec x(\tau))$ is the same as minimizing the positive quadratic $g(\tau)=(1-2\tau)^2+\tfrac19(3-\tfrac23\tau)^2=-f(\vec x(\tau))$. The derivative equation is

$$
2(1-2\tau)(-2)+\frac29\left(3-\frac23\tau\right)\left(-\frac23\right)=0.
$$

It gives $\tau=360/656=45/82$ and $\vec x_1=(-8/82,216/82)$. One line search moves the point closer to the maximum but does not reach it, because the level curves are elongated ellipses.

*Newton step.* Here the Hessian is constant, so it is the same at every point.

$$
H=\begin{pmatrix}-2&0\\0&-2/9\end{pmatrix},
\qquad
H^{-1}=\begin{pmatrix}-1/2&0\\0&-9/2\end{pmatrix}.
$$

The update is

$$
\vec x_1=\vec x_0-H^{-1}\nabla f(\vec x_0)
=\begin{pmatrix}1\\3\end{pmatrix}
-\begin{pmatrix}1\\3\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$

Newton's method reaches the maximum in one step. This is true for every quadratic objective. For a general quadratic $f(\vec x)=-\tfrac12\vec x^{\,T}Q\vec x-\vec x^{\,T}\vec b$ with $Q$ symmetric positive definite, $\nabla f=-Q\vec x-\vec b$ and $H_f=-Q$. The stationary equation gives $Q\vec x=-\vec b$, so $\vec x=-Q^{-1}\vec b$. The Hessian $-Q$ is negative definite, so this point is a strict maximum. From any $\vec x_0$,

$$
\vec x_1=\vec x_0-(-Q^{-1})(-Q\vec x_0-\vec b)
=\vec x_0-\vec x_0-Q^{-1}\vec b
=-Q^{-1}\vec b.
$$

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $x$, $y$ | $\unit{oz}$ | Ingredient amounts | Onion soup and chicken stock per serving, respectively. |
| $u$ | $\unit{g}$ | Protein surplus | Protein above the minimum required per serving. |
| $w$ | — | Iron surplus | Iron above the minimum required per serving, in the unspecified iron units of the exercise. |
| $t$ | $1$ | Turn parameter | Parameter of the spiral search trajectory. One unit of $t$ is one full turn. |
| $x(t)$, $y(t)$ | $\unit{m}$ | Search-center position | Coordinates of the center of the moving search disk. The notes give no unit. |
| $R$ | $\unit{m}$ | Search radius | Radius of the moving search disk. The spiral turn spacing is $2R$. |
| $r$ | $\unit{m}$ | Radial distance | Distance from the disk center in the coverage integral. |
| $p$ | $\unit{m^{-2}}$ | Target-location density | Probability per unit area that the target is at $(x,y)$. |
| $T$ | $1$ | Search horizon | Upper limit of the turn parameter in the coverage integral. |

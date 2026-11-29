---
title: "Markov models and population dynamics"
---

> [!TLDR]
> Estimate transition probabilities, solve for stationary distributions, and build growth or competition models from population assumptions.

## Worked lecture material

##### Markov chains

A chain is a sequence of values taken by a random variable. Write $X_i=x_i$ when the realized value at step $i$ is $x_i$. For example, $X(t_2)=X_2=x_2$ means the value at step 2 is $x_2$.

For a Markov chain, the conditional distribution at the next step depends only on the present state. The notes describe this as having no memory.

$$
\Pr(X_{t+1}=x_{t+1}\mid X_t=x_t)
=\Pr(X_{t+1}=x_{t+1}\mid X_1=x_1,\ldots,X_t=x_t).
$$

**Example.** Three students $S_1$, $S_2$, and $S_3$ ask questions in class. Time counts questions, and $X_t$ identifies the student who asked question $t$. If student 1 asked the previous question, the probabilities for the next question are

$$
\begin{aligned}
\Pr(X_{t+1}=1\mid X_t=1)&=0.6,\\
\Pr(X_{t+1}=2\mid X_t=1)&=0.1,\\
\Pr(X_{t+1}=3\mid X_t=1)&=0.3.
\end{aligned}
$$

![[Kyle Kabasares - Mathematical Modeling - Transition diagram for three students.png|**Fig. 54** Transition probabilities for the three students. Arrows point from the current questioner to the next, and loops represent consecutive questions from the same student.]]

The diagram gives probabilities $(0.1,0.9,0)$ from state 2 and $(0.7,0,0.3)$ from state 3, in state order $(1,2,3)$.

A hidden variable that affects the outcome can limit the usefulness of a Markov model based only on the observed states. The notes also give the maximum-likelihood estimate of a transition probability as the number of observed occurrences of that transition divided by the number of opportunities for it to occur. For $i\to j$, the denominator is the number of observed transitions out of $i$.

Write $p_{ij}=\Pr(X_{t+1}=j\mid X_t=i)$ for the probability of going from $i$ to $j$. Assemble these entries into the matrix $P$. The notes use

$$
P=\begin{pmatrix}
0.6&0.1&0.3\\
0.1&0.9&0\\
0.7&0.2&0.1
\end{pmatrix}.
$$

The third row of this matrix differs from the probabilities in the diagram (Fig. 54). The rest of the example uses the matrix. Let $\vec v=(v_1,v_2,v_3)=(0.4,0.5,0.1)$, where $v_i$ is the probability that student $i$ asks the first question.

The column product $P\vec v^{\,T}=(0.32,0.49,0.39)^T$ is not the next distribution. Its entries sum to $1.2$, so it is not even a probability vector. Row $i$ of $P$ holds the probabilities of leaving state $i$, so the product $P\vec v^{\,T}$ mixes probabilities that belong to different starting states. The correct update comes from the law of total probability.

The law of total probability gives the first entry of the next distribution by conditioning on the first questioner.

$$
\begin{aligned}
\Pr(X_2=1)
&=\Pr(X_1=1)\Pr(X_2=1\mid X_1=1)\\
&\quad+\Pr(X_1=2)\Pr(X_2=1\mid X_1=2)\\
&\quad+\Pr(X_1=3)\Pr(X_2=1\mid X_1=3)\\
&=v_1p_{11}+v_2p_{21}+v_3p_{31}.
\end{aligned}
$$

The row-vector update is $\vec v_{t+1}=\vec v_tP$, with $\vec vP=(P^T\vec v^{\,T})^T$. For the example it gives $(0.36,0.51,0.13)$. The page ends by asking how to compute transition probabilities two questions away.

Two successive questions give $\vec v_{t+2}=\vec v_{t+1}P=(\vec v_tP)P=\vec v_tP^2$. Each row of a transition matrix sums to 1, including the rows of $P^2$.

##### Long-term distributions and hitting times

The notes return to the questioner transition matrix. Its rows correspond to the current questioner.

$$
P=\begin{pmatrix}
0.6&0.1&0.3\\
0.1&0.9&0\\
0.7&0.2&0.1
\end{pmatrix}.
$$

The initial row vector $\vec v_0=(v_1,v_2,v_3)$ gives the probabilities for the first questioner. After $t$ transitions, $\vec v_t=\vec v_0P^t$. The long-term distribution is

$$
\vec v_\infty=\lim_{t\to\infty}\vec v_t
=\lim_{t\to\infty}\vec v_0P^t
$$

when the limit exists. If $P=CDC^{-1}$ with $D$ diagonal, then $P^t=CD^tC^{-1}$. The diagonal entries of $D^t$ are the $t$th powers of the diagonal entries of $D$.

If the limit exists, then $\vec v_\infty=\vec v_\infty P$. To find the candidate distribution, solve for a left eigenvector of $P$ with eigenvalue $\lambda=1$ and normalize its nonnegative entries to sum to 1. The notes write the normalization as $\|\vec v_\infty\|=1$, which here means the $1$-norm.

Transpose the stationary equation to obtain the ordinary column-vector eigenvalue problem.

$$
P^T\vec v_\infty^{\,T}=1\vec v_\infty^{\,T}.
$$

Why is 1 an eigenvalue? The columns of $P^T$ sum to 1 because the rows of $P$ sum to 1. If the entries of row $i$ are written $R_{ij}$, then $\sum_{j=1}^nR_{ij}=1$. Multiplication by a column of ones computes those row sums.

$$
P\begin{pmatrix}1\\1\\\vdots\\1\end{pmatrix}
=\begin{pmatrix}
\sum_{j=1}^nR_{1j}\\
\sum_{j=1}^nR_{2j}\\
\vdots\\
\sum_{j=1}^nR_{nj}
\end{pmatrix}
=\begin{pmatrix}1\\1\\\vdots\\1\end{pmatrix}.
$$

Thus $(P-I)\mathbf 1=\mathbf 0$, so $1$ is an eigenvalue of $P$. Transposition preserves the determinant, which gives

$$
\det(P-\lambda I)=\det\bigl((P-\lambda I)^T\bigr)
=\det(P^T-\lambda I).
$$

Both matrices have the same eigenvalues, including $\lambda=1$. Their right eigenvectors may differ. The notes use MATLAB to find the eigenvectors of $P^T$ with `eig(P')` for this real matrix.

The stationary distribution for the classroom example is $\vec v_\infty=(3,5,1)/9$. The entries of the unnormalized eigenvector sum to 9.

##### Hitting times

The hitting time is the number of steps required to reach a target state from a starting state. The equations on the page use the target as the first subscript and the starting state as the second. Thus $\tau_{ij}$ in these equations is the expected number of steps to reach $i$ starting from $j$, and $\tau_{ii}=0$. For target state 1, conditioning on the first step gives

$$
\begin{aligned}
\tau_{12}&=1+p_{21}\tau_{11}+p_{22}\tau_{12}+p_{23}\tau_{13},\\
\tau_{13}&=1+p_{31}\tau_{11}+p_{32}\tau_{12}+p_{33}\tau_{13}.
\end{aligned}
$$

Using $\tau_{11}=0$ and the classroom matrix, the first equation becomes $\tau_{12}=1+0.90\tau_{12}$, so $\tau_{12}=1/0.1=10$.

For $\tau_{13}$, use $p_{32}=0.2$ and $p_{33}=0.1$ from the stated matrix. The second equation gives

$$
\tau_{13}=1+0.2(10)+0.1\tau_{13},
\qquad
\tau_{13}=\frac{3}{0.9}=\frac{10}{3}.
$$

The results agree with the transition probabilities. Student 2 stays with probability $0.9$, so the wait for a change to student 1 is long: on average $1/0.1=10$ questions. Student 3 passes to student 1 with probability $0.7$, so the expected wait from student 3 is short.

##### A six-state illness model

1. Susceptible
2. Infected
3. Sick and noncontagious
4. Recovering and noncontagious
5. Immune
6. Dead

Here $p_{ij}$ is the probability of moving from state $i$ to state $j$.

The six-state illness model has the transition matrix

$$
P=\begin{pmatrix}
0.9&0.1&0&0&0&0\\
0&0.5&0.5&0&0&0\\
0&0&0.6&0.3&0&0.1\\
0&0&0.1&0.5&0.4&0\\
0.1&0&0&0&0.9&0\\
0&0&0&0&0&1
\end{pmatrix}.
$$

The stationary equation in column-vector form is $(\vec v_\infty)^T=(\vec v_\infty P)^T=P^T(\vec v_\infty)^T$.

State 6 (Dead) is absorbing, because $p_{66}=1$. It can be reached from every other state: $1\to2\to3\to6$, $4\to3\to6$, and $5\to1$. Thus every other state is transient, and all probability eventually moves into state 6. The unique stationary distribution is

$$
\vec v_\infty=(0,0,0,0,0,1).
$$

Check: the last column of $P$ is $(0,0,0.1,0,0,1)^T$, so $\vec v_\infty P=(0,0,0,0,0,1)=\vec v_\infty$. The long-term result is correct but not informative for the healthy states. For such a model, the useful questions are how long a person stays in each state before absorption and the probability of each path, which hitting-time equations like those above can answer.

##### Population modeling

Models with continuous variables involve differential equations. The lecture lists the sigmoid and logistic functions.

Consider an isolated system, such as an island, with a given initial number of animals. Let $R(t)$ denote the population at time $t$. The simplest growth model assumes that the rate of change is proportional to the population.

$$
\frac{dR}{dt}=\lim_{h\to0}\frac{R(t+h)-R(t)}{h}=\alpha R,
\qquad
R(t)=R(0)e^{\alpha t},\quad \alpha>0.
$$

The growth rate $\alpha$ has units of inverse time. The time $1/\alpha$ is the time required for the population to grow by a factor of $e$.

Exponential growth cannot continue indefinitely. To slow growth as resources become scarce, subtract a term proportional to the square of the population.

$$
\frac{dR}{dt}=\alpha R-\beta R^2
=\alpha R\left(\frac{M-R}{M}\right),
\qquad M>0,\quad \beta=\frac{\alpha}{M}.
$$

Here $M$ is the carrying capacity and $M-R$ represents available resources in the model. There is no growth at the equilibria $R=0$ and $R=M$. For $\alpha>0$, the direction field shows that $R=M$ is stable and $R=0$ is unstable.

![[Kyle Kabasares - Mathematical Modeling - Logistic growth direction field.png|**Fig. 55** The direction field for logistic growth, with an increasing solution approaching the stable equilibrium $R=M$. The horizontal axis is the unstable equilibrium $R=0$.]]

For a given initial population $R(0)=R_0$, separate the variables.

$$
\frac{dR}{R(1-R/M)}=\alpha\,dt,
\qquad
\int\left(\frac1R+\frac{1/M}{1-R/M}\right)dR
=\alpha t+C.
$$

For the branch $0<R<M$ shown in the sketch, this gives

$$
\ln R-\ln(M-R)=\ln\left(\frac{R}{M-R}\right)=\alpha t+C.
$$

Let $k=e^C$. Then $R/(M-R)=ke^{\alpha t}$, so $R=(M-R)ke^{\alpha t}$ and $R(1+ke^{\alpha t})=Mke^{\alpha t}$. The solution is

$$
R(t)=\frac{Mke^{\alpha t}}{1+ke^{\alpha t}}.
$$

Evaluate the logistic solution at $t=0$ to find the integration constant.

$$
R(0)=\frac{Mk}{1+k},
\qquad
k\bigl(R(0)-M\bigr)=-R(0),
\qquad
k=\frac{R(0)}{M-R(0)}.
$$

For $0<R(0)<M$, put $1/k=e^{\alpha t_0}$. Dividing by the exponential and then by $k$ gives the standard sigmoid form.

$$
R(t)=\frac{Mke^{\alpha t}}{1+ke^{\alpha t}}
=\frac{Mk}{e^{-\alpha t}+k}
=\frac{M}{1+e^{-\alpha(t-t_0)}}.
$$

As $t\to\infty$, $R(t)\to M$, and as $t\to-\infty$, $R(t)\to0$. The derivative $dR/dt=\alpha R(1-R/M)$ is positive between the two equilibria, so the S-shaped curve increases monotonically. Its inflection occurs at $t=t_0$, where $R(t_0)=M/2$. The rate $\alpha$ controls how quickly the curve rises. The notes describe $1/\alpha$ as the time scale for growth from near zero toward $M$. The exact time between any two levels depends on the chosen levels.

The growth rate $\alpha R(1-R/M)$ is a parabola in $R$ with its maximum at $R=M/2$. Thus the population grows fastest when it is half the carrying capacity. Below $M/2$ the growth accelerates, almost exponentially for small $R$. Above $M/2$ crowding slows it down. At $t=t_0$ the slope is $\alpha M/4$.

```graph
bounds: [-6.8, 1.22, 6.8, -0.14]
height: 340
width: 640
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: functiongraph, def: [f:1/(1+exp(-x)), -6, 6], att: {strokeColor: '#2455e6', strokeWidth: 3}},
  {type: line, def: [[-6, 1], [6, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#777777', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[-2, 0], [2, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#d1495b', strokeWidth: 1.5, fixed: true}},
  {type: point, def: [0, 0.5], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [0.3, 0.42, 'inflection (t₀, M/2), slope αM/4'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [-6, 1.08, 'carrying capacity M = 1'], att: {fixed: true, fontSize: 14, anchorX: 'left', anchorY: 'middle'}},
  {type: text, def: [6.5, -0.08, 't'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [0.2, 1.17, 'R(t)'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle'}}
]
```

**Fig. 55a** Computed logistic solution $R(t)=M/(1+e^{-\alpha(t-t_0)})$ with $M=1$, $\alpha=1$, and $t_0=0$. The curve is symmetric about the inflection point $(t_0,M/2)$, where the slope has its maximum $\alpha M/4$ (dashed red tangent).

##### Competition between rabbits and koalas

Let $R$ and $K$ be the rabbit and koala populations. The first proposed model gives rabbits ordinary logistic growth and reduces the koalas' effective carrying capacity as the rabbit population increases.

$$
\frac{dR}{dt}=\alpha_R R\left(1-\frac R M\right),
\qquad
\frac{dK}{dt}=\alpha_K K\left(1-\frac K{M_K-R\beta_K}\right),
\qquad
\alpha_R,\alpha_K>0.
$$

The notes reject this proposal and replace it with a model in which both species share the same resource factor.

$$
\begin{aligned}
\frac{dR}{dt}&=\alpha_R R\left(1-\frac R{M_R}-\frac K{M_K}\right),\\
\frac{dK}{dt}&=\alpha_K K\left(1-\frac R{M_R}-\frac K{M_K}\right).
\end{aligned}
$$

Each $\alpha$ is the growth rate when food is plentiful, with 1 shown as an example value. Each $M$ is the equilibrium population of its species when alone.

At equilibrium, $R'=0$ and $K'=0$. The first condition holds if $R=0$ or $1-R/M_R-K/M_K=0$. The second holds if $K=0$ or that same factor vanishes. On the axis $R=0$, the equilibrium koala populations are $K=0$ and $K=M_K$, with logistic dynamics between them. On the axis $K=0$, the equilibrium rabbit populations are $R=0$ and $R=M_R$. The common resource factor also gives the equilibrium line $R/M_R+K/M_K=1$.

If both populations are nonzero at equilibrium, the shared resource factor must vanish.

$$
1-\frac R{M_R}-\frac K{M_K}=0.
$$

This is one equation in two unknowns, so there are infinitely many equilibria. To simplify the dynamical system, multiply the rabbit equation by $\alpha_K K$ and the koala equation by $\alpha_R R$, then subtract. Their right-hand sides cancel.

$$
0=\alpha_K KR'-\alpha_R RK',
\qquad
0=KR'-\frac{\alpha_R}{\alpha_K}RK'.
$$

The notes also divide the latter expression by $R^2$ in the nonzero case. The quotient rule gives, for $K>0$,

$$
\left(\frac{R}{K^p}\right)'
=\frac{R'K^p-RpK^{p-1}K'}{K^{2p}}
=\frac{K^{p-1}}{K^{2p}}\left(KR'-pRK'\right).
$$

With $p=\alpha_R/\alpha_K$, the factor in parentheses vanishes. The ratio $R/K^p$ therefore stays constant along the trajectory.

$$
\frac{R(t)}{K(t)^{\alpha_R/\alpha_K}}
=c=\frac{R(0)}{K(0)^{\alpha_R/\alpha_K}}.
$$

The quotient rule gives zero for the derivative, so the ratio is constant.

**Example.** If $\alpha_R/\alpha_K=2$, then $R/K^2=c$, or $R=cK^2$. Substitute this relation into the koala equation.

$$
\frac{dK}{dt}=\alpha_K K\left(1-\frac{cK^2}{M_R}-\frac K{M_K}\right).
$$

Apart from $K=0$, equilibria satisfy $cK^2/M_R+K/M_K-1=0$. For $c>0$, the quadratic formula gives

$$
K_{\mathrm{eq}}=\frac{-1/M_K\pm\sqrt{1/M_K^2+4c/M_R}}{2c/M_R}.
$$

The plus sign gives the positive equilibrium. The minus sign gives a negative root of the polynomial.

![[Kyle Kabasares - Mathematical Modeling - Koala equilibrium direction field.png|**Fig. 56** Slopes are negative above the positive equilibrium and positive just below it, so solutions approach it along the chosen trajectory.]]

![[Kyle Kabasares - Mathematical Modeling - Koala growth rate as a function of population.png|**Fig. 57** The cubic growth rate crosses zero at the two quadratic roots and at $K=0$. The population increases for $0<K<K_{\mathrm{eq}}$ and decreases in time for $K>K_{\mathrm{eq}}$.]]

##### Numerical methods for $x'=f(x)$

1. Euler's method approximates the derivative at the initial state by $(x_1-x_0)/\Delta t$. This gives $x_1=x_0+\Delta t\,f(x_0)$.
2. The second-order Runge–Kutta method shown is the explicit midpoint method. The notes give a global error of order $(\Delta t)^2$.

$$
x^*=x_n+\frac{\Delta t}{2}f(x_n),
\qquad
x_{n+1}=x_n+\Delta t\,f(x^*).
$$

##### Predator–prey models

Let $R$ be the rabbit population and $W$ the wolf population. The model is

$$
\frac{dR}{dt}=\alpha R(1-b W),
\qquad
\frac{dW}{dt}=\delta W(-1+\gamma R),
\qquad
\alpha,b,\gamma,\delta>0.
$$

The factor $-b W$ represents the effect of predators on the rabbits. The factor $\gamma R$ represents the effect of prey on the wolves. Without wolves, the rabbits grow exponentially at rate $\alpha$. Without rabbits, the wolves decline exponentially at rate $\delta$.

The rabbit equation vanishes if $R=0$ or $W=1/b$. The wolf equation vanishes if $W=0$ or $R=1/\gamma$. The two equilibria are

$$
(R_{\mathrm e},W_{\mathrm e})=(0,0)
\qquad\text{and}\qquad
(R_{\mathrm e},W_{\mathrm e})=\left(\frac1\gamma,\frac1b\right).
$$

The phase plane plots $(R(t),W(t))$ with $t$ as the parameter along the trajectory.

![[Kyle Kabasares - Mathematical Modeling - Predator prey equilibria and flow near the origin.png|**Fig. 58** The sketch marks both equilibria and shows flow near the origin.]]

The trajectories around $(1/\gamma,1/b)$ are closed curves. To see this for $\alpha=\delta=1$, divide the two equations: $dW/dR=W(\gamma R-1)/[R(1-bW)]$. Separating the variables gives

$$
\left(\frac1W-b\right)dW=\left(\gamma-\frac1R\right)dR,
$$

so the quantity

$$
H(R,W)=\gamma R-\ln R+bW-\ln W
$$

is constant along every trajectory. For general $\alpha$ and $\delta$, the conserved quantity is $\delta(\gamma R-\ln R)+\alpha(bW-\ln W)$. $H$ has its minimum at the equilibrium and increases in every direction from it, so each level curve is a closed loop around the equilibrium. The populations therefore oscillate forever, neither dying out nor settling to the equilibrium.

The oscillation follows a cycle. Many rabbits feed the wolves, so the wolves increase. Many wolves eat the rabbits, so the rabbits decrease. Few rabbits starve the wolves, so the wolves decrease. Few wolves let the rabbits recover. The wolf peak comes after the rabbit peak, by about a quarter of a period for small orbits. For small oscillations about the equilibrium, the period is approximately $2\pi/\sqrt{\alpha\delta}$.

```graph
bounds: [-0.35, 3.3, 3.4, -0.35]
height: 520
width: 560
axis: false
drag: false
showNavigation: false
keepAspectRatio: true
elements: [
  {type: line, def: [[0, 0], [3.15, 0]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: line, def: [[0, 0], [0, 3.15]], att: {straightFirst: false, straightLast: false, lastArrow: true, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: vectorfield, def: [[f:x*(1-y)/sqrt((x*(1-y))**2+(y*(x-1))**2+0.0001), f:y*(x-1)/sqrt((x*(1-y))**2+(y*(x-1))**2+0.0001)], [0.3, 8, 2.7], [0.3, 8, 2.7]], att: {scale: 0.2, strokeColor: '#9aa0a6', strokeWidth: 1, fixed: true}},
  {type: curve, def: [[1.455,1.454,1.45,1.443,1.435,1.424,1.412,1.398,1.383,1.366,1.349,1.33,1.31,1.289,1.268,1.245,1.221,1.196,1.171,1.144,1.116,1.088,1.059,1.03,1.0,0.97,0.941,0.912,0.884,0.858,0.833,0.81,0.789,0.77,0.752,0.737,0.723,0.71,0.699,0.69,0.682,0.674,0.668,0.663,0.659,0.656,0.653,0.652,0.651,0.652,0.653,0.656,0.66,0.665,0.671,0.679,0.689,0.7,0.713,0.727,0.743,0.761,0.78,0.799,0.82,0.842,0.864,0.886,0.909,0.932,0.954,0.977,1.0,1.023,1.046,1.068,1.091,1.114,1.137,1.161,1.184,1.207,1.231,1.254,1.277,1.3,1.323,1.345,1.366,1.385,1.403,1.418,1.431,1.442,1.449,1.454,1.455], [1.0,1.03,1.059,1.088,1.116,1.144,1.171,1.196,1.221,1.245,1.268,1.289,1.31,1.33,1.349,1.366,1.383,1.398,1.412,1.424,1.435,1.443,1.45,1.454,1.455,1.454,1.449,1.442,1.431,1.418,1.403,1.385,1.366,1.345,1.323,1.3,1.277,1.254,1.231,1.207,1.184,1.161,1.137,1.114,1.091,1.068,1.046,1.023,1.0,0.977,0.954,0.932,0.909,0.886,0.864,0.842,0.82,0.799,0.78,0.761,0.743,0.727,0.713,0.7,0.689,0.679,0.671,0.665,0.66,0.656,0.653,0.652,0.651,0.652,0.653,0.656,0.659,0.663,0.668,0.674,0.682,0.69,0.699,0.71,0.723,0.737,0.752,0.77,0.789,0.81,0.833,0.858,0.884,0.912,0.941,0.97,1.0]], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [[1.986,1.982,1.971,1.954,1.932,1.905,1.876,1.844,1.809,1.772,1.734,1.694,1.652,1.608,1.563,1.516,1.467,1.416,1.363,1.307,1.25,1.19,1.128,1.064,1.0,0.936,0.873,0.812,0.755,0.704,0.658,0.618,0.584,0.555,0.53,0.509,0.491,0.476,0.463,0.452,0.443,0.435,0.429,0.423,0.419,0.416,0.413,0.412,0.411,0.412,0.413,0.416,0.421,0.427,0.435,0.446,0.459,0.475,0.496,0.52,0.547,0.579,0.613,0.65,0.688,0.727,0.766,0.805,0.845,0.884,0.923,0.961,1.0,1.039,1.077,1.116,1.156,1.196,1.237,1.279,1.322,1.366,1.412,1.46,1.509,1.56,1.613,1.667,1.721,1.774,1.825,1.872,1.913,1.945,1.968,1.982,1.986], [1.0,1.064,1.128,1.19,1.25,1.307,1.363,1.416,1.467,1.516,1.563,1.608,1.652,1.694,1.734,1.772,1.809,1.844,1.876,1.905,1.932,1.954,1.971,1.982,1.986,1.982,1.968,1.945,1.913,1.872,1.825,1.774,1.721,1.667,1.613,1.56,1.509,1.46,1.412,1.366,1.322,1.279,1.237,1.196,1.156,1.116,1.077,1.039,1.0,0.961,0.923,0.884,0.845,0.805,0.766,0.727,0.688,0.65,0.613,0.579,0.547,0.52,0.496,0.475,0.459,0.446,0.435,0.427,0.421,0.416,0.413,0.412,0.411,0.412,0.413,0.416,0.419,0.423,0.429,0.435,0.443,0.452,0.463,0.476,0.491,0.509,0.53,0.555,0.584,0.618,0.658,0.704,0.755,0.812,0.873,0.936,1.0]], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [[2.527,2.519,2.498,2.467,2.429,2.384,2.335,2.283,2.228,2.171,2.111,2.05,1.986,1.921,1.853,1.782,1.709,1.633,1.553,1.47,1.383,1.292,1.197,1.1,1.0,0.9,0.804,0.713,0.632,0.562,0.504,0.456,0.419,0.388,0.364,0.344,0.328,0.315,0.304,0.295,0.288,0.282,0.276,0.272,0.269,0.266,0.264,0.263,0.263,0.263,0.264,0.267,0.271,0.276,0.283,0.293,0.307,0.324,0.347,0.376,0.411,0.453,0.499,0.548,0.6,0.651,0.703,0.754,0.805,0.854,0.903,0.952,1.0,1.048,1.097,1.146,1.196,1.247,1.3,1.354,1.411,1.471,1.534,1.601,1.672,1.748,1.829,1.916,2.007,2.102,2.198,2.29,2.373,2.441,2.49,2.518,2.527], [1.0,1.1,1.197,1.292,1.383,1.47,1.553,1.633,1.709,1.782,1.853,1.921,1.986,2.05,2.111,2.171,2.228,2.283,2.335,2.384,2.429,2.467,2.498,2.519,2.527,2.518,2.49,2.441,2.373,2.29,2.198,2.102,2.007,1.916,1.829,1.748,1.672,1.601,1.534,1.471,1.411,1.354,1.3,1.247,1.196,1.146,1.097,1.048,1.0,0.952,0.903,0.854,0.805,0.754,0.703,0.651,0.6,0.548,0.499,0.453,0.411,0.376,0.347,0.324,0.307,0.293,0.283,0.276,0.271,0.267,0.264,0.263,0.263,0.263,0.264,0.266,0.269,0.272,0.276,0.282,0.288,0.295,0.304,0.315,0.328,0.344,0.364,0.388,0.419,0.456,0.504,0.562,0.632,0.713,0.804,0.9,1.0]], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: curve, def: [[2.922,2.911,2.882,2.84,2.788,2.729,2.665,2.598,2.528,2.455,2.38,2.304,2.225,2.143,2.059,1.972,1.882,1.788,1.69,1.587,1.479,1.366,1.248,1.125,1.0,0.875,0.754,0.643,0.547,0.469,0.407,0.359,0.323,0.295,0.274,0.257,0.243,0.232,0.224,0.216,0.21,0.205,0.201,0.198,0.195,0.193,0.191,0.19,0.19,0.191,0.192,0.194,0.197,0.201,0.207,0.216,0.228,0.245,0.267,0.298,0.337,0.384,0.438,0.495,0.554,0.613,0.672,0.729,0.785,0.84,0.894,0.947,1.0,1.053,1.106,1.161,1.216,1.272,1.331,1.392,1.456,1.524,1.596,1.673,1.757,1.847,1.947,2.055,2.173,2.3,2.432,2.566,2.689,2.793,2.867,2.909,2.922], [1.0,1.125,1.248,1.366,1.479,1.587,1.69,1.788,1.882,1.972,2.059,2.143,2.225,2.304,2.38,2.455,2.528,2.598,2.665,2.729,2.788,2.84,2.882,2.911,2.922,2.909,2.867,2.793,2.689,2.566,2.432,2.3,2.173,2.055,1.947,1.847,1.757,1.673,1.596,1.524,1.456,1.392,1.331,1.272,1.216,1.161,1.106,1.053,1.0,0.947,0.894,0.84,0.785,0.729,0.672,0.613,0.554,0.495,0.438,0.384,0.337,0.298,0.267,0.245,0.228,0.216,0.207,0.201,0.197,0.194,0.192,0.191,0.19,0.19,0.191,0.193,0.195,0.198,0.201,0.205,0.21,0.216,0.224,0.232,0.243,0.257,0.274,0.295,0.323,0.359,0.407,0.469,0.547,0.643,0.754,0.875,1.0]], att: {strokeColor: '#2455e6', strokeWidth: 2.5, fixed: true}},
  {type: point, def: [1, 1], att: {size: 4, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: point, def: [0, 0], att: {size: 3, fixed: true, withLabel: false, fillColor: '#d1495b', strokeColor: '#d1495b'}},
  {type: text, def: [1.06, 1.08, '(1/γ, 1/b) = (1, 1)'], att: {fixed: true, fontSize: 13, anchorX: 'left', anchorY: 'bottom'}},
  {type: line, def: [[1, 0], [1, 3.0]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: line, def: [[0, 1], [3.0, 1]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#999999', strokeWidth: 1, fixed: true}},
  {type: text, def: [3.2, -0.15, 'R'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.17, 3.15, 'W'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [1, -0.15, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.15, '2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3, -0.15, '3'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.12, 1, '1'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.12, 2, '2'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [-0.12, 3, '3'], att: {fixed: true, fontSize: 13, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 58a** Computed phase plane of the predator–prey model with $\alpha=\delta=1$ and $b=\gamma=1$. Gray arrows show the direction of the flow (normalized length). The blue curves are level curves $H(R,W)=2.08$, $2.3$, $2.6$, and $2.85$ of the conserved quantity; they are closed orbits traversed counterclockwise around the equilibrium $(1,1)$.

```manim
const { Axes, Dot, DashedLine, Text, ParametricFunction, FadeIn, Create, ValueTracker, linear } = manim;

// Predator-prey model with alpha = delta = 1 and b = gamma = 1, solved with RK4.
const f = (R, W) => [R * (1 - W), W * (R - 1)];
const dt = 0.01, T = 13.0;
const ts = [0], Rs = [1.8], Ws = [1.0];
for (let k = 0; k < Math.round(T / dt); k++) {
  const R = Rs[k], W = Ws[k];
  const k1 = f(R, W), k2 = f(R + dt / 2 * k1[0], W + dt / 2 * k1[1]);
  const k3 = f(R + dt / 2 * k2[0], W + dt / 2 * k2[1]), k4 = f(R + dt * k3[0], W + dt * k3[1]);
  Rs.push(R + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]));
  Ws.push(W + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]));
  ts.push((k + 1) * dt);
}
const at = (arr, t) => { const i = Math.min(arr.length - 2, Math.floor(t / dt)); const u = t / dt - i; return arr[i] * (1 - u) + arr[i + 1] * u; };

// Left: phase plane. Right: R(t) and W(t).
const phase = new Axes({ xRange: [0, 2.5, 0.5], yRange: [0, 2.5, 0.5], xLength: 4.4, yLength: 4.4,
  axisConfig: { includeNumbers: true, decimalPlaces: 1 } }).shift([-4.1, -0.3, 0]);
const time = new Axes({ xRange: [0, 13, 1], yRange: [0, 2.5, 0.5], xLength: 6.2, yLength: 4.4,
  axisConfig: { includeNumbers: false } }).shift([3.0, -0.3, 0]);
const labs = [
  new Text({ text: 'rabbits R', fontSize: 22 }).moveTo(phase.c2p(1.25, 0)).shift([0, -0.85, 0]),
  new Text({ text: 'wolves W', fontSize: 22 }).moveTo(phase.c2p(0, 2.5)).shift([0.2, 0.4, 0]),
  new Text({ text: 'time t (two periods)', fontSize: 22 }).moveTo(time.c2p(6.5, 0)).shift([0, -0.5, 0]),
  new Text({ text: 'R(t)', fontSize: 24, color: '#ffff00' }).moveTo(time.c2p(13, 2.5)).shift([-1.6, 0.35, 0]),
  new Text({ text: 'W(t)', fontSize: 24, color: '#fc6255' }).moveTo(time.c2p(13, 2.5)).shift([-0.5, 0.35, 0]),
];
const eq = new Dot({ point: phase.c2p(1, 1), radius: 0.07, color: '#83c167' });
const eqLab = new Text({ text: 'equilibrium (1, 1)', fontSize: 20, color: '#83c167' }).moveTo(phase.c2p(1, 1)).shift([0.2, -0.35, 0]);
const one = new DashedLine({ start: time.c2p(0, 1), end: time.c2p(13, 1), color: '#83c167', strokeWidth: 1.5 });
scene.add(phase, time, ...labs, one);
await scene.play(new FadeIn(eq, { duration: 0.6 }), new FadeIn(eqLab, { duration: 0.6 }));

const orbit = new ParametricFunction({ func: (t) => [at(Rs, t), at(Ws, t)], tRange: [0, T], axes: phase, numSamples: 400, color: '#58c4dd', strokeWidth: 3 });
const rGraph = time.plot((t) => at(Rs, t), { xRange: [0, T], numSamples: 400, color: '#ffff00', strokeWidth: 3 });
const wGraph = time.plot((t) => at(Ws, t), { xRange: [0, T], numSamples: 400, color: '#fc6255', strokeWidth: 3 });

const tracker = new ValueTracker(0);
const pDot = new Dot({ point: phase.c2p(Rs[0], Ws[0]), radius: 0.08, color: '#ffffff' });
const rDot = new Dot({ point: time.c2p(0, Rs[0]), radius: 0.07, color: '#ffff00' });
const wDot = new Dot({ point: time.c2p(0, Ws[0]), radius: 0.07, color: '#fc6255' });
pDot.addUpdater((m) => { const t = tracker.getValue(); m.moveTo(phase.c2p(at(Rs, t), at(Ws, t))); });
rDot.addUpdater((m) => { const t = tracker.getValue(); m.moveTo(time.c2p(t, at(Rs, t))); });
wDot.addUpdater((m) => { const t = tracker.getValue(); m.moveTo(time.c2p(t, at(Ws, t))); });
scene.add(pDot, rDot, wDot);

await scene.play(
  new Create(orbit, { duration: 11, rateFunc: linear }),
  new Create(rGraph, { duration: 11, rateFunc: linear }),
  new Create(wGraph, { duration: 11, rateFunc: linear }),
  tracker.animateTo(T, { duration: 11, rateFunc: linear }),
);
pDot.clearUpdaters(); rDot.clearUpdaters(); wDot.clearUpdaters();
await scene.wait(2);
```

**Fig. 58b** Predator–prey motion for $\alpha=\delta=1$, $b=\gamma=1$, starting at $(R,W)=(1.8,1)$. Left: the state traces a closed orbit around the equilibrium $(1,1)$. Right: $R(t)$ and $W(t)$ oscillate with the same period, about $6.5$, and each wolf peak follows a rabbit peak.

> [!note]
> The handwritten source contains several slips that this note corrects without further comment. The first attempt at the next questioner distribution uses the column product $P\vec v^{\,T}$ (first entry written as $0.14$). The hitting-time substitution for $\tau_{13}$ uses $0.22$ in place of $0.2$ and ends with $23/0.9$. The constant-ratio result is written with the ratio, not its derivative, set to zero. The first koala equation omits the factor $K$. The first wolf equation has an extra minus sign before $\delta W$. A stray calculation of $E(p_1)$ for uniform $p_1,p_2$ on the logistic page belongs to no section and is omitted.

## Source

Kyle Kabasares, *Mathematical Modeling (Math 150, UC Merced 2017)*.

## Physical quantities

| Symbol | Unit | Quantity | Description |
| --- | --- | --- | --- |
| $R$ | 1 | Population | Number of animals in the isolated system. |
| $t$, $1/\alpha$ | $\unit{s}$ | Elapsed time | Time in the population model and time for one factor of $e$ of exponential growth, expressed in the chosen time unit. |
| $\alpha$ | $\unit{s^{-1}}$ | Population growth rate | Fractional rate of increase, expressed in the inverse of the chosen time unit. |
| $M$ | 1 | Carrying capacity | Population that the modeled resources can sustain at equilibrium. |
| $\beta$ | $\unit{s^{-1}}$ | Crowding coefficient | Coefficient of the quadratic reduction in growth when population is counted as a dimensionless number. |
| $t_0$ | $\unit{s}$ | Inflection time | Time at which the logistic population reaches half its carrying capacity. |
| $K$ | 1 | Koala population | Number of koalas in the competition model. |
| $\alpha_R$, $\alpha_K$ | $\unit{s^{-1}}$ | Species growth rates | Fractional growth rates when food is plentiful. |
| $M_R$, $M_K$ | 1 | Species carrying capacities | Equilibrium populations for rabbits and koalas in isolation. |
| $\beta_K$ | 1 | Capacity reduction per rabbit | Reduction in koala capacity per rabbit in the first proposed model. |
| $W$ | 1 | Wolf population | Number of predators in the rabbit and wolf model. |
| $\delta$ | $\unit{s^{-1}}$ | Wolf decline rate | Fractional rate of decline in the absence of prey. |
| $b$ | 1 | Predator effect coefficient | Reciprocal of the wolf count at which the rabbit growth term vanishes. |
| $\gamma$ | 1 | Prey effect coefficient | Reciprocal of the rabbit count at which the wolf growth term vanishes. |

---
title: "Convergence tests in worked series problems"
---

> [!TLDR]
> These worked lecture problems apply the term, integral, comparison, alternating-series, ratio, and root tests to specific series. A decision table at the end helps to select a test.

## Worked lecture material

### 11.1 Sequences

**Monotonic sequence theorem.** A sequence that is monotonic (always increasing or always decreasing) and bounded converges. For example, an increasing sequence that never exceeds some number $M$ has a limit $L\le M$. See [[09.01 Sequences]] for the proof. The Maclaurin series of $\cos x$, $\sin x$, and $e^x$ are in [[Convergence tests and Taylor series problems]] and [[09.06 Taylor and Maclaurin expansions]].

**Example.** The sequence $1/3,1/9,1/27,\ldots$ has general term $a_n=1/3^n$, where $n$ is the index.

$$
\lim_{n\to\infty}a_n=\lim_{n\to\infty}\frac1{3^n}=\boxed{0}.
$$

**Example.**

$$
\lim_{n\to\infty}\frac{n^3+3n}{4n^3+5}=\boxed{\frac14}.
$$

### 11.2 Series

#### Geometric series

The partial sum of the first $n$ terms is

$$
s_n=a+ar+ar^2+\cdots+ar^{n-1}=\sum_{k=1}^{n}ar^{k-1}.
$$

The series converges for $|r|<1$, and its sum is

$$
\sum_{n=1}^\infty ar^{n-1}=\frac{a}{1-r}.
$$

For $a\ne0$, the series diverges when $|r|\ge1$, for both signs of $r$. The reason is that the terms $ar^{n-1}$ do not tend to zero.

#### Telescoping sum

Show that $\sum_{n=1}^\infty 1/[n(n+1)]$ converges and find its sum. Each term is $1/n-1/(n+1)$, giving the partial sum $S_n=1-1/(n+1)$.

$$
S=\lim_{n\to\infty}S_n
=\lim_{n\to\infty}\left(1-\frac1{n+1}\right)
=1-0=\boxed{1}.
$$

**Example.** For $\sum_{n=1}^\infty n^2/(5n^2+4)$,

$$
\lim_{n\to\infty}a_n=\lim_{n\to\infty}\frac{n^2}{5n^2+4}
=\frac15\ne0.
$$

The series diverges by the test for divergence.

**Example.** For $\sum_{n=1}^\infty1/n$, the terms satisfy $\lim_{n\to\infty}1/n=0$, so the test for divergence is inconclusive.

#### Testing series for convergence

Many series lack a closed-form sum like that of a geometric series. For a convergent series in such cases, use a partial sum to approximate the infinite sum.

### 11.3 Integral test

For $a_n=f(n)$ with $f$ continuous, positive, and decreasing on $[1,\infty)$, the series $\sum_{n=1}^\infty a_n$ converges if $\int_1^\infty f(x)\,dx$ converges and diverges if the integral diverges.

#### $p$-series

The series $\sum_{n=1}^\infty 1/n^p$ converges for $p>1$ and diverges for $p\le1$.

#### Error estimation

Suppose $f(k)=a_k$, where $f$ is continuous, positive, and decreasing for $x\ge n$, and the series $\sum a_k$ converges to $S$. If $R_n=S-s_n$, then

$$
\int_{n+1}^{\infty} f(x)\,dx\le R_n\le \int_n^{\infty} f(x)\,dx.
$$

![[Kyle Kabasares - Integral Calculus - Integral test remainder rectangles.png|**Fig. 47** The first two unit-width rectangles of the tail have heights $a_{n+1}$ and $a_{n+2}$. They lie beneath the decreasing curve, illustrating the upper integral bound.]]

$$
s_n=a_1+a_2+\cdots+a_n,\qquad
R_n=a_{n+1}+a_{n+2}+\cdots,\qquad
S=s_n+R_n.
$$

**Example.** How many terms suffice to approximate $\pi^2$ with absolute error below $0.0005$? Use

$$
\sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}{6},
\qquad
S=\sum_{n=1}^\infty\frac6{n^2}=\pi^2.
$$

For $R_n=S-S_n$, impose the sufficient condition $R_n<\int_n^\infty 6x^{-2}\,dx<0.0005$.

$$
\int_n^\infty\frac6{x^2}\,dx
=\lim_{a\to\infty}\left[-\frac6x\right]_n^a
=\lim_{a\to\infty}\left(-\frac6a+\frac6n\right)
=\frac6n.
$$

Thus $6/0.0005<n$, giving $\boxed{12000<n}$ as the condition on the upper bound. The numerical partial sum is $\sum_{n=1}^{12000}6/n^2\approx9.86910$, close to $\pi^2\approx9.86960$. At $n=12000$ the upper bound equals $0.0005$. The actual remainder is strictly smaller than the bound because the integrand strictly decreases, so $n=12000$ terms are also sufficient.

The lower bound shows that the estimate is not wasteful: $R_n\ge\int_{n+1}^\infty 6x^{-2}\,dx=6/(n+1)$. Thus about $12000$ terms are really necessary. Fig. 47b shows why the remainder lies below the integral.

```graph
bounds: [1.3, 1.75, 8.7, -0.28]
height: 360
width: 700
drag: false
showNavigation: false
keepAspectRatio: false
defaultAxes:
  x:
    withLabel: false
  y:
    withLabel: false
elements: [
  {type: polygon, def: [[2, 0], [3, 0], [3, 0.6667], [2, 0.6667]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[3, 0], [4, 0], [4, 0.375], [3, 0.375]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[4, 0], [5, 0], [5, 0.24], [4, 0.24]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[5, 0], [6, 0], [6, 0.1667], [5, 0.1667]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[6, 0], [7, 0], [7, 0.1224], [6, 0.1224]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: polygon, def: [[7, 0], [8, 0], [8, 0.0938], [7, 0.0938]], att: {fillColor: '#f59e0b', fillOpacity: 0.35, borders: {strokeColor: '#b45309', strokeWidth: 1.5}, vertices: {visible: false}, fixed: true}},
  {type: functiongraph, def: [f:6/x**2, 1.85, 8.5], att: {strokeColor: '#2455e6', strokeWidth: 3, fixed: true}},
  {type: line, def: [[2, 0], [2, 1.5]], att: {straightFirst: false, straightLast: false, dash: 2, strokeColor: '#555555', strokeWidth: 1.5, fixed: true}},
  {type: text, def: [2.3, 1.4, 'f(x) = 6/x²'], att: {fixed: true, fontSize: 16, anchorX: 'left', anchorY: 'middle', strokeColor: '#2455e6'}},
  {type: text, def: [2.5, 0.33, 'a₃'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [3.5, 0.19, 'a₄'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [4.5, 0.12, 'a₅'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [5.5, 0.083, 'a₆'], att: {fixed: true, fontSize: 14, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [2, -0.16, 'n = 2'], att: {fixed: true, fontSize: 15, anchorX: 'middle', anchorY: 'middle'}},
  {type: text, def: [8.55, -0.16, 'x'], att: {fixed: true, fontSize: 16, anchorX: 'middle', anchorY: 'middle'}}
]
```

**Fig. 47b** Remainder bound for $a_k=6/k^2$ with $n=2$. The rectangle on $[k-1,k]$ has the height $a_k=f(k)$ of its right endpoint. All rectangles lie below the decreasing curve, so $R_n=a_{n+1}+a_{n+2}+\cdots<\int_n^\infty f(x)\,dx=6/n$.

#### Comparison test

Suppose $\sum a_n$ and $\sum b_n$ have positive terms.

1. If $\sum b_n$ converges and $a_n\le b_n$ for all $n$, then $\sum a_n$ converges.
2. If $\sum b_n$ diverges and $a_n\ge b_n$ for all $n$, then $\sum a_n$ diverges.

#### Part 1

Let $\sum b_n=b_1+b_2+b_3+\cdots$ be the known series and $\sum a_n=a_1+a_2+a_3+\cdots$ the series being tested. Both have positive terms. If $b_n>a_n$ for all $n$ and $\sum b_n$ converges, then $\sum a_n$ converges.

![[Kyle Kabasares - Integral Calculus - Comparison test upper bound sketch.png|**Fig. 48** The drawing places the smaller series $\sum a_n$ inside the convergent comparison series $\sum b_n$.]]

#### Part 2

If $b_n<a_n$ for all $n$ and $\sum b_n$ diverges, then $\sum a_n$ diverges.

![[Kyle Kabasares - Integral Calculus - Comparison test lower bound sketch.png|**Fig. 49** The drawing places the divergent comparison series $\sum b_n$ inside the larger series $\sum a_n$.]]

**Example.** For $a_n=n/(2n^3+1)$, use

$$
b_n=\frac{n}{2n^3}=\frac12\frac1{n^2}.
$$

The series $\sum b_n$ converges by the $p$-series rule with $p=2$. Cross-multiplying $n/(2n^3)>n/(2n^3+1)$ gives $n(2n^3+1)>2n^4$, which reduces to $n>0$. Therefore $a_n<b_n$ for every $n\ge1$ and $\sum_{n=1}^\infty a_n$ converges by comparison.

**Example.** For $\sum_{n=2}^\infty n^3/(n^4-1)$, compare with $b_n=n^3/n^4=1/n$. The comparison series is a divergent $p$-series with $p=1$. For $n\ge2$ both denominators are positive, and

$$
\frac{n^3}{n^4-1}>\frac{n^3}{n^4}
\quad\Longleftrightarrow\quad
n^7>n^7-n^3
\quad\Longleftrightarrow\quad
0>-n^3.
$$

Thus $a_n>b_n$ and $\sum a_n$ diverges by comparison.

#### Limit comparison test

Suppose $\sum a_n$ and $\sum b_n$ are series with positive terms. If $\lim_{n\to\infty}a_n/b_n=c$, where $c$ is finite and positive, both series converge or both diverge.

**Example.** Test $\sum_{n=1}^\infty n^3/(n^4+1)$ against the harmonic series $\sum 1/n$. For large $n$, the term $n^3/(n^4+1)$ behaves like $n^3/n^4=1/n$, so use $a_n=n^3/(n^4+1)$ and $b_n=1/n$. A direct comparison fails here because $a_n<b_n$ and $\sum b_n$ diverges. The limit comparison gives

$$
\lim_{n\to\infty}\frac{n^3}{n^4+1}\frac{n^4}{n^3}
=\lim_{n\to\infty}\frac{n^4}{n^4+1}
=\lim_{n\to\infty}\frac{1}{1+1/n^4}
=\boxed{1}.
$$

The limit is finite and positive, and $\sum 1/n$ diverges. Therefore $\sum_{n=1}^\infty n^3/(n^4+1)$ also diverges.

**Example.** Test the series

$$
\frac15+\frac18+\frac1{11}+\frac1{14}+\cdots
=\sum_{n=1}^\infty\frac1{3n+2}.
$$

Use $a_n=1/(3n+2)$ and $b_n=1/(3n)$. The series $\sum b_n=\frac13\sum 1/n$ diverges, and $a_n<b_n$ for all $n\ge1$. Direct comparison with this upper bound is inconclusive.

![[Kyle Kabasares - Integral Calculus - Inconclusive comparison with harmonic series.png|**Fig. 50** The series being tested lies inside the divergent upper comparison series in the sketch.]]

The limit comparison gives

$$
\lim_{n\to\infty}\frac{a_n}{b_n}
=\lim_{n\to\infty}\frac{3n}{3n+2}
=\lim_{n\to\infty}\frac3{3+2/n}=1>0.
$$

Therefore $\sum a_n$ diverges by limit comparison.

**Example.** Compare $\sum_{n=1}^\infty\sqrt{n^2-1}/(n^3+2n^2+5)$ with the convergent series $\sum \sqrt{n^2}/n^3=\sum 1/n^2$.

$$
\begin{aligned}
\lim_{n\to\infty}\frac{a_n}{b_n}
&=\lim_{n\to\infty}\frac{\sqrt{n^2-1}}{n^3+2n^2+5}
\frac{n^3}{\sqrt{n^2}}\\
&=\lim_{n\to\infty}\sqrt{\frac{n^2-1}{n^2}}\,
\frac1{1+2/n+5/n^3}
=1\cdot1=\boxed{1}>0.
\end{aligned}
$$

The given series converges by limit comparison on the tail $n\ge2$.

**Example.** Compare $\sum_{n=1}^\infty 9^n/(10^n-3)$ with $\sum_{n=1}^\infty 9^n/10^n=\sum_{n=1}^\infty(9/10)^n$, a convergent geometric series with $|r|=9/10<1$.

$$
\lim_{n\to\infty}\frac{9^n}{10^n-3}\frac{10^n}{9^n}
=\lim_{n\to\infty}\frac{10^n}{10^n-3}
=\lim_{n\to\infty}\frac1{1-3/10^n}
=1>0.
$$

The given series converges by limit comparison.

#### Alternating series test

Suppose $b_n>0$ in the alternating series

$$
\sum_{n=1}^\infty(-1)^{n-1}b_n=b_1-b_2+b_3-b_4+\cdots.
$$

If $b_{n+1}\le b_n$ for all $n$ and $\lim_{n\to\infty}b_n=0$, then the series converges. The first partial sums are

$$
S_1=b_1,\qquad S_2=b_1-b_2,\qquad S_3=b_1-b_2+b_3.
$$

The partial sums tend to $L$ as $n\to\infty$.

![[Kyle Kabasares - Integral Calculus - Alternating partial sums around the limit.png|**Fig. 51** The changes in successive partial sums have decreasing magnitudes, and the sums approach the line labeled $L$.]]

**Example.** The alternating harmonic series is

$$
\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n}
=\sum_{n=1}^\infty(-1)^{n-1}\frac1n
=1-\frac12+\frac13-\frac14+\frac15-\cdots.
$$

For $b_n=1/n$, we have $b_{n+1}=1/(n+1)<1/n=b_n$. Equivalently, $f(x)=1/x$ has $f'(x)=-1/x^2<0$ for $x>0$. Also, $\lim_{n\to\infty}b_n=0$. The series converges by the alternating series test. Its sum is $\ln 2$.

**Example.** Consider $\sum_{n=1}^\infty(-1)^{n-1}3n/(4n-1)$, with $b_n=3n/(4n-1)$. Check whether $b_{n+1}<b_n$.

$$
\begin{aligned}
\frac{3(n+1)}{4(n+1)-1}<\frac{3n}{4n-1}
&\quad\Longleftrightarrow\quad (3n+3)(4n-1)<3n(4n+3)\\
&\quad\Longleftrightarrow\quad 12n^2+9n-3<12n^2+9n\\
&\quad\Longleftrightarrow\quad -3<0.
\end{aligned}
$$

The magnitudes decrease, but

$$
\lim_{n\to\infty}b_n
=\lim_{n\to\infty}\frac{3}{4-1/n}
=\frac34\ne0.
$$

The alternating series test gives no conclusion. Use the test for divergence instead, on

$$
a_n=(-1)^{n-1}\frac{3n}{4n-1}.
$$

The factor $3n/(4n-1)$ tends to $3/4$. The factor $(-1)^{n-1}$ is $1$ on odd indices and $-1$ on even indices. Consequently,

$$
\lim_{k\to\infty}a_{2k-1}=\frac34,\qquad
\lim_{k\to\infty}a_{2k}=-\frac34.
$$

The term limit does not exist, so $\sum a_n$ diverges. The two subsequences are necessary because $(-1)^{n-1}$ itself has no limit, so we cannot write the term limit as a product of two limits.

**Example.** Test $\sum_{n=1}^\infty(-1)^{n-1}n^2/(n^3+1)$ for convergence. Let $b_n=n^2/(n^3+1)$. To check whether $b_{n+1}<b_n$, cross-multiply the positive denominators.

$$
\frac{(n+1)^2}{(n+1)^3+1}<\frac{n^2}{n^3+1}
\quad\Longleftrightarrow\quad
(n^3+1)(n+1)^2<n^2[(n+1)^3+1].
$$

Expanding both sides gives

$$
n^5+2n^4+n^3+n^2+2n+1
<n^5+3n^4+3n^3+2n^2.
$$

After canceling common terms, this is $n^2+2n+1<n^4+2n^3+2n^2$. It holds for $n\ge1$, so $b_{n+1}<b_n$.

A second method checks that the terms eventually decrease: differentiate $f(x)=x^2/(x^3+1)$.

$$
\begin{aligned}
f'(x)
&=\frac{2x(x^3+1)-3x^2\cdot x^2}{(x^3+1)^2}\\
&=\frac{2x^4+2x-3x^4}{(x^3+1)^2}
=\frac{2x-x^4}{(x^3+1)^2}.
\end{aligned}
$$

The derivative is negative for $x>\sqrt[3]{2}$. Also,

$$
\lim_{n\to\infty}b_n
=\lim_{n\to\infty}\frac{1/n}{1+1/n^3}=0.
$$

The series converges by the alternating series test.

#### Alternating series estimation theorem

If $S=\sum_{n=1}^\infty(-1)^{n-1}b_n$, $0\le b_{n+1}\le b_n$, and $b_n\to0$, then the error after $n$ terms satisfies $|R_n|=|S-S_n|\le b_{n+1}$.

The reason is that the partial sums jump alternately above and below $S$, and each jump is smaller than the previous one (Fig. 51). Thus $S$ always lies between two consecutive partial sums $S_n$ and $S_{n+1}$, which differ by $b_{n+1}$.

#### Alternating-series remainder

Write $\sum_{n=1}^\infty(-1)^{n-1}b_n=b_1-b_2+b_3-b_4+\cdots$, where the magnitudes decrease to zero. The first partial sums are

$$
S_1=b_1,\qquad S_2=b_1-b_2,\qquad S_3=b_1-b_2+b_3.
$$

After three terms the error satisfies $|R_3|=|S-S_3|\le b_4$. In general,

$$
|R_n|=|S-S_n|\le b_{n+1}.
$$

**Example.** Estimate $\ln 2$ to the stated tolerance of $0.0005$. Use

$$
\ln 2=\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n},\qquad
b_n=\frac1n,\qquad b_{n+1}=\frac1{n+1}.
$$

Solve the strict inequality $b_{n+1}<0.0005$:

$$
\frac1{n+1}<0.0005
\quad\Longleftrightarrow\quad
n+1>2000
\quad\Longleftrightarrow\quad
\boxed{n>1999}.
$$

Thus $2000$ terms suffice for that strict bound. For the non-strict bound $\frac1{n+1}\le0.0005$, $1999$ terms suffice.

#### Absolute and conditional convergence

1. A series $\sum a_n$ is **absolutely convergent** if $\sum |a_n|$ converges.
2. A series $\sum a_n$ is **conditionally convergent** if it converges while $\sum |a_n|$ diverges.

The positive series $\sum 1/n^2$ converges absolutely by the $p$-series rule. The alternating harmonic series with $a_n=(-1)^{n-1}/n$ converges, while $\sum|a_n|=\sum 1/n$ diverges. It converges conditionally.

If $\sum |a_n|$ converges, then $\sum a_n$ converges. The proof uses

$$
0\le |a_n|-a_n\le 2|a_n|.
$$

The left bound is attained when $a_n\ge0$, and the right bound is attained when $a_n\le0$.

#### Absolute convergence

For $a_n=(-1)^n/n^2$, the magnitudes are $|a_n|=1/n^2$, whose sum converges.

#### Proof

Let $M=\sum_{n=1}^\infty |a_n|$ and $b_n=|a_n|-a_n$. The series $\sum 2|a_n|$ converges to $2M$. Since $0\le b_n\le2|a_n|$, comparison gives convergence of $\sum b_n$ to some $L$. For finite partial sums,

$$
\sum_{n=1}^{N}a_n=\sum_{n=1}^{N}|a_n|-\sum_{n=1}^{N}b_n.
$$

Taking limits gives $\boxed{\sum_{n=1}^\infty a_n=M-L}$.

**Example.** For $\sum_{n=1}^\infty \cos(n)/n^2$, the inequality $-1\le\cos n\le1$ implies

$$
0\le\frac{|\cos n|}{n^2}\le\frac1{n^2}.
$$

The upper series is a convergent $p$-series, so $\sum|\cos(n)/n^2|$ converges by comparison. The original series converges absolutely.

#### Ratio test

Let $L=\lim_{n\to\infty}|a_{n+1}/a_n|$, assuming the ratios are defined for sufficiently large $n$.

1. If $L<1$, then $\sum_{n=1}^\infty a_n$ converges absolutely.
2. If $L>1$ or $L=+\infty$, then the series diverges.
3. If $L=1$, the ratio test is inconclusive.

#### Proof of the second case

For large enough $n$, the ratio is greater than $1$, so $|a_{n+1}|>|a_n|$. The magnitudes are eventually bounded below by a positive term, so the terms fail to tend to zero and the series diverges.

**Example.** Test $\sum_{n=1}^\infty(-1)^n n^3/n!$. The consecutive terms are

$$
a_n=\frac{(-1)^n n^3}{n!},\qquad
a_{n+1}=\frac{(-1)^{n+1}(n+1)^3}{(n+1)!}.
$$

$$
\begin{aligned}
\left|\frac{a_{n+1}}{a_n}\right|
&=\left|\frac{(-1)^{n+1}}{(-1)^n}\frac{(n+1)^3}{n^3}
\frac{n!}{(n+1)!}\right|\\
&=|-1|\left(\frac{n+1}{n}\right)^3\frac{n!}{(n+1)!}.
\end{aligned}
$$

#### Factorial series

Since $(n+1)!=(n+1)n!$, cancel $n!$ in the ratio from [[#Ratio test|the section on Ratio test]].

$$
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
=\lim_{n\to\infty}\left(\frac{n+1}{n}\right)^3\frac{1}{n+1}
=1\cdot0=0.
$$

The series converges absolutely by the ratio test.

**Example.** For $\sum_{n=1}^\infty(-1)^n/\sqrt n$,

$$
a_n=\frac{(-1)^n}{\sqrt n},\qquad a_{n+1}=\frac{(-1)^{n+1}}{\sqrt{n+1}}.
$$

$$
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
=\lim_{n\to\infty}\sqrt{\frac{n}{n+1}}=1.
$$

The ratio test is inconclusive.

**Example.** For $\sum_{n=1}^\infty(-1)^ne^n/n^3$, the consecutive terms are $a_n=(-1)^ne^n/n^3$ and $a_{n+1}=(-1)^{n+1}e^{n+1}/(n+1)^3$.

$$
\begin{aligned}
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
&=\lim_{n\to\infty}\left|\frac{(-1)^{n+1}}{(-1)^n}\frac{e^{n+1}}{e^n}\frac{n^3}{(n+1)^3}\right|\\
&=1\cdot e\cdot1=e>1.
\end{aligned}
$$

The series diverges by the ratio test. The test for divergence also applies. Three applications of l'Hôpital's rule give

$$
\lim_{x\to\infty}\frac{e^x}{x^3}
=\lim_{x\to\infty}\frac{e^x}{3x^2}
=\lim_{x\to\infty}\frac{e^x}{6x}
=\lim_{x\to\infty}\frac{e^x}{6}=+\infty.
$$

Thus $|a_n|\to+\infty$, so the terms fail to tend to zero. We take the limit of the magnitude $|a_n|$ because the factor $(-1)^n$ has no limit.

#### Root test

Let $L=\lim_{n\to\infty}\sqrt[n]{|a_n|}$. The absolute value lets the test apply to series with terms of any sign. See also [[Sequences, series tests, and power-series review#Tests for convergence and divergence|the section on Tests for convergence and divergence]].

1. If $L<1$, then $\sum_{n=1}^\infty a_n$ converges absolutely.
2. If $L>1$, then the series diverges.
3. If $L=1$, the test is inconclusive.

**Example.** Test $\sum_{n=1}^\infty\left(\frac{2n+3}{3n+2}\right)^n$. The base tends to $2/3$, suggesting the convergent geometric series with ratio $2/3$. For the root test,

$$
\sqrt[n]{|a_n|}=\frac{2n+3}{3n+2},
\qquad
\lim_{n\to\infty}\frac{2n+3}{3n+2}=\frac23<1.
$$

The series converges by the root test.

### 11.7 Testing series

Go through the table from top to bottom. Use the first row that matches the series.

| Feature of the series | Test to try | Reason |
| --- | --- | --- |
| $a_n\not\to0$ | Test for divergence | A series whose terms do not tend to zero diverges. |
| $a_n$ is similar to $1/n^p$ or $ar^n$ | Comparison or limit comparison with a $p$-series or a geometric series | The behavior of the known series is clear. |
| $a_n=(-1)^{n}b_n$ with $b_n>0$ | Alternating series test (first check absolute convergence) | It needs only $b_n$ decreasing and $b_n\to0$. |
| $a_n$ contains factorials or constants to the power $n$ | Ratio test | The ratio $a_{n+1}/a_n$ simplifies. |
| $a_n=(b_n)^n$ | Root test | The $n$th root removes the power. |
| $a_n=f(n)$ and $\int f(x)\,dx$ is easy | Integral test | Use it as a last resort. $f$ must be positive and decreasing. |

For a rational function of $n$, the ratio test always gives the inconclusive limit $1$. Use a comparison test instead.

**Method for each example**

1. Inspect the series and predict whether it converges or diverges.
2. Identify a test.
3. List the conditions of the test.
4. Apply the test.

For $\sum_{n=1}^\infty (n-1)/(2n+1)$, the term limit is $\lim_{n\to\infty}(n-1)/(2n+1)=1/2\ne0$. The series diverges by the test for divergence.

For $\sum_{n=1}^\infty ne^{-n^2}$, use the integral test. The function $f(x)=xe^{-x^2}$ is positive and decreasing for $x\ge1$, and $\int_1^\infty xe^{-x^2}\,dx=1/(2e)$ is finite. Therefore the series converges. The full solution is in [[Power-series intervals and convergence practice#Integral test for series]].

For $\sum_{n=1}^\infty(-1)^{n-1}n/(n^2+1)$, the magnitudes $b_n=n/(n^2+1)$ behave like $1/n$ for large $n$. The alternating series test applies: $b_n$ decreases because $f(x)=x/(x^2+1)$ has $f'(x)=(1-x^2)/(x^2+1)^2\le0$ for $x\ge1$, and $b_n\to0$. The series converges. It converges only conditionally because $\sum b_n$ diverges by limit comparison with $\sum 1/n$.

**Example.** For $\sum_{n=1}^\infty(-1)^n/n!$, the consecutive terms are $a_n=(-1)^n/n!$ and $a_{n+1}=(-1)^{n+1}/(n+1)!$. The ratio test gives

$$
\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|
=\lim_{n\to\infty}\frac{n!}{(n+1)!}
=\lim_{n\to\infty}\frac1{n+1}=0<1.
$$

The series converges absolutely.

**Example.** For $\sum_{n=1}^\infty\cos(2n)/(2+3^n)$, compare the absolute values of the terms with a geometric series.

$$
\left|\frac{\cos(2n)}{2+3^n}\right|
\le\frac1{2+3^n}\le\frac1{3^n}.
$$

Since $\sum_{n=1}^\infty 1/3^n$ converges with common ratio $1/3$, the original series converges absolutely.

## Source

Kyle Kabasares, *Calculus II - Integral Calculus (Math 22, UC Merced 2013)*.

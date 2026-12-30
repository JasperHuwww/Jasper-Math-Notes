# A centred return count on arbitrary partial Latin squares

**Later results.** [Cyclic symmetric](cyclic-symmetric.md) removes all repeated letters at half length at least five for the symmetric statistic. [Pattern compression](pattern-compression.md) gives both signs at general density. [Return covariance](return-covariance.md) permits a diverging symmetric trace.

[PROOF, local draft] No quotient, completion, degree regularity or group structure is required. This refines the diagnostic in [partial-trace.md](partial-trace.md) by removing all lower-coordinate contributions at the starting state. It was suggested by the projection argument of [two-row-test.md](two-row-test.md). There is no claim of an upper bound on this signed count in arbitrary squares.

## 1. Statistic and dichotomy

Let the three parts of a partial Latin square have size $n\ge3$. Fix one orientation and denote the corresponding partial matching moves by $T_s$ as in [half-walks.md](half-walks.md). For any even word $w$ in the symbols, the row track is a partial injection $R_w$ on the rows, and the column track is a partial injection $C_w$ on the columns. They result from alternating the forward matchings with inverse matchings or vice versa. A point is in the domain only when every required step exists. For a partial injection $\pi$ put
$$
d=|\operatorname{dom}\pi|,\qquad
f=|\{i:\pi i=i\}|,\qquad
e=|\operatorname{dom}\pi\cap\operatorname{im}\pi|.
$$
Use $(d)_2=d(d-1)$ and the score
$$
H_n(\pi)=(f)_2-
\frac{2((n-1)f(d-1)+e-f)}{n(n-2)}
+\frac{(d)_2}{(n-1)(n-2)}.
\tag{1}
$$
In a full square this simplifies to $f^2-3f+1$. The statistic at length $2l$ is
$$
\mathcal R_l=\mathbb E_{w\in[n]^{2l}} H_n(R_w)H_n(C_w).
\tag{2}
$$
Individual summands may have either sign.

**Dichotomy.** Fix $l\ge1$ and $\kappa>0$. There is $c=c(l,\kappa)>0$ such that at all sufficiently large orders, either every marked subset of size at least $\kappa n^2$ has at least $cn^3$ nontrivial ordered boxes of the given orientation, or $\mathcal R_l\ge c$. In particular a dense system with $o(n^3)$ configurations has a positive lower bound in each orientation. The same holds if in (2) we give zero weight to words having a repeated neighbour **within** the first $l$ positions or **within** the last $l$ positions. The two joins are left unrestricted and the denominator stays $n^{2l}$.

The length-ten case $l=5$ is of particular interest. For short words even unstructured returns can have a large contribution. The criterion has no asymptotic subtraction error involving a possibly large uncentred trace.

## 2. Exact projection formula

Let $\Omega=\{(i,j):i\ne j\}$ with uniform measure. On this space let $P$ project orthogonally to the functions of zero sum along **each** row and **each** column, i.e. onto the orthogonal complement of sums $u(i)+v(j)$. In the point basis its kernel, applied by ordinary matrix multiplication, is
$$
P_{ij,kl}=1_{i=k}1_{j=l}
-\frac{(n-1)(1_{i=k}+1_{j=l})+1_{i=l}+1_{j=k}}{n(n-2)}
+\frac1{(n-1)(n-2)} .
\tag{3}
$$
Indeed any function in the desired space is fixed. Each row or column sum of the output is zero, by summing (3) over one free index excluding the other. The matrix is symmetric, proving the formula.

Let $U_\pi$ act on $\Omega$ by the simultaneous partial permutation $(i,j)\mapsto(\pi i,\pi j)$, zero on undefined inputs. Then
$$
\operatorname{tr}(P U_\pi)=H_n(\pi).
$$
For the first term of (3) both indices must be fixed. The same-coordinate indicators contribute $2f(d-1)$. The crossed indicators contribute $2(e-f)$ since $i=\pi j$ requires $\pi j$ to be in the domain and different from $j$. This explains the overlap correction in (1).

On $\Omega_{\rm row}\times\Omega_{\rm col}$ let $W$ denote the average simultaneous move on the two row and two column coordinates, and set $E=P\otimes P$. All norms are normalized and traces are ordinary matrix traces. For partial squares $W$ is self-adjoint but need not commute with $E$. By expanding the word,
$$
\mathcal R_l=\operatorname{tr}(E W^{2l}E)=\|W^l E\|_{\rm HS}^2\ge0.
\tag{4}
$$
The equality holds because a defined composition on the four coordinates of an even word has the product form $U_{R_w}\otimes U_{C_w}$. For the restricted variant replace $W^l$ by $V_l$, the average of length-$l$ words with an internal adjacent repeat given value zero, still normalized by $n^l$. Reversal preserves the restriction and the trace now expands as $\|V_l E\|_{\rm HS}^2$. The union bound on the omitted words gives
$$
\|V_l-W^l\|_{\rm op}\le(l-1)/n.
\tag{5}
$$
This compares operator norms only. Replacing the Hilbert–Schmidt norms at that cost without a dimension factor would be unjustified.

## 3. Small centred returns imply counting

Write $s=\mathcal R_l$ or its restricted variant. For any unit vector $g$ in the range of $E$, (4)–(5) and Jensen on the spectral measure of $g$ imply
$$
\|Wg\|_2^l\le\|W^l g\|_2\le\sqrt s+(l-1)/n .
\tag{6}
$$
There is no assertion that the spectral measure is supported on that range.

For real $|k|\le1$ on all cells put $h=\Box k$, the product at the four corners, and
$$
t=\mathbb E_{i,i',j,j'} h=\|k\|_{\square}^4
\le 4\|k\|_{\rm cut}/n^2
$$
using unrestricted independent indices and the unnormalized rectangle cut norm. The bound follows by fixing a row and a column and expanding two signed tests by layer cake. On distinct pairs we claim
$$
\|(I-E)h\|_2^2\le 8t+O(1/n).
\tag{7}
$$
For example, average the first row $i$ holding $i',j,j'$ fixed. The factor involving $i'$ is bounded by one and the other factor averages to $\mathbb E_i k(i,j)k(i,j')$ up to $O(1/n)$ from the exclusion. Its mean square over $j\ne j'$ is at most $t+O(1/n)$. The three other single-coordinate averages satisfy the same bound.

To convert these four estimates into (7), the orthogonal projection onto sums of two single-index functions on $\Omega$ has squared norm on an input $u$ bounded by twice the sum of the squared norms of its two conditional means. Indeed for centred single-index functions the correlation between the two positions is $-1/(n-1)$ times their usual inner product. The squared norm of $v(i)+w(j)$ is therefore at least $(1-1/(n-1))(\|v\|_2^2+\|w\|_2^2)$ for centred functions. Assign any constant to the first component, and use duality and Cauchy–Schwarz. This argument also holds with the other pair fixed. Finally $I-P\otimes P\preceq (I-P)\otimes I+I\otimes(I-P)$ in positive semidefinite order. This proves (7).

The full rectangle walk $\widetilde W$ has an invariant exceptional set of repeated sides of measure at most $2/n$. Equations (6)–(7) yield
$$
\|\widetilde W\Box k\|_2
\le (\sqrt s+(l-1)/n)^{1/l}
     +\sqrt{8t+O(1/n)}+O(n^{-1/2}).
\tag{8}
$$
If the dichotomy failed along a sequence, $s\to0$ and the marked box density would tend to zero. The diagonal Cauchy–Schwarz estimate in [partial-trace.md](partial-trace.md) bounds the normalized count with one diagonal test $k$ by the fourth root of (8). This gives (C) with a fixed modulus tending to zero and a vanishing additive error. The partial version of [one-part counting](one-part-counting.md), detailed at the end of the partial-trace note, contradicts the marked density. This proves the dichotomy for both variants.

## 4. Seven surviving sign patterns at the half-density borderline

Assume now the hypotheses of [half-walks.md](half-walks.md). Then for both versions,
$$
\liminf \mathcal R_l\ge 7\cdot 2^{-8l}.
\tag{9}
$$
This bound is on the signed statistic (2). It is not obtained by subtracting lower bounds from the sixteen-mode uncentred estimate.

Indeed let $S=2F-1$ be the occupancy sign in this projection. For $D\subset[2]\times[2]$ use the monomial $h_D=\prod_{(u,v)\in D}S(i_u,j_v)$. By [half-walks §2](half-walks.md) the sixteen monomials are asymptotically orthonormal, and $Wh_D=2^{-4}(-1)^{|D|}h_{D^t}+o_{L^2}(1)$. Exactly seven $D$ meet both rows and both columns, namely two matchings, four three-edge sets and the full rectangle. For each of these $Eh_D=h_D+o_{L^2}(1)$. In fact averaging one vertex involves either one sign with vanishing mean square of its line bias or two signs with vanishing mean square of their common correlation. Both follow from vanishing cut discrepancy by counting a two-edge path or a four-cycle. Excluding repeats costs $O(1/n)$. Apply the projection argument from (7).

Orthogonalize these seven projected vectors, changing them by $o(1)$ in norm since their Gram matrix tends to the identity. Applying $W^l$, or $V_l$ by (5), gives seven vectors of norm $2^{-4l}+o(1)$ by iteration at fixed $l$. Their squared norms sum to a lower bound for (4), proving (9).

## 5. Remaining difficulty

The full-host score $f^2-3f+1$ is the trace on ordered distinct pairs after subtracting the constant and both one-coordinate parts. For partial matchings the additional overlap is necessary. A large value of (2) may come from genuine structure such as a group action. The bounds above do not force that explanation or exclude a dense free sequence.


## 6. A smaller test using only symmetric pairs

For counting one can go further. The product $\Box k$ for real $k$ is separately symmetric under the two row and the two column positions. Write $J$ for the involution reversing an ordered distinct pair on $\Omega$. Since it commutes with $P$ put
$$
P^\pm=P(I\pm J)/2,\qquad
H_n^\pm(\pi)=\operatorname{tr}(P^\pm U_\pi).
$$
If $c_2$ is the number of two-cycles of the partial injection, the two scores are
$$
\begin{aligned}
H_n^+(\pi)&=\binom f2+c_2-
\frac{f(d-1)+e-f}{n-2}+\frac{(d)_2}{(n-1)(n-2)},\\
H_n^-(\pi)&=\binom f2-c_2-\frac{f(d-1)-e+f}{n}.
\end{aligned}
\tag{10}
$$
Indeed in the trace with $J$ inserted the identity term of (3) contributes $2c_2$ instead of $(f)_2$ and the counts $2f(d-1)$ and $2(e-f)$ interchange. The sum of the two scores is (1). For a full permutation the positive score reduces to $\binom f2+c_2-f$.

For $\sigma,\tau\in\{+,-\}$ define $\mathcal R_l^{\sigma\tau}$ as in (2) with the two scores $H_n^\sigma,H_n^\tau$. Each term after averaging is nonnegative, by the corresponding Hilbert–Schmidt formula with $E_{\sigma\tau}=P^\sigma\otimes P^\tau$ in place of $E$. This also holds under the two-half restriction of §1, even for mixed signs since $V_l$ need not preserve the starting subspace for the squared norm identity.

**The dichotomy of §1 holds with $\mathcal R_l^{++}$ alone.** In fact $Eh=E_{++}h$ for $h=\Box k$, so (7) is unchanged and (6) is only needed on this smaller range. Since the four nonnegative statistics sum to (2), this gives a more selective necessary condition. It excludes drawing a conclusion from a large count entirely in antisymmetric components.

At the half-density borderline the separate lower bounds, in the order $++,+-,-+,--$, are
$$
\liminf\mathcal R_l^{\sigma\tau}
\ \ge\ m_{\sigma\tau}\,2^{-8l},
\qquad (m_{++},m_{+-},m_{-+},m_{--})=(3,1,1,2).
\tag{11}
$$
The two matchings among the seven monomials of §4 are interchanged by either position swap, giving one sum and one difference of types $++$ and $--$. The four three-edge patterns have a freely moving missing corner under the two independent swaps. Their four normalized signed sums, with signs given by the four characters of the two swaps, give one vector of every type. The full rectangle is symmetric. These vectors remain asymptotically orthonormal after projecting by $E$, which commutes with both swaps. The norm calculation in §4 is unchanged since the limiting map on monomials is a scalar times a signed permutation. This proves (11).


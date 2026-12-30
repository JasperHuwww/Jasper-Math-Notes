# Completing partial bits on the first path

[PROOF, provisional hand proof] The two marks $H(j,v)H(d,t)$ in [pair charts (5)](pair-charts.md) use the same test row $r$. The one-shadow cut bound does not determine their joint frequency on a sparse set of label quadruples. We give an averaged description on the actual rectangles, allowing arbitrary weights on them. This gives another sufficient condition for the two-path argument. It does not show that the condition is always met.

## 1. Statement

Use the half regime and notation of [posterior probes](posterior-probes.md). For $x,y\in X$ take the slots
$$
      I_{xy}=\{u:\ xju,\ you\text{ real for some }j,o\in S\}.
$$
Write $j_u=j,\ o_u=o$. Both are injections on this list. At a fresh uniform $r\in X$, reveal a bit on the slots where $F(r,o_u)=1$. On those slots set
$$
                   b_u(r)=H(j_u,P_{o_u}r).
$$
All slot sums have denominator $n$ per coordinate even when some slots are absent. In assertions about a general row pair the slot set and the probabilities depend on $x,y$.

For **each fixed** $h$, there are probability laws on full binary vectors $(B_u:u\in I_{xy})$ such that simultaneously for $1\le l\le h$ and every $\omega\in\{0,1\}^l$,
$$
 2^l\Pr_r[b_{u_a}(r)\text{ revealed and equal to }\omega_a
                      \ \forall\,1\le a\le l]
       =\Pr[B_{u_a}=\omega_a\ \forall\,a]+o_{L^1}(1).             \tag{1}
$$
The error uses the full $n^l$ denominator and is uniform in $x,y$. The law is allowed to be different at each row pair. It need not keep the actual bit at any particular $r$. For $l=1$ the right side is $1/2+o_{L^1}(1)$ after averaging also over $x,y$. Thus for $h\ge2$,
$$
      8m_{uw}=\Pr[B_u=B_w]+o_{L^1}(1),\qquad
      m_{uw}=\Pr_r[b_u(r),b_w(r)\text{ both revealed and }1],      \tag{2}
$$
with full $n^4$ denominator on $x,y,u,w$. The second slot $w$ has cells $yiz,xdz$ with $z=w,\ i=o_w,\ d=j_w$ in the notation of pair charts. The symbol $v=P_o r$ and $t=P_i r$ there give exactly this joint activation.

For any weights $0\le A_{xy}(u,w)\le1$ let
$$
 \mathcal B(A)=\mathbb E_{x,y}\min_{\chi:I_{xy}\to\{0,1\}}
             n^{-2}\sum_{u,w\in I_{xy}} A_{xy}(u,w)1_{\chi(u)=\chi(w)} .
$$
Then uniformly in these weights
$$
    \boxed{\quad \mathbb E_{x,y} n^{-2}\sum_{u,w} A_{xy}(u,w)m_{uw}
                                 \ \ge\ \mathcal B(A)/8-o(1).\quad} \tag{3}
$$
No symmetry is necessary. For example a real positive semidefinite weight at each row pair gives at least $1/16$ times its total normalized mass up to $o(1)$, by writing agreement as $(1+\sigma_u\sigma_w)/2$ for a sign vector $\sigma$.

## 2. Completion under a cut estimate

We prove (1) with arbitrary bits on the revealed slots, even if they depend on all indices. Only the reveal indicators must be $F(r,o_u)$ with $u\mapsto o_u$ injective. For a fixed list $I$, any set $C\subset I$ satisfies
$$
          \mathbb E_r\left|n^{-1}\sum_{u\in C}(F(r,o_u)-1/2)\right|
                    \le 2\|F-1/2\|_\square=o(1).                  \tag{4}
$$
Use the indicator cut norm with uniform probability normalization. In particular (4) holds if $C$ is chosen from the entire array of partial bits before sampling $r$.

Regard the left sides in (1) as one finite vector of arrays. Let $\mathcal C$ be the convex hull of all vectors of full bit indicators for deterministic assignments on $I$, using all the same patterns and orders. Give this space the sum of the normalized $L^1$ norms over the arrays. Its dual unit tests are arrays $A_{l,\omega}$ bounded by one, with pairings normalized by $n^{-l}$. It is enough to prove that every such test on the proposed vector is at most its maximum on $\mathcal C$ plus a uniform $o(1)$. Indeed the distance to the compact convex set is the supremum of precisely these excesses by finite-dimensional separation, or by separating from each smaller open norm ball.

Fix the tests and a precision $\delta>0$. There is one partition $\mathcal P$ of $I$ with a bounded number of classes depending just on $\delta,h$, on which each test is approximated by a step array on $\mathcal P^l$ with box error at most $\delta$. Box error means the supremum of the normalized sum against indicators of a product of $l$ subsets of $I$. To see this take conditional means on the current partitions. A violating box refines the common partition using its at most $h$ sides and increases the sum of squared projection norms by at least $\delta^2$, by Cauchy. The sum is bounded by the number of arrays. All step values are in $[-1,1]$. At every fixed $r$, the pattern indicators are products of single-coordinate indicators, including the reveal masks. The same holds for any deterministic full assignment. Thus the total price of replacing the tests on both sides is $O_h(\delta)$, including the factors $2^l$.

For each $r$ and each class $C$, let $n_C=|C|$, $a_0,a_1$ be the numbers revealed with each bit. Choose **any** full assignment with $\min(n_C,2a_1)$ ones in $C$. The total absolute deviations of its two counts from $2a_0,2a_1$ sum to at most
$$
                       |n_C-2a_0-2a_1|.
$$
Indeed $2a_1$ is integral, and clipping only occurs when both discrepancies have the same sign. The average over $r$ of the sum of these errors over all classes, divided by $n$, is $o_\delta(1)$ by (4) at fixed $\delta,h$.

For step tests the normalized count of a pattern in a class box is the product of the class counts divided by $n$ in each coordinate, since we sample with replacement. This holds even if some classes repeat. Compare the full counts to the **doubled** partial counts by telescoping those products. The sums of the normalized counts in either model for any given bit are at most two, so each step comparison costs at most $l2^{l-1}$ times the normalized total absolute deviation. Average over $r$ to obtain $o_\delta(1)$ error. The average full score is at most the maximum deterministic full score. This proves the dual bound by taking $n\to\infty$ and then $\delta\downarrow0$. The construction for individual tests can depend on them, but the convex hull conclusion supplies a single law for **all** entries. It also covers empty lists.

## 3. Fairness and the directed obstruction

In the actual lists,
$$
    \Pr_r[b_u(r)\text{ revealed and }1]
                       = n^{-1}|B_{o_u}\cap B_{j_u}| .
$$
Here $B_j$ with a label subscript denotes the symbol set of the matching. The common-neighbour estimate from the cut of $H$ makes this $1/4+o(1)$ in absolute mean on label pairs. It follows directly by fixing one label and testing the cut against its neighbourhood, then using the degree estimate. Each pair of labels occurs in at most $n$ triples $(x,y,u)$, as $u$ then determines $x,y$. This proves the marginal assertion after (1). The total error remains negligible if a second slot is sampled. For any two binary bits the difference between the probabilities of $11$ and $00$ equals the sum of their one-marginals minus one. Hence (1) at $l=2$ gives (2). Averaging agreement and minimizing proves (3).

For $0<e<1$ put $L(j,o)=1_{\{d_{jo}\le1-e\}}$ and take
$$
             A_{xy}(u,w)=L(j_u,o_u)L(o_w,o_u)L(o_u,j_w).          \tag{5}
$$
Suppose $K(S)\to0$ and $R=O(v_*^\gamma)$ for some fixed $\gamma<c_e$ of posterior probes (1). Then
$$
                               \mathcal B(A)=o(1).                 \tag{6}
$$
Indeed both active tests apply on the filtered triangles. Their unmasked comparison follows by that absolute power estimate and fresh flip, with no bias moment hypothesis. A positive left side in (3) along any subsequence would give the first path in [pair charts (5)](pair-charts.md) with its two $H$ marks. The duplication and the remaining insertions of that note need only the positive rectangular density of $L$, valid since $e<1$. This gives the odd sign contradiction.

Thus, up to $o(n^4)$ directed arcs in total, the slot graphs (5) are bipartite, with the colouring allowed to depend on $x,y$. For each fixed nonbipartite simple graph on $k$ vertices, oriented arbitrarily, its slot copies over all row pairs are $o(n^{k+2})$ by charging one monochromatic edge in each copy. Furthermore on the arcs of (5), even without choosing a colouring, the actual two bits are opposite whenever both are revealed up to $o(n^5)$ exceptions. This follows from (1)–(2) for the two equal patterns or by subtracting the individual marginals on common domains.

There is also a quantitative obstruction when the unmarked arc density is positive. Write
$$
           W_u(r)=F(r,o_u)h(j_u,P_{o_u}r)
$$
with zero off its domain. On a positive arc family in (6), $\langle W_u,W_w\rangle=-1/4+o(1)$ in arc mean absolute error. Indeed $F$ has codegrees $n/4+o(n)$ in label mean and $u,w\mapsto o_u,o_w$ are separate injections at each row pair. If the arc density is bounded below, Cauchy therefore gives
$$
        \mathbb E_{x,y} n^{-2}\sum_{u,w\in I_{xy}}
                         \langle W_u,W_w\rangle^2\gg1.             \tag{7}
$$
In particular, on a positive proportion of row pairs the matrix $(W_u(r)/n)_{r,u}$ padded by zero columns has top singular value bounded below. This follows by the fourth moment and the bound one on squared Frobenius norm. Neither a uniform cancellation estimate for (7) nor a lower bound for (6) on arbitrary directed filters is established here. An arbitrary bipartite graph with two opposite constant bits on its parts, randomized by a common fair flip, shows why (1) alone need not activate any arc.

## 4. Checks

[DATA] [Finite accounting](code/check_codex_slot_colours.py) used 2,940 step scores of orders one through four, including 788,704 terms with repeated coordinates. It checked the clipping identity and telescoping estimate before averaging. On 72 partial cyclic boards the tests compared 13,432 ordered pairs from 2,090 lists, including both reveal conditions and the actual joint count. For a finite candidate full law, the minimum monochromatic edge count is at most eight times the mean joint count plus the sum of absolute full marginal fairness defects on edges plus twice the sum of absolute defects in (1) at $11$. The check kept these errors. It gives no rate in (1), and does not infer a vanishing error for the particular finite law used.

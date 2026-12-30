# Testing scalar incidence directly on a partial Latin table

[PROOF, local draft, unrefereed] A formulation of [sparse slopes](sparse-slopes.md) requiring no assignment of lines to letters. It also gives concentration requirements on a sequence with subcubic four-cell count.

## 1. Two histograms

Let both inputs be put in bijection with $V=\mathbb F_q^d$, $n=q^d$, and keep the original symbols. For $a\ne0$, $b\in V$ define
$$
 t_{s,a,b}=\#\{x:(x,ax+b,s)\in E\},
 \qquad
 P(a)=n^{-3}\sum_{s,b}(t_{s,a,b})_2,\qquad
 C(a)=n^{-4}\sum_{s,b}(t_{s,a,b})_3 ,
$$
using falling factorials. Thus $P$ counts ordered pairs on one matching whose two displacements are related by a scalar, and $C$ requires the same scalar affine map at three distinct rows. We have $0\le C\le P$ and $\sum_a P(a)\le1$. Indeed each ordered pair with distinct rows specifies at most one scalar and intercept even in high dimension. These statistics use no other actual cells.

For nonnegative weights $w(a)\le1$ let
$$
                  \mathcal E_j(wP)=\sum_h ((wP)^{*j}(h))^2
$$
with multiplicative convolution. Suppose for some fixed positive integer $j$
$$
           \liminf\sum_a w(a)C(a)>0,\qquad
                         \mathcal E_j(wP)=o(q^{-3/4}).           \tag{1}
$$
Then the table contains $\Omega(n^3)$ ordered boxes on exactly seven vertices. There is no separate requirement that $q\to\infty$ in (1), since otherwise Cauchy contradicts (1) on a bounded-$q$ subsequence. Also $P$ on the right in (1) may be replaced by $C$ throughout, a weaker hypothesis.

Take a fixed small $\rho>0$. Slopes with $w<\rho$ contribute at most $\rho$ to the first sum. Terms with $t<\rho n$ contribute at most $\rho$ by the pair bound. Hence there are $\Omega(n)$ remaining triples $(s,a,b)$. Regard them as a bipartite graph on letters and affine maps. Each letter has degree at most $2/\rho^2$ for large $n$, by charging distinct ordered pairs, and each map has degree at most $1/\rho$ by disjointness of the actual cells. A greedy matching therefore gives $\Omega(n)$ distinct letters on distinct maps. Its slope probability law $\lambda$ satisfies
$$
                 \lambda(a)\ll_\rho w(a) C(a)\le w(a)P(a),
$$
where the implicit constant also depends on the lower mass in (1). Indeed each selected triple contributes at least $\rho^4/(4n)$ to $w(a)C(a)$. By positivity, the squared mass of $\lambda^{*j}$ is $o(q^{-3/4})$. Apply [sparse slopes §1](sparse-slopes.md).

## 2. A necessary concentration in every coordinate system

Suppose the full number of ordered nontrivial boxes, including intercalates, is $o(n^3)$. Then
$$
 \max_a C(a)=o(1),\qquad
  \lim_{\eta\downarrow0}\limsup_n
        \sum_{a:C(a)\le \eta q^{-3/4}} C(a)=0.                 \tag{2}
$$
For the first assertion a macroscopic single atom would give $\Omega(n)$ long matches after the same thinning, all at the same slope. The selected pieces identify with a dense part of the abelian difference table $y-ax=b$, yielding cubic count by [abelian steps §1](abelian-steps.md) with $H=G$. Here one must allow intercalates. For the second assertion a failure gives a sequence with positive mass on $C(a)\le\eta_n q^{-3/4}$, $\eta_n\to0$. Use this indicator as $w$, $j=1$ and the $C$ version of (1). All estimates are uniform over choices of the two bijections and the vector space presentation, since they may vary along any contrary sequence.

In particular, if the total triple statistic has positive lower limit, then for every fixed $\epsilon>0$ the histogram outside some $O_\epsilon(q^{3/4})$ slopes has mass at most $\epsilon$ for large orders. No bounded number of slopes carries positive limiting mass. If the total statistic tends to zero, the statement is vacuous. More generally, for each fixed $j,\epsilon>0$ the infimum of $q^{3/4}\mathcal E_j(wC)$ among all weights with $\sum wC\ge\epsilon$ has positive lower limit on any such subcubic sequence, taking $+\infty$ if the set is empty.

## 3. Restriction to subfield cosets

If $K$ is a subfield of $\mathbb F_q$ and $a_0\ne0$, replace $y$ by $a_0^{-1}y$ and view $V$ over $K$. Its two histograms are precisely the old ones restricted to $a_0K^\times$ and rescaled on the slope axis. Thus every coset separately satisfies (2) with $|K|$ in the threshold, uniformly even when $K$ and $a_0$ vary. In particular a positive triple mass distributed comparably to uniform on a growing subfield coset gives cubic count on exactly seven vertices, irrespective of how small the subfield is relative to the ambient field. The conclusions do not sum errors over an unbounded collection of cosets.

## 4. Scope of the test

An affine chart giving positive triple mass is an assumption. For example even for a fixed arbitrary table, independent uniform permutations of the input alphabets have expected total $C$ at most $1/(n-2)$. Given three distinct edges of one letter, reveal all rows and the first two columns. They determine at most one required value of the last column among $n-2$ equiprobable choices. Thus a random relabelling alone cannot be used to manufacture the first hypothesis.

There are even positive-density tables on which **no choice** of coordinates gives positive triple mass, in any orientation. For each of $n$ symbols draw an independent uniform perfect matching between the original rows and columns. Keep one of the occurrences at every covered pair by any fixed tie rule. The result is partial Latin. Its expected density is $1-(1-1/n)^n$, so density at least $3/5$ has probability bounded below.

For an arbitrary fixed collection of $k$ distinct required triples the probability of containment is at most $(\mathrm e/n)^k$. Indeed incompatible requirements have probability zero. Otherwise the requirements on each original symbol, say $l$ of them, cost $1/(n)_l\le(\mathrm e/n)^l$, since the geometric mean of the largest $l$ integers up to $n$ is at least $(n!)^{1/n}\ge n/\mathrm e$. Deletion only lowers the probability. This bound applies even when the prescribed triples were generated in another orientation.

For any chart choose one map per letter, allowing repetitions. This lists at most $n^2$ candidate triples. Over all charts and assignments there are at most
$$
                 6n(n!)^2 (n^2)^n
$$
lists. For each $q^d=n$ use one fixed model and absorb all identifications into the two input bijections. Relabelling the letters is already absorbed by the assignment. A union bound for any list to hit at least $k$ actual cells gives
$$
            6n(n!)^2(n^2)^n(\mathrm e^2 n/k)^k=o(1)
$$
at $k=\lceil 6n\log n/\log\log n\rceil$. Consequently there are tables of density at least $3/5$ with
$$
   \sup_{\text{charts}}\sum_s\max_{a,b}t_{s,a,b}\le k,\qquad
   \sup_{\text{charts}}\sum_a C(a)\le k/n^2 .
$$
For the second inequality use $\sum_{a,b}(t_{s,a,b})_2\le n^2$ separately for each letter. The construction concerns orders admitting a field presentation, e.g. all prime powers. This prevents deducing a chart from density alone. It does not construct tables with few boxes.

## 5. Sharp order of the worst-case best total overlap

The logarithmic scale of the maximum-agreement statistic in §4 is necessary. Write $T$ for the maximum over the charts of $\sum_s\max_{a,b}t_{s,a,b}$. At any fixed positive lower density every table has
$$
                          T\gg n\log n/\log\log n .
$$
Only slope one is needed. Fix the rows and choose a uniform column relabelling. For one letter active on $l\ge\alpha n$ rows put $N_b=t_{s,1,b}$, $k=\lfloor\log n/(2\log\log n)\rfloor$, $Y=\sum_b\binom{N_b}{k}$. Then
$$
 \mathbb EY=\frac{n(l)_k}{k!(n)_k}.
$$
For two different intercepts the chosen $k$-sets of rows must be disjoint, and the required columns must also be disjoint. Dropping the latter restriction bounds their total contribution to $\mathbb E Y^2$ by
$$
        n(n-1)\frac{(l)_{2k}}{(k!)^2(n)_{2k}}\le(\mathbb EY)^2 .
$$
For one intercept, splitting by intersection size $r$, the total over all intercepts is
$$
       n\sum_{r=0}^k\frac{(l)_{2k-r}}{(n)_{2k-r}r!((k-r)!)^2}.
$$
Dividing by $(\mathbb EY)^2$ gives at most $n^{-1}(2/\alpha)^{2k}2^k k!=o(1)$, using $\sum_r\binom kr/(k-r)!\le2^k$. Thus $Y>0$ with probability tending to one uniformly for all such letters. Sum expectations over the linearly many letters of linear degree. No independence between letters is required.

For a matching upper bound even at full Latin density use the spread input in [covered minimum §3](ramsey/covered-minimum.md), namely the bipartite factorization theorem cited there applied to $K_{n,n}$. Under that input there is a distribution on full Latin squares giving every prescribed set of $k$ distinct triples probability at most $(C/n)^k$ of containment for an absolute $C$. Substitute $C$ for $\mathrm e$ in the containment bound of §4. The union bound still tends to zero at the same $k$ as in §4. This last assertion is conditional on the cited spread theorem and does not concern the uniform random Latin measure. The partial-table example of §4 is elementary and already has the matching upper order.

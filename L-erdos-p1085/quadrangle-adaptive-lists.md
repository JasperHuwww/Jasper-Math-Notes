# Witnesses avoiding short lists chosen after the first adjacent gap

Local manuscript. This supersedes the depth restriction in
[the iteration proof](quadrangle-role-depth.md) and strengthens
the witnesses there. The independent audit suggested applying
the degree weights afresh **in each part**, after fixing the
round and role, and using them on the forbidden terms. We
extend this argument to sequential choices. This entire proof
uses only the earlier [Ezra et al. input](https://arxiv.org/pdf/2012.04204).

## 1. Statement

Use $c$ supports, $n$ marks, weights $g_x$ with
$\sum g_x^{-1}\le Bn$, and the original-gap crossing counts
of [the occurrence proof](quadrangle-occurrence-tail.md).
For $c>n^{3/4}$ set $P=(c^2/n)^{1/3}$, $\ell=\log(2n)$.
Use positive integer list budgets (round down)
$$
 F=P^{3/11}/\ell^4,\qquad G=P^{6/11}/\ell^2 .
$$
Each round tests a fixed physical gap $h=ap$ on $C$ in
either role. Denote the other gaps by $pb$ on $D$, $aq$
on $E$, and $bq$ on $H$. This is a local naming convention
at $h$, independent of the order used to count the event.
Fix the names of the two ends of each physical gap once.

A forbidden test for $h$ can use **all** the following rules.

* Exclude up to $F$ possibilities each for $b$ and for $q$.
  Exclude up to $G$ possibilities each for $D,E,H$.
* For **each possible physical copy of $pb$**, independently
  specify at most $F$ forbidden values of $q$, and at most
  $G$ forbidden choices each for the supports $E,H$. This is
  a separate list for every first choice, not a global budget.
* For each possible copy $aq$ one may additionally specify the
  reflected rules excluding $b,D,H$ with the same budgets.

The lists may depend on the input, the current round, all
previous choices and the requested role. The sequential lists
are fixed functions of the indicated first choice, so they
cannot use both new choices to exclude each other after seeing
the whole event. The role load is computed on the events avoiding
the union of these exclusions.

At each round keep $h$ if, for **both** roles and **every**
such forbidden test, its remaining load on the current family
is greater than $t$. Use all the original gaps initially.
There is no multiplicity cutoff in this definition. Let
$\mathcal A_j$ be the resulting decreasing families.

**Result.** For every integer $j\ge1$ the number of selected
occurrences with neither adjacent original gap in $\mathcal A_j$
is at most
$$
 O_B\left(n+j^{1/3}(nc)^{2/3}+(j^3t n^4c^2)^{1/5}\right). \tag{1}
$$
This holds for $c\le n^{3/4}$ even with arbitrary exclusions,
since the first two terms then cover all the occurrences.
Consequently (7) of the iteration proof holds in this stronger
process with no depth restriction and no new preprint input.

## 2. Selecting one failed test per gap [PROOF]

Use the notation of §§2–3 of the iteration proof. In the
nontrivial case $e$ failed occurrences have
$k=e^3/(n^2c^2)\ge C_B j$, $W=e/n=P k^{1/3}$.
Use $R=\ell^{4/3} P^{1/3} k^{-2/9}$, $u=P^{39/100}$,
$V=P^{51/100}$. We have
$$
 k\ll P^{3/11}\ell^{6/11}.
$$
As in §3 there, use the separator on the union of incident
gaps at the failed occurrences. Use the fixed initial costs
$1/f_x$, where $f_x$ is the smaller of $g_x$ and $W/d_x$
on positive initial degrees. There is no need to clip at
the full geometric degree. Make the same preparatory deletions
including the matching, leaving at least $e/3$ genuine copies.

For each of those gaps freeze one failing role and forbidden
test at its first removal. Group by **round and role only**.
Use the same common class of size $\asymp e/j$ and the same
bipartition, direction, branch and multiplicity cutoff
$\alpha_B k/j\ge100$ as there. This leaves $\gg_B e/j$
copies, all present before the common removal round.
The test functions are still defined even if many of their
possible arguments are no longer used.

## 3. New weights within parts [PROOF]

For each nonsingleton part $i$ write
$$
 \beta_i=\sum_{x\in i} f_x^{-1},\qquad h_i=\#\{\text{current copies in }i\},
 \qquad W_i=h_i/\beta_i .
$$
Thus $\sum\beta_i\ll_B n$, $\max\beta_i\ll_B W/k$.
Ignore parts where $W_i<\xi_B W/j$, losing at most
$\xi_B(W/j)\sum_i\beta_i$ copies. For sufficiently small
fixed $\xi_B$ the remaining sum of $h_i$ is still $\gg_B e/j$.
For the current degrees $d'_x$ in a remaining part put
$$
 f'_x=\min(f_x,W_i/d'_x)
$$
on positive degrees and $f'_x=f_x$ otherwise. Then
$$
 \sum_{x\in i} (f'_x)^{-1}
 \le \beta_i+2h_i/W_i=3\beta_i,\qquad f'_xd'_x\le W_i.
$$
No partition needs to be recomputed.

Unusable columns in the [star inequality](quadrangle-homogeneous-stars.md)
cost at most $8\beta_iR=o(h_i)$ uniformly since $jR/W=o(1)$.
The weighted path sum is $\gg h_i^2/\beta_i$ and its
reciprocal support sum is at most $9\beta_i^2$. The lower
bound before errors is therefore $\gg W_i^4$.
Use the moment and inversion bounds of
[extended scales, §§4–5](quadrangle-extended-scales.md)
on the current copies in this part. In the inversion at $p$
only supports of current copies emanating from $p$ need be
counted, at most $d'_p$ distinct lines. The test at the
extra vertex remains geometric. The error is at most
$$
 O\left(h_i\left[R^2 W_i\ell+R^3 u^2+
       RW_i((RW_i)^{1/3}+1+R)\right]\right).
$$
Indeed the proof uses just the degree sum, the product
$f'_x d'_x$, the multiplicity cutoff and the absence of a
$u$-rich carrier on any surviving side. The three resulting
ratios to $W_i^4$ are bounded by constant multiples of
$$
 \frac{j^2R^2\ell}{kW},\qquad
 \frac{j^3 R^3u^2}{kW^2},\qquad
 \frac{j^{5/3}R^{4/3}}{k W^{2/3}} . \tag{2}
$$
At $j\le k\ll P^{3/11}\ell^{6/11}$ the highest powers of $P$
are respectively $-3/11,-21/550,-2/11$. All three ratios
are $o(1)$. Restore the completions at that part's fixed
crossing copies as in the iteration proof. The minimum
multiplicity is unchanged, since all copies for a physical
pair lie in the same part. Let $Y_i'$ count the resulting
full-rank crossed events with the $f'$ factors and **before**
any forbidden tests. We have
$$
 Y_i'\gg_B W_i^4 . \tag{3}
$$

## 4. Paying for the adaptive rules [PROOF]

Fix $h=ap$ and one of its possible ordered positions. Use
symmetric current multiplicities before role restrictions.
The cost of a single prescribed $b$ is at most $W_i R^2$:
there are at most $R$ choices of $pb$, and
$f'_b\sum_q m_{bq}\le W_i$ with $m_{aq}\le R$.
For a fixed $D$ there are at most two choices of $pb$.
For a fixed opposite $H$ there are at most two choices of
$bq$ given $b$, and we use $f'_p\sum_b m_{pb}\le W_i$.
Thus individual prescribed supports cost $O(W_iR)$.

For the sequential tests, first sum over all copies $pb$,
keeping the factor $f'_p$. Their weighted count is at most
$W_i$. For each of them, a prescribed $q$ leaves at most
$R^2$ choices. Prescribing $E$ leaves at most two choices
of $aq$ and then at most $R$ copies of $bq$. Prescribing
$H$ leaves at most two choices of $bq$ and then at most
$R$ copies of $aq$. The reflected bounds are identical.
All these estimates drop all geometric and rank restrictions.
The total mass at $h$ forbidden by its frozen test is at most
$$
 O(W_i(F R^2+G R)).
$$
The remaining terms at $h$ in its failed role have $f'$ load
at most $t$, since $f'\le g$ and every current copy was
present just before the common removal. Each event uses
exactly two copies in that role. Consequently
$$
 2Y_i'\le t h_i +O(h_i W_i(FR^2+GR)).
$$
The last term divided by $W_i^4$ is
$$
 O_B\left(F\frac{j^2R^2}{kW}+G\frac{j^2R}{kW}\right)
 \ll_B F P^{-3/11}\ell^{100/33}
          +G P^{-6/11}\ell^{52/33}=o(1).
$$
Both estimates are uniform over all failed tests. They do
not require a union bound over their possible values.

Absorb the error using (3). Finally Hölder gives
$$
 \frac{et}{j}\gg_B \sum_i W_i^4
 \ge\frac{(\sum_i h_i)^4}{(\sum_i\beta_i^{4/3})^3}
 \gg_B \frac{(e/j)^4}{n^3(c^2 n/e^2)}
 =\frac{e^6}{j^4 n^4 c^2}.
$$
This proves (1).

## 5. What can be required on the two cyclic lists

Take $c=n$, $I=nw$, $\lambda=w^5/n$. The original weight
of quadrangles with at least one of the eight occurrences
failing the robust test is bounded by
$$
 O_B\left(w^6\left[
 w^{-1}+(j/K_0)^{1/3}+(j^3t/\lambda)^{1/5}\right]\right). \tag{4}
$$
One may take $j$ a sufficiently small fixed multiple of
$K_0=w^3/n$ and $t$ a sufficiently small fixed multiple
of $\lambda/j^3$. A fixed positive fraction of the original
weight then has the robust local property at **all eight**
occurrences. A witnessing gap at each occurrence is either
the given gap or its immediate neighbor on that same circle.

In particular at a depth-$j$ gap $h$ we may prescribe the
crossing role and require that its crossing partner $H$ avoid
any $G$ specified supports. More strongly, for each possible
first completing copy $pb$ on $D$ we may forbid another $G$
choices of $H$, another $G$ choices of $E$, and $F$ choices
of the other intersection mark $q$. For example, after
$pb$ is fixed one may exclude marks in any prescribed cyclic
windows on reference lists of total cardinality at most $F$.
The list cannot depend on the subsequent choice $H$. One may
also require the support choices to avoid prescribed short
intervals in their local tangent orders, using the appropriate
support budget. All three other copies have one less depth.

This permits a tree of choices with fresh marks and supports
as in §5 of the previous proof with at most $\lfloor F/10\rfloor$
rectangles and depth at most $j$, using the **earlier** input
alone. At each step forbid the previously used objects outside
the attachment gap. There is no assertion of independence of
the new marks or of absence of other incidences across steps.
The local weights in the test still do not insert $U/W_{ab}$
into the strip squares. The original weights in (4) are kept
at the original positions.

# A simultaneous test on the two opposite pairs at several scales

Use the [connected separator partitions](quadrangle-planar-partition.md),
[strip comparison](quadrangle-strip.md) and
[distributed crossing argument](quadrangle-crossing-core.md).
An occurrence here is a **selected mark on an original circle**,
including positions beside discarded gaps. The frequency test
therefore uses complete cyclic lists.

## 1. A weighted upper bound for a subclass of actual crossings [PROOF]

For each real $A\ge1$ fix a partition as in the separator argument.
Let $h_i(C)$ count the occurrences of $C$ in part $i$. Use
$$
 B_A(C,F)= A^{-2}\sum_i h_i(C)h_i(F).
$$
This counts products even in parts far from the two chosen gaps.
It can also be used for supports of new gaps on sublists. One has
$$
 \sum_{C,F} B_A(C,F)=A^{-2}\sum_i I_i^2\ll n^2. \tag{1}
$$
This includes singleton parts by the original incidence second
moment (or the elementary circle-pair bound).

Take $J$ scales $A_j$ and write $B(C,F)=1+\max_j B_{A_j}(C,F)$.
For the raw actual single-crossing sum $Y_1$, write $P(e,f)$
for the whole contribution of the two indicated crossing copies
in their prescribed orientations, with supports $C,F$. Then
$$
 \sum_{P(e,f)\le L^6 B(C,F)/J} P(e,f)\ll n^2 L^6. \tag{2}
$$
Indeed any two supports have at most two contacts, hence at most
32 ordered pairs in the given roles, and $\sum_{C,F}B(C,F)\ll Jn^2$.
The test (2) requires no extra deletions and can also be applied
with arbitrary partitions satisfying (1). For example take
$A_j=2^{2^j}$ up to $w$, using $J=O(L)$. This covers the entire
range of powers $n^{o(1)}$ through polynomial scales up to squaring
the scale, with a threshold of order $L^5 B$. Take a union with
the old $L^6$ test if needed.

Here is the concrete consequence of failing the new test. For
**every** tested scale and for the entire lists of $C,F$,
$$
 \sum_i h_i(C)h_i(F)< J A_j^2 P(e,f)/L^6. \tag{3}
$$
Even one common part with too many occurrences suffices to
charge the pair by (2). This need not be the part of its crossing.
The upper bound is useful only when the common-part counts
beat the normalization by $A_j^2$.

## 2. Simultaneous lower bounds for the surviving events [PROOF]

Choose a sufficiently large absolute $A_0$. One may use
$A_j=A_0^{2^j}\le w$ starting with $j=0$. The total number of
cut original gaps over these partitions is $O(I/A_0)$.
In the short matching proof the number of short candidates
using any such cut is $O(I/A_0)$ as well. Choose $A_0$ so the
fixed loss is allowed by the respective robust lower bounds.
All surviving events now lie in a single part at every tested
scale. The partitions need not be nested.

Put $K_0=w^3/n$ and fix a small constant $c>0$. In the distributed
full-rank crossing family we can impose the following tests
**simultaneously**, retaining total mass $\gg w^6$.

* Retain all the gap, role, crossing and adjacent-pair tests in
  the distributed proof with a sufficiently small constant.
* For every active ordered pair of opposite supports $G,H$, in
  each of the two assignments of opposite roles, require total
  load at least $c K_0^2 B(G,H)/J$.
* For every active pair as above and each scale require its load
  **within each part where active** to be at least
  $c K_0^2 h_i(G)h_i(H)/(J A_j^2)$.

Prune iteratively as in the distributed argument. At each new
test a class can disappear at most once. The additional sum of
thresholds is $O(c K_0^2 n^2)=O(c w^6)$ by (1), including both
assignments. All tests are lower bounds on the final accepted
weights. They also work on the original weighted convex family
without the crossing-specific tests. On that family one may first
exclude the very heavy pairs from [the visits proof](quadrangle-visits.md),
retaining a fixed positive fraction. The thresholds apply to
the remaining total weights in this case.

## 3. What the tests require of the two pairs [PROOF]

For a crossing pair $C,F$, only a bounded number of ordered
crossing gap pairs exist. There is also a version of the global
test at each fixed ordered **crossing copy pair** $e,f$ with
these supports. Its threshold is $c K_0^2 B(C,F)/J$, at a
constant-factor cost by the same multiplicity bound. This forces
$P(e,f)\ge c K_0^2 B(C,F)/J$ with the corresponding new weights.
Here $K_0^2=\tau^6 L^6$, beyond (2) in the excess range.

For the other pair $D,E$ on the two completing gaps, fix a part
where the pair is active. Each support has at most $2h_i$ oriented
gaps there. For each such choice there are at most $R^2$ choices
of the other two gaps when all endpoint multiplicities are at most
$R$. Thus at least
$$
 \frac{cK_0^2}{J A_j^2 R^2}\,h_i(D)h_i(E)
$$
distinct ordered positions of these two lists in this part have
actual full-rank crossing completions. Their mass comes from
crossing pairs passing all the global frequency tests. This is
a lower bound on *different positions*, without any assertion
that these positions are themselves crossings.

The unresolved configurations include two circles with only
$O(A_j^2)$ occurrence products over common parts at each scale,
with many choices on the two other sides of an actual crossing.
The estimates do not rule out such configurations.

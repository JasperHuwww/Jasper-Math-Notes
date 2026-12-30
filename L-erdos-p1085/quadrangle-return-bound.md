# An original-weight upper bound using returns to a common circle

This is a restricted upper bound with **no crossing required on
the original quadrangle**. It follows by combining the cyclic
list estimate with the fixed outer pair count in
[return fans](quadrangle-return-fans.md). It does not use a
lower bound on original-weight crossed events.

## 1. The test

Write $I=nw$, $k=w^3/n$, $L=\max(1,\log\log n)$, and
$R_0=n^{1/9} k^{-2/9}$, so $R_0^3=w/k$. Use the original
pruning and frozen weights of
[rank-four quadrangles](rank-four-quadrangles.md).
Fix $0<\delta<1/10$. After at most $\delta I$ additional
gap deletions, consider **any** family $\mathcal Q$ of
remaining certified choices. Write $Q_0(\mathcal Q)$
for its original weight. Use a specified oriented first
gap $h=ap$ on $C$, and denote the supports on $pb,bq,qa$
by $D,G,E$. Here $G$ is opposite to $C$. The assignment
can vary by root, using one of the boundedly many roles.
For each such root prescribe any interval of
$\lfloor N_G/4\rfloor$ positions on the original list of $G$,
for example one centered at a half-list turn from $bq$.
The prescription can depend on the entire root.

A continuation is a new full-rank crossed rectangle at
a fresh gap in this interval on $G$, crossing a new gap
on $F$. It uses original minor gaps, two new connectors,
and precisely the induced incidences of the attachment
in [recursive windows §4](quadrangle-recursive-windows.md),
including its crossing site. Only $G$ is reused. Define
$\nu(h,F)$ to be the maximum number of such root and
continuation pairs with the specified $h,F$ for which
the three-element sets
$$
                          \{D,G,E\}
$$
are pairwise disjoint. The initial roots are required to
belong to $\mathcal Q$. Continuations can use any of the
original physical copies. This is a geometric test without
weights or internal pruning parameters. Different histories
are not required to be jointly induced. An upper bound on
the number of different middle circles $G$ also bounds
$\nu$. Test only pairs in the orientation under consideration,
or sum over the bounded assignments.

Then
$$
 \boxed{\quad Q_0(\mathcal Q)
    \ll_\delta \frac{1}{w k^2}\sum_{h,F}\nu(h,F)
    \ll_\delta \frac{n^2}{k^2}\max_{h,F}\nu(h,F). \quad}       \tag{1}
$$
In particular at fixed $\delta$ the average matching
threshold $O(k^2 L^6)$, with denominator $I n$, suffices
for the original target scale. The statement also works
if the interval at each root is chosen adversarially to
minimize the sum. There is no assertion that the threshold
always holds.

## 2. Making all remaining original roots extendible [PROOF]

For this step apply [recursive windows §§2–4,6–7](quadrangle-recursive-windows.md)
at $j=m=1$, with the rotation parameter one and $\eta=1/100$.
The auxiliary family starts on all original gaps. Fix all
loss constants for the given $\delta$, and make the total
number of positions on **discarded entire lists** below
$\delta I/2$. This includes the short and long lists,
the excess cutoff (2) there and all whole-list failures
in §6. In detail the initial nonmatching losses can be
made arbitrarily small. Individual status losses cost
at most $\epsilon_0 I$, group losses at most
$24(\epsilon_0 I+E)$, and whole-list losses at most
$(25/\eta)(\epsilon_0 I+E)$ besides initial exclusions.
The matching is kept separate in this accounting.
Every surviving list has $N_G\ge\epsilon_2 w$ and,
in any interval of length $\lfloor N_G/4\rfloor$, at least
$d-\lceil d/2\rceil-\eta N_G$ positions in the common
pool at that level, where $d$ is the interval length.

Delete just the discarded lists from the original root
graph. In addition cap the root multiplicities at
$R=C_\delta R_0$, dropping whole pairs above the cap at
cost below $\delta I/2$ by the log-free lens tail of
[induced extensions §1](quadrangle-induced-trees.md).
Take $C_\delta$ at least as large as the constant used for
the auxiliary multiplicity cap. The matching, separate
gap failures and individual block losses of the auxiliary
process are **not** deleted from the original root graph.
All original root eligibility data stay frozen.

Each remaining certified root can now be used as initial
history for §4 of recursive windows, regardless of the
status of its four individual gaps. Indeed all four
supporting circles pass the excess test in §2 there, the
root has the requisite induced incidences and its chosen
interval on $G$ has length at least $10\eta N_G$ for
large $n$. Remove positions with endpoints on the other
initial circles or at root marks, and positions failing
the total excess test as there. This leaves $\gg_\delta w$
fresh anchors with both role guarantees. The new requests
start in their own parts. The proof never needs the four
initial gaps to lie in those parts or even in a common
part. Every one of these anchors has crossed extensions
of four-factor weight $\gg_\delta w^2 k$. Thus the total
continuation weight for **each** root is
$$
                         \gg_\delta w^3 k .                 \tag{2}
$$
We use a subset of the continuations in §1 for this count.

## 3. Fixing both outer objects [PROOF]

Multiply the original root weight by the continuation
weight and sum over admissible pairs in §2. Its lower
bound is (2) times $Q_0(\mathcal Q)$.

Now fix $h$ and the terminal $F$. For a fixed original
root the circles $G,F$ specify the crossing site up to
two choices, and the two open gaps are determined up to
orientation. This costs $O(R^2)$ including all possible
new connectors. In the first root, for any prescribed
one of $D,G,E$, the frozen original weight at $h$ is
$O(wR)$ by [long windows §5](quadrangle-long-windows.md).
For clarity, fixed $D$ gives at most two $pb$ and summing
the other path against $U/W_{ab}$ gives $O(U)$.
Fixed $E$ gives at most two $aq$ and at most $R$ choices
of $bq$ after summing $\gamma_p$ over $pb$. For fixed $G$
sum $pb$ in the same way, then use at most two $bq$ on
$G$ at $b$ and at most $R$ choices for $aq$. Here
$\gamma_pD_p\le w$, $U\ll wR$, and the root's
$U/W_{ab}$ is at most one. These arguments use no
crossing of $C,G$.

The union of the triples in a maximal disjoint family
of such pairs hits every triple in the fiber. Its size
is at most $3\nu(h,F)$. Thus this fiber costs
$O(wR^3\nu(h,F))$. Summing, comparing with (2) and
using $R^3\ll_\delta w/k$ proves (1).

## 4. Consequences and the unresolved estimate

One can take $o(I)$ deletions in the excess regime for
the following useful form. Choose $\delta=1/s$ with
integer $s\to\infty$ sufficiently slowly. For each fixed
$s$ wait until all size thresholds above hold and the
constant in (1) is at most $L$. This diagonal choice is
possible because $L\to\infty$. The deletions and constants
are independent of the family and of the interval choices.
Thus the average matching bound $O(k^2 L^5)$ suffices for
$Q_0\ll n^2 L^6$ with $o(I)$ deletions. The fixed-$\delta$
form already suffices for a contradiction if $\delta$ is
small enough for the original lower bound.

In fact for the full remaining family the average matching
is $\gg_\delta k^4$ by (1) and the original lower bound
$\gg w^6=n^2 k^2$, at such a fixed $\delta$. This applies
with **any** interval assignment. It concerns a fixed first
physical side and terminal support, even though the middle
support may not cross that first side. The remaining
problem is to bound the number or the aggregate weight of
the large matchings. A common terminal support need not
supply a common terminal gap, common site, or common second
connector. Counting it as any of those would lose the
quantifiers on which the factor $R^2$ depends.

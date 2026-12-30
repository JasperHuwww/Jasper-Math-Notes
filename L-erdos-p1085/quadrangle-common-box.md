# Actual products at a common return circle

The [projection estimates](quadrangle-return-intervals.md)
work throughout the excess range but by themselves do not
align the cuts. Here are cases in which all three coordinates
can be fixed independently, using a **single pencil** for the
middle support. The independent collaborator supplied the
common-terminal count, the restricted multiplicity argument,
the Jensen product and the simultaneous-incidence refinement.
The common-pair bound below gives a larger interval minor
than a direct pigeonhole on all possible cuts.

## 1. Statement

Use the notation of [return orders](quadrangle-return-orders.md).
In particular $X=n^{1/9} k^{-11/9}\gg 1$,
$w=X^3 k^4$, $n=X^9 k^{11}$, and $R\asymp_\delta X k$.
The initial family has original weight at least $c w^6$
for fixed $c>0$, with an oriented starting copy chosen per
root and no initial crossing condition. Use the original
deletions of [return bound §2](quadrangle-return-bound.md),
with small fixed loss parameter $\delta$. Any additional
root restrictions are allowed subject to this lower bound.

Assign any quarter-list of the actual $G$ to each root.
If $Z=k/X^2\to\infty$, i.e. $k/n^{2/31}\to\infty$, then at
one fixed $h=ap$ on $C$, **fixed $b,q$** and fixed terminal
circle $F$ there are the following configurations.

* A three-dimensional interval grid of side
  $\gg_{c,\delta}\min(Z,\log k)$. The terminal intervals
  can each be a single site, with a single actual continuation
  chosen there. In every cell of the two connector orders
  one can use **the same pair $D,E$ at every chosen terminal
  site**.
* A Cartesian product on actual choices, of side
  $\gg_{c,\delta}\min(Z,\sqrt{\log k})$. Here every triple
  of one $D$, one $E$ and one selected continuation including
  its $G$ is realized. In particular any cuts of the three
  cyclic orders work for this assertion.
* If the root family is closed under certified choices at
  the given tuples and the starting assignment is fixed
  on each tuple, with the assigned interval independent of
  $D,E$ for given $h,b,q,G$, the product can have sizes
  $\gg k,\gg k,\gg\min(k,Z)$ respectively.

The constants need not be uniform in a vanishing density.
Section 5 lowers the exponent threshold to $1/20$ with
fixed power slack for an adjacent quarter in the prepared
family. Section 6 discusses simultaneous incidences. These
are necessary configurations, with no assertion that a large
product in one such pencil is geometrically impossible.

## 2. A dense three-dimensional array [PROOF]

Fix one of the bounded orientation assignments of positive
weight. The original unrestricted product at active diagonals
weighs at most $2UIw=O(w^6)$, counting each ordered tuple
with the same constant weight for all of its copies. Thus
there is a fixed $h,b,q$ with at least $\rho d e l$ roots
among the $d,e,l$ choices of $D,E,G$ at the three endpoint
pairs, for some constant $\rho>0$. We can use the full
frozen lists here, each of length $\gg k$. By averaging,
$\gg_\rho l$ of the $G$ have a dense matrix on $D,E$.
For each such $G$ choose a most numerous class of the
16 subintervals of [return orders §2](quadrangle-return-orders.md)
contained in the assigned quarters. It still has
$\gg_\rho de$ entries.

Pick a representative pair from that class. On this common
subinterval the representative has continuation weight
$\gg_\delta w^3 k$ by the whole-list preparation with
$\eta=1/1000$. Each $F$ accounts for $O(R^2)$ by the
intersection and the two new connector multiplicities.
Hence each such $G$ reaches at least
$$
          c' w^3k/R^2\gg n/X^2
$$
distinct terminal circles. For each of these retain one
actual continuation. It works for all entries of the class
except possibly $O(1)$ rows and $O(1)$ columns, by the
same three-point argument as in return orders §2. This
uses only the geometric tests after substitution.
Consequently the surviving matrix still has constant density.

Averaging over the at most $n$ terminal circles now gives
one $F$ with $N\gg l/X^2\gg Z$ such $G$. No two of their
sites $z$ agree. The circles already share $b,q$, and the
new site avoids both. On the fixed lists of $D,E$ the
second sites are injective on the used copies, by the
three-point or tangency argument. Restrict to those lists
if necessary. They still have lengths $\gg k$ and we
continue to write $d,e$ for their lengths. Thus we have
an array of density at least a constant $\sigma>0$ on
$d\times e\times N$ actual choices with one continuation
fixed at each of the $N$ sites.

## 3. Shared cells and shared entries [PROOF]

At least a $\sigma/2$ fraction of the $de$ pairs are
present at $\ge\sigma N/2$ terminal sites. Take $r$ sites
uniformly without replacement. For $r\le\sigma N/4$
the expected number of pairs present at **all** of them
is at least
$$
                 (\sigma/2)(\sigma/4)^r de .
$$
For $r$ a sufficiently small constant times
$\min(N,\log k)$ this exceeds $3r 2^{8r}(d+e)$ since
$\min(d,e)\gg k$. Apply [Fox Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
to the intersection of the chosen matrices. The resulting
interval minor and the $r$ singleton sites give the first
claim. Intervals on a sublist can be extended to the full
list by taking the span of their extreme entries.

For the product, one can get the stated bound via two
averagings with different sample sizes. Sample $r$ indices
of $D$ and $r$ of $E$ independently with replacement.
In each layer of density at least $\sigma$ the probability
that all $r^2$ entries occur is at least $\sigma^{r^2}$.
Indeed the expected common $E$ fraction after the $D$
sample is the average of the $r$th powers of the column
densities, at least $\sigma^r$. Use convexity once more
for the $E$ sample. This alone yields a product at scale
$\sqrt{\log\min(k,N)}$ after discarding repetitions.

For the stronger stated dependence when $N$ is small,
first choose $r\le\sigma N/4$ sites as in the first
paragraph. Their intersection has density at least
$\sigma'=(\sigma/2)(\sigma/4)^r$. Draw only $r$ independent
$D$ entries with replacement. Their expected common $E$
fraction is at least $(\sigma')^r$. The contribution from
repeats is at most $\binom r2/d$. For
$r=\lfloor c''\min(N,\sqrt{\log k})\rfloor$ with $c''>0$
small enough, $(\sigma')^r-\binom r2/d>r/e$ for large $k$.
Some distinct $D$ choices have at least $r$ distinct common
$E$ choices in the intersection. This proves the product.

## 4. A linear product in the closed case [PROOF]

Use the current lists in §2. Their sizes on the chosen
tuple are $\gg k$ by the density in the frozen product.
Keep $s\asymp\min(k,N)$ selected continuations, with a
sufficiently small constant. For each, the representative
and the entire current product have the same interval
prescription for the given $G$. Remove from the $D,E$ lists
every support giving an extra root incidence or causing
a new incidence or coincidence for any chosen continuation.
There are $O(1+s)$ removals in each list. The $G$ in
question and $C$ already occur in certified roots. What
remains to check on the product is the actual rank.

The slack matrix has the incidence $8$-cycle as its zero
pattern. Its complement is another $8$-cycle. Thus the
determinant has two nonzero permutation monomials of
opposite signs as formal monomials. Divide their unsigned
permutation products to express singularity as
$$
                         r_C r_D r_G r_E=1 ,
$$
each factor the ratio of the two nonzero slacks on that
support. Each ratio is injective on its pencil. Indeed
the two evaluations are linear forms on the two-dimensional
space of generalized circles through the prescribed pair.
Their common kernel is zero since the four marks are
neither concyclic nor collinear. Retain a common sign of
each individual slack on a constant fraction of each list.
If the ratio product is positive, take logarithms of
absolute values. Choose the upper strict halves of all
three varying lists if the sum of their medians plus the
fixed log ratio is nonnegative, and the lower strict halves
otherwise. Injectivity gives a fixed positive fraction
in each, with sum strictly on one side of zero. For a
negative ratio product no such selection is needed.
All remaining triples have nonzero determinant of one
sign and belong to the family by closure. This proves the
third claim.


## 5. Using a common multiplicity range [PROOF]

Suppose $k\ge n^{1/20+\eta}$ for fixed $\eta>0$. Use as
root pool the intersection of the original pruned graph
with the prepared positions after the matching of
[induced extensions §§4–5](quadrangle-induced-trees.md),
including the short and long list and global excess
exclusions of [recursive windows §2](quadrangle-recursive-windows.md).
Drop whole endpoint pairs whose original pruned multiplicity
exceeds $R$, with the constant large for the allotted loss.
There is $\gg w^6$ original weight here by the frozen recount
of induced extensions. Take any family in this pool of weight
$\ge c w^6$, with the orientation assignment as before. Allow
a choice per root of the next or the previous quarter of the
list from the entering position $bq$. The quarter need not
contain the entering position. This result uses adjacency
to that position. An arbitrary remote quarter is not covered.

All three results in §1 now hold with $Z$ replaced by
$k^{\epsilon/2}$ for a sufficiently small fixed
$\epsilon=\epsilon(\eta)>0$, and constants depending also
on $\eta$. In particular the interval grid has side
$\gg_{c,\delta,\eta}\log n$ and the actual product has side
$\gg_{c,\delta,\eta}\sqrt{\log n}$ in arbitrary dense families.

Indeed $R\le k^{2-\epsilon}$ for small fixed $\epsilon$,
since $n^{1/9}k^{-2/9}/k^2=(n/k^{20})^{1/9}$.
Bin the opposite copies by their original pruned
multiplicities in a bounded number of intervals $[A,B]$
with $B/A\le k^{\epsilon/8}$ and $B\le k^{2-\epsilon}$,
assigning boundary values only once. Then
$$
                      A k^2/B^2\ge k^{\epsilon/2}.
$$
One bin carries a fixed positive fraction of the root mass.
In the next step restrict **all four positions** of the
auxiliary events to the prepared original copies in this bin.

All but $\epsilon_0 I$ positions of the bin are robust
crossing anchors of load $\gg_{\epsilon_0} w^2k$ within
this restriction. Here $\epsilon_0$ can be any sufficiently
small fixed constant. More precisely use the ordered
erasures at $j=1$ and the crossing-role status alone of
[recursive windows §§3,7](quadrangle-recursive-windows.md)
without the block or list rules. If $\epsilon_0 I$ statuses
are lost take that many failed copies. The initial local
lower bound on them is $\gg_{\epsilon_0} w^6$ by
[ordered depth §§2–3](quadrangle-ordered-depth.md).
Any ordered erasures encountered restrict with their
certificates. Outside their cost the first individual loss
of a crossing status is charged to its failing test, and
its nonforbidden load is at most the test threshold.
The same estimates as in recursive windows apply, since
all multiplicities only decreased and the local lower
bound uses the failed copies alone. This is a contradiction
with sufficiently small load and forbidden-list constants.
For simultaneous incidences take $m=\lfloor c_0 k\rfloor$
with $c_0$ sufficiently small. The finite bin count can
be bounded in terms of $\eta$ before choosing any preparation
constants. Fix the density to be retained and $\epsilon_0$
first, then the test constants and the global excess cutoff.
For a family of a specified density this ordering is uniform
over the family.

Discard as entering positions the failed copies, then on
each original list of length $N_G$ split into 16 consecutive
blocks as above. Exclude the first and last
$\lceil\rho_0 N_G\rceil$ robust bin positions of each block,
with small fixed $\rho_0>0$. This costs $O(\rho_0 I+n)$
positions. By the frozen load $\le 8wU$ per copy the two
discards leave a fixed positive mass in the chosen bin.
Every other entering position sees at least $\rho_0 N_G$
robust bin anchors inside the same block in **each**
direction, hence in either allowed quarter. For any fixed
root, contacts with its old marks and supports remove
$O(1)$ positions. The excess exceptions in recursive windows
§§2,4 cost $O(b_*)=o(w)$ positions here, using $b_*$ for
the block-length parameter in that paper. This absolute
bound follows by summing $H_v$ for the three external
circles over all distinct marks and counting each twice
on a list. Thus even a small fixed fraction $\rho_0$
suffices. Each remaining anchor allows the induced
continuation in the bin.

Apply §2 to the retained roots, using the full original
product for the comparison. The selected $h,b,q$ now
has $\gg l$ dense layers with $l\ge A$. Take a common
direction class for each $G$. On its prescribed side the
representative has weight $\gg w^3k$, at cost $O(B^2)$
per $F$ by the new connector cap. Hence the number of
distinct sites at one common $F$ is
$$
                 N\gg l k^2/B^2\ge A k^2/B^2
$$
up to a fixed factor. Sections 3–4 apply. For the closed
case the extra discards depend only on $G,b,q$ in the
chosen orientation and do not remove individual $D,E$
choices at fixed base.

## 6. Simultaneous incidences for an actual product [PROOF]

For this refinement use $j=1$, $m=\lfloor c_0 k\rfloor$
in either preparation. Take any actual product just obtained,
reducing its sizes by constant factors so that each is at
most $c' m$ for sufficiently small $c'>0$. This is allowed
also for the linear product. The initial supports $C,D,E,G$
have exactly the prescribed incidences with the four fixed
marks. The $D,E$ and $C$ are already clean against all the
new points and sites by the product property. Distinct
$G$ have only $b,q$ in common. Hence no new site or
departing mark on any $G$ can be on a different $G$.
No new crossing site is an original mark by
[ordered depth §4](quadrangle-ordered-depth.md).

To clean the endpoints on $F$, independently color its
original marks red or green. Keep a layer if its two
endpoints on $F$ are green and every original mark on
$F\cap G$ is red. At most two red requirements occur
and none conflicts with the two green requirements by
individual validity. Some outcome retains at least $1/16$
of the layers. Thus no retained terminal endpoint lies
on a retained middle support. Terminal endpoints may
repeat between layers.

Forget both new connectors of each layer and rechoose
them one at a time in its final auxiliary event family
while keeping all four marks and both crossing copies
fixed. As in [return fans §5](quadrangle-return-fans.md)
the last-edge rule gives more than $m$ choices with
the other three copies fixed, including after the first
replacement. Avoid all retained initial and crossing
supports, earlier new choices, and every extraneous
ordinary mark and site in the entire union. There are
$O(1+c'm)<m$ exclusions, since through the two specified
endpoints an additional distinct point excludes at most
one circle. The as-yet unreplaced connectors in other
layers impose no conditions. Both replacements preserve
rank and the crossing. Thus the product can have joint
incidence exactly the union of the prescribed ones,
including degree two for each recorded crossing site.
The individual auxiliary tests need not be imposed again.
Only the geometric continuations and membership in the
residual event family are being asserted.

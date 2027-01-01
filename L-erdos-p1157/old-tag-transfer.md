# Arbitrary partial fillings without a loss of density

[PROOF, provisional hand proof] This gives the actual-to-model
direction for arbitrary prescribed partial Latin fillings, with
no density or count rescaling in the conclusion. It uses the
embedding of [mixed lifts §7](mixed-lifts.md), the conditional
coupling of [overlapping moves §5](ramsey/overlapping-moves.md)
and an initial vertex partition in [lift profiles §2](lift-profiles.md).

## 1. Statement

Take a partial Latin base of order $m$ with prescribed partial
Latin fillings of order $h$, $n=mh$. Each occupied base cell
has a prescribed single axis on which the old letters are
randomly relabelled. The axes may vary in this reduction.
Use the full order as denominator, including missing positions.
For a fixed palette use the densities and ordered complete
square counts of all colour words on the requested pivots.
Both $m,h$ tend to infinity.

Assume that for the doubled **full** fillings and coupled laws in
§2 the deterministic hypotheses of [lift profiles §2](lift-profiles.md)
hold with high probability. Then with high probability **every**
actual colouring on the original partial fillings admits a field
of colour subprobabilities on independent triples of $h$ tags per
base cell giving all statistics to additive $o(1)$ in normalized
units. A subprobability means that the probabilities for the
palette sum to at most one. Record only words with all four
slots present. The same field works jointly on all requested
pivots. The model omits trivial base squares and always draws
seven independent tags with the specified incidences.

In particular this applies at the unshuffled pivots under
the hypotheses of [two-step bases](two-step-bases.md), or at
$h=o(m)$ on arbitrary partial bases by
[four-step bases](four-step-bases.md), with two uniform images
and eight independent boxes. In those applications a common
axis is shuffled. No positive lower bound on the density of
each individual filling is imposed. The conclusion is one-way.
An empty prescribed filling would already prevent a general
reverse comparison with arbitrary subprobabilities.

## 2. Coupled extension of the table

Extend each partial Latin filling to order $2h$, on all three
axes placing its old letters in the first $h$ positions.
For clarity fill the old holes by $h$ new symbols using an
edge colouring of the bipartite graph of holes. The missing
row-symbol incidences of the old rows have maximum degree $h$
and can likewise be decomposed into $h$ matchings for the new
columns. The remaining column-symbol graph is $h$-regular and
decomposes into the $h$ new rows. These decompositions follow by
padding to a regular bipartite multigraph and successively taking
perfect matchings. Fix the extensions before relabelling.

For each original permutation $\pi$ generate a fresh independent
template $\rho$ on $[2h]$. Choose a uniform $h$-subset $J$ to be
mapped to $[h]$, fix $I=J\cap[h]$ pointwise, send $J\setminus I$
uniformly bijectively to $[h]\setminus I$, and send the remaining
inputs uniformly bijectively to the second half, with independent
bijections. Put
$$
                        \pi^+=(\pi\oplus{\rm id})\rho .
$$
If $\pi$ were fully uniform the result would be fully uniform,
by conditioning on $J$. Given the template, each list of $t$
distinct image queries uses at most $t$ distinct queries to the
small permutation. Thus uniformity up to $t\le h$ is preserved.
Independence on lists of boxes is preserved by the independent
templates. This argument uses no conditional law of permutations
given an actual colouring.

Now fix the **entire** small randomized table and its shuffles.
Fix one adaptive colouring there. Retain each old edge exactly
when its original input on the shuffled axis belongs to $I$
in its box. It then has all three of the very same physical
vertices in the extended table, including the actual relabelled
letter. Give it its original colour. Give every other position
in the extended table a new null colour. The retention probability
of a specified edge is $1/2$ conditional on the small experiment.

## 3. The four slots and the old vertex classes

For any density statistic the conditional expected extended
answer is $2^{-3}$ times its small answer, from the probability
$1/2$ and the area factor $1/4$. For a four-colour word with no
null slot and a nontrivial base square, the four **boxes** are
distinct even if the two crossed pivot names coincide. Each
retained entry is unchanged. Hence the extended conditional
expectation in normalized units equals
$$
        2^{-4}2^{-3}=2^{-7}                                      \tag{1}
$$
times the original statistic with the same base restriction.
There is no counting of a square whose entries coincide only
in their projection. All four edges in a non-null word are old
and so the record is exactly an original physical square.
Trivial base squares cost $O(1/m)$ by fixing pivot and first
arm and using at most $h$ choices of the other arm in the same
base box.

These estimates hold with conditional error $o(1)$ with
probability tending to one, uniformly in the chosen small
experiment and colouring. Indeed a specified box occurs in
$O(mh^3)$ descriptions in each orientation since it has at most
$h^2$ choices for a fixed slot and the other arm has at most
$mh$ choices. There are at most $n^3$ descriptions. Indicators
of records having disjoint lists of boxes are conditionally
independent in the template randomness. Thus the conditional
variance in normalized units is $O(m^{-2})$. The corresponding
density estimate uses the $h^2$ entries per box. Use a union
bound over the fixed list of statistics.

On the doubled table run the actual-to-model proof with the
old/new partition on **every vertex fibre** present from the
beginning. This is a fixed two-class partition per vertex.
It adds only a bounded initial refinement in the diagonal energy
increments. The further label and vertex refinements preserve
it. In the finest simplex comparison include the individual
mass tests for each colour on the eight initial class triples.
These are products of three unary indicators, available in the
weighted discrepancy. More explicitly, on a fine atom all
actual mass outside the old triple is null. One may require
only the null vector there, since in the separating linear
test the discrepancy on those atoms is just the discrepancy
between total actual and product mass tested by the null
coefficient. Equivalently first fit the simplex and move the
$o(1)$ fitted non-null mass on those atoms to null. The cost
is $o(1)$ on every statistic by the full slot marginal bound.
Use the same model at all stages by aggregation. The final
classes can be represented on the doubled tags preserving the
old and new halves since all frequencies are actual multiples
of $1/(2h)$ and each class lies in one half.

The resulting non-null probabilities vanish unless **all three**
tags are old. Restrict to the old halves, and omit null. This
gives the claimed subprobability field. In the doubled model
the densities are exactly $2^{-3}$ times the restricted ones.
Each non-null square word has mass exactly $2^{-7}$ times the
restricted mass. All seven tags must be old, including the
separately drawn pivot tags when the crossed names agree.
These are precisely the scalings in the conditional experiment.
Thus comparison at the doubled order yields comparison at the
original order, up to fixed multipliers on the errors only.

## 4. Simultaneity and consequences

If the conclusion for all small colourings failed with probability
bounded below at some fixed tolerance, choose the first bad
colouring by a deterministic ordering depending only on the small
experiment. The conditional estimates of §3 apply to this one
choice. The doubled good event has unconditional failure probability
$o(1)$ and is uniform in the colouring, so the two events intersect
on small bad outcomes for large orders. The restriction just proved
contradicts badness, choosing the doubled tolerance sufficiently
small. There is no union bound over adaptive colourings.

The threshold comparison of [two-step bases (5)](two-step-bases.md)
allows subprobabilities by treating null as unmarked. In particular
the following two conclusions of that note survive arbitrary
partial fillings, with the density measured in the full order.

* Over abelian group bases, every fixed positive-density mark
  gives cubic counts at each unshuffled pivot.
* Over all group bases, the same holds at density at least
  $1/2-\epsilon$ for an absolute $\epsilon>0$.

These give unordered four-sets using exactly seven physical
vertices, with high probability simultaneously for all marks.
For example, the expected normalized intercalate count in the
small host is $O(1/m+1/h)$ directly. In a nontrivial base
description expose both matched boxes and then the two independent
crossed boxes. At fixed endpoint letters a given crossed pivot
tag is obtained with probability at most $1/h$ by single-image
uniformity and Latin uniqueness, whichever axis is shuffled.
Thus equality of the two crossed tags costs at most $1/h$.
Trivial base descriptions have already been bounded. Markov
applies on the uncoloured host, and there is bounded multiplicity
per unordered set. No extension entries are used as physical
witnesses in the small table.

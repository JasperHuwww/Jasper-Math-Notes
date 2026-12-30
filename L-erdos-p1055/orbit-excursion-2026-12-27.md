# A cost bound from positive prefixes

Local work on `L-erdos-p1055`, node `p1055_orbit_product_cover` v1.
This strengthens the first branch of the [earlier dichotomy](orbit-dichotomy-2026-12-27.md).
The finite path counts are external computations. The prefix lemma
and its numerical consequences are local Lean proofs. No Host check.

## Statement

Take a descending path of primes greater than 61, with

    u_i + 1 = a_i u_(i+1),    a_i ∈ {2,4,8,16,32,64,128,256}.

Write s for the number of edges and B for the sum of their binary
exponents. If there are no 28 consecutive twos, then

    25s ≤ 9B + 3076.                                             (1)

The same applies to any contiguous section with the stated alphabet.
It improves the old asymptotic coefficient 15/7 to 25/9, with a larger
additive error. In particular for s ≥ 422 the new lower bound on B
is stronger. The constants are sufficient, with no optimality claim.

On a missed orbit with this alphabet, s+B<m by the [chain reduction](orbit-chain-reduction-2026-12-27.md).
Thus if 9m + 3076 ≤ 34s, there must be 28 consecutive twos.
By the earlier two-sided test the path then has a run of length
at least s−534. If s≥32817 the run has length ≥s−46 and at most
23 edges on either side. The larger prime lower bound for that
test follows from m>2s. This includes every fixed m/s below 34/9
for all sufficiently large s, for example m≤(15/4)s and s≥12304.

## From the word to a positive prefix

Use the [one-way transition](orbit-frequency-2026-12-27.md) modulo 15.
Discard the last letter if present. Up to the first exponent 1 or 5
all remaining exponents are 3 or 7. Set aside that first occurrence
and its immediate successor if present. Everything after these in the
remaining word has exponent 1 or 5. This uses at most three set-asides.
Empty portions are allowed.

In this last binary portion move **upwards**, from smaller primes to
larger, by x ↦ a x−1, a=2 or 32. Set aside 56 edges at each end
(or all if there are fewer than 112). Of the central portion set aside
the initial string of twos of length at most 27. The rest has h blocks

    32 followed by l_i twos,    0 ≤ l_i ≤ 27.

The numerical check below says that in the central portion, if
every nonempty prefix of a sequence of whole blocks has strictly
positive score ∑(4l_i−5), its total score is at most 201. This is
used for sequences starting at arbitrary block boundaries. Define

    P_j = 4 ∑_(i<j) l_i − 5j,     0 ≤ j ≤ h.

Take the **last** i minimizing P_i. Then P_i≤0 and P_j>P_i for
i<j≤h. The suffix from i has strictly positive prefixes unless it
is empty. It follows that P_h≤201 even for the whole sequence.
The empty suffix has score zero.

Write a for the number of initial letters of cost at least three,
e for the total set aside and G for the sum of the l_i. Then

    e ≤ 3+112+27 = 142,     s = a+e+h+G,    B ≥ 3a+e+5h+G,
    25s−9B ≤ −2a+16e+4(4G−5h) ≤ 2272+4·201 = 3076.

The declarations `last_low`, `total`, `gap_bound`, `cost` and
`threshold` in [OrbitExcursion.lean](code/OrbitExcursion.lean)
check this step for a general bound H. They take the positive-prefix
bound and the word accounting as hypotheses. They do not certify
the external search.

## Why the finite computation includes every relevant path

Let R=7·11·13·17·19·29=9376367. At each prime a path vertex must
be nonzero. We use 32 rounds of pruning modulo R and 24 further
rounds for each auxiliary prime. Rounds count **individual letters**.

1. Begin with all units modulo R. Draw edges x → ax−1 between them
   for a=2 and a=32. One simultaneous round keeps every vertex
   with at least one predecessor and one successor in the previous
   set. After t rounds every path vertex at distance at least t
   from both ends of the binary portion survives, by induction.
   After 32 rounds 907715 vertices remain. Use the induced graph.
2. At every remaining vertex x and each auxiliary prime p start with
   all nonzero labels S_p(x). For one round take the union of forward
   images of the predecessor sets over incoming edges, intersected
   with the union of inverse images of successor sets over outgoing
   edges, always excluding zero. All assignments are simultaneous.
   The same induction shows that after t rounds the actual labels
   survive at distance at least 32+t from both ends. The separate
   primes need not select the same edges at this stage, which can
   only enlarge the search.
3. Build the 1238322 whole-block edges in the base graph. Check
   all intermediate vertices. For a block leaving x, begin with
   the current label subset at each p. Apply the block, dropping
   every label that reaches zero at **any** step. Intersect the
   result with the surviving set at the target. An empty set
   rejects the block. The test only uses the 24-round sets at
   block boundaries, which is sufficient for inclusion.
4. Start at every base vertex with the full surviving label sets.
   Enumerate all block extensions with positive cumulative score
   and nonempty label sets. In particular there is no truncation
   at an assumed maximal score. The depth guards abort the program
   with an error if reached.

| p | Nonzero (base vertex, label) pairs after round 24 |
|---:|---:|
| 23 | 9919028 |
| 31 | 15119369 |
| 37 | 22424219 |
| 41 | 27644987 |
| 43 | 27933195 |
| 47 | 31232493 |
| 53 | 36963968 |
| 59 | 41952531 |
| 61 | 43552948 |

[Forward check](code/power_live.cpp), C++17. There were 505005460
visits including the 907715 roots. The longest strictly positive
prefix sequence had 121 blocks. The greatest score was 201.

[Reverse check](code/power_live_verify.cpp), C++17. This version
marks sources and targets in a scan of forward edges. It computes
each auxiliary support by intersecting the two separate one-sided
reachability sets at distance 24. The intersection is equivalent
because paths to the left and right can be joined at a common
vertex and common label. It uses a different indexing of the bits,
traverses the blocks backwards, and applies the map x ↦ (x+1)/a
in each prime field. The initial base size, block count and all
nine labelled counts agreed. There were 485904169 visits and the
depth was 122. The greatest score was again **201**.

The counts of positive-prefix walks need not agree under reversal.
The maximum must agree. Each finite labelled path is feasible
backwards exactly when it is feasible forwards, since the maps are
invertible and the set filters at block boundaries are the same.
Every contiguous subpath is feasible. A path of maximal score can
be shortened to one with positive prefixes by cutting at the last
minimum. This works from either end. The bounds thus hold in either
direction even though the traversals differ.

Both programs ran locally with Clang C++17, optimization level 3,
warnings enabled and assertions active. Each starts from all the
base units without input files. Only a successful exit after the
`complete` line establishes an exhaustive traversal. Counts use
64-bit integers. Masks use at most 61 bits. The largest base
multiplication is at most 32R, which fits a signed 32-bit integer.

## Density gap and exceptional letters

Write d for the number of twos among the s letters. In the case
without 28 consecutive twos we have d≤e+G. Therefore

    9d + 5a − 5s ≤ 4e + 4G − 5h ≤ 769.

This is `density` in the Lean module. In particular there is a gap
independent of K. If s≥32817 and all vertices exceed 32770 then either

    9d ≤ 5s+769,      or       a run has length ≥s−46.

In the latter case d≥s−46. The dichotomy does not assume a bound on
m/s. The run can lie strictly inside the word. At s≥32817 it meets
both the five-term and the nine-term length conditions of the
[positive sum test](orbit-positive-2026-12-27.md).

For arbitrary paths we can cut at J exceptional letters outside the
alphabet. In each of the J+1 sections choose one maximal run with
length at least 28, if present, with contribution zero otherwise.
Write G* for the sum of these selected lengths. In a section with
a selected run, at most 534 other letters occur. Its deficit in
(1) is at most 16 times its length and its deficit in the density
bound is at most 4 times its length. In a section without such a
run use (1) and the density bound. Thus

    25s ≤ 9B + 16 G* + 8544(J+1) + 16J,
     9d ≤  5s +  4 G* + 2136(J+1) + 4J.

For arbitrary exceptional letters take B to be the sum of the floors
of their binary logarithms and the exact binary exponents elsewhere.
Each exception costs at least one, so the error terms allow even
the maximal shortfalls 16 and 4. In a miss this gives

    34s < 9m + 16 G* + 8544(J+1) + 16J.

The Lean theorems `section_loss` and `piecewise` verify the section
accounting under the two alternatives, before adding exceptional
letters. For bounded J and m/s ≤ 34/9−ε with fixed ε>0, some run
therefore has length at least (9εs−8544(J+1)−16J)/(16(J+1)).
For J=o(s) the same reasoning gives a linear total selected length
and a diverging maximal run, with no assertion of a single run of
linear length. The earlier criterion based on at least 28 doublings
is still needed to bound the number of letters outside a selected run.

## Limitations

This leaves a gap to m≤4s even at K=1. The alphabet restriction is
material and there is no general bound here on J. Even if a long
run is known, the pure doubling problem survives. The estimate
cannot by itself prove the original orbit cover.

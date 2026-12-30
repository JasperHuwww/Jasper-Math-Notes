# At K = 1 a restricted miss has an almost complete doubling run

Local research for `L-erdos-p1055`, node `p1055_orbit_product_cover` v1.
No Host verification. The graph searches are external finite computations.
The [global growth equivalence](orbit-growth-2026-12-27.md) is independent
of these computations.

## Result and scope

Read a path of primes downwards, with s edges, u_i+1 = a_i u_(i+1).
Use the alphabet

    A = {2,4,8,16,32,64,128,256}.

If all multipliers belong to A, let B = ∑ log₂ a_i and let d count
the twos. For vertices above 61 and **no 28 consecutive twos**,

    965s ≤ 321B + 119186,                 (1)
    321d ≤ 160s + 29794,                  (2)
    B < 3s  implies  s ≤ 59272.           (3)

In particular 965/321 = 3 + 2/321. This crosses the cost threshold
3 left open by the [25/9 estimate](orbit-excursion-2026-12-27.md).
The bound (2) forces d < s/2 for s > 59588.

In a missed orbit m > s+B by [the exact reduction](orbit-chain-reduction-2026-12-27.md).
For K=1 we have m ≤ 4s, hence B < 3s. For **s ≥ 59273**, (3) forces
28 consecutive twos. The previous [two-sided bound](orbit-dichotomy-2026-12-27.md)
now gives a single maximal run of length L ≥ s−46, with at most
23 edges on either side. Its hypotheses s ≥ 32817 and vertices above
32770 hold since m > 2s and the vertices exceed 2^m. More generally
(1) forces a run if 321m + 119186 ≤ 1286s. This includes any fixed
ratio m/s below 1286/321 for sufficiently large s.

At the lower end y of the run all L+1 numbers 1+2^j(y−1) are prime
and in (2^m,2^(2m)). Moreover 2L < m ≤ 4L+184 when K=1.
For these actual endpoints the base n=y−1 satisfies n < 2^(7L+341)
by [the preceding edges](orbit-growth-2026-12-27.md#3-application-with-a-restricted-alphabet).
This gives a genuine pure miss with the same m and length L.
The shortened miss uses the relaxed upper bound 4L+184. It need
not satisfy m ≤ 4L.

## Accounting

The modulo-15 phase lemma, as used in the earlier bound, yields an
initial segment of length a with letters 8 or 128, at most two
transition edges, a segment with letters 2 or 32, and at most one
last edge. Let r count the letters 128 in the initial segment.
Its cost is 3a+4r. Across an 8 the nonzero representative mod 7
increases by exactly one going down the path. Across a 128 it drops
by at most five. Thus a ≤ 6r+5. This avoids any additional enumeration
of the initial segment.

Read the segment of 2 and 32 upwards by x ↦ a_i x−1. Set aside up
to 56 edges from each end, taking the entire segment if needed.
Set aside also the initial ungrouped twos in the remainder. There
are at most 27 of these. In total at most e ≤ 3+112+27 = 142 edges
have been set aside. Group the remaining edges into h blocks, each
a 32 followed by l_i twos, 0 ≤ l_i ≤ 27. Empty portions are allowed.
For the sharper bound, index these **whole blocks in reverse order**.
Write G_j = ∑_(i<j) l_i and G = G_h. Then

    s = a + e + h + G,    B ≥ 3a + 4r + e + 5h + G,    d ≤ e + G.

## The prefix argument

Give a block score l_i−1. The input Check(c,H) concerns arbitrary
intervals of at most c consecutive whole blocks. If every nonempty
prefix of that interval has nonnegative score, the interval has length
strictly below c and score at most H. The reverse search below gives
c=161, H=63. The forward search alone gives c=174, H=63.

Take the last minimum i of P_j = c(G_j−j)+j on 0 ≤ j ≤ h.
Every nonempty prefix of the suffix starting there has positive
P-increment. For prefixes of length at most c, integrality makes the
unweighted score nonnegative. Check(c,H) applied to the first c
blocks rules out h−i ≥ c. Applying it to the whole suffix gives

    P_h ≤ P_h−P_i ≤ cH+c−1,    c(G−h)+h+1 ≤ c(H+1).

For c ≥ 2 the accounting and this last inequality give

    (6c−1)s ≤ (2c−1)B + 4c(H+143) + 6,
    (2c−1)d ≤ (c−1)s + c(H+143)−1.

For the first line the initial segment contributes at most
2a−4(2c−1)r ≤ 10 to the difference, the e set-asides at most 4ce,
and the blocks at most 4P_h. For the second, the contribution of the
blocks is P_h and the initial segment can only help.

If B < 3s put δ=G−h. We have δ ≥ 2r+1−e and h ≤ c(H+1−δ)−1. Hence

    s = a+e+2h+δ ≤ 2c(H+e)+4+(8−4c)r ≤ 2c(H+142)+4.

This gives the preliminary bounds. With forward data only the last
upper bound is 71344. The reverse result lowers it to 66014 before
charging the 32s in the boundary strips.

## Recovering the cost of the boundary strips

Use R₀ = 143 = 11·13. For every interval of n binary letters containing
x occurrences of 32 and no run of 28 twos, the strip estimate is

    4n ≤ 37x+108.

The proof is in [OrbitBoundary.lean](code/OrbitBoundary.lean). A
seven-bit table F on the 143 residues, packed least significant entry
first, satisfies 0 ≤ F ≤ 108, F(1)=108. For unit residues v and
corresponding unit outputs the kernel checks

    4+F(2v−1) ≤ F(v)                     if v ≠ 1,
    4+F(32v−1) ≤ 37 + (0 if v=1 else F(v)).

This table can be found by starting at zero except for F(1)=108
and repeatedly enforcing the two lower bounds at v ≠ 1. The proof
only uses the entries and the inequalities. In the descending path
replace F(1) at a vertex by four times the run length ending there,
at most 108. A two at residue 1 adds exactly four to the potential
and a 32 resets the run. At any other residue the inequality for a
two applies directly. Telescoping gives the strip bound. The Lean
theorem `strip` works from any index, including inside a run.

If the binary portion has fewer than 112 edges, e ≤ 114 and the
coarse estimate suffices. Otherwise one boundary strip has length 56,
the other 56+q including the ungrouped twos, 0 ≤ q ≤ 27. Let v,z
count the 32s there and put x=v+z. For the shorter binary portion
use x=0, ignoring all extra cost. In either case

    161e−321x ≤ 19491.

Indeed e ≤ 115+q in the two-strip case, v ≥ 4, and z ≥ 4,6,7 for
q in [0,17], [18,26], {27} respectively. The middle range gives
the largest upper bound 161·141−321·10 = 19491.

Now B ≥ 3a+4r+e+5h+G+4x, and d+x ≤ e+G. In the proof of (1)
the boundary term is at most 4·19491 instead of 4·161e. For (2)
it is at most 19491. With B < 3s the earlier bound on δ improves
to δ ≥ 2r+1−e+2x. Substituting it gives

    s ≤ 322H + 2(161e−321x) + 4 + (8−644)r ≤ 59272.

This proves (1)–(3) with the reverse input. The table and the linear
inequalities are kernel-checked independently of the large search.

## Exhaustive computations

[Forward source](code/power_balance.cpp) and
[reverse source](code/power_balance_reverse.cpp) implement the two
tests. [Batch records](code/power_balance_counts.txt) give all
half-open ranges, recursive visits including roots, maximum depths
and peak scores. Both programs use C++17 and four threads. They accept
optional start and end indices in the sorted list of base vertices.
I used -O3 -std=c++17 -Wall -Wextra. Both guard against excessive depth
by aborting the computation. Neither guard fired.

1. Begin with units mod R = 7·11·13·17·19·23 = 7436429. Edges send
   x to 2x−1 or 32x−1. Delete vertices without a predecessor or without
   a successor in the previous set for 32 simultaneous rounds.
2. On this fixed graph attach every nonzero residue at each auxiliary
   prime 29,31,37,41,43,47,53,59,61 independently. Require support for
   24 steps on each side under the same affine edge maps. Forward code
   updates both directions together. Reverse code computes the two
   one-sided supports independently and intersects them. These checks
   are necessary by induction for a true occurrence at distance ≥56
   from both ends of the segment. Different primes may permit different
   supporting paths, which can only admit extra cases.
3. Build whole blocks, retaining every intermediate base vertex.
   For each auxiliary prime transport its mask through the entire
   block, excluding zero at every step and intersecting the destination
   mask. The reverse code undoes the twos first, then the 32. It uses
   a different bit indexing convention. All maps are invertible at
   the tested primes. An actual path supplies a surviving label at
   each prime all along every tested interval.
4. Start at every base vertex. Reject a branch if any mask empties
   or if the running score becomes negative. Record every other
   prefix, including those of score zero. Both procedures retain
   679198 base vertices and 902887 directed blocks. The nine support
   totals also agree. Each scan returns the full maximum over its
   own prefix condition. Depth need not agree under reversal.

| Order | Start range | Visits | Depth | Peak |
|---|---:|---:|---:|---:|
| Forward | [0,4096) | 61515772 | 146 | 57 |
| Forward | [4096,679198) | 9674328406 | 173 | 63 |
| Forward total | [0,679198) | 9735844178 | 173 | 63 |
| Reverse | [0,679198) | 9501444983 | 160 | 63 |

All three processes exited successfully. Summing and taking maxima
over the 166 forward batches and 83 reverse batches reproduces these
figures. Each direction covers every starting index exactly once.

## Other multipliers

Let J edges be outside A. Split at them into J+1 sections, possibly
empty. Assume the primes exceed 61. In a section with a run of 28
twos select one maximal such run of length g. Its length n satisfies
n ≤ g+534 by the earlier two-sided test. Otherwise set g=0 and use
(1). In both cases the section cost b satisfies

    965n ≤ 321b + 644g + 343896.

Let T be the sum of the selected lengths. Giving the J exceptional
multipliers cost at least one each gives, for total binary cost B,

    965s ≤ 321B + 644T + 343896(J+1) + 644J.
    At K=1,  s < 322(T + 535J + 534).

Thus J=o(s) forces T ≥ s/322−o(s) and a run of length tending to
infinity. For bounded J some single run has length proportional to s.
This calculation does not bound J for a general path.

## Verification boundary

[OrbitBalance.lean](code/OrbitBalance.lean) checks the phase lemma,
the general prefix argument, the cost, density and shortness
inequalities, the numerical substitutions, and the sum over sections.
It also checks extraction of a pure miss from a run and the conditional
cover theorem. The hypotheses `Check`, `Account`, `Section` and
`Alternatives` make the remaining inputs explicit. [OrbitBoundary.lean](code/OrbitBoundary.lean) adds the kernel proof
of the strip estimate, the strengthened constants and the growth
obstruction using `Boundary` and `Tested`. The graph searches,
the earlier long-run flank computation and their full connection to
the word decomposition are outside Lean. The growth estimate for
unrestricted pure prime ladders is open.

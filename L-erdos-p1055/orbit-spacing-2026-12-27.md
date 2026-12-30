# Two long runs force a large excess product

Local P1055 research on `p1055_orbit_product_cover` v1. This gives
a quantitative lower bound for all descending prime paths and for
the class function of P1055 itself. The full node remains open.

**Update.** Section 8 improves both coefficients 144 below to 345
in local Lean and supplies a separate bound at offset 4.

## Statements and verification status

Let U(0)=1, U(h+1)=2^U(h), and L(r)=min{h : r≤U(h)}.
Subtraction in exponents is natural subtraction, truncated at zero.
The following theorems are in namespace `OrbitChain.Spacing`.

* For every prime p of class r≥2,

      2^(r+1+144·(L(r)−5)) < p.                                 (1)

  This is a local Lean theorem with no finite hypothesis. See
  [OrbitClass.lean](code/OrbitClass.lean), `class_144` and
  `expanded_144`. The latter expands the recursive definition used
  in ProofMesh's L1 statement `p1055_c2_unconditional_logstar_65536`,
  which has exponent r+16·(L(r)−6). The new proof uses no project
  theorem as a dependency. This comparison is with that particular
  statement. No priority claim is made.
* For every [descent](orbit-growth-2026-12-27.md) of s≥2 edges,

      2^(s+144·(L(s+1)−5)) < u₀.                                (2)

  [OrbitSweepTable.lean](code/OrbitSweepTable.lean), `certified_144`,
  gives d with s+1≤U(5+d) and 2^(s+144d)<u₀. This implies (2).
* A larger finite calculation gives 2048 in place of 144 with 6
  in place of 5, in both statements. The implication from
  `Supply 2048` is checked in Lean (`class_2048`, `descent_2048`).
  The large table is external. The smaller table `supply_144`
  is checked by the Lean kernel.

No Artin conjecture or estimate on the asymptotic distribution of
primitive roots is used. Even the larger bound adds only O(log* s)
to s in the exponent. The [equivalent growth goal](code/OrbitGlobal.lean)
requires an exponent at least Ks for each fixed K and all large s.

## 1. Prime runs and the two boundary conditions

Read a prime path upward from a prime x≥5. An edge takes x to 2jx−1
with j≥1 integral. For an interval let E be the product of its j's,
and call j=1 a doubling. Separate the n edges with j>1 by n+1 runs
of doublings with lengths L₀,…,Lₙ. Include empty initial, final or
interior runs. For i<j let Eᵢⱼ be the product of the separating factors,
wᵢⱼ=⌊log₂ Eᵢⱼ⌋ and Iᵢⱼ the sum of the run lengths strictly between i
and j. Then

    j−i ≤ wᵢⱼ,      wᵢₖ + wₖⱼ ≤ wᵢⱼ.

For 2≤w≤W set B(w)=w²−2(w mod 2), H(w)=2w². Put B(1)=2, H(1)=0.
The input `Supply W` gives for each 2≤w≤W a set S of distinct primes
p≤2w²+3 with the sweep property and ∏S≥2^(B(w)+1). At odd primes
it suffices that 2 have order p−1, and 2 itself has the sweep property.

For a run of length l starting at b the vertices are 1+2^t(b−1)
for 0≤t≤l. If p≤l+2 is a sweep prime and p<b, then p divides b−1.
Indeed the other residues give a multiple of p among these vertices.
Both endpoints are therefore 1 modulo p. If l>2w², automatically
b>2w²+3. Fermat at b gives l+1<b, leaving only b=2w²+3 to check.
A run of positive length forces 3 | b−1, impossible for this b
since the squares mod 3 are 0 and 1. See `fermat`, `pure_three` and
`large` in [OrbitSpacing.lean](code/OrbitSpacing.lean).

Take two runs i<j, with w=wᵢⱼ≤W. The interval from the end of i to
the beginning of j has m=j−i+Iᵢⱼ edges, starting with a non-doubling.
For endpoints x,y its exact affine formula gives

    y−1 = 2^m Eᵢⱼ (x−1) + z,      0 < z < 2^m Eᵢⱼ.             (3)

This follows by iterating z ↦ 2az+2(a−1) for successive factors a,
starting from zero. If both run lengths exceed H(w) with w≥2, then
∏S | z. But if Iᵢⱼ+2w≤B(w), then z<2^(B(w)+1), impossible.
For w=1 there is exactly one separating factor a=2 or 3. Two
positive lengths would imply 3 | 2(a−1), again impossible.
In particular, for all w,

    Iᵢⱼ + 2w ≤ B(w)  implies  min(Lᵢ,Lⱼ) ≤ H(w).              (4)

## 2. A quadratic bound for all runs except one

The key is to apply (4) to both halves at a largest internal run.
First suppose both endpoints are at least as long as every internal
run. Then the hypothesis of (4) holds. This is immediate if j=i+1.
Otherwise split at k of maximal internal length. Each subinterval
has dominating endpoints. Let a,b be the two weights ordered so a≤b.
By induction the inner sums on the two sides cost at most
B(a)−2a and B(b)−2b, and Lₖ≤H(a). For w≥a+b,

    B(a)+B(b)+H(a) ≤ B(a+b),
    B(a+b)−2(a+b) ≤ B(w)−2w.

For a≥2, 3a²+b²≤(a+b)² with slack 2a(b−a) if b>a. For a=b the
sum is even. This accounts for the two-bit correction at odd w.
The case a=1 uses H(1)=0. Thus the inner lengths cost at most
B(w)−2w, as claimed. In this case adding the shorter endpoint
still gives at most 3w².

For an arbitrary interval, if the endpoints fail to dominate,
split again at a largest internal k. At least one endpoint is
strictly below Lₖ. The two subinterval maxima therefore sum to
the global maximum plus Lₖ. Subtract the double-counted Lₖ and use
3a²+3b²≤3w². This proves

    ∑ Lᵢ − max Lᵢ ≤ 3⌊log₂ E⌋²      if ⌊log₂ E⌋ ≤ W.           (5)

The all-doubling case has zero on both sides. The Lean proof uses
`join`, `increase`, `bounded`, `except_one`, and `all_but_one`.
The conclusion applies to every ratio alphabet subject to the product
bound. No separate restriction on an individual factor is needed.

## 3. Length control and iteration

Put A=2^W and C=2^(3W²+2W+3). If E<A, at most 3W²+W edges lie
outside a longest run. Its starting prime z is at most
x·2^(3W²+W)·2^W. The run has length <z by Fermat. The whole
segment thus has length ≤Cx. See `pack` and `short` in
[OrbitClimb.lean](code/OrbitClimb.lean).

Starting afresh, end each full block when its product first reaches
A. Leave a possibly empty remainder. Each full block starting at x
has length ≤Cx+1 by omitting the last edge. Its final vertex y obeys
y≤xD·2^(Cx+1) for its actual product D, with no bound on D.
Let r be the original number of vertices. At the final remainder
starting at x we have r≤4Cx, since preceding edges strictly increase
the prime and the remainder has length ≤Cx. The constant permits
discarding two initial edges before this argument. These facts give
`Blocks` by `greedy`.

For k remaining full blocks and total remaining product E, maintain
xE≤v A^k. Then x≤v. After the next full block,

    y(E/D) ≤ [v A·2^(Cv+1)] A^(k−1).

Thus v can be replaced by v′=v A·2^(Cv+1) and 4Cv′≤2^(4Cv).
The factor D cancels. Initially x≥5 and E≥A^k. Choose t with

    5 A^(t+k) ≤ xE < 5 A^(t+k+1).

Use v=5 A^(t+1). If 20CA≤U(b), then 4Cv≤U(b+t), by induction
using z²≤2^z for z≥4. The k steps give r≤U(b+t+k). The seed holds
for (W,b)=(144,5) and (2048,6) since 3W²+3W+8≤U(b−1).
[OrbitTower.lean](code/OrbitTower.lean) proves this argument entirely
over natural numbers. With d=t+k, a path of s edges starting at x≥5
ends above 2^s(x−1)E≥4·2^s A^d.

For an arbitrary descent with s≥2, discard its last two edges and
read the rest upward. The new bottom is at least 5 by the elementary
size bound. Keeping the original r=s+1 in the block count gives (2).
For the class statement, the recursive definition guarantees a prime
of the preceding class dividing p+1. At class 2 choose a divisor >3
since the prime is outside class 1. In higher classes the predecessor
already exceeds 3. Ascend r−1 edges from a prime ≥5. This proves (1).

## 4. Checking the finite input

[OrbitSweepTable.lean](code/OrbitSweepTable.lean) contains 143 rows,
one for each w=2,…,144. The initial row includes 2. For each odd p
the kernel checks 2^(p−1)=1 mod p and 2^((p−1)/q)≠1 mod p for every
prime q dividing p−1. Lucas primality and the order theorem give
primality and the sweep property. Row cutoffs and distinctness,
all cumulative products, and their lower bounds are also checked.
The last cutoff is 41,475 with 1,626 moduli including 2.
No evaluation outside the kernel enters `expanded_144`.

[orbit_spacing.py](code/orbit_spacing.py) independently checks the
larger range. It sieves through 8,388,611, tests orders by stripping
the prime factors of p−1, and rounds products down to 96 leading bits.
It retains 211,098 odd primes, with a final lower binary logarithm
of 4,526,501. An independent replay using a factor sieve, no mod-8
filter, exact products through w=100 and only ⌊log₂ p⌋ per later prime
obtained 4,410,175, still above 4,194,304. Both have a unique zero
margin at w=13, where the 27 odd primes give ⌊log₂ Q⌋=167. This
explains why removing the parity correction would break the certificate.

## 5. A finite bound that charges the initial prime

[OrbitMarked.lean](code/OrbitMarked.lean) adds a formal left endpoint
at 1. Its artificial run has length s, and the next factor is j=(x+1)/2
to reach the actual starting prime x≥5. This endpoint satisfies every
divisibility needed on the left of (3) since 1−1=0. It is never used
as a prime or as the right endpoint. The w=1 check still uses 3 | 0.
The artificial run is at least as long as every real run.

Apply (5) with this artificial run omitted from the sum. There are
at most W non-doubling edges including the first artificial edge if
⌊log₂(jE)⌋≤W. Therefore

    ⌊log₂(jE)⌋≤W  implies  s+1≤3W²+W.                            (6)

For s≥3W²+W the integer jE is at least 2^(W+1). Since j≤x−1,
the last prime exceeds 2^(s+W+1). In particular `class_finite`
gives the following **kernel-checked** bound with no table assumptions.

    0≤w≤144,  r≥2,  3w²+w<r  imply  p>2^(r+w).

At r=62,353 the gain is already 144 bits. The iterated-log bounds
alone give a much smaller gain at that finite scale.

## 6. A second tower offset

[OrbitInitial.lean](code/OrbitInitial.lean) uses (6) to charge the
first block differently. For A=2^W and M=3(W+1)²+(W+1), use
`Supply (W+1)`. While xE<5A, we have jE≤3xE/5<3A, so s+1≤M.
End the first block when xD first reaches 5A, permitting an empty
block if x≥5A. If there is no crossing, r≤M+2. Otherwise its last
vertex y satisfies y≤xD·2^M. For the remaining product f and k full
blocks in the tail choose t with

    5 A^(k+1+t) ≤ xDf < 5 A^(k+2+t).

The initial v for the tail can now be 5 A^(t+2) 2^M. The same
tower argument starting at U(b+1+t) works provided

    3W²+4W+M+8 ≤ U(b).

This follows by applying the seed inequality with C replaced by
C·A·2^M, then using the original C for the actual tail transitions.
Hence r≤U(b+1+t+k), with 1+t+k paid for by the initial product.
The independent audit proposed the endpoint at 1 and the different
first block. The present Lean proof bounds the tail directly using v.

* `class_103` proves p>2^(r+1+103·(L(r)−4)) without a table hypothesis.
* `class_2047` gives p>2^(r+1+2047·(L(r)−5)) from `Supply 2048`.
  The latter table remains an external calculation.

## 7. Direct implication for the open node

[OrbitExcess.lean](code/OrbitExcess.lean) applies the kernel result
to the original predicate, including unnormalized inputs. For m≥2,
a miss with D<2^(s+145) supplies n,l with

    l≤s≤l+62352,   1+2^j n prime (0≤j≤l),   2^l n<2^(2m+1).

Indeed the prime path has top y≤Db and 2^s E(b−1)≤y−1.
Since b>D, this gives 2^s E≤D even without normalization. Hence
⌊log₂ E⌋≤144, and at most 3·144²+144=62,352 edges are outside
a largest pure run. The starting vertex v of this run satisfies
2^l v≤b·2^s E≤Db. Use n=v−1 and Db<2^(2m)+2^m. For fixed K
the pure growth hypothesis `Balance.Growth (4*K) (4*K*62352+1)`
therefore excludes all such misses at sufficiently large m.

The theorem `cover_iff_two` makes the following conjunction equivalent
to the full node.

1. For all k≥4, C≥0, the pure growth estimate `Balance.Growth k C`
   holds. All sufficiently long prime ladders have n≥2^((2k−1)l+2C).
2. In the original asymptotic range, exclude misses only for
   2s+145<m, 2^s | D, gcd(D,A)=1 and D≥2^(s+145).

The converse uses `pure_exact` to obtain actual misses with D=2^s
from pure windows. The normalized reduction uses `exact_of_rough`
at the true product to retain both projection conditions.
The first assertion and the remaining large-product assertion are
both open. The bound 62,352 is useful only at correspondingly large s.

## 8. Stronger finite certificates

Two follow-ups from the independent audit improve the unconditional
coefficients in (1). Both were integrated, rebuilt locally and checked
against independent integer computations. They have no external table
hypothesis. Use the same binary L and truncated subtraction as above.

| Lean namespace following OrbitChain.Spacing | Result for class r≥2 |
|---|---|
| FiniteCost.class_189 | p > 2^(r+1+189·(L(r)−4)) |
| FiniteCost.class_256 | p > 2^(r+1+256·(L(r)−5)) |
| FiniteCost.class_finite255 | p > 2^(r+255) if r>60408 |
| ReturnCost.class_345 | p > 2^(r+1+345·(L(r)−5)) |

[OrbitDescent345.lean](code/OrbitDescent345.lean) gives the expanded
statement `ReturnCost.expanded_345` and the unconditional improvement
to (2), namely u₀ > 2^(s+345·(L(s+1)−5)) for every descent of s≥2
edges. These are simultaneous lower bounds. For example L=6 gives
378 extra units in the term with coefficient 189, compared with 345
in the term with coefficient 345.

For [OrbitFiniteCost.lean](code/OrbitFiniteCost.lean) initialize
I(0)=I(1)=H(0)=H(1)=0. For w≥2 use the recursion

    I(w) = max_{a+b=w, a,b>0} (I(a)+I(b)+min(H(a),H(b))).

For w=2,3 use H(w)=2. The small case excludes returns to 1 modulo
15 in at most three steps beginning with j≥2 and having product
below 16. For larger w take the first sorted sweep-prime prefix
(including 2) with product ≥2^(I(w)+2w+1) and use its last prime
minus two as H(w). This bounds the smaller endpoint run in the
two-sided induction. Write T(w)=I(w)+H(w). The direct integer
reconstruction gives 1,556 moduli through 39499 and

    I(255)=20656,   H(255)=39497,   T(255)=60153.

Hence for D<2^(s+256) at most 60408 steps are lost in extracting
the pure run. [OrbitExcess256.lean](code/OrbitExcess256.lean),
`FiniteCost.cover_iff_two`, makes the same equivalence as in §7
with 256 replacing 145.

[OrbitReturnCost.lean](code/OrbitReturnCost.lean) improves H at small
w by checking unit transitions x ↦ 2jx−1 modulo Q. From residue 1
the first j must be at least two. The potential at residue 1 on
return is the asserted minimum cost R. The check verifies the
first-step inequality D(2j−1)≤j for j≥2 and the propagation
inequality D(2jx−1)≤jD(x) on units, interpreting arguments modulo Q.
Here D denotes a graph label only. Every unit label is positive and
all labels are ≤R, so only finitely many j need checking.

| Q | Minimum product R | Sufficient length of both endpoint runs |
|---:|---:|---:|
| 165 | 48 | 9 |
| 2145 | 540 | 11 |
| 40755 | 5400 | 17 |

Independent multiplicative shortest-path searches reconstructed every
packed label for these three moduli and for 3 and 15. Use H(4)=8,
H(5…8)=10 and H(9…11)=16. Resume the preceding prefix rule at 12.
The resulting 1,623 moduli end at 41387. The recurrence gives

    I(344)=21503,   H(344)=41385,   T(344)=62888.

The total loss is 63232 for D<2^(s+345), by `ReturnCost.miss_ladder`.
This widens the range of D. The 60408 loss remains better on the
smaller range. The kernel checks the needed inequalities in both
tables, independently of optimality. For the larger graph module
the local build used a Lean thread stack of 65536 KiB and two jobs.
The [projection and return note](orbit-projection-2026-12-27.md)
describes the limitation of trying to make this finite method uniform.

## 9. A larger first block

The independent P1055 collaborator supplied a five-module extension.
The local project now includes it with axiom checks for all 42 declarations.
For a prime p of class r, put L(r)=min{h : r≤U(h)} with U(0)=1 and
U(h+1)=2^U(h). Then

    r > 63236       ⇒ p > 2^(r+1+341),
    r > 2^65363+4   ⇒ p > 2^(r+1+588+345·(L(r)−6)).

For a general descent of length s the same thresholds use r=s+1
and the exponent starts at s instead of r+1. The second bound gains
243 bits over the previous coefficient-345 result when L(r)≥6.
The local Lean statements are `class_341`, `class_588`,
`descent_341` and `descent_588` in
[OrbitWideGain.lean](code/OrbitWideGain.lean), namespace
`OrbitChain.Spacing.ReturnCost.Wide`.

[OrbitWideJoin.lean](code/OrbitWideJoin.lean) retains I through 344.
At a longest interior run both endpoints dominate the pivot. It suffices
to look at the child with smaller weight for the bound on this pivot.
Consequently the inequalities for J(w) only require

    J(w) ≥ J(a)+J(b)+H(min(a,b))     for a,b>0, a+b=w.

This extends the table to J(591)=64169 using the same H values.
[OrbitWideMark.lean](code/OrbitWideMark.lean) permits a formal start
at 1 with departure factor (v+1)/2 to reach a real prime v>19.
[OrbitWidePrefix.lean](code/OrbitWidePrefix.lean) bounds the prefix
up to a longest real run. At floor log cost ≤591 the affine estimate
bounds the start of this run minus one by less than 2^(591+64169+592).
The Fermat bound and the number of runs then give s+1≤2^65363
for this trimmed path.

[OrbitWideFirst.lean](code/OrbitWideFirst.lean) trims two actual
edges from the original start x≥5 when available. They suffice to
reach a prime above 19. For total half-multiplier product e the new
marked cost is at most 2xe. Thus xe<5·2^W gives floor log cost at most
W+3. Use W=341 with the earlier 344 table, or W=588 with the 591
table. In the latter case stop the first block at the first prefix
with xD≥5·2^588 and use price 2^345 for later blocks. The shifted
tower estimate accounts for the crossing multiplier once.

## 10. Sparse graph potentials and endpoint windows

The independent P1055 collaborator supplied the Meet and Flank
certificates. They were integrated and rechecked locally, splitting
the two largest kinds of pairwise kernel computations into small
batches. The new class and descent results below require no assumptions
on the distribution of primes.

For Q=1181895=3·5·11·13·19·29, the minimum return product on the
graph of §8 is **92160**. The word of half-multipliers
[4,3,5,4,1,1,4,12,8] attains it on the residue graph. This makes
no assertion that the word can occur on a prime path. See
[OrbitMeet29.lean](code/OrbitMeet29.lean), especially `exact29`.

The certificate retains forward labels below A=720 and reverse
labels below B=128, using the respective cap on all other units.
Only 1,241 forward states and 285 reverse states are required.
Reverse verification checks all lifts y+1+lQ=2jx for 0≤l<2j,
which allows j sharing a factor with Q. For a cheap forward state x
and a cheap reverse state y the possible j lie in a single residue
class given by (y+1)/(2x) mod Q. Except for the initial self-loop,
every such bridge has j F(x) R(y)≥AB. Together with the one-direction
inequalities these checks give a potential equal to ⌈AB/R(x)⌉ where
R(x)<B and F(x) elsewhere, zero off the units. See
[lookup](code/OrbitMeetLookup.lean), [label](code/OrbitMeetLabel.lean),
[check](code/OrbitMeetCheck.lean), [data](code/OrbitMeetData.lean)
and [transfer](code/OrbitMeetTransfer.lean).
A pair of runs with both lengths at least 27 forces this cost.
The first updated recurrence in [OrbitMeetCost](code/OrbitMeetCost.lean)
has H(12…15)=26. The [prefix](code/OrbitMeetPrefix.lean),
[first block](code/OrbitMeetFirst.lean) and [growth](code/OrbitMeetGain.lean)
then give a bonus of max(0,600·(L(r)−5)−4) bits above r+1.

The next improvement allows several possible residues at both
endpoints. Use the final t+1 units of the left run and the initial
t+1 units of the right run. Every allowed left departure must
satisfy the first-step inequalities and every allowed right arrival
must have label at least C. Independent minimum-product searches
give the following values. Lean verifies the lower bounds.

| Q | t | Number of departure states | C |
|---:|---:|---:|---:|
| 105 | 2 | 8 | 10 |
| 165 | 8 | 2 | 46 |
| 2145 | 10 | 2 | 496 |

See [OrbitFlankWindow](code/OrbitFlankWindow.lean) and
[OrbitFlankData](code/OrbitFlankData.lean).
This gives H(2)=1, H(4)=7 and H(5…7)=9. At 8, 9…11, 12…15
use the graph tests giving H=10,16,26 respectively.
The [new grid](code/OrbitFlankGrid.lean) uses 4,288 sweep primes
through 121547, counting 2. At w=647,

    I=64165,   H=121545,   T=185710,   w+T=186357.

The [rules](code/OrbitFlankRules.lean) apply to real paths and the
[marked prefix](code/OrbitFlankPrefix.lean) transfers the total bound
to the [initial block](code/OrbitFlankFirst.lean).
In [OrbitFlankGain](code/OrbitFlankGain.lean) the bonus over r+1 for
a prime p of class r≥2 is at least each of the following.

* 644·max(0,L(r)−5), with the full class definition in `expanded_644`.
* max(0,648·max(0,L(r)−5)−4), by `class_648`.
* 644+648·max(0,L(r)−6) whenever r>186361.
* W whenever W≤644 and r>T(W+3)+(W+3)+4. For W=12,44,132,388,478,644
  the strict thresholds are 66,975,9779,64987,99823,186361.

For arbitrary descents of length s≥2 use r=s+1 and replace the
leading r+1 by s. In all cases the bound is strict, p>2^(r+1+bonus)
or u₀>2^(s+bonus). The [same-scale reduction](orbit-plans-2026-12-28.md)
uses this table for disjoint segments and then for every subinterval.

[orbit_meet_check.py](code/orbit_meet_check.py) independently reconstructs
the four finite minima by one-direction searches, computes the two
recurrences from a fresh sieve and compares the packed integers for
all 600 and 648 entries. The script is external to the Lean proofs.
For the local build the pair comparisons were split using `Batch.join`
and `Batch.all`. Use a single Lean job for these three large modules,
OrbitMeetData, OrbitMeetCost and OrbitFlankGrid, with stack size
65536 KiB. No external compiler evaluation is used as proof.

## Scope and next obstruction

The two-sided induction, kernel table, and connection to the class
recursion are local work. The independent audit suggested the initial
block-and-tower argument, checked the large table, and observed how
to remove an initial size restriction at a boundary prime.
ProofMesh import permissions and Host verification are unconfirmed.

Equation (5) restricts how a small excess product can be distributed.
For E=1 it allows a single run of arbitrary length subject to the
Fermat bound. Even extending the prime table indefinitely would not
by itself prove the required uniform superexponential growth.

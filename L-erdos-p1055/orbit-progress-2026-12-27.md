# P1055 orbit cover — research handoff

Node `p1055_orbit_product_cover`, task `L-erdos-p1055`. Open v1 at last
check, no checkpoint or account lease. No claim, submission, verification
job or lease action other than listing. The goal remains **open**. All four
proof ideas below were posted as member notes and read back verbatim.

| Note | Result | Scope |
|---|---|---|
| #9329 | [Power saving at K=1](orbit-aggregate-2026-12-27.md) | Local Lean theorem `OrbitChain.Aggregate.almost_cover` includes the explicit common exceptional set. |
| #9332 | [Seven prefixes](orbit-multiscale-2026-12-27.md) | All fixed K, paper aggregate bound, Lean numerical optimization. |
| #9335 | [Block coding](orbit-blocks-2026-12-27.md) | All fixed K with an additional log-moment bound. Paper argument with Lean coding and lift counts. |
| #9337 | [Linear cutoff fails](orbit-bridge-2026-12-27.md) | Every terminal prime in a specified interval, even K=1. Lean finite theorem and example, paper asymptotic. The original cutoff M is unchanged in the open goal. |

## Local follow-up after the four posted notes

The [arithmetic tensor geometry notes](../arithmetic-tensor-geometry/insights.md)
suggest testing what local information a common realization preserves.
These follow-ups have not been posted.

* [Finite proof via sets of possible residues](orbit-finite-costs-2026-12-27.md)
  is the shortest route to the all-costs bound. It needs only §4 of the
  next note. For every fixed C, a finite prime cutoff suffices to make
  the sum of reciprocal products over locally admissible words of length
  n and log product ≤Cn exponentially small in n. It also gives a uniform
  bound allowing C to grow up to 10^(−11) log* n. Section 6 gives
  power savings at each fixed terminal b and in every interval of
  length H≥M^(1−1/(2K)+α), for any fixed α>0. The field update,
  interpolation inequality, prefix budget and two local counts are
  checked in Lean. The full estimates are on paper. This argument
  needs neither entropy nor a stationary law. Section 7 then gives
  a short proof excluding a stationary law of finite mean cost and
  a quantitative lower bound for every stationary law of the finite
  refresh process, growing at least as a constant times log* Y.
* [Aggregate power saving at all fixed costs](orbit-all-costs-2026-12-27.md)
  removes the extra moment assumption of #9335. The proof rules out
  finite-cost stationary laws by comparing three successive blocks with
  independent copies. It gives O_K(M^(2−ε_K)) distinct normalized tops
  for all misses at a given scale. The entropy and limiting arguments
  are on paper. Local Lean checks cover the finite polynomial, first
  moment and matrix bounds. The worst-case problem remains open.
* [Residue weights and runs](orbit-contact-2026-12-27.md) give a pointwise
  exclusion at K=1 from one consistent labelling modulo 105.
* [A test using non-doubling multipliers](orbit-reset-2026-12-27.md)
  bounds the terminal run from below at arbitrary K under a checkable
  hypothesis. It includes a direct proof of coverage outside one residue
  class modulo 87460230 when the resulting lower bound reaches 35.
* [Precision of arithmetic labels](orbit-resolution-2026-12-27.md)
  separates simultaneous residue and log-window tests from exact adjacent
  divisibility. The analytic input and asymptotic argument are on paper.
* [Stationary process reduction](orbit-stationary-2026-12-27.md) gives
  an equivalence for finite transfer tests at any fixed cost and a
  sufficient condition for the unrestricted aggregate power saving.
  The new aggregate argument above excludes such a law on paper.
* [Forced residues and valuations](orbit-activation-2026-12-27.md) gives
  an all-K power saving for paths with low frequency of a prescribed
  finite local pattern. It also gives a simultaneous exceptional-set
  bound for a slowly growing set of primes. The one-step comparison
  is checked in Lean, the probabilistic and asymptotic deductions on paper.
* [Moving divisor test](orbit-backward-2026-12-27.md) gives pointwise
  coverage in a subclass of pure and mixed paths. For L≥35 terminal
  doublings and b>37, a miss forces the odd part of b−1 to be ≥2L+5.
  A stronger test treats the odd part of its successor. Local Lean proof.
* [Two-sided shifts](orbit-window-2026-12-27.md) improve the coefficient
  2 by a positive amount at every fixed K in a pure doubling word.
  The second improvement has order 1/√K. Both tests also cover mixed
  words with a sufficiently long terminal run. Local Lean proofs.
* [Neighboring powers](orbit-neighbors-2026-12-27.md) give the uniform
  lower bound w>3L+1 on the odd part of b−1 when L≥2048 and
  2m≤⌊L/64⌋L. For a pure word it suffices that s≥max(2048,512K).
  Below 4L+1−64E (inclusive), under the stated conditions on E, a miss
  forces paired primes at shifts by powers of two, w ≡ 5 mod 16 and
  7 ∣ w. Local Lean proofs with direct covering corollaries.
* [A strict gain over three](orbit-margin-2026-12-27.md) forces
  w>(3+1/(1024T))L when T≥4, 2m≤TL and L≥8192T². For pure words
  this gives w>(3+1/(8192K))s once s≥524288K². Local Lean proofs
  with direct covering corollaries.
* [Periods inside mixed words](orbit-period-2026-12-27.md) tests any
  section with product 2^k, even without repetition, using the largest
  prime in the reduced denominator of C/(2^k−1). The test, the
  general even-base period lemma and the covering implication are
  local Lean results. For a mixed word of powers of two repeated
  at least p−1 times, where p is that largest prime, a paper argument
  and finite checks force a Wieferich factor greater than 100,000,000.
* [Frequency and order](orbit-frequency-2026-12-27.md) gives simultaneous
  lower bounds on doublings and adjacent doubling pairs at K=1, with
  an explicit cost for small ratios outside the powers of two. It also
  proves a one-way transition modulo 15 in Lean. A finite computation
  outside Lean gives an exact local maximum of 13128 edges over {8,128}.
* [Long runs or a larger product](orbit-dichotomy-2026-12-27.md) gives a
  dichotomy for powers of two at most 256. A miss with 7m≤22s−520
  and s≥32817 has one run of at least s−46 doublings. There are only
  222 top labels and 552 terminal labels, determining both ends.
  Paper proof with finite computations outside Lean. Includes a variant
  allowing a bounded number of exceptional multipliers.
* [Signed binary expansions](orbit-signed-2026-12-27.md) excludes a
  run ending at any vertex u with u−1 a sum of at most three signed
  powers of two, when L≥2129 and 4m≤13611498349616877384675(L+1).
  For pure words this covers K≤850718646851054836542. At every fixed
  K the possible same-sign exponent differences are restricted to a
  set of bounded size. Local Lean proofs, including all finite lifts.
* [The small quotient comparison](orbit-quotients-2026-12-27.md)
  proves w > (58/17)(L−⌊log₂ L⌋−7) for the odd part w of U_i−1 at
  any run of length L≥4096 with m≤8L. This includes pure words at
  K≤2. The original covering implications are checked in Lean.
* [Positive binary sums](orbit-positive-2026-12-27.md) exclude
  U_i−1 with at most five binary ones at any run with L≥935,
  for arbitrary K. Lean proves the representation and covering
  criteria, including multiplicative extensions that cover blocks
  of width 175+72072k or 113+72072k and powers of those factors.
  Two separate finite computations outside Lean exclude
  up to nine binary ones, or a sum of at most seven shifted copies
  of a block of any common odd width, at L≥4619. The residue lift
  counts agree in all 67 layers of the initial and extended tests.
* [Positive prefixes](orbit-excursion-2026-12-27.md) improve the
  lower bound on binary log product B for s powers of two at most
  256 without 28 consecutive doublings to 9B ≥ 25s−3076. For
  s≥32817 with all vertices above 32770, either the number d of
  doublings satisfies 9d ≤ 5s+769 or a single run covers at least
  s−46 steps. Two external traversals both give maximal score 201.
  The prefix argument and conditional numerical bounds are checked
  in Lean. The earlier reverse enumeration for the weaker cost
  bound was corrected at residue R−1 and rerun successfully.

* [Nonnegative prefixes and boundary costs](orbit-balance-2026-12-27.md)
  cross the K=1 threshold. With ratios in {2,4,8,16,32,64,128,256}
  and no 28 consecutive doublings, 965s ≤ 321B+119186 for primes
  above 61. At K=1 and s≥59273 a miss in this alphabet forces a
  run of length L≥s−46 with at most 23 edges on either side. A
  vanishing fraction of exceptions to the alphabet still forces
  unbounded run lengths. The two large searches and the earlier
  flank bounds are external. The small table mod 143 and conditional
  implications have Lean proofs.
* [Growth without dyadic windows](orbit-growth-2026-12-27.md)
  gives a Lean equivalence for the full node. Every strictly descending
  chain of primes with u_(i+1) dividing u_i+1 must satisfy u₀≥2^(ks)
  for every fixed k and sufficiently large s. A separate exact
  equivalence for pure chains gives the exponent (2k−1)L+2C for
  m≤kL+C, k≥4. For the actual restricted K=1 obstruction above,
  n=u_i−1 at the run endpoint must satisfy n<2^(7L+341).
  Proving growth remains open.

* [Many bit lengths from a single failure](orbit-centers-2026-12-27.md)
  gives a Lean equivalence for all ratios. For each desired density
  1/(2L), choose k≥L and r≥1. It suffices that at most this fraction
  of n in every sufficiently large [m,2m) pass the test. The test
  fixes d=⌊n/(16kr)⌋, 2^n<b<2^(n+1), D^r<2^n and gcd(D,A)=1.
  Adjacent checks replace all projections, and only primes with
  p^(2r)<2^(n+(n+1)r) need be considered among p≤2^n. Under failure
  more than half the vertices of a long path yield distinct indices
  with whole families of misses. A separate Lean witness raises the
  K=1 threshold lower bound to 45, superseded by 87 below. The required
  density bound is open.

* [Large common divisors on a prime path](orbit-returns-2026-12-27.md)
  gives a Lean equivalence for all ratios. For each q ≥ 2^m and
  12d ≤ min(m,s), d ≥ 1, some d-edge subpath either avoids every
  congruence a u ≡ c mod q with 1 ≤ a ≤ 2^d and |c| ≤ 2^d, or
  has b uᵢ = q yᵢ + zᵢ with common b ≤ 2^d, 1 ≤ zᵢ ≤ b and the exact
  multiplication law yᵢ = wᵢ yᵢ₊₁. Many returns with a fixed reduced
  denominator force a long periodic subpath. An external computation
  eliminates all 7,401 simple cycles with denominator 2 through 80.
  At 81 the mixed cycle (2,122) survives. The paper bound of 5,000
  nonunit rational hits per bin uses this computation. Both classes
  in the exponential-height equivalence still need growth estimates.

* [Cyclic periods after a digit change](orbit-pattern-2026-12-27.md)
  gives Lean tests on a run of L doublings at arbitrary binary weight.
  For n=uᵢ−1 and T<(L+2)², at most one a in [0,T) can make n+2^a
  have a proper cyclic period modulo 2^T−1. For fixed C, one set of
  o(L) exceptional widths T≤C(L+1) works for every endpoint and shift,
  also for subtraction when T is even. A repeated word with a deleted
  set bit must have a prime-power repetition count in the same range.
  A separate test applies to any number of translated blocks of ones.
  The original coverage implication is `OrbitChain.Contact.Pattern.cover`.
  General nonperiodic endpoints remain possible.

* [An additive function and one divisor iteration](orbit-tree-2026-12-27.md)
  gives three Lean equivalences. The node asks whether the maximum of
  a completely additive cost below 2^m is o(m²). Equivalently, start
  at any positive x and repeatedly add the largest divisor at most
  the square root of the current number. The time to increase by
  the cube root of x must be o(log x). The fixed-cost estimates give
  a paper power saving for the exceptional starting integers.
  A separate full Lean miss with m=86 and s=22 raises the necessary
  K=1 threshold to 87, including all projection conditions.

* [Two long runs and the excess product](orbit-spacing-2026-12-27.md)
  proves a new local bound for the class recursion itself. With L the
  binary log-star, every prime p of class r≥2 satisfies
  2^(r+1+144·(L(r)−5)) < p with natural subtraction. See
  `OrbitChain.Spacing.expanded_144`. For arbitrary descents of length
  s≥2 the corresponding exponent is s+144·(L(s+1)−5). The kernel
  verifies all 1,626 moduli in the finite input. A larger table
  for coefficient 2048 and offset 6 has two external checks and
  a conditional Lean implication. The new ingredient is a bound
  of 3w² on the total length of all doubling runs except one,
  for w the integer binary log of the excess product in range.
  The same note gives the kernel bound p>2^(r+w) whenever r≥2,
  w≤144 and 3w²+w<r, and coefficient 103 at offset 4. With the
  larger external table it gives coefficient 2047 at offset 5.
  [OrbitExcess.lean](code/OrbitExcess.lean) reduces the node to
  the pure growth assertion and the remaining normalized misses with
  D≥2^(s+145). Both parts remain open.

* [Exact projection criterion](orbit-projection-2026-12-27.md).
  The full set of projection tests on an arbitrary finite R and D>0
  is equivalent to one missing residue test per p≤min(M,|R|).
  At last cutoff L≥min(M,s+1) the other conditions of a miss imply
  every projection. See `OrbitChain.Projection.drop_tests`.
  For two equal runs and one intervening ratio 2^(z+1) with fixed
  z≥1, the eventual exclusion of such misses for every z at m=4s
  and final cutoff **two** is equivalent to unbounded primes with
  ord_p(2)=p−1. This last assertion, `SingleJump.balanced_iff`,
  retains the actual exponential projection cutoff, original
  iterated-gcd orbit and prime terminal. It does not settle L=M.
* [Superlinear cutoff construction](orbit-weighted-2026-12-27.md).
  On paper, at K=1 every prime in the same interval as #9337
  admits witnesses even through ⌊s(log s)^0.7⌋ for all sufficiently
  large s. The argument includes a relative counting formula.
  Lean checks the finite weighted criterion and a seven-step
  example with first small divisor 1321. The analytic estimates
  are separate from the kernel proofs.
* [Dyadic rigidity](orbit-dyadic-2026-12-27.md). Nonzero residues
  modulo 2^P−1 for dyadic P≤L+1, P≥4, cannot be signed sums of at
  most three powers at a qualifying run endpoint. For a signed
  three-power odd part the list bound is independent of L under
  m≤4KL, L≥2129. The general orbit corollary uses the local run length.
* [Recurring growth intervals and rational residues](orbit-fold-2026-12-28.md).
  For any C and H, arbitrarily late intervals T≤r<2^H T satisfy
  n≥2^(Cr) for every signed three-power n with 1+2^j n prime up
  to j=r. This has no initial height requirement. A separate
  prime-power test handles some rational expressions in large bases
  and repeated blocks of arbitrary binary weight.
* [Improved spacing, §§8–9](orbit-spacing-2026-12-27.md).
  The local kernel now gives coefficient 345 at offset 5 for both
  classes and arbitrary descents, and 189 at offset 4 for classes.
  A miss at D<2^(s+345) loses at most 63232 edges when extracting
  a single doubling run. Below 2^(s+256) the loss is at most 60408.
  The corresponding refined equivalence uses the pure growth goal
  and normalized misses with D≥2^(s+256). All earlier numerical
  bounds are retained for comparison. The five Wide modules add
  341 bits above r+1 for classes r>63236 and 588+345·(Lstar r−6)
  above r+1 for r>2^65363+4, with analogous descent bounds.

* [Affine residue bands](orbit-seed-bands-2026-12-27.md) give the
  exact Lean equivalence `SeedWord.orbit_cover_iff_bands`. It suffices
  to count bit indices supporting one terminal integer b and one word
  of d=floor(n/(16Kr)) even ratios with product D satisfying D^r<2^n.
  Test each suffix product times b against its offset modulo primes
  with p^(2r)<2^(n+(n+1)r). The terminal primality follows. In Lean,
  replacing the prime range by p≤floor(n/2) makes the sparse assertion
  false. A separate prime example at m=192, K=2 passes through 1128
  and fails at 1129 on the third descending position.
* [Periodic intervals with a prime seed](orbit-seed-bands-2026-12-27.md#3-a-larger-range-with-a-prime-terminal).
  On paper the same sparse assertion fails at floor(n(log n)^a)
  for every fixed a>0. The unmodified examples include pure doubling
  and the repeated mixed word 122,2 on cofinal blocks. Section 9
  allows any prescribed terminal prime at every sufficiently large
  index by adjusting a single letter. The analytic input is separate
  from the Lean proofs of `SeedWord.near` and `SeedWord.stretch_miss`.
* [Balanced single jump with a prime terminal](orbit-prime-supply-2026-12-27.md).
  The independent audit's paper argument and the conditional Lean
  theorem `SingleJump.balanced_cut_iff` extend the earlier cutoff-two
  equivalence to floor(l(log l)^a), 0<a<1, with equal runs of length
  l. The input PrimeSupply remains a hypothesis in Lean.

* [Many distinct hits](orbit-seed-bands-2026-12-27.md#12-an-equivalent-demand-for-many-distinct-prime-hits).
  The full node is also equivalent to `SeedWord.ManyHits` in Lean.
  For words in the preceding band test that pass every prime through D,
  demand H distinct failing primes above D in the Root range for every
  fixed H and sufficiently large bit index. The proof uses a separate
  composite vertex in each of H long disjoint pieces. Reuse of one
  prime at two vertices forces it below the intervening product.

* [Same-scale reduction](orbit-plans-2026-12-28.md) gives
  `Flank.Plans.orbit_cover_iff_profile`. The two remaining assertions
  are pure growth, equivalently escape of D/2^s beyond every fixed
  constant, and sublinear length for paths satisfying the interval
  bounds. When q(d+186357)≤s and D<2^(s+648q), a missed orbit
  forces a full missed orbit with D'=2^d at exactly the same m.
  The corresponding small case uses q(d+62)≤s and D<2^(s+16q).
  To keep K unchanged the new d must also have m≤4Kd and d≥2.
  The [m=12 example](code/OrbitPlanExample.lean) checks that the
  terminal prime sometimes has to change, even for K=1.
* [Endpoint windows and a sparse graph, §10](orbit-spacing-2026-12-27.md)
  give a bonus above r+1 of 644·max(0,Lstar r−5) in the class
  exponent, and max(0,648·max(0,Lstar r−5)−4) as a second choice.
  The exact residue graph minimum at modulus 1181895 is 92160.
  The same-scale losses for excess thresholds 256 and 345 bits
  are down to 30241 and 51876 respectively.

* [Divisor displacement](orbit-displacement-2026-12-28.md) gives
  OrbitCover ↔ Divisor.Boost. If x≤2^(6s+3) has no prime divisor
  exceeding √x, the first s+1 steps gain at least √(x/2) unconditionally.
  The proof controls the first composite cofactor. For general x, a
  sufficiently small gain forces a prime descent of proportional length.
* [Real intervals and density](orbit-density-2026-12-28.md) gives a
  finite-stock extraction theorem at arbitrary bit budgets. Under the
  explicit hypothesis Rate (13/7), pure ladder growth is equivalent to
  uniform divergence of (floor(log₂ P)−s)^39/s^20 on potential misses.
  The mixed path obstruction is still needed.

* [Replication and sparse counts](orbit-replication-2026-12-28.md) gives
  OrbitCover ↔ Divisor.Few without a density hypothesis. The exact
  finite threshold per index n is binomial(π(2^floor(n/(k+4))),k).
  A center forces strictly more exceptional divisor starts. A proof
  that only a small proportion of scales exceed this threshold is open.

* [Consecutive long runs](orbit-long-runs-2026-12-28.md) gives
  8·27^n ≤ 49·E unconditionally for n jumps between n+1 runs of
  ≥4 doublings each. At most three consecutive such jumps can all
  have d=16. Seven.miss includes the loss from short runs in the
  original product bound. No prescribed tree shape is needed.

* [Artin input and capped products](orbit-artin-truncated-2026-12-28.md)
  connects the exact public type of ArtinConstantNonpower to the rate
  argument. With that input the exponent is now 508/989 for both the
  class result and the pure growth equivalence. The latter remains
  valid with individual prices capped or any fixed number omitted.
  OrbitCover ↔ Truncated.Stable u v ∧ Plans.Mixed for v>0 holds
  unconditionally. The actual Goldbach .olean is missing locally,
  and no ProofMesh permission for that import is inferred.

* [Variable jump exponents](orbit-jump-exponent-2026-12-28.md) gives
  an unconditional exclusion for normalized balanced single dyadic
  jumps with 9≤l≤4977875882163681631320848768000369474 at K=1.
  The example at l=8 uses hit cutoff 2. JumpProfile.pack proves
  P=gcd(P,A)·2^s·E for arbitrary original misses. Under the Artin
  input, every sufficiently long adjacent pair separated by a
  dyadic jump pays more than any prescribed fixed power of its
  shorter length in excess bits. These costs add across the path.

* [Weighted return lengths](orbit-duration-2026-12-28.md) raises
  the clean unconditional class coefficient to 760, with a second
  version using 764 and a four-bit loss. For positive q,
  Duration.same_scale764 turns a genuine miss with
  q(d+185573)≤s and P<gcd(P,A)·2^(s+764q) into a pure miss of
  length d at the same M. This still needs control of pure ladders.

* [Parity and arbitrary power bases](HANDOFF-P1055-2026-12-28.md)
  records the paused checkpoint. The 10 parity modules from the
  collaborating session match its archive and were compiled here.
  The unconditional uniform coefficients are 768, or 772 with a
  four-bit loss. The direct original-node transfer above uses 764.
  [PowerFiber](code/OrbitPowerFiber.lean) bounds the shorter adjacent
  run using the base of any perfect-power presentation of a jump.
  Its finite sieve estimate also treats ratios of products. The
  summed bound for arbitrary misses uses the explicit Artin input.
  The [portable source bundle](P1055-handoff-2026-12-28.zip) contains
  the research handoff, sources, build order and axiom evidence.

## Pause record

On 28 December 2026 the read-only listing still showed the same open
v1 node with no checkpoint. The local statement matched after whitespace
removal. All started builds finished. No remote writing, claim or
submission during this checkpoint. The goal is paused at user request.
The external handoff is saved locally and has not been sent.

## Local verification

All 169 Orbit*.lean files compiled locally with Lean 4.36.0 (611c117b).
The joint import and 1620 axiom queries found only propext, Classical.choice
and Quot.sound. The exact imports and queries are saved in
[CheckP1055.lean](code/CheckP1055.lean), checked after the 169 modules.
No Host verification. For a fresh build use the environment
from [the reduction](orbit-chain-reduction-2026-12-27.md) and a fresh
temporary olean directory first on LEAN_PATH. For OrbitReturnCost
the local build used Lean options `-s65536 -j2`. For the Meet and
Flank modules use `-s65536 -j1` to limit peak memory.
A valid dependency order is

    OrbitChain OrbitWeights OrbitAggregate OrbitMass OrbitBlock OrbitResidue
    OrbitTail OrbitRow OrbitSieve OrbitSmall OrbitWitness OrbitBarrier
    OrbitMultiScale OrbitCode OrbitBridge OrbitBridgeCount
    OrbitContact OrbitRuns OrbitResolution OrbitReset OrbitSweep
    OrbitActivation OrbitBackward
    OrbitSigns OrbitWindow OrbitQuadratic
    OrbitNeighbors OrbitCompanions
    OrbitChoice OrbitMargin
    OrbitPeriod OrbitDigits OrbitSection OrbitRadical
    OrbitFrequency OrbitPhases
    OrbitShift OrbitExponentLift OrbitSparse OrbitThree OrbitGrid
    OrbitSignedSieve OrbitAvoid OrbitBilinear OrbitSurvivor OrbitLocalCount
    OrbitQuotients OrbitFour OrbitFiveTable OrbitFiveResidue OrbitFive OrbitScaled
    OrbitScaled37 OrbitExcursion OrbitBalance OrbitGrowth OrbitGlobal
    OrbitBoundary OrbitCenters OrbitScan OrbitExtension OrbitReturns
    OrbitPattern OrbitPatternCount OrbitEightySix OrbitTree OrbitDivisor
    OrbitSpacing OrbitTower OrbitClimb OrbitSweepTable OrbitClass
    OrbitExcess OrbitMarked OrbitInitial OrbitFiniteCost
    OrbitDyadic OrbitExcess256 OrbitWeighted OrbitReturnCost
    OrbitReturnGrowth OrbitSingleJump OrbitProjection OrbitReturnWindow
    OrbitJumpProjection OrbitJumpMiss OrbitDescent345
    OrbitPrimeSupply OrbitSeedWord OrbitSeedBands OrbitSeedExample OrbitSeedScale
    OrbitSeedHits OrbitFold OrbitWideJoin OrbitWideMark OrbitWidePrefix
    OrbitWideFirst OrbitWideGain OrbitFoldRatio
    OrbitMeetLookup OrbitMeetLabel OrbitMeetCheck OrbitMeetData
    OrbitMeetTransfer OrbitMeet29 OrbitMeetCost OrbitMeetPrefix
    OrbitMeetFirst OrbitMeetGain OrbitFlankWindow OrbitFlankData
    OrbitFlankGrid OrbitFlankRules OrbitFlankPrefix OrbitFlankFirst
    OrbitFlankGain OrbitPlans OrbitProfile OrbitPlanExample
    OrbitDisplacement OrbitDensityCurve OrbitDensityStock OrbitDensityPath
    OrbitDensityGain OrbitDensityRate OrbitDensitySample OrbitDensityIntervals
    OrbitReplication OrbitLongRuns OrbitLongSeven
    OrbitArtinInteger OrbitArtinPrefix OrbitArtinConstant OrbitArtinCount
    OrbitArtinRate OrbitArtinScale OrbitArtinSignature OrbitDensityPowers
    OrbitArtinPowers OrbitTruncated OrbitArtinStable
    OrbitJumpExponent OrbitArtinJump OrbitJumpPowers OrbitJumpProfile
    OrbitDurationLabel OrbitDurationPath OrbitDurationData OrbitDurationNumbers
    OrbitDurationStock OrbitDurationJoin OrbitDurationInduction OrbitDurationRules
    OrbitDurationPrefix OrbitDurationFirst OrbitDurationGain OrbitDurationPlan
    OrbitDurationParity OrbitDurationEven OrbitParityNumbers OrbitParityStock
    OrbitParityJoin OrbitParityInduction OrbitParityRules OrbitParityPrefix
    OrbitParityFirst OrbitParityGain OrbitPowerFiber

## Next research

Reconcile the current node version, status and newer notes. A common
exceptional set of density zero can still contain a prime path at each
scale. A worst-case obstruction, including for all-doubling paths, is needed.
The projection criterion shows that including all moduli adds no
restriction to a miss already avoiding primes through s+1. The weighted
construction extends the range of smaller final cutoffs where examples
exist. The finite proof controls the
sum of reciprocal products. One doubling word contributes just 2^(−n)
and passes the finite test at every prime with constant label 1.
The positive sum test now constrains the actual realization of a run,
but a general endpoint can still have many binary ones. The rational residue
test allows dense strings when both folded values are small. A next
step is to find such representations at many lengths, or force
low complexity at some vertex. Even in the signed case the gaps
between the recurring growth intervals are uncontrolled. For the restricted K=1 case a
sufficient target is a growth lower bound 2^(7L+341) for all long
prime ladders. For unrestricted words the global growth equivalence
allows searching for a large drop without prescribing the window.
The estimates still allow positive density of exceptional multipliers.
The sparse reduction needs an upper bound on the number of bit
lengths supporting even one failure. It allows averaging over the
bit length and choosing r as large as needed. The occurrence of a
single normalized terminal prime in a band still matters.
The two-sided spacing argument leaves the single largest doubling run
uncontrolled except for the Fermat bound. Growing the separation price
without bound using only unrestricted local units would already imply
the base-two primitive root conjecture. The new affine criterion places
the terminal in a prescribed dyadic interval. The smaller-cutoff
examples show why the prime range matters even within that interval.
A pointwise upper bound for the additive cost, or a stronger size
obstruction for the remaining run, would address this gap. Another
route is to constrain a long sequence of prime cofactors in the
nearest-divisor iteration before the first composite cost applies.
The normalized exceptions have a unique large prime factor and exact
multiplicities. Test whether averaging those counts over bit lengths
can beat the threshold in Few. The mod-1001 bound gives a local
constraint for long runs. To apply it at all scales one needs
effective control of clusters of short runs as well as very long
isolated runs. No remote action is required to resume local work.

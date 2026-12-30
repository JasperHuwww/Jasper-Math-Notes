# P1055 — large common divisors on a prime path

Node `p1055_orbit_product_cover`, v1. Local research only. The original
theorem remains open. See [the reduction](orbit-chain-reduction-2026-12-27.md)
and [the bit-length argument](orbit-centers-2026-12-27.md).

**Main result.** For any modulus q ≥ 2^m, a path of length at least 12d
with 1 ≤ d and 12d ≤ m contains a consecutive subpath of length d of one
of the following two types. Put H = 2^d.

* No vertex u on it satisfies a u ≡ c (mod q) with 1 ≤ a ≤ H and
  −H ≤ c ≤ H.
* There is a common b in [1,H], with b uᵢ = q yᵢ + zᵢ at every vertex,
  1 ≤ zᵢ ≤ b and yᵢ > 0. For the actual ratios wᵢ of the subpath,
  yᵢ = wᵢ yᵢ₊₁ and zᵢ + b = wᵢ zᵢ₊₁.

Hence it suffices to prove sublinearity on these two classes, with
one choice of q ≥ 2^m per scale and target constant. In particular q = 2^m
is allowed. The modulus can be composite. No coprimality with q is needed.
The second case includes pure words, for example whenever all vertices
are 1 modulo q. For q > H(2^(2m)+1), every word automatically falls in
the first case, so a useful choice of q should avoid this regime.

[OrbitReturns.lean](code/OrbitReturns.lean) proves this equivalence as
`OrbitChain.Returns.orbit_cover_iff_restricted`. Sections 1–3 below describe
the Lean results. Section 4 gives a separate finite strengthening with
an external computation. Section 5 is a paper consequence.

## 1. Exact recurrence on close returns

Write M = 2^m and use a Path of primes M < uᵢ < M², 0 ≤ i ≤ s, with
uᵢ + 1 = wᵢ uᵢ₊₁. For m ≥ 1 the ratios are even and at least 2.
On [i,i+t] let P be the product of those t letters and C the sum of
the prefix products of lengths 0 to t−1. Then

    uᵢ + C = P uᵢ₊ₜ,    P ≥ 2^t,    2^t − 1 ≤ C ≤ P − 1.

The upper equality for C forces every ratio on the interval to be 2.
Write fᵢ = floor(log₂ uᵢ). The ranks strictly decrease in [m,2m).
Group ranks into bins of width h starting at m. Within one bin, P < 2^h
by P·2^fᵢ₊ₜ ≤ P(uᵢ₊ₜ − 1) ≤ uᵢ − 1 < 2^(1+fᵢ) ≤ 2^(h+fᵢ₊ₜ).
There are at most L bins when m ≤ Lh.

Suppose at the ends there are marks a uᵢ ≡ c and b uᵢ₊ₜ ≡ v modulo q,
with 1 ≤ a,b ≤ H and |c|,|v| ≤ H. If 3 P H² < q then

    b c + ab C = P a v,    or equivalently    c/a + C = P v/b.

Indeed the two integers are congruent modulo q, with difference of
absolute value less than q. The Lean proof `signed_eq` represents each
signed numerator as a difference of naturals between 0 and H.
In particular, at one vertex the rational value is unique even if
the congruence cannot be divided by the common gcd of numerator and
denominator. All rational simplifications below are in exact equalities.

Let H = 2^d with d ≥ 1. If the second mark has v/b ≤ 0 then C ≤ H.
If v/b > 1 then P < H², since P/b ≤ c/a − 1 ≤ H − 1.
Both alternatives require t < 2d. Thus in each bin, once the first
mark has occurred, all marks at distance ≥ 2d from it lie in (0,1].
In particular `count_outside` bounds the total number of positions with
a mark outside (0,1] by 2dL for q ≥ 3·2^h H². This counts the union
over all allowed signed numerators and denominators.

For two marks inside (0,1], x = bc/a is an integer in [1,b] and
x + b C = P v. Starting at zₜ = v and going backward with
zⱼ = wᵢ₊ⱼ zⱼ₊₁ − b gives z₀ = x. Forward induction from x bounds
every zⱼ in [1,b]. Backward substitution from the last congruence gives
b uᵢ₊ⱼ ≡ zⱼ modulo q at every intermediate vertex. This is `align`.
The positive quotients yⱼ = (b uᵢ₊ⱼ − zⱼ)/q then satisfy the exact
multiplicative recurrence by `quotient`.

## 2. Passing back to the full node

For h = ceil(m/2) and m ≥ 12d, q ≥ 2^m implies q ≥ 3·2^h·2^(2d).
Among ranks at indices 0, 6d and 12d two neighbors are in the same
bin. In their 6d-edge block, starting at index a, consider the three
closed intervals of offsets [0,d], [3d,4d], [5d,6d]. If any has no
mark the first class follows. Otherwise the first hit forces both later
hits inside (0,1]. They are separated by at least d and alignment holds
between them. Keep d edges. The explicit lemmas are `alternative`,
`large_alternative` and `restrict_alternative`.

If sublinearity fails at K, take arbitrarily large m with m ≤ Ks.
Set d = floor(m/(12K)), so 12d ≤ min(m,s) and m ≤ 24Kd for m ≥ 12K.
Apply this construction to the modulus selected by the restricted claim
at 24K. Conversely sublinearity controls both classes immediately.
This uses the exact existing equivalence `orbit_cover_iff_sublinear`.
No change to the original product budget or cutoff is made.

## 3. Fixed reduced denominator and periodicity

For any e ≥ 1 assume uᵢ > 2e. A mark of type `Small e q` has
e uᵢ ≡ c modulo q with 1 ≤ c ≤ e and gcd(c,e) = 1. Two such marks
with P e < q give c + eC = P v even when the numerators differ.
The corresponding track zⱼ + e = wᵢ₊ⱼ zⱼ₊₁ consists of integers in [1,e]
coprime to e by forward induction. Every letter is at most 2e.

Renumber the track from 0. For r ≤ j, wⱼ divides e uᵣ − zᵣ.
Primality and uᵣ > 2e imply gcd(wⱼ,zᵣ) = 1. Consequently if
zᵣ = zⱼ for r < j, then wⱼ divides wᵣ by cancellation against zᵣ₊₁.
If wᵣ occurs again after j, the reverse divisibility follows by
cancellation against zⱼ₊₁. So equal labels determine equal letters
and equal successors on any block all of whose letters recur later.

There are at most e distinct even letters. Among e+1 disjoint blocks of
length e+D there is one containing no last occurrence. Two of its first
e+1 vertices have the same label. The equality propagates throughout
the available block. Thus t ≥ (e+1)(e+D) forces a subword of length
k+D with period k ≤ e, 1 ≤ k. This conclusion needs no prior bound
on the alphabet outside the track. See `no_common`, `later_dvd`,
`deterministic`, `reused_interval`, `repeated` and `long_return`.

The following bounds hold for m ≤ Lh with h ≥ 1. In each bin use the
distance between the first and last hit, or inject the indices modulo
the distance bound as in `pack`.

| Marks | Modulus condition | Bound on positions |
|---|---|---|
| e u ≡ c, fixed c > e | q ≥ 2^h c | L by `count_translated` |
| u ≡ 1 | q ≥ 2^h | L D if no D consecutive 2s, by `count_ones` |
| `Small e q`, all reduced numerators | q ≥ 2^h e | L(e+1)(e+D) if no such periodic subword, by `count_small` |

For the first line the exact equality is impossible since c+eC < Pc
for t > 0. For the second, equality gives C = P−1.
In particular, at positive density of hits with fixed e and bounded L
the third line forces a periodic subpath of length proportional to s.
This implication by itself does not rule out periodic paths.

## 4. Finite boundary at denominator 81

This section uses [return_cycles.py](code/return_cycles.py), outside
the Lean kernel. All variables and computations use exact integers.
Assume every vertex exceeds 160. For fixed e from 2 through 80 consider
any primitive track as in Section 3, whether obtained from marks or
from an exact rational equality. A simple cycle of labels is an oriented
cycle in the graph

    1 ≤ x,y ≤ e,    gcd(x,e) = gcd(y,e) = 1,    2y divides x+e,
    edge letter w = (x+e)/y.

For each cycle start at its least label. For a test prime p ≤ 79,
start with all nonzero residues at the last vertex and lift upward
by x ↦ w x − 1, in reverse order of the letters. Delete 0 at each
step. If empty after j copies, that many copies cannot occur.
Each rejection is replayed with every possible starting residue
individually. A length k cycle needs at most k−1 extra edges at
its start to reach the canonical rotation.

The direct enumeration finds 7,401 simple cycles at 2 ≤ e ≤ 80.
All die, with max(jk+k−1) = 131 over these cycles. At e = 81
there are 84 cycles, of which exactly (1,41) with letters (2,122)
survives these tests. The [earlier local construction](orbit-rigidity-2026-12-27.md)
explains why this word survives every fixed prime. This is a sharp
boundary for this local cycle test. It gives no arbitrarily long
chain of actual primes.

Here is a support argument for an explicit length bound, following
the independent audit of this example. For even e a primitive track
cannot take even one step, by parity. For odd e ≥ 3 every label with
an outgoing edge is odd and strictly below e. Fix an odd upper bound
E ≥ e. There are R=(E−1)/2 positive odd integers below E, of which
J are primes. At each nonterminal index i let Sᵢ be the set of all
prime factors of the labels up to and including zᵢ. These sets only
grow. Each support size r occupies at most one block.

On an internal edge of a constant-support block, gcd(wᵢ,p)=1 for
every p in the support by `no_common`. All prime factors of zᵢ₊₁
are in the support. Hence zᵢ₊₁ is exactly the part of zᵢ+e supported
on these primes. This is deterministic. At most R−J+r labels are
available, since the J−r missing primes cannot be labels. Put B=R−J+r.
If there are B+131 nonterminal vertices in this block, the first B+1
include a repetition. The earliest second occurrence gives a simple
cycle whose letters repeat along the internal edges. From its first
occurrence at offset at most B−1 there remain at least 131 internal
edges, contradicting the scan. Sum over r to obtain the following
bound on the number of edges of a primitive track.

    length ≤ sum_{r=0}^J (R−J+r+130).

| E | R | J | Length bound | Maximum vertices |
|---|---|---|---|---|
| 79 | 39 | 20 | 3339 | 3340 |
| 25 | 12 | 8 | 1242 | 1243 |
| 7 | 3 | 2 | 396 | 397 |

**Joint bound for small denominators.** Take 1 ≤ a ≤ 80 and |c| ≤ 80,
q ≥ 3·2^h·128². In each bin the marks a u ≡ c have unique rational
values by Section 1. For the marks strictly inside (0,1), take the
reduced denominator e of each rational value *in the exact equation*.
If two such values are x and x′ in path order, x+C = P x′ implies
den(x) divides den(x′). Thus the reduced denominators form a divisibility
chain. Two with the same denominator e give a primitive track all the
way between them. Each distinct even denominator can appear at most
once by parity. There are at most six such distinct denominators since
successive ones at least double. The distinct odd denominators are
≥ 3 and successive ones grow by at least a factor of three. In reverse
order they are bounded by 79, 25 and 7, with no fourth possible.
Consequently the total number of strictly interior hits per bin is at
most 3340 + 1243 + 397 + 6 = 4986. Outside (0,1] there are at most
14 further positions per bin by Section 1 with d=7. In particular

    at most 5000 L positions admit a mark with c/a different from 1.

The remaining marks, of rational value 1, force every edge between
the first and last of them in one bin to be 2, by the exact equality
and C ≤ P−1. When there is no run of D consecutive 2s, the count
including these marks is at most (5000+D)L. The constants are loose.
This bound uses the external scan. It has no implication that every
long path must encounter even one of these residues.

## 5. A consequence for smooth parts of translates

For each fixed integer c ≥ 2 and sufficiently large m, let Vᵧ(x)
denote the largest divisor of x with all prime factors at most Y.
For any path as above and 2 ≤ Y ≤ 2^m,

    sum_{i=0}^s log₂ Vᵧ(uᵢ−c) = O_c(m π(Y) log(2m)).

For a prime p ≤ Y, sum the counts of p^a dividing uᵢ−c over
1 ≤ a ≤ 2m/log₂ p, weighted by log₂ p. The exponents with
a log₂ p < 2 log₂(2c) cost O_c(m) since s+1 ≤ m. Otherwise set
h = floor(log₂(p^a/c)), so h ≥ a log₂ p / 2. The first line of the
table in Section 3 with e=1 gives at most ceil(m/h) occurrences.
Summing the harmonic bound proves the estimate. Thus for s ≥ m/K
and Y=m^(1−δ) with fixed K and 0 < δ < 1, all but o(m) vertices have
log₂ Vᵧ(uᵢ−c) = o(m). For example use the threshold m^(1−δ/2).
This preserves a positive fraction of the two-sided centers in the
previous note. The case c=1 can instead concentrate on doubling runs.

## Checks and remaining task

The new module compiled locally under Lean 4.36.0, with 37 axiom
queries using only propext, Classical.choice and Quot.sound. All 62
modules imported together with 580 distinct theorem queries. The finite scan
and the smooth-part estimate are separate from that check. No Host
verification or new remote write.

The remaining task is still pointwise. One would need to control
both classes at exponential height. Avoidance by itself does not
give a composite vertex. On an aligned segment the small labels need
not be primitive and b can be as large as 2^d. Neither the finite
boundary nor the period extraction supplies a bound uniform in that
range. Even the pure case b=1 remains open.

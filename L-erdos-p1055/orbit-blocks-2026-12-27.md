# A block argument for arbitrary K with a log-moment condition

**Follow-up.** The [three-block comparison](orbit-all-costs-2026-12-27.md)
removes the moment condition by a separate argument. The finite coding
lemmas here are also used in that proof.

Local follow-up to [the seven-prefix estimate](orbit-multiscale-2026-12-27.md)
for `p1055_orbit_product_cover` v1. This gives a **power saving** on
a subclass, with no bound on individual multipliers. The analytic result
is on paper. The coding lemmas are checked in Lean 4.36.

## Statement

Let M=2^m. Fix K≥1, B>0. Count distinct tops of paths of primes in (M,M²)
with u_i+1=a_i u_{i+1}, a_i even ≥2, m≤4Ks and ∏a_i≤M.
If (1/s)∑(log a_i)² ≤ B, their number is O_{K,B}(M^(2−ε)) for some
ε=ε(K,B)>0. In fact it suffices to bound the average of

    ∑_{p | a_i} v_p(a_i) (log p)² / (log log p)²      (sum over p ≥ 17)

by B. The squares in the first criterion imply this second criterion.
A power saving on distinct tops still does not rule out one missed orbit.

## Finite coding

Let R be the product of primes through Y. Consider transitions on units
mod R with x+1 ≡ ay, a≥2 even. A word l of length n has product D
and offset C given by

    D([])=1, C([])=0, D(a::l)=aD(l), C(a::l)=1+aC(l).

Then 0≤C<D and x+C ≡ Dz for terminal state z. If every prime of D
divides R, coprimality of x to R implies gcd(D,C)=1. Apply this to
every suffix. The first multiplier is gcd(D,C−1), so D,C recover the
word uniquely. In particular at fixed D there are at most D possible
words, even if the endpoints vary. At fixed root x and fixed word there
are at most g=gcd(D,R) terminal choices. The word and terminal determine
all intermediate states by going backwards.

For a split into two halves (D₁,C₁),(D₂,C₂), we have

    g | x+C₁+D₁ C₂.

Hence with both products and the suffix word fixed, C₁ belongs to one
class modulo g. These statements are proved in [OrbitCode.lean](code/OrbitCode.lean)
as `OrbitChain.Code.decode`, `word_bound`, `start_congruence`, and `end_bound`.
The Lean path relation may use arbitrary natural representatives. In counting
we always use the representatives in [0,R).

## A uniform good-block contraction

Fix C₀≥2. Choose a large integer t and consider blocks of length 2t.
Write V=t log log t / log t, and D_{>} for the part of D supported on
primes >√t, with multiplicity. Call a block good if

    log D ≤ C₀ t,              log D_{>} ≤ 0.01 V.

Take Y ≥ exp(C₀ t), so the coding applies to good blocks. For each
root x the sum of 1/D over good state paths is ≤ exp(−0.04 V) for large t.
In particular the bound is uniform in Y, however large.

Proof. Each D_i has a rough part ≤ exp(.01 V) and at most √t small-prime
exponents, each O_{C₀}(t). Hence there are ≤ exp(.02 V+o(V)) pairs.
Also log g ≤ √t log t + .01 V = o(t). Fix a pair and a suffix word.
The candidates C₁ in [0,D₁) are in one class modulo g, an arithmetic
progression of length N≤D₁/g+1 and N≥D₁/g−1 when nonempty. Thus
log N≥(log 2−o(1))t. There are t distinct partial offsets U_i of the
suffix, starting with 0, all below D₂. For every p in [t²,t^2.05] not
dividing D each of the t residues

    x+C₁+D₁ U_i ≡ 0 mod p

is forbidden. Indeed the left side equals the corresponding unit state
times a prefix product mod p. Both g and D₁ are invertible mod p.
As in the [seven-prefix proof](orbit-multiscale-2026-12-27.md), the
reciprocal sum of primes with >t/2 distinct forbidden classes is ≫1.
Here log D₂=O_{C₀}(t), so the number of collision primes is O_{C₀}(t²/log t).
Take k=⌊.24 log N / log t⌋ in that centered sieve. Its error is
N^(.984+o(1)), and log W≥(.24 log 2−o(1))V. Thus at most

    (D₁/g) exp(−0.15 V)

first offsets survive, uniformly in the chosen pair, suffix, and x.
Each offset gives at most one first word. Multiply by ≤D₂ suffix words,
by ≤g possible lifts and by 1/(D₁D₂). These factors cancel exactly.
Summing the product pairs gives at most exp(−.13 V+o(V)), more than needed.

## From many good blocks to a power saving

Assume at least half the ⌊s/(2t)⌋ disjoint blocks are good. For the other
blocks use the full row at σ=1+δ, δ>0, as in the
[aggregate argument](orbit-aggregate-2026-12-27.md). Its sum is at most
H=1+Y^(−δ)/δ by the integral test. Increasing Y only improves this
upper bound. On good blocks the σ-weight is at most the 1-weight.
Writing n=⌊s/(2t)⌋, the sum of D^(−σ) over all such state paths per
root is at most

    2^n exp(−.02 V n) H^s,

including the incomplete last block. Take t large enough that log 2≤.01 V,
so 2^n exp(−.02 V n)≤exp(−.01 V n). For large s, n≥s/(3t).
Set c=.01 V/(3t), take δ=c/(16K log 2) and then increase Y so log H≤c/4.
All of t,δ,Y,R are fixed before m tends to infinity. Replacing D^(−σ)
by 1/D costs at most M^δ ≤ exp(cs/4). As in the aggregate proof, for
M≥R each fixed word and state path allows ≤3M²/(DR) terminal integers.
Summing over at most R roots gives ≤3M² exp(−cs/2) for length s.
Summing over s≥m/(4K) proves the asserted power saving.

## Locating a scale with many good blocks

Use C₀ ≥ 48 K log 2 + 2. At any fixed sufficiently large t, fewer than
n/4 blocks can have log D>C₀t since log ∏a_i≤4K(log 2)s and n≥s/(3t).
Write

    U(v) = (1/s) ∑_i ∑_{p | a_i, log p>v} v_p(a_i) log p.

If fewer than half the blocks are good then more than n/4 blocks exceed
the rough budget, so

    U((log t)/2) ≥ (.01/12) log log t / log t.                   (*)

For the simple second moment condition U(v) ≤ B/v, contradicting (*)
at any sufficiently large fixed t. For the stated weaker condition use
the finite sequence of integer scales t_j=2^(2^j), j₀≤j≤J. Write
v_j=(log t_j)/2. Failure at all these scales implies

    ∑_{j=j₀}^J U(v_j) v_j/(log v_j)² ≫ ∑_{j=j₀}^J 1/j.

But the left side is O(B), by interchanging the finite sums: for each
u=log p the sum of v_j/(log v_j)² over v_j<u is O(u/(log u)²)
by geometric growth for large j₀. Choose J finite but large enough to
contradict this. One of the finitely many scales then succeeds, and the
union of their exceptional sets retains a positive power saving.

The original product budget controls only ∑ log a_i. It does not imply
the weighted moment condition, and the lower bounds (*) alone are
consistent with bounded first moment. This is the remaining restriction
on this argument. The all-K seven-prefix bound has no such restriction.

# A multiplier test forcing a prescribed terminal residue

Local research on `p1055_orbit_product_cover` v1. This combines the
terminal congruence in [Claude's run lemma](heuristics-research.md#3-new-structural-lemma-on-doubling-runs-relevant-to-c2--class-lower-bounds)
with a bound at a non-doubling edge. The latter works at arbitrary
divisors and needs no primitive root hypothesis.

## How a multiplier limits a preceding run

Use the [descending orientation](orbit-contact-2026-12-27.md).
A miss gives primes u_i > M ≥ 7, with u_s = b, u_i+1 = a_i u_{i+1},
and 2^s ∏a_i < M ≤ 2^m. Write R_i for the number of consecutive
doublings immediately **before** edge i, so R_s is the terminal run.
For 0 ≤ d ≤ R_i and i < s,

    u_{i−d} + (2^(d+1)−1) = 2^d a_i u_{i+1}.

Any common divisor of a_i and 2^(d+1)−1 would divide u_{i−d}.
Since a_i < M < u_{i−d}, their gcd is 1. In particular, if some
odd prime p divides a_i then R_i ≤ ord_p(2)−2. This only uses a
single forced residue at the endpoint of the run. The same gcd
restriction can already be implicit in a valid normalized orbit.
The consequence for the terminal prime uses the global product bound.

## A pointwise budget at arbitrary K

Choose any nonnegative integer w and nonnegative integers t_i. At
each edge require either a_i=2 or a witness d satisfying

    gcd(a_i,2^(d+1)−1) > 1,      2 · 2^(w d) ≤ a_i · 2^t_i.

For a non-doubling step the preceding run and this step together
have length R_i+1 ≤ d. Their product, times 2^t_i, is at least
2^((1+w)(R_i+1)). These disjoint blocks cover all but the last
R_s doublings. Writing T=∑t_i gives

    2^((w+1)s) ≤ (∏a_i) · 2^(T+w R_s),
    (w+2)s < m + T + w R_s.

The second inequality is strict. No count of blocks or logarithmic
rounding loss is incurred. With m ≤ 4Ks and w=4K−1, necessarily
s < T + (4K−1)R_s. The hypothesis on non-doubling steps is substantive.
For example it cannot hold for powers of two greater than 2.

## From the last run to the original covering congruence

Each 1+2^j(b−1) is prime for 0 ≤ j ≤ R_s. If p < b is prime and every
nonzero residue r mod p has a j ≤ p−2 with p | 1+2^j r, then p ≤ R_s+2
forces p | b−1. For odd p this residue test is equivalent to 2 being a
primitive root. At p=2 it simply checks j=0. Distinct such primes
multiply. For R_s ≥ 35 and b > 37 the following certificate suffices.

    p ∈ {2,3,5,11,13,19,29,37},     87460230 | b−1.

Thus when M ≥ 37 and m+T+34w ≤ (w+2)s, any terminal prime b outside
that one residue class is **covered** in the exact sense of the original
node. The factor 2 is automatic for odd b. This makes no numerical
claim about the proportion of prime terminals in any particular window.

### Example with K=1

Suppose every multiplier is even and belongs to at least one of the
following families.

| Multiplier x | Witness d | Shortfall t |
|---|---:|---:|
| 2 | unnecessary | 0 |
| 6 | 1 | 2 |
| 12 | 1 | 1 |
| 3 divides x, x ≥ 18 | 1 | 0 |
| 7 divides x, x ≥ 128 | 2 | 0 |
| 5 divides x, x ≥ 1024 | 3 | 0 |

Take w=3. If m ≤ 4s and 2n₆+n₁₂+102 ≤ s, a miss forces
b ≡ 1 mod 87460230. In particular no restriction on the **number**
of large steps from the last three rows is needed in this test.
For the different class consisting solely of 2 and multiples of 3,
[the weight argument](orbit-contact-2026-12-27.md) gives
s < 25R_s+19 even without a shortfall condition. Hence s ≥ 869
suffices for the same congruence in that class.

## Verification and limitations

[OrbitReset.lean](code/OrbitReset.lean) checks `run_coprime`, `block_cap`
and `missed_budget`. [OrbitSweep.lean](code/OrbitSweep.lean) checks
`sweep_product`, `terminal35`, `cover_of_budget` and `k1_family`.
These are local Lean 4.36.0 results with standard axioms only.
The example combines the statements by elementary substitutions.
There is no exclusion for the class b ≡ 1 mod 87460230 in general.
Even arbitrarily long pure doubling is locally compatible at every
fixed set of primes. The full node remains open.

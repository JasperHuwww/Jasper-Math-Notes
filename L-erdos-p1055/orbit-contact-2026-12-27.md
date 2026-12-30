# A common residue potential and a pointwise test for P1055

Local work on `p1055_orbit_product_cover` v1, 2026-12-27. This uses the
question in [insights §7](../arithmetic-tensor-geometry/insights.md)
about an actual local relation at a single step and the common-choice
principle in [method §5](../arithmetic-tensor-geometry/method.md).
All the estimates here are elementary. No tensor, ERH or cohomology
statement is invoked. See [the resolution test](orbit-resolution-2026-12-27.md)
for a limitation of finite labels.

## One fixed group, all adjacent pairs

From [the orbit reduction](orbit-chain-reduction-2026-12-27.md), a miss
gives primes u_i > M and even multipliers a_i ≥ 2 with

    u_i + 1 = a_i u_{i+1},    2^s ∏a_i < M.

Here a_i = gcd(D,X_{i+1})/gcd(D,X_i), X_i the original iterates from A.
[OrbitChain.lean](code/OrbitChain.lean), `chain_of_miss_ratios`, now exposes
this equality without changing the prior interfaces.

For M≥7, label each vertex by its residue in G=(Z/105Z)^×. Each edge has
source x and target y with x=a y−1 mod 105. This is a relation on two
labels, not a homomorphism of G. The *same* y must serve as the next x.
For each a it is the only contact used below. On pure doubling the label 1
can repeat forever, so no strictly positive per-step penalty beyond the
cost of 2 can be forced at every edge in this model.

### Finding a certificate

Initially work mod 5 and consider a multiple of 6. The four weights
1,2,4,8 on residues 1 through 4 satisfy 72 W(x) ≤ a² W(y).
For a=6 the step increases the residue by one when read downwards.
For a=12,18,24 check the four possibilities, and a≥30 is immediate.
The modulus 3 restricts which of these edges can abut a doubling.
Modulo 7 the multiplier 8 acts by translation, precluding indefinite
repetition. Keeping all three labels allows a cost of 72 even at 8.

For reproduction, start all unit weights at 8. For each even a in
2,...,24 and unit y with x=a y−1 a unit, raise W(y) to at least

    ceil(c(a) W(x)/a²),    c(2)=4, c(4)=8/3, c(10)=10, otherwise 72.

Sweep in increasing a then y until stable. Verification does not rely
on convergence or the search. Here is the integer certificate in CRT
coordinates (columns y mod 7 in order 1 through 6).

| y mod 15 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 23 | 47 | 47 | 60 | 47 | 60 |
| 2 | 18 | 18 | 16 | 18 | 16 | 17 |
| 4 | 72 | 72 | 64 | 72 | 68 | 53 |
| 7 | 32 | 41 | 53 | 18 | 36 | 47 |
| 8 | 32 | 36 | 32 | 36 | 36 | 8 |
| 11 | 8 | 8 | 8 | 8 | 9 | 8 |
| 13 | 32 | 36 | 41 | 47 | 53 | 60 |
| 14 | 72 | 72 | 64 | 72 | 64 | 14 |

### The kernel-checked test

Put t(2)=25, t(4)=28, t(10)=17 and t(a)=0 otherwise.
[OrbitContact.lean](code/OrbitContact.lean) checks the weights and
the following inequality directly with integer arithmetic. The table
is packed in base 128 with zero digits on nonunits. Large a≥26 follow
from 26²≥72·9. The checked inequality is

    72 W(x) 64^t(a) ≤ a² W(y) 72^t(a).

Let n_j count occurrences of multiplier j and let C=25n₂+28n₄+17n₁₀.
Multiplying cancels intermediate weights. If ∏a_i ≤ 8^s then
(9/8)^(s−C) ≤ 9. Since (9/8)^19>9,

    s < 25n₂ + 28n₄ + 17n₁₀ + 19.

This applies to every K=1 miss by M≤16^s. Thus
`OrbitChain.Contact.cover` proves the original final congruence whenever
the weighted count plus 19 is ≤ s, even without the projection or sum
conditions. This also applies to every contiguous subpath whose product
is ≤ 8^(its length).

## Localizing forced doublings

[OrbitRuns.lean](code/OrbitRuns.lean) uses that u_i+1=2u_{i+1} between
primes >7 forces u_{i+1}≡1 mod 3. Hence the next multiplier cannot be
a multiple of 3. Put r=# edges neither 2 nor divisible by 3. Cutting at
these r positions leaves intervals of the form (multiples of 3)* (2)*.
For ∏a_i≤8^s, if all doubling runs have length ≤L, then

    s < (25L+28)r + 25L + 19.

The contrapositive is `OrbitChain.Contact.long_run`. If r=0, all the
doublings are at the terminal end. With d their number,
`OrbitChain.Contact.uncovered_run` proves for the original orbit at K=1

    s < 25d + 19,    1+2^j(b−1) prime for 0≤j≤d,
    s≥19 implies b≡1 mod 3.

Thus for s≥19 and b≡2 mod 3 this entire subclass is covered. For every
fixed upper bound on r the remaining obstruction contains a Cunningham
chain with length proportional to m. For the unrestricted problem neither
the bound on r nor exclusion of long Cunningham chains is available.

## Status

Lean 4.36 local compilation and axiom checks passed, only propext,
Classical.choice and Quot.sound. The 16 earlier files were rebuilt after
the OrbitChain refactor. No Host verification, claim or remote write.

# Fixed arithmetic labels versus exact adjacent divisibility

Paper test for `p1055_orbit_product_cover` v1, 2026-12-27. Motivated by
[insights §7](../arithmetic-tensor-geometry/insights.md) and
[cohomology §3](../arithmetic-tensor-geometry/cohomology.md). This
addresses the precision needed by a particular use of local contacts.
It does not assert an obstruction to arbitrary tensor methods. The
positive pointwise result using one quotient is [here](orbit-contact-2026-12-27.md).

## Result

Let M=2^m. Fix B>0 and 0<ε<1/10. Use any orbit satisfying the original
hypotheses up to the choice of b. Choose any one common modulus
1≤Q≤m^B, possibly depending on the orbit. At each position prescribe
a partition of the real log coordinate by ≤M^(14/15−ε) cuts. The cuts
can vary with m, orbit, Q and position, and must be fixed before b.
The following holds for all large m, uniformly over these choices.

There is a prime b in (M,2M] satisfying both original upper bounds.
Write T₀=b, T₁,...,T_s for the exact normalized terms in **upward**
order. There are primes P₀=b,P₁,...,P_s in (M,M²) such that

* Each P_j is congruent to T_j mod Q, and log P_j lies in the same
  prescribed cell as log T_j. In fact 0≤log(P_j/T_j)≪M^(−14/15+ε/2).
* At every step with T_j+1=a_j T_{j−1}, one has
  P_j+1 ≡ a_j P_{j−1} mod Q and
  |log((P_j+1)/(a_j P_{j−1}))|≪M^(−14/15+ε/2).
* Nevertheless P_{j−1} does **not** divide P_j+1 at **any** step.
  The original exact orbit is covered: T₁ is composite with a divisor
  prime ≤ m².

Thus even simultaneous prime realizations preserving those observations
do not restore the required integer equations. We only match log cells
on individual coordinates, not arbitrary preassigned cells on differences
of times. An exact or suitably correlated joint condition can distinguish
the tuples. Arithmetic labels here are cyclotomic residue labels.

## Proof

### Exact forms and one admissible residue

Use the elementary telescoping in [the orbit reduction](orbit-chain-reduction-2026-12-27.md).
In upward order, X_{s−j} is the offset and h_{s−j}=gcd(D,X_{s−j}).
Then T_j=(Db−X_{s−j})/h_{s−j}=E_j b−F_j, with
E₀=1, F₀=0, E_j=a_j E_{j−1} and F_j=a_j F_{j−1}+1,
a_j even ≥2. In particular 0≤F_j<E_j and E_s≤D<M/2^s.
These identities precede any use of primality of the terms. In (M,2M]
both size tests follow from s≥2.

There is a residue c mod Q such that every E_j c−F_j is a unit.
Here are details since this is the use of the original projections.
For every prime p dividing Q write d=p^v_p(D). Take the projection at
q=pd on all orbit points x divisible by d. The set includes 0 and H={d},
so at most p−1 residues x/d mod p are occupied. Choose c mod p with
(D/d)c outside these classes, possible since p≤Q≤M and D/d is a unit.
For d|x this makes Db−x have exactly the p-valuation of d; for d∤x
its valuation equals that of x. Dividing by gcd(D,x) leaves a unit.
Combine by CRT and lift to Q. In particular c is a unit.

Pick a prime r≤m² with r∤Qa₁. Such a prime exists since
log(Qa₁)=O_B(m) while θ(m²) is asymptotic to m². Impose b≡c mod Q
and a₁b≡1 mod r. This is a reduced class mod Qr and forces r|T₁.

### Analytic input and selection of the terminal

Use [Koukoulopoulos, Primes in short arithmetic progressions, Theorem 1.3](https://arxiv.org/pdf/1405.6592#page=3)
as a literature input, with κ=ε/4. In the range U²≤h/X^(1/15+κ)
and 2≤h≤X, all but O_{κ,A}(UX/log^A X) integer pairs q≤U, n≤X
have, **for every reduced class** mod q, a sum of log primes over
(n,n+h] in that class at least c_κ h/φ(q). We take U=⌈m^(B+2)⌉
and A>2B+12. All uses have log X comparable to m. The total bad-pair
bound applies to any indicated q by dropping the other pairs.
The polynomial-in-m loss is absorbed by the choice of A.

In particular, with X=2M and h=M/2 one can find a good start between
M and 3M/2 for q=Qr. Hence there are ≫ M/(m^(B+3)) candidate primes b.
No claim about a fixed prescribed short interval of primes is needed.

### Controlling the moving starts

Let H=⌈M^(1/15+ε/2)⌉. For j≥1 apply the theorem with
X=4E_j M and h=E_j H. Its size condition holds since
h/X^(1/15+κ) ≫ E_j^(1−1/15−κ) M^(ε/4).
Call b bad at position j if all E_j integer starts

    n = T_j(b), ..., T_j(b)+E_j−1

are bad for q=Q. These packets are pairwise disjoint as b runs over
integers, since the slope is E_j. They all lie below X.
Dividing by E_j bounds the number of such b by O(UM/m^A) at
each position, independently of E_j. A bound for exceptional starting
points without this division would not suffice. The union over s≤m
still costs o(M/m^(B+3)).

Avoid also b for which [T_j,T_j+2E_j H] contains the exponential
of any prescribed cut. Each cut excludes at most 2H+1 integers b.
In total this costs O(m M^(14/15−ε) H)=o(M/m^(B+3)).
Some eligible prime b therefore survives all the tests simultaneously.

### Prime choices and exact failure

At each j≥1 the enlarged window (T_j,T_j+2E_j H] contains a good short
interval. It offers ≫ E_j H/(mQ) primes in the required class. All lie
below 3E_j M<M². Given the previous prime P_{j−1}>M, the number of
integers in the enlarged window satisfying the undesired congruence
P_j≡−1 mod P_{j−1} is ≤1+2E_j H/M. This is negligible relative
to the supply. Choose any remaining prime. Relative displacement is
at most 2H/M because T_j≥E_j M; the log inequalities follow by
log(1+t)≤t and the exact affine relation. This proves the claim.

## What kind of contact could still work?

With residue equality mod Q, a bound |P_j+1−a_j P_{j−1}|<Q forces
equality, since the difference is a multiple of Q. Thus a direct local
test has a sufficient absolute precision. The construction above shows
why preserving separate multiplicative windows and small congruence
labels alone leaves a gap. It gives no matching necessity threshold.
In particular it does not preclude using common dependent choices,
larger arithmetic data, or exact cross-axis evaluation maps.

## Local verification

[OrbitResolution.lean](code/OrbitResolution.lean) checks four finite steps.
`packet_bound` counts disjoint packets even for nonzero offsets.
`avoid_multiple` discards at most ⌊W/M⌋+1 choices in a window of width W.
`approximate` constructs the whole prime sequence with no divisible edge
from the window supplies, preserving the congruences and terminal prime.
`exact_at_resolution` checks the sufficient strict error bound above.
All compiled locally with Lean 4.36.0 using only propext, Classical.choice
and Quot.sound. The projection, CRT, analytic supply, cut counting and
asymptotic estimates in this note are paper arguments. No Host check.

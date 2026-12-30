# P1055 — what a sieve can and cannot cover

Local handoff for `p1055_orbit_product_cover` v1, following
[the chain equivalence](orbit-chain-reduction-2026-12-27.md) and
[the small-alphabet tests](orbit-rigidity-2026-12-27.md).
The original assertion remains open. All logs below are natural unless a base
is indicated. There are two separate results and a gap between them.

## 1. Every fixed final cutoff fails [local Lean 4.36]

In [OrbitChain.lean](code/OrbitChain.lean), `CutMiss L M s b` keeps the
orbit, cardinality, sum, nesting, **all** the q-projection conditions with
prime factors up to M, primality of b and every size constraint. It only
replaces the final range p ≤ M by p ≤ L. The original `Miss` specializes L=M.
The exact open statement remains in `OrbitCover`.

[OrbitBarrier.lean](code/OrbitBarrier.lean) proves
`OrbitChain.Barrier.fixed_cutoff_fails`:

    ∀ L N : ℕ, ∃ m ≥ N, ∃ s b : ℕ, 2 ≤ s ∧ m ≤ 4*2*s ∧
      L < 2^m ∧ CutMiss L (2^m) s b.

Thus K=2 already requires an unbounded final cutoff. This result uses a
mixed path. It does not assert that the unrestricted final cover fails.

* From b go upward by y=122x−1, then z=2y−1=244x−3, and repeat.
  At primes other than 3,41, use the fixed pair 1/81,41/81.
  At 3 use 1,1. At 41 start with x=2 and preserve (x+1)^20 ≡ −1.
  `state_step` checks the exceptional residue transitions in the kernel.
* `arbitrarily_rough` uses `Nat.chineseRemainderOfFinset` and
  `Nat.forall_exists_prime_gt_and_modEq` to obtain arbitrarily large prime
  seeds whose **entire infinite sequence** avoids all primes up to L+244.
* Put m=⌊log₂ b⌋−1, n=⌊m/16⌋+1, s=2n, D=244^n, M=2^m.
  Then 2M≤b<4M, 2^sD<M for m≥39, and the top term is < M².
  The offset is (D−1)/81. Every normalized term is coprime to D.
* To prove every projection test, use a second seed avoiding primes up to M.
  The auxiliary seed need not lie in the terminal interval. With the same
  ratios, prefix products Hᵢ and offsets xᵢ, its terms vᵢ satisfy
  Hᵢvᵢ+xᵢ = Dvₛ. Thus gcd(Dvₛ−xᵢ,q)=gcd(Hᵢ,q). Reflection supplies the
  injection into V for every I. See `OrbitChain.cutMiss_of_rough` and
  `projection_rough`. This is why using the full projection hypothesis does
  not repair a short final sieve.

### A growing cutoff [paper deduction using a published input]

Let y→∞ be an integer. Combine the local seeds up to y into a reduced
class modulo Q=∏_{p≤y}p. Choose the **least** prime b in the class.
Then b>y, since b is coprime to Q. By Xylouris, Theorem 1.1, b ≤ C Q^5.18.
[Acta Arithmetica 150 (2011), pp. 65–92, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/83078).
The prime number theorem gives log Q=(1+o(1))y, so

    m ≤ (5.18/log 2 + o(1)) y,
    s ≤ m/8+2 ≤ (5.18/(8 log 2) + o(1)) y.

The coefficient in the second line is < 0.935. Eventually s+1+244 ≤ y,
so `cutMiss_of_seed` applies with L=s+1. Hence even sieving through
the number of orbit points can fail for arbitrarily large m at K=2.
This use of the least-prime theorem and PNT is outside the Lean files.

## 2. Uniform upper bound for missed terminals [paper proof]

Fix K≥1 and a legal orbit. Put X=R∖{0}, |X|=s, M=2^m. The size assumptions
give m/(4K)≤s<m/2 and X⊂[0,D)⊂[0,M). Consider the whole integer interval

    I = {b > M : Db < M²+M and Db−A < M²},     N = |I|.

Since A<D<M, its upper endpoint is ⌊(M²+A−1)/D⌋. We have M≤N≤M² for
large m because M²/D>2^s M. Let E consist of **all integers** in I missing
the final cover, without requiring primality. For any fixed 0<c<1/4, uniformly
in the orbit, for all sufficiently large m,

    |E| / N ≤ exp(−c · log N · log log m / log m).

In fact, using just the primes in a fixed polynomial band (depending on c)
gives the bound. Here is the full argument.

### Step 1. Many distinct forbidden residues for most primes

Choose fixed B>2 and λ with c<λ<1/(2B). Use primes m²≤p≤m^B excluding
divisors of D. The congruence Db ≡ x mod p·h(x) is equivalent to b ≡ D⁻¹x
mod p because h(x) divides both D and x, and p∤D. Let rₚ=|X mod p|.

If rₚ ≤ s/2, at least s ordered distinct pairs collide mod p, by summing
f(f−1) over fiber sizes f. Each pair can collide at at most log M / log(m²)
primes in the band, since their product divides a nonzero difference < M.
Thus O(m²/log m) primes are bad. The finite dyadic version is proved in
[OrbitSieve.lean](code/OrbitSieve.lean), `OrbitChain.Sieve.exceptional_budget`:
for any finite set of such primes ≥2^r, its cardinality times r is at most ms.
This argument concerns offsets, independently of terminal seeds.

Bad primes cost O(1/log m) in reciprocal sum. Primes dividing D cost
O(1/(m log m)). By the prime reciprocal sum theorem the surviving set P has
∑_{p∈P} 1/p = log(B/2)+o(1). For large m every p∈P satisfies p≤M.
Write wₚ=rₚ/p, μ=∑ wₚ. Then μ ≫_{B,K} m and max wₚ ≤ 1/m.

### Step 2. Orthogonal products over the terminal interval

Let Zₚ(b)=wₚ−1_{b forbidden mod p}. Its complete-period mean is zero,
its mean square is ≤wₚ, and its sum of absolute values over one period
is ≤2s. Let k=⌊λ log N / log m⌋, J the k-element subsets of P. Define

    f_S = ∏_{p∈S} Zₚ,    w_S = ∏_{p∈S} wₚ,
    T = ∑_{S∈J} f_S,     W = ∑_{S∈J} w_S.

On E, T=W. For S≠U the complete-period mean of f_S f_U is zero by CRT,
using any prime in the symmetric difference. For S=U it is ≤w_S.
The remaining incomplete period contributes at most (2s)^(2k) in absolute
value, since the sum of absolute values over a full period factors by CRT
and |Zₚ|≤1. Summing gives

    |E| W² ≤ ∑_{b∈I} T(b)² ≤ N W + |J|² (2s)^(2k).

The last aggregation from pairwise bounds is Lean-checked as
`OrbitChain.Sieve.centered_bound`. The specialization to the actual missed set
is `terminal_bound`, using `drop_gcd`. The specific CRT estimates are on paper.

### Step 3. Size of the saving

Because k is of order m/log m, the binomial bound gives

    |J|²(2s)^(2k) ≤ (2e·s·m^B/k)^(2k) = N^(2Bλ+o(1)) = o(N).

In the sum over ordered distinct k-tuples, each next prime has remaining
weight at least μ−k/m≥μ/2. Hence

    W ≥ (μ/2)^k/k! ≥ (μ/(2k))^k,
    log W ≥ (λ−o(1)) log N · log log m / log m.

In particular W≥1 eventually. Dividing the second-moment inequality by
NW² gives at most 2/W, proving the claimed bound. This estimate also holds
on subintervals of length exp(Ω(m)), with N now the subinterval length.

## What remains

The saving beats any inverse power of m, but N/W may still grow
exponentially. The goal requires **zero** missed primes for every legal orbit,
including all-doubling words. No average bound here establishes that.
The fixed-cutoff theorem prevents upgrading the upper bound simply by
assuming every orbit fails a small local projection.

## Verification

Build `OrbitChain.lean` first as described in the previous handoff and
prepend its output directory to LEAN_PATH. Then check `OrbitWitness.lean`,
`OrbitSmall.lean`, `OrbitSieve.lean` and `OrbitBarrier.lean` independently.
Only the expressly identified Lean results were checked locally. No new
axiom, GRH assumption, Host submission or remote checkpoint.

## Pause handoff

Posted proof ideas #8236 (fixed-cutoff barrier and rigidity) and #8237
(uniform sparse exceptions) on the v1 node. No lease. The five Lean files
passed a fresh build together. For a restart, first reconcile the open
statement and any newer notes. An unresolved test case is the pure
doubling trajectory. The periodic obstruction and average sieve do not
give the required worst-case estimate for that family.

## Pure doubling addendum (proof idea #8238)

[Pure doubling, K=1 | paper result, no Lean/Host check] Exact limiting fraction missed by any fixed final cutoff L, retaining ALL projection tests. Take M=2^m, s=ceil(m/4), D=2^s, A=D-1 for m>=5. The orbit is x_i=D-2^i (0<=i<=s), h_i=2^i, so the sum and nesting follow directly. Every projection holds: the auxiliary seed 1 gives D-x_i=h_i. Reflection x -> D-x mod q supplies the injection and #8233's collision bound applies.

For a prime terminal b in the original window the normalized nonterminal terms are 1+2^j(b-1), 1<=j<=s. For odd p<=L and s>=p-1, the forbidden b residues are 1-<2> in F_p, including 0. Thus exactly p-ord_p(2) reduced classes survive. The prime 2 never hits. By CRT and the prime number theorem in fixed progressions, as m tends to infinity the fraction of terminal primes missed tends to
  product_{odd primes p<=L} (p-ord_p(2))/(p-1) > 0.
Indeed the upper endpoint is floor((M^2+D-2)/D), asymptotically much larger than M. This gives positive limiting density, not just occasional misses. The finite residue description is exact through L<=s+1; the asymptotic here is only for fixed L. The product tends to zero as L grows by divergence of reciprocal primes. The quantifiers cannot be interchanged to infer coverage at L=M.

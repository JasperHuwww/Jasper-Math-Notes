# A simultaneous exceptional-set bound for all fixed K

Local research for `p1055_orbit_product_cover` v1. This is a paper proof.
It uses [the centered sieve](orbit-sieve-bounds-2026-12-27.md) on a selected
prefix and [the residue transfer](orbit-aggregate-2026-12-27.md) with a
different exponent on each segment. It does **not** prove eventual coverage.

## Result

Let M = 2^m, L = log M, Z = log L, T = L log Z / Z. All logs are natural.
For all sufficiently large m, consider **all** paths

    M < u_i < M² prime,     u_i + 1 = a_i u_{i+1},     a_i even ≥ 2,
    ∏ a_i ≤ M,             s ≥ ⌊L / √Z⌋.

The number of distinct u₀ is at most

    M² exp(−0.0003 T).

This is smaller than M² divided by any fixed power of log M. The exponent
saving as a power of M tends to zero. The same exceptional set applies to
the original cover with normalized top (Db−A)/gcd(D,A), for every fixed K
once m is sufficiently large depending on K. Indeed m ≤ 4Ks implies
s ≥ L/(4K log 2), and `chain_of_miss_at` gives the displayed path.
The result even allows K to grow subject to 4K log 2 ≤ √Z. No bound on
the number of different common scales of (D,A) is asserted.

## Seven lengths

Take j = 1,...,7, η_j = 2^(j−8), t_j = ⌊L / Z^(1−η_j)⌋, t₀ = 0.
Write d_i = log(product of the multipliers in segment [t_{i−1},t_i)) / L.
They are nonnegative, with sum at most 1. Put

    S_j = ∑_{i≤j} d_i,       C_j = ∑_{i≤j} η_i d_i,       λ = 0.24.

There exists j with

    C_j / η_j + λ S_j ≤ 0.43,
    λ η_j (2−S_j) − C_j ≥ 0.05 η_j ≥ 1/2560.

To see this take a weighted average of the first left side with weights
(24,27,30,33,36,40,100), of sum 290. Before division by 290 the seven
coefficients of d_i are respectively

    123.7875, 124.215, 124.11, 123.66, 123.24, 123.6, 124.

Each is below 0.43 × 290. The inequality includes the cost of *all*
earlier segments. Selecting one cheap segment while ignoring the cost
of reaching it would not give the result.

[OrbitMultiScale.lean](code/OrbitMultiScale.lean) checks the disjunction
of the seven gain bounds ≥ 1/2560 using exact rational constants in Lean
4.36. The proof even needs only the last segment to be nonnegative and
the total budget. The uniform analytic estimates below are on paper.

## Cost of one word, uniform in its prefix product

Fix j and a prefix word of length t = t_j with product D = M^S_j ≤ M.
Let D_i' be the product of its first i letters (empty product 1), and
C_i' = ∑_{k<i} D_k'. The terminal v = u_t determines u₀ = Dv−C_t'.
Every u_i is an integer affine function of v with leading coefficient D/D_i'.
As C_t' < D, all candidate terminals are in [1,N], N = ⌊M²/D⌋+1.
For p ∤ D, a zero of u_i mod p is equivalent to u₀ ≡ −C_i' mod p.
Use i = 0,...,t−1. These offsets are distinct and in [0,M).

Here are details of the uniform version of the centered sieve. Set B = 2.05.
Take primes L² ≤ p ≤ L^B not dividing D. Exclude primes for which the
offsets occupy ≤ t/2 classes. Each excluded collision prime accounts for
at least t ordered pairs of distinct indices, and each pair contributes
at most L/(2 log L) primes. This costs O(t L/Z) primes, hence o(1) in
reciprocal sum. Divisors of D cost at most L/(2Z) primes. All primes
in the band are below M for large L. The remaining set P has reciprocal
sum bounded below by an absolute positive constant, as explained below.

Let w_p be the fraction of forbidden v mod p, so t/(2p) ≤ w_p ≤ t/p.
Thus μ = ∑ w_p ≫ t, max w_p ≤ 1/L. Put k = ⌊λ log N/Z⌋. This gives
k ≍ L/Z and k/t → 0 for each of the seven lengths. For k-subsets A of P put

    g_p(v) = w_p − [v forbidden mod p],
    G(v) = ∑_A ∏_{p∈A} g_p(v),        W = ∑_A ∏_{p∈A} w_p.

On the set E of surviving terminals G = W. Complete-period averages
of cross terms vanish by CRT, and diagonal averages are at most the
corresponding product of w_p. Each incomplete-period error is at most
(2t)^(2k): absolute first and second moments summed over one p-period
are both ≤ 2t, and the sum of absolute values over an incomplete
period is at most that over the whole period. Therefore

    |E| W² ≤ ∑_{v=1}^N G(v)² ≤ N W + binom(|P|,k)² (2t)^(2k).

The error is at most (2e t L^B/k)^(2k) = N^(2Bλ+o(1)) = N^(.984+o(1)).
Successively choosing k distinct primes leaves weight ≥ μ−k/L ≥ μ/2,
so W ≥ (μ/2)^k/k!. In particular

    log W ≥ k log(μ/(2k)) ≥ λ η_j (2−S_j) T − o(T),

because log(t/k) = η_j log Z + O(1), log N = (2−S_j)L + O(1).
All errors are uniform in the word and in j. Consequently the number
of tops contributed by this word is at most

    (M²/D) exp(−λ η_j (2−S_j) T + o(T)).                        (1)

## Summing words, without a separate count of product bins

Let Y = L/Z³, R the product of all primes ≤ Y. Then log R ≤ Y log Y = o(T).
For each segment i set δ_i = η_i log Z / Z, σ_i = 1+δ_i.
For a root x among the units mod R and a multiplier a give each transition
to a unit y with ay ≡ x+1 mod R weight a^(−σ_i).
The elementary row factorization used in
[the aggregate argument](orbit-aggregate-2026-12-27.md) gives row sum

    H_i ∏_{p | gcd(x+1,R)} (p−1)/(p^σ_i−1) ≤ H_i,
    H_i = ∑_{g≥1, gcd(g,R)=1} g^(−σ_i).

This is the residue method of Ford, Konyagin and Luca,
[Prime Chains and Pratt Trees, §2](https://arxiv.org/pdf/0904.0473),
with the sign changed and a varying exponent. Every actual word lifts to
at least one such state path. Overcounting these lifts is harmless.
The rough Euler product and π(z) ≪ z/log z give

    log H_i ≪ ∑_{p>Y} p^(−1−δ_i) ≪ Y^(−δ_i)/(δ_i log Y)
            ≪ Z^(−η_i) / (η_i log Z).

For the middle bound sum over (2^k Y, 2^(k+1)Y], using the geometric series.
For the last bound log Y = Z−3 log Z and η_i is fixed. Bounding the rough
sum by the tail over all integers would lose a factor of order Z here.
Since t_i ≤ L/Z^(1−η_i), multiplying row bounds gives, for each j,

    ∑_{admissible words through t_j} ∏_{i≤j} ∏_{a in segment i} a^(−σ_i)
       ≤ R ∏_{i≤j} H_i^(t_i−t_{i−1}) = exp(o(T)).               (2)

The product on the left counts each occurrence of each multiplier.
Its value for a word is exactly D^(−1) exp(−C_j T).
Assign each actual path to any good j from the seven-length inequality.
Being good at j depends only on that prefix. For those words, (1) is at
most M² times the weight in (2) times exp(−T/2560 + o(T)). Sum first over
prefix words by (2), then over seven choices of j. Since 0.0003 < 1/2560
the stated bound follows.

## Elementary prime estimates used above

Only two-sided Chebyshev bounds c x/log x ≤ π(x) ≤ C x/log x for large x
are needed. For completeness, the primes in (n,2n] divide binom(2n,n) ≤ 4^n,
so summing logarithms on dyadic intervals gives θ(x) = O(x); primes above
√x then give the upper bound. Each prime valuation in binom(2n,n) is at
most ⌊log(2n)/log p⌋ by the factorial formula, so
4^n/(2n+1) ≤ binom(2n,n) ≤ (2n)^π(2n), giving the lower bound.
Choose a large constant A with cA/2 > 2C. Each interval (v,Av]
contributes ≫ 1/log v in reciprocal prime weight for large v. There are
≍ Z disjoint such intervals in [L²,L^2.05], proving the needed lower bound.

## Remaining gap

This controls the number of exceptional normalized tops. A single
exceptional path for infinitely many m could still violate the node.
In particular, no individual all-doubling path is ruled out by this argument.

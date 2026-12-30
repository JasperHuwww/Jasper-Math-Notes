# L-erdos-p1055: heuristics and structural research (2026-12-22, JasperHuwww main window)

Scripts: code/kappa.py, code/sing.py, code/primecount.py (pure Python, no deps).
Tags: [PROOF] = complete argument written here; [DATA] = reproducible computation;
[INSTINCT] = heuristic, never post as a claim.

## 1. Counting nodes micro_ef31..._1 (R > n eventually) and micro_cf79..._2 (S <= n i.o.)

Notation: X = 2^a 3^b - 1, (a,b) in [n,2n)^2. R(n) = #{X with minFac(X)^3 > X}
(= primes + balanced semiprimes), S(n) = balanced-semiprime part over coprime (a,b).

- [PROOF] Only coprime (a,b) matter. If d = gcd(a,b) >= 3 then Y - 1 | X with Y = 2^(a/d)3^(b/d),
  5 <= Y-1 <= X^(1/3), so X is not good. If d = 2 then X = (Y-1)(Y+1) (twin case, O(1) many).
- [PROOF] For coprime (a,b), P(r | X) = 1/psi(h_r), h_r = |<2,3> mod r| = lcm(ord_r 2, ord_r 3),
  psi = Dedekind psi. Reason: r | X iff (a,b) lies in the index-h_r kernel lattice L_r; a primitive
  vector's direction is uniform on P^1(Z/h_r), which has psi(h_r) points, and L_r is one of them.
  This is below 1/r (e.g. r=5: 1/6, r=7: 1/12, r=13: 1/24).
- [DATA] Sieve dimension kappa = average of r/psi(h_r): incremental values 0.835 (10^2..10^3),
  0.877 (..10^4), 0.965 (..10^5), 0.992 (..10^6). So kappa -> 1: NO growing (log X)^(1-kappa) boost.
  (I first suspected kappa < 1, which would have made cf79 false; the data kills that idea.)
- [DATA] Joint singular series for coprime exponents (Monte Carlo, 960k Haar-random coprime pairs,
  correlations included): S'(z) = D(z)/prod_{r<=z}(1-1/r) = 3.61 (z=100), 3.78 (10^3), 3.88 (10^4),
  so S' ~ 3.9 in the limit.
- [DATA] Actual probable-prime counts of X over coprime (a,b) in [n,2n)^2 (Miller-Rabin, 12 rounds):
  n=10..80: P/n between 0.67 and 1.16; n=90..200: P/n = .83 1.02 1.10 1.06 .95 .96 .89 .93 .79 .76 .80 .79
  (mean 0.905). Ratio P / sum_{coprime} 1/ln X ranges 3.1..4.8, centred near 3.9: matches S'.
  sum_{coprime} 1/ln X ~ 0.231 n.
- [INSTINCT] Predicted limits: primes ~ 0.90 n; balanced semiprimes S ~ ln2 * 0.90 n ~ 0.62 n;
  R ~ (1+ln2) * 0.90 n ~ 1.53 n. Check against note 4548's exact (R,S)=(18,7) at n=12: predicted
  (18.4, 7.5). So BOTH counting nodes are heuristically TRUE with real margins (R/n ~ 1.5 > 1,
  S/n ~ 0.6 < 1). Note 7008's "random model ~1.1 n, thin margin" used the unconditioned product (1.80)
  over all pairs; the coprime-conditioned series is ~3.9 on the 0.608 coprime fraction. Its 1.7-2.2
  estimates for n=18..33 look slightly high (undetermined composites counted as good).
- [INSTINCT] Neither node is provable with known sieve technology: the upper bound needs sieve level
  exp(cn) on a set of size n^2; the lower bound is an almost-prime lower bound in a sparse 2-D S-unit
  family (stronger than infinitely many P_2 of the form 2^a3^b-1, which is open).

## 2. Peak-chain node p1055_no_rigid_peak_chains

- [PROOF] (also in node-status.md) the step conditions are automatic for primes >= 5 (verified lemma
  p1055_gpf_step_drop), so the node only says: for large L there is no t in ((L-4)/(4B)-1, (L-4)/(2B)]
  with y_t >= (L+4)/2 and y_s - y_t <= 2B(t-s) for all s <= t.
- [INSTINCT] Drop sizes of x -> P+(x+1) have roughly uniform density ~1/L per bit value, so the expected
  number of such p is about 2^L (2eB/L)^(L/(4B)), which tends to 0 only once L > ~2eB*2^(4B)
  (~2*10^11 bits for B=8). Below that, chains exist in abundance: e.g. build upward from a 100-bit prime q
  with the least even m such that mq-1 is prime (about 6 bits per step); t=5 gives L ~ 130 inside the window.
  So the node is heuristically true, but N(B) is astronomically large: no computation can test it, and
  any proof needs a sieve of dimension ~log p (open; agrees with note 7010).

## 3. New structural lemma on doubling runs (relevant to c2 / class lower bounds)

Upward chain x_{k+1} = m_k x_k - 1, all x_k prime, m_k even >= 2. Put y_k = x_k - 1, so
y_{k+1} = m_k y_k + (m_k - 2); doubling steps (m=2) act as y -> 2y.

- [PROOF] (i) Run lemma. If m_k = ... = m_{k+l-1} = 2, r is an odd prime with 2 a primitive root mod r,
  r <= l+2, and all l+1 run terms exceed r, then r | y_k (and so r | y at every run term). If r does not
  divide y_k, some j <= r-2 <= l has 2^j = -y_k^(-1) mod r, which makes x_{k+j} = 2^j y_k + 1 divisible
  by r and larger than r, a contradiction.
- [PROOF] (ii) Gap lemma. Let two doubling runs both have length >= l, with at least one non-2 multiplier
  between them. Let A be the product of the multipliers strictly between them, and g(y) = A y + g(0)
  the composite affine map. Then g(0) = A - C - 1 with 0 < g(0) < A, and by (i) P(l) | g(0), where
  P(l) = prod{r <= l+2 prime : 2 primitive root mod r} (all terms > r). Hence A > P(l). The base of
  the first run likewise has x >= P(l) + 1.
- [INSTINCT] Amortized, long doubling runs cost about log2 P(l) extra bits each, which with
  Artin/Hooley density (log P(l) ~ 0.374 l) would give p_r >= (2+delta)^r. Unconditionally P(l) has no
  known exponential growth (Artin's conjecture for 2), and even under GRH this is nowhere near
  Erdős's p_r^(1/r) -> infinity. The mod-3/mod-5 finite automaton alone allows the all-2 path, so finite
  sieves give nothing. Not worth a claim.

## Bottom line

All four open nodes are heuristically TRUE (none is a STATEMENT_FALSE candidate), and each needs
technology beyond current sieve theory (sieve dimension ~log X, or level exp(cn)). The useful new
outputs are the corrected constants in section 1 and the run/gap lemma in section 3. Nothing is
claimable as a proof.

## 4. Second attempt on p1055_no_rigid_peak_chains (2026-12-22, no claim made)

Setup: p_s = f^[s] p, p_s + 1 = m_s p_{s+1} (m_s even). Step conditions are automatic
(verified p1055_gpf_step_drop). The suffix bound gives prod_{i>=s} m_i <= 2^((2B+1)(t-s)).

- [DATA] code/peakwit.py: the simplest greedy upward chain from a 120-bit prime (least even m with
  m*q-1 prime) satisfies every exact Nat.log condition for B=8 at L = 140..186, t = 4..11
  (e.g. L=186, t=11, y = 186,179,174,166,163,158,150,146,140,134,131,125, multipliers
  212,26,206,10,30,216,22,42,100,6,52). So the statement reading is right, the window is not
  vacuous, and N(8) > 186. The multipliers are irregular, with no doubling runs, so section 3 does not apply.
- [PROOF] No fixed-modulus congruence obstruction exists. For any prime r and any state x mod r
  with x not 0, x -> m x - 1 hits 0 only for the single class m = x^(-1) mod r; two different even
  multipliers below 2^(2B) always leave a choice that avoids 0. So any proof must be size-dependent
  (analytic), not a finite sieve automaton.
- [PROOF-sketch / INSTINCT on literature] Sieve route and where it breaks. Fix the multiplier vector;
  then p_s = M_s x - C_s with x = p_t <= X := 2^(y_t+1) ~ 2^(L/2), and k = t+1 ~ L/(4B) linear forms
  must all be prime. A dimension-k upper-bound sieve (Selberg/Rosser, beta_k ~ 2.44k) can only sift up
  to z = X^(O(1/k)) = 2^(O(B)), a constant independent of L. Its saving prod_{l<=z}(1 - nu(l)/l) is
  therefore bounded below by a constant c(B) > 0. The family has ~2^(cL) members, so the bound never
  reaches < 1. The missing input is an upper bound for prime k-tuples uniform in k ~ log X.
- [PROOF] (note 7010 / node-status.md) The node implies that second-kind Cunningham chains have length
  o(log p). I know of no result giving o(log p); the primitive-root argument gives only O(log p), and
  even that needs Artin's conjecture for 2 (Hooley/GRH). Treat it as open.
- Verdict: no proof route. Do not claim; the 6 existing failure records already cover this.

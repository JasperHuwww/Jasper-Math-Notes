# Does the toolkit give better sieves for L-erdos-p1055? (2026-12-22, JasperHuwww)

Short answer: no. The toolkit is Goldbach / circle-method infrastructure. Its sieves are classical
fixed-dimension sieves applied to dense sets. The p1055 barriers (see ../L-erdos-p1055/) are of two
other kinds, and nothing in the repo addresses either.
Tags: [PROOF] / [LIT] / [INSTINCT] as in the p1055 notes.

## Barrier 1: sieve dimension ~ log X (p1055_no_rigid_peak_chains, Cunningham-type chains)
- What we need: an upper bound for prime k-tuples (k linear forms M_s x - C_s, x <= X) that stays
  useful when k ~ log X, i.e. a saving that grows with X.
- Toolkit: Selberg (dimension 1, SelbergApp), wheel counts, Buchstab/Chen numerics in dimension 1-2,
  large-values duality. No sieve with growing dimension, and no k-uniform tuple bound.
- [INSTINCT] Nothing in the repo moves this. It is the known limitation of combinatorial and Selberg
  sieves (beta_k grows linearly in k); the repo's own barrier table (sieve parity, level of distribution) does not discuss it.

## Barrier 2: level of distribution of a sparse exponential set (micro_ef31 / micro_cf79)
- The candidate set {2^a 3^b - 1 : (a,b) in [n,2n)^2} has n^2 elements of size exp(~2.7n). Proving
  S(n) <= n or R(n) > n needs sifting to level exp(cn); a set of n^2 elements carries
  distribution information only up to moduli ~n^O(1).
- Toolkit: DyadicExpSumOrbitCountingKit (sums of e(2^u a): moments, large values, orbit retention)
  is the right kind of tool for equidistribution of 2^u (hence 2^a 3^b) mod q. But it is a
  Hoeffding/moment large-values bound, so it controls q only up to polynomial in the orbit length.
  [INSTINCT] That matches the barrier; it does not beat it.
- Handbook "architecture A" (higher moments plus additive energy) treats sparse TARGETS represented by
  DENSE primes. p1055 needs primes INSIDE a sparse set, the opposite direction. Does not transfer.
- Parity-breaking material (Ramare identities, Lichtman / Lu-Wang-Wu Type II, unrefereed) needs
  bilinear (Type II) structure in a dense set. 2^a 3^b - 1 has no such structure. Does not transfer.
- Covering congruences (docs/attempts erdos203: 2^k 3^l m + 1, the same S-unit family) can only prove
  ALL members composite. Useless for p1055: class-1 primes exist, and I proved there is no
  fixed-modulus obstruction for the peak chains (../L-erdos-p1055/heuristics-research.md sec. 4).

## Barrier 3 (my run/gap lemma, sec. 3 of the p1055 notes): Artin input. UPDATED 2026-12-23
- [LIT] Hooley's Artin theorem needs RH for the Dedekind zeta functions of Q(zeta_k, 2^(1/k)), k squarefree
  (non-abelian Kummer fields). The cluster's GRH (Main, from sernau-alpoge-2026-grh-lean) covers Dirichlet L only.
- NEW: openai/math family 384 has a Lean proof of ERH for EVERY number field (details in reading-log.md,
  2026-12-23). That statement covers Hooley's hypothesis exactly. It is NOT imported into the toolkit (the
  toolkit has only the literature card openai-2026-erh-dedekind-zeta), and it is not an allowed ProofMesh
  import. It is on Lean 4.34.1 and needs a port to 4.36.0. I did not compile it.
- Even with ERH, Hooley's argument itself (effective Chebotarev in Kummer fields plus Brun-Titchmarsh
  tail estimates) is unformalized: a large separate project.
- What it would buy for p1055, if it all became available:
  [PROOF, given log P(l) ~ A l with A = 0.3739 from Hooley] second-kind Cunningham chains of length l from q
  need q > P(l), so l <= (1/A + o(1)) ln q, about 1.85 log2 q. That is O(log p) with an explicit constant.
  Node p1055_no_rigid_peak_chains needs o(log p) (every eps), and general multipliers rather than pure
  doublings, so this is still far short. For c2 (Erdős: p_r^(1/r) -> infinity) it gives only small gains
  over 2^r. The counting nodes are unaffected: ERH/Artin give densities over all primes, not
  primes inside the sparse set {2^a 3^b - 1}.
- [INSTINCT] Verdict unchanged: ERH makes the run/gap lemma's Artin input real in principle, but it does not
  open a route to any open p1055 node.

## Reusable bits (if someone works on side lemmas)
- rankin_smooth_count_le (LargeValuesRankinSieveKit) for X^eps sparsity of fixed-class numbers.
- The SelbergApp pattern, for any polynomial-level upper bound (e.g. S(n) << n^2/log n, true but far too weak).
- scripts/route_barriers.py, to check whether a proposed route is already logged as dead.

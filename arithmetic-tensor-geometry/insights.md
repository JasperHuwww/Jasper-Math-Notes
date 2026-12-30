# Insights: what the ERH / tensor-geometry method teaches about "better sieves", and p1055

Tags: [PROOF] / [LIT] / [INSTINCT]. Written 2026-12-23 by JasperHuwww after reading the files listed in README.md.
Companions include [the tensor argument](method.md), [synthetic arithmetic cohomology](cohomology.md) and [the sieve assessment](../goldbach-grh-circle-toolkit/sieve-assessment-p1055.md).
The node assessments below are dated research notes. See §7 for the December 27 reassessment.
For 1085, 1109 and 1157 start with the [updated transfer tests](applications.md). The earlier entries below discuss the ERH route only.

## 1. How the ERH argument uses a height bound
- [LIT] For the rational case, failure of RH would produce a single regular band with a weighted excess above log q
  throughout a range of dilations. One auxiliary tensor family must carry multiplicity at every counted prime.
  The resulting contradiction rules out that persistent excess. See [method §4](method.md) for the exact quantifiers.
- [INSTINCT] Why this escapes the sieve barriers we hit on p1055:
  * The sieve attempts here ran into limited distribution in the available moduli and growing sieve dimension.
  * Stepanov / product formula sees ALL counted primes, including huge ones, through one algebraic congruence that holds
    uniformly in p (Fermat: column Y^p - Y is divisible by p). No level of distribution enters.
  * The parity barrier does not apply: there is no sieve weight, just a height inequality. The precision is set by
    the multiplicity m and the height overhead A log q, not by the sieve dimension.

## 2. Transfer checklist for the ERH construction [INSTINCT]
1. A Frobenius-type congruence, UNIFORM over the counted primes, that lets one object vanish at all of them
   (for ERH: z^p = z mod p for every p; for curves: v(P)^Q = v(P) at every rational point).
2. A sharp main term to compare with, and an analytic mechanism that turns failure of the target into a persistent
   EXCESS (for ERH, explicit formula + Gaussian smoothing + randomized interval rounding). In this construction
   the upper bound rules out a configuration forced by failure of the target.
3. An auxiliary prime q with free digits, giving a certified "rank increase" (the nonvanishing): the lower-bound
   construction e(T) >= c0 A, built from interval geometry alone.
4. Multiplicity for free at q (m a power of q, b^m = b mod q), kept from destroying the rank increase by placing the
   tensor indices in the plane (spectral functionals that separate "available together" from "available separately").

## 3. Verdict for the open L-erdos-p1055 nodes [INSTINCT unless marked]
- Counting node micro_cf79..._2 (upper bound S(n) <= n i.o.). It is an upper bound, so this is the only node of the right
  "sign", and our heuristic S ~ 0.62n has the right kind of margin for a sharp method. But item 1 fails: the counted objects
  are pairs (a,b) with X = 2^a 3^b - 1 a balanced semiprime. That is a condition about the ABSENCE of small prime factors
  of X, which is a sifting condition, not a uniform congruence at the counted primes. There is a natural Frobenius analogue
  (if p | 2^a 3^b - 1, multiplication by g = 2^a 3^b fixes F_p), and a Vandermonde in the S-units g_i gives
  prod_{i<j} (g_j - g_i) = (2,3-part) * prod over difference vectors D of X_D^{mult(D)}. But the product formula then returns an
  identity about how often each p divides X_D (lattice-point counts ~ n^2/h_p), not about semiprimality.
  There is also no main-term identity (item 2): our 0.62n is only heuristic.
- Counting node micro_ef31..._1 (LOWER bound R(n) > n) and every class-infinitude node (micro_5fec..._2, c1): wrong sign.
  The engine produces upper bounds. Existence in a thin set would need an excess/deficit duality, which exists for
  "all primes" (explicit formula) but not for primes p with p+1 S-smooth.
- Peak chains (p1055_no_rigid_peak_chains): this would need one object vanishing at all primes of every long chain.
  Chain primes satisfy p_{s+1} | p_s + 1, a relation between DIFFERENT primes, not a congruence local to one prime. There is no
  uniform Frobenius identity and no main term (the target count is 0). [PROOF] For a second-kind Cunningham chain
  of t odd primes with p_{s+1} = 2p_s - 1 (1 <= s < t), we have p_s - 1 = 2^{s-1}(p_1 - 1), so by Fermat every p_s divides N = 2^{2^{t-1}(p_1 - 1)} - 1. This is the
  one "same integer for all primes" object, but the product formula gives only sum_s log2 p_s ~ t^2/2 + t log2 p_1 <= 2^{t-1} p_1,
  which is trivially true. [INSTINCT] Multiplicity in the ERH style would need the counted primes to be MANY (a positive
  density of a window). A chain of length t ~ log p is far too sparse for a height bound to see it.
- The crux, in one sentence: p1055 conditions are about the factorization of p+1 (equivalently, sifting p+1 by all
  primes up to p), and that is not a Frobenius condition at p. ERH and Chebotarev control Frobenius-defined sets of primes, and
  Stepanov-type upper bounds need Frobenius-type congruences. Neither touches "p+1 is S-smooth" beyond level-of-distribution
  information. This agrees with the earlier finding that ERH/Artin does not help the p1055 nodes.

## 4. Things that might still be useful (small, concrete)
- [PROOF, elementary, Lean-friendly] The Vandermonde + Fermat column trick: change column Y^j to Y^s (Y^p - Y)^k (j = kp + s),
  which is unitriangular, so p^{floor(j/p)} divides the column. This gives sum_{p<=M} sum_{j<=M} floor(j/p) log p <= C(M+1,2) log H, and hence
  $\sum_{p\le M}(\log p)/p\le\log M+O(1)$. Here is the rounding step. Choose $y_i=i$ for $0\le i\le M$, so $H=M$.
  The loss after division by $\binom{M+1}{2}$ is at most $2\vartheta(M)/(M+1)$, where $\vartheta(x)=\sum_{p\le x}\log p$.
  Each prime in $(n,2n]$ divides $\binom{2n}{n}\le4^n$. Sum the resulting bounds on dyadic intervals up to the next power of two to get $\vartheta(M)=O(M)$.
- [LIT] Stepanov's method is already used for multiplicative subgroups of F_p (Heath-Brown-Konyagin, bounds for Heilbronn-type
  sums, from my memory, not re-checked). That is the "level of distribution of 2^a 3^b mod p" side of p1055. It improves
  equidistribution for subgroups larger than ~p^{1/4}, but cannot beat the |set| = n^2 information barrier for cf79.
- [INSTINCT] The two-error principle (small archimedean error + 2^q-divisible error; a nonzero integer divisible by 2^q has size >= 2^q)
  is the classical Liouville principle made robust for tensors. For p1055 the relevant quantities are integers already, so
  the scalar version is all one gets: nothing new.

## 5. Open questions worth a future session (not started)
- Is there any natural set of primes defined by a condition on p+1 that IS Frobenius-type? Yes: "q | p+1" for a fixed q
  (p = -1 mod q, a Chebotarev condition in Q(zeta_q)). So class conditions at a BOUNDED set of primes are fine. The obstruction is
  only the "no other prime factors" part, i.e. sifting by unboundedly many primes. Could the ERH machinery give a
  Bombieri-Vinogradov-type statement beyond level 1/2 for shifted primes? The paper's Appendix A gives only short-interval
  Chebotarev under ERH (sec:short, line 11479 of the ERH .tex).
- The excess/deficit duality is what converts an upper-bound engine into a two-sided theorem. Is there an "explicit
  formula" for any of the p1055 counting functions (e.g. a Dirichlet series over X = 2^a 3^b - 1)? I know of none. [INSTINCT]

## 5b. Verdict for L-erdos-p1085 (SSW node, lattice-sphere rectangle count) [2026-12-23, second window]
- The bottleneck is Q(m) = #{e h1 x^2 + e h2 y^2 + 2 h1 h2 t^2 = 8m} in the box e, h_i ~ m^(1/3),
  x, y, t ~ m^(1/6). Expected about m^(1/2); elementary methods give m^(5/6).
- ERH (Dedekind/Hecke) does not help. It cancels characters over prime ideals in norm intervals,
  but the bottleneck needs Hecke characters at sparse POLYNOMIAL values, or roots of quadratic
  congruences. Those are spectral (DFI / Kuznetsov) problems.
- The ATG checklist fails at item 1 (no uniform Frobenius congruence: we count integer points, not
  primes) and at item 2 (no explicit formula).
- The Z-analogue of Stepanov for integer points is the determinant method (the same "one
  determinant + product formula" idea as ERH §3). It only gives dimension-growth bounds, which are
  too weak in such lopsided, sparse boxes.
- Details: ../L-erdos-p1085/node-status.md, "Session 2026-12-23 (later)".

## 5c. Verdict for the p1085 K22-free balanced node (2026-12-24)
- The finite-field example in Round 16 gives K22-free unit relations of size n^(3/2).
  It rules out a field-independent argument that also applies to that example.
  The grid model has extra joint capacity assumptions. See [the rank calculation](applications.md).
- Details: ../L-erdos-p1085/balanced-k22-node.md, Round 16.

## 6. Caveats
- The original pass covered the introductions and outlines (ERH lines 85–1480 and ATG lines 107–430).
  See the [updated scope check](README.md) for the distinction between listed Comparator conclusions and the intermediate tensor bounds.

## Update 2026-12-23 (JasperHuwww, from L-erdos-p1109 work; log row 115 there)
- openai/math added 12 manuscripts on 2026-12-12, including "Vojta's conjecture and strong Bombieri–Lang" and an abc paper.
  - lean/docs/383.md says Lean proves Vojta's truncated height inequality for bounded-degree points on smooth proper varieties with
    normal-crossings boundary. Exceptional sets are proper closed. Unrefereed; treat as LIT only.
- Downstream (unrefereed, AI-collaborated): MewBeyond/radical-large-sieve derives Zhao's power-moduli large-sieve conjecture from it,
  with the Vojta input taken as a Lean hypothesis.
- For Erdős #1109 this would give ES_N ≪ N^{2/3+ε}, matching the BR barrier. For integer theta the matching lower exponent is still conditional. See [the updated comparison](applications.md).

## 5d. Verdict for L-erdos-p1157 (BES(7,4), Brown–Erdős–Sós) [2026-12-24]
- [INSTINCT] I see no direct Dedekind ERH estimate for general BES(7,4). The [twisted-field calculation](twisted-degree.md) uses ordinary curves over a field of characteristic p.
- The distinction between the two summation variables matters.
  - Every arithmetic input in the BES work is a character sum over ONE finite field, varying the residue with p
    fixed (the "geometric aspect"). Examples:
    - Theorem C (cyclotomic hosts): Weil for Σ_t ∏χ_j(t+ρ_j) with χ_j^e = 1;
    - twisted fields: Weil/Deligne;
    - Paige loops: point counts.
  - That is RH for varieties over F_q, already a theorem.
  - ERH controls the "arithmetic aspect": Frobenius/prime ideals as p varies (e.g. e-th power residues of a FIXED
    integer over primes p ≤ x). This is the dual direction, and there is no reciprocity swap, because the residues r
    are not primes. A statement for "almost all p" would not even be the right shape: BES is per host.
- **Cyclotomic hosts of index e > √p** (12.20–12.22).
  - They need asymptotic (1+o(1)) equidistribution of joint cyclotomic classes, |{t : t+ρ_j ∈ c_jH ∀j}|, for subgroups
    |H| < √p.
  - For a fixed tuple of shifts and an expected count tending to zero, a uniform relative error o(1) is impossible by integrality. An averaged statement needs separate analysis.
  - Stepanov-type bounds (Garcia–Voloch, Heath-Brown–Konyagin; the same multiplicity idea that the ATG ERH preprint
    lifts to Z) give only UPPER bounds of size |H|^{2/3}, against an expected count |H|^M/p^{M−1} < 1.
  - The linear-forms condition's lower bounds are partly free (Cauchy–Schwarz for C₄-type blow-ups), but its upper
    bounds must be sharp to 1+o(1), and Stepanov is far from that.
- ATG checklist: item 1 fails (BES counts configurations, not primes; no uniform Frobenius congruence). Item 2 fails
  (no explicit formula).
- The real BES gaps are non-arithmetic:
  - the inverse theorem for the twisted quartic form Λ_θ with arbitrary θ;
  - a Lie model for Gowers–Long rough approximate groups;
  - Moufang commutator theory.
- Details: ../L-erdos-p1157/attack-log.md §12.20–12.22, 12.48–12.51.

## 7. What changes after volumes I–IV? (2026-12-27)

### A test for proposed intersection formulas

[PROOF, conditional on I] For disjoint effective smooth compact seams $p,q$, set
$C(p,q)=\mathcal E(p+q)-\mathcal E(p)-\mathcal E(q)$.
The double-slot length in [cohomology §3](cohomology.md) is nonnegative. Cauchy–Schwarz on the Fourier matrices also gives $|C(p,q)|\le 2\sqrt{\mathcal E(p)\mathcal E(q)}$. Combining the bounds,

$$
C(p,q)\le\min\left\{\mu(p)\nu(q)+\mu(q)\nu(p),\,
2\sqrt{\mathcal E(p)\mathcal E(q)}\right\}.
$$

The first bound uses the arithmetic realizability of the pair. The second uses just the quadratic form. A proposed analogue needs a quotient with the correct mixed difference and a way to control the two individual energies. Having a graph that happens to be a tree supplies neither.

### Fixed congruences, moving cutoffs and p1055

[LIT] [B, Frobenius cancellation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L537-L563) bounds
$\sum_v (\log q_v/q_v)a_v b(\operatorname{Frob}_v)\psi(\log(q_v/X))$
by $O_{A,K,b,\psi,\varepsilon}(X^\varepsilon)$ over good unramified places. Here $a_v$ is an abelian-variety trace and $b$ a class function on a finite quotient. The [varying-test theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L880-L932) quantifies the cost of changing the smooth window with **fixed arithmetic data**. It excludes a translate span containing a nonnegative cyclotomic power, in particular the constant function.

[PROOF, quantifier check] For fixed $d$ and $p\nmid d$, the cyclotomic label $-1\bmod d$ detects $d\mid p+1$. Its indicator on $(\mathbb Z/d)^\times$ has mean $1/\varphi(d)$. Summing all translates gives the constant one. Thus substituting the raw indicator as the trace in the varying-test theorem already fails its first hypothesis. Subtracting the mean addresses that obstruction at fixed $d$. It supplies no estimate uniform in growing $d$. Using the indicator as the weight $b$ in the first theorem retains $a_v$.

[INSTINCT] The [local orbit reduction](../L-erdos-p1055/orbit-chain-reduction-2026-12-27.md) asks for $Ks<m$ for **every** prime path of $s$ steps inside $(M,M^2)$ with $M=2^m$ and $u_{i+1}\mid u_i+1$, eventually for each fixed $K$. Two distinctions matter.

- A modulus $u_{i+1}>M$ is selected by the preceding prime. The estimate would have to survive that choice throughout the path. The [linear-cutoff construction](../L-erdos-p1055/orbit-bridge-2026-12-27.md) already shows what can survive a much shorter sieve.
- Even an exceptional set of density zero can contain one such path per scale. The [aggregate results](../L-erdos-p1055/orbit-progress-2026-12-27.md) leave a worst-case question. A smooth average of Frobenius traces does not by itself answer it.

A useful next test for any proposed seam construction is to write down the local contact at one step. The example in I detects $g'=g\phi_w$ at displacement $\log l$ in a fixed group. To use it here one would need a single compatible realization encoding the successive divisibilities and a quantitative bound that excludes even one long path. I found no such implication in the cited results. This leaves the orbit question open.

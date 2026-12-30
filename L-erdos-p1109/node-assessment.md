# L-erdos-p1109: assessment of the open node (2026-12-23, JasperHuwww main window)

Problem (Erdős–Sárközy 1987, erdosproblems #1109). f(N) is the largest A ⊆ [1,N] with every a+b (a = b allowed) squarefree.
Known: (log log N)(log N)^2 ≪ f(N) ≪ N^{11/15+o(1)} (Konyagin 2004). The question f(N) ≤ (log N)^{O(1)} is OPEN.
External partial result (itsdavis.com slicing note, unrefereed, read 2026-12-23): energy E(A) ≤ m^{3-c/loglog N} and
m ≤ N^{11/15 - c'/loglog N}. It explicitly does not claim N^{o(1)} or polylog.

## The only open node (v1): p1109_dyadic_inverse_sieve (hard, S)
Shape: ∃ k ≥ 3, ∃ T, ∀ t ≥ T, with x = t^k, for every Sidon B ⊆ [1, 2^t] with |B| = x^2 and hypotheses H2-H6, some prime p
has p^2 | a+b for some a, b ∈ B.
- H2: 2a squarefree. H3: no p ≤ x has p^2 | a+b. H4: square-image profile mod primes in (x, 16x]. H5: fibre bound mod p^2.
- H6: a large-sieve bound for sets S that B "models" through a nondegenerate quadratic mod p^2.

## [PROOF] All of H2-H6 are automatic. The node is equivalent to the open conjecture (restricted to Sidon sets).
Assume the negated conclusion: no p ≤ 2^{t+1} and a, b ∈ B with p^2 | a+b. Primes p > 2^{t+1} have p^2 > a+b, so they are also covered.
- H2, H3: immediate (special cases).
- H5: write a = r + ps and b = -r + ps' mod p^2. Then p^2 | a+b ⟺ s + s' ≡ 0 (p), so S_U ∩ (-S_V) = ∅ and |S_U| + |S_V| ≤ p.
  The cases r ≡ 0 and p = 2 are the same argument with a shifted involution.
- H4: this is exactly the verified lemma p1109_dyadic_profiles. Same statement, for EVERY B ⊆ [1,2^t] with |B| = x^2, k ≥ 3, t ≥ T(k).
- H6: in the premise, f(i)+f(j) ≡ u+v (mod p^2) with p^2 ∤ u+v.
  * In the quadratic case, the verified p1109_quadratic_occupancy gives |U mod p^2| ≤ 7p^2/8.
  * In the linear case (a = 0, p ∤ b), U+U avoids one class mod p^2, so |U mod p^2| ≤ (p^2+1)/2.
  * Then Cauchy–Schwarz gives p^2·Σ_classes n_c^2 ≥ (8/7)(31/32)^2|S|^2 ≥ (1 + 1/14)|S|^2.
  * The verified p1109_large_sieve_variance (moduli p^2 pairwise coprime, p^2 q^2 ≤ L) gives |P||S|^2/14 ≤ 514 L |S|.
  * Hence |P||S| ≤ 7196 L. (7196 = 514·14, which matches the frozen constant.)
So the node ⟺ "∃ k ≥ 3: for large t every Sidon B ⊆ [1,2^t] with |B| = t^{2k} has a non-squarefree sum".
- Node ⟹ Erdős–Sárközy polylog: by the verified p1109_extract_sidon, |A| > 2n^3 gives a Sidon B ⊆ A with |B| = n+1.
  With n+1 = t^{2k} and t = ⌈log2 N⌉, every squarefree-sum A ⊆ [1,N] has |A| ≤ 2 t^{6k} = (log N)^{O(1)}.
- Conversely, polylog ⟹ node (take 2k above the exponent).
Conclusion: the decomposition did not reduce the difficulty. The node is the 1987 open problem (up to a change of exponent).
Not claimable as a routine node. Do not dispatch below S. It should be treated as research.

## [INSTINCT] Why Sidon + local data cannot suffice
- For p ≥ x we have p^2 ≥ |B|, so "B ∩ -B = ∅ mod p^2" is satisfiable by counting. The only strong local constraints come from p ≤ x.
- Gallagher's larger sieve with moduli p^2 and ν(p^2) ≤ p^2/2 needs Σ log p/ν(p^2) > log N, but that sum converges. So it fails.
- This is the same "local information is too weak" wall as the N^{11/15} methods. A polylog bound needs a genuinely global
  (archimedean plus local) input. Compare the ERH notebook: the Stepanov-type method needs a congruence that is uniform at every
  counted prime, and "a+b squarefree" is a sifting condition, not of that type.

## Second pass 2026-12-23: further angles on p1109_dyadic_inverse_sieve (no proof found)
Notation: m = |B| = x^2 = t^{2k}, N = 2^t. "Sign condition at p" means (B mod p^2) ∩ (-B mod p^2) = ∅, i.e. p^2 ∤ a+b for all a, b.
"Occupancy at p" means |B mod p^2| ≤ (p^2-1)/2 (the residue bound of note 4933). Occupancy is strictly weaker than the sign condition.

### Angle 1. Occupancy-only methods. [PROOF] Barrier: √N.
The odd squares B = {s^2 : s odd, s^2 ≤ N} (|B| ≈ √N/2) satisfy occupancy at EVERY prime:
- mod 4 they sit in one class;
- for odd p, squares mod p^2 occupy (p^2-p)/2 + 1 ≤ (p^2-1)/2 classes.
(code/barrier.py checks p ≤ 60.) They also meet the slicing note's per-prime hypotheses for p in (P, 2P], P = 100 log 2N.
So any argument that uses only per-prime occupancy and mass caps (Erdős–Sárközy N^{3/4}, Konyagin N^{11/15}, the
slicing energy bound, and H5/H6 of this node) can never prove anything below |B| ≤ √N/2.

### Angle 2. Sign information at "most" primes. [PROOF] Barrier: N^{2^-J}/log N for each fixed J ≥ 1.
Let n = 2^J and B_J = {q^n : q prime, q ≡ 1 (mod 2n), q^n ≤ N}. By PNT in APs, |B_J| ~ N^{1/n}/ln N.
Claim: for every prime p ≢ 1 (mod 2n) and all a, b ∈ B_J (a = b allowed), p^2 ∤ a+b. In fact v_2(a+b) = 1, and p ∤ a+b for such odd p.
Proof:
- p = 2: q odd gives q^n ≡ 1 (mod 8), so a+b ≡ 2 (mod 8).
- Odd p ≢ 1 (mod 2n): first, p ∤ qq', since every q is ≡ 1 (mod 2n).
- So p | q^n + q'^n would give (q/q')^n ≡ -1, so ord_p(q/q') = 2n divides p-1. Contradiction.
B_J also satisfies occupancy at every prime (unit n-th powers mod p^2 number p(p-1)/gcd(n, p(p-1)) ≤ p(p-1)/2, plus at most the class 0).
(code/barrier.py checks J = 2 on 17 elements: every prime factor of a+b is 2 (once) or ≡ 1 mod 8.)
Consequence: a proof that uses the sign condition only at primes outside the class 1 mod 2^{J+1}, for some fixed J
(for example only at p ≡ 3 mod 4, where J = 1), is capped at N^{2^-J}/log N.
[INSTINCT, would need GRH-uniform PNT in APs] For polylog, the proof must exploit primes ≡ 1 mod 2^{J+1} with 2^J ≈ log N/(C loglog N).
That means arithmetic input that "sees" the splitting of p in Q(ζ_{2^{J+1}}), not just counting.
Note for the node: B_J violates H3 (primes ≡ 1 mod 2n below x), so this is a barrier for METHODS, not a counterexample.

### Angle 3. Structured candidates in the node regime. [PROOF for APs]
Can an arithmetic progression B = {c + Dj : j < x^2} satisfy the node? For p ≤ x with p ∤ D, the sums 2c + D s, s ∈ [0, 2x^2-2], hit every class
mod p^2 (since 2x^2-1 ≥ p^2), which violates H3. So the primorial of x divides D, giving D ≥ e^{(1+o(1))x} > 2^t (t = x^{1/k}). Impossible.
Heuristic for random B: each p ∈ (x, 16x] is violated with probability ≈ 1 - exp(-x^4/2p^2), so the node is very likely TRUE.
A counterexample would have to be highly nonlinear, yet still live inside 2^t ≪ ∏_{p≤16x} p^2 (CRT rigidity).

### Angle 4. Resultant / Stepanov multiplicity (the ERH-notebook engine). Fails. [PROOF]
Let F(X) = ∏_{a∈B}(X+a). Then Res(F(X), F(-X)) = ± ∏_{a,b∈B} (a+b). With all sums squarefree, v_p(Res) = #{(a,b) : p | a+b}.
A Stepanov-type argument needs FORCED extra p-divisibility. For two "opposite" point sets B, -B there is none:
for B ⊆ 1 + LZ, Res is coprime to L. (The superfactorial divisibility of Vandermonde products applies to B - B, not to B + B.)
Any forcing mechanism would also have to be size-sensitive, since squarefree sumsets of size ≍ (log N)^2 exist (Konyagin).

### Angle 5. Sidon / energy. No leverage. [PROOF]
p1109_extract_sidon makes Sidon free up to cubing the size. Random sets of size polylog(N) in [1,N] are Sidon w.h.p.
The slicing energy saving E ≤ m^{3-δ} is vacuous for Sidon sets (E ≈ 2m^2). So the node's Sidon hypothesis adds nothing.

### Verdict after second pass
The node is equivalent to the open polylog conjecture. Angles 1-2 show that the whole occupancy/sieve toolkit (ES, Konyagin, slicing,
H4-H6) is capped at √N. Polylog needs the sign condition at primes splitting in 2-power cyclotomic fields of growing level.
That is a genuinely new arithmetic input. No candidate mechanism was found. Not claiming.

## Third pass 2026-12-23: are the primes p ≡ 1 mod 2^{J+1} necessary? sufficient?
Notation: for a set of primes 𝒫, F_𝒫(N) = max |B|, over B ⊆ [1,N] with p^2 ∤ a+b for all a, b ∈ B (a = b allowed) and all p ∈ 𝒫.
Erdős–Sárközy is "F_{all primes}(N) ≤ (log N)^{O(1)}". C_J := {p : p ≡ 1 mod 2^{J+1}}.

### Theorem A (necessity, qualitative). [PROOF, uses only PNT in APs for a fixed modulus]
If F_𝒫(N) ≤ N^{o(1)}, in particular if it is polylog, then for every J ≥ 1, 𝒫 contains infinitely many primes of C_J.
Proof:
- Suppose 𝒫 ∩ C_J = Π is finite. Put n = 2^J and M = lcm(2n, ∏_{p∈Π} p).
- Take B = {q^n : q prime, q ≡ 1 (mod M), q ≤ N^{1/n}}. Then |B| ~ N^{1/n}/(φ(M)/n · ln N), which is ≫_{J,Π} N^{1/n}/ln N.
- Check every p ∈ 𝒫 against a+b = q^n + q'^n (q = q' allowed):
  * p = 2: v_2(a+b) = 1, since odd^n ≡ 1 (mod 8).
  * p ∈ Π: q ≡ q' ≡ 1 (mod p), so a+b ≡ 2 (mod p), so p ∤ a+b.
  * p odd, p ∉ C_J: p ∤ qq', because q ≡ 1 mod 2n forces q ∈ C_J. So p | a+b would give ord_p(q/q') = 2n | p-1. Contradiction.
- So B is admissible for 𝒫, and F_𝒫(N) ≫ N^{2^{-J}}/ln N, which contradicts N^{o(1)}. ∎

### Theorem B (necessity, quantitative). [PROOF SKETCH, uses GRH for Dirichlet L-functions (cluster Main) via the classical
ψ(X;q,a) = X/φ(q) + O(X^{1/2} log^2 X), Montgomery–Vaughan Cor. 13.8; that step is not formalized]
Fix C > 4. Let n = 2^J be the largest power of 2 with n ≤ ln N/(C lnln N), and let X = N^{1/n}, so (ln N)^C ≤ X ≤ (ln N)^{2C}.
The same B (with Π = ∅) has |B| = π(X; 2n, 1) ≥ (1 - o(1)) X/(n ln X) ≥ (ln N)^{C-1}/(3C lnln N).
B is admissible for every 𝒫 that avoids C_J.
So any proof of |B| ≤ (log N)^{C-1-ε} must use primes p ≡ 1 mod 2^{J+1} with 2^{J+1} ≍ ln N/lnln N.
In particular it must use primes p ≳ ln N/(C lnln N) in that thin class.

### Theorem C (the necessary condition is NOT sufficient). [PROOF, needs only Dirichlet's theorem]
There is a set 𝒫 that contains infinitely many primes of EVERY C_J, yet F_𝒫(N) ≫ N^{5/6} for infinitely many N.
Construction:
- Let p_1 = 2. Let p_{i+1} be the least prime > p_i^4 with p_{i+1} ∈ C_{J_i}, where (J_i) = 1,1,2,1,2,3,... lists each J infinitely often.
- Given i, take N = ⌊p_{i+1}^2/2⌋ - 1 and L = ∏_{2<p_j≤p_i} p_j ≤ p_i^{4/3}.
- Take B = {1 + 4Lj} ∩ [1,N].
Check:
- Sums are 2 + 4L s: v_2 = 1, and they are ≡ 2 mod every odd p_j ≤ p_i.
- For j > i, p_j^2 > 2N ≥ a+b.
- |B| ≥ N/(4L) - 1, and L ≤ (3N)^{1/6}. ∎
So "use infinitely many primes from each class 1 mod 2^{J+1}" is a necessary condition but not an equivalence.
The obstruction in Theorem C is DENSITY: the AP construction gives F_𝒫(N) ≥ N/(4 ∏_{p∈𝒫, 2<p≤√(2N)} p) - 1 for any 𝒫.
So 𝒫 also needs Σ_{p∈𝒫, p≤√2N} log p ≥ ln N - O(log log N).

### Sufficiency: cannot be proved here, and it is at least as hard as the conjecture. [PROOF of the "at least as hard" part]
The full condition implies the 𝒫-restricted condition, so F_all(N) ≤ F_𝒫(N) for every 𝒫. Hence ANY statement of the form
"𝒫 satisfies (necessary conditions) ⟹ F_𝒫 polylog" contains Erdős–Sárközy as the special case 𝒫 = all primes.
The tightest natural candidate is "F_{C_J}(N) ≤ (log N)^{O_J(1)} for each fixed J". That is a STRENGTHENING of the open conjecture.
I see no reduction from the full problem to the restricted one, since a ↦ a^n does not respect sums.
[INSTINCT] Heuristically it is still true: the random/greedy count for the restricted problem gives max ≈ (2^J log N)^{2+o(1)}, and
Chebotarev rules out polynomial or norm-form families whose sums avoid C_J entirely.
Exact characterization of the sufficient 𝒫: open (the case 𝒫 = all primes is the Erdős problem itself).

## Overnight 2026-12-23/24
See barriers.md (clean theorems with proofs), research-log.md (23 directions, each with outcome) and draft-note-for-planner.md
(an unposted blocker note awaiting the user's OK).

## Fourth pass 2026-12-24 (after the C4 programme and Theorem L)
Node status (read-only check): unchanged, still v1 with empty planner_guidance. No new task notes since 7337.
No new literature: arXiv 2512.01087 (van Doorn–Tao) still quotes Konyagin; arXiv 2602.23282 is unrelated (Sidon subsets).
**Where the node's own hypotheses sit.**
- H3 gives the sign condition at p ≤ x = √m only. There p² ≤ m (pigeonhole regime), but W_x = ∏_{p≤x}p² ≈ e^{2x} ≫ N = 2^t, since
  x = t^k. So H3 is already BEYOND the CRT level.
- The intended "inverse sieve" route (H3 ⇒ B is quadratic-modelled ⇒ H6 kills it) would need an inverse large sieve in a regime where
  log N = x^{1/k} exceeds every power of log x by far. Inverse large-sieve statements (Green–Harcos, Helfgott–Venkatesh, Walsh) all need
  N ≤ (modulus)^{O(1)}. [PROOF that the forward large sieve is useless here: m ≤ (N + x⁴)/π(x) with N ≫ m.]
**New checks (all reduce to known barriers).**
1. Composite square moduli in Gallagher's larger sieve. q = d², d a product of r primes from (z, 2z], ν(q) ≤ q/2^r, with weights normalised by
   C(k_max, r). The requirement is 2^r(z log z)^{−r}k^{−r} > 1, which is impossible. This is the dimension-zero wall (row 39), and Angle 1
   (odd squares, √N) already subsumes it.
2. Fourier form of the sign condition. Σ_h S(h/p²)² = p²Σ_c r(c)r(−c) = 0, hence Σ_h (Im S(h/p²))² = Σ_h (Re S(h/p²))² = (p²/2)Σ_c r(c)²
   ("odd–even energy balance at every p²"). Summed over p ≤ Q with the large sieve this gives m ≤ (N + Q⁴)/π(Q), i.e. Erdős–Sárközy's
   N^{3/4}. For polylog m, the primes where Fourier is well-spaced (p ≥ N^{1/4}) carry no expected collisions, so the θ-barrier is unavoidable.
3. C4 / Theorem L. These only move the exponent within the large-sieve family (11/15 → 8/11 → … → 2/3). The family tops out at the
   θ-barrier 2/3, far above polylog.
4. FF lesson (rows 96–97, §15). Polylog FAILS over F_q[t] via {ct + h^p}, which is squarefree because d/dt kills p-th powers. A proof over Z
   must use a statement false in F_q[t] for p-th powers. Mason–Stothers/abc excludes exactly p-th powers, but abc constrains powerful
   numbers (the wrong direction for forcing a square factor; note 7337). No usable char-0 input identified.
**Verdict.** No route to the node. It is the 1987 conjecture; every available mechanism (occupancy, larger sieve, Fourier/large sieve/SDP,
cluster counts, local-global constructions) is capped by a proven barrier (√N, dimension zero, θ ≈ N^{2/3}, or the necessity of primes
≡ 1 mod 2^{J+1}). What is provable and Lean-friendly is partial: Thm 8(a) (AP case via the verified p1109_large_sieve_variance) and Thm 9
(greedy sequence, elementary). A replan adding these as separate result nodes would turn the task's verified sublemmas into closed results.
That is planner-facing and needs user approval.

## Fifth pass 2026-12-24: Theorem Θ turns the "θ-barrier" for the node into a proved barrier (exponent 1/2)
- [PROOF] θ(G_N), θ′(G_N) ≫ (N/log N)^{1/2} (thetaLB-writeup.md, log row 193). The construction is the pruned Schur-product kernel
  ∏_p(J + S_p − H_p), which vanishes exactly on every edge.
- Consequence for the node: since node ⟺ polylog (first section), no proof of the node can factor through a bound on θ or θ′. That rules out
  level-1 SDP, Delsarte/LP, Hankel/convolution and L¹-kernel certificates, the Erdős–Sárközy large sieve, and Konyagin's BR.
  "Integrality" (separating α from θ) is now a proven necessity, not an instinct. This is the Paley-graph situation (θ = √p, conjectured
  α = polylog), where the only known gains over θ come from the polynomial (Stepanov) method. Angle 4 of the second pass showed that
  method has no analogue here.
- Also tried (log row 194): making Konyagin's LOWER bound (ln N)² lnln N → (ln N lnln N)² rigorous. It reduces to a random-sieve uniformity
  lemma for the nibble; deterministic sieves, expander mixing and the large sieve all provably fall short.
- Verdict unchanged: the node is the 1987 conjecture and is not claimable. Θ is a candidate planner note (draft post-thetaLB.md, unposted).

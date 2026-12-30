# Erdős #1102 (property Q, admissible sequences, A(x)): consolidated summary
JasperHuwww, 2026-12-23. Status: TEMPORARILY WRAPPED UP. Nothing here is posted. #1102 is not a ProofMesh task (list_work
L-erdos-p1102 is empty). Full proofs are in propertyQ.md (section names below). History is in research-log.md rows 134–173.
Tags: [PROOF] full proof in the notes · [PROOF|wit] proof modulo machine-checked nondegeneracy witnesses ·
[HEUR] heuristic with numerics · [OPEN].
Prior art: the erdosproblems #1102/#1103 forum threads (PDF exports, row 150) and van Doorn–Tao (arXiv 2512.01087v2, Acta Arith.
2026) were checked. None of the results below appears there. Zhang's Zenodo preprint concerns Thm 10 (the #1109 side, note 7323),
not these.

## 1. Setting
- A ⊆ N is admissible if for every p some class mod p² misses A. Property Q: infinitely many n with n + a squarefree for all
  a ∈ A, a < n.
- A(x) := max |A ∩ [1,x]| over admissible A (OEIS A083544).
  - vdT: √x/log x ≪ A(x) − 6x/π² ≪ x^{4/5}.
  - vdT property-Q threshold: between exp(c√(j/log j)) and exp(Cj/log j).

## 2. Results
| # | statement | tag | where |
|---|---|---|---|
| Q* | admissible A with a_j ≥ exp(C√j) infinitely often has property Q (regular variant: gap a_j^{1/2+δ}) | [PROOF] | §Theorem Q* |
| Q† | some admissible A ⊆ SF with a_j ≥ exp(c√j) for all large j fails Q | [PROOF] | §Theorem Q† |
| ⇒ | **the threshold is a_j = exp(Θ(√j)): resolved up to constants** | [PROOF] | |
| A | A(x) − 6x/π² ≪ x^{2/3} (Selberg Λ² with exact interval counts; vdT x^{4/5}) | [PROOF] | §Proposition A |
| A⁺ | **A(x) − 6x/π² ≤ (4.66 + o(1)) x^{2/3}/(log x)^{4/3}** (Rosser-type parity majorant + trivial pair count) | [PROOF] | §Theorem A⁺ |
| A′ | A(x) − 6x/π² ≫ √x/√(log x loglog x) (vdT √x/log x), by CRT covering | [PROOF] | §Proposition A′ |
| k-free | the Q threshold becomes exp(Θ(j^{1/k})); A_k(x) − x/ζ(k) ≪ x^{2/(k+1)}(log x)^{−2k/(k+1)} and ≫ x^{1/k}k′^{1−1/k}/log x | [PROOF] | remarks after A′, A⁺ |
| I | rich-point identity: A_conf = 6x/π² + Σ_{n: P_n>√x} F⁺(P_n) + O(√x), with F⁺(P) = Σ_{m|P, m>√x} μ(m) | [PROOF] | §Rich-point identity |
| IR | interval reformulation: A(x) = max_N #{j ∈ (N, N+x] : p² ∤ j ∀ p ≤ √x} | [PROOF] | §Interval reformulation |
| LH | low height: for 0 ≤ N ≤ x^{3/2} that count is 6x/π² + O(√x + N/x). So any excess ≫ √x needs CRT height ≥ x^{3/2} | [PROOF] | same |
| FF1 | F_q[T], degree-1 model (x = q³): max excess = ⌊q²/4⌋ − q/2 + O(1) ≍ x^{2/3}. **x^{2/3} is SHARP without integrality** (Mantel + the two rulings of a quadric; primes differ by units) | [PROOF] | §Function-field toy model |
| FF2/FFd | degree-d model: the θ = 1/3 overlap obeys M ≪_d x^{2/3−1/(9d)} for q ≫ d² (3-stars + linear algebra + Schwarz–Zippel) | [PROOF|wit] d ≤ 5 | §Degree-2 …, §Theorem FFd |

## 3. The upper-bound frontier (why x^{2/3}, what beating it needs)
- By A⁺'s proof, excess ≤ (6/π²)x/(D log D) + E₂(D) + E₄(D) + O(√x), with E₂(D) = #{prime pairs q < p ≤ D, pq > √x, whose
  classes meet in [1,x]}. The barrier is the trivial count E₂ ≤ π(D)²/2 at D ≈ x^{1/3}. The proper hub-insensitive quantity
  is the overlap M = Σ_n (r(n) − 1)₊ of the APs b_p + p²Z, p ∼ x^{1/3} (Conjecture K).
- [HEUR] Best response gives excess ≈ 0.57√x, flat on [8e3, 8e6]. A parameter-free Poisson partial-covering model matches it within
  3% and predicts ≍ √x/√(log x loglog x). **Conjecture A*: A′ is sharp.** Basin-hopping at θ = 1/3 gives M/L ≈ 2–2.5.
- [PROOF of reduction] Weak K (M ≤ Y^{2−δ}) follows from Lemma M (r-th moments, r ≥ 5, of an explicit configuration-free
  multiplicity map), or from Lemma P (a pointwise bound for generic triples), via 3-stars.
  - [HEUR] numerics: Lemma P's worst case over ALL Δ is 5–7 for Y ≤ 100, with Poisson or sub-Poisson tails.
- [analysis] Every route needs rarity of several SIMULTANEOUS small relations among prime squares. That is the same object as
  #1109's C4 conjecture (4-clusters), so **below x^{2/3} here is at least C4-hard**. Both problems stall at exponent 2/3.
  The FF models separate the regimes: false in degree 1 (2/3 sharp), cheap for q ≫ d², open over Z (≈ q = 2, d = log Y).
- Tools shown NOT to work: the large sieve, even Zhao's conjectured square-moduli form (gives the trivial bound); Mantel/KST
  (triangles, K_{2,t}, K_{3,3} are locally unconstrained over Z); pointwise exponential sums (Kloosterman fractions of length
  √modulus).
- Remaining engineering for a conditional theorem "weak K ⇒ x^{2/3−δ}": the bilinear two-scale version, and an exact-weight
  treatment of mixed small/big points. The A⁺ majorant is hub-sensitive (a hub of t primes costs C(t−1,2)), so the conditional
  version must use F⁺ = (r−1)₊ at big-only points.

## 4. Open questions, ranked
1. [OPEN] Weak K at θ = 1/3 over Z (⇒ A(x) − 6x/π² ≪ x^{2/3−δ}). At least C4-hard.
2. [OPEN] Conjecture A*: is A(x) − 6x/π² ≍ √x/√(log x loglog x)? Even √x^{1+o(1)} is open.
3. [OPEN] Extend the low-height theorem past N = x^{3/2} (short intervals at height x^C).
4. [OPEN] Degree-d FF model for q ≲ d² (the Z-like regime); an upper bound L^{1+1/d+o(1)}? Lower bound by the unit-difference
   coset construction q^{d+1}/(4d²).

## 5. Links to #1109 (for the translation step)
- #1102's property Q is the infinite, one-new-element version. #1109 (A + A squarefree, f(N)) asks for MANY mutually compatible
  elements. Q*/Q† settle the local threshold at (log x)²; #1109's conjectured (log N loglog N)² is the "halves up to
  u ≍ log N loglog N" analogue (propertyQ §Method comparison, insight 2).
- The 2/3 walls coincide. #1109: θ(G_N) ≈ 0.40 N^{2/3}, so the θ-barrier stops Fourier/SDP methods (note 7324). #1102: A⁺ stops
  at the pair count. Both need C4-type rarity to go further.
- Transferable techniques to test on #1109:
  (a) the Rosser parity majorant with EXACT interval counts (A⁺);
  (b) grouped CRT covering (Q†) for lower-bound constructions;
  (c) Brun with exact counts beyond the level (Q*);
  (d) the FF degree-d models as testbeds for C4.

## 6. Translation assessment to #1109 (2026-12-23, after A⁺)
What made the #1102 upper bounds work is ONE forbidden class per prime. Interval counts are then exact
(|θ_d| ≤ 1 per modulus), Selberg/Rosser majorants have tiny remainders, and only the pair count is left.
#1109 forbids HALF the classes mod p² (antipodal-freeness). A Selberg/Rosser majorant then pays ∏ω_p ≈ (p²/2)^{ω(d)} in
remainders, which is why Erdős–Sárközy and Konyagin use the large sieve and cluster counts instead.
Direct transfers therefore fail [PROOF-level reason]:
- A⁺'s majorant does not transfer, because of the remainder blow-up above.
- Fixing one a₀ ∈ A turns #1109 into a one-class problem, but that only gives density 6/π².
- Q*/Brun-with-exact-counts transfers only to the small-|A| regime. There the two-set bound |A||B| ≤ N·polylog is trivial
  (T3 is the matching construction).
What does transfer:
1. The diagnosis. In both problems exponent 2/3 is the barrier of FRACTIONAL methods (Selberg/large sieve/θ). Going below it
   needs integrality, and over Z every known route needs C4-type rarity (simultaneous small relations among prime squares).
   - In #1102 the function-field models show the truth can sit below 2/3 (FF2/FFd) while fractional methods still stop at
     2/3 there.
   - In #1109 the FF θ-barrier is proven (BR_FF ≫ N^{2/3}/n^{3/2}, row 96). So the two FF pictures agree: 2/3 is a method
     wall, not a truth wall.
2. The degree-d FF linear-algebra method (FF2) is a new tool for C4-TYPE counts in FF. It should prove an FF analogue of C4
   for q ≫ d², giving an unconditional FF Konyagin step 11/15 → 8/11 without the unrefereed BBCL large sieve. This is a toy-model
   statement only, since over F_q[t] the polylog conjecture is false (row 97).
3. Q†'s grouped-CRT idea, as a lower-bound tool for #1109 (Konyagin (log N)² loglog N vs conjectured (log N loglog N)²).
   Row 128 identified the obstruction: the needed local structure has ∏p² = N^{Θ(loglog N)}, beyond CRT exactness. Grouping
   was the cure in #1102, but in #1102 each group needed only O(1) CRT moduli per candidate. Untested for #1109.

## 7. Option 1 tested: Q†-style grouping for the #1109 LOWER bound. Verdict: does not transfer (2026-12-23)
Target: f(N) ≫ (log N loglog N)² (D′), against Konyagin / Thm 10's (log N)² loglog N.
**Where D′ comes from [heuristic, made precise].**
- Take random halves for p ≤ u. Then run a greedy in which element j avoids the j classes −A_prev mod p² for every p > u.
- The survival rate of step j is ≈ 2^{−π(u)}·exp(−j Σ_{p>u} p^{−2}). The process runs until the sieve mass
  κ = k/(u log u) reaches ≈ log N.
- With u ≈ √(k/log 2) this gives √k ≍ log N loglog N.
- Equivalently, it is the random-greedy independence number (log V)/ρ of the conflict graph ∪_{p>u} G_p, where each G_p is a
  union of complete bipartite graphs between the antipodal classes mod p².
**Where the proofs lose the loglog [PROOF-level accounting].**
- Certifying step j needs a LOWER-bound sieve with mass κ up to ≈ log N, i.e. survival N^{−c}.
- Bonferroni with exact interval counts (as in Q*) needs m ≳ e²κ terms. Its error is bounded by the number of event-sets,
  E^m, where E = #events ≥ j ≈ k.
- So m log E ≤ c log N forces κ ≤ c log N/(2e² loglog N). That is exactly one loglog short. (u ≈ log N loglog N with halves is
  then optimal, which is Konyagin / Thm 10.)
- Rosser/Selberg truncations need level z^{β_κ} with local dimension κ ≈ j/u ≈ √k at p ≈ u. That is beyond N (the sifting-limit
  obstruction of row 128).
**Why grouping cannot help.**
1. *Grouping is no better [PROOF].* Merge events into groups (super-event E_G = "n mod Q_G ∈ Bad_G"). Exact counting of an
   intersection over a set S of groups has error up to |Bad_S| = ∏_{G∈S}|Bad_G|. Here |Bad_G| ≥ (Q_G/p²)ω_p for every p ∈ G, which is
   far more than the Σ_{p∈G}ω_p fine events it replaces. So the Bonferroni error budget gets worse under grouping, never better.
   (Earlier wording "invariant" corrected.)
2. *Budget mismatch.*
   - Q† is a COVERING construction: each element needs EXACT control at one group (CRT cost log Q_G ≤ (1/4)log x) and only a mild
     one-class avoidance elsewhere (density e^{−0.45}).
   - A #1109 element must be good at ALL heavy primes (u, U] at once. Exact CRT control there costs 2 log p ≈ 2 loglog N nats per
     prime, against the density cost log(1/(1 − j/p²)) ≤ log 2. That is a loglog loss again, and the structured (CRT) version
     gives only k ≍ (log N)².
   - Product/sumset constructions A = X + Y (X ⊂ MZ, Y ⊂ M′Z) leave the primes > U uncontrolled and cap |A| at log N loglog N.
**Conclusion.** The #1109 lower-bound gap (one loglog) is the sifting-limit problem for a dimension-√k sieve beyond the level, as
recorded in row 128. Q†'s grouping works for covering and is neutral for packing. What could still work: a pseudo-random analysis of
the greedy (nibble), with equidistribution of the conflict graph's neighbourhoods. That is a different technology (R equidistributed
mod p² up to x^{θ+δ}), not CRT.
**Side observation for option 2: CORRECTED.** The coset family P_i = P + c_i, a_i = γ gives deg(a_iP_j² − a_jP_i²) = deg γ + d,
so it exists only for window exponent e ≥ d. Its dimension is e + 4, against the heuristic 3e + 3, so it dominates only at e = 0.
It is irrelevant for d ≥ 1 in the C4 range, and so are short-interval variants (dimension 3s + e + 4 with e ≥ d + s). An earlier
draft claimed FF-C4 fails at small degree. That was wrong: option 2 is still live (see §8).
**Also checked.** Ajtai–Komlós–Szemerédi / Alon–Krivelevich–Sudakov local sparsity cannot replace the pseudo-randomness. The conflict
graph's neighbourhoods have the same edge density ρ ≈ 1/(u log u) as the whole graph, so f ≈ 1/ρ and α ≳ (1/ρ)log(1/ρ) ≈
log N (loglog N)³. That is worse than Konyagin. Random greedy reaching log(V)/ρ needs R_j equidistributed mod p² for p up to N^{1/2}.
The primes p > polylog cannot be handled crudely, because survivors are only N^{c} while a union bound removes kN/(P log P).
This confirms row 128 exactly.

## 8. Option 2 lead: FF-C4 as a splitting-type (Brill–Noether) problem on P¹ [reformulation PROOF; codim claim OPEN]
Over F_q[T] the relation module L_P = {v : Σ v_i P_i² = 0} is EXACTLY the syzygy bundle of the map φ = [P_1² : … : P_4²]: P¹ → P³.
It splits as ⊕O(−λ_i) with Σλ_i = 2d, and by the Euler sequence it is the dual of the restricted tangent bundle φ*T_{P³} (up to a twist).
So 4-clusters with window e ⟺ λ1 + λ2 ≤ e (row 106's dual form, now exact).
- The expected codimension of the splitting stratum λ = (e/2, e/2, 2d − e) is h¹(End) = Σ max(0, λ_i − λ_j − 1) = 4d − 3e − 2.
- In the 4d-dimensional family of P's that gives a stratum of dimension 3e + 2, i.e. ≈ q^{3e+3} clusters with the scalar.
  **This is exactly the C4 heuristic Y³.** So FF-C4 (q → ∞, d and e fixed) ⟺ "the family φ = sq ∘ ψ meets the splitting strata in
  expected codimension". Lang–Weil then gives the count.
- [LIT, unverified] Ramella (1990): for ALL degree-D maps P¹ → Pⁿ, the strata of φ*T are irreducible of expected codimension.
  Our family is the thin subfamily sq ∘ ψ (dimension 4d vs 8d + 3). φ*T is an elementary modification of ψ*T along the 4d zeros of
  the P_i in the coordinate directions, because dσ: T → σ*T drops rank on the coordinate planes.
- Needed: Ramella-type expected codimension for this modification family. This is a concrete algebraic-geometry question.
- The ℤ analogue is the cusp count for the shapes of orthogonal lattices of the thin set (p_1², …, p_4²): Schmidt (1998) and
  Aka–Einsiedler–Shapira handle full/sphere families, not thin ones.

## 9. Option 3 (C4 over Z, direct): framing checks (2026-12-24)
- [PROOF, trivial] Thin-set dictionary. With L_x = {w ∈ Z⁴ : Σw_ix_i = 0} and D_x = diag(x_i):
  L_{sq x} = D_x⁻¹(L_x ∩ ⊕x_iZ). This is the Z-shadow of "φ*T is an elementary modification of ψ*T along the coordinate planes" (§8).
  C4 asks how often this index-≈X³ sublattice has two short vectors in the D_x⁻¹-metric.
- [analysis] Equidistribution of lattice shapes is hopeless. In normalized coordinates C4 is the cusp region λ̃1λ̃2 ≤ Y/X^{4/3}, of
  Haar mass ε³ = Y³/X⁴ (≈ X^{−5/2} at Y = √X). Ergodic results (Aka–Einsiedler–Shapira, Einsiedler–Rühr–Wirth, Aka–Musso–Wieser)
  give a small power saving for the full set or for spheres, nowhere near X^{−5/2}, and nothing for thin sets.
- [LIT] Peyre's freeness/slopes: clusters are the points of the thin set sq(P³(Q)) of abnormally LOW freeness for the
  lattice u^⊥. The known results go the other way: Sawin shows thin sets can have MANY points of HIGH freeness. No result found on the
  scarcity of low-freeness points in thin sets.
- [analysis] 2-descent view: C_{v,v'} is a 2-covering of E: y² = x(x − m12m34)(x − m13m24) (Plücker: e1 − e2 + e3 = 0, m_ij the 2×2
  minors of (v; v')). Bounded average 2-Selmer (Heath-Brown, Kane, Klagsbrun–Lemke Oliver type) does NOT help. Most pencils are
  locally soluble up to (log)^{−c} (row 110), and the issue is SMALL points (ĥ ≈ (1/3–2/3)·log|Δ|), not rank.
  The "torsion-class" soluble pencils are where products of m_ij are squares: exactly Yu's split-quadric family (row 132).

## 10. Option 2 numerics: splitting types of the syzygy module of (P_1², …, P_4²) over F_q (code/split.py, split_cp.py, excess.py)
Frequency × q^{Ramella codim}; this should be ≈ constant in q if the stratum has the expected codimension.
- d = 2, q = 5 (exact, all monic): (0,2,2) [codim 2] 0.99, (0,1,3) [codim 3] 0.49. Matches.
- d = 3, ALL monic P (sampled, q = 5 / 7): (1,2,3) 1.07 / 1.08 ✓. **(1,1,4)** [codim 4, the C4 stratum e = 2]: 2.69 / 3.65,
  i.e. codimension 3, an EXCESS component.
  explained (excess.py): the two degree-1 relations miss a variable (v_3 = v'_3 = 0) or merge two (v_1 = v_2, v'_1 = v'_2).
  This forces three of the P_i (or P_1² + P_2² and two others) to share a common quadratic factor: a NON-COPRIME artefact with no
  Z-analogue for distinct primes.
- d = 3, PAIRWISE COPRIME P (q = 5 / 7 / 11, ~10⁵ samples each): (1,2,3)×q: 1.20 / 1.14 / 1.09; (1,1,4)×q⁴: 1.54 / 1.59 / 0.98
  (12 hits at q = 11); ×q³ it decays (0.31 / 0.23 / 0.09). So **codim 4 = expected**. (0,3,3)×q⁴: 0.78 / 1.03 / 1.47 (18 hits at
  q = 11, noisy; codim 4 = expected by a direct count of twisted cubics on diagonal quadrics).
**Status of FF-C4.**
- [PROOF, standard deformation theory] LOWER bound: every nonempty component of the coprime stratum λ = (e/2, e/2, 2d − e) has
  dimension ≥ 3e + 2. This uses that the splitting stratum in a versal deformation is cut out by h¹(End) equations.
- [DATA] the upper bound (no excess components) holds at (d, e) = (3, 2) once coprimality is imposed.
- Heuristic for e = 2 and all d: the pencils with degree-1 relations ↔ determinantal quartic K3 surfaces {Q1Q4 = Q2Q3} (diagonal Q's)
  with elliptic fibration T; P ↔ sections of degree d. Pencil space has dimension 9 and NL codimension ≤ p_g = 1. So the stratum is 8-dimensional
  for every d iff the generic member has NO section with coprime coordinates (generic Jacobian rank 0 and a nontrivial covering
  class). This is plausible but unproven, and char-p supersingular members are a nuisance.
- Lesson for Z: in FF, the only excess found is the common-factor kind, which primes exclude automatically. This is consistent with
  C4 being true over Z apart from Yu's explicit families.

## 11. Theorem FF-C4(e = 2): function-field C4 holds at window e = 2, for every degree d
[PROOF modulo two standard K3 facts, marked (K1), (K2)]
**Statement.** Let p ≥ p_0, q = p^k, d ≥ 2. Then
  N_d(q) := #{pairwise coprime monic (P_1, …, P_4) ∈ F_q[T]⁴ of degree d whose syzygy module of (P_i²) has λ1 + λ2 ≤ 2} ≪_d q⁸.
Also every component of the (1,1)-stratum has dimension ≥ 8 (versal deformation). So q⁸ = q^{3e+2} is the true order whenever
the stratum is nonempty, which matches the C4 heuristic exactly. Using all pencils would give q⁹.

**Proof.**
0. *Strata.* Write v, v′ for syzygies of degree ≤ 1 (when λ1 = λ2 = 1) and m_ij = v_iv′_j − v_jv′_i (degree ≤ 2).
1. *Nondegeneracy.* If m_12 ≡ 0, the combination v′_1v − v_1v′ kills coordinates 1 and 2, leaving w_3P_3² + w_4P_4² = 0 with
   deg w ≤ 2. Coprimality gives P_3² | w_4 and P_4² | w_3, so either d ≤ 1 or w = 0. If w = 0, column 1 is proportional to every
   column, so v ∥ v′, a contradiction. A zero column similarly forces three coprime squares to have 2 relations of degree ≤ 1,
   again impossible for d ≥ 2. Hence all m_ij ≢ 0, and C: Σv_ix_i² = Σv′_ix_i² = 0 is a SMOOTH genus-1 curve over K = k(T),
   k = F̄_q. P gives a point of C(K) with all coordinates nonzero.
2. *Descent.* The even sign changes G_0 ≅ (Z/2)² act freely on C (a fixed point needs x_i = x_j = 0, which forces m_kl = 0), so they
   are translations by E[2], E = Jac C. In particular E[2] ⊆ E(K).
   C′ := C/G_0 is the double cover of the line ℓ = {Σv_iu_i = Σv′_iu_i = 0} branched at the 4 points b_i = ℓ ∩ {u_i = 0} ∈ ℓ(K).
   Each b_i has a unique, hence K-rational, preimage c_i, so C′ ≅ Jac(C′) ≅ E/E[2] ≅ E and |C′(K)| = |E(K)|.
   **If E(K) = E[2], then C′(K) = {c_1, …, c_4}, so every point of C(K) has some x_i = 0: C has NO admissible point.**
3. *Generic E(K) = E[2].* E: Y² = X(X − m12m34)(X − m13m24) (the Jacobian of y² = ∏(tv_i − v′_i)), a K3 surface with 12 I₂ fibres.
   - [DATA-checked] The map pencil ↦ (a, b) = (m12m34, m13m24) ∈ (quartics)² has differential of rank 10 = full at random points
     (exact dual-number arithmetic). So the pencil family DOMINATES the family of all full-2-torsion elliptic K3s.
   - (K1) [LIT-standard, not line-checked] The generic full-2-torsion elliptic K3 (6 moduli = 20 − 14) has ρ = 2 + 12 = 14, so
     Mordell–Weil rank 0 (Shioda–Tate), with torsion exactly E[2] (larger torsion needs a, b, a − b to be squares, etc.).
   - (K2) This persists in char p for p ≥ p_0, by spreading out the generic Mordell–Weil group.
   Hence (image of the finite-type incidence variety is constructible, and the geometric generic pencil has no admissible point) the pencils with a degree-d admissible section have PROPER closure Z_d of the 9-dimensional (monic-normalized)
   pencil space, so dim Z_d ≤ 8.
4. *Fibres finite.* Sections of a genus-1 fibration with χ ≥ 1 are rigid. χ = 0 would make every m_ij constant, i.e. λ1 = 0.
   So dim of the (1,1)-stratum ≤ 8.
5. *λ1 = 0 strata.* A constant relation means P lies on a constant diagonal quadric Q_0.
   - (0,0): P lies on a constant genus-1 curve, so P is constant. Impossible.
   - (0,1): rational elliptic surface (Q_0 ∩ pencil); pencil parameter count gives ≤ 5.
   - (0,2): parameter count 3 + 8 + 1 − 4 ≤ 8.
   Lang–Weil (or a degree bound) turns dimension ≤ 8 into ≪_d q⁸. ∎
**Data** (code/h01.c, exact for q = 3): d = 4, q = 3: 2448 coprime (1,1,6) tuples = 0.37·q⁻⁸·q¹⁶. q = 5, 7 runs pending.
**General e.** Steps 1–2 and 4 go through verbatim (C smooth genus 1, χ = e). The dimension count (pencils 4e + 1 vs. 4e when
monic-normalized; heuristic 3e + 2) needs NL codimension p_g = e − 1 for admissible sections, not just "proper". Step 3 gives only
codimension ≥ 1, i.e. q^{4e} vs. Konyagin-analogue q^{4e+1}: a saving Y^{1/e}, negligible for large e.
So **FF-C4 for e ≥ 3 ⟺ an expected-codimension Noether–Lefschetz statement for this explicit family.** That is a reduction, not a
proof. (For Cox-type results on NL loci of elliptic surfaces the codimension is ≤ p_g always; we need equality.)
**Next lever for e ≥ 3 (2-descent parametrization of the NL components) [sketch, unproven].**
A non-torsion Q ∈ E(K) with x(Q) = X/W² satisfies X = d1s², X − aW² = d2t², X − bW² = d1d2r² (d_i squarefree). So
  aW² = d1s² − d2t² and bW² = d1s² − d1d2r²,
and the (a, b) with rank ≥ 1 lie in the image of (d1, d2, s, t, r, W) under these formulas.
Naive count: 3e + 3ω + 5 + (ω + 1) − 4ω (the W² | … conditions) = 3e + 6, minus ≈ 3 symmetries, gives ≈ 3e + 3 = (4e + 2) − (e − 1).
That is exactly codimension p_g. Rigour needs independence of the 4ω divisibility conditions, which is where an excess component could hide.
For the admissible points of C one should use the polynomial point (s, w) = ([A:B], P_1P_2P_3P_4) on C′: w² = ∏ℓ_i(A, B), which has no W.

## 12. Option 3: Z-dichotomy for C4 (descent of §11 over Q) [PROOF modulo the Kubert ℤ/2×ℤ/6 degree check]
**Lemma.** Let (p_1, …, p_4) be distinct primes > √Y forming a 4-cluster, with relation pencil (v, v′), |v||v′| ≤ Y, and
m_ij = v_iv′_j − v_jv′_i.
1. All m_ij ≠ 0: m_12 = 0 gives w_3p_3² + w_4p_4² = 0 with |w| ≤ Y < p², forcing w = 0 and hence v ∥ v′. So C is smooth of genus 1 over Q.
2. The even sign changes are defined over Q and act freely, so E[2] ⊆ E(Q), with E: Y² = X(X − m12m34)(X − m13m24) up to signs.
   (Jacobian of y² = ∏(tv_i − v′_i); the leading coefficient cancels the denominators of (r_i − r_j)(r_k − r_l).)
3. C′ = C/G_0 is the double cover of the line ℓ ⊂ P³_u branched at ℓ ∩ {u_i = 0}. These are 4 RATIONAL points c_i, so C′ ≅ E over Q.
   The cluster gives Q′ = ([A:B], p1p2p3p4) ∈ C′(Q), where u = (p_i²) = A w1 + B w2 in a basis of ℓ ∩ Z⁴. Q′ ∉ {c_i}, so
   R := Q′ − c_1 ∉ E[2].
4. Mazur: either rank E(Q) ≥ 1, or E(Q)_tors ∈ {Z/2×Z/4, Z/2×Z/6, Z/2×Z/8} and R is torsion.
5. *Torsion pencils are rare.*
   - Z/2×Z/4 ⊇ Z/2×Z/8 requires a 2-torsion point in 2E(Q), i.e. (criterion x0 − e_i all squares) two of ±m12m34, ±m13m24,
     ±m14m23 are squares. #{(m12, m34) : |m| ≤ Y, product = □} ≪ Y log Y, likewise (m13, m24); then Plücker fixes m14m23 ≠ 0,
     leaving τ ≪ Y^ε choices. Total ≪ Y^{2+ε} Plücker vectors, i.e. pencils.
   - Z/2×Z/6: [a : b] lies on the image of Kubert's parameter curve under a map of degree k ≥ 2 (k = 1 would put 3-torsion on a twist of
     EVERY full-2-torsion curve). With the twist μ², the count is Σ_H H·Y/H^{k/2} ≪ Y^{2+ε}; then τ³ ≪ Y^ε pencils per (a, b).
   - Each pencil gives ≤ 16 torsion points, each giving one prime tuple up to signs.
**Conclusion.** C4(Y) = C4^{rk≥1}(Y) + O(Y^{2+ε}). The remaining clusters come from points R of infinite order with
ĥ(R) ≤ 2 log X + O(log Y), on full-2-torsion curves with |a|, |b| ≤ Y². That core equals row 110's "curves with small points".
**Correction to row 178.** It identified "torsion-class soluble pencils" with Yu's split-quadric family. That identification was
not verified, so it is withdrawn. Yu's quadratic-interpolation family (cost Y³) is a positive-rank ALGEBRAIC family (a section over
Q(t)), which is the Z-shadow of §11's geometric sections. §11 shows no such family exists GENERICALLY at e = 2 in FF.
**Literature for the Z-core (row 180).** [LIT, read the intro of arXiv 1902.08435 as data] Le Boudec: for c < 7/24, density 1 of
positive-rank curves (ordered by height) have all non-torsion points with ĥ > c log H(E). Method: geometry of numbers on
y² = w³ + Awq⁴ + Bq⁶ in boxes, plus Baier–Browning bounds for cubic congruences, plus Bhargava–Skinner.
What C4's core needs: full-2-torsion curves (a DENSITY-ZERO family, so the density statement does not apply), a POWER saving, and
c = ĥ/log H ≈ (2 log X)/(12 log Y): c ≈ 1/3 at Y = √X and ≈ 2/3 at Y = X^{1/4}. Both are beyond 7/24.
Le Boudec's 1308.0060 (complete 2-descent for full-2-torsion twists, integral points) is the closest template. Adapting it to our
(a, b) = (m12m34, m13m24) family is the most concrete Z-attack now available (not done). Expectation: the full 2-torsion gives three
square conditions (x − e_i = d_i□), i.e. much more structure than the general A, B family.
**FF d = 4 data (confirms §11).** Coprime (1,1,6) tuples, normalized by the exact pairwise-coprime density (code/cpdens.c: 0.166,
0.334, 0.451 at q = 3, 5, 7):
- frequency among coprime tuples × q⁸ = 2.42 / 2.17 / 2.20 (FLAT);
- × q⁷ = 0.81 / 0.43 / 0.31.
Samples: q = 3 exhaustive (3.99·10⁷); q = 5, 7: 1.5·10⁹ each (code/h01.c). Dimension 8 = 3e + 2, as Theorem FF-C4(e = 2) predicts.
(Raw frequencies normalized by ALL tuples look like q⁻⁷. That is an artefact of the coprime density rising with q.)

## 13. FF-C4 for e = 2f ≥ 4: tangent-space criterion, obstruction calculus, partial theorem (2026-12-24)
Setting: I = {(v, v′, P) : Σv_iP_i² = Σv′_iP_i² = 0, deg v, v′ ≤ f, P monic of degree d}. Expected dimension 6f + 6 (stratum 3e + 2, plus GL₂).
**(1) Criterion [PROOF].** dim_x I ≤ dim ker Φ_x, where
  Φ(δv, δv′, δP) = (Σδv_iP_i² + 2Σv_iP_iδP_i, Σδv′_iP_i² + 2Σv′_iP_iδP_i) ∈ V_{2d+f}².
If Φ_x is surjective, I is smooth of the expected dimension at x. Since every component has dimension ≥ expected (versal bound,
§10), **FF-C4 at (d, e) ⟸ every component of the coprime stratum contains a point where Φ is surjective.**
**(2) Obstruction calculus [PROOF].**
- coker Φ ≅ {(α, α′) functionals}. α ⊥ M_f ⟺ α ≡ Q_i/P_i² mod T^{−(2d+f+2)} for all i: a 4-CLUSTER (Q_i/P_i²) in the dual window.
- Contracting with v: (v·Q)u = ι_v(Q ∧ u) has degree ≤ 2d − 2 < 2d, so v·Q = v′·Q = 0. Hence Q = g1w1 + g2w2 ∈ W = ker(v; v′),
  which is free because gcd(m_ij) = 1 (otherwise λ1 < f).
- Writing u = A_0w1 + B_0w2 and R := g1B_0 − g2A_0: the map Q ↦ R is a bijection of the cluster space onto V_{2d−3f−2}.
  We also have A_0Q_i ≡ −Rw2_i and B_0Q_i ≡ Rw1_i (mod P_i²).
- The remaining dual condition P_i | v_iQ_i + v′_iQ′_i gives **P_i | γ_i·(v_iR + v′_iR′)**, with γ_i = gcd(w1_i, w2_i).
Under (G): γ_i coprime to P_i (i.e. W(τ) ⊄ {x_i = 0} at the roots τ of P_i),
  **corank Φ = dim{(R, R′) ∈ V_{2d−3f−2}² : P_i | v_iR + v′_iR′, i = 1..4}.**
Equivalently, there is a graph of bidegree (2d − 3f − 2, 1) through the 4d points {(τ, [−v′_i(τ) : v_i(τ)]) : P_i(τ) = 0}.
Equivalently, (K_iP_i) ∈ span_{k[T]}(v, v′) with deg K_i ≤ d − 2f − 2, which forces the CUBE syzygy **Σ K_iP_i³ = 0**.
**(3) Partial theorem [PROOF modulo (G) on each component].** If d ≤ 2f + 1 (i.e. e ≥ d − 1), then deg(v_iR + v′_iR′) ≤ 2d − 2f − 2 < d,
so v_iR + v′_iR′ = 0 for all i, hence R = R′ = 0. So Φ is surjective at every point satisfying (G), and FF-C4 holds for all
(d, e) with e ≥ d − 1 (the nontrivial range is d − 1 ≤ e < (4d − 2)/3).
Caveat: Konyagin's window is e ≈ d/3, so this regime is far from the needed one. For d = 2f + 2 + j the obstruction needs a
degree-j cube syzygy compatible with the pencil. That is a smaller problem of the same type and suggests an induction (not done).
**(4) Data (code/hits.c, phirank.py, obstr.py).**
- Φ is surjective at all sampled coprime stratum points for (d, f) = (3, 1) [30], (4, 1) [20], (5, 2) at q = 5 [20] and q = 7 [15].
- At (d, f) = (6, 2), q = 3: 12/15 surjective; the 3 deficient points (corank 1) are EXACTLY those with a 1-dimensional (R, R′) space.
  At all three, L_i = v_iR + v′_iR′ = c_i·P_i with constants c_i: the edge case d = 2f + 2 (K_i constant), matching (2).
  Parameter count for that family ≈ 10f + 18 − (10f + 10) − (≈ 5 symmetries) ≪ 6f + 2, so it looks like a small singular sublocus,
  not a component. q = 5 check: 20/20 points surjective (0 deficient, against 3/15 at q = 3), so the deficient share shrinks with q, as for a lower-dimensional sublocus. Hit rate 4.0·10⁻⁸ ≈ 1.2·(coprime density)·q⁻¹⁰, consistent with the expected codimension 10.

## 14. The "smaller problem": structure of the tangent obstruction, and FF-C4 down to e ≥ 2(d − 1)/3 (2026-12-24)
Setting: d = 2f + 2 + j, a stratum point (v, v′, P), char k ≠ 2, 3, condition (G). Obstruction data: K (deg ≤ j), (R, R′)
(deg ≤ f + 2 + 2j) with K_iP_i = Rv_i + R′v′_i =: ℓ_i(R, R′), where ℓ_i(s, t) = sv_i + tv′_i.
**(A) Structure theorem [PROOF].**
- Pairing with u = P² ∈ W: since K∘P ∈ W^⊥, we get Σ K_iP_i³ = 0. A deficient point is a SECTION OF THE DIAGONAL CUBIC-SURFACE FIBRATION
  X_K = {Σ K_i(T)x_i³ = 0} ⊂ P¹ × P³.
- Self-polarity: K∘P is the coefficient vector of the member Q_{(R:R′)} of the quadric pencil.
- Binary-cubic form: with F_K(s, t) := Σ_i ℓ_i(s, t)³/K_i², the stratum conditions Σv_iP_i² = Σv′_iP_i² = 0 say exactly
  ∇F_K(R, R′) = 0 (polarization; uses char ≠ 3).
  **So Φ is non-surjective ⟺ the binary cubic F_K over k(T) has a DOUBLE ROOT at (R : R′)**, and then P_i = ℓ_i(R, R′)/K_i.
- In char 3 the identity ∇F = 3Σ… degenerates and x³ is additive: Σc_iP_i³ = (Σc_i^{1/3}P_i)³. The q = 3 deficient points of §13
  are exactly linearly dependent P (checked: P₀ + 2P₁ + 2P₂ + P₃ = 0 etc.). That is a char-3 ARTEFACT, and explains 3/15 at q = 3
  vs. 0/20 at q = 5.
- Expected dimension of the deficient locus, counting (v, v′, K, R, R′) with divisibility, monic and the 2(2d + f + 1) stratum
  identities, is **−1 for every j**. So deficiency is not expected anywhere.
**(B) Theorem (FF-C4 for e ≥ 2(d − 1)/3) [PROOF modulo (G), char ≠ 2, 3, and the free-section bound below].**
- Sections of X_K (bidegree (j, 3), K_X = (j − 2, −1)) have −K_X·σ = d − j + 2. Free sections move in families of dimension
  h⁰(N_σ) = d − j + 2.
- Adding K (4j + 3 projective parameters) and monic normalization (−3) gives dim Def ≤ d + 3j + 2.
- Every stratum component has dimension ≥ 6f + 2 = 3d − 3j − 4 (versal bound). So if d + 3j + 2 ≤ 3d − 3j − 5, i.e. **j ≤ f − 1, i.e.
  d ≤ 3f + 1 = 1.5e + 1**, no component lies inside Def. Each component then has a surjective point and the expected dimension:
  **FF-C4 holds for all (d, e) with e ≥ 2(d − 1)/3.** This extends §13 (e ≥ d − 1); j = 0 (d = 2f + 2) is the "diagonal cubic
  surface" case.
- Degenerate K: some K_i ≡ 0 gives a relation among 3 (or 2) coprime cubes. On the Fermat-type genus-1 cubic curve over k(T) this
  forces P constant (or proportional), which is excluded.
- GAP: non-free sections (h⁰(N) > d − j + 2) could form larger families, e.g. sections inside line- or conic-swept subsurfaces of X_K.
  P on a constant line forces a constant square-syzygy (λ1 = 0), which is excluded. The general non-free case needs a Testa-type
  "expected dimension for rational curves on (fibrations of) cubic surfaces" input. Testa proves this for del Pezzo surfaces in char 0.
**(C) Why this is where the induction stops, and what would go further.**
- The obstruction lands on CUBIC-surface fibrations, which have Fano fibres and unobstructed (free) sections. There is no further
  "smaller problem"; the induction closes in ONE step.
- The loss is that (B) uses only Σ K_iP_i³ = 0 and ignores the compatibility with the pencil, which the full count (A) says costs
  everything (expected dim −1).
- Exploiting it: Def ↪ {(K, v, v′) : F_K has a repeated root} (finite fibres). That needs the codimension of the
  discriminant locus of the map (K, v, v′) ↦ F_K = Σℓ_i³/K_i² (a Waring-type map), i.e. codim ≥ 4j + 2f + 3. Not proved; the
  discriminant has degree ≈ 12f + 24j in T, so there is plenty of room if the conditions are independent.
**(D) Z-shadow (speculative, [INSTINCT]).** A 4-cluster of primes at which the C4 variety is "singular" would give a small-coefficient
cube relation Σ k_ip_i³ = 0, i.e. a prime point on a diagonal cubic surface (Heath-Brown/Browning territory), and p_ik_i = Rv_i + R′v′_i
(primes proportional to a pencil member's coefficients). This suggests the "bulk" of C4 over Z is the nonsingular (transversal) part,
where the counting problem is a pure equidistribution question.

## 15. Where the FF line leads: assessment (2026-12-24)
**Geometric meaning of the obstruction [PROOF].** Deficiency ⟺ the coefficient line ℓ_M = {sv + tv′} ⊂ P³ of the pencil MEETS its
own base curve C. (Q_v and Q_{v′} restricted to ℓ_M are q1 = ∂_sF/3 and q2 = ∂_tF/3, with F = Σ(sv_i + tv′_i)³/K_i²; a common root
⟺ disc F = 0.) The meeting point is the admissible section itself: P = (K∘)⁻¹(Rv + R′v′).
So the NL locus (pencils with a section) and the "self-polar" locus (pencils whose coefficient line meets C) are both
"pencils with a point". FF-C4 ⟺ no NL component lies inside the self-polar locus.
- Naive counts put the self-polar locus at codimension ≈ 12f + O(j) (the resultant of two binary quadrics with coefficients
  in V_{3f}) against the 6f + 2 needed. There is a lot of room, but every rigorous bound needs a positivity input.
**Attempted push beyond e ≥ 2(d − 1)/3 (FAILED as a proof).**
- Route: at the roots τ of R′, K(τ)∘P(τ) ∥ v(τ), and ρ = max deg(R, R′) = f + 2 + j + κ (κ = max deg K_i; exact by minimality of
  v, v′). Sections of X_K through ρ prescribed fibre points would give dim Def ≤ 4f + 3 FOR ALL j, i.e. FF-C4 for all (d, e).
- The step "sections through ρ points have dimension (d − κ + 2) − 2ρ" needs N_σ(−ρ) with no negative summands. The expected
  dimension is −j − 3κ ≤ 0, so this is exactly the regime where very-freeness/interpolation can fail. The prescribed points
  p_τ = v(τ)/K(τ) are also coupled to v, not general. GAP: an interpolation theorem for rational curves on diagonal-cubic-surface
  fibrations at non-general points.
**Why the FF line cannot reach #1109 itself.**
- Every FF bound here is "q → ∞ with d, e fixed" (Lang–Weil), with constants ≪_d (number and degree of components; plausibly
  exp(O(d))). Konyagin's argument in FF needs q FIXED and d → ∞ with uniformity, where C^d = X^{log C/log q} is a power loss.
- And over F_q[t] the polylog conjecture already fails (row 97). So FF-C4 is structural evidence, not an input.
**What the FF line did deliver.**
1. The C4 heuristic is exactly the versal lower bound: every component has at least the heuristic dimension, with no slack.
2. Excess can only come from (a) non-coprime configurations (irrelevant for primes), (b) char 2/3 artefacts, or (c) pencils whose
   section lies on their own coefficient line, equivalently K∘P is a pencil member, equivalently Σ K_iP_i³ = 0 (a cubic-surface relation).
3. e = 2 for all d, and e ≥ 2(d − 1)/3 (mod caveats).
**Z-translation of (c) [INSTINCT → candidate lemma].** Over Z the analogous special clusters satisfy k_ip_i = Rv_i + R′v′_i with
small k_i, hence Σ k_ip_i³ = 0: a prime point on a diagonal cubic surface with coefficients ≤ |k|. Those can be counted
(Heath-Brown: ≪ B^{4/3+ε} per surface), so they cannot dominate C4.
The rest of C4 over Z has no "tangent-space" proof mechanism. It is the small-generator count of §12, i.e. the Le Boudec route.

## 16. Option 2b: adapting Le Boudec to the Z-core of C4 (2026-12-24). Outcome: reduces to a known wall, with a sharper diagnosis
[LIT, as data] The arXiv abstract of 1308.0060 (degree-1 del Pezzo surfaces; integral points of small height on twists of a fixed
full-2-torsion curve) and the intro of 1902.08435 (§12) were read; the bodies were not line-checked.
**(a) Our curves are already the complete 2-descent coverings [PROOF].**
- Projecting C_L to (y1:y2:y3) gives the eliminant conic Q_4: m14y1² + m24y2² + m34y3² = 0 (likewise Q_1, Q_2, Q_3).
- C_L = Q_3 ×_{(y1:y2)} Q_4 is the intersection d1s² − d2t² = aq², d1s² − d3r² = bq² of Le Boudec's descent, with (d_i) fixed by L.
- So the 2-covering class of C_L is δ(R), which is generally nonzero. (Correction to a working assumption: R need not lie in 2E(Q).)
- Le Boudec's "descent then count on conics" step therefore adds nothing beyond the Plücker/conic counts already in rows 93/110:
  Σ_L Σ_{Q_4}(1 + X/|m14m24m34|^{1/3})·(Y²/|m34|) ≈ Y⁴ + XY^{10/3}, worse than Konyagin.
- The fourth coordinate is the bottleneck: given (y1, y2, y3) ∈ Q_4, the fibre needs #{z ≤ X : c z² y1⁻² mod y2² ∈ [−Y, Y]}, with
  expected size Y/X. The pair-difference bound gives only X^{1/2+ε}. That is the square-moduli short-interval problem again (rows 93(ii), 128).
**(b) Le Boudec's mechanism transplanted [PROOF of the dictionary].** Parametrise the "point" first, then the "curve" by congruences:
  C4(Y) ≤ Σ_{u ∈ [Y]³} N(u),  N(u) = #{(p, w2, w3, w4) : u2w3² ≡ u3w2², u2w4² ≡ u4w2² (mod p²)},  E N(u) ≍ 1 (up to logs).
- Equivalently (row 132, Yu): the index-p⁴ lattice Λ_p(u) ⊂ Z³ meets [−X, X]³.
- Equivalently: the root pair (ν_p, ν′_p)/p² with u2ν² ≡ u3, u2ν′² ≡ u4 (mod p²) is within 1/X of a Farey point (a/w, b/w),
  w ≤ X. That target set has measure ≈ 4/X.
- Le Boudec / Baier–Browning gain by averaging such congruence counts over the modulus. Here the modulus average is over p ~ X.
**(c) Why it stops [PROOF for (i); heuristic count for (ii)].**
- (i) Sub-unit regime. Per congruence cell the expected count is Y/X ≪ 1, e.g. r_p(s) = #{(w, u) : w²ū ≡ s (mod p²)} has mean Y/X.
  - Since r is integer-valued, Σ_s (r(s) − mean)² = Σ_s r² − |A|²/q ≥ |A|(1 − |A|/q). So the RMS deviation is
    ≥ √(mean(1 − mean)) ≫ mean, and no bound on max_s |r(s) − mean| (Fourier or otherwise) can be ≪ mean.
  - So pointwise equidistribution can never certify r ≤ 2. Third-moment (triple-collision) control has to come from averaging over
    the family, not from one modulus.
- (ii) Family-average requirement.
  - Family F = {(p, u)}, |F| ≈ XY³. The event "Λ_p(u) has a point in the X-box" has density 1/X, and we need the count ≪ Y^{4−δ}.
  - An equidistribution theorem for the lattices Λ_p(u) in SL3(Z)\SL3(R) (cusp region of measure ≈ 1/X) with error |F|^{1−η} suffices iff
    (XY³)^{1−η} < Y⁴, i.e. η > 1 − log(Y⁴)/log(XY³).
  - At Konyagin's Y = X^{1/4}: **η > 3/7**. Square-root cancellation (η = 1/2) would suffice, barely; at Y = X^{1/5} even η = 1/2 fails.
  - The test function is a cusp indicator at scale 1/X, so smoothing losses come on top. Effective Hecke/horosphere equidistribution
    (EMSS, AES) gives tiny η. Row 132's GRH analysis shows GRH does not supply such η.
**(d) Verdict.**
- Le Boudec's method lives in the regime where congruence cells are populated (his c < 7/24). Our core needs c = 1/3 (Y = √X) to 2/3
  (Y = X^{1/4}), in a density-zero family at the sub-unit scale.
- The adaptation is equivalent to near-square-root (η > 3/7) equidistribution of the congruence-lattice family {Λ_p(u)}, the same wall as
  rows 99/106/110/132/178, now with an explicit exponent target.
- The only structural extras of full 2-torsion (three 2-isogenies, a descent class fixed by L) rescale ĥ by bounded factors and do not
  change the regime.
**Status of the C4 programme.**
- FF: the geometric picture is complete (§§11–15).
- Z: C4 = rank≥1 core + O(Y^{2+ε}) (§12). The core is ⟺ an η > 3/7 equidistribution statement for Yu's lattice family. No available tool reaches it.
- Parked, with the target stated precisely.

## 17. (a) A provable gain: Konyagin's subpower factor → a log power (2026-12-24)
**Theorem L [PROOF sketch; LIT ingredients listed below].** In Konyagin's regime (Y = X^θ, θ ∈ (0, 1] fixed),
  C4(Y) ≪ Y⁴ (log X)^A  (A absolute),
hence ES_N, BR_N ≪ N^{11/15} (log N)^{A/15}, improving N^{11/15} exp(O(log N/√loglog N)) (Konyagin 2004; still the record as quoted
in van Doorn–Tao, arXiv 2512.01087). Intermediate, immediate from the literature: replacing Bombieri–Zannier's per-curve bound
B^{c/√loglog B} by Naccarato's B^{C/loglog B} (arXiv 2105.04032; Dujella 2312.03655) already gives exp(O(log N/loglog N)).
That needs their uniformity in the regime log B ≍ log H(E), which is reproved inside step 2 below.
**Idea.** Konyagin multiplies Y⁴ lines by the WORST per-line point count X^{o(1)}. The per-line count is really ≤ 16·K^{r(L)} with
r ≤ 2ω(2Δ_L), and on average over lines K^{ω} is only a log power.
**Proof sketch.**
0. *Clusters → (L, R).* A cluster gives a line L (primitive Plücker m, H(L) ≤ Y, all m_ij ≠ 0 by §12) and a multiplier g ≤ Y/H(L), with
   O(1) choices of a per (L, g, y). So C4 ≤ Σ_L (Y/H(L))·n(L), where n(L) = #prime points of C_L (height ≤ X).
   Each such point gives R ∈ E_L(Q), y² = x(x − a)(x − b) with a = m12m34, b = m13m24, a − b = −m14m23, injectively up to ×16
   (§12, step 3). Moreover h(x(R)) ≤ 2 log X + O(log Y): x(R) is a Möbius image of A/B, A, B ≪ X², coefficients Y^{O(1)}.
   With Silverman's height difference, ĥ(R) ≤ R0² := C(log X + log Y).
1. *Covering.* E(Q)/tors ⊗ R is a rank-r lattice with minimum ρ² ≥ c·log|Δ_min|/(σ⁶ log²(104613σ)) (Petsche, NYJM 2006,
   σ = Szpiro ratio). Balls give n(L) ≤ 16(1 + 2R0/ρ)^r. Full 2-descent gives r ≤ 2ω(2Δ_L), and ω(Δ_L) ≤ 1 + Σ_{ij} ω(m_ij).
2. *Good lines* G: rad(∏m_ij) ≥ Y^{1/2} and gcd(a, b) ≤ Y^{1/2}.
   - Minimalising needs u² | (a, b) (up to 2), so rad_odd(Δ_min) ≥ Y^{1/4}/2.
   - Hence σ ≤ log(16Y^{12})/log(Y^{1/4}/2) ≤ 49 and log|Δ_min| ≥ (1/4)log Y − 1.
   - So R0/ρ ≤ C(θ), and n(L) ≤ 16·K^{2ω(2Δ_L)} ≤ 16K⁴·∏_{ij} K^{2ω(m_ij)}, with K = K(θ).
3. *Averaging over G.*
   - AM–GM: ∏_{ij} f(m_ij) ≤ (1/6)Σ_{ij} f(m_ij)⁶.
   - By the S4-symmetry of the Plücker quadric, it suffices to bound Σ_L K^{12ω(m12)}.
   - #{(m13, m14, m23, m24) ∈ [−Y, Y]⁴ : c | m13m24 − m14m23} ≤ 16Y⁴τ(c)/c (det ≡ 0 mod c has ≤ c³τ(c) solutions), and m34 is then determined.
   - So Σ_{L∈G, H(L)~h} K^{12ω(m12)} ≪ h⁴ Σ_{c≤h} K^{12ω(c)}τ(c)/c ≪ h⁴(log h)^{2K^{12}}.
   - The weight Y/H(L) summed dyadically is dominated by h ≈ Y. Total ≪ Y⁴(log Y)^{2K^{12}}.
4. *Bad lines.*
   - rad(∏m_ij) < Y^{1/2} forces rad(m_ij) < Y^{1/2} for five free coordinates. #{n ≤ Y : rad n ≤ R} ≤ R·Y^ε gives ≪ Y^{5/2+ε} lines.
   - gcd(a, b) = g > Y^{1/2}: ≤ Σ_{g>√Y} (Y²τ(g)/g)²·Y^ε ≪ Y^{7/2+ε} lines (m14m23 = b − a fixes (m14, m23) up to Y^ε).
   - On every line n(L) ≤ exp(C log X/loglog X). Steps 0–1 apply with log B ≍ log X, plus Naccarato's conductor–rank lemma
     (log 𝒩 ≥ (r/3)log(r/3) ⇒ σ ≤ 3 log|Δ|/(r log(r/3))) and his optimisation over r.
   - Bad lines contribute ≪ Y^{7/2+ε}X^{o(1)} = o(Y⁴), and the weight Y/H(L) is harmless (same dyadic sum).
5. *Bookkeeping (row 93).* C4 ≤ π(X)/2 at Y = (X/(log X)^A)^{1/4}, so Z ≤ N/X + X^{11/4}(log X)^{A/4}. Optimising gives
   N^{11/15}(log N)^{A/15}.
**Ingredients to line-check before any posting:**
- Petsche's exact constant and form (ĥ ≥ log|N Δ|/(10^{15} d³ σ⁶ log²(104613 d σ))), from memory;
- Silverman's height difference;
- §12 step 3 height claim for x(R);
- Konyagin's reduction from clusters to (L, g, y) with O(1) multiplicity;
- the Plücker tuple count with the Y/H(L) weight.
**What it is and isn't.** A refinement of the error factor only; the exponent 11/15 is untouched, and A is huge (~K^{12}). It shows that the
X^{o(1)} loss in Konyagin is an artefact of worst-case per-curve bounds. The same averaging applies to our two-set T1 (N^{22/15}) and to
KF3-type k-free bounds.

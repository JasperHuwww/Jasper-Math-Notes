> SUPERSEDED by draft-note-special-classes.md (kept for reference).

# DRAFT (not posted): BES(7,4) for cyclotomic orthomorphism hosts, via relative removal

Tag: [PROOF mod LIT + small exact computer check]. Details: attack-log.md §12.19–12.22.

**Theorem C.** There is an absolute c₀ > 0 (any c₀ < 1/192) with the following property. For every δ > 0 and every prime
p ≥ p₀(δ), let:
- H ≤ F_p^* be a subgroup of index e ≤ p^{c₀}, with cosets C_1..C_e;
- θ(t) = a_i t on C_i be an orthomorphism;
- P ⊆ L_θ = {(x, y, x+θ(y−x))} with |P| ≥ δp².
Then P contains 4 cells on ≤ 7 points.

These hosts are neither group isotopes nor typical Latin squares, so neither NST/Solymosi nor the random-host theorem
applies. For bounded e the result is a pigeonhole argument plus Solymosi. The content is the growing-e range.

**Proof sketch.**
1. P is (δ/2)-dense relative to one region R_i = {y−x ∈ C_i}. There L_θ is an affine ℤ_p-table, and
   R_i = {αr+βc ∈ C_i} in isotopic coordinates.
2. The weight ν = e·1_{C_i} is a sum of e multiplicative characters. By Weil, any product of M pairwise
   non-proportional linear forms of ν averages to 1 + O(e^M M p^{−1/2}). This is the Conlon–Fox–Zhao linear-forms
   condition (Def. 2.8 of arXiv 1305.5440).
3. Relative triangle removal (CFZ Thm 2.12) gives ≥ c(δ)p³/e³ suns, i.e. (6,3)-triangles.
4. Encode suns as K₄⁽³⁾'s with vertex forms
   - E1 = (−r−c−s, −r−c−2s, −r−2c−s, −r−2c), or
   - E2 = (−r−c+s, −r−2c+s, 2r+c−s, 2r+2c−s).
   - Suns are edge-disjoint trivial K₄'s.
   - Every K₄ off O(1) hyperplanes contains a (≤7,4).
   - Every cell weight depends on all 3 variables of its edge, except for slopes a ∈ {2,3,4,5,−1,−½} (E1) or
     {⅓,½,⅔} (E2). These sets are disjoint, so the linear-forms condition holds for the 2-blow-up.
   - Checked exactly over ℚ, plus 200/200 random K₄'s over F_{1000003} (code/exc.py, supchk.py, numchk.py).
5. Relative K₄⁽³⁾ removal then forces ≫ p⁴/e¹² K₄'s. Without a (7,4) there are only O(p³), a contradiction.

**Same proof, more generally.** Any host that agrees with a group-isotope table on a region {λ ∈ S}, where 1_S
satisfies the M-form condition, and in which P is relatively dense.

**Limits.**
- e ≥ √p is open. The Weil step fails, and the needed equidistribution of joint cyclotomic classes is a hard open
  question.
- Data on coset-invariant subsets (§12.22) shows no structure there; the density decays like p^{−1/3}.
- Says nothing about general hosts or the node itself.

**Credit/novelty.** Not found on arXiv (abstract search). Relies on Conlon–Fox–Zhao (GAFA 2015) and Weil.

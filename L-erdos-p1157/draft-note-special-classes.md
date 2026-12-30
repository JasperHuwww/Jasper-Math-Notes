# POSTED as note 7350 (2026-12-23, condensed): new special classes for BES(k+3,k) (one squashed note)

Supersedes draft-note-theorem-C.md and draft-note-theorems-G-M.md. Details are in attack-log.md §12.19–12.32.
Tag: [PROOF mod LIT] unless marked otherwise. None of this settles the node. It maps where BES(7,4) is now known.

**1. Theorem G: group-embeddable P, any group, all k.**
- Statement: P is κ-dense and α(x)β(y) = γ(z) holds on all cells for some group G (infinite or non-abelian allowed),
  with α, β, γ injective. Then P has k cells on ≤ min(k+3, 8√k) points.
- Proof route: Gowers–Long Lemma A.4 (discrete metric), then Tao's Thm 4.6 (approximate group), then
  Breuillard–Green–Tao Thm 2.10 (coset nilprogression in normal form).
- From there, either Pyber gives an abelian subgroup, or local properness gives a long progression. Averaging over
  coset pairs then puts P densely inside a finite abelian Cayley table, and NST finishes.
- This is the b = ∞ case of the Gowers–Long programme.

**2. Theorem T: homogeneous hosts.**
- Statement: if Atp(L) is transitive on cells and L has a group-isotopic sub-table of order ≥ m₀(κ,k), then
  every κ-dense S ⊆ L contains such a configuration.
- Proof: average S over the autotopic images of the sub-table, then apply NST (three lines).
- Cell-transitive squares are exactly the isotopes of G-loops (Krotov–Potapov).
- Corollaries:
  - every Moufang or CC loop with a subgroup of order → ∞;
  - Paige loops M(q), which contain PSL(2,q). So with NST, all finite simple Moufang loops are covered;
  - all finite commutative Moufang loops, and hence **every Hall triple system** (line version). This needs: every
    CML of order 3^M has an associative subloop of order 3^{f(M)} with f → ∞. Proof: centre induction plus greedy
    isotropic subspaces in class 2, and the lower central series for large class.
    - Caveat: the large-class step uses [γ_i, γ_j, γ_l] ⊆ γ_{i+j+l−1}, recalled from Bruck and not yet verified.
      The other CML facts are verified from Sandu 0804.3958 §1.
  - left-invariant diagonally cyclic squares over Heisenberg groups with automorphism-induced θ (these are
    cell-transitive).

**3. Theorem C: cyclotomic diagonally cyclic hosts.**
- Statement: L(x,y) = x + θ(y−x) on Z_p, with θ(t) = a_i t on the cosets of a subgroup H ≤ F_p^* of index
  e ≤ p^{c₀} (any c₀ < 1/192). Every δ-dense P ⊆ L contains 4 cells on ≤ 7 points.
- Proof: Weil gives the Conlon–Fox–Zhao linear-forms condition. Then relative triangle removal, then two
  K₄⁽³⁾ encodings with disjoint exceptional slope sets (checked exactly), then relative K₄ removal.
- These hosts are neither group isotopes nor typical squares. e ≥ √p is open.

**4. Theorem DC-R: invariant subsets of almost every diagonally cyclic host.**
- Statement: for almost every orthomorphism θ of Z_n (n odd), every diagonal-invariant κ-dense subset of L_θ
  contains a (7,4).
- Proof: K⁽³⁾(2,2,3) Hölder supersaturation in the cube, then containers on Z_n² (τ = n^{−4/3}, so e^{o(n)}
  containers), then the Eberhard–Manners–Mrazović count #orth ≈ e^{−1/2} n!²/n^{n−1}. Containers make the
  failure probability e^{−Cn} for any C, which beats the e^{−n} rarity of orthomorphisms.
- Limit: non-invariant subsets need container entropy n^{5/3}, which is far above n log n. Invariant S alone
  already show that failure probabilities cannot be pushed below e^{−Θ(n)}.

**Structural remark (octahedral exponent).**
- Paige loops have #octahedra ≍ n^{4+3/7}, whereas random and generic diagonally cyclic squares have n⁴.
- So Gowers–Long's "violation-rich" side contains BES hosts whose only group structure is pieces of size n^{3/7}.
  Any proof of that side must detect group structure at polynomially small scales.

**Novelty.** arXiv abstract searches (2026-12-23) found nothing on these classes. All ingredients are standard and
cited.

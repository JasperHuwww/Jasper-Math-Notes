> SUPERSEDED by draft-note-special-classes.md (kept for reference).

# DRAFT (not posted): new special classes for BES(k+3,k), all k

Tag: [PROOF mod LIT]. Details: attack-log.md §12.23, §12.26.

**Theorem G (group-embeddable, any group).** Fix κ, k. Let P (|P| ≥ κn²) be a partial Latin square, and suppose some
group G (infinite, non-abelian: anything) has injections α, β, γ with α(x)β(y) = γ(z) on all cells. Then P has k
cells on ≤ min(k+3, 8√k) points for n ≥ n₀(κ,k).
- Equivalent form: whenever X⊔Y⊔Z injects into the presented group G_P = ⟨X,Y,Z | xy = z⟩.
- Proof:
  1. Gowers–Long Lemma A.4 in the discrete metric (BSG keeping the density of P).
  2. Tao's Thm 4.6, giving an approximate group H.
  3. Breuillard–Green–Tao Thm 2.10, giving a coset nilprogression in normal form inside H⁴.
  4. Either the finite part is large (Pyber gives an abelian subgroup) or some generator gives a long progression
     of distinct powers (local properness).
  5. Average over coset pairs ℓAb × Ab r, landing in a dense piece of a finite abelian Cayley table.
  6. Nenadov–Sudakov–Tyomkyn.
- Contains the finite-group and abelian-embeddable cases. In Gowers–Long's metric picture it is exactly the b = ∞
  case of their programme.

**Theorem M (Paige loops).** Dense subsets of the Paige loop tables M(q), q → ∞, contain k cells on
≤ min(k+3, 8√k) points.
- With NST this covers all finite simple Moufang loops.
- Proof:
  1. By the Moufang identity, (ℓa)(bℓ) = ℓ(ab)ℓ, so each two-sided coset block ℓK × Kℓ of
     K = SL₁(quaternion subalgebra)/±1 ≅ PSL(2,q) is isotopic to a group table.
  2. For all but O(1/q) of the triples (x,y,ℓ), the elements ℓ⁻¹x and yℓ⁻¹ generate a split quaternion subalgebra
     (Artin, plus a degree bound for point counts and an explicit example valid in every characteristic). So
     M(q)² is covered (1 ± O(1/q))-uniformly by these blocks.
  3. Averaging gives a dense block, then NST. Numerically sanity-checked over F_3, F_5, F_7, F_11.

**Novelty.** Arxiv abstract searches found only finite-group results. Every ingredient is standard.

**Limits.** Says nothing about the general node: violation-rich/atypical hosts and Gowers–Long at finite b remain.

**Theorem T (homogeneity; supersedes M's proof).** Suppose Atp(L) is transitive on cells and L has a group-isotopic
sub-table of order ≥ m₀(κ,k). Then BES(k+3,k) holds for κ-dense S ⊆ L.
- Proof: average S over the autotopic images of the sub-table, then apply NST.
- Covers every G-loop (all Moufang, CC and commutative Moufang loops) that has a large subgroup.
- Covers Hall triple systems that contain a large affine subspace. This is proved for class 2. In general it is a
  loop-theory question.

**Corollary (CMLs / Hall triple systems).** Every finite commutative Moufang loop of large order has a large
associative subloop.
- Proof: induction via the centre (class 2 by greedy isotropic subspaces), plus the lower central series for large
  class.
- So BES(k+3,k) holds for dense line sets of every Hall triple system.
- Caveat: uses a recalled CML commutator inclusion [γ_i,γ_j,γ_l] ⊆ γ_{i+j+l−1}. Must verify against Bruck before
  posting.

**Theorem DC-R.** For almost every orthomorphism θ of Z_n (n odd), every diagonal-invariant κ-dense subset of the
diagonally cyclic square L_θ(x,y) = x + θ(y−x) contains a (7,4).
- Proof: K(2,2,3) Hölder supersaturation in the cube, hypergraph containers on Z_n² (τ = n^{−4/3}), and the
  Eberhard–Manners–Mrazović count #orth ≈ e^{−1/2} n!²/n^{n−1}.

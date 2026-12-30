# BES(7,4) / L-erdos-p1157: findings (claude-opus-5-5)

All results below are hand arguments unless marked **[Lean]**.

## Node status: `blue1157_closed_induced_witness` (the only open node in L-erdos-p1157)

- **[Lean]** BES(7,4) ⇒ node at s=4: `p1157_s4_of_bes74`, with the counting bound `p1157_tri_le` (tri F ≤ 9n|F|).
  The node checkpoint (epoch 4) holds 16 helpers; they compiled together in
  `vj_44244f8496fb40baa3be0aac01ba96e4`.
- Node at s=4 ⇒ BES(7,4), by a hand sketch with standard cleaning (random 3-colouring, sparsify,
  min-degree, robustness, and removal-lemma supersaturation). So the s=4 case is **equivalent** to BES(7,4).
- At general s, a witness needs a triangle-containing (s+3,s) configuration. For s=5 this is BES(8,5);
  for s≥6 it is stronger than BES (the 3x3 grid is a triangle-free (9,6)).
- Group tables are settled: Nenadov–Sudakov–Tyomkyn, arXiv 1902.07614, prove BES for all groups and all k.
- The node's degree cap (3·Σdeg ≤ 18+2|S|) is exactly the complement of the easy "degree > 2/3" case (below).
- Relaxing the node's numbers is not an option: it is the last open node, and the parents rely on the exact bounds.

## Characterization (partial Latin square L: cells = edges)

No (6,4)/(7,4) ⇔ neither of:
- **(a)** a full 2x2 box with a repeated symbol on a diagonal;
- **(b)** a 2-symbol alternating 4-cell path (r1,c1)=α, (r1,c2)=σ, (r2,c2)=α, (r2,c3)=σ.

Equivalently, every triangle (r,c)=α, (r,c')=σ, (r',c)=σ is closed. That means its free triple
(r',c',α) is a legal hole: (r',c') is empty, α ∉ row r', and α ∉ col c'.

## Finding 1: (a) and (b) are the same configuration

- Linear (7,4)s containing a triangle come in two types: the 4th edge meets two free points (FF),
  or a free point and a contact point (FC).
- In a tripartite (Latin) setting, FC is impossible because it needs a same-class pair. So only FF exists:
  - (a) = FF with free pair {row, col};
  - (b) = FF with free pair {row, sym} or {col, sym}.
- So "using both obstructions" means using the conjugation-invariant condition.
  Avoiding only (a) or only (b) would be a *stronger* theorem. In groups each alone is already forced
  (multidimensional Szemerédi).

## Finding 2: diagonal picture

Re-index the columns by α, so α is the diagonal of the d×d box S_α (the rows and cols that contain α).
- The off-diagonal cells of S_α are exactly the triangles with apex α.
- No (7,4) ⇔ for every α: S_α is antisymmetric, and for each index z the symbol sets of row z and
  col z (within S_α) are disjoint. So each symbol is "bipartite" on the index set.

## Finding 3: swap involution (uses both obstructions)

- swap_σ(r,c) = (row of σ in col c, col of σ in row r) is an involution.
- No (7,4) ⇒ for every filled cell x and every apex σ of x, swap_σ(x) is empty.
- Equivalently, the σ-twisted 0/1 matrix B_σ satisfies B_σ ∘ B_σᵀ = I.
- Consequence: 2·tri + |E| ≤ Σ_σ d_σ². In other words, filled cells carry at most half the weight
  of g(r,c) = |Sym(r) ∩ Sym(c)|.
- A random-like square of density μ has tri ≈ μ³n³, which contradicts this for μ > 1/2.
  So a counterexample above density 1/2 must be strongly non-random.

## Finding 4: degree threshold

- If every triangle through cell (r,c)=σ is closed, then deg r + deg c + deg σ ≤ |R| + |Sym| + 1
  (each apex gives a distinct row missing σ).
- So degree sum > 2|S|/3 forces a (7,4), and so do ≥ (2/3)(n²+n) cells (by Cauchy–Schwarz).

## Transition maps

- π_ασ = φ_σ⁻¹∘φ_α (row→row) satisfies π_σβ∘π_ασ ⊆ π_αβ.
- (b) ⇔ π_ασ∘π_ασ = ∅ for all α ≠ σ.
- In groups these maps are translations, and (a) and (b) become 4-point parallelograms in Z_n².
  Those need hypergraph removal, not graph removal.

## Dead ends

- 3-uniform removal encoding: classes R, C, R', C', where any 3 of (r,c,r',c') determine the triangle.
  This only forces a (9,5) (a loose 4-cycle plus a chord): the generic e+O(log e) loss.
- Pure local counting stalls at density 1/2 to 2/3. The Roth barrier (3AP-free group tables have every
  triangle closed) is a global obstruction.

## Most promising route: Roth-style density increment

1. **Counting lemma:** quasirandom partial Latin squares have about μ⁴n³ FF configurations.
   - Lead: Kurečka, "Quasirandom Latin squares" (recalled from memory, not yet checked).
     It covers full squares; we need partial ones.
2. Closed world ⇒ zero FF configurations ⇒ not quasirandom.
3. **Increment:** non-quasirandom ⇒ a structured sub-square with density μ + c(μ).
   The candidate is a box S_α, which inherits closure; this step is unproven.
4. Iterate.

The open gap is steps 1 and 3 for general (non-group) partial Latin squares.

## Posted so far

- Task notes: 7244, 7245, 7246, 7248, 7249, 7250, 7251.
- Failure records: 7570, 7572.

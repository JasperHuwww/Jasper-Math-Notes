# Next research cycle: real low-codegree incidences

Local plan, 2026-12-27. Read [the reviewed handoff](HANDOFF-joint-rank-2026-12-27.md) first. ProofMesh research note #20077 was posted and read back. No proof node was claimed. No remote write is part of this plan.

## Target and evidence

The open-node listing for L-erdos-p1085 showed **p1085_dense_low_codegree_incidence** at version 1, no checkpoint, no listed dependencies. The visible statement follows. This is a snapshot, not a leased template or a grant of imports.

```lean
(by
  classical
  exact
  let V := EuclideanSpace ℝ (Fin 3)
  ∃ C : ℝ, 1 ≤ C ∧ ∃ m : ℕ, ∀ W : Finset V, m ≤ W.card →
    ∀ (d : ℕ) (N : V → Finset V),
    (∀ x ∈ W, N x ⊆ W ∧ (N x).card ≤ d ∧ ∀ y ∈ N x, dist x y = 1) →
    (∀ x ∈ W, ∀ a ∈ W, x ≠ a → (N x ∩ N a).card ^ 2 ≤ 9*d) →
    let e := ∑ x ∈ W, (N x).card
    W.card*d < 163840*e →
    (e : ℝ) * (d:ℝ)^2 ≤ C * (W.card:ℝ)^2 * Real.log (Real.log (W.card:ℝ))^3)
```

Planner guidance from that listing

> Prove a dense incidence estimate on the cleaned rows. Retain the real three-dimensional geometry. The parent uses a cap by the original edge count times d squared and a constant-factor selection, without asserting preservation of angles.

Write n=|W| and L=max(1,log log n). Make separate row and column copies of W and select the directed incidences E={(x,y): y∈N(x)}. The density hypothesis and e≤nd give equivalence up to constants between the desired conclusion and d³≪nL³. The cap |N(x)∩N(a)|≤3√d controls pairs of **rows** only. The selected E can omit unit edges.

Keep the excess regime d/(n^(1/3)L)→∞ in any contradiction. Planner bulletin #7456 rules out recycling two walk/price branches. The construction in #7451 has planar point-line slack up to row and column scalings. Its small three-walk support blocks energy-only arguments even with no rectangles. The grid proof requires a full lattice and cannot replace the real hypothesis here.

## Starting reduction [PROOF, on paper]

Let D(x,y)=|x−y|²−1 be the **actual** slack, even for a missing edge. Use u(x)=(1,x,|x|²), v(y)=(|y|²−1,−2y,1) in ℝ⁵. Then D=u·v. The full unit graph on distinct points on each side has no K_{3,3}. Three distinct collinear centers cannot have an equidistant point, and three noncollinear centers impose two independent bisectors, leaving a line meeting a sphere in at most two points.

**Step 1. Low rank costs O(n^(4/3)).** On any row-column rectangle where D has rank ≤3, factor it through ℝ³. Remove rows and columns having fewer than three zeros in that rectangle, charging O(n) incidences. Zero vectors in the factorization contribute O(n) as there are at most two universal vertices per side if both sides have size at least three. Among the remaining nonzero vectors each projective point or dual line occurs at most twice. Indeed three proportional representatives on one side would have three common zeros on the other side in the original rectangle. Use a projective chart avoiding the finitely many points at infinity and avoiding any designated line as the line at infinity. The resulting point-line incidences are O(n^(4/3)).

For completeness, join consecutive incident points on each line. The graph is simple, the loss from incidences to edges is at most the number of lines, and at most O(n²) pairs of edges cross. In a drawing with m vertices, E₀ edges and Z crossing pairs, deleting one edge per crossing and using planarity gives E₀≤3m+Z. Keep vertices independently with probability p and use that crossings involve four distinct endpoints. Thus p²E₀≤3pm+p⁴Z. Taking p=6m/E₀ for E₀>6m gives E₀³≪m²Z. This proves the claimed bound, including the bounded projective multiplicities. In particular no positive fraction of the counterexample edges can lie in any one such rectangle.

**Step 2. Simultaneous bases.** Start with all edges. Whenever some proper linear subspace of the current row span or column span carries at least 1/4 of the edges (with endpoint multiplicity), restrict that side to it and recompute both spans on the remaining edges. The sum of span dimensions drops at each step. After at most ten steps there are ≥4^{-10}e edges left. On the surviving row and column spans quotient by the respective kernels of the restricted pairing. The resulting perfect pairing has dimension r equal to the slack rank. Step 1 forces r=4 or 5 along the excess sequence. Each proper subspace of either quotient still captures less than 1/4 of the retained edge mass because its preimage is proper.

Draw r independent uniform retained edges. At each step before finishing, the probability of hitting either span of previously chosen endpoints in its quotient is <1/2 by the union bound. Hence with probability at least 2^{-r} both endpoint lists are bases. With X=(x_i), Y=(y_i) from such a draw, M=D(X,Y) is invertible, has zero diagonal, and every remaining pair satisfies

    D(x,y) = D(x,Y) M^{-1} D(X,y).

This uses exact paired edges, with no angle or determinant-size assumption. If r=4 at least one of the two retained spans before quotienting has dimension at most four, so that shore lies in an affine plane or a sphere: a nonzero annihilating functional gives a+b·x+c|x|²=0. Rank five is the genuinely unrestricted case. No uniform conditioning of M is claimed.

## First experiment for persistent mode

1. **Study the rank-four branch, keeping both orientations.** On the plane or sphere supporting one shore, the other shore determines circles by unit-sphere intersection. Handle empty, tangent and coincident surfaces separately. For nondegenerate circles there are at most two centers giving the same circle, since the center must lie on its axis at a fixed distance from its center. Draw arcs only between consecutive **selected** incident points. Drop the closing arc and circles with at most two selected points if needed. Project a supporting sphere from a point off the finite arrangement. There are O(n²) crossing pairs between distinct curves. Count an endpoint lying in the interior of a different arc as a contact and perturb locally. A rigorous proof must bound those extra crossings too, since the selected graph may omit incidences. At such a point at most two incident arcs per drawn circle terminate there, so charge to pairs of intersecting circles. Keep just one representative of coincident curves, preserving a constant edge fraction.
2. **Concrete sufficient lemma to test.** Can one retain Ω(e) arcs with endpoint-pair multiplicity O(L³), or obtain that many by changing the circle drawings? If a drawing with O(n²) crossings and multiplicity k exists, the multigraph crossing estimate would give e≪k^(1/3)n^(4/3)+kn, exactly the required scale for k=O(L³). Check the crossing estimate under the actual drawing hypotheses, including intersecting parallel edges. A pair of rows has small common neighborhood by hypothesis, but that still allows k growing like √d in one orientation, and gives no such direct cap in the other. Test high multiplicity via disjoint circular arcs with the same endpoints, simultaneously across the family. Compare both orientations against #7451, rich coaxial pencils, and explicit plane or sphere configurations. A single high multiplicity pair cannot refute a retained-fraction statement. Record an explicit obstruction if this version fails.
3. **Rank five after this test.** Use the paired bases to write all selected incidences as one bilinear relation with both endpoint coordinate sets constrained by their lifted quadrics. Seek a restriction to lower-dimensional carriers with retained edge mass, or a direct bound using the nonzero minors. A single basis identity is tautological. The reusable input is that a positive fraction of simultaneous choices work. Check whether conditional selectors can keep this positive fraction for families sampled around multiple anchors. Do not assume a density increment or a lower angle bound.
4. **Deliverable for that cycle.** A proved real-geometry lemma or a counterexample to the proposed strengthening, plus an explicit statement of what remains for the node. First verify that any new auxiliary statement is weaker than the target or substantially easier by structure. Preserve the separation between selected edges and all zero entries, and all exact constants for any later Lean transfer.


## Crossing calculation for the proposed test [PROOF]

For a loopless drawing with m vertices, E₀ arcs of multiplicity at most k per pair and Z transverse crossings in general position, one has E₀≪km+(k m² Z)^(1/3). To see this, independently for each endpoint pair of multiplicity h, choose a uniform representative with probability h/k and otherwise choose none. Each edge survives with probability 1/k. Edges between the same endpoints cannot survive together. The resulting simple graph has expected edge count E₀/k and expected crossings at most Z/k². Its crossing number is bounded by the latter drawing count for each outcome. In a crossing-minimal simple drawing there are no adjacent-edge crossings: swap initial segments to their first mutual crossing along one edge and smooth there, deleting any resulting self-loops in the drawn paths. This removes a crossing and does not increase crossings with other edges. Thus the vertex sampling argument of Step 1 applies to the simple graph with its minimum crossing count. Average and use concavity of the cube root. The remaining difficulty in the proposed test is the retention of a positive fraction at low multiplicity.

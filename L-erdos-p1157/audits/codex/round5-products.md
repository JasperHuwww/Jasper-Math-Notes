# Round 5. Counting, squaring and lifting

I reviewed [triangle products](../../ramsey/triangle-products.md), §§1–5 and 8, including (4), (5), (7) and (8). This covers the two-factor count for six or more edges, the equivalences at four and five, and the four-block fixed-palette identity. I give an independent count and quantitative estimates below. These are local hand checks. The palette and density equivalences have different quantifiers.

## 1. Exact counts and a quantitative transfer

Use the six ordered axis conventions of the source. Work with a partial Latin table \(A\) of order \(m\), \(a\) occupied cells, \(I\) intercalates and \(N_h\) unordered sets of \(h\) distinct edges spanning at most \(h+3\) points. Fix two ordered rows \(x,u\). On columns put the partial injection \(j\mapsto j'\) when \(A(u,j)=A(x,j')\) and \(A(x,j)\) is also present. The Latin property gives injectivity. The statistic \(D\) counts arrows whose end is also present in row \(u\). The statistic \(H\) counts composable arrow pairs. The statistic \(C\) counts returning arrow pairs. Loops require \(u=x\), in which case every available column gives one loop. Thus \(C=a+4I\).

**Additional identity.** The exact four-count, in the same weight used for Steiner lifts, is

\[
 W_4(A):=N_4(A)+5I(A)=\frac14\sum_{\pi\in S_3}(D_\pi(A)-a).
\]

In fact, if the sorted part sizes are \(i\le j\le k\), then \(ij\ge4,\ i+j+k\le7\) forces \((2,2,2)\) or \((2,2,3)\). In the second case the two size-two axes have two orders. The unique repeated third symbol occupies one diagonal, giving two ways to order its ends for each order of axes. In the first case all six conventions each give four choices. This counts every nontrivial ordered witness exactly once. In particular there is no cancellation between conventions.

At five edges the corresponding inequalities force \((2,3,3)\). With the size-two axis first, from the shorter row to the full row there are two arrows on three vertices without loops. They are either a path or a two-cycle. The path has one description for each of the two orders of the other axes. A cycle gives one intercalate. A fifth edge incident to it meets it at exactly one point by pair uniqueness and the span bound. Two different intercalates cannot share three edges. This proves

\[
 N_5=\frac12\sum_\pi(H_\pi-C_\pi)
       +\sum_{Q\ {\rm intercalate}}\sum_{v\in Q}(\deg_A(v)-2),
\]

where \(v\in Q\) ranges over the six vertices. No arbitrary choice of a third column is available in a collapsed path.

The defining constraints for \(a,D,C,H\) are coordinatewise equalities and occupancy conditions. Retaining repetitions makes each statistic multiplicative, with the same axis convention in both factors. Each is at most \(m^3\). Consequently

\[
 W_4(A^2)\le 2m^3 W_4(A), \qquad
 I(A^2)=2aI+4I^2.
\]

For five edges prune to minimum positive degree \(\epsilon m\), keeping the part sizes by padding. Take \(m\ge4/\epsilon\). Each removed vertex costs less than \(\epsilon m\) edges and there are at most \(3m\) vertices. Write \(A\) for the result, put \(B=N_5(A)/m^3\). Every intercalate contributes at least \(3\epsilon m\) to the second term, so \(I/m^2\le B/(3\epsilon)\). The path part of the square costs at most \(2m^3 N_5(A)\). The attachment part costs at most \(6m^2 I(A^2)\), since the new maximum degree is at most \(m^2\). This gives an explicit version of the limiting transfer,

\[
 \frac{N_5(A^2)}{m^6}
    \le 2B+\frac{4B}{\epsilon}+\frac{8B^2}{3\epsilon^2}.
\]

The right side may also use the pre-pruning five-count normalized by \(m^3\). Taking \(\epsilon\) fixed sufficiently small depending on the starting density keeps positive density and sends this bound to zero whenever the original count is subcubic. The pruning step is doing real work in this proof.

## 2. Passing to genuine Steiner squares

A uniformly random three-partition retains \(2/9\) of the edges in expectation. Take one attaining that bound. Padding to the original order in each part preserves the counts. I checked the completion argument as follows. Choose a power of three \(M\in[3m,9m)\). The extra \(M-m\) symbols suffice to fill the holes because two lines forbid at most \(2m-2\). The graph of outstanding row-symbol incidences on the original rows has left degree \(M-m\), right degree at most \(m\). After adding \(M-m\) rows the total right deficit is \((M-m)^2\), exactly the dummy capacity. Matching decomposition of the regular bipartite multigraph gives the new columns, with each real row-symbol pair used once. Missing symbols at the columns then give regular square bipartite graphs for each further row. This is a genuine completion with bounded enlargement. The three affine internal systems and Latin crossings use all pairs once. In the square of this Steiner system the three corresponding paired parts are disjoint. They preserve the edge count and every span of \(A^2\).

This proves the reverse density implication at each of four and five, with the forward directions following by linearity. The embedding uses **subsets** of the full products. It does not show that those subsets can be replaced by one class of an arbitrary colouring.

## 3. Fixed palette at four edges

A vertex of degree three forces the sail, since its three edges already span seven points. Otherwise the intersection graph has five or six edges, with distinct intersection points. This accounts for all types. For a full STS let \(L=n(n-1)(n-3)/6\), the number of noncollinear triples, hence loose triangles. A base block and external centre also give exactly \(L\) sails. Completing two private points of a triangle gives the five-intersection type twice per configuration and a Pasch twelve times. This operation never completes a sail. Thus the total weighted count is \(L+3L/2=5n(n-1)(n-3)/12\).

Over four distinct projected blocks with span seven, choose a loose triangle and lift its intersections. The remaining block in a sail is a spoke if the triangle contains the base and two spokes. In the five-intersection type the remaining block meets the two blocks of degree three in the intersection graph. In either case exactly two already lifted vertices specify its lift. The third is new. This gives \(l^3\) choices with no collision. Over a Pasch mark one permitted split vertex. The triangle containing just one of its two incident edges fixes all but the last block, whose two other prescribed intersections determine it. Summing over the six split choices counts an unsplit Pasch six times and a split lift once. Independent choices of the Latin tables on different blocks are allowed.

In the direct product the three second coordinates of the chosen intersections either all coincide, have exactly two equal, are distinct and collinear, or are distinct and noncollinear. The first and third give \(l+l(l-1)\) successes, the second fails (the two equal private values force the third to coincide), and the last contributes \(4\cdot6P_T\) ordered successes. This verifies (8).

Subtracting the distinct-projection weight gives (7) for any pullback colouring and internal colours. In particular the normalized discrepancy is bounded by

\[
 \frac5{12}\left[\frac4m(1-l^{-1})-\frac3{m^2}(1-l^{-2})\right]
 \le\frac5{3m}.
\]

This is uniform in \(l\), including \(l=1\). Together with \(N\le W\le6N\) it proves the claimed fixed-\(q\) equivalence for four blocks. The proof does not transfer five-block palettes.

## 4. Six edges and above

I checked the counting argument using the ordinary [graph removal lemma](https://arxiv.org/pdf/1006.1300#page=3) for triangles as an input. A partial Latin table of density \(\eta\) supplies \(\eta m^2\) pairwise edge-disjoint triangles on \(3m\) vertices. Every nongenerating triangle determines a root and page by pair uniqueness. The \(m\) bound on the number of pages at one root then gives a positive proportion of roots with linearly many choices. Distinct pages cannot reuse their nonroot vertices in the same part. The upper bound \(m^{t+2}\) on ordered books is sufficient for the second averaging over the \(l^2\) possible fibres, without any independence across the retained edges.

The product of one book and a loose triangle has \(3+6t\) edges on \(6+6t\) points. A deleted private-private match kills just its private pair. In either other part the shared triangle point survives on another edge over the same first coordinate. Both projections remain surjective because every first edge loses at most one partner and every second edge has a first edge with a different private part. Hence projection bounds the multiplicity by a constant depending on \(t\). The range \(4t+2\) through \(6t+3\) includes all four residues requested for \(t=\lfloor(h-2)/4\rfloor\). For \(t=1\) the two orientations of a directed three-cycle yield the grid bipartition. The first-factor three-part restriction in the STS version preserves spans, even if a second-factor triple is diagonal. The binary coset restriction in §4 is uniform on distinct pairs by the linear action and gives an addition table of order \(2^{d-2}\), so it supplies the bounded reserve. The general link transfer and the further density Hales–Jewett corollaries in §6 are outside this review.

## 5. Evidence and limits

[Independent checker](round5-finite.py) exhausts all 11,776 partial tables of order three with named symbols, tests 80 order-four restrictions and nine pairs of factors, all 680 trims up to four pages, and every four-set in each of three systems of order 21 over the Fano plane. One uses the direct product and two use independent permutations of the crossing tables. The direct enumeration agrees with the formulas. The checker uses no code or input data from the research sessions.

**Verdict.** No gap found in the main counts, the two density equivalences, or the four-block palette equivalence under the stated assumptions. The two quantitative estimates in §1 are additional deductions from the same counts. These statements leave the unrestricted four- and five-edge density problems open.

# Arbitrary fibres over partial Latin bases

[PROOF, provisional hand proof] This extends [relative half bounds §§1–5,7](triangle-lift-cap.md) to partial bases on all scales, with a possible change of the underlying chart on every board.

## 1. Statement

Use disjoint parts $X,Y,Z$ of $n$ vertices each. Write $T$ for any partial Latin relation with occupancy $F$ on $X\times Y$. Use the label in $Z$ as pivot. Let $Q(T)$ be the ordered count of two matched entries with both crosses occupied, including the $|T|$ repetitions. Suppose $Q(T)=o(n^3)$.

Give the three parts arbitrary names $s(x),t(y),r(z)$ in three sets. Let $B$ be a partial Latin relation on those sets. Call an actual entry aligned if its three names form a triple of $B$. Let $C\le F$ be the indicator of the aligned entries or of any subfamily of them.

Assume the following *hereditary square condition* on the family of bases. On any restriction to at most $m$ names per part, every set of $\delta m^2$ or more base entries contains at least $c(\delta)m^3$ ordered base squares, including repetitions, in this orientation. Here a base square requires all four positions in the chosen set and equality of the two matched labels. Only finite restrictions matter.

Then for arbitrary simultaneous restrictions $R\subseteq X,S\subseteq Y$,
$$
  \boxed{\quad
   \sum_{i,j}
   \left(\sum_{\substack{x\in R,\ s(x)=i\\y\in S,\ t(y)=j}}
                      (C+F-1)(x,y)\right)_+=o(n^2).
             \quad}                                               \tag{1}
$$
In particular [sparse addition](sparse-addition.md) gives (1) with
$$
                        s(x)+t(y)+r(z)=0                         \tag{2}
$$
in any abelian group, including an infinite one. There is no global half-density assumption. The estimate is uniform given the common function $c$ and the vanishing count hypothesis. By averaging it permits $[0,1]$ unary restrictions. The positive part is taken separately for every pair of names, after summing with the same two unary restrictions throughout.

## 2. A padding lemma

First suppose there are at most $m$ names per part, and each occurs at most $b$ times. Use the normalization $(mb)^2$ in (1), and assume $Q=o((mb)^3)$. Pad to exactly $m$ names and $b$ vertices per name, adding no triples. We explain all changes needed to [triangle lift §§2–5,7](triangle-lift-cap.md).

* Average base cells against counting measure divided by $m^2$, omitting all absent cells. They have no positive excess in (1). Average only complete base squares, against counting measure divided by $m^3$. Both measures are subprobabilities. The fields $M,N$ of the two aligned shadows are extended by zero on the missing name pairs. The cross sign $W=2F-1$ on a tested cell uses the **whole** table. Set it to zero on untested base pairs when forming operators. At any complete square, the two-triangle identity (3) and its positive-part bound (4) still hold. Indeed each ordered pair of actual entries is used at most once.
* In the first triangle the three base vertices are the row of the first match, the column of the second match and their common label. These determine the full square uniquely when it exists. The reversed triangle also has this property. Thus on fixing any one vertex the other two range over a subset of a product, with weight $1/m^2$ per pair after factoring out $1/m$ for the fixed vertex. In the proof of (5), multiply the third matrix on these two vertices by zero off the subset and by the sign of the error on it. The factor may depend on the fixed vertex. Its Hilbert-Schmidt norm stays at most one. This gives the very same $6\xi$ absolute mean error for the two triangles. No conditioning on existence of a square is used.
* Form the nested partitions and submarks with $V=C+F-1$ on present cells, as in §7 there. The diagonal extraction of projected matrices uses the cell subprobability, completed with a dummy zero reading if necessary. Tightness follows from exactly the same monotone mean energies. A fixed positive violation at the identity on a positive fraction of cells gives a fixed positive fraction in one small bin of all three projected matrices. The assumed square count on that bin gives a fixed positive mass of complete squares with positive two-triangle sum bounded away from zero. This proves the identity comparison (6) there for each fixed submark.
* Inside a present cell the argument of (7)–(9) is unchanged. For clarity, if the excess is at least $\delta$ on at least a $\delta$ fraction, put $\kappa=\delta^5/2048$. Choose the fixed stage with mean final-to-stage $L^1$ error for $W$ below $\kappa\delta^2/32$. On at least a $\delta/2$ fraction, a stage row piece of mass $p\ge\delta/(8k_t)$ within the row restriction has stage $V$-integral over the column restriction at least $p\delta/2$ and $W$ error at most $\kappa p$ over that piece. Select the stage columns within the restriction where projected $V\ge\delta/4$. The selected mass of $C$ is at least $p\delta^2/16$. The product of its final projected shadows is supported on this rectangle, has integral at least $(p\delta^2/16)^2$ by the shared label partition and is at most $p$ by the Latin property. Pairing with final $W$ gives at least $\kappa p^2$ since stage $W\ge V$ in stage projections. This contradicts the identity comparison summed over the fixed list of $k_t$ choices. Padded vertices are excluded from the two original restrictions.

This proves the padding lemma. Over a fixed family of partial bases it needs the square condition only at the sizes actually tested.

## 3. Finding a common scale

Let $a_i,b_j,c_k$ be the three fibre sizes. For any $B_0>1$ the number of aligned entries with $a_i>B_0 b_j$ is at most $n^2/B_0$. Indeed fix the *actual* third vertex $z$. Its name and $i$ determine at most one $j$. Within the matching of $z$ this pair contributes at most $b_j<a_i/B_0$. Sum over $i$ and $z$. This works for each of the six comparisons.

Suppose the left side in (1) is at least $\epsilon n^2$. Charge each positive part to its own $C$-entries. Choose a fixed integer $B_0\ge12/\epsilon$. Discard every base cell for which the largest of the three sizes exceeds $B_0$ times the smallest. By the preceding bound at least $\epsilon n^2/2$ positive mass remains. Zero fibres are immaterial.

Group the remaining cells by $d=2^h\le a_i<2d$. Write $\lambda_h$ for the actual row fraction in this band, $\mu_h$ for the actual column fraction with size between $d/B_0$ and $2B_0d$. The normalized contribution is at most $\lambda_h\mu_h$. Bands with $\mu_h<\epsilon/4$ together cost at most $\epsilon/4$. There are only $O_{B_0,\epsilon}(1)$ other bands since each column is counted in $O(1+\log B_0)$ windows. Thus one band contributes $\gg_\epsilon n^2$.

Keep on all three parts the names with sizes in $[d/B_0,2B_0d]$, and restrict the actual table to those vertices. On the chosen cells, an unaligned actual entry whose label was lost in this restriction may have supplied positive $F$ in (1). To retain these cross tests, keep the full actual occupancy on the retained row and column vertices as a separate field. The padding proof needs only the aligned triples and this full field. In (3)–(4) there the selected angles with both crosses occupied in this field are still bounded by $Q(T)$ on the original board. Equivalently, keep all actual labels and assign discarded labels dummy names without base entries, using at most $\lceil n/b\rceil$ extra names.

Take $b=2B_0d$ and $m=\lceil B_0 n/d\rceil+\lceil n/b\rceil$, including room for the dummy names. Then $n\le mb=O_{B_0}(n)$. The padding lemma contradicts the retained positive mass. This proves (1).

## 4. Equivalence of the inputs

For a family of bases allowing arbitrary restrictions of the named sets, the hereditary square condition is also necessary for (1) to hold uniformly over all partial Latin boards with these names. If the condition fails, use the contrary dense base sets themselves as the table, with one vertex per name padded to $m$ on each axis. Bounded $m$ cannot witness failure because repetitions are included. Then $Q=o(m^3)$ while the positive parts with both restrictions full count all occupied cells. Dummy vertices for padding may be assigned arbitrary existing names by using the restrictions to exclude them.

## 5. Sampling representatives in a metric chart

Here is a version that only requires the base hypothesis on a subset of cells detectable from the actual entries. Suppose, with arbitrary unequal fibres, that *each* choice of a single actual representative of every name on each part gives a partial Latin subtable of $B$ as follows. Keep a base cell if its two input representatives occur there together in $C$. Its output remains the name of their actual output. The representative on the output part is unused. Assume the hereditary square condition uniformly on these sampled tables. Then (1) holds.

Indeed in §2 take a positive fraction of cells with excess at least $\delta$ in the padded normalization. Select one representative per name uniformly from its actual vertices. A cell of excess at least $\delta$ survives with probability at least $\delta$ since its $C$-mass in $b^2$ units is at least $\delta$. Thus some fixed sample retains a positive fraction of them. Use the padding lemma with that sampled base and **all** aligned triples over its retained cells. No sampling loss occurs within such a cell. Section 3 applies unchanged.

For the other branch assume that on matched pairs of the chosen $C$ the two crossed $F$ indicators agree on only $o(n^3)$ pairs. This holds in particular at density tending to half with $Q=o(n^3)$ by [triangle lift §2](triangle-lift-cap.md). Replace the hereditary square condition by the following hereditary cube condition. On each restriction to at most $m$ names per part, each subtable of size at least $\delta m^2$ has at least $c(\delta)m^5$ ordinary octahedra. One may use any projection since this count is symmetric in the axes. Then the conclusion still holds. In the padding lemma apply [universal adjacent §3](universal-adjacent.md) on the sampled base. A positive fraction of cells with positive excess bounded below cannot have vanishing count in every mixed triangle representation, as a positive ordinary count gives such a representation by fixing a cube corner. Again dummy names and vertices never need to supply an aligned entry. This second branch only uses the two-sided error on the actual angles.

The same arguments apply with a third choice of two representative parts in place of the two inputs, provided there is a uniform positive lower bound on survival in terms of normalized $C$-mass. Latin uniqueness gives the same survival bound for any two parts. Unused names may be left out.

## 6. Consequences for separated representatives

Let the physical vertices have coordinates $a_x,b_y,c_z$ in any group with bi-invariant distance. Suppose each $C$-entry obeys
$$
                             d(a_x b_y,c_z)\le e<1/8              \tag{3}
$$
where $e$ can vary. The names form a partial Latin base as above. Suppose just the third coordinate is constant within each third name and one-separated between different third names. The other coordinates may vary inside their names. Select the first two representatives in §5. Every sampled base then satisfies the hereditary cube condition by [triangle switches §6](triangle-switches.md). In fact on any subtable of size at least $\delta m^2$ the support bound there is $m^3$ using the separated axis, and the ordinary count is at least $\delta^8 m^5$. Thus (1) holds at saturation on any tested projection with the stated crossed error, including when the separated axis is an input.

For abelian groups, [paired directions §§6–8](paired-directions.md) gives the hereditary square condition on every such sample under (3). Thus (1) holds even below saturation in that case, using just the one prescribed $Q$. This application uses the earlier eight-error criterion. Sections 1–3 with [sparse addition](sparse-addition.md) give an independent route for exact additive labels. The new point in §5 is that passing from representatives to the underlying coarse table costs **no enlargement** of $e$.

## 7. Exact and partial alignment

In (1) we may also test the sum without positive parts against any $[0,1]$ function of the two names, with an upper error $o(n^2)$. In the fully aligned case up to $o(n^2)$ exceptions put $C=F$ up to those exceptions. If density tends to half, summing without the positive part is $o(n^2)$ by [half cap §1](half-cap.md) applied to all four rectangles of the restriction and its complements. Hence
$$
      \sup_{R,S}\sum_{i,j}
        \left|\sum_{x\in X_i\cap R,\,y\in Y_j\cap S}
                              (2F(x,y)-1)\right|=o(n^2).          \tag{4}
$$
The same holds for a fully aligned restriction to input subsets if the *ambient* two-sided error and the ambient cut estimate hold. Use the full denominator.

If one name map has bounded fibres on a positive fraction of the aligned entries, those entries already force a cubic count under the hypotheses of (1). Indeed for any large fixed $B_0$ all but $6n^2/B_0$ of them use bounded fibres on both inputs by §3. Apply (1) separately to each of the boundedly many pairs of individual internal positions in these fibres. Every $C$-entry contributes one to its test. Take $B_0$ sufficiently large. In particular at subcubic count on any positive-density subtable, the universal additive presentation by the three sets of generators modulo $s(x)+t(y)+r(z)=0$ for its actual entries has fibre sizes tending to infinity in probability on each part of a uniform actual entry. This last bounded-fibre obstruction in the additive case also follows directly by selecting separated representatives and using the earlier abelian criterion.

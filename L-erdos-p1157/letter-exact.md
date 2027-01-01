# Making the selected lengths exact in one subtable

[PROOF, provisional hand proof] We work in a given table, without blowing up any part or adding any entries. We may sacrifice most of the incident edges at a small proportion of the vertices. A different deletion in [letter pages §7](letter-pages.md) controls every degree under its stronger hypothesis.

## 1. Statement

Take a sequence of partial Latin tables on three $n$-sets. Let $K=\mathcal N/n^4$, $L=\log(2+K)$, $\Delta=(1/2-d)_+$, $w=\max_X\mathbb E_x|d_x-1/2|$ as in [letter pages §1](letter-pages.md). Fix $\epsilon>0$. In each row a single subtable obtained by deleting at most $\epsilon n^2$ entries has the following properties. Choose one common length $l$ in the indicated set. There are at least the indicated orders of distinct missing targets and of a vertex-disjoint family of their six-point loose triangles. At **each** retained target all three pair owners survive, **both** minimum costs equal $l$, and the listed supply of injective ordered certificates survives. Costs are for the unpinned integral incidence and conjugated cyclic word problems. All counts in the last three columns are lower bounds up to constants depending on $\epsilon$ and any fixed margin in the hypotheses.

| Assumptions | $l$ | Targets | Disjoint | Certificates per target |
| --- | --- | --- | --- | --- |
| $\Delta L=o(1)$ and $K L^{3/2}=o(n)$ | $9$ | $n^3/(K L^{5/2})$ | $n/L$ | $n^3/L^{3/2}$ |
| $\Delta L=o(1)$ and $K L=o(n)$ | $9,11$ | $n^3/(rL^2)$ | $n/L$ | $n^{(l-3)/2}/L$ |
| $wL=o(1)$ and $K L=o(n)$ | $9$ | $n^3/(rL^2)$ | $n/L$ | $n^3/L$ |
| $\liminf(d^2(1-d)^2-d(1-2d))>0$ and $K=o(n)$ | $9,17$ | $n^3/K$ | $n$ | $n^{(l-3)/2}$ |

Here $r=\max_X\operatorname{tr} (A_1^2)$ uses the raw page matrices in letter pages. It is at most $K$ and bounded below in the stated ranges by the page mass bound and Cauchy. The lengths and the subtable can depend on the input. The targets are missing already in the original table. The upper certificates hold there as well, but minimum costs can be smaller there. In the first row selecting length nine does not require the stronger deletion hypothesis $K L^{5/2}=o(n)$ of letter pages §7.

The deletion can preserve at least a constant fraction, depending only on $\epsilon$, of the original degree of **every** vertex with degree at least $C_\epsilon\log(2n)$. Outside a set of at most $\epsilon n$ vertices across the three parts, the degree loss is at most $\epsilon n$.

## 2. A finite pattern for each test

A comparison of two vertices on one axis uses a split cube, namely the two pages with common three other output letters, and all thirteen vertices distinct. The two endpoint names have one slot each. Every other name occurs twice, and the graph joining slots at these repeated names is connected bipartite, with the endpoint slots in opposite parts. This is the cube graph minus the split edge. It follows that if the incidence sum vanishes on all those repeated names then the eight coefficients alternate with a single amplitude. The effect on the two endpoints is a difference, of cost eight times the absolute amplitude. The word difference also has cost at most eight by [eight relators §1](eight-relators.md).

For the following patterns use separate physical vertices for all names except for the specified identifications. A comparison uses fresh interiors.

* For nine take $(x,y,z),(s,p,z),(s,y,w)$ and compare $x,s$. The target is $(s,y,z)$.
* For eleven take the same three owners. Compare $u,v$ on $Y$ and add $(x,u,a),(s,v,a)$, where $a$ is a new common letter on $Z$. Again the target is $(s,y,z)$. Interchange the auxiliary axes if needed.
* For seventeen take $(x,y,z)$ and $(s,t,w),(s,p,z),(u,t,z)$, and compare $x,s$ and $y,t$ separately. The target is $(s,t,z)$.

On the first two patterns $p,w$ force the last two owner coefficients to be zero in an integral proof. Thus the base entry has coefficient one, and one unit must move from $x$ to $s$. In the second pattern this forces the two extra slots to have opposite unit coefficients and requires one unit across the split cube. In the third pattern $w,p,u$ force the three owner coefficients to vanish. The base has coefficient one and both comparisons must carry one unit. This proves the integral lower bounds. In each case substitution by the comparisons gives the matching word upper bound, since the extra two slots in the second pattern transport a difference at cost two. Abelianizing then proves equality for both costs. The number of vertices in the respective patterns is $17,20,30$.

## 3. Random vertex labels protect all the lower bounds together

Let $\mathcal P$ be one of the finite patterns with $a$ vertices. At each physical vertex independently choose a prescribed pattern name on its own part with probability $\rho$ **per name**, and use a blank with the remaining probability. Choose $\rho>0$ small enough depending only on $\epsilon,a$. Keep every all-blank entry. Also keep every entry whose three labels form an entry of $\mathcal P$. Delete all other entries.

Mapping each labelled generator to its name and each blank to the identity maps every retained cell word to a pattern cell word or to the identity. In the integral version send blanks to zero. Thus every target with the prescribed labels has both costs at least those in $\mathcal P$, even if the proof uses other vertices. Every injective occurrence of $\mathcal P$ in its designated slots has probability $\rho^a$ of retaining the specified labels. For **any** predetermined nonnegative weights on such occurrences, with sum $M>0$, there is probability at least $\rho^a/2$ that the retained weight is at least $\rho^a M/2$, by boundedness and its mean. No independence between different occurrences is required.

With probability tending to one the total number of nonblank vertices is at most $\min(\epsilon,1/4)n$, by the choice of $\rho$ and the variance bound. Each costs at most $n$ deletions. At a blank vertex, each lost entry uses another nonblank vertex, different for each loss by Latin uniqueness. At any vertex condition on its label. Each of its entries then survives with probability at least $\rho^2$, since every pattern vertex is used, and the two other vertices for different incident entries are disjoint. The lower tail below $\rho^2/2$ times the original degree $d'$ is at most $\exp(-\rho^2 d'/8)$ by the binomial tail bound. A union bound at $d'\ge C_\epsilon\log(2n)$ proves all the deletion assertions jointly with a positive retained weight.

## 4. Supplying injective diagrams

In the first row use a test of weight $\gg 1/L$ from [letter pages (1)](letter-pages.md), with $\theta=c_1/\sqrt L$. In the next two rows use (8) or the first line of (1) there with $\theta=1$. A split cube including repetitions has at most $n^5$ realizations by choosing the four vertices of its closed cycle and the free path start. Failures of injectivity cost at most $(K+14)n^4$ by [eight count §3](eight-count.md), including the case of equal endpoints. A fixed injective branch has at most $n$ choices of base or of a fresh transport letter per step. Each diagram has weight at most $n^{-(l+3)/2}/\theta$. Thus the noninjective branches cost $O((K+1)/(n\theta))=o(1/L)$. In the eleven-slot case the fresh letter must avoid $O(1)$ names and each new endpoint must also avoid $O(1)$ names. Each exclusion costs at most one letter by injectivity at $u$ or $v$, and $x\ne s$ by the matching property at $a$.

Finally vary the base entry through $x$ with everything earlier fixed. Its $y,z$ have to avoid boundedly many names. So do $p,w$ obtained by completing at $s$ through $z,y$, respectively. Each forbidden equality allows at most one base choice. The three owners themselves have the indicated six distinct vertices since $x\ne s$. These further exclusions cost $O(1/(n\theta))$. We obtain weight $\gg1/L$ on injective occurrences of the prescribed pattern. Owner slots beyond the certificate are uniquely determined.

In the last row use [short triangles §§2–4](short-triangles.md) and [short triangle loads §4](short-triangle-loads.md). The single-shift or induced two-shift experiment retains positive constant mass. In the latter both crosses are absent, guaranteeing the prescribed separations between the base and the three owners. The injectivity loss is $O((1+K)/n)$ after their fixed trimming. For the potentially dependent coincidence of $p$ with a second branch vertex, freeze the second branch. For each $x$, the base $y$ then fixes $z$ and the prescribed $p$ fixes $s$. There are at most $O(K n^3)$ first branches at those endpoints by diagonal trimming. Thus this exclusion costs $O(K n^9)$ diagrams out of the denominator $n^{10}$, as required. The argument for $u$ is the same with the parts exchanged. Retained point weights on targets are $O(K/n^3)$ and individual diagrams weigh $O(n^{-(l+3)/2})$.

## 5. After the deletion

Apply §3 to the injective weighted lists. Remove from consideration all targets retaining fewer than a sufficiently small constant times the listed number of certificates. Using the individual diagram bounds and at most $n^3$ targets, this still leaves weight $\gg_\epsilon 1/L$ in the first three rows, and $\gg_\epsilon1$ in the last row. The count of distinct targets follows from [letter pages §5](letter-pages.md) and its one-transport variant in §6, or from the target atom bound in the last row. The proof does not divide by the probability of the retained event separately for each root.

For disjointness, the joint pair law on $x,s$ before the base step has both marginals dominated by uniform. This follows from the row sums in letter pages (7), also after a fresh partial injection. Consequently each of the pairs $s,y$ and $s,z$ in the target has mass at most $1/n^2$, since at a given $x$ either $y$ or $z$ fixes the other. The same holds for $y,z$ since these fix $x$. This gives a bound $1/n$ for every individual root and every tip, using the at most $n$ pairs owned by any tip. The analogous three pair bounds hold for the two-shift test by [short triangles §4](short-triangles.md). Restricting the weights only decreases these bounds. Greedily taking any remaining triangle removes at most $36/n$ of the original unnormalized mass. This proves the disjoint column.

These selections concern proofs of target equations and preservation of actual triangle edges. The random labels explicitly permit loss of other entries, including possible fourth entries, so the construction cannot be used to infer original freeness.

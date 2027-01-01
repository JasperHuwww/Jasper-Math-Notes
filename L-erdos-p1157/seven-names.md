# Three actual pair owners at the name scale

[PROOF, provisional hand proof] The three-pair supply of [five and seven §6](five-seven.md) can persist at unbounded word multiplicity. We restrict three of the four face variables while keeping the fourth one on its full axis. The first face must be counted again with its multiplicity. Only the same fixed tetrahedron removal statement is used.

## 1. Group version

Use a partial Latin table as in [five and seven §1](five-seven.md), of density at least $\delta>0$, $K=o(n)$. Suppose there are exact names in a finite group of order $m$ with $k$ conjugacy classes, satisfying $xyz=1$ on every entry in cyclic name order. Assume each name fibre on each part has at most $C n/m$ points. No lower bound is needed. Suppose
$$
                                K\le C m .                        \tag{1}
$$
This includes bounded $K$ with trivial names. We get $K\asymp_{\delta,C}m$ by counting supported words as in §2.

Before any deletion there are $\Omega(n^3/m)$ missing triples with all three pairs occupied and with $\Omega(m n^2)$ injective seven-slot realizations apiece. Their three owners separately complete each realization to an injective split cube. One may require $\Omega(n)$ realizations at each target disjoint outside the roots. All orders here refer to actual entries and vertices, including inside the name fibres.

After deleting at most $\epsilon n^2$ actual entries we can require **simultaneously** at least
$$
                           c_{\delta,C,\epsilon} n/k              \tag{2}
$$
selected missing triples with vertex-disjoint loose triangles. Each selected triple retains the stated per-target loads of realizations and has minimum integral and nonabelian costs both **seven**. In the case $m=o(\sqrt n)$ the maximum degree lost can also be bounded by $\epsilon n$. In (2) it is the class number, even when $k=o(m)$. No condition on the number of free choices for extensions within a fibre is assumed. The conclusion before deletion involves no upper bound on the number of five-slot proofs.

## 2. A more general box condition

Write $h=n/m$. Consider pages (6) of five and seven, with $X$-outputs $s,a,b,c$. For each **actual** $b$, allow at most $C_0m^2$ boxes $S\times A\times C'$ in $(s,a,c)$ of side lengths at most $C_0h$, depending arbitrarily on $b$. Suppose their union over the $b$'s captures at least $\alpha n^4$ pages in total. Assume $1\le m\le n$ and $K\le C_0 m$. This is enough for the three-pair supply of $\Omega(n^5)$ seven-slot diagrams. In the group situation take the three name fibres. In fact (6) gives
$$
                         \bar s=\bar c\,\bar b^{-1}\bar a
$$
with bars denoting names, since the four products of a $Y$-name and a $Z$-name are the inverse $X$-names. All pages are captured, and there are at least $\delta^4 n^4$ of them. More generally the support in the box condition has at most $C_0^4 n^4/m$ words. Cauchy on the page counts gives $K\ge\alpha^2 m/C_0^4$. Thus $h\to\infty$ when $K=o(n)$, and for group names the assumed $m\le n$ holds eventually by this same count (the support estimate uses only the size and number of the boxes).

Assign each covered word to a single box at its $b$, keeping every page on it. Discard words with multiplicity less than $c m$ or larger than $L m$, for a sufficiently small fixed $c>0$ and sufficiently large fixed $L$. The two losses are at most $c C_0^4 n^4$ by support and $K n^4/(L m)$ by the second moment. Each box has at most $C_0^2 h^2 n$ pages by specifying $a,c,t$ at fixed $b$. Thus $\Omega(nm^2)$ boxes, counting the choice of $b$, have $\Omega(h^2 n)$ retained pages each.

On each of these boxes use exactly the four face projections of [five and seven §6](five-seven.md) using just the retained pages of this box. The first three variables run in the respective sets of size $O(h)$, while $t'$ runs in a set of size at most $n$. The loads of generating tetrahedra are at most $Lm$ on the $s,a,c$ face and at most one on the other three. To apply ordinary partite removal, give each of the first three variables $m$ clones, independently, keeping the fourth unchanged. The four sizes are at most $O(n)$ after padding. The list has $\Omega(h^2 n m^3)=\Omega(m n^3)$ generating tetrahedra, now with load at most $\max(L,1)m$ on **every** face. Hence there are $\Omega(n^4)$ passing tuples with clones. Dropping clones leaves $\Omega(n^4/m^3)$.

For each of those tuples restore **every** retained page at its first face, giving at least $cm$ choices. The two sides of the diagram recover the tuple, the chosen page, and the box assigned to the word. Hence the total is at least a constant times
$$
                  (n m^2)(n^4/m^3)m=n^5 .                         \tag{3}
$$
As in five and seven §6, subtract $\mathcal N+O(n^4)$ for actual targets and the three possible split degeneracies. One may start with a prescribed family of pages under these same size and moment hypotheses by doing the assignment and all multiplicity tests on just that family.

## 3. Individual loads with no name hypothesis

The following procedure works for any supply of at least $\eta n^5$ injective punctured-cube diagrams at missing targets with $K=o(n)$. First discard diagrams lost at their own $D_q$ from (5) of five and seven. In particular every remaining one is available if no deletions are made. Let $L_j(q,E)$ denote the full loads there, now also for $j=1,2,4$. We have
$$
                     \sum_q\sum_{E\in T} L_j(q,E)^2
                              \le n^2\mathcal N\qquad(j=1,2,4).   \tag{4}
$$
For $j=1$ let $E=(x,p,w)$, $q=(x,y,z)$. Use $A_{(p,y),(w,z)}=\sum_s T(s,p,w)T(s,y,z)$. The load without restrictions equals $(AA^\top A)_{(p,y),(w,z)}$ by the three parallel steps of the two pages. Here $p,w$ determine $x$ and missing entries can be ignored in the upper bound. Each row or column of $A$ has sum at most $n$, and $\operatorname{tr}((AA^\top)^2)=\mathcal N$. This proves (4) and rotation proves the rest.

Discard diagrams at root slots of load exceeding $BKn$ and at slots $3,5,6$ of load exceeding $BK$. By (4) and [five and seven (4)](five-seven.md), the loss is at most $6 n^5/B$. No load restriction is imposed at the antipode $7$. This is intentional. Every internal vertex belongs either to a root slot or to a slot in $\{3,5,6\}$. In the first case its value together with the root determines the entry. In the latter case at most $n$ entries in that slot contain the value. Thus each internal value has load $O(BKn)$ at a prescribed target, even on the three edges at the antipode.

Take $B$ sufficiently large. The sampling proof of five and seven §4 now works with the new lists. At arbitrary $K=o(n)$ this already gives $\Omega(n/K)$ internally vertex-disjoint proofs at each of its selected targets from the surviving $\Omega(n^2)$ proofs. For §1 note that a seven-slot proof in a group chart forces the target names to multiply to one by the spherical reading. Thus the number of eligible targets is at most $C n^3/m$ by prescribing two physical vertices. We may discard all targets below $c' m n^2$ diagrams for a small $c'>0$ and above $C' m n^2$ for a large $C'$ by (2) of five and seven. The remaining mass is $\Omega(n^5)$, on $\Omega(n^3/m)$ targets. Each retained target now has $\Omega(n)$ realizations disjoint outside the roots by greedy choice. As long as at least half the list survives, this conclusion persists.

## 4. Counting only the eligible first centres

Sample with probability proportional to the retained counts of §3. Every target has probability at most $C_1 m/n^3$. For fixed $E=(a,b,c)$ there are at most $C^2 k n^2/m$ choices of second centre $F=(d,e,f)$ in [five and seven (1)](five-seven.md) with the resulting target compatible with the group law. Indeed normalize the names in the three parts by
$$
                 (X,Y,Z)\longmapsto
           (uXv^{-1},\,vYw^{-1},\,wZu^{-1})
$$
so the first centre has all names equal to one. The second has names $(D,E',F')$ with $F'=(DE')^{-1}$. The three spokes then give target names $(DE',D^{-1},(E')^{-1})$. Their product is one exactly when $D,E'$ commute. There are $mk$ such ordered pairs, by summing centralizer sizes. Each pair allows at most $C^2h^2$ physical choices by the Latin property. Thus a given actual entry is in $D_q$ with probability $O(k/n)$.

Each physical vertex occurs among a target and its owners at at most $O(n^2/m)$ eligible targets. If a target contains this vertex, fix a second point and use its names to restrict the third. For an owner through the vertex choose the owner in at most $n$ ways and again use the prescribed pair to restrict the third point. Thus each vertex is in the protected set with probability $O(1/n)$. Taking $\lfloor\kappa n/k\rfloor$ independent samples now costs $O(\kappa)$ in each of the error fractions of five and seven §4. The same proof gives (2). For maximum degree the mean at one vertex after all samples is at most $O(\kappa)n$ by summing the improved per-entry bound, and the second moment for a single normalized sample is still $O(mK/n)$. Thus the band argument there applies for $m=o(\sqrt n)$.

The same counting of first centres improves the list size in five and seven §4 to $\Omega(nm/(kK))$ even **without** (1), provided the diagram supply and exact group labels of bounded fibre size are available. In that case the sampling atom bound is $O(K/n^3)$ and the protected-vertex probability is $O(K/(mn))$. The extra three-pair assertion still requires a supply argument.

## 5. Boundary

The three actual owners on a missing target form a loose triangle. Their three other vertices, the tips, must be independent in the actual shadows if the original table is free. This is the additional test not imposed by any of the four faces in §2. Neither (1) nor a nontrivial group is automatic on a hypothetical dense free sequence. The proof gives no improvement of $K=o(n)$ alone to bounded $K$.

## 6. Local multiplicity in place of (1)

Only a positive mass of pages **after clipping** is needed in §2. Suppose $K=o(n)$ and for a cover of the stated size on scale $m$ we have
$$
          \sum_{\text{covered words }(s,a,b,c)}
                     \min\{H_s(a,b,c),L m\}\ge\alpha n^4           \tag{5}
$$
for fixed $L,\alpha>0$. Use $m\le n$, with no upper bound required on $K/m$. Apply §2 to that sublist, discarding low counts and keeping at most $\lfloor Lm\rfloor$ physical choices per word. In (3) the page on the original side of each diagram then comes from this clipped list.

At each target there are at most $n^2$ choices for the step word $a,b,c$ on the primed side by the two intermediate vertices. Consequently the supply is bounded pointwise by $Lm n^2$, even if the full lists have arbitrarily larger spikes. After the exclusions of §§2–3 and discarding all targets with remaining count below $c'm n^2$, it gives $\Omega(n^3/m)$ missing targets. At each one the greedy disjointness conclusion becomes $\Omega(m n/K)$ before or after retaining half the list. The atom bound $O(m/n^3)$ suffices for $\Omega(n/m)$ disjoint targets after a common deletion by five and seven §4, or $\Omega(n/k)$ with the group and fibre assumptions of §4 here. The maximum degree condition in both statements follows when $mK=o(n)$.

In particular, at positive mass of bounded-load pages take $m=1$. Even if $K$ diverges, $\Omega(n)$ loose triangles can simultaneously have both costs seven after deletions of arbitrarily small fixed fractional maximum degree. This condition includes all tables of bounded $K$ and is also equivalent, up to changing fixed constants, to $\Omega(n^4)$ different realized output words. For the latter equivalence upper bound the clipped mass by $L$ times the number of words, or take exactly one page per realized word in the other direction.

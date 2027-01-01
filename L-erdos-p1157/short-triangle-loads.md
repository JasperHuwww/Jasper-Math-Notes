# Entry loads at the short loose triangles

[PROOF, provisional hand proof] We prove the simultaneous assertion of [short triangles §1](short-triangles.md). The essential distinction is between the far endpoint slot and the six slots that contain neither endpoint. The bounds below also give separation among physical realizations at one target.

## 1. Entry moments on one branch

Consider two pages at a common key $D$, with endpoints $s,x$ in this order on $X$. Repetitions are permitted throughout the upper bounds. Write $L(s,x,E)$ for their count with physical entry $E$ at one specified slot. Then
$$
 \begin{split}
 \sum_{s,x} J_{sx}^2 &\le n^4 \mathcal N,\\
 \sum_{s,x,E} L(s,x,E)^2 &\le n^2\mathcal N
                                    &&\text{internal slot},\\
 \sum_{s,x,E} L(s,x,E)^2 &\le n^3\mathcal N
                                    &&\text{endpoint slot}.       \tag{1}
 \end{split}
$$
In the last line the corresponding endpoint is specified by $E$. In the first line the matrix $(H_s(D))_{s,D}$ has row sums at most $n^3$, column sums at most $n$. Thus $\|J\|_{\rm op}\le n^4$, and $\operatorname{tr}J=\mathcal N$.

For the second and third lines take $E$ on the $s$ page. With $s,E$ fixed an internal slot leaves at most $n$ choices on this page. In the $YZ$ rectangle a fixed corner specifies its two inputs. If adjacent to the corner reading $s$, the shared input and $s$ give the next input. If opposite, one of the two remaining inputs and $s$ give the last. A fixed endpoint slot leaves at most $n^2$ choices. For each page the other side contributes $H_x(D)$. Apply Cauchy over the choices just counted. On summing the squares $H_x(D)^2$ over all the first pages and $x$, each key occurs at most $n$ times on the first side. This proves (1).

## 2. Simultaneous conflicts with the five-term test

At a missing $q=(s,t,z)$ erase $D_q$, the possible first centres $E=(a,b,c)$ in
$$
      (a,b,c),(d,e,f),(s,b,f),(d,t,c),(a,e,z)\in T .
$$
We use [five and seven §2](five-seven.md) including $\sum_q|D_q|\le n^4$. These first centres avoid the roots and the tips of the owners. For tips, the coordinate in question is on a spoke with a prescribed root. Those two determine a third vertex which would also be a root, violating distinctness in the five-term pattern.

One more property will be important. For fixed $E$ the relation $E\in D_q$ is **partial Latin in $q$**. In fact $s,t,z$ separately determine $f,d,e$ by partial injections and these three outputs are themselves a single entry. Thus fixing $E,s$ leaves at most $n$ pairs $(t,z)$, with no repeated coordinate.

We sum the lost mass when each target is subjected to its own deletion only, in the retained laws of short triangles §3. For the one-shift $X$ case let $x$ be determined by $(t,z)$, so the base entry $(x,t,z)$ is an owner. The two endpoint slots are safe since they contain $s$ or the tip $x$. For each of the six internal slots the lost diagram count is at most
$$
 \sum_{q,E\in D_q} L(s,x,E)
     \ \le\ \big(n^4\cdot n\cdot n^2\mathcal N\big)^{1/2}
     = n^6\sqrt{K/n} .                                            \tag{2}
$$
Indeed when summing over $q$ there are at most $n$ base entries at a fixed $x$. Multiply by the single-diagram mass $O(n^{-6})$. The other one-shift case is identical after rotation.

For two shifts, fix **an entire first branch** including $s,x$, and one of its physical entries $E$. There are at most $n^5$ choices for the branch since $\sum J_{sx}\le n^5$. An erasure by $D_q$ allows at most $n$ pairs $(t,z)$ by the preceding Latin observation. For each of them $x,z$ determine the base entry and hence $y$, and the second branch from $y$ to $t$ has at most $CK n^3$ choices by the diagonal trimming in short triangles §3. Therefore the loss count per slot is at most
$$
                         C K n^9 .                                \tag{3}
$$
The base entry is safe because it uses $z$. The same count starting with the second branch covers the remaining slots. Multiply by $O(n^{-10})$. This step matters when $K$ may be much larger than $\sqrt n$. The general Gram moment in (1) would lose too much if used independently on the second branch.

## 3. Common deletion

After these tests choose a case of positive remaining mass and let $l$ be its length. Remove targets with fewer than $c n^{(l-3)/2}$ remaining diagrams. Their total mass is at most $O(c)$ by the individual mass bound $O(n^{-(l+3)/2})$ and the $n^3$ possible targets. Normalize the resulting law on targets. It still has atom bound $O(K/n^3)$ and one-vertex marginals $O(1/n)$ on all six roles.

Take $\lfloor\kappa n/K\rfloor$ independent samples from this law. One sample erases any specified entry with probability $O(K/n)$ by the Latin observation. Hence the expected total deletion size is $O(\kappa n^2)$. Mark a sample bad if another protected triangle meets its six vertices, if some other deletion hits any of its owners, or if other deletions hit at least half of its remaining diagrams. The expected fraction bad is $O(\kappa)$ by the marginal and entry bounds, the fixed number of slots and Markov. Here $K$ is bounded below by a positive constant, for instance by counting shadow rectangles and using $\sum H_s^2\ge\sum H_s$. Choose $\kappa$ small enough for both budgets. Some outcome retains at least half the samples after discarding bad ones, with total cost at most $\epsilon n^2$. Make just the deletions attached to the retained targets.

The count and atom estimates also allow exactly the band alteration of [five and seven §5](five-seven.md) when $K=o(\sqrt n)$. The only inputs there concerning the law are the point mass bound and the fixed-entry deletion probability. No moment of order seventeen is being assumed. Every retained target has the required upper certificate and no integral proof of cost five. Oddness and the classification of the first possible costs in [missing triples §1](missing-triples.md) give (2) of short triangles.

## 4. Physical multiplicities

For the optional requirement of distinct vertices, use the injective branches from short triangles §3. In the one-shift case the two further names on the base entry can be required new off the branch. Given the branch, there are $O(1)$ forbidden base entries among the choices at $x$. To exclude a collision of a new tip with a branch vertex other than the prescribed base tip $x$, vary the base entry. For example $s$ and its new column determine the base label and conversely. This costs $O(n^5)$ assignments. The two-shift case also permits disjoint branch interiors and the six triangle vertices off those interiors. Here and below a branch interior excludes its two endpoints.

Indeed a specified physical vertex at a fixed branch position has at most $n^4$ assignments by the cycle and path description of [eight count §3](eight-count.md). For a cycle vertex fix it and choose the other three and the path start. For a path vertex fix the cycle and recover the start by partial injectivity. Thus coincidences across the two independent branches cost $O(n^9)$. The base label $z$ coinciding with a vertex in the first branch determines $y$ at fixed $x$, and hence also costs $O(n^9)$. The new label on $(s,t)$ works in the same way. To treat the tip $p$ on $(s,p,z)$, a coincidence with the first branch determines $z$ and hence $y$. For a coincidence with the second branch, freeze that branch. At fixed $x$, its $y$ gives $z$, and the specified $p,z$ determine $s$. Thus there are at most $n\cdot CK n^3$ first branches by the trimmed Gram bound. This costs $O(Kn^9)$ and the remaining tip follows by symmetry. Within the triangle and base entry the stated equalities are the only ones possible by the two negative crosses and the missing target condition. These exclusions can all precede (2)–(3).

These counts distinguish ordered physical assignments. The estimates do not require distinct reduced free-group words or mutually disjoint proofs at the same target.

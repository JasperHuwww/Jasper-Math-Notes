# Output-preserving replacements and two uniform tip pairs

[PROOF, provisional, priority independent review] We strengthen [nearby cap](nearby-cap.md) by using the discrepancy estimate at the other pivot. Write $T$ for the original table, $F,G,H$ for its $XY,XZ,YZ$ shadows, $N$ for the number of unordered four-entry sets on at most seven vertices. Assume
$$
          R=1+\min_X n^{-8}\|J_X(T)\|_F^2=o(n),\qquad
          N=o(n^3/R).                                             \tag{1}
$$
In particular the second condition holds at $N=O(n^2)$ under the first. Distances are unpinned word comparison costs in $T$.

## 1. Statements

For each fixed $\epsilon>0$ the conclusions below hold for all sufficiently large $n$, at length
$L=C_\epsilon(1+\log R)^{C_\epsilon}$ with constants also allowed to depend on a fixed positive density floor. We state them for positive density. The replacement assertion becomes vacuous when fewer than $\epsilon n^2$ entries are present.

* For any ordered pair of axes, say $X,Y$, all but at most $\epsilon n^2$ entries $(x,b,z)$ admit simultaneous assignments to distinct missing positions $(a,b)$ of $F$, with $d_X(a,x)\le L$ and **$G(a,z)=1$**. Thus the original symbol $z$ is retained in the new row. The same row replacement can be used to give a proof of $(a,b,z)$ at length at most $1+L$. The two occupied pairs have actual owners $(a,y,z),(x,b,z)$.
* Suppose in addition $|T|/n^2\to1/2$. We can require in the previous assertion that $F(x,y)=1$, giving a loose triangle with meeting triple $(x,y,z)$ and tips $(a,b,c)$, where $c$ is its third owner's symbol. All three tip pairs can be required missing. All eight words on the six vertices have cost at most $1+3(L+2)$.
* At half there is one law on such triangles with all three owner marginals within $\epsilon$ in total variation of uniform on $T$, and **both** $(a,b)$ and $(a,c)$ within $\epsilon$ in total variation of uniform on their respective sets of holes. Each target has probability $O_\epsilon(R/n^3)$. This works for any prescribed axis $X$ common to the two tip pairs. In particular apart from $\epsilon n^2$ holes of $F$, each has $\gg_\epsilon n/R$ such triangles, with distinct original symbols $z$ at this hole. This follows by choosing a smaller TV error and comparing the probabilities with half the uniform atom. The statement concerns the meeting triples, not necessarily different third tips $c$.

The base proof here does not impose separate prohibitions on the comparison entries. [Class growth](class-growth.md) adds them at half and [paired rounding §6](paired-rounding.md) gives simultaneous integral assignments. The arm law need not be symmetric in total variation.

## 2. Structural convention and a two-sided test

Use the packing of [nearby cap §4](nearby-cap.md), retaining all but a small fixed fraction of entries in a mark $E$, and use the simultaneous partitions of [ordered partitions §§2–4](ordered-partitions.md) on $E$. Use only the structural restrictions for $S$, before the last two light-degree exclusions. All shadows in those tests are initially the shadows $F_E,G_E,H_E$ of $E$. Use $p_B(b)$ and $g_B(z)$ for the degrees into $B$ of $b,z$ in $E$, normalized by $|B|$.

For readability $o_*(n^2)$ denotes a loss whose upper limit divided by $n^2$ can be made arbitrarily small. More precisely choose a parameter $\theta\downarrow0$, take the packing and structural losses, the high-column threshold excess and high-column mass target in nearby cap §2 all at most $\theta$, and take discrepancy errors at most $\theta$ and small enough for both high-column tests. For each fixed $\theta$ all constants are fixed as $n$ tends to infinity. Thus (1) excludes the crossing alternatives, and the final upper limits tend to zero with $\theta$. Bounds involving $\kappa h$ below use $h=n/m\gg_\theta n/R$ and $\kappa>0$ fixed for that parameter. No simultaneous rates in $\theta,n$ are needed.

At $b,j$, take the partition of $j$ used for all retained entries there. At $z,j$ do likewise. As before each retained entry has the same cell $B$ in its two lists. A group at $b$ means a fixed $b,j,B$ with retained entries. Write
$$
    \mathcal L=\{x:(x,b,z_x)\in S,\ x\in B\},\qquad
    U=B\setminus N_{F_E}(b).
$$
Here $z_x$ is the actual symbol. At $z$ use the transposed convention. Over groups at $b$ and then over $b$, $\sum |B|\le n^2$. The following consequence uses the full row subset in the definition of the mate-restricted test:
$$
 \sum_{\rm groups}\frac1{|B|}
       \max_{A\subseteq B,\ P\subseteq\mathcal L}
       \left|\sum_{a\in A,\,x\in P}(G_E(a,z_x)-g_B(z_x))\right|
                 =o_*(n^2).                                      \tag{2}
$$
In particular $A$ need not be a set of first letters on the arm list at $b$. Indeed split only the $P$ side by the fine class $k$ of $z_x$. For each $k,j$ there are at most $1/\tau$ possible $I$. At fixed $I,j,K(k),B$ sum over $b\in Y_{kj}$ using ordered partitions (4) and the bounded lists. This gives at most $\gamma n^2/\tau$ overall, which can be made at most $\theta n^2$. There is an identical assertion at $z$ for $F_E$. The same bounds hold for functions in $[0,1]$ in place of the two subset indicators.

## 3. Injective replacement at arbitrary positive density

Within each group take the bipartite graph between $\mathcal L$ and $U$ on the condition $G_E(a,z_x)=1$. Drop groups with $p_B(b)>1/2+\theta$. Their total number of arms is $o_*(n^2)$ by nearby cap §2, now using (1) for the ambient host. Drop also entries with $g_B(z_x)<r$ for some small fixed $r>0$, at cost at most $rn^2$ using the common partitions at $z,j$. These drops change only the left sides of the matching problems.

Take any maximal matching in each remaining graph. Let $s,t$ be the respective numbers of unmatched left and right vertices in a group. Since $|\mathcal L|-|U|\le 2\theta |B|$, also $s-t\le2\theta |B|$. There are no edges between the unmatched sets. By (2)
$$
             r\sum_{\rm groups} st/|B|=o_*(n^2).
$$
Since $s\le2\theta |B|+\sqrt{st}$, Cauchy and $\sum |B|\le n^2$ give $\sum s=o_*(n^2)$ for fixed $r$. Each hole belongs to just one group at its column. Discard all assignments to holes already occupied in $T\setminus E$, at most $|T\setminus E|$ further assignments. Take $r$ small first and then $\theta$ sufficiently small. The bound on comparison length follows from both letters being in $j$. This proves the first assertion.

We can also exclude a collection of candidate edges of total weight $o_*(n^2)$, charging $1/|B|$ per candidate. Indeed the only modification is that the sum of the actual edges between the final unmatched sets in (2), with that weight, can be as large as this loss.


## 4. At half, a uniform list weight suffices

Suppose now that $|T|/n^2\to1/2$. For the groups at $b$,
$$
       \sum_{\rm groups}|B|\,|p_B(b)-1/2|=o_*(n^2),\qquad
       \sum_{\rm groups}(|B|p_B(b)-|\mathcal L|)=o_*(n^2).         \tag{3}
$$
Indeed the second sum costs at most $|E\setminus S|$. For the positive excess in the first, the part with $p_B(b)>1/2+\theta$ is bounded by the high retained arms plus this same deletion error. The rest costs at most $\theta n^2$. The full signed excess is at least $|S|-n^2/2=-o_*(n^2)$, proving (3). This also shows that the total area $\sum |B|$ is $n^2-o_*(n^2)$. The identical facts hold at $z$ with $g_B(z)$. Degrees evaluated at the entries in $S$ therefore have total absolute error $o_*(n^2)$ in either coordinate.

At $z$ take all ordered distinct arms $(a,y,z),(x,b,z)$ of $S$ from one group. Put weight $1/|B|$ on each ordered pair. By (3) at $z$, with list size $l$,
$$
       \sum l(l-1)/|B|=|S|/2+o_*(n^2).
$$
The diagonal loss is at most $n^2/(\kappa h)$. By (2) at $z$, testing $F_E(x,y)$ costs a factor $1/2$ up to $o_*(n^2)$ in absolute error, since the total degree error in $p_B(y)$ over first arms is $o_*(n^2)$. The other cross has the same weighted count by exchange. Joint hits cost at most $12N/(\kappa h)=o(n^2)$ for fixed $\theta$. It follows by inclusion-exclusion that the two crosses have **opposite** status in $E$ except for $o_*(n^2)$ weighted pairs. The same holds at $b$ using $G_E$.

For a hit of $F_E(x,y)$ the third owner $(x,y,c)$ can be required to lie in $S$. At $y,j(x)$ the arm carrying $y$ fixes the partition, so any discarded cross costs at most one in total pair weight. Keep the hits with all three owners in $S$ and give them mass
$$
                                 4/|B| .                           \tag{4}
$$
The same list and mass result from the other pivot by the synchronization in balanced nearby §2. Their total mass is $|S|+o_*(n^2)$ and every owner marginal differs from counting measure on $T$ in $\ell^1$ by $o_*(n^2)$. To see this at $z$, apply (2) at $z$ to arbitrary subsets of first or second arms. For the latter use the corresponding subset on the free query letters and for the former use their mates. Replace $p_B(y)$ by $1/2$, then use $(l-1)/|B|=1/2$ up to total absolute error $o_*(n^2)$ over arms by (3). This gives counting measure on $S$ in each role, up to $o_*(n^2)$ on every test set, hence in $\ell^1$ by taking both signs. The other pivot handles the remaining role.

Discard every such triangle with any tip pair occupied in $T$. A tip pair owner is different from the three arms and produces a four-set on at most seven vertices. There are at most four triangles per such set. The mass loss is $O(N/(\kappa h))=o(n^2)$ for each fixed $\theta$.

## 5. The tip-pair marginal is an estimate on **all** holes

Read (4) at $(a,b)$ by first fixing $(x,b,z_x)\in S$. Over the groups at $b$, compare it with the simpler table of candidates
$$
          x\in\mathcal L,\qquad a\in U,\qquad G_E(a,z_x)=1,
          \qquad\text{weight }4/|B| .                             \tag{5}
$$
The total loss in passing from (5) to (4) with missing tip pairs is $o_*(n^2)$:

* The arm $(a,y,z_x)$ might not be in $S$. For fixed discarded arm the possible partners $(x,b,z_x)$ are in the single cell containing $a$ at $z_x,j(a)$, so the mass lost is at most four per discarded arm.
* Once both arms are retained, $F_E(a,b)=0$ forces $F_E(x,y)=1$ outside the weighted exceptions of §4. Require the third owner in $S$ and all tip pairs missing as there. Conversely each surviving triangle is in (5).

For any subset of the holes in (5), apply (2) with that subset on the free letters at each group and the full $\mathcal L$ on the other side. The mass over this subset thus equals, up to $o_*(n^2)$,
$$
             4\sum_{\rm groups}\frac{|U'|}{|B|}
                                \sum_{x\in\mathcal L} g_B(z_x)
                    =\sum_{\rm groups}|U'|+o_*(n^2),              \tag{6}
$$
where $U'\subseteq U$ selects the holes of interest. For the last equality use first the total absolute degree error at $z$ over $S$, then (3) at $b$. The unused group area is $o_*(n^2)$ and at most $|T\setminus E|$ holes of $E$ are occupied in $T$. Thus (6) compares the marginal with counting measure on **all** ambient $XY$ holes. Swapping the two pivots gives the same conclusion for $XZ$ on the identical law. Normalize by the total mass and choose $\theta$ small in terms of $\epsilon$. This proves the third assertion of §1. The target atom bound is immediate from (4). At a fixed $(a,b)$ the symbol $z$ determines both arms, then the third entry.

Finally, all losses just listed when restricting (5) are of the form allowed at the end of §3. Apply its maximal matching after these exclusions to get the second assertion of §1. This distinguishes existence of a matching after discarding bad candidates from discarding bad edges of an arbitrarily chosen matching. The estimates allow the latter to be much worse.


## 6. Finite checks

[DATA] [check_nearby_tips.py](check_nearby_tips.py) independently enumerates the list in (4) after restricting to three missing tip pairs, and reconstructs it from (5). Both weighted dictionaries agree for both pivot choices. The two orientations give 3,264 pivot tests in total, with 5,646 candidates, 3,811 matches before filtering, 549 matches with filtering and 21,972 maximality checks. The sum of surviving triangle counts over both orientations is 596. These checks cover finite identities and losses only.

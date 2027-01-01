# Three actual pair owners at every positive density

[PROOF conditional on graph triangle removal, provisional hand proof] This argument uses a variable bound on proof length. It supplies **actual loose triangles in the original table** at every positive density. It does not supply the fourth edge. The finite input is [owner balls](owner-balls.md).

## 1. Statement

Let $T$ be a partial Latin table on three parts $X,Y,Z$ padded to size $n$. Use the unpinned presentation of [missing triples](missing-triples.md). The cost of a word is the least number of conjugates of cyclic cell words $xyz$ or their inverses with product that word in the free group, possibly infinity. Define
$$
          d(x,x')=\operatorname{cost}(x(x')^{-1})
$$
on each axis. A missing target $(x,y,z)$ has **three owners** if
$$
                 (a,y,z),\quad (x,b,z),\quad(x,y,c)                 \tag{1}
$$
are actual entries. They form a loose triangle with tips $a,b,c$. For this target let $L$ be one plus the maximum of the costs of the following three comparisons.
* Compare $x$ with $a$ using no entry containing $y,b,z,c$ (that is, avoiding all four vertices).
* Compare $y$ with $b$ avoiding $x,a,z,c$.
* Compare $z$ with $c$ avoiding $x,a,y,b$.

The prohibitions apply separately to the three proofs. Conjugators may also be taken to avoid the forbidden letters by retraction. Any one comparison together with the corresponding owner proves the target at cost at most $L$. This estimate also holds for integral cost by abelianization. In the word setting we use bi-invariance throughout, so no commuting of different axes is required.

Write $K=\mathcal N/n^4$ for the ordinary cube statistic including repetitions. For a choice of endpoint axis use the unscaled page counts $H_s(d)$ and $J_{st}=\sum_d H_s(d)H_t(d)$ of [eight fans §1](eight-fans.md), and put
$$
         R=1+\min_{\text{three axes}}\frac{\sum_{s,t}J_{st}^2}{n^8}
                   \ \le\ 1+K .
$$
Assume $|T|\ge\delta n^2$ for a fixed $\delta>0$ and $R=o(n)$. For every fixed $P\ge1$ there is $C=C(\delta,P)$ such that
$$
  \boxed{\quad
   \sum_{\substack{\text{missing three-owner targets}\\ L\le C R^{1/P}}}
           L^{-P}\ \gg_{\delta,P}\ \frac{n^3}{R} .
           \quad}                                                  \tag{2}
$$
In particular for **any** fixed $\epsilon>0$ there are $\gg_{\delta,\epsilon} n^3/R$ distinct targets with all three owners and word cost $O_{\delta,\epsilon}(R^\epsilon)$. They may be required to have all three tip pairs separately contained as tip pairs in $\gg_{\delta,\epsilon} n/R$ loose triangles apiece. There are $\Omega_{\delta,\epsilon}(n^2)$ such targets with pairwise disjoint sets of three owners, including $\Omega_{\delta,\epsilon}(n)$ with disjoint six-point supports. All owner and comparison entries can be required to lie in **any one** prescribed mark of density at least $\delta$ in a larger table with the stated moment bound, measuring $R$ in the larger table.

In the quadratic witness budget regime $K=o(n)$ follows from [ordinary scarcity §1](ordinary-scarcity.md) with its separate inputs. In particular (2) applies to any hypothetical dense configuration-free sequence under those inputs. The previous positive-density result for the three owners in [five and seven §6](five-seven.md) at bounded $K$ gives a sharper length and a diagram count. [Short triangles](short-triangles.md) gives bounded length in a high-density range at $K=o(n)$. Here no fixed bound independent of $R$ is asserted.

## 2. A short-distance packing from one endpoint statistic

Use the axis attaining the minimum, say $X$, and calculate $J$ **in the mark** $E$ on which the conclusion is desired. By nonnegativity the sum of its squares is at most $Rn^8$. We include all repeated pages. For a key $(u,v,w)$ the page
$$
              (s,p,t),\quad(u,p,l),\quad(v,q,l),\quad(w,q,t)
$$
expresses $s$ at cost four as the same word $wv^{-1}u$ for every page with this key. Indeed $sp=t^{-1}$ and $wq=t^{-1}$, while $up=vq$, as consequences of the four words. Thus $J_{ss'}>0$ implies $d_E(s,s')\le8$ in the mark. The cost follows by making the four substitutions, with one relator for each.

A key has at most $n$ pages by specifying $p$. At endpoint $s$ there are at most $d_s n^2$ pages by specifying its entry and the two free opposite coordinates, where $d_s$ is its degree. Hence the row sums of $J$ are at most $n^3d_s\le n^4$. The page total is the ordered rectangle count of the $YZ$ shadow and is at least $\delta^4 n^4$ by two Cauchy inequalities. Cauchy over the $n^3$ keys gives $\sum J\ge\delta^8 n^5$. For the claimed comparison $R\le1+K$ use $\operatorname{tr}J=\mathcal N$, $J\succeq0$ and $\|J\|_{\rm op}\le n^4$ on the ambient table.

Retain the $X$ points with row sum at least $\alpha n^4$, $\alpha=\delta^8/2$. They support at least $\alpha n^2$ entries by the degree bound. A set of these points with mutual distances strictly greater than 16 has disjoint row supports. Discard all $X$ points with $\sum_tJ_{st}^2>4Rn^7/\alpha$, costing at most $\alpha n^2/4$ entries. Each surviving row has support size at least $\alpha^3 n/(4R)$ by Cauchy. Thus the packing bound on the retained $X$ is $4R/\alpha^3$.

Now discard entries at $Y,Z$ vertices of degree below $\alpha n/8$ in the retained table, iteratively. This costs at most $\alpha n^2/4$, leaving at least $\alpha n^2/2$ entries. Keep the metric in $E$. For any pair of entries the triangle inequality for word cost gives
$$
              d_Z(z,z')\le2+d_X(x,x')+d_Y(y,y')
$$
and its rotations. For example $z$ is within one of $y^{-1}x^{-1}$. A set separated by more than 18 on $Y$ thus has at most $4R/\alpha^3$ members adjacent to each $z$, by comparing their $X$ points. Sum on $z$ and use the degree floor. The same holds for $Z$. The three packing numbers at separation greater than 18 in this subtable are at most
$$
                           m=32 R/\alpha^4.                         \tag{3}
$$

## 3. All three comparisons off the other axes

Apply [owner balls §§1–4](owner-balls.md) with $r_0=36$, $\eta=\alpha/4$ and (3). The retained pieces contain altogether at least $\alpha n^2/4$ entries. Their minimum scale satisfies $h\gg_\delta n/R\to\infty$ and in each one
$$
            h_j=h(r_j/36)^P,\qquad
            r_j/h_j\le36/h,\qquad r_j\ll_{\delta,P} R^{1/P}.        \tag{4}
$$
In each piece we have $\gg_{\delta,P} h_j^3$ distinct missing three-owner targets. For every ordered pair $x,a$ in its first part fix a comparison of cost at most $24r_j$ in $E$. Fix this pair and vary the target in (1). The coordinate $y$ determines $z$ and conversely by the matching at $a$. Then $b$ determines and is determined by $z$ in the matching at $x$, and similarly $c$ by $y$. Thus each of $y,b,z,c$ separately determines the whole target at fixed $x,a$. The fixed comparison has at most $24r_j$ entry occurrences. Their four prohibited incidences exclude $O(r_j)$ targets at this pair. Over the three axes the loss is $O_P(h_j^2 r_j)=o(h_j^3)$ uniformly by (4).

Moreover, there are only $O_P(h_j^2)$ possible tip pairs in each orientation. Discard all the loose triangles with a tip pair used fewer than $c h_j$ times within the piece. Choosing $c=c(\delta,P)>0$ small enough retains $\gg_{\delta,P} h_j^3$ targets, each with three individually frequent tip pairs. Here frequencies refer to the full list of loose triangles of the piece.

For every retained target $L\le1+24r_j$, so $L^{-P}\gg_P h/h_j$. By the load estimates of owner balls §4, summing over the pieces gives at least a constant times $h n^2$. This proves (2). Greedy selection with the same weights $1/h_j$ proves both disjointness statements. In particular with any fixed exceptional allowance $\rho n^2$, all but at most this many actual entries are each an owner at $\gg_{\rho,P} n/R$ qualifying targets, using constants depending on $\rho,P$. Otherwise work in the mark of deficient entries and apply the weighted estimate, since each target there uses three such entries.

## 4. Packing the proofs too

Fix $P$. There is a system of $\gg_{\delta,P} n^2/R^{1/P}$ distinct targets as in (2) such that the sets of entries used by **different** targets, including their three owners and all three comparison proofs, are disjoint. Greedily choose one target in the remaining mark of density at least $\delta/2$, deleting its owners and the entries in its three proofs. This costs $O_{\delta,P}(R^{1/P})$ entries at each step. The previous targets cannot recur by owner uniqueness. The rich tip-pair assertion still holds in the original mark. This does not claim that the three proofs for a single target are disjoint from one another. Within that target the comparisons avoid all three owners by §3.

Each target supplies a word proof for all eight triples on its six vertices, since each of the three possible letter changes has cost at most $L-1$. At an actual center start with cost one and change the necessary letters. In a free table all three tip pairs are missing, so exactly the three owners are occupied. More generally, if the number $N$ of unordered four-entry sets on at most seven points satisfies $N=o(n^3/R)$, the targets with an occupied tip pair are negligible in (2). Indeed each such target yields a four-set, with at most four choices of the original triangle per four-set. This exception can be excluded in all the preceding arguments by using the same hypothesis on the host. A short proof that a triple word vanishes still gives no entry at its tip pairs.

## 5. Removing even the three owners from the proofs

Here we use [clean ladders §§1–4](clean-ladders.md). Fix $0<\sigma<1$. Under the hypotheses of §1, fix any mark $E$ of size at least $\delta n^2$. There are $\gg_{\delta,\sigma} n^3/R$ distinct originally missing three-owner targets with the following simultaneous properties.

* Their three actual owners lie in $E$. Each of the **eight** triples on the resulting two letters per axis has at least $n^{1-\sigma}$ word proofs of length $O_{\delta,\sigma}(R^{\sigma/3})$ in $E$.
* None of these proofs uses any entry meeting the six vertices in **two or more** positions. For a fixed target the proofs can be chosen entry-disjoint, including across all eight triples. In particular removing all three owners does not destroy any of them. There is no vertex-disjointness assertion for the interiors of the composite proofs.

To see this take a subtable $E_0$ of size at least $\delta n^2/2$ in which each entry has a reserve of $\gg n^{1-2/k}$ clean ladders in $E$, pairwise disjoint away from this entry, with $2/k<\sigma/3$. Apply §§1–3 to $E_0$ using $P=3/\sigma$ and the original $R$. For each of the eight words choose its proof in $E_0$ from an owner by up to three comparisons. There are $O_{\delta,\sigma}(R^{\sigma/3})$ relator occurrences in each proof. Replace each occurrence separately by a ladder on the other $4k-1$ slots. For that occurrence exclude all off-entry vertices in the set of six and all off-entry vertices in any previously used substitution for this target (also exclude vertices of the entries already replaced, outside the current entry). The total number excluded per choice is
$$
          O_{\delta,\sigma}(n^{1-\sigma}R^{\sigma/3})
                       = o(n^{1-2/k}).
$$
Each excluded vertex kills at most one ladder. Since the new slots meet the replaced entry in at most one vertex each, all the asserted avoidances follow. Conjugating the substitutions does not add to the cost. The proof works with ceiling rounding in the number of copies.

In particular, after any common removal of fewer than $n^{1-\sigma}$ entries, the derivations for all eight words still exist at each of these targets, whether or not its owners survive. This applies to arbitrary thinning of the proof support at that budget, not to the unrelated question of occupying a tip pair.

# Small support of the outer triples in a projection

[PROOF, provisional hand proof for independent audit] The seven- and eight-block step below uses graph triangle removal on a matching decomposition. It does not use a metric approximation, holes at the outer points, a bound on a sign norm, or a four-block estimate. The four- and five-block conclusions will use different inputs. Compare [the six-block identity §4](six-block-ledger.md) and [mixed incidence §5](mixed-incidence.md).

## 1. A fixed palette in links

Fix $2\le t<r$, $s=r-t+2$, a positive integer $\Lambda$, and positive constants $\beta,L$, with $L\ge1$. In an $r$-uniform family on $n$ points assume each $t$-set lies in at most $\Lambda$ blocks. At each of at least $\beta n^{t-2}$ distinct $(t-2)$-sets $U$ suppose one can do the following in the link (delete $U$ from the blocks through it).

* Choose at least $\beta n^2$ distinct link blocks. In each choose one triple, in three disjoint vertex parts $X,Y,Z$ in that order. The triples form a partial Latin table $D$, padded to order $n$.
* In $D$ the loose triangles
$$
     A=(a,j,v),\qquad B=(i,b,v),\qquad C=(i,j,c),
       \qquad i\ne a,\ j\ne b,\ v\ne c                         \tag{1}
$$
use at most $L n^2$ distinct outer triples $\omega=(a,b,c)$, also called tips. Nothing is assumed about cells on $ab,ac,bc$.

There is a subfamily of size $\Omega(n^t)$ in which every subset of fixed positive density gives, for **each fixed** $k\ge4$,
$$
 \boxed{\quad\Omega(n^{t+\lfloor k/3\rfloor})
  \text{ distinct sets of } k\text{ blocks on at most }
            (r-t)k+t+1\text{ points}.\quad}                       \tag{2}
$$
Consequently one colour in any fixed finite colouring works for all these sizes. This means the colour choice may depend on the colouring and $n$ but need not depend on $k$. Constants can depend on all fixed parameters. For $k\ge6$ the span can be required to be **exact**, with all blocks covered by loose triangles in the link. At $k=4,5$ we assert only the upper bound. Even in the projected binary addition table a four-cell witness can have span six.

First reduce to linear links. A chosen block conflicts with at most $\binom s2(\Lambda-1)$ others on a pair. Keep a linear subfamily by greedy colouring, losing only a constant factor. The support restriction persists. Take the union of the corresponding original blocks over the retained links. Each is used at most $\binom r{t-2}$ times, so the union has size $\Omega(n^t)$. Any subset of size $\gg n^t$ includes $\gg n^2$ chosen blocks at each of $\gg n^{t-2}$ of these links by summing incidences. Use a largest colour class of the union for the colouring conclusion.

In such a dense subtable there are $\gg n^3$ loose triangles (1). Indeed the three shadows contain an edge-disjoint graph triangle per cell and hence cubically many graph triangles by [triangle removal](https://arxiv.org/pdf/1006.1300#page=3). Except for the $O(n^2)$ original ones the three edges come from distinct cells and give (1), with $i,j,v$ the graph triangle. This proof works in every fixed positive-density restriction, with a constant depending on its density. Thus in each such restriction $D'$,
$$
                  n^{-4}\sum_\omega m_{D'}(\omega)^2\gg 1/L
$$
by Cauchy, with $m$ the count in (1). By [the chart argument §5.1](prism-chart.md) this gives $\Omega(n^4)$ grids for fixed $L$. Apply [grid crosses](grid-crosses.md) and [grid five](grid-five.md) with one colour **inside the dense subtable**. This gives $\Omega(n^3)$ projected sets at each of sizes four and five. Each set lifts to distinct blocks on at most
$$
           (t-2)+(k+3)+k(s-3)=(r-t)k+t+1
$$
points. The lifting is injective at a given $U$ and has bounded multiplicity across $U$. The proof for $k\ge6$ is given next and is independent of these local chart and grid results. For those sizes $U$ is unique since the link contains a loose triangle. Relative to [the grid criterion](grid-ramsey.md), the exponent first increases at $k=9$ and is never lower for $k\ge4$. The input in this note is more restrictive than merely having many grids.

## 2. Two simultaneous extensions without holes

Work in one linear $s$-uniform link. We need only a specified **list** of $\ge\alpha n^3$ distinct occurrences (1) with $\le L n^2$ tips in the chosen projection. The list might for example be inside one colour. We retain all the ambient projected cells in that colour for interpreting the constructions.

First independently mark each vertex active or residual with equal probability. Keep a block precisely when its chosen triple is active and all $s-3$ other points are residual. Each listed occurrence survives with probability $2^{-(3s-3)}$ since its three blocks already meet pairwise at their displayed intersections and the link is linear. Choose a split retaining $\ge 2\lambda n^3$ occurrences, $\lambda=2^{-(3s-2)}\alpha$. Drop tips with fewer than $\lambda n/L$ surviving occurrences, losing at most $\lambda n^3$. Write $m_\omega$ for the remaining sizes. All later choices are in the same split.

Fix $a$. The pair $(i,j)$ determines the occurrence. Indeed $a,j$ fix $v$, then $i,v$ fix $b$ and $i,j$ fix $c$. For a given tip any of $i,j,v$ determines the entire occurrence by partial Latin uniqueness. Thus each tip is a matching on the $i,j$ axes. Put a graph triangle $(i,j,\omega)$ for every occurrence in three disjoint parts. All its edges are private among these generating triangles.

Any nongenerating triangle $(i,j',\omega)$ of this graph gives two distinct occurrences $T,T'$ at $\omega$ with internal vertices $(i,j,v),(i',j',v')$. Its edge $(i,j')$ comes from a third occurrence in the list at the same $a$, necessarily with symbol $v'$ on $(a,j')$. Consequently it gives **both**
$$
                    E=(i,j',z),\qquad F=(i,d,v')                 \tag{3}
$$
in the projected subtable. Here $z\notin\{v,v',c\}$ by the occupied pairs $(i,v),(j',v'),(i,c)$. Likewise $d\notin\{j,j',b\}$ by the pairs $(i,j),(j',v'),(i,b)$. The ordered pair $T,T'$ recovers the graph triangle. Conversely the two projections in (3) and their blocks are fixed by the ordered pair whenever they exist.

For fixed $L$ this gives $\Omega(n^4)$ ordered pairs. For explicit dependence, partition the tips at each $a$ into disjoint batches of size at most $n$. Build the graph separately in each batch. There are at most $(L+1)n$ batches, each with at most $n^2$ generating triangles. At least $\lambda n/2$ batches have at least $\lambda n^2/(2(L+1))$ generators, by bounding the contributions of all smaller batches. No ordered pair is counted in two batches. Padding to $3n$ vertices, one has to delete more than $\lambda(3n)^2/(36(L+1))$ edges to make any of those graphs triangle-free. Apply graph triangle removal, then subtract the at most $n^3$ generators in total. See §4 for varying $L$.

## 3. Exact span after lifting

Any fixed point outside $\omega$ belongs to at most three listed occurrences at $\omega$. Choose the arm containing that point. The point together with the arm's outer point determines the block by linearity, hence the displayed cell and the occurrence. In particular at most $O_s(n^3)$ ordered pairs from §2 have an extra meeting between the old triangles off the three pins. Here and below a pin means one of $a,b,c$.

We may discard an additional $O_s(n^3)$ ordered pairs to ensure that the two blocks in (3) introduce no unwanted residual intersections. For $E$ the old blocks through $i$ or $j'$ need no check, by linearity. Only $A$ and $B'$ remain. For an intersection at a residual point of $A$, fix $T$ and that point. Together with $i$ it determines $E$, hence $j'$ and $T'$. For $B'$ fix $T'$ and the point, using $j'$ to recover $E$ and then $i,T$. For $F$ the only old blocks left to check are $A$ and $C'$. Use $i$ and $v'$ respectively in the same two counts. Finally $E,F$ share $i$ so have no other meeting. The active split rules out any coincidence of a residual point with a displayed one. This proves the claimed loss even if the original projection did not separate the three chosen points from the rest of the host.

Take $k=3h+u$, $h\ge2$, $u=0,1,2$. On a clean ordered pair retain the first $u$ of $E,F$. The six original blocks span $6s-9$ points and each extension adds exactly $s-2$. Also $E,C,C'$ form a loose triangle and so do $F,B,B'$. Choose $h-2$ more occurrences at $\omega$, avoiding all points already used off $\omega$. Each adds three blocks and $3(s-2)$ points. At each selection at most $3sk$ options are forbidden by the point bound above. For $3sk\le\lambda n/(2L)$ there are at least
$$
                \binom{\lfloor\lambda n/(2L)\rfloor}{h-2}          \tag{4}
$$
unordered choices by greedy selection and division by $(h-2)!$. All blocks are covered. At a fixed link, to recover a description from the final set assign the six ordered initial roles and the $u$ extensions in at most $k^8$ ways. Even when omitted, the extensions in (3) are determined. The rest of the set splits uniquely into its triples by connected components after removing the pins from the remaining blocks. The occupied cells in each triple identify its three roles. Thus the loss in converting the count to sets is at most $k^8$. For fixed $L,k$ we get $\gg n^4 n^{h-2}=n^{2+h}$ sets in one link, proving (2).

## 4. A quantitative form for seven and eight

Write $\operatorname{tw}(1)=2$, $\operatorname{tw}(j+1)=2^{\operatorname{tw}(j)}$ and $\log^* n=\min\{j:\operatorname{tw}(j)\ge n\}$ for $n>1$. By [Fox, Theorem 1](https://arxiv.org/pdf/1006.1300#page=3) applied with $H=K_3$ and deletion fraction $\lambda/(36(L+1))$, the number of clean ordered pairs in §§2–3 is bounded below by
$$
      \frac{c_{\alpha,s} n^4}
       {\operatorname{tw}(\lceil C_{\alpha,s}+C\log_2(L+1)\rceil)}
                         -O_s(n^3).                              \tag{5}
$$
Indeed the height for triangles is linear in the logarithm of the reciprocal deletion fraction. Changes of log base, rounding and the fixed factor for unordered copies are harmless. Here $C$ is absolute. Multiply the positive part of (5) by (4) and divide by $k^8$ for a finite lower bound in one link.

In particular, for a sufficiently small absolute $c>0$ and $1\le L\le 2^{c\log^* n}$, the tower in (5) is $n^{o(1)}$. Its height is eventually at most half of $\log^* n$, so its logarithm is $o(\log n)$ by the preceding level lower bound on $n$. Thus the exact covered conclusion of (2) holds with exponent $t+\lfloor k/3\rfloor-o(1)$ for every fixed $k\ge6$ at this scale. This conclusion about growing $L$ does not include $k=4,5$.

A different use of the list formulation is independent of host support. If a positive fraction on the $n^3$ scale of the occurrences in one projection have $m\ge n/2^{c\log^* n}$, the number of tips carrying them is at most $2^{c\log^* n}n^2$. Apply (5) to these occurrences themselves. Thus for **either** seven or eight blocks, a count $O(n^{4-\xi})$ of exact covered sets for any fixed $\xi>0$ forces $o(n^3)$ occurrences on these high tips. This is a contrapositive at the indicated size, with no inference from the four-block count alone.

## 5. More diffuse supports and other sizes

Suppose now that one link as above has at least $\alpha n^3$ listed occurrences carried by at most $n^3/B_0$ tips, $B_0\to\infty$. Without a condition on the rate, for each fixed $k=6$ or $k\ge9$ one gets
$$
            \Omega_{\alpha,s,k}(n^3 B_0^{\lfloor k/3\rfloor-1})    \tag{6}
$$
exact covered sets in this link. This extends [six-block ledger §4](six-block-ledger.md) beyond multiples of three. Here are details of the lift from [mixed incidence §§1–3](mixed-incidence.md).

Split vertices into three classes independently with equal probability. Keep an occurrence if $a,b,c$ are in the first, $i,j,v$ in the second and all other points in the third. Keep as cells all projected blocks with exactly one first-class displayed point, two second-class displayed points and only third-class points elsewhere. The occurrence probability is $3^{-(3s-3)}$, so we may fix a split with $\gg_{\alpha,s} n^3$ retained. In particular the required outer holes now hold **in this subtable**. Let $M=n^{-3}\sum m^2$ on the retained list. Then $M\gg_{\alpha,s}B_0$ by Cauchy. There are at least $n^3 M/8$ records at tips of size at least $M/2$ for large orders, a record being two unordered distinct occurrences at one tip. Delete records with an off-tip coincidence between their two occurrences at cost $O_s(n^3)$ by §3. Prune at degree $M/64$ on the four slots of mixed incidence (3). There are at most $2n^3$ slots, so $\gg n^3M$ records survive. Within each, the six blocks have the clean intersections of §3.

Begin with such a record. If $k=3h$ use $h-2$ more single occurrences as in §3. For $k=3h+u$, $u=1,2$ and $h\ge3$, add one record at the same $b$ using, respectively, two fixed central cells $B,B'$ or one central cell $B$ and the label $j'$ from the other occurrence. These are surviving slots. At least $M/64$ records are available at distinct tips. Fix one of the indices in the slot. Each specified new $a$ or $c$ costs at most one record by partial Latin uniqueness. At a fixed central cell with $b$ the opposite label determines the new $a,c$. At a fixed label and $b$ the opposite central cell likewise determines $a,c$. Thus one can avoid the old off-slot indices and outer points at bounded cost. The first and second classes separate the outer and inner points. The resulting increments in projected edges and vertices are both $3+u$, as in mixed incidence.

For the additional third-class exclusions, every new arm contains a fixed old displayed point. At a fixed central cell these are the two inner points of that cell, and at a fixed label both arms contain that label. A new central cell in the mixed slot contains $b$. Each such new block, if specified, determines its new occurrence by its fixed partner index and the Latin property. For example, at a fixed label, one arm fixes $i$ or $v$ and hence the central cell through $b$. At a fixed central cell an arm fixes the label. The full record then follows by the matching property at the tip. A forbidden third-class point and the fixed old point specify the block, so all these exclusions cost $O_s(1)$ choices for this step. Within the new record cleanliness was imposed before pruning. Hence there are $\gg M$ choices adding $3+u$ blocks and $(3+u)(s-2)$ points. Complete with $h-3$ single occurrences on the starting tip avoiding every used point off its pins. This proves (6) by bounded description multiplicity for fixed $k$. All necessary incidences are selected from the original list. The argument for (6) alone gives no $k=7,8$ estimate.

If the starting condition instead gives $\gg n^3$ **unprojected** loose triangles with one chosen triple of private points each on $\le n^3/B_0$ tips in a linear link, one may first project. Orient the three arms per triangle. Independently at each block pick an ordered triple of distinct points uniformly. Require the exact three prescriptions in (1), assigning each outer point to its prescribed arm and each intersection to its prescribed role. Independently split the point set into the three displayed parts and require the six assignments in (1). Each triangle passes with probability $(s(s-1)(s-2))^{-3}3^{-6}$. Keep the valid cells of the projection. Thus a constant fraction of the list can be kept, and at most six orderings per tip arise. This also applies in §§2–4 after a constant adjustment of $L$.

## 6. Why use a projection?

If $s\ge4$ and a linear link has $\gg n^3$ loose triangles, the set of **all** choices of private triples already has size $\Omega_s(n^{5/2})$ with the constant also depending on the triangle density. To see it, order the arms and take one private point $b,c$ in the second and third arms. Write $d(b,c)$ for the number of possible private points of the first arm. The number of ordered triangles at $b,c$ is $O_s(n)$, by specifying the meeting point of arms two and three, recovering those blocks, then choosing the other two intersections in them. It is also $O_s(d(b,c)^2)$. There are at least two private points on the first arm. Choose two, recovering its block, and choose its two intersection points, recovering the remaining blocks using $b,c$. The minimum of the bounds is $O_s(\sqrt n\, d(b,c))$. Summing gives the claim.

The projection condition can hold even for those uniformities. For instance, take any of the [additive link examples](grid-ramsey.md) over characteristic two, choosing just one chart triple per block and a positive fraction consistent with a three-partition. In separately reindexed coordinates $x+y=z$, (1) forces $a+b=c$ by adding the three equations. Hence there are at most $n^2$ tips in the projection. This includes affine lines over any fixed even field of order at least four, projective lines over even fields (including binary projective triples), the binary affine planes in their point links, and the sublines over even fields of order at least four in their point links. In particular the projective $S(2,5,(4^m-1)/3)$ and the subline $S(3,5,4^m+1)$ qualify. This calculation does not work for the affine $S(2,5,5^m)$, whose four- and five-block conclusions still follow from its additive chart. These are examples of the hypothesis, not a necessity statement or a claim of optimality in groups.

## 7. A proof for four and five without a metric group

[PROOF, provisional hand proof] The following replaces the chart argument in §1. It also gives a quantitative obstruction for pairs of tips. Use the notation of [joint box labels §1](joint-box-labels.md). In this section the two input parts are rows and outputs, and the entry is the label. Write $E(x,u)=b$ in that convention. In particular $m_E(y,u,b)$ below uses the tip coordinates in this order.

Take the marked boxes of [synchronized boxes §§1–3](synchronized-boxes.md), marking in the table's own shadow. Write $\lambda$ for an anchor. Its sides consist of pairs $(x,f x)$ and $(u,g u)$ with both coordinate projections injective on each side. Suppress $\lambda$ on the partial injections $f,g$. In the marked subtable $H_\lambda$ on first coordinates the two entries are
$$
      D(x,u)=E(x,u)=E(f x,g u),\qquad C(x,u)=E(x,g u).              \tag{7}
$$
In particular $C,D$ are separately proper. Put
$$
   \mu_\lambda(b,e)=\#\{(x,v)\in H_\lambda:(D,C)(x,v)=(b,e)\},
   \qquad J=n^{-6}\sum_{\lambda,b,e}\mu_\lambda(b,e)^2 .
$$
There are at most $n^3$ anchors. Count the corners in the marked subtable
$$
   D(x,u)=D(y,v)=s,\qquad (D,C)(x,v)=(b,e),                      \tag{8}
$$
with all three positions marked. Require $x\ne y$ and $x\ne f y$. If the ordinary Latin octahedron density $\nu_E\ge\delta>0$, there are at least $\kappa(\delta)n^6$ such anchored corners for all large orders. Indeed the graph removal arguments in (2)–(4) of [synchronized boxes](synchronized-boxes.md) give $\gg_\delta n^3$ marked boxes of area $\gg_\delta n^2$ and $\gg_\delta n^3$ corners in each. For fixed $y,u$ the specified $x$ determines $s,v$, so the two exclusions cost at most $2n^2$ per box.

Here is the useful second reading of the same corner. There are **two actual loose triangles** in $E$,
$$
 \begin{array}{c|ccc|c}
       &\text{first}&\text{second}&\text{third}&\text{tip}\\\hline
   1 &(x,u,s)&(y,v,s)&(x,v,b)&(y,u,b)\\
   2 &(x,u,s)&(f y,g v,s)&(x,g v,e)&(f y,u,e).
 \end{array}                                                       \tag{9}
$$
Indeed $x\ne f y$ gives $u\ne g v$ by the matching at $s$. We do not require the two triangles to be disjoint or either tip to have missing pairs. For each of the two rows separately an ordered occurrence and the anchor recover the corner, using the two injections in the second row.

### 7.1. A finite inequality

For each anchor, choose any nonnegative weights $w_\lambda(y,u,b,e)$ with
$\sum_{b,e}w_\lambda(y,u,b,e)^2\le1$ at every $y,u$. Then
$$
 \boxed{\quad n^{-6}\sum_{\text{anchored corners (8)}}
               w_\lambda(y,u,b,e)\ \le\ \sqrt J .\quad}            \tag{10}
$$
In fact let $N_\lambda(y,u,b,e)$ count the corners with those data. For given $x,v$ and $y,u$ the rest of (8) is forced, so $N_\lambda\le\mu_\lambda(b,e)$. For fixed $x,v$ and $s$ the matching recovers $y,u$. Hence $\sum_{y,u}N_\lambda(y,u,b,e)\le n\mu_\lambda(b,e)$. In total
$$
            \sum N_\lambda^2\le n\sum\mu_\lambda^2=n^7J,
                  \qquad \sum w_\lambda^2\le n^5 .
$$
This proves (10) by Cauchy. These inequalities are finite, with no density assumption. The weights may depend on the full table and on the anchor, and the same proof permits signed weights with absolute value on the total sum.

For any ambient partial Latin table $E^+\supseteq E$ of the same order, set
$$
        w_\lambda(y,u,b,e)
           =\frac{\sqrt{m_{E^+}(y,u,b)m_{E^+}(f y,u,e)}}{n}.        \tag{11}
$$
The sum of multiplicities at either fixed pair of tip coordinates is at most $n$, since the repeated entry $s$ and that pair determine the triangle. Thus (11) is admissible. In particular if $K(E)=o(n^4)$ then $J=o(1)$ by [joint box labels §2](joint-box-labels.md), and (10) shows that the two tips of (9) cannot **both** have linear multiplicity at more than $o(n^6)$ anchored corners, even in the larger table. This statement remains useful when $\nu_E$ stays positive. It does not force both multiplicities to be small.

### 7.2. A small support with exceptions

Suppose $\nu_E\ge\delta$, and apart from at most $\varepsilon n^3$ loose triangles of $E$, all tips are in a list $\mathcal U$ of size at most $L n^2$. The tolerance $\varepsilon$ can depend only on $\delta$. Write $d(y,u)=\#\{b:(y,u,b)\in\mathcal U\}$. In (9) at most $2\varepsilon n^6$ corners have a tip outside its list by the separate injections. At most $2Ln^6/M$ corners have $d(y,u)>M$ or $d(f y,u)>M$, since $f$ is injective and for each pair there are at most $n$ choices per anchor. Choose $\kappa\le1$ as above, $\varepsilon\le\kappa/8$, $M=8L/\kappa$. On the remaining at least $\kappa n^6/2$ corners use weight $1/M$ in (10), supported on the two lists at pairs with both degrees at most $M$. The squared weight budget holds pointwise. It follows that
$$
                      J\ \ge\ \kappa^4/(256 L^2).                 \tag{12}
$$
For fixed $L$ this gives positive grid density by joint box labels §2. Hence [grid crosses](grid-crosses.md) and [grid five](grid-five.md) apply for arbitrary fixed finite colourings. No assertion about $K(E)$ from $J$ at a vanishing scale is needed.

In §1 with no exceptions, use $\nu_E\gg L^{-2}$ by [prism overlap (2)](../prism-overlap.md) and the dense triangle count. This proves precisely the missing grid step using graph triangle removal and finite inequalities alone. The transfer from grids to four and five still uses hypergraph removal. For a tolerance in this application one may first require $\varepsilon$ to be less than half the dense triangle lower bound, then use the resulting fixed octahedron lower bound to choose it smaller if needed. The list argument requires control in the same table as (9). It does not replace the single-tip theorem **inside an arbitrary metric chart** in [prism chart §5](prism-chart.md).

### 7.3. Follow-up

[Box tip transfer](box-tip-transfer.md) now only needs a positive fraction of the $n^6$ triangle count on first projections of ordinary **unmarked** boxes to lie on bounded lists, which may depend on the box. It uses two different indices and recovers (9) in a composition, with just the $(x,v)$ mark. It gives a graph-only proof of the hereditary-prism criterion independent of the metric argument.

## 8. Finite tests

[DATA] [check_outer_support.py](check_outer_support.py), seed 1157758, used 30 binary tables and restrictions of orders 4, 8 and 16, with up to two extra points per block from field-linear forms or random pairings of disjoint cells. There were 27,582 occurrences and 255,963 ordered pairs with the required third occurrence. Of these, 86,173 had an extra meeting between the old triangles. The four additional charging tests recorded 368, 378, 370 and 372 hits respectively. There were 168,310 clean ordered seeds, each checked at sizes six to eight. Further tests gave 37,827, 33,916 and 33,972 single extensions, and 55,839 and 102,513 clean slot extensions of increments four and five. In 20,246 tested slot comparisons the two records admitted no common outer/inner split. In all 20,246 of those comparisons the putative increment failed. This part explicitly tests the necessity of tracking the split for the given inference, without asserting a universal obstruction to other proofs.

[DATA] [check_tip_corners.py](check_tip_corners.py), seed 1157759, covered 40 full and restricted tables including noncommutative groups. The 6,606 anchors gave 896,334 corners, of which 723,239 had two different labels $b,e$ and 79,152 showed strictly greater ambient multiplicity for the second tip. The integer tests checked both separate injections, the two bounds on $N$, the squared moment inequality and 236 list cutoffs. The supplementary geometric-mean test rounds each square root down to six places. The symbolic estimate (10) has no rounding error. None of the finite tests supplies an asymptotic counting constant.


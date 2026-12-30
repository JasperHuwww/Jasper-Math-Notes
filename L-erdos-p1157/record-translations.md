# A necessary intermediate multiplicity inside a metric chart

[PROOF, provisional hand proof] We apply [record projections](record-projections.md) to a **single dense mark on the three cells sharing the two output symbols**. We do not glue approximate groups on different marks. The resulting lower bound on repetitions uses the same $m$ as [record classes](record-classes.md), including when this is $o(n)$. We then get restrictions on conjugation in the metric group.

## 1. Choosing a common mark before assembling the records

Take the hypotheses and the positive triangle list of record classes §1. Then we can make the choices in that note so as to obtain $\Omega(n^4)$ records
$$
 (a,i,t),(x,j,t),(x,i,v),\quad
 (a,l,u),(p,j,u),(p,l,v),\quad(p,i,w)                            \tag{1}
$$
where $(x,i,v),(p,l,v),(p,i,w)$ all lie in a **single** subtable with a bi-invariant metric group and maps
$$
                 d(X_b Z_c,Y_s)\le \eta \quad ((b,s,c)
                      \text{ in the subtable}),                   \tag{2}
$$
with distinct points in each part separated by at least one. We can take $\eta=1/256$ or the reciprocal of any larger fixed integer. The chart and the density constants may depend on that integer.

To see this, give the third cells $(x,i,v)$ weight equal to their number of uses divided by $n$. Weights are bounded by one and have mean bounded below in full cell units. Keep a dense set with weights at least a fixed positive number and with $|D_i|\ge\delta n$ for fixed $\delta>0$. The latter follows already from the weights, since $j$ determines the rest at a third cell. By [neighbour octahedra (2)](neighbour-octahedra.md) that mark has an ordinary octahedron count bounded below in units of $n^5$. Use the actual table with rows and symbols as inputs and labels as entries. [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) gives (2) on a dense subset. Their proof of separation uses distinct generators within each part, as discussed on [p. 11](https://arxiv.org/pdf/1904.08732#page=11). Restrict the original list to these third cells. By the weight threshold this leaves $\gg n^3$ occurrences.

Only now apply record classes §§2–4. In the graph at fixed $j$, the seventh cell comes from the edge joining $p$ and $i$ and so is another third cell. Thus all three cells asserted above belong to the same chart, even when the class partitions for the first cells are entirely different. In particular no condition is imposed on the two middle cells or the two first cells by (2).

## 2. A lower bound for ordinary octahedra in a projection

Work on a fibre $\omega=(t,u,A,J_0)$ from that construction, padding all four parts to size $M=\Theta(m)$. We use any sublist of size $\ge\delta M^2$, writing $L(i,v)=w$ for its projected table and $l=l_i=M_u T_i t$. The following lower bound only needs (2) at the two cells on row $p$. Set
$$
     D_i=Y_{l_i}^{-1}Y_i,\qquad
                   d(Z_w,Z_v D_i)\le 2\eta .                     \tag{3}
$$
Within a single $i$ the map $v\mapsto w$ is a partial injection. **Different rows may carry the same $D_i$.** We claim that the ordinary octahedron count of this table, using $w$ as the entry, satisfies
$$
                     \mathcal O\ge c_\delta M^5.                 \tag{4}
$$
For each pair of rows $a,b$ use the partial injection $\pi_{a,b}$ of record projections §3, carrying $x=L(a,v)$ to $y=L(b,v)$ at a shared column. Every such arrow satisfies
$$
                 d(Z_y,Z_x D_a^{-1}D_b)\le 4\eta .
$$
The sum of domain sizes over ordered pairs is at least $\delta^2 M^3$ by Cauchy over column degrees. Keep pairs with domain size at least $\delta^2 M/2$, retaining at least $\delta^2 M^3/2$ arrows. Take a maximal $1/8$-separated collection of their right translations $D_a^{-1}D_b$, using one pair as representative of each. The representative graphs of arrows are disjoint by $8\eta<1/8$, so there are at most $2M/\delta^2$ representatives. Assign every retained pair to a representative at distance at most $1/8$.

Within each class, on every common argument, the maps have identical outputs by $1/4+8\eta<1$ and separation on the symbol part. For each class and ordered pair of arguments count the maps defined on both. These counts sum to at least $\delta^4 M^4/4$ by Cauchy over the row pairs. The sum of their squares is bounded above by $\mathcal O$ by the agreement identity (7) of record projections. Cauchy over at most $2M^3/\delta^2$ positions proves (4), for example with $c_\delta=\delta^{10}/32$.

## 3. The lower and upper tails on the same fibre

Write $h_\omega(v,w)$ for **own** record multiplicity on any sublist, with no chart changes. For every fixed $H$ we have
$$
 \sum_{\omega,v,w:\ h_\omega(v,w)\le H} h_\omega(v,w)=o(n^4),
 \qquad
 \sum_{\omega,v,w} h_\omega(v,w)^2=o(n^4 m).                     \tag{5}
$$
The first assertion follows by taking just the indicated sublist. A positive mass would yield a sequence of fibres with $\gg M^2$ records and vanishing normalized star count (2) of record projections, by the total error estimate there. Equation (4) contradicts the $o(H M^5)$ upper bound for fixed $H$. The second assertion is [record classes (7)](record-classes.md). Thus on every positive-mass thinning the own multiplicity tends to infinity and its ratio to $m$ tends to zero, in occurrence probability. Restricting to one representative of every output pair shows that there are $o(n^4)$ different keys $(\omega,v,w)$, even if some individual multiplicities diverge very slowly.

There is an alternative description inside any dense sequence of these fibres with normalized star count tending to zero. A fixed number of subsets of diameter $\le 1/4$ in the $D_i$ values accounts for $o(M^2)$ records. In fact one such subset determines $w$ from $v$ by (3), giving only $M$ pairs. The triangle-removal argument of record classes §5 works on a single such sequence by the star bound. Conversely, for a typical used $i$ the ball of radius $4\eta$ at $D_i$ contains a diverging number of used rows, since the $h_\omega(v,w)$ rows contributing to a fixed pair have their $D$ values within this distance. In these statements a row is sampled by its records. There is also the left version on $j$, using $x_j=T_j t$ and $p_j=T_j u$.
$$
       E_j=X_{p_j}^{-1}X_{x_j},\qquad
                       d(Z_w,E_j Z_v)\le2\eta .                  \tag{6}
$$
The required $j$ values at a specified pair are distinct by the keys.

## 4. A noncommutative restriction

At an incidence $(i,j)$, the two real cells with symbol $v$ give
$$
       d(Y_{l_i}Y_i^{-1},\,X_{p_j}X_{x_j}^{-1})\le2\eta.          \tag{7}
$$
There is a single group element $d_0$ and a further $\gg_\delta M^2$ incidences for which the first expression lies within $4\eta$ of $d_0$ and the second within $6\eta$. Indeed two $i$ rows sharing a $j$ have first expressions within $4\eta$. Choose one row with a sum of shared degrees at least $\delta^2 M^2$ by Cauchy. Take all rows sharing a column with it and all their incidences. Use its first expression as $d_0$.

Thus on this positive sublist
$$
   D_i\simeq Y_i^{-1}d_0^{-1}Y_i,\qquad
   E_j\simeq X_{x_j}^{-1}d_0^{-1}X_{x_j},                         \tag{8}
$$
at respective distances at most $4\eta,6\eta$. In each part no bounded number of balls of radius $1/16$ in these conjugates can cover a positive fraction of the records, since $1/8+12\eta<1/4$ in §3. Yet a typical contributing conjugate has diverging multiplicity in its ball of radius $16\eta$, by (5), (3), (6) and (8) on the sublist. The order of multiplication matters. Simply identifying $Y_i^{-1}Y_{l_i}$ with $Y_{l_i}Y_i^{-1}$ would incorrectly remove the conjugation.

In particular no dense third-cell mark of positive occurrence weight can have (2) in an abelian group or in groups with uniformly bounded conjugacy class sizes. This conclusion uses the **upper** tail in (5) alone after (7), not the external inverse result. The latter is used to guarantee a chart in some group and hence a place to apply the **lower** tail.

## 5. Scope

For the ungrouped version take $\omega=(t,u)$ and $M=n$. The same arguments through (8) apply under the sole half-regime hypotheses $N=O(n^2)$ and a positive-density symmetric graph of negligible unsigned pairs. Indeed the initial triangles exist by [block diagonal §2](block-diagonal.md). After the chart restriction, retain tips of own multiplicity at least $\alpha n$ by [pair Gram (3)](ramsey/pair-gram.md). At fixed $j$ their number is $O(n)$, since each has at least $\alpha n$ representations and there are at most $n^2$ occurrences there. Apply the graph of record classes §4 directly. The charges of record projections §1 now have $m=n$. This ungrouped window gives no information at a smaller scale. The local statement above uses the four compatible class tables to ensure both output axes have size $O(m)$.

[OPEN] We have not proved that a metric group supplying these charts must have uniformly bounded conjugacy classes. Nor has a finite abelian template of the kind required in neighbour octahedra §4 been obtained. The class table grids in [three-axis tiles](three-axis-tiles.md) and the missing mixed grids in the *record projection* are counts in different tables.

## 6. A growth requirement at variable multiplicity

Keep the same dense sequence of fibres as in §3. Suppose a sublist has at most $H$ indices at each output pair, allowing $H$ to grow. For any fixed $K$ take any $K M/H$ balls of radius $1/8$ in the metric group. Denote their union by $U$. Then on this sublist
$$
      \sum_{a,b:\ D_a^{-1}D_b\in U}
                         |\operatorname{dom}\pi_{a,b}|=o(M^3).     \tag{9}
$$
In particular this is a bound on shifts actually observed across two rows at a shared column, with no uniformity assumption on the row labels.

Indeed if the left side is $\gamma M^3$, assign each counted pair to one of the balls. As in §2, common inputs within a ball have identical outputs. For each ball and ordered pair of arguments count the maps defined on both. Cauchy first over at most $M^2$ pairs of rows and then over at most $K M^3/H$ counts gives
$$
                           \mathcal O\ge\gamma^4 H M^5/K.
$$
Now use [record projections (6)](record-projections.md). The colouring there is essential if $H$ diverges.

For example, after passage to (8), consider any $s=s(M)\ge1$ and a set of $s$ centres of balls of radius $1/32$ containing all the $D_i$ on a positive sublist. Assume each ball of radius $4\eta$ contains at most $K_0 M/s$ used indices, and that the ordered quotients of the $s$ centres admit a cover by $K_0 s$ balls of radius $1/16$, for fixed $K_0$. These conditions cannot hold together. In fact (3) bounds each output multiplicity by $H=\min(M,\lceil K_0 M/s\rceil)$. Since there is a used index, $s\le K_0 M$. Hence $K_0s=O_{K_0}(M/H)$. The covers would put every active quotient $D_a^{-1}D_b$ in the union of (9) by bi-invariance. But the sum of all domain sizes is $\gg M^3$ by the column degree bound. This rules out a uniformly spread family of directions of bounded quotient growth at these precisions. Neither the spread hypothesis nor the quotient cover is automatic for conjugates.

## 7. Finite accounting

[DATA] [Checks](code/check_codex_record_translations.py) used 48 restrictions of the model on the permutation groups of degrees three and four with independent perturbations in an additive central coordinate. They verified the order of the three cell products, the two distinct actions in (3) and (6), the conjugation in (8), the class Cauchy bounds, the lower count in (4) and 317 quotient-list bounds from §6. There were 10,562 records, 189,790 shift evaluations and 23,251 nonzero cell errors. Putting the right translation of (3) on the left instead failed on 8,044 records. These models test the finite group calculation only. They are not examples having the small star count or the half-regime host assumptions.

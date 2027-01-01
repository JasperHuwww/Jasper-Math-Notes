# A separate prediction at each vertex of each link

[PROOF, provisional, priority independent challenge] Use the fifteen-colour setting of [mixed cells](mixed-cells.md). Put $d=1/15$, $c=191/100$. There is an absolute $\gamma>0$ such that at all sufficiently large orders
$$
   \eta+\frac{N_6}{n^5}+
   \mathbb E_K\sum_{i=1}^{15}\mathbb E_x
        \inf_{0\le \alpha\le c d^2}
         \mathbb E_y G_{K,i}(x,y)(D_{G_{K,i}}(x,y)-\alpha)^2
                  \ \ge\ \gamma .                                    \tag{1}
$$
In this formula $D_G(x,y)=n^{-1}\sum_z G(x,z)G(y,z)$. The predictor sees the anchor, colour and **first endpoint** before the other endpoint is drawn. The cap applies to (1). The result in mixed cells allowing no cap uses only the anchor and colour. Neither result settles the unrestricted fifteen-colour problem.

## 1. Typical limits with a row prediction

Suppose along a sequence that the left side tends to zero. Use the same angle saturation and degree estimates as in [pencil links §4](pencil-links.md). Outside $o(n^2)$ anchors they hold with vanishing errors, together with the edge prediction condition. A typical limit means a simultaneous cut limit along a subsequence of such anchors, with all the prediction functions retained as vertex marks. We can retain bounded real marks in $L^1$ by refining the nested vertex partitions of [link support §3](link-support.md) by successively finer dyadic bins. After the diagonal subsequence each fixed rounding converges in $L^1$ and the rounding error tends uniformly to zero.

In one colour let $W$ be the limit and write $l(x)$ for the limiting prediction divided by $d^2$. Then $W$ has degree $d$ and
$$
                  D_W(x,y)=d^2 l(x)=d^2 l(y)
                             \quad\text{on }\{W>0\}                 \tag{2}
$$
almost everywhere. Indeed the integral for the error uses only simple graph counts and bounded vertex weights. Telescoping the edges and using convergence of the marks proves the first equality. Use symmetry for the second. For almost every $x$ the level set of $l(x)$ has measure at least $d$ by the degree, so there are at most fifteen levels of positive mass covering the space up to null sets. Each level set is isolated, with no edges across its boundary.

Apply [pencil links §2](pencil-links.md) separately on each level, keeping the ambient measure. The space splits into a countable union of independent sets and positive internal classes. Each positive class has row $pd\,1_N$ for an isolated set $N$ of measure $1/p$, with $p$ the level on the class and on $N$. The full row support is inside the level by (2). The isolation proof still works since every point in that support has this same level. Any two such isolated supports in the colour must agree. They both have measure at least $1/c>1/2$, so they belong to the same level and [pencil levels §2](pencil-levels.md) applies.

Refine the partitions simultaneously over the palette. On the square of a common part the fifteen values sum to one. For each colour the integral of its internal value over the points of these parts is at most $pd |N|=d$, with zero if there is no positive class. Hence every colour attains $d$. It has the entire constant square $N^2$ of value $pd$, and the complement $R$ has a countable independent partition. A colour is flat if $|N|=1$, in which case $W=d$ and $l=1$ throughout. Otherwise $r=|R|=1-1/p\le 91/191$.

For any level $q$ of positive mass on $R$, its set there is isolated, with an independent partition. By [pencil links (2)](pencil-links.md) its measure is at least
$$
                          \frac4{15/4+3q}\ \ge\ \frac{100}{237}.     \tag{3}
$$
This use of the bound is local to the isolated set. In the first-coordinate estimate every retained row lies in it. The whole designated clique comparison uses just cliques inside it, with $o(n^2)$ crossing cliques by isolation. Thus the codegree input is needed only on its edges. There is room for just one level on $R$. Write $q$ for it. In particular for every nonflat colour
$$
 \begin{split}
   1-1/p &\ge 4/(15/4+3q),\\
   p &\ge a=237/137,\qquad
   q\ge b=1691/1092,\qquad p,q\le c,\\
   a&>5/3,\quad b>3/2,\quad 2a+b>5 .                               \tag{4}
 \end{split}
$$
For $q$ we used $4c/(3(c-1))-5/4=b$. There is no requirement that $q=p$.

## 2. Finite marks and the row sum at a triple

At a typical anchor use $H_{K,i}$ for the indicator of a nonflat colour and $J_{K,i}(x)$ for membership in its constant square. Set $p=q=1$, $J=1$ in a flat colour. The following finite versions can be chosen uniformly up to errors tending to zero, writing $K=ab$ when needed.

* $p,q$ in a nonflat colour obey (4), $J$ has mean $1/p+o(1)$ and the predicted level is $pJ+q(1-J)$ up to $o(1)$ in mean absolute error. Write $l_{K,i}(x)$ for this last two-valued function.
* The cut norm of $J(x)(G_{K,i}(x,z)-p d J(z))$ tends to zero. In particular the crossing edge count is $o(n^2)$. Also $\sum_i p_{K,i}J_{K,i}(x)=15$ up to vanishing mean absolute error.
* In limits taken after this choice, the marked residual still has a countable independent partition. Indeed the marked square already has the full support size of its positive class, and a second isolated support would have size greater than half.

For the choice minimize the sum of errors in the first two items over the indicated finite marks and the closed parameter ranges, including the flat option. If the minimum did not tend uniformly to zero, §1 applied to a failing sequence would supply these marks and values in the limit. Approximate the limiting sets by unions of vertex intervals to get a contradiction. Use arbitrary flat conventions at exceptional anchors. In particular these arguments permit passing to further subsequences with other marks while keeping the original choices.

For a fixed colour at almost every triple $T=abx$ one has
$$
                  l_{ab}(x)+l_{ax}(b)+l_{bx}(a)\le5+o(1).           \tag{5}
$$
Indeed the mean over active extensions in [pencil rows (3)](pencil-rows.md) equals $d$ times the indicated row prediction up to vanishing mean error. This uses the ordered edge error and the degree estimate. The three-term upper bound there is $1/3=5d$. Use slow thresholds so that (5) holds in every colour off $o(n^3)$ triples.

## 3. Calibrating the two sides

Let $L_{ab}$ be the indicator that **all** colours are flat. Inside every subset of at least $\delta n$ vertices, for fixed $\delta>0$, a positive proportion of pairs are all-flat at large orders. Indeed classify every other pair by its nonempty set $S$ of nonflat colours. There are finitely many classes. On a triple of pairs with the same $S$, the constant-side marks among $S$ on each axis at the opposite vertex have $p$-sum $|S|+o(1)$. Their number exceeds $|S|/2$ since $p\le c<2$. Thus two axes use the constant side in one common colour from $S$. The three levels then sum to at least $2a+b>5$, contradicting (5). The $o(n^3)$ exceptional triples include violations of the sums of marks. A fixed finite multicolour Ramsey test and sampling inside the vertex subset now give the assertion. Consequently for $\ell_a=\mathbb E_x L_{ax}$ the upper limiting fraction with $\ell_a\le\epsilon$ tends to zero as $\epsilon\downarrow0$. Otherwise those vertices would supply a positive-size subset violating the assertion.

As in [pencil marks §2](pencil-marks.md), for arbitrary tests $g(a,z)$ bounded by one, set $u_{ab,i}=\mathbb E_x L_{ax}J_{ab,i}(x)$. Comparing $G_{ab,i}(x,z)=G_{ax,i}(b,z)$ gives, omitting the indices,
$$
              \mathbb E_{ab} u\,\left|\mathbb E_z g(a,z)
                              (p J(z)-1)\right|=o(1).                \tag{6}
$$
The test multiplier is $L_{ax}J_{ab,i}(x)g(a,z)$ times a sign depending on $a,b$. At $ax$ the link is flat when used, and at $ab$ the marked row cut estimate applies. Use $g(a,z)=L_{az}$ and multiply by the bounded $p$ to get $\mathbb E_{ab}(pu)(pu-\ell_a)=o(1)$ in each colour. The sum of $p u$ over the colours is $15\ell_a+o(1)$ in mean by §2. Summing yields
$$
                   \mathbb E_{ab}\sum_i(pu-\ell_a)^2=o(1).
$$
We may therefore remove the factor $u$ in (6) by first restricting to $\ell_a>\epsilon$, then using the small-degree assertion. Both endpoints may be used. No test is selected after seeing the other endpoint.

In particular take $g(a,x)=H_{ax,i}$ and its analogue at $b$. For typical nonflat $ab$ in this colour the mean of $H_{ax,i}+H_{bx,i}$ over $x$ on the constant side and on the residual side has the same limit
$$
                F=\lim\mathbb E_x(H_{ax,i}+H_{bx,i})                 \tag{7}
$$
along any subsequence with the indicated limit. We have used only a sum of the two tests. No factorization for the simultaneous state of $ax,bx$ is asserted.

## 4. The smallest residual level

On any typical nonflat anchor sequence with convergent parameters, [mixed cells §3](mixed-cells.md) on the marked remainder gives
$$
                    16/r-12q\le 9+3F .                             \tag{8}
$$
In the lower bound there the common-neighbour level used on residual edges is $q$ and the measure is $r=1-1/p$. In the upper bound each other flat axis contributes $6d$ in the list test, even when both other axes can be nonflat on other pivots. Formula (7) gives the needed mean number of nonflat axes on this side. This step requires no triangle scarcity of the nonflat graph.

There is positive limiting mass of nonflat anchor-colour incidences after subsequence selection, since all-flat limits contradict the triangle excess of [pencil counts §5](pencil-counts.md). Take a weak limit of the empirical distribution of $(p,q)$ on nonflat incidences. Denote by $b_0$ the smallest $q$ in its support, so $b_0\ge b$. Outside $o(n^2)$ further exceptions all residual levels are at least $b_0-o(1)$ by slow thresholds. We can select a typical sequence with $q\to b_0$, keeping (7), (8) and $o(n)$ exceptional pivots for (5) and for the lower bound on neighbouring levels. Indeed every fixed neighbourhood of a support point has a positive limiting lower frequency, so the neighbourhoods may shrink sufficiently slowly. Pass to further subsequences for the other limits.

We claim $b_0>5/3$. Otherwise (4) gives
$$
        p+2b_0\ \ge\ \frac{15+12b_0}{12b_0-1}+2b_0
                       \ \ge\ c+2b>5 .                             \tag{9}
$$
The middle function has derivative $2-192/(12b_0-1)^2>0$ for $b_0\ge b$, and at $b$ its first term equals $c$. On the constant side of this selected anchor a typical pivot cannot have both other axes nonflat. Each of their two levels would be at least $b_0-o(1)$, since $a>5/3$, contrary to (5). Thus $F\le1$ by (7). But (8) on the residual side gives
$$
              F\ge (16c/(c-1)-20-9)/3=139/91>1 .
$$
This proves the claim. Consequently for every colour its graph of nonflat pairs has only $o(n^3)$ triangles, by (5) and $a>5/3$. This conclusion was not used for calibration.

## 5. Residual transport and contradiction

At each nonconstant limiting vector, some nonflat constant-side value satisfies $p\le15/8$. Indeed at a typical vertex its marked nonflat values sum to the number $m$ of nonflat colours. There are more than $m/2$ of them since $c<2$, and $m\le15$. This argument also selects a positive-density family at finite orders with the bound up to $o(1)$, by the vanishing mean errors. Choose a typical sequence of these anchors in one fixed colour and pass to limits.

We use the directed count of [mixed cells §4](mixed-cells.md) on $R$ again, this time with level $q$ there. For clarity, in (6) of that note the ratio $\rho_{K'}$ on an active $Q$ containing $K'$ is replaced by $d\,l_{K'}(x)$ for either endpoint $x\in Q\setminus K'$. The two predictions agree up to vanishing mean error by symmetry of the codegree, and the substitution holds in mean over actual block incidences by packing. In the outgoing formula at a triple $T$, use the endpoint in $T\setminus K'$ in each of the three extensions, giving the same row prediction three times. Also $Z_Q\le d$ in mean positive excess by the triangle scarcity just proved. The residual side is isolated, so the same crossing-clique estimate applies and two thirds of the good weight remains directed on this side. The two other levels are at least one, and at least $5/3$ when nonflat. Thus the six weights and four demands per block give
$$
             4d(q-1)\le 2\big(1-3d(q+2+(2/3)F)\big),
                \qquad 2F\le 11-5q.                                 \tag{10}
$$
All the absolute errors used here are averaged over incidences before selecting this positive-density family, as in mixed cells §4.

By $r\le7/15$ and (8) we must have
$$
        \frac{240/7-12q-9}{3}\le F\le\frac{11-5q}{2}.
$$
The difference of the outer terms is $41/14-3q/2\ge89/1400>0$ at $q\le191/100$. This contradiction proves (1).

The small slack in (9) is genuine in the displayed argument. Increasing the cap to two gives $b=17/12$ and $c+2b=29/6<5$, so the exclusion of two other nonflat axes on the constant side would need a further input.

[DATA] [check_row_prediction.py](check_row_prediction.py) checks 1,093 rational levels, 120 palette sizes, the four triple patterns with at least two constant sides in the same nonflat colour and 300 common-mask calibration sums. It does not certify the limiting selection or the cut estimates.

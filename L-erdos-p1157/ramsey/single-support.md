# Elimination of the single-support case with no cap on a row prediction

[PROOF, provisional, priority independent challenge] Use the hypotheses of [row unbounded §3](row-unbounded.md). The common-neighbour count in each anchor link, divided by $n$, can be predicted on edges with vanishing mean squared error using the colour, the anchor and the first endpoint. There is no cap on this prediction beyond its trivial range. As there, assume that in every typical simultaneous limit, each colour has at most one isolated support arising from positive internal equal-row classes. **These hypotheses are inconsistent** with near coverage and $o(n^5)$ monochromatic six-block sets on at most seventeen points in a fifteen-coloured partial $S(4,6,n)$.

Thus a row-predictable low-count sequence would have to exhibit two distinct such supports in some colour. The general row prediction and the problem without a prediction remain open here.

## 1. Removing the low constant-side window

Use $d=1/15$ and measure levels in units of $d^2$. By row unbounded §3 the nonflat colours have one isolated constant square $N$ of measure $1/p$ and value $pd$, and a remainder $R$ of measure $r=1-1/p$ at row level $q$, with a countable independent partition. We have
$$
     207/127\le p\le 11/5,\qquad
     43/36\le q\le 11/5,\qquad q\ge h(p)=4/(3r)-5/4 .                 \tag{1}
$$
Use the finite marks of [row prediction §2](row-prediction.md) with these ranges. The $p$ profiles may be rounded to a fixed finite list with uniform $o(1)$ errors on typical anchors, by the reciprocal identity in [pencil levels §3](pencil-levels.md). Indeed the sum of the $p$ values marked by a point of the constant squares in the nonflat set $S$ is $m=|S|$, and the marginal of each mark is $1/p$. For a flat colour use $p=1$ and the whole square. Use a further subsequence and discard profiles of vanishing frequency. Nonflat anchors still have positive density by the triangle excess in pencil counts §5.

At a typical nonflat $ab$ in this colour let $F_R$ be the average number of nonflat other axes $ax,bx$ on $x\in R$, taken in the limit. No side calibration is yet available. The list argument of [mixed cells §3](mixed-cells.md), keeping only flat other axes, and the same-side directed test of row unbounded give
$$
     g:=\frac{16/r-12q-9}{3}\le F_R,\qquad
                      5q+\frac7{18}F_R\le11.                        \tag{2}
$$
For the second inequality let the other levels at the pivot be $y,z$. The payment beyond the flat baseline is at least
$$
      3(y+z-2)-2(\min(y,z)-1)\ge 2(y-1)+2(z-1).
$$
Each nonflat level is at least $43/36$, proving (2). These comparisons use a uniform incidence on the residual side throughout.

If $p\le5/3$, then $r\le2/5$, $q\ge25/12$, and by the upper bound on $q$ we have $g\ge23/15$. But
$$
               5\cdot25/12+(7/18)(23/15)-11=7/540>0.
$$
This contradiction gives $p>5/3$ at every typical nonflat coordinate. As in row unbounded §3 the homogeneous triangle obstruction now holds for each nonempty nonflat profile. In detail the number of constant-side marks at each opposite point is at least $m/(11/5)>m/3$, so two of the three axes mark the same colour. The third gives a sum at least $\min(3p,2p+h(p))>5$, contradicting the triple row sum outside negligible error. The finite profile list gives the all-flat density test on every fixed positive-density subset by Ramsey.

## 2. A lower bound on both sides and an upper bound on the frequency of contacts

For a fixed colour let $H_{ab}$ be the nonflat indicator and $J_{ab}(x)$ the constant-side mark. Apply the calibration in [row endpoint §2](row-endpoint.md). Its proof uses the all-flat density test, the palette sum and the cut estimate on marked rows. Both sizes stay bounded below here. In particular
$$
        \mathbb E_{ab}\left|\mathbb E_x u(a,x)
                 (J_{ab}(x)-1/p_{ab})\right|=o(1)                    \tag{3}
$$
for arbitrary tests of absolute value at most one. For typical nonflat $ab$ the averages of $H_{ax}+H_{bx}$ on $N$ and $R$ equal their overall average $F$ up to vanishing errors. Put
$$
             P(x)=H_{ax}p_{ax} J_{ax}(b)+H_{bx}p_{bx} J_{bx}(a).
$$
Its overall mean at $ab$ is $F+o(1)$ too. Indeed use (3) in the reverse direction as in row endpoint (4), multiplying by the bounded level before reversing. These statements concern averages at typical anchors, with no given pair of marks assumed independent.

Keeping the contributions of the other constant sides in the mixed comparison as in [row endpoint (5)](row-endpoint.md) gives
$$
              g+\mathbb E_R P\le F,\qquad
              \mathbb E_N P\ge F+(p-1)g\ge p g                     \tag{4}
$$
in the limit. The second test follows by averaging over the two sides. The directed count on $N$ gives $5p+(4/5)\mathbb E_N P\le11$ since $2(y-1)\ge(4/5)y$ on a nonflat constant side. Thus
$$
           q\ge\frac{16/r-9-(15/4)(11/p-5)}{12}>\frac53.             \tag{5}
$$
For the strict inequality the numerator decreases up to $p=11/5$. Its derivative is $-16/(p-1)^2+165/(4p^2)<0$ there and throughout the interval, since $p/(p-1)\ge11/6$. The lower bound at $11/5$ is $61/36$.

All three axes cannot be nonflat in this colour on more than $o(n^3)$ triples, by the triple row sum. Thus $F\le1$ in the limit, and on each side every other nonflat contact costs at least $3(5/3-1)=2$ in the directed test, since its companion is flat. Consequently
$$
             5\max(p,q)+2F\le11,\qquad
             16/r\le12q+9+3F\le177/5-(9/5)F.
$$
In particular
$$
                      177/97\le p\le11/5,\qquad
          p\le13/7\ \Longrightarrow\ q\ge55/27>2.                   \tag{6}
$$
For the second assertion use $16/r\ge104/3$ together with $F\le(11-5q)/2$.

## 3. A local three-matrix inequality with a specified first position

At an ordered triple $abx$ in this colour use the same groups and axes $A=ab$, $B=ax$, $C=bx$ as in mixed cells §1. Suppose the first two links are on their constant sides at the opposite points, with the same level $p$, and the third is flat. Assume that the common extension set $U$ is on both constant sides up to $o(n)$ exceptions, the cut errors on the specified sides tend to zero and there are $o(n^2)$ bad group comparisons at this triple. Let $V$ be **any** linear-sized subset of $U$. Order the group of each $y\in V$ with $y$ first, the other two positions arbitrary. Compare two independent uniform choices from $V$.

The $3$ by $3$ matrices of marginal hit probabilities on the three axes are constant $pd,pd,d$ respectively, up to $o(1)$ per cell. Every position has atom at most $3/|V|$ and the two draws are independent, so each entry is a cut test. Bad and repeated comparisons contribute $o(1)$. Write $A_0,B_0,C_0$ for the three matrices of probabilities of a **single hit in total**, at the given cell on the indicated axis. Write $a,b',c$ for their first entries $(1,1)$ and $s$ for the probability of a simultaneous simplex single there. Use $b'$ to distinguish a probability from the vertex $b$. With $\delta$ the total mass of single hits in total, the total expected number of hits gives
$$
           \delta=\big(3-9d(2p+1)\big)/2+o(1),\qquad
                      c+s\le d+o(1).                               \tag{7}
$$
Every other good comparison has three hits. We claim
$$
                     3(a+b')-2c\le4\delta/3+o(1).                  \tag{8}
$$

The differences $A_0-C_0$ and $B_0-C_0$ are each a row function plus a column function up to $o(1)$ per cell. Indeed the full means are constant, the simplex entries cancel and every star occupies exactly one full row or column on one axis. For such an additive matrix the first entry equals the sum of the means on the two mixed strips minus the mean on the lower two by two square. Hence
$$
  2(a-c)\le M(A_0)+\tfrac12\sum_{j,k=2}^3(C_0)_{jk}+o(1)
$$
where $M$ sums the four mixed cells. Apply the same estimate to $b'-c$ and add. The right side is at most $\delta-a-b'-c+o(1)$, giving $3(a+b'-c)\le\delta+o(1)$. Also $a+b'+c\le\delta$. Thus $3(a+b')-2c$ is bounded above both by $\delta+c$ and by $3\delta-5c$, whose minimum is at most $4\delta/3$. This proves (8).

## 4. Averaging the first cell over the same triangles on both axes

Let $B$ be the graph of any fixed positive-density family of anchors using level $p$ on the constant side of the chosen nonflat colour. Use a symmetric choice of marks. We claim that if a positive fraction of ordered triples satisfy
$$
          ab,ax\in B,\qquad J_{ab}(x)=J_{ax}(b)=1,                   \tag{9}
$$
then $p\le13/7$. Call the set of $x$ satisfying (9) at $a,b$ by the name $D_{ab}$. The ordering matters since $a$ is retained in the exchange of $b,x$. For each such triple use
$$
                    V_{abx}=U_{abx}\cap D_{ab}.
$$
By triangle scarcity $bx$ is flat outside negligible exceptions. All the other hypotheses of §3 hold at all but $o(n^3)$ triples by the fixed-colour degree, cut and crossing estimates and the angle bound.

A common weighting is essential. Across the triples (9) the sum $T_0=\sum |V_{abx}|^2$ is $\Omega(n^5)$, since on the constant square of $ab$ the edges inside $D_{ab}$ have density $pd$ up to $o(n^2)$ in the full denominator, and $\sum |D_{ab}|=\Omega(n^3)$. Use Cauchy on the degrees into $D_{ab}$. Moreover
$$
                  \sum_{(9)} |V_{abx}\triangle V_{axb}|=o(n^4).      \tag{10}
$$
Indeed on $y\in U_{abx}$ the face $abxy$ is active. Hence $J_{ab}(y)=J_{ax}(y)=1$ outside $o(n^4)$ crossing exceptions. Both tests require $ay\in B$. When this holds the two remaining bits $J_{ay}(b)$ and $J_{ay}(x)$ agree, using the active edge $bx$ at $ay$. All these claims use actual four-sets, and each crossing error costs bounded multiplicity. This proves (10).

Average first-entry probabilities with weight $|V_{abx}|^2/T_0$ and denote this averaging by a bar. This precisely counts ordered pairs $y,z\in V_{abx}$. The contribution from lists of size below $\epsilon n$ is $O(\epsilon^2)$, so §3 applies in the aggregate by sending $\epsilon$ to zero after the limit. In particular $\bar\delta$ has the limit in (7). By (10), swapping $b,x$ changes the pair population by $o(n^5)$ records and interchanges the first two axes. Thus $\bar a=\overline{b'}+o(1)$.

For the first axis the triangles in question are exactly the ordered triangles of $G_{ab}$ on $D_{ab}$, summed over $a,b$. Their mass divided by $T_0$ is $pd+o(1)$ by the first-cell cut test. An external simplex contributes a simultaneous first single at each of its three choices of pivot among $x,y,z$. For a nonsimplex triangle on good comparisons the three owners of $abxy,abxz,abyz$ consist of the transversal and two members of a pencil with common pair $ab$. At exactly one of the three pivots the comparison is between two members, giving a single hit in total on the first axis at the specified cell. At the other pivots it gives a star. This follows from [full angle §3](full-angle.md) or directly by intersecting the three owners. Each such pivot still belongs to $D_{ab}$ and the other two points are in its extension list. Triangles with two owners equal lie in one block and cost $O(n^4)$, and triangles meeting a bad comparison cost $o(n^5)$ by bounded multiplicity. Thus
$$
          3\bar a+\bar s=pd+o(1),\qquad
          3\overline{b'}+\bar s=pd+o(1).                            \tag{11}
$$
The second equality uses (10). Combining (7), (8) and (11) gives
$$
         2(p-1)d\le 3(\bar a+\overline{b'})-2\bar c+o(1)
                          \le4\bar\delta/3+o(1).
$$
Hence $p-1\le 6(2-p)$, or $p\le13/7$ as claimed. This deduction uses the distribution of single hits at the first cell and does not require full saturation of the comparisons.

## 5. A contradiction from the number of agreeing bits

Fix one positive-density nonflat profile on $S$, $m=|S|$. Work on a positive-density subfamily $B$ where the membership patterns at the vertices all belong up to vanishing error to a common family $\mathcal A$ arising together at a limiting anchor. We justify the precise property needed below. For an ordered wedge $ab,ax\in B$ take the two subsets
$$
               X=\{i\in S:J_{ab,i}(x)=1\},\qquad
               Y=\{i\in S:J_{ax,i}(b)=1\}.
$$
The wedge count is $\Omega(n^3)$ by Jensen. In any coordinate $i$ the two bits both have mean $1/p_i+o(1)$, by (3) tested against $1_{ax\in B}$ and by exchange. If $p_i>13/7$, (9) has negligible mass. In particular $p_i\ge2$ in this case, and the agreement probability is $1-2/p_i+o(1)$. If $p_i\le13/7$, both zero is impossible outside negligible error by (6). Indeed the sum of the two residual levels and the third level, at least one, exceeds five. Thus the agreement probability is $2/p_i-1+o(1)$. Using (6), the expected number of agreeing bits is at most
$$
            m\max\{2\cdot97/177-1,\ 1-2\cdot5/11\}+o(1)
                 \le 15\cdot17/177+o(1)<2 .                         \tag{12}
$$

In contrast any two patterns occurring with positive measure at the same limiting anchor must agree in at least two coordinates. For $X=Y$ this follows from $m\ge2$, since the marked sum must be $m$ and each $p_i>1$. For different $X,Y$, if no common zero occurs, all nonflat kernels outside $X\cap Y$ vanish between those two parts by isolation. The constant squares on $X\cap Y$ supply total strictly less than $md$, because the two distinct sets each have weight $m$ with strictly positive coordinates. This contradicts coverage after adding the flat colours.

If the only agreement is one common zero, then $X\cap Y=\varnothing$, $|X|+|Y|=m-1$, and both sizes are at least $5m/11$ by the marked sums. Hence $m\ge11$. Only the lone residual colour can supply any nonflat mass between these two parts, so its kernel is exactly $md>1/2$ on the rectangle. This is impossible by the first-position test. Take a positive-measure subset of the first part inside one of the countably many independent pieces in that colour, and retain the second part. In the actual link there are $\Omega(n^2)$ edges across this rectangle. Each has two remaining pivots in its designated clique. There is a pivot with $o(n^2)$ bad group comparisons and a linear list of groups with first point in the independent subset and second point in the other part. Indeed the number of edges per pivot is $O(n)$ and each group supplies boundedly many orders. Use one order per such group. Compare two independent groups from the list. The first diagonal is absent up to $o(1)$ in mean, so the two cells $(1,2),(2,1)$ together have mean at most one up to $o(1)$ by the star and single classification. Each has mean $md+o(1)$ by cut convergence on the constant rectangle. This gives the contradiction.

For the selection of $B$, take an empirical weak limit of the vectors of frequencies of the $2^m$ membership patterns on the chosen profile. Every vector in the support can be realized along a sequence of typical anchors with simultaneous cut limits and these marks. Its positive coordinates thus form a family satisfying the two-agreement property. There are finitely many possible families, so one such family $\mathcal A$ has positive mass for the event that the frequencies outside it are zero. Take neighbourhoods of that event shrinking sufficiently slowly to retain positive density at finite orders. The resulting graph $B$ has only $o(n^3)$ wedge incidences with either pattern outside $\mathcal A$. Thus (12) is impossible. This proves the claimed exclusion under the single-support assumption.

[DATA] [check_single_support.py](check_single_support.py) verifies the finite dual behind (8) on all 54 labelled shapes, 1,001 rational levels and 119 possible size records in the two-pattern arithmetic. For a finite form let $D(X)=2X_{11}-M(X)+\sum_{j,k=2}^3 X_{jk}/2$. On each shape the upper bound in (8) may use $4\delta/3+5D(A+B-2C)/6$, with the individual shape indicators as probabilities. The correction disappears at constant marginal matrices.

The local position test is sharp. At $p=13/7$ put mass $1/35$ on each first-corner single and on each star in the first two axes. Put mass $d$ on each simultaneous simplex single except the first corner, which receives $d-1/35$. All 27 marginal entries and the two triangle equations hold. This is a local law only. The common lists, limit passages and occurrence of actual blocks are separate issues.

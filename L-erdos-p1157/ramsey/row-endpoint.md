# Row prediction through the endpoint twice the squared density

[PROOF, provisional, priority independent challenge] The conclusion of [row prediction (1)](row-prediction.md) holds with
$$
                              c=2 .
$$
Thus in a hypothetical low-count sequence with near coverage, the codegree on an active link edge cannot in mean square be read from its anchor pair, colour and first endpoint with predictions at most $2d^2$, where $d=1/15$. This note uses the methods of row prediction with the changes below. The unbounded row-prediction problem remains open.

## 1. Preliminary classification and availability of flat pairs

Assume a sequence contradicting the assertion. The marked compactness, degree and edge relation [row prediction (2)](row-prediction.md) hold unchanged. The marked row sum, using only the directional edge error and [pencil rows (3)](pencil-rows.md), is
$$
             \sum_{K\in\binom T2} l_{K,i}(T\setminus K)\le5+o(1)      \tag{1}
$$
on typical triples in every colour, where the singleton denotes its point and $l$ is in units of $d^2$. At this stage use the supplied predictions.

A simultaneous limit on a typical pair has one of the following descriptions.

* **Double.** Some colour has two different isolated supports of positive internal classes. As in [pencil levels §2](pencil-levels.md), they are disjoint halves. The level is two throughout this colour by row prediction (2), even if the whole squares are not constant.
* **Single.** There is at most one such support in each colour. The common partition integral forces every colour to fill a single constant square $N$ of measure $1/p$, possibly the whole space. A nonflat colour has a remainder $R$ of measure $r=1-1/p\le1/2$. Every positive-mass residual level occupies at least $4/(15/4+6)=16/39$ by [row prediction (3)](row-prediction.md). Thus there is exactly one residual level $q$, and
$$
       2\ge p\ge a=39/23,\qquad
       2\ge q\ge h(p)=\frac{4p}{3(p-1)}-\frac54\ge b=17/12.           \tag{2}
$$
The flat option has $p=1$, $N$ the whole space and kernel $d$. In the single case write $S$ for the set of nonflat colours and $J_i$ for the square membership bits. The sum of $p_i J_i$ over $S$ equals $|S|$ almost everywhere.

Finite approximants are as in row prediction §2, minimizing the stated total errors on the single option or the mean absolute deviation of one colour's prediction from two on the double option. Take the smaller error. The alternatives above imply vanishing errors by compactness outside negligible anchor sets. The double option only asserts the approximation by two in the indicated colour. On single pairs use the rounded predictions $p$ on $N$, $q$ on $R$, and one in flat colours. On double pairs round the indicated colour to two. The row sum (1) still holds outside $o(n^3)$ triples.

There is a positive proportion of all-flat pairs in every vertex subset of fixed positive density. Colour double pairs by their indicated colour and single nonflat pairs by $S$ and bins of width $1/100$ for the $p_i$ in $S$. Use distinct labels for the two options. A homogeneous double triangle is negligible by (1). On a homogeneous single triangle each axis at the opposite point marks at least $|S|/2$ colours of $S$ by the sum of marks. Thus two of the three axes mark the same colour. If the third also marks it then the sum is at least $3a>5$. Otherwise with $p$ on that third anchor the sum is at least
$$
      2p-2/100+h(p)>5.
$$
Indeed writing $v=p-1$, we have $2p+h(p)=25/12+2v+4/(3v)\ge25/12+2\sqrt{8/3}$. Thus the number of these triangles is also negligible, using (1) and the errors of the marks. A fixed finite Ramsey test gives the assertion.

If the double option has positive density in one colour, a positive fraction of triples $abx$ have both $ab,ax$ double in that colour and $bx$ all-flat, by the assertion inside vertex neighbourhoods. The two double links have mean squared edge error tending to zero about $2d^2$, and the third is cut-close to $d$. The group comparison mean tends to three away from negligible triples by codegree summation on the three axes, so the local exclusion in [saturated wedges §§1–3](saturated-wedges.md) applies. This contradiction discards double pairs at negligible cost. No uniform gap from two is used.

## 2. Two consequences of calibration

Fix a colour. Write $H_{ab}$ for its nonflat indicator, $J_{ab}(x)$ for its constant-side bit, and use $J=1$, $p=1$ on flat pairs. The all-flat availability proved above and the same sum of marks give [row prediction §3](row-prediction.md), including
$$
   \mathbb E_{ab}\left|\mathbb E_x g(a,x)
                 (J_{ab}(x)-1/p_{ab})\right|=o(1)                   \tag{3}
$$
for arbitrary bounded tests of absolute value at most one. Two uses of (3) will be needed. Put
$$
     F_{ab}=\mathbb E_x(H_{ax}+H_{bx}),\qquad
     C_{ab}(x)=H_{ax}J_{ax}(b)+H_{bx}J_{bx}(a).
$$
For typical nonflat $ab$ and either of its sides $U=N,R$ the following hold:
$$
 \mathbb E_{x\in U}(H_{ax}+H_{bx})=F_{ab}+o(1),\qquad
 \mathbb E_x C_{ab}(x)\ge F_{ab}/2-o(1).                              \tag{4}
$$
For the first use $g(a,x)=H_{ax}$ and exchange endpoints for the other term. For the second apply (3) with the roles of $b,x$ interchanged, multiply by $H_{ax}$ outside the inner average, and take $g(a,b)$ to be the sign of $\mathbb E_x H_{ax}(J_{ax}(b)-1/p_{ax})$. This proves vanishing mean absolute error after reversing the direction of averaging. Use $1/p_{ax}\ge1/2$ and the analogous term at $b$. Only the first estimate in (4) is conditional on a side.

## 3. Using other constant sides in the mixed comparison

For typical nonflat $K=ab$ suppress the anchor subscript on parameters, and put
$$
    P_{ab}(x)=H_{ax}p_{ax}J_{ax}(b)+H_{bx}p_{bx}J_{bx}(a),\qquad
    g=\frac{16/r-12q-9}{3}.
$$
We claim
$$
                       g+\mathbb E_{x\in R}P_{ab}(x)
                                    \le F+o(1).                      \tag{5}
$$
In the list test of [mixed cells §3](mixed-cells.md) the two other axes now count if flat **or** if their pivot is on their constant side. In the latter case the extension points at the triple all belong to that constant side up to $o(n)$ exceptions for almost every triple, by the crossing count averaged over pivots. On the fixed positive-size lists used in the test the exceptions have vanishing probability and the $L$ score has mean $6dp_{ax}+o(1)$ or $6dp_{bx}+o(1)$ by the respective cut estimate. At a flat axis the mean is $6d+o(1)$ as before. Thus $4I$ in mixed cells (4) has upper bound $1-3d(2-F+\mathbb E_R P_{ab})+o(1)$ in the limiting calculation. The whole designated clique comparison uses level $q$ on $R$, giving $16d/r-12qd$ as lower bound. This proves (5). As usual a failure of vanishing mean excess gives a sequence of typical anchors with a fixed failure and hence a contradictory limit. We can retain all these marks in the extractions.

## 4. Lower bound on the residual levels including equality

Let $b_0$ be the minimum in the support of the limiting residual-level distribution among nonflat incidences. Use the same selection and positive mass justification as in row prediction §4. Take a typical sequence with $q\to b_0$, keeping (4), (5) and the lower bound $b_0-o(1)$ for nonflat residual levels on both other axes at almost all pivots.

Suppose $31/20\le b_0<5/3$. Then $p+2b_0>5$ in the limit since
$$
      p+2b_0\ge \frac{15+12b_0}{12b_0-1}+2b_0
         \ge 21/11+31/10>5 .
$$
The middle function is increasing on this range. Thus $F\le1$ in the limit by (1) on the constant side and (4). But $g\ge(32-12b_0-9)/3>1$, contradicting (5).

Suppose instead $b_0<31/20$. Then $p\ge21/11$ and $p+a+b>5$. On the constant side, if both other axes are nonflat neither can use a constant side, by (1). So $\mathbb E_N C_{ab}\le2-F+o(1)$. On the residual side $\mathbb E_R C_{ab}\le (F-g)/a+o(1)$ by (5). In the limit
$$
        F\ge g\ge22/15,\qquad
        F/2\le (1-r)(2-F)+r(F-g)/a\le 8/15
$$
by (4) and $F\le2$. This is impossible. We have proved
$$
                q\ge5/3-o(1),\qquad F\le 1+o(1) .                   \tag{6}
$$
The statements hold outside negligible sets. The second follows because $a+2(5/3)>5$, so no typical constant-side pivot has both other axes nonflat. We allow three nonflat axes with three residual levels tending to $5/3$.

## 5. Ruling out an exact half of the nonflat colours

For a single nonflat anchor use the distribution over vertices of the subset of $S$ marked by $J$. Every limiting distribution is supported on subsets of cardinality at least $|S|/2$. Suppose a limiting distribution uses only subsets of size exactly $|S|/2$. All marked values must equal two by their sum. Each colour in $S$ is marked with probability at least $1/2$, so every $p_i$ in $S$ is two. Also no two complementary patterns can both have positive probability. Indeed between such parts every colour of $S$ crosses its isolated cut and is absent. The remaining flat colours sum to $(15-|S|)d<1$ there, violating coverage.

We prove that these exact-half limits cannot carry positive anchor mass. If a positive fraction of anchors approach the described case, pass to a subsequence and a fixed nonempty $S$ and retain positive density with the following properties:
* all $p_i$ in $S$ tend uniformly to two,
* all but $o(n)$ vertices per retained anchor have a pattern in one fixed family $\mathcal A$ of $|S|/2$-subsets containing no complementary pair.

To justify the selection, take the empirical weak limit of the vectors of parameters and pattern frequencies at anchors, using the discrete support labels $S$. A positive atom of the event that the mean size is $|S|/2$ gives positive mass to one choice of $S$ and one such family since there are finitely many families. Neighbourhoods of this event with those choices shrink sufficiently slowly to give the assertion. Equivalently a failure of a positive mean excess over half on average gives the same selection.

Take wedges $ab,ax$ of these pairs. A positive fraction of triples are wedges by Jensen. For all but negligible errors the two marks at the opposite vertices lie in $\mathcal A$. Two members of this family must intersect, since disjoint ones of half size would be complementary. Thus in one fixed colour there is a positive fraction of triples having both indicated constant sides, with $p_{ab},p_{ax}\to2$. By (1) and (6) the third axis $bx$ is flat in this colour. All but $o(n^2)$ comparisons per typical such triple are saturated. Indeed the three row levels tend to $2,2,1$, giving mean total three by the codegree summation on the common groups. Here saturation means a good three-cell comparison from [saturated wedges §1](saturated-wedges.md).

Choose $ab$ with linearly many such pivots $x$, all in the constant square of $ab$. Use [saturated wedges §3](saturated-wedges.md) directly on this set. For clarity, write $D$ for that set and $U_x=D\cap N_{G_{ab}}(x)$. All but $o(n^3)$ ordered triangles $x,y,z$ inside $D$ in $G_{ab}$ force $G_{bx}(y,z)=1$, since all three comparisons are saturated. An external pencil would require a member-member angle among the three owners. But on $U_x^2$ the two cut estimates give $2d$ and $d$ respectively, with $|U_x|=2d|D|+o(n)$ at almost every pivot. This contradicts the forcing. No condition on the codegrees on the residual side is used here.

It follows that in the empirical limit almost every nonflat anchor has some marked pattern strictly larger than half. Write $m=|S|$. For odd $m$ the mean size is at least $(m+1)/2$ by integrality. For even $m$ some $p_i<2$ since a larger pattern occurs. That colour is never selected on a half-size pattern and is selected with probability $1/p_i>1/2$. Thus the mean size is again at least $(m+1)/2$, allowing for mixed sizes. Consequently
$$
                \sum_{i\in S} r_i\le (m-1)/2 .                       \tag{7}
$$

## 6. Reversing the ordered pair of residual axes

For a fixed colour and each nonflat anchor $K=ab$ put
$$
      B_K=\mathbb E_{x\in R}
            [l_{ax}(b)-1+l_{bx}(a)-1].
$$
Use the side-specific directed count of [row prediction §5](row-prediction.md) before bounding the other two levels, now keeping the mean $z_K$ of $Z_Q/d$ on the residual side. Here $Z_Q=c_Q/(nd)$ as in mixed cells §4. The law for $z_K$ first chooses a block through $K$ with all its other vertices in $R$ in this colour, then a uniform four-subset above $K$ in this block. As in that argument the crossing blocks have negligible cost, the first point outside $K$ in the sampled face is uniform on $R$ up to vanishing total variation, and the residual group transports two thirds of its edge weight. Thus
$$
     4d(q-z_K)\le 2(1-3d(q+2+B_K))+o(1),\qquad
     5q-11+3B_K\le 2(z_K-1)+o(1).                                   \tag{8}
$$

For the common completion cost we have
$$
                         2(z_K-1)\le4(2-q)+o(1).                   \tag{9}
$$
Indeed $Z_Q/d$ is bounded above up to vanishing mean excess by the minimum of the three row levels at the first triple $T$, from the three codegrees of $Q$ there. Take a typical subsequence with convergent $q$. If $q>5/3$ in the limit, one of the other two axes must be flat by (1),(6) for almost every sampled triple, so the upper bound is one. If $q\to5/3$, the minimum is at most $5/3+o(1)$ from (1), giving the bound $4/3$ in (9). All errors here and in (8) vanish in mean over the original anchors. This keeps the possible equality triangles.

Write $\langle X\rangle=\mathbb E_K H_K r_K X_K$ in this colour. This weights a uniform triple with one specified axis nonflat and on its residual side, since $|R|/n=r_K+o(1)$. By (4) and symmetry,
$$
      \langle B\rangle\ge
             \langle(q-1)F\rangle-\tfrac12\langle F-g\rangle-o(1).
                                                                         \tag{10}
$$
To prove it expand the difference on the ordered pairs of axes at a triple. The first is residual and the second nonflat. Each contributes the second level minus the first. If both are residual the sum is zero by reversal. When the second uses a constant side it contributes $p'-q\ge -(2-p')\ge-p'/2$, since $p'\ge a>4/3$. Now use (5) for precisely these remaining second axes. Reversal uses the full triple law, without conditioning one axis independently of the other.

Averaging (8), using (10), $q\ge5/3-o(1)$ and $F-g\ge-o(1)$ gives
$$
     \left\langle 5q-11+3(q-1)g\right\rangle
         \le\left\langle 2(z-1)\right\rangle+o(1).                   \tag{11}
$$
The discarded coefficient of $F-g$ is $3(q-1)-3/2>0$ up to the stated errors. The choice of $g$ gives the identity
$$
   5q-11+3(q-1)g
       = 16/r-34+(2-q)(12q+16-16/r).
$$
Since $g\le F+o(1)\le1+o(1)$, the last term is at least $4(2-q)-o(1)$, paying for (9). Thus
$$
                  \mathbb E_K H_K(16-34r_K)\le o(1) .                \tag{12}
$$
Summing over the fifteen colours contradicts (7). In the empirical limit each nonflat anchor contributes at least $16m-17(m-1)=17-m\ge2$ and there is positive mass of such anchors. Flat anchors contribute zero. This proves the claimed row-prediction obstruction at cap two.

The aggregate inequality (12) is a statement about one colour after averaging over anchors. The palette argument is essential to its use here. No inequality of this sign at every nonflat anchor was assumed.

[DATA] [check_row_endpoint.py](check_row_endpoint.py) checks 1,201 rational level boundaries, 4,706 complementary masks, the mixed-size inequality for the even palette sizes, 272 ordered triple states and 2,325 residual transport inequalities. In the triple check the all-residual equality is retained. The limiting classification, calibration, same-list replacement and passage to the empirical laws are hand arguments.

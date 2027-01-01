# Two horizontal steps and partial ovoid deficiency

[JOINT PROOF mod LIT, provisional hand proof, priority independent review.] This gives the strict reciprocal inequality for sufficiently large fixed odd primes. It uses [horizontal residual §§1–3](horizontal-residual.md) and a finite-geometry input. The projection method for the latter is due to the recent [Solved conjectures global-gap note](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/). Sections 2–4 below give a local rederivation with explicit slack, including the geometric end step, so the claimed status of that online project is not used as a premise. No novelty claim for its argument. The new use here is the gain from the dimension-two restriction in the horizontal problem.

**Update.** [Horizontal pencils §§1–6](horizontal-pencils.md) improves the exponent and gives an explicit gap throughout $p\ge29$. It uses the two lists and matched conics here, with a different passage to arcs. The weaker bounds below remain independently usable.

## 1. Statement

For $x=\lambda_p^\infty$, first taking dimension to infinity at each odd prime,
$$
      \boxed{\quad\liminf_{p\to\infty}
                p^{11/4}\left(\frac1{2p}-x\right)\ge\frac1{400}.
                                                            \quad} \tag{1}
$$
In particular the hypothetical large-prime sequences in [horizontal six](horizontal-six.md), [horizontal chain](horizontal-chain.md) and [horizontal moments](horizontal-moments.md) are excluded under the inputs below. Those conditional analyses are unnecessary for (1).

We use an alternating nondegenerate pairing $B$ on a four-dimensional vector space over the field of odd order $q$. Call a set $O$ of projective points admissible if no two distinct points pair to zero. This is the partial ovoid condition in $W(3,q)$. We rederive the following sufficient bound for $q\ge10^4$:
$$
                    |O|\le q^2+1-q^{5/4}/200.                      \tag{2}
$$
For comparison, the earlier $q^2-q+1$ upper bound attributed to Tallini is recorded in [Ceria, De Beule, Pavese and Smaldore, Table 1](https://arxiv.org/pdf/2203.04553#page=2). It would give a loss of a different order here. The proof of (2) uses the [ordinary-secant argument](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/) with two classical results specified in §4. The local argument was reconstructed from indexed parts of the source. It does not depend on any stronger published or announced estimate.

## 2. A projection count via supports

Write $n=|O|=q^2+1-b$. For $z$ outside $O$ put $m_z=|O\cap z^\perp|$ and $D_z=q+1-m_z$. The $q+1$ lines in this plane through $z$ are isotropic and contain at most one chosen point apiece. Thus $D_z\ge0$. There are $(q+1)(q^2+1)-n$ outside points. A chosen point contributes $q(q+1)$ incidences with outside poles, and the common orthogonal line of a chosen pair has $q+1$ outside points. Expanding the first two moments gives
$$
      \sum D_z=(q+1)^2 b,\qquad
      S_2=\sum D_z^2=(q+1)b(2q+b).
$$
In particular $b\ge0$. For a line $L$ let $k_L=|O\cap L|$. Define $w(j)=0$ for $j=0$ and $w(j)=(j-1)(j-2)/2$ for $j\ge1$. Write
$$
      h_z=\sum_{L\subset z^\perp}w(k_L),\quad H=\sum_z h_z,\qquad
      g_z=\sum_{L\ni z}(k_L-2)_+ .
$$
A line with two chosen points is nondegenerate, and the entire polar line is outside $O$. Consequently $H=(q+1)\sum_L w(k_L)$ and $\sum_z g_z\le H$. Sums over poles are always over outside points.

Fix an ordinary secant $U$ carrying precisely two chosen points $T_0$. Split the vector space into the orthogonal planes underlying $U$ and $Y=U^\perp$. Write $X=U\setminus T_0$, $R=q-1$, $S=q+1$ for the sizes of $X,Y$. The remaining chosen points have both components nonzero, and none projects to $T_0$. Record the two projective components as a cell in $X\times Y$. At most one chosen point can lie in a cell, since the joining line is isotropic. The row at $x$ is exactly $O\cap x^\perp$ with size $S-D_x$, and the column at $y$ is $(O\cap y^\perp)\setminus T_0$ with size $R-D_y$. Hence $\sum_X D_x=\sum_Y D_y=d$, the number of unfilled cells.

Use fixed nonzero representatives for $x,y$. The row points have representatives $x+v$ and the column points $u+y$ with $v$ in the second vector plane and $u$ in the first. At this cell the two sets of **nonzero** values $B(v,y)$ and $-B(x,u)$ are disjoint. Equality would give orthogonality and a common point could only be the cell entry itself, which projects to zero in both lists. Thus the sum of the two support sizes is at most $q-1$.

Sum the support sizes by the identity $1_{j>0}=j-\binom j2+w(j)$ on each nonzero fibre. There is at most one point of value zero in either list at each cell, and it occurs exactly at an occupied cell. For the row with $a=S-D_x$ points, summing over all $y$ counts $(S-1)a$ nonzero values with multiplicity. Each pair is counted once among equal pairs, at the direction of its difference. The weights on fibres sum to $h_x$ since the row is in the affine chart with empty line at infinity. For the column with $a=R-D_y$ affine points, the analogous contribution is $(R-1)a-\binom a2+h_y$. Indeed the directions in $T_0$ are omitted, but an omitted line with $j$ affine points contributes exactly $\binom j2$ to $h_y$, using its chosen point at infinity. The line at infinity itself carries only two points.

Adding these row and column formulas, the sum of supports is exactly
$$
       RS(q-1)+\sum_{z\in X\cup Y}\left(h_z-\binom{D_z}2\right).
$$
Here $R+S=2q$ and the terms linear in the two sums of deficits cancel. The cellwise bound gives
$$
              \sum_{z\in X\cup Y} h_z\le
                        \sum_{z\in X\cup Y}\binom{D_z}2 .          \tag{3}
$$

## 3. From ordinary secants to large arcs

Suppose $q\ge10^4$ and $0\le b\le q^{5/4}/200$. Then $S_2<.0011q^{7/2}$ by the formula in §2. Let $B_z$ count ordinary secants inside $z^\perp$. In the sum of (3) over ordinary secants a pole $z$ occurs at least $B_z$ times, and at most $q^2$ times. Indeed a nonisotropic line through $z$ and the corresponding line in $z^\perp$ avoiding $z$ are paired by polarity, and at most one can meet $O$. Hence $\sum B_z h_z\le q^2 S_2$.

Put $m=m_z$. Counting pairs in $z^\perp$ gives $B_z\ge\binom m2-3h_z$ since $\binom j2\le3w(j)$ at $j\ge3$. The number of lines there avoiding both $O$ and $z$ is
$$
      L_z=q^2-qm+\binom m2-h_z.
$$
This follows by the same support identity as in §2, because each chosen point in the plane lies on $q$ lines avoiding $z$ and no pair lies on a line through $z$. By polarity the $n-m$ chosen points outside the plane lie on at most $L_z$ different lines through $z$. Thus
$$
           g_z\ge n-m-2L_z=2h_z-b-D_z^2+2D_z.                     \tag{4}
$$
The poles with $D_z\ge q/4$ contribute at most $16S_2$ to $H$ by $h_z\le\binom m2\le q^2$. If $D_z<q/4$ and $h_z\le q^2/16$, then $B_z\ge 3q^2/32$, so these poles contribute at most $32S_2/3$. Thus the poles with $h_z>q^2/16$ contribute at least $H-27S_2$, and there are at most $16H/q^2$ of them. Sum (4) just on these poles and use $\sum g_z\le H$. This gives
$$
         (1-16b/q^2)H\le55S_2,\qquad H\le56S_2.
$$
By integrality $\sum_z(D_z+h_z)\le57S_2$. Fewer than $8\cdot57\cdot.0011\,q^3$ outside points can have $D_z+h_z>\sqrt q/8$. Thus at least $.49q^3$ outside poles are good, meaning they meet the opposite inequality.

For each good pole $z$, adjoin $z$ to the section $O\cap z^\perp$. Remove at most $h_z$ chosen points to obtain a planar arc. On each line with $k\ge3$ chosen points it suffices to designate $k-2\le w(k)$ deletions and then take their union. Lines through $z$ already have at most two points of the enlarged set. This leaves an arc of size at least $q+2-\sqrt q/8$ containing its pole.

## 4. Incompatibility of the conics

The classical inputs here are the odd-order arc theorem of Segre, in the form of [Theorem 1.1 on complete arcs](https://arxiv.org/pdf/1805.09984#page=2), and the [Weil multiplicative character estimate, §4.1](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=8) with the [explicit root-count constant](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=11). Complete each arc by adding points until maximal. Since $q+2-\sqrt q/8>q-\sqrt q/4+7/4$, its completion is a nonsingular conic. Each conic misses at most $\sqrt q/8$ of its points from the corresponding arc.

There are at least $.49q^3(q+1-\sqrt q/8)$ incidences of a good centre with a chosen point retained in its arc. Join each pair. The resulting lines are totally isotropic, and there are at most $n(q+1)$ such lines meeting $O$. This is strictly fewer for the indicated range of $q$. Two distinct centres $z,w$ therefore use the same line $\ell$ and the same retained point, by admissibility. In each plane the line $\ell$ is a secant of the conic. The opposite centre is off that conic since a line contains at most two of its points.

The pairing descends to a perfect pairing of the two vector planes $z^\perp/\langle w\rangle$ and $w^\perp/\langle z\rangle$. Orthogonality therefore matches the pencil at $w$ in the first projective plane to the pencil at $z$ in the second by a projectivity, fixing $\ell$. Indeed a two-dimensional annihilator direction is given by applying an invertible linear map and a quarter turn in coordinates. Every point on a line is perpendicular to every point on its partner. Use matched projective parameters with $\ell$ at infinity.

In either plane choose coordinates with the off-conic pencil centre $(1:0:0)$. Write the equation as $aT^2+L(X,Y)T+Q(X,Y)=0$ with $a\ne0$. Completing the square shows that $L^2-4aQ$ is a nonsingular binary form. It has nonzero square value at infinity because $\ell$ is a secant. After square scaling, the affine parameters yielding secants are those where a monic squarefree quadratic takes a nonzero square value. Denote the quadratics by $f_1,f_2$ respectively.

For the quadratic character $\chi$ with $\chi(0)=0$, sum $(1+\chi(f_1))(1+\chi(f_2))/4$ and discard at most four roots. The two individual sums have absolute value at most $\sqrt q$ each. The product sum is nonnegative if the quadratics agree, and otherwise is at least $-3\sqrt q$, since their product has a root of odd multiplicity over the algebraic closure. These are precisely the nonsquare cases of the character estimate. Thus at least
$$
                 q/4-5\sqrt q/4-4>\sqrt q/4
$$
finite parameters give simultaneous secants. The absent conic points can spoil at most $\sqrt q/4$ of these parameters in total. The surviving matched lines give distinct perpendicular chosen points. Indeed the planes intersect on $\ell$, and each finite line meets $\ell$ only at its off-conic pencil centre. This is impossible and proves (2).

## 5. The plane through the actual vertex

Here $q=p$ is prime. In horizontal dimension two write a vertex as $(u,z)$ with $u\in\mathbb F_p^2$, $z\in\mathbb F_p$. Use the projective representative $(1,u,z)$ and the alternating nondegenerate pairing
$$
      B((a,u,z),(b,v,w))=aw-bz-\det(u,v).
$$
Two distinct such representatives are perpendicular exactly on a horizontal edge, since $u=v$ would require equality of the last coordinate. The extra point $(0,0,1)$ is nonorthogonal to every one of them. Thus any independent set in this chart has size at most $p^2-p^{5/4}/200$ by (2). The chart reduction also works in reverse on sending a chosen point of an admissible set to the extra point, by extending a symplectic basis.

Use the free group law $(u,z)(v,w)=(u+v,z+w+u\wedge v)$ in ambient dimension $m$. At any fixed vertex take a random left-translated horizontal subgroup on a uniform two-space through the identity. Its marking density is at most $r-r^{7/4}/200$, where $r=1/p$. Relative to its base the two uniform horizontal steps end at
$$
                        (a+b,a\wedge b).
$$
Conditional on $a,b$ independent, their span is uniform. Given that span the sum is uniform nonzero and the wedge uniform nonzero, independently. Indeed for any nonzero sum $u$ the equation $a\wedge u=z$ has $p$ solutions for each nonzero $z$. This part of the plane has fraction $(1-r^2)(1-r)$. The one-step law conditioned on a nonzero step gives the region with nonzero first coordinate and zero wedge, of fraction $(1-r^2)r$. The remaining zero-row part can be discarded for an upper bound. The conditioning errors tend to zero uniformly in the base as $m\to\infty$ at fixed $p$. Hence with $A$ the horizontal averaging operator
$$
    (1-r^2)((1-r) A^2 f+r Af)\le r-r^{7/4}/200+o_m(1).             \tag{5}
$$
This is where using the whole plane bound directly on the two-step law would give the wrong weight.

## 6. Pass to the reciprocal

Use only [horizontal residual §§1–3](horizontal-residual.md) up to the estimate on $y+\delta/2$, with one change. To prove (1) consider any sequence on which
$$
                   y=px-1/2\ge -r^{7/4}.
$$
The original restriction $y\ge0$ is now relaxed. Since $x<1/(2p-1)$ by horizontal match, we still have $y=O(r)$. Thus $U\ge L(x)=1/2+O(r)$, $B=1/2-y+O(r^2)$ and $\delta=B-U\ge0$, with $\delta=O(r)$, $\mathcal S+V=O(\delta)$, and $t=O(r^2)$. These statements follow from horizontal joint (5) at the actual $x$ and do not require a sign for $y$. The same comparison as in horizontal residual §3 yields
$$
             y+\delta/2\le O(r^2)+O(r\sqrt\delta),
             \qquad |y|+\delta=O(r^{7/4}).                         \tag{6}
$$
For the second assertion absorb $\delta/4$ and use the lower bound on $y$.

Now (5), even dropping $Af$, gives uniformly in the dimension limit
$$
                 TD=p^2(A^2f-x)
                    \le \frac1{2r}-\frac{r^{-1/4}}{200}+O(1).
$$
In the notation of horizontal residual (3) the left side is at least $r/4-O(r^2)$ by (6) of that note. Since $n_J\le r^2(1-x-U-V)\le r^2/2+O(r^3)$,
$$
            [J^2 TD]\le r/4-r^{7/4}/400+O(r^2).
$$
The last cost in that identity is $O(r^2)$. Its first term (4) has upper bound $-y-\delta/2+O(r^2)+O(r\sqrt\delta)$ using $V\ge0$ and $j=-2y-\delta-(1-r)V+O(r^2)$. Hence
$$
          y+\delta/2\le-r^{7/4}/400+O(r^2)+O(r^{15/8}).
$$
This proves (1), since sequences below the initial lower cutoff already have a larger gap.

More generally if the deficiency in (2) is at least $c q^{1+\alpha}$ for some fixed $0<\alpha<1$, the identical calculation gives $\liminf p^{3-\alpha}(1/(2p)-x)\ge c/2$. In (6) start with $y\ge -(1+c)r^{2-\alpha}$, and the final variance cost is $O(r^{2-\alpha/2})$. This generalization is conditional on the corresponding finite-geometry estimate.

## 7. Ramsey consequence

Under the separate actual-mark inputs of [horizontal product §1](../horizontal-product.md), the strict inequality gives **$2p$ colours for a prescribed pivot, $4p^2$ for either of two specified pivots and $8p^3$ for any of the three** on class-at-most-two tables with derived exponent dividing the sufficiently large fixed prime $p$. One can even take $\lfloor8p^3+c p^{5/4}\rfloor$ for any fixed $c<3/25$ at three pivots. Indeed $x^{-3}\ge8p^3+(3/25-o(1))p^{5/4}$ when $x>0$, and the zero case has no finite restriction. For two pivots the analogous additional term is $c p^{1/4}$ for any fixed $c<1/25$. These are sufficient palette sizes for $\Omega_p(|G|^3)$ distinct monochromatic four-sets on at most seven points, by the largest colour and the ordered-to-unordered comparison of horizontal residual §7. This uses the earlier provisional inverse-theorem transfer. The graph result (1) needs no such input. There is no claim for arbitrary Steiner systems or for small primes in this asymptotic argument.

## 8. Uniform and explicit prime estimates

There is a useful elementary input even at small primes. We recall an argument for Tallini's bound $|O|\le p^2-p+1$. If there is a line with $k\ge3$ points, take it for $U$ in the array of §2. There are only $(p+1-k)(p+1)$ cells outside those $k$ points. Otherwise every section $O\cap z^\perp$ together with the outside point $z$ is an arc. A plane arc has at most $p+2$ points by counting lines through one of them. Equality would give only secants or empty lines, impossible by counting the odd number $p+2$ through an outside point. Hence $m_z\le p$. On a totally isotropic line through a chosen point $a$, sum $m_z$ over the $p$ other points. The contribution from $a$ is $p$, and every other chosen point contributes once since it is not perpendicular to $a$. This gives the bound, including the trivial empty case.

Let $I$ be an upper bound on the number of independent points in the two-dimensional chart. The preceding argument gives $I=p^2-p$. From §5 in the dimension limit,
$$
       A^2 f\le \frac{I r^3}{(1-r)(1-r^2)}-C r Af .                \tag{7}
$$
In [horizontal joint §4](horizontal-joint.md), replace the term $p^3 h$ in $B_0$ by $I/((1-r)(1-r^2))$. Indeed the coefficient on $Af$ in (7) is unchanged from the line estimate. In [horizontal residual §5](horizontal-residual.md) replace the penultimate coefficient $p b_0$ in (12) by the nonnegative trial upper bound
$$
                  \frac{I r}{(1-r)(1-r^2)}-p^2 x_0 .              \tag{8}
$$
This drops the $Af$ term. The inputs at $3$ and $5$ are $I=6$ and $I=17$ respectively. For the latter the [integer search](check_horizontal_five.py) left-translates a putative independent set of size 18 to contain the origin. Its second point can be taken as $(0,0,1)$ or $(1,0,1)$ by $(u,z)\mapsto (Au,\det(A)z)$ for invertible $A$. In the second case the free choice of a second basis vector fixes its determinant. A clique search on compatibility of the remaining points excludes 16 more points in both cases. Each pruned prefix has a proper colouring with fewer colours than the required clique. A 17-element witness is also checked pairwise.

The [finite tests](check_horizontal_plane_trials.py) give the following strict graph bounds. The palette columns have the same **conditional** status as §7.

| $p$ | $x$ below | one pivot | either of two | any of three |
|---:|---:|---:|---:|---:|
| 3 | .195921 | 5 | 5 | 5 |
| 5 | .105971 | 9 | 89 | 840 |
| 7 | .074030 | 13 | 182 | 2464 |
| 11 | .046028 | 21 | 472 | 10254 |
| 13 | .038797 | 25 | 664 | 17124 |

In particular for every odd prime $x<1/(2p)+.9/p^3$. For $p\ge13$ one may replace $.9$ by $.75$. Also $x<1/(2p)$ for every prime $p\ge 600^4$. The numerical cutoff is only sufficient. The next paragraph gives the large-prime calculation, and the checker covers the smaller trials, including $.75$ for odd integers from 13 to 99.

### Proof of the explicit large-prime bounds

Suppose $r\le.01$, $x\ge x_0=r/2+c r^3$ with $0\le c\le.75$ and $I=p^2-dp$ with $1\le d\le3$. Use the notation of horizontal residual §5. Its elementary estimates now read
$$
 \begin{gathered}
  C\le1.011,\quad x_1\le.506r,\quad L_0\ge.495,\qquad
  .5\le B\le .5+(1.01-c)r^2,\\
  \eta>0,\quad E\le.511,\quad m\le.511r,\quad t_*\le1.2r^2,\quad
  N\le.506r^2,\quad M\le.511.
 \end{gathered}
$$
Indeed $L_0=.5-.5r+c(1+r^2)Cr^2$ and the numerator of $B$ less half the denominator is $r^2(C/2+1/2-c+c r^2)-e/2$ with $0\le e\le1.03r^3$ as in horizontal residual §6. The coefficient $C(U+aV+t)$ in (4) there lies between $.494$ and $.51$, while $j\le (1.01-2c)r^2-\Delta-.99V$. Thus their product is at most
$$
                 (.516-.988c)r^2-.494\Delta-.489 V .
$$
The coefficient in (8) lies between zero and $1/(2r)+1.03-d$. Multiplying the latter by $r^2(.5-.5r+\Delta)$ bounds its contribution by
$$
              r/4+(.275-.5d)r^2+.006\Delta .
$$
The last cost in (12) is at most $.256r^2$, and the other terms apart from the first product cost at most $.001r^2+.003V+.72r\sqrt{\mathcal S}+.19r\sqrt V$, using the actual centered variance. The lower bound $\mathcal L$ is at least $r/4-.013r^2-.011\Delta-.011V$ by the same calculation with $B\ge.5$, $2B\le1.001$, and $\sigma\le.511\Delta$. Absorb $.9\mathcal S\le.46\Delta$. Completing the two squares gives the necessary condition
$$
    0\le .516+.275+.256+.001+.013+.72^2/3.6+.19^2/1.8
                 -.988c-.5d< 1.23-.988c-.5d .
$$
This fails for $c=.75,d=1$ by the elementary plane estimate. For $p\ge600^4$, (2) permits $d=3$ and the test fails already at $c=0$.

## 9. Checks and limitations

[Plane and polar count checker](check_horizontal_ovoids.py) verifies the affine chart, the two-step multiplicities, the deficit identities, the projections by direct evaluation and the bounds (3)–(4) for 77 small admissible sets at orders 3, 5 and 7. It checks 9,060 outside poles, 4,652 ordinary secants and 576 lines with at least three chosen points, counting occurrences across instances. It also checks the rational end constants in §§3–4. This does not certify the underlying arc or character theorems. All results of this note are local and unrefereed.

## 10. Partial colourings

Under the same inputs as §7, fix $j$ and $p\ge5$. Suppose at most $(2p)^j$ colours mark pairwise disjoint sets of cells, leaving a fraction $u$ blank. If the total number of monochromatic witnesses at the tested pivots is subcubic then
$$
          \liminf_{|G|\to\infty} u\ \ge\ 1-(2p)^j x^j.
$$
Apply the single-mark conclusion to each colour, or pass to a subsequence maximizing the coverage and use its largest colour. In the latter argument the colour is allowed to vary along the subsequence. By (1) the right hand side is at least $(j/200-o(1))p^{-7/4}$ as $p$ grows. Thus at any fixed $a<j/200$ and every sufficiently large fixed prime, even deletion of at most $a p^{-7/4}$ of **all cells** still forces $\Omega_{p,a}(|G|^3)$ witnesses in at least one tested pivot. Uniformity at each fixed prime follows by contradiction along a sequence with normalized counts tending to zero. This statement concerns an arbitrary blank set of cells. No condition is imposed on the colours around it.

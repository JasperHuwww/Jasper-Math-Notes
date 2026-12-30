# A maximum cut and a nine-position charge for nonreturns

[PROOF, provisional hand proof with a rational scalar check] We use the high-triangle theorem in [triangle moves](ramsey/triangle-moves.md) with the direct estimate in [triangle overlap](triangle-overlap.md), and the chord test of [odd cliques §2](ramsey/odd-cliques.md). The starting two-row counts are those of [triangle cuts §3](ramsey/triangle-cuts.md). In this note the two sides of the cut may each contain high edges. The optimization accounts for these edges, including how they use the same missing pairs.

## 1. Statement

Let an order-$m$ partial Latin table have $H=o(m^2)$ ordinary holes. In one projection assume signs on all filled positions with product $-1$ on every fully occupied nontrivial matched rectangle. If $I$ is the number of intercalates, then
$$
     \limsup 4I/m^3 < 0.6115 .
$$
If such signings exist on at least two projections, possibly with different signs, then
$$
     \limsup 4I/m^3 < 0.607 .                                      \tag{1}
$$
This is a necessary condition on the base in [checker lift §1](checker-lift.md). We do not obtain nonexistence of such bases.

Choose the high graph on labels of the first projection with $f\ge1-\theta_m$, choosing $\theta_m\downarrow0$ slowly enough in [five swaps (4)](five-swaps.md). Apart from $o(m^2)$ pairs the remaining $f$ are at most $1/4+o(1)$. The graph has $o(m^3)$ triangles by the high-triangle theorem. Work along any subsequence with convergent scalar quantities, passing further as needed. Its limiting ordered density $h$ satisfies
$$
                       \lim 4I/m^3\le 1/4+3h/4.                    \tag{2}
$$
We will rule out $h\ge1/2-q$ at $q=0.018$ for one signing and $q=0.024$ for two.

## 2. Maximum cut

Choose a maximum cut with sides $A,B$ of proportions $u=1/2-z\le v=1/2+z$. Write $D$ for the number of missing high pairs from $A$ to $B$ divided by $m^2$, and $i_A,i_B$ for the ordered internal edge counts on this same scale. Throughout inequalities on normalized quantities are given in the limit. Then
$$
  D+z^2\le q,\qquad 2z^2+2D-i_A-i_B\le q .                         \tag{3}
$$
For the first inequality discard $o(m)$ vertices with more than $o(m^2)$ incident triangles. A remaining vertex of maximum degree $\lambda m$ has a neighbourhood with $o(m^2)$ internal edges. On its complement the normalized sum of degrees is at most $\lambda(1-\lambda)+o(1)$. The cut by that neighbourhood has at least $h-1/4-o(1)$ in one-way units, which the maximum cut attains or improves. The second inequality follows by adding the edges of the cut and the two internal counts.

On side $A$ call an endpoint small if its normalized degree $d$ across the cut is at most $v/2$. Let $r$ be the missing area at these endpoints, the sum of $v-d$ over them divided by $m$. Use $t$ on the other side, with threshold $u/2$. Use the actual finite proportions in the definitions. Then
$$
          0\le r,t\le D,\qquad r+t\le D+\frac{4rt}{uv}.            \tag{4}
$$
Indeed the two sets of small vertices have sizes at most $2rm/v$ and $2tm/u$. The area counted twice is at most the rectangle they span.

The internal estimates are
$$
\begin{split}
 i_A&\le (2r/v)^2+
         \frac{2r\sqrt{D-r}}{v-\sqrt{D-r}},\\
 i_B&\le (2t/u)^2+
         \frac{2t\sqrt{D-t}}{u-\sqrt{D-t}}.                        \tag{5}
\end{split}
$$
Here thresholds at $v/2,u/2$ need a minor convention. Internal edges with both endpoints **strictly** above $v/2$ can have a vanishing fraction of common neighbours. To exclude a mass accumulating just above the threshold, use $v/2+\epsilon_m$ in the definition of small on $A$ and $u/2+\epsilon_m$ on $B$, taking $\epsilon_m\downarrow0$ so slowly that only $o(m^2)$ edges have codegree above $\epsilon_m m$. This leaves (4) unchanged in the limit. All subsequent estimates use this convention.

To prove (5), remove those exceptional edges from the internal count only. There are now no internal edges between two large vertices of $A$. From a small vertex to large ones the internal degree in normalized units is at most $d$ by maximality of the cut. For each such large neighbour the missing degree across the cut is at least $d-\epsilon_m$, by the codegree bound. Thus the same internal degree times $(d-\epsilon_m)_+$ is at most $D-r$. Using $\min(d,(D-r)/d)\le\sqrt{D-r}$ with this vanishing error, the internal degree to large vertices divided by $v-d$ is at most
$$
                   \frac{\sqrt{D-r}}{v-\sqrt{D-r}}+o(1).
$$
Indeed the ratio $d/(v-d)$ increases up to $d=\sqrt{D-r}$, and $(D-r)/(d(v-d))$ decreases from there to $v/2$. This also follows by compactness for sequences with $D-r\to0$, using the first bound at $d\to0$. Average with weight $v-d$, double and add the small-small area. This gives (5) and its transpose. Both denominators stay positive by (3).

## 3. Transition tests

On an ordered pair of distinct rows $x,k$ use the partial permutation $p$ on labels given by $M_b x=M_{p(b)}k$, with $M_b$ the matching of $b$. For $a=p(b)$ and $c=p^{-1}(b)$ call $b$ a nonreturn if both exist and $a\ne c$. Define $g_A(x,k)$ to be the fraction, in units of $m$, of nonreturns with $a,b,c\in A$. Write $T_A(x,k)$ for the fraction of all columns supporting an $A$ entry at both rows. Use the same definitions for $B$. The following consequence of [odd cliques §2](ramsey/odd-cliques.md) is used with either part first.

For all but $o(m^4)$ choices of $x,k,b,j$ with $b$ a nonreturn and $p(j)$ defined, there is a missing high edge in
$$
            \{p^{-1}b,b,pb\}\ \times\ \{j,pj\}.                  \tag{6}
$$
Indeed $j,pj$ take the two starts to a common column. If all six pairs are high, the two letters transport the equality $bab=c$ at $x$ to $k$. The resulting three-by-three array in the cited proof has opposite parity requirements. The failure charges use $x,b,a$ or $x,b,c$ as injective keys on the original records, and the same bounds on $k,b,c$. For the two extra corners use the three-letter paths $aba$ and $cbc$ after the transfer. No cost for a five-edge endpoint is assumed. In particular for almost all row pairs the exceptional fraction of $b,j$ is $o(1)$ simultaneously for all the tests below.

## 4. One signing

Write $g=g_A$, $p_0=\lim\mathbb E g$. By counting $x,b,a$ and subtracting transpositions inside $A$ we get
$$
               p_0\ge \tfrac34(u^2-i_A)-D.                       \tag{7}
$$
The transposition contribution is at most $i_A+(u^2-i_A)/4+o(1)$ by the pair dichotomy. A nonreturn with $c$ outside $A$ has $b,c$ also failing to return at $x$. This costs at most $D+o(1)$ by the injective key $x,b,c$. Missing paths and chords cost $O(mH)$ in cubic units before normalization, as in the cited proof.

Also $\lim\mathbb E g T_B\le6uD$. In (6) take $j,pj\in B$. For each of the six possible missing edges, fix the corresponding letter in $A$. Each has at most $m|A|$ choices for the record by the two keys, and $j$ is determined by $j$ or $pj$ at the given row pair. This is the common charge of [triangle cuts (6)](ramsey/triangle-cuts.md).

The extra information is $0\le g\le T_A\le u$, with $\mathbb E T_A=u^2+o(1)$ by the column degrees. Take $g/T_A=0$ at zero. Then
$$
       \limsup\mathbb E(g/T_A)\le1-u+p_0/u
$$
by bounding $1-g/T_A$ below by $(T_A-g)/u$. Thus $\liminf\mathbb E g T_A\ge p_0^2/(v+p_0/u)$ by Cauchy. Since $T_B=2z+T_A+o(1)$ in mean absolute error by complementation, we get
$$
                 p_0\left(2z+\frac{p_0}{v+p_0/u}\right)
                                       \le 6uD.                  \tag{8}
$$

## 5. Two signings

Transpose the first projection if necessary so the second signing applies with the rows as labels. By the pair dichotomy and triangle bound there, at least $1/2-o(1)$ of the ordered row pairs have at most $(1/4+o(1))m$ vertices of $p$ in transpositions. The mean fraction of transitions from $A$ to $B$ outside transpositions is at most $D+o(1)$, by the high test at $b,pb$. Hence we can choose such a row pair with that fraction $j\le 2D+o(1)$, with $p$ defined and onto outside $o(m)$ exceptions and with (6) true outside $o(m^2)$ exceptions. The reverse transition fraction outside transpositions is the same up to $o(1)$. All assertions below refer to limits along these choices.

Let $l_A,l_B$ be the fractions of all labels in internal transpositions on the two sides, and $c$ the fraction of transitions from $A$ to $B$ in transpositions. We have
$$
 l_A+l_B+2c\le1/4,\qquad
 g_A\ge u-l_A-c-4D,\qquad g_B\ge v-l_B-c-4D.                    \tag{9}
$$
At most $2j$ nonreturns in normalized units on each side have a neighbour on the wrong side.

Now partition the missing pairs defining $D$ by whether their two letters belong to transpositions. For a pair of centres counted in $g_A,g_B$ consider the $3\times3$ array of edges of $G$ on their two triples. Each of the two consecutive $3\times2$ strips and each of the two consecutive $2\times3$ strips must contain a missing edge by (6), up to $o(m^2)$ exceptional centre pairs. The latter follows since the four uses involve only partial injections on either centre. Therefore the number missing plus the indicator that the centre is missing is at least two. Every missing pair used here has both letters outside transpositions. It can be counted at most nine times in the arrays and once in their centres.

A centre counted in $g_A$ and a letter in an internal $B$ transposition use a $3\times2$ strip. Every missing pair used here has only the second letter in a transposition and is counted at most six times. The transpose uses disjoint pairs once again. Hence
$$
              D\ge g_A g_B/5+(g_A l_B+g_B l_A)/6 .              \tag{10}
$$
There is no independence hypothesis on the two letters of a transition.

Put $a_0=u-1/8-4D$, $b_0=v-1/8-4D$, $r_0=1/8-c$. By (3), $u-1/4-4D\ge3/16-4q>0$. Thus we may substitute the lower bounds from (9) in (10). With $A'=a_0+r_0,\ B'=b_0+r_0$ this gives
$$
 5D\ge A'B'-(A'l_B+B'l_A)/6-2l_A l_B/3
     \ge A'B'-B'r_0/3-2r_0^2/3 \ge a_0 b_0 ,
$$
since $l_A+l_B\le2r_0$ and $B'\ge A'$. Equivalently
$$
                    5D\ge(3/8-4D)^2-z^2.                        \tag{11}
$$

## 6. Scalar check

[Exact checker](code/check_codex_chord_cuts.py) excludes (3)–(5) together with (7)–(8) at $q=0.018$ in 22,600 boxes. With (11) in place of (7)–(8) it excludes $q=0.024$ in 9,679 boxes. It starts with $0\le z\le\sqrt q$, $0\le D,r,t\le q$, rounds square roots upwards by integer square roots and bisects all four variables cyclically. In (5) the numerator uses upper endpoints for $r,t$ outside square roots and upper endpoints for $D-r,D-t$ under square roots. The denominator uses lower bounds for the relevant class sizes. The lower bound in (8) uses the lower endpoint of $p_0$ only when positive, by monotonicity. The checker also enumerates the 512 local missing patterns. The structural inputs and limiting steps are hand proofs.

This proves (1) by (2). The bound on a dense restriction without a new incidence hypothesis remains $5/8+o(1)$ from [triangle overlap](triangle-overlap.md).

## 7. Eliminating the warm contribution on common neighbourhoods

[Local triangles §5](local-triangles.md) sharpens (1) to
$$
 \limsup 4I/m^3 < 0.491 \quad\text{with one signing},\qquad
 \limsup 4I/m^3 < 0.488 \quad\text{with two signings}.             \tag{12}
$$
In fact let $Z(a,c)=\mathbb E_b G(a,b)G(c,b)$ for the slow high graph of §1 and write $d_a$ for its normalized degree. Then
$$
                           \mathbb E f(a,c) Z(a,c)=o(1).
$$
A positive contribution would give a positive density of local triangles since the two high edges fail to interchange on only $o(m)$ inputs, uniformly. The contribution with $a=c$ vanishes by convention.

For $0<\lambda,\eta<1$, the ordered area of pairs with $Z\ge\eta$ is at least $h-2\lambda-\eta/\lambda-o(1)$. Indeed average $Z(a,c)/d_a$ on $d_a\ge\lambda$ using full denominators. Summing over $c$ first gives the average of $G(a,b)d_b/d_a$ there. Restrict to $d_b\ge\lambda$ too and symmetrize to obtain at least the edge density on those endpoints by arithmetic-geometric means. The ratio is at most one everywhere on the restriction, and at most $\eta/\lambda$ for $Z<\eta$. This is the degree argument of [triangle threshold](ramsey/triangle-threshold.md).

At fixed $\lambda,\eta$ the high graph has negligible intersection with $Z\ge\eta$, by the same weighted estimate. On the other pairs outside the high graph use the dichotomy from §1, and send $\eta$ then $\lambda$ to zero. This yields
$$
                  \lim 4I/m^3\le h+\tfrac14(1-2h)=\tfrac14+h/2 .
$$
The strict upper bounds for $h$ in §§4–6 give (12). The estimate of this paragraph also holds in any label subset of positive limiting fraction with internal normalization and the corresponding internal $h$. The chord optimization used for (12) is global.

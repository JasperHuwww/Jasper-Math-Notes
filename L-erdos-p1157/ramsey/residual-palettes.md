# The leading large-palette constant after a common trimming at strength at least three

[PROOF, provisional, high priority independent review] Uses [trimmed designs](trimmed-designs.md) for colours and [greedy entropy](greedy-entropy.md) for uncoloured counts including critical subpatterns. The elimination of triangle types uses a regular version of [palette powers §4](palette-powers.md). This is an optimization in the order of limits $n$ first, then $k$.

## 1. Statement

Fix $r>t\ge3$, $\ell=r-t$ and $d(F)=v(F)-\ell |F|$. Take the four-edge packing types $F$ of [greedy entropy (6)](greedy-entropy.md), with $d(F)=t+1$ and $d(H)\ge t$ for every nonempty $H\subseteq F$. Give each weight $c_F=(\ell !)^{4}/|\operatorname{Aut}(F)|$. Partition the types in this order.

* Critical types have a three-edge subpattern $H$ with $d(H)=t$.
* Of the others, triangle types have three blocks with common intersection of size $t-2$ and all pair intersections of size $t-1$. Removing this common set gives a loose triangle.
* Write $\mathcal R$ for the remaining types.

For a symmetric probability vector $f=(f_i)_{i=1}^b$ on $r$ independent labels in a finite probability space, write $t_F(f_i)$ for the product mean on independent vertex labels reused at all incidences. Set
$$
          C^*_{r,t}=\inf_{b\ge1,f}
                 b^3\sum_{F\in\mathcal R}c_F\sum_{i=1}^b t_F(f_i).
                                                                         \tag{1}
$$
With high probability there is a subfamily $A$ of the uniform labelled $S(t,r,n)$ missing $o(n^t)$ blocks, independent of the colouring, such that for the minimum monochromatic count $M_k(A)$ on **all** sets of four distinct blocks spanning at most $4\ell+t+1$ points,
$$
            \lim_{k\to\infty}\limsup_{n\to\infty}
                \Pr\{|k^3 n^{-t-1} M_k(A)-C^*_{r,t}|>\epsilon\}=0
                  \qquad(\epsilon>0).                               \tag{2}
$$
Here a deterministic choice of a suitable trimming is made at each order, with arbitrary behaviour on failure events. In particular
$$
           \frac{\ell^4}{128(t-3)!}\le C^*_{r,t}
                           \le\sum_{F\in\mathcal R}c_F.                \tag{3}
$$
The lower bound from (1) at every fixed $k$ applies also on the whole design. The upper conclusion concerns the common trimming only.

For the lower bound in (2), every residual type satisfies the stronger subpattern condition of trimmed designs, since a pair intersects in at most $t-1$ vertices. Apply the forward transfer simultaneously, divide by the automorphism numbers, and use (1) at $b=k$. For the upper bound in (3) take $b=1$. The pair circuit belongs to $\mathcal R$. Its three-edge subpatterns have $d=t+2$ and a disjoint pair outside the core. The four-corner inequality in [pair circuit §5](pair-circuit.md) gives the lower bound in (3).

## 2. A palette suppressing triangle types and leaving the residual types unbiased

We construct an auxiliary random $p$-colouring for $p\to\infty$ with these properties for each fixed occurrence in any packing:
$$
 \Pr(\text{monochromatic})=
      p^{-3}\quad (F\in\mathcal R),\qquad
 \Pr(\text{monochromatic})=o(p^{-3})\quad(\text{triangle types}).     \tag{4}
$$
All estimates are uniform over the finitely many types at fixed parameters. This colouring can have long-range correlations.

Write $s=\ell+2$ and use a large prime $m>s$. On $s$ disjoint classes indexed by $0,\ldots,s-1$ of size $m$ take the edges of lines $j\mapsto x+jy\bmod m$, $x\in\mathbb Z/m$, with slopes in a set $Y\subseteq[1,\lfloor m/(2s)\rfloor]$ of size $m^{1-o(1)}$ without nonconstant weighted averages of the form in palette powers §4. The construction there applies on this shorter interval. Congruences in those equations are equalities since both sides lie below $m$. The edge system is linear and has no loose triangle. It is regular, since each fixed slope gives a partition of the vertices. Under uniform independent vertex labels its edge indicator has mean $\mu=m^{-\ell+o(1)}$ and conditional mean exactly $\mu$ given any one input.

A loose triangle has product mean $O(m^{-3\ell-1})$. Indeed it has $3s-3=3\ell+3$ vertices and all three edges map to a common edge by the collapse argument. For $B_s,S_s$ the corresponding bound is $O(m^{-4\ell-1})$. Fix $m$ large enough that these three bounds on the actual means are at most $\mu^{j+\eta}$ for $j=3,4,4$, respectively, for some $\eta>0$. All other subfamilies we will need have independent edge events. In a linear family of at most three edges without a loose triangle there is always a block whose intersection with the union of the others has size at most one. Integrating its private labels and using regularity gives a factor $\mu$, recursively. Applying this also to every subfamily gives independence.

For every $(t-2)$-set $A_0$ independently label all points off it by this alphabet. A block passes if it passes the line test in the residual positions for **each** of its $g=\binom r{t-2}$ cores. Its success probability is $\theta=\mu^g$. To compute joint success for four blocks, group the tests by the core used. The residual subfamily at that core is linear. A core appearing four times gives the expanded split or sail by the span equality and the linear classification of [negative four §1](negative-four.md). Both contain a loose triangle. A core appearing at most three times contributes the independent product unless it sees a loose triangle, when it gives a saving. Consequently for a residual type the four success indicators are independent, by the same reasoning on every subcollection. On a triangle type the probability that all four pass is at most $\theta^{4+\eta/g}$.

Repeat with $a$ independent copies, requiring success in all copies, with
$$
            (\log p)^2/p\le z=\theta^a<(\log p)^2/(p\theta)
$$
for large $p$. Take $p$ independent trials of this conjunction, one per colour. Each block chooses uniformly among its successful colours, or uniformly over all colours if none succeeded, with independent private choices. For residual types the four lists are independent and each colour marginal is uniform by symmetry. For triangle types a union bound gives
$$
                 p z^{4+\eta/g}+4(1-z)^p=o(p^{-3}).
$$
This proves (4). The regularity of the line system was needed for exact unbiasedness.

## 3. Critical triples and an auxiliary palette for repairs

For the common trimming use all conclusions needed above and below. For every critical triple type $H$ include the uncoloured tests of greedy entropy. Also include all unions of any four-block target and a critical triple sharing at least one block. There are finitely many identifications. If $b$ vertices and $s'$ blocks are shared, then $b\ge\ell s'+t$ by (1) of greedy entropy applied inside the triple. Hence
$$
               d(F\cup H)=d(F)+t-b+\ell s'\le t+1.
$$
After the common trimming the total number of incident target-triple pairs is $O_{r,t}(n^{t+1})$, using the absence assertion when a subpattern has $d<t$. This argument includes triples already in the target. For other types with fewer than $4\ell+t+1$ vertices the total is $O(n^t)$ or zero. All these estimates are independent of $k$. The transfer for each fixed palette can be included by a slow diagonal without affecting the order of limits.

Fix a field with $b$ colours as in (1). Choose integers $p\ge1$ and $j=\lceil k^{1/2}\rceil$, and take $q'=\lfloor(k-j)/(bp)\rfloor$. For large $k$ use three independent components for the initial $bpq'$ colours:
1. the field colouring on independent vertex labels with private conditional colour draws,
2. the $p$-colouring in (4),
3. an independent uniform tag from $[q']$ on every block.

Mark all blocks in any initially monochromatic critical triple. Recolour the marked blocks independently and uniformly from $j$ disjoint reserved colours. No critical type can now be monochromatic in the initial palette. For each incident target-triple pair, the probability of an initially monochromatic triple is at most $(q')^{-2}$ by the tags. A target monochromatic in the reserved palette must have a marked block and, conditional on the marks, has probability at most $j^{-3}$ to be monochromatic there. Thus all reserved-colour targets cost in expectation at most
$$
               O_{r,t}\big((q')^{-2}j^{-3}n^{t+1}\big).               \tag{5}
$$
This is $o_{k\to\infty}(k^{-3}n^{t+1})$ at fixed $b,p$. We do not make a degree assumption for the marked blocks.

Initial colours surviving on a residual type have monochromatic probability bounded by the initial probability $(p q')^{-3}\sum_i t_F(f_i)$. For triangle types use $(q')^{-3}o_{p\to\infty}(p^{-3})$ by (4). Use the sharp uncoloured counts on $A$ and take expectations. After normalizing by $n^{t+1}/k^3$, first let $n\to\infty$ at fixed $k$, then $k\to\infty$ at fixed $b,p$. The residual contribution is at most the functional in (1) for the chosen field, and (5) tends to zero. Now let $p\to\infty$ at fixed $b$ to remove the triangle contribution, and finally approach the infimum over $b,f$. This proves (2). In particular no rate of approach to the infimum in (1) is required.

## 4. Small orders of uniformity

[Exact enumeration](check_four_shapes.py) represents a four-block pattern by the sizes of its fifteen Venn cells. The automorphism order is the product of the cell factorials times the number of block permutations preserving the array. For $t=3,r=4$ the 15 types have total weight $457/128$, comprising two critical types of weight $5/32$, seven triangle types of weight $19/8$ and six residual types of weight $133/128$. A direct count on eight labelled points gives $143955$ sets, agreeing with $8!\cdot457/128$. The six remaining terms of (1) are as follows.

| Blocks | Weight |
|---|---:|
| abef, cdgh, abcd, efgh | $1/128$ |
| abfh, cdgh, abcd, efgh | $1/8$ |
| abef, acdg, bcdh, efgh | $1/32$ |
| abfg, acdg, bcdh, efgh | $1/2$ |
| abgh, abdf, cdgh, efgh | $1/8$ |
| abfg, abdh, cdgh, efgh | $1/4$ |

In particular the large-palette constant lies between $1/128$ and $133/128$. This does not evaluate the infimum. For $t=3,r=5$ the residual weight is $91/8$ out of $295/12$, and for $t=4,r=5$ it is $1655/384$ out of $3107/384$.

## 5. Summing the pairings before applying Cauchy

The lower bound in (3) can be multiplied by **three**, including the corresponding bound for the full uniform host at each fixed $k$. First take $t=3,r=4$. For a single nonnegative symmetric function $f$ on four independent labels write $\mu=\mathbb E f$ and
$$
     K(a,b,c,d)=\mathbb E_{x,y} f(a,b,x,y) f(c,d,x,y).
$$
The first and third entries of the table in §4 give respectively $A=\mathbb E K(a,b,c,d)^2$ and $C=\mathbb E K(a,b,c,d)K(a,c,b,d)$. Indeed in the third type integrate the repeated pairs $ef$ and $cd$ separately. Take the average of $K$ over the three unordered pairings of its four arguments. The average has mean at least $\mu^2$ by Jensen, and its mean square is $(A+2C)/3$. Thus
$$
             A+4C\ge A+2C\ge 3\mu^4 .                              \tag{6}
$$
With a common core of $t-3$ points and $\ell-1$ private points per edge these are still distinct residual types, with weights $\ell^4/(128(t-3)!)$ and four times that, respectively. Their intersections outside the core are opposite matching pairs with multiplicities $(2,2,0)$ and $(2,1,1)$. The automorphism orders on eight points are $8\cdot 2^4$ and $8\cdot2^2$. Condition on the core, integrate the private labels, apply (6) and use Jensen on the core. Summing over colours gives
$$
                 C^*_{r,t}\ge \frac{3\ell^4}{128(t-3)!}.             \tag{7}
$$
The same argument gives the coefficient in (7) times $\alpha^4$ for the number of these two types in any density-$\alpha$ subset of the full typical host, in $n^{t+1}$ units up to $o(1)$. Indeed apply trimmed designs with a blank colour on a common trimming, then use monotonicity. Thus for $t=3,r=4$ the range in §4 improves to $[3/128,133/128]$.

There is a larger family of such bounds. For each integer $h\ge1$ with $s=2h+1\le t$ and $h\le\ell$, set $m=3h+1$. Use $t-s$ core points and $\ell-h$ private points per block. The other $2m$ points each occur twice. The six intersections outside the core then have sizes $i,j,k$ on the three pairs of opposite edges of $K_4$, where $i+j+k=m$ and $0\le i,j,k\le 2h$. All these patterns are residual. Each triple of blocks uses all $2m$ points, so has $d=t+h+1$. Its common intersection is the core, of size less than $t-2$. Different $h$ give disjoint types.

After integrating the private points at fixed core, use a symmetric nonnegative function $g$ of $m$ labels. Denote the pattern product by $P_{ijk}(g)$, invariant under permutations of the three indices. In the aggregate weighted count, summing over **ordered** $i,j,k$ with the common multiplier
$$
       C_h=\frac{(\ell!)^4}{24(t-s)!\,((\ell-h)!)^4}
$$
and weight $1/(i!j!k!)^2$ gives the correct automorphism factors. The permutations of the four blocks act as all permutations of the three perfect matchings with kernel of order four. If the stabilizer on the three indices has order $u$, the block stabilizer has order $4u$ and there are $6/u$ ordered triples, giving the factor $1/24$ per ordered triple. The internal permutations of the intersection groups give $(i!j!k!)^2$.

At fixed $h+1\le i\le2h$, put $b=m-i\le2h$. On $2b$ independent labels average the kernel
$$
       K_i(X,Y)=\mathbb E_Z g(X,Z)g(Y,Z),\quad |X|=|Y|=b,\quad |Z|=i
$$
over all ordered partitions into two $b$-lists, ignoring internal order. Its mean is at least $(\mathbb E g)^2$. In its square, the second first-part meets the first first-part in $j$ positions in $\binom bj^2$ ways. Integrating gives
$$
   \sum_{j=0}^b \binom bj^2 P_{i,j,b-j}(g)\ge
                             \binom{2b}{b}(\mathbb E g)^4 .
$$
No term violates the pair cap because $b\le2h$. In any ordered triple at most two indices are at least $h+1$. By symmetry and nonnegativity the sum over all triples is at least $3/2$ times the sum over those with first index at least $h+1$. Consequently a general lower bound replacing (7) is
$$
    \boxed{\quad C^*_{r,t}\ge
     \sum_{1\le h\le\min(\ell,\lfloor(t-1)/2\rfloor)}
       \frac{3 C_h}{2}\sum_{i=h+1}^{2h}
          \frac{\binom{2(m-i)}{m-i}}{(i!)^2((m-i)!)^2} .\quad}        \tag{8}
$$
The $h=1$ term equals (7). The same whole-host lower interpretation holds for this sum and for every fixed palette. These counts do not give an upper estimate for the discarded part of the full host.

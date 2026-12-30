# Exact angle counts in a tight tripartite component

[PROOF, provisional, 2026-12-28] This arose from the [Wu–Peng review](wp-audit.md) and a comparison with the local [p1157 node statement](../lean/node_statement.lean). The main count in §2 and the general bounds in §3 do not require enumeration. Throughout $n$ counts all vertices unless the ambient ground set of the node is specified. All constants are upper bounds, with no claim of optimality or priority.

## 1. Count the witnesses with a triangle

Let $H$ be linear and tripartite, $M=|H|$, $T$ its number of unordered loose triangles. A loose triangle consists of three distinct triples spanning six points, equivalently three pairwise intersections at distinct points. For fixed $k\ge4$ let $N^\triangle_k$ count unordered sets of $k$ distinct triples on at most $k+3$ points **containing a loose triangle**. Assume $N^\triangle_k=o(n^3)$. This is weaker than an assumption about the number of all such sets. For example, the three rows and three columns of a three-by-three array have no loose triangle.

The tight closure lemma of [many.tex](many.tex) still applies. Call an angle extendible if it belongs to a set counted by $N^\triangle_k$. Growth from two intersecting triples by adding a third with two old points necessarily forms a loose triangle. Linearity forces these two old points to come from the different arms off their intersection. So every prefix reaching $k$ works. In the gluing proof for a closure of positive excess, the first whole closure already has a triangle. Thus the same count of exceptional angles applies, at most
$$
          \binom{k}{2}N^\triangle_k+(k-2)M/2=o(n^3).
$$
A component has angles as vertices with the three angles of each loose triangle linked. All but $o(n^3)$ angles are in components with $m<k$ member triples, tight span $m+3$, and with no exceptional angle. Indeed a component on at least $k$ triples reaches $k$ from every angle, and throwing away entire smaller components touched by an exception costs a bounded factor. Every angle is in at most two loose triangles by tripartiteness, so the discarded triangle count is also $o(n^3)$.

The same replacement by $N^\triangle_k$ works for the *linear* estimates in [transfer §§5–6](wp-transfer.md), including in a nontripartite linear system. Use this tightness reduction directly, without grouping arbitrary cyclic projections. A collision used there contains both witness triangles. The $k=4$ case has a loose triangle in every obstruction. The $k=5$ sealed families and reciprocal obstructions already have one. I do not make this replacement for simple systems in the diamond-removal step.

## 2. A prefix invariant

Let $K$ be a tight tripartite angle component, and use $m,A,L$ for its numbers of triples, member angles and loose triangles. Its used flags are pairs $(f,x)$ with some member neighbour of $f$ containing $x\notin f$. Then
$$
            L=m-2,\qquad A=2m-3,\qquad
            \#\{\text{used flags}\}=5m-6.                         \tag{1}
$$
In particular $C=m$ in [flag density](flag-density.md), so each member projection has a single nonempty tree, necessarily a path. Not every angle formed by two triples of this family has to be a member angle.

Start with an angle and explore $K$, adding a triple when first encountered. Every subsequent insertion uses exactly two old vertices and a fresh vertex by tightness. For each member angle count joins preceding its later arm. At most one is possible. Indeed in a join the later arm must use its *other* old point and the earlier arm supplies exactly one point in the remaining part, a pair with a unique completing block. The initial angle has zero joins preceding its later arm. Each loose triangle contributes twice, hence $2L\le A-1$. Connectivity gives $A\le1+2L$ since each triangle adds at most two new angles starting from one. Equality follows. In particular every other member angle has exactly one such earlier join.

At any prefix consider **all member angles with both arms in the prefix**, including those not yet visited. Each angle $xab,xcd$ has two possible cross pairs $ad,cb$ in the two parts different from the part of $x$. Keep the pairs uncovered by the prefix. We claim the kept pairs across all those angles are distinct. At the initial angle this holds. Suppose a new block is inserted. It closes a loose triangle on a previous member angle. It has only one pair of old points, so by the induction hypothesis can close only one such triangle. Every other member angle involving the inserted block and an earlier arm would need an earlier join, hence another triangle closing at this step. Thus precisely two new member angles occur. If the insertion is $zad$ with $z$ fresh, their remaining uncovered cross pairs are $zb,zc$. These are distinct from each other and from every previous pair because $z$ is fresh. This proves the claim and gives the first two equalities of (1). Tracking only already visited angles without the earlier-join equality would not justify this induction.

The initial angle uses four flags. At the two earlier roots $xab,xcd$ the new neighbour adds only $z$ to each outside set, since $d,b$ respectively were already used. At root $zad$ the other two triples use $x,b,c$. This adds five flags at each insertion. Two different components cannot spend the same flag, since two neighbours using it give a loose triangle with the root. This proves (1).

## 3. Density and the number of loose triangles

Put $r=k-1$. The two rates
$$
             \alpha_m=\frac{4m-6}{5m-6},\qquad
             \beta_m=\frac{m-2}{5m-6}
$$
increase with $m\ge2$. The available flag mass is $(n-3)M$. Summing twice the angle counts, using $\sum_v\deg(v)^2\ge9M^2/n$, and separately summing the triangles yields
$$
      \frac M{n^2}\le\frac{\alpha_r}{9}+o(1),\qquad
      \frac T{n^3}\le\frac{\alpha_r\beta_r}{9}+o(1).               \tag{2}
$$
Thus the edge coefficient is $(4k-10)/(9(5k-11))$ for every fixed $k\ge4$. For a balanced partial Latin square of order $u$ the occupancy coefficient is $\alpha_r$, since $n=3u$. This improves the tripartite estimate in [flag density](flag-density.md) when $k\ge5$ by replacing $\binom{k-1}2$ by $2k-5$ in its bound on $A$. At $k=5$ it recovers WP's tripartite $5/63$ with a triangle-containing supersaturation conclusion.

For $k=4$ use the better $M/n^2\le1/18+o(1)$ and $T/n^3\le1/216+o(1)$ instead. In WP (4)–(5) with the subcubic error, $\int h^2\le P/3\le1/9$, so $t(W)\le1/36$. The shadow triangle count is exactly $M+T$. Each shadow triangle not a block has three distinct covering triples, determining the loose triangle, and the three intersection points uniquely recover the shadow triangle.

## 4. Protected flags at six and seven edges

Use [transfer §5](wp-transfer.md) with one change. Allow $m\ge\max(4,k-3)$ for $k=6,7$. At $k=7$ the root and both triangles already give seven, so $m=4$ suffices. At $k=6$ each loose triangle has one outer tip in each part. Thus $x$ and $f$ uniquely specify the other two tips in $f$, and **the entire flag** is available even at six. Donors have size at most $k-m\le3$, strictly below all sources. This is the expense which must be allowed even when the flag is isolated in the source.

The finite input is small. The first angle is fixed with its three parts. Insert through an uncovered pair in distinct parts with a common neighbour. Try all choices with a new vertex in the third part. This gives $1,2,6,24,144$ labelled histories through sizes 2–6. After retaining components using all triples, the possible $(A,C,R)$ at $m=4,5,6$ are $(5,4,2),(7,5,2),(9,6,2)$ or $(9,6,3)$, where $R$ counts requests. The labelled search in [check_wp_tripartite.py](check_wp_tripartite.py) uses the independent flag test [check_wp_cross.py](check_wp_cross.py). The isomorphism search in the same tripartite checker uses the first flag test [check_wp_flags.py](check_wp_flags.py). They agree.

For a source add $R$ units to $5m-6$. Add to $2A$ and $L$ respectively at most $R$ times the two donor rates at $d=k-m$, taking $(0,0)$ for $d=1$, $(1/2,0)$ for $d=2$, and $(2/3,1/9)$ for $d=3$. This upper-bounds both actual rates simultaneously. For other components keep the original rates on any mass left. Discarded requests cost $o(n^3)$ as in the transfer proof. These are all the resulting pairs $(x,y)$ for sources.

| $k$ | $m$ | $R$ | $(x,y)$ |
|---|---|---|---|
| 6 | 4 | 2 | $(11/16,1/8)$ |
| 6 | 5 | 2 | $(2/3,1/7)$ |
| 7 | 4 | 2 | $(17/24,5/36)$ |
| 7 | 5 | 2 | $(5/7,1/7)$ |
| 7 | 6 | 2 | $(9/13,2/13)$ |
| 7 | 6 | 3 | $(2/3,4/27)$ |

For $k=6$ take $(h,j)=(2/3,1/7)$ and for $k=7$ take $(h,j)=(9/13,2/13)$. Every rate pair including the nonsources and zero obeys $jx+hy\le2hj$. The flag-mass average obeys the same inequality, so its two coordinates have product at most $hj$ by AM–GM. By the degree inequality in §3 this improves the triangle bound to $hj/9$. We obtain the following replacements of (2).

| $k$ | $M/n^2$ | $T/n^3$ |
|---|---:|---:|
| 6 | $11/144+o(1)$ | $2/189+o(1)$ |
| 7 | $5/63+o(1)$ | $2/169+o(1)$ |

The six-edge **edge** bound transfers to arbitrary simple tripartite systems with $N_6=o(n^3)$ by [transfer §2](wp-transfer.md). The seven-edge statement above uses linearity. The computations through $m=10$ also check (1) on 1, 1, 1, 1, 3, 4, 12, 27 and 82 spanning components respectively. The general proof of (1) does not depend on these data.

## 5. Exact relation to the local p1157 target

The [local signature](../lean/node_statement.lean) asks for $W$ of size at most $s+3$ with
$$
     2|W|+s\le3|E[W]|+6
$$
and a loose triangle inside $E[W]$ meeting $F$. Apply the preceding estimates to **$F$ alone** with $k=s$, on ground set $S$, and put $u=|S|$. Any witness counted by $N_s^\triangle(F)$ supplies $W$ by taking its union. It has at least $s$ edges and the triangle lies entirely in $F$. In particular the other hypotheses of the node can be retained unchanged.

If $\operatorname{tri}(F)\ge\eta n^3$ with fixed $\eta>0$, then $u=\Omega_\eta(n)$ since the shadow has at most $\binom u3$ triangles. Write $\tau_s$ for the triangle coefficient in (2), replaced at $4,6,7$ by §§3–4. The node conclusion follows, even with cubically many choices of edge sets, whenever
$$
             \liminf \eta(n/u)^3>\tau_s .
$$
For example $\eta>1/216$ suffices at $s=4$ regardless of $u/n$. This is stronger than the standalone asymptotic cutoff $4/486$ in the auxiliary hypothesis at $s=4$. Alternatively it suffices to have a fixed strict excess of $|F|/u^2$ above the edge coefficient. None of these conditions is assumed in the full problem. The result does not cover arbitrarily small $\eta$, and gives no unconditional proof of the complete node. This is a local mathematical comparison only.

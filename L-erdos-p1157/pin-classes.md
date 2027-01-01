# Two pinned neighbourhoods and a gap in the input distances

[PROOF, provisional hand proof] The application is at the half-density cap. Only the **distinct values** on one axis have to be separated. Multiplicities on that axis are arbitrary. No preliminary discretization on the other axes is assumed.

## 1. Hypotheses

Let $T$ be a partial Latin table on $X,Y,Z$ of common size $n$, with $|T|=(1/2+o(1))n^2$. Suppose the ordered count with two equal $Z$ entries and both crosses occupied is $o(n^3)$. Send the three parts to any group with bi-invariant distance by $a,b,c$, with
$$
          d(a_x b_y,c_z)\le e,\qquad 0\le e<1/8,                  \tag{1}
$$
apart from $o(n^2)$ occupied entries. All parameters may vary. Require $d(c_z,c_{z'})\ge1$ whenever $c_z\ne c_{z'}$. In particular the image can be arbitrarily small. Remove incorrect entries. By [half cap §1](half-cap.md), the occupancy $F$ of the remaining entries has cut discrepancy $o(1)$ from half. Discard $o(n)$ rows and columns so their remaining degrees are uniformly $(1/2+o(1))n$. Discarded vertices may be viewed as isolated for all bounds normalized by the original size. Write $N(x)$ for the remaining neighbours of a row.

Then, after a further $o(n)$ deletions on each input axis, **every** pair of remaining rows satisfies
$$
       d(a_x,a_{x'})\le 4e\quad\text{or}\quad d(a_x,a_{x'})\ge1-4e,
                                                                    \tag{2}
$$
and similarly on columns. The conclusion includes $e$ arbitrarily close to $1/8$ from below.

## 2. Pinning

Fix a column $p$ and a row $q$ independently. Restrict the inputs to $N(p),N(q)$, writing $N(p)$ for its set of neighbouring rows. Partition $N(p)$ by
$$
      I(x)=c_{T(x,p)}, \qquad
      J(y)=c_{T(q,y)}\quad (y\in N(q))
$$
for the two respective partitions. Give each output its actual value $c_z$ as name. Use only remaining triples. Each input class has coordinate diameter at most $2e$ on its axis. If two entries agree in both input names, their output coordinates are within $6e$, hence equal. If the first name and output agree, the column coordinates are within $4e$, so their two names at $q$ are within $6e$ and must agree. The other inverse direction is identical. This defines a partial Latin base on the represented name triples.

By [unequal names §§5–7](unequal-names.md) we have
$$
   \sum_{\alpha,\beta}
     \left|\sum_{x\in I_\alpha,\,y\in J_\beta}
                     (2F(x,y)-1)\right|=o(n^2),                   \tag{3}
$$
uniformly in both pins. In applying that proof, take the subtable with both ends restricted, extending by isolated vertices, and choose the two unary restrictions to be precisely the two domains. All the matched entries are aligned there. The two crossed indicators on any angle are unchanged by this input restriction. Thus the original two-sided angle error applies even if the restricted density is small. The global cut controls the sum before taking absolute values. In particular (3) needs no saturation of the restriction in ambient units.

## 3. Excluding intermediate distances

If two row neighbourhoods intersect, their coordinates are either at distance at most $2e$ or at least $1-2e$, by (1) at a common neighbour. Call $x$ bad if some other retained row $x^*$ has coordinate at distance strictly between $4e$ and $1-4e$. Fix one such mate for each bad row, with no bound on its reuse. For every $p\in N(x)$ and every $u$ in the class of $x$ at $p$ we have
$$
  2e<d(a_u,a_{x^*})<1-2e,\qquad
  N(u)\cap N(x^*)=\varnothing,\qquad
  |N(u)\triangle N(x)|=o(n).                                    \tag{4}
$$
The last estimate is uniform by the degree lower bounds and disjointness from the same set of size $(1/2+o(1))n$.

At any opposite pin $q$, let $V_x$ be the union of the $J$ classes meeting $N(x^*)$. A column $y$ in this union is within $2e$ of some column $v\in N(x^*)$. It cannot belong to $N(x)$, since the two entries $(x,y),(x^*,v)$ would force the row distance to be at most $4e$ or at least $1-4e$. It follows from (4) that every $u$ in the class of $x$ has only $o(n)$ neighbours in $V_x$.

For a fixed $I$ class $U$ its contribution to (3) is therefore at least
$$
         |U|\,\big(|N(x^*)\cap N(q)|-o(n)\big)
$$
for **each** bad $x\in U$. Use the maximum of the positive estimates, or average them over $U$ giving zero to its good members. Summing gives
$$
       \sum_{\text{bad }x:\ p\in N(x)} |N(x^*)\cap N(q)|=o(n^2).
$$
Average over independent pins. Each bad row has probability $1/2+o(1)$ of being at the first pin, and its mate has expected intersection $(1/4+o(1))n$ at the second, by summing the column degrees over its neighbourhood. Thus only $o(n)$ rows are bad. Transpose, using the opposite group, to obtain (2) on both sides.

## 4. A single partition on each part

Take now $e<1/10$. On each remaining input join precisely the pairs at distance at most $4e$. This relation is transitive. Indeed if $x,u,x'$ are successively joined but the outer pair is not, its distance is at least $1-4e$. Neither inner distance can be at most $2e$, since $6e<1-4e$. Both $N(x)$ and $N(x')$ are then disjoint from $N(u)$, so they intersect by the uniform half degrees. But the outer distance is at most $8e<1-2e$, forcing distance at most $2e$, a contradiction. This also covers zero error.

Give every input its resulting class as name and every output its $c$-value. The represented triples form a partial Latin base. Matching both input names gives output distance at most $10e<1$. Matching output and first input gives second input distance at most $6e<1-4e$, hence the same second class, and likewise in the last direction. Each class has diameter at most $4e$ on the two inputs and zero at the output.

By [unequal names](unequal-names.md), (3) now holds globally with any further common unary restrictions. If counts are subcubic at all pivots, this holds on all three projections. Only (1) with its **original** tolerance is used to get the cube hypothesis on representative samples. No claim is made that choosing arbitrary representatives preserves that accuracy on every base entry.

# Preparing a regular input part without increasing the order

[PROOF, provisional hand proof] This explains the scope of the degree assumptions in [commutator cover](latin-commutator-cover.md) and [slice defect](latin-slice-defect.md). Vertex splitting changes the tensor. The conclusions will be about the prepared table.

## 1. A finite reduction

Let $E$ be any partial Latin table with three parts of size $n$ and $|E|\ge\delta n^2$, where $0<\delta\le1$ and $n\ge400/\delta^2$. Designate any part as input. Then one can construct a partial Latin table $E'$ on three parts still of size $n$ such that
$$
 \deg_{E'}(u)=d=\lfloor\delta n/6\rfloor\ge\delta n/7
                      \quad\text{on the input part},\qquad
 \deg_{E'}(v)>d^2/n-4\ge\delta^2 n/100
                      \quad\text{on both other parts}.             \tag{1}
$$
There are maps of the three vertex sets to the respective original sets sending triples injectively to actual triples of $E$. Hence for **every** $j$ and $b$, unordered $j$-sets of triples on at most $b$ points in $E'$ inject into such sets in $E$. In particular no new target four-set is created. A colouring or marking of the retained triples can be pulled back.

Remove vertices of current degree less than $d$ successively, including isolates. At most $3nd$ triples are lost, so at least $\delta n^2/2$ remain. In each part assign to each surviving vertex of degree $a$ an integer number of copies between one and $\lfloor a/d\rfloor$, with sum exactly $n$. This is feasible because the number of survivors is at most $n$ and the sum of the upper bounds is at least $\delta n^2/(2d)-n\ge2n$. Partition the incidences at each vertex among its copies in groups of size at least $d$. Make these partitions independently in the three parts, using each retained triple only once. The result is linear since two coinciding coordinates would project to coinciding original coordinates, and each original triple has only one lift. In particular every degree is at most $n$.

## 2. Simultaneous integer rounding

Give each remaining triple at an input of degree $a$ weight $d/a$. The weighted input degrees are exactly $d$. Every other weighted degree is at least $d^2/n$. The following elimination keeps all input degrees and changes each other weighted degree by strictly less than four.

Keep every integral weight fixed. At each stage with $f>0$ strictly fractional entries retain the sum equations on all inputs incident to these entries, and at every other vertex incident with at least five fractional entries. Each active input has at least two such entries since its total is integral. The number of retained equations is at most $f/2+2f/5<f$. Take any nonzero real kernel vector on the fractional entries, and move until one reaches zero or one, maintaining all bounds. This terminates in at most the initial number of triples. When a noninput equation is first omitted, at most four strictly fractional terms remain and only these can change later. Thus its total error is strictly less than four, also when the equation was omitted from the start. Keep the final weight-one triples. The constants in (1) follow from $n\ge400/\delta^2$.

## 3. Which properties an unrestricted counterexample must retain

Suppose a sequence of positive-density partial Latin tables has zero target count. Apply (1) with a fixed lower density, and put $\alpha=\delta/7$, $\beta=\delta^2/100$. On the resulting tables, for all sufficiently large $n$, all of the following hold.

* For any nonzero weighting, any field and any intermediary $K$ from either remaining part to the regular input, [commutator cover (8)](latin-commutator-cover.md) gives
$$
 \sum_{s,t}\operatorname{rank}(M_s K M_t-M_t K M_s)
          \ge(\alpha^4\beta^2/1024)n^2\operatorname{rank}K .
$$
  It suffices here that the original total count be $o(n^3)$. This test applies with either choice of output.
* For every complex weighting supported exactly on the prepared triples, [slice defect (2)](latin-slice-defect.md) forces border rank greater than $n+\sqrt{n\min(\alpha^2/16,\beta/2)}$. At a weighting admitting an invertible linear slice, [commutator cover §5](latin-commutator-cover.md) instead gives the lower bound $(1+\alpha^7/32768)n$ with strict inequality. Without invertibility the square-root result uses the zero count. There is also the small-count version in [slice defect (6)](latin-slice-defect.md).
* Conditional on the earlier ordinary-octahedron input, [Latin product space](latin-product-space.md) and [Latin tensor norms](latin-tensor-norms.md) apply on every positive-density subtable of the prepared table at a total count $O(n^2)$. In particular every $O(n)$-dimensional space captures $o(n^3)$ total squared energy from its two-step path matrices.

For the existence problem it suffices to start with a partial Latin table. Indeed in a free simple triple system each pair occurs at most three times. Greedily selecting a triple and removing those sharing a pair with it retains at least a seventh as a linear subfamily. A random three-partition retains in expectation $2/9$ of this subfamily as transversal triples. Pad each of the three parts to the original order by isolates. Thus any hypothetical dense free sequence in BES(7,4) supplies the regular-input sequence above. Conversely such a sequence is itself a dense free triple system, with a constant factor in the order.

These are simultaneous necessary conditions. In particular one cannot pull a *low* border rank assumption on the initial table through arbitrary splitting or thinning. No incompatibility of the listed necessary conditions has been proved.

## 4. Finite checks

[Exact rounding tests](code/check_codex_regular_input.py) used 15 small boards with $6nd\le|E|$, split 64 vertices and performed 2,429 rational kernel moves. They checked preservation of the triple map, all three pair projections, the input equalities and the two strict errors. The stricter lower bound on $n$ in (1) is for the final positive degree floors.

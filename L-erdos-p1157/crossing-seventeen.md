# A six-partite reduction with seventeen controlled projections

[PROOF, provisional hand proof] This reduction concerns **existence** for arbitrary dense partial Latin tables. It needs no uniform shadow assumption, projection inverse theorem, ordinary scarcity hypothesis, triangle removal or matching-rounding result. The analytic implication uses the elementary [crossing integrals §§1–4](crossing-integrals.md). An equivalent question with the records recovered from just one partial table is in §6.

## 1. Statement

Use six disjoint parts of size $n$ in the order $X_0,Y_0,Z_0,X_1,Y_1,Z_1$. Write a record as $(x,y,z,a,b,c)$ in this order. A **type** is a three-element subset of the six parts. Distinguish the three types
$$
                  (a,y,z),\quad (x,b,z),\quad (x,y,c).             \tag{1}
$$
Call these three hidden and the other seventeen visible, including the twelve which use two copies of one axis. We write a type using the corresponding variable names. All six parts remain tagged even if the underlying sets have the same size.

Take an arbitrary partial Latin table $M$ with $d n^2$ entries, $0\le d\le1$. For all sufficiently large $n$ there is a family $\mathcal B$ of at least
$$
               \frac{d^3 n^2}{64}=\frac{|M|^3}{64 n^4}             \tag{2}
$$
records with these properties.

1. Any two records share at most one vertex. Thus every projection is a partial Latin table.
2. The projection on each type (1) is contained in a relabelled copy of $M$. The copies may use different relabellings on a common part.
3. On each visible type, at every pivot, the projection and every subtable satisfy
$$
            \mathbb E_s b(g\overline{f_s})
                 \le 16^{-4}\min(b(f),b(g))+o(1)                  \tag{3}
$$
for arbitrary complex unit-bounded matrices. Here $b$ is the alternating box fourth power and $f_s$ is the matching move of that subtable, zero on undefined positions. This gives hereditary (H). More precisely there are simultaneous bounded references for the [shared-label integrals](crossing-integrals.md) with cap $1/16$ per visible type. We allow any prescribed list of $\exp(o(n^2))$ unit tests in the initial sampling below. The error in (3) is uniform for each sequence of input tables.
4. Four distinct records spanning at most 18 points must supply a Pasch on **four hidden triples**, one in each record. In particular if $M$ is Pasch-free, four records always span at least 19 vertices.

Consequently general tripartite BES(7,4) is equivalent to the following assertion.

> In every positive-density sequence of linear six-partite families with four records always spanning at least 19 vertices and satisfying (3) on the seventeen visible types, some one of the three projections (1) contains four distinct triples on seven points, for all sufficiently large orders.

Here positive density means $\liminf|\mathcal B|/n^2>0$. In the forward implication BES applies to any one projection, and a Pasch there would use four records spanning at most 18 vertices. Conversely apply (2) to a dense free sequence. The conclusion is intrinsic to the hidden projections. Simply finding witnesses in the visible types does not give it.

## 2. Three independent tables and a fourth injection

Take copies of $M$ on the three types (1), with independent uniform permutations of all three parts of each copy. On a choice $x,y,z$ require all three completions $a,b,c$ to exist as in (1). They determine a candidate record. The expected number of candidates is $d^3 n^3$.

The candidate is determined by $xyz$. It is also determined by each of $xbc,ayc,abz$. For instance $x,b$ give $z$ in the second table and $x,c$ give $y$ in the third. Among the twelve types containing two copies of one axis, take $x,a$ and any one further coordinate. With $y$ or $z$ the first table supplies the other. With $b$ the second table supplies $z$, and with $c$ the third supplies $y$. This proves injectivity for all sixteen types so far, by permutation of the axes.

We can make $abc$ injective at a loss of at most a factor two in expected size. Conditional on the three completions of a fixed candidate, another candidate with the same $abc$ must differ in all three of $x,y,z$. For a given such $x',y',z'$, the conditional probability of $(a,y',z')$ in the first table is at most $1/(n-1)$ by uniform residual permutations and the matching at $a$. The same holds for the other two tables independently since the conditioning specified one entry in each. There are $(n-1)^3$ choices, so the expected multiplicity of the outer triple conditional on this candidate is at most two. Sum reciprocal multiplicities over candidates and apply Jensen conditionally. For some choice of permutations we may therefore fix a family $\mathcal C$ with
$$
                   |\mathcal C|\ge d^3 n^3/2
$$
by keeping one representative per outer triple. Every visible triple now gives at most one record. Every pair of vertices gives at most $n$ records, since every pair of parts extends to a visible type.

## 3. Four records and the eighteen-vertex threshold

In any linear six-uniform family, for four records the loss from the sum of their sizes is $\sum_v(k_v-1)$ over used vertices of multiplicities $k_v$. This is at most $\sum_v\binom{k_v}{2}\le6$. Equality requires six distinct pairwise intersections and no triple intersection. Their three points on each record form exactly a Pasch, that is, four triples with incidence pattern the stars of $K_4$ on its six edges. Conversely any such Pasch across four records forces span at most 18.

A Pasch entirely in the hidden projections lies in just one of them. More generally **every** four-set on at most seven points in the union of the three hidden projections of a linear record family lies in just one type. That union is tripartite Latin after joining the two parts of each axis, since the types in (1) share no pair of parts. In a linear tripartite four-set of span at most seven, each axis has size at least two (a common vertex would require nine points) and two axes have size exactly two. Their projection is a full rectangle. Each projected pair uses at most one upper vertex, meaning a vertex on side 1. If both axes have an upper endpoint the rectangle contains an impossible pair. If one axis has both lower and upper endpoints, the other is all lower. Then the third axis has two upper and two lower occurrences. Each of these pairs of occurrences shares the same endpoint on the mixed axis, so linearity forces four distinct third vertices, impossible. Thus both rectangle axes have constant side, determining the third side. This proves the claim.

## 4. Counting the undesired configurations before sampling

In $\mathcal C$ count Pasches specified by four distinct records and a choice of one triple in each, with at least one visible triple. We upper bound this count by
$$
                      331\,|\mathcal C| n^3.                       \tag{4}
$$
It is harmless to count them even if the records also have additional intersections. The following bounds are coefficients of $|\mathcal C|n^3$.

* **Zero hidden, at most $289/2$.** Choose the first record and one of its seventeen visible triples. The three other vertices of a Pasch are indexed by the three pairs of vertices of this first triple, since each belongs to the two further triples meeting those two vertices. Each must avoid their two parts, and the three new parts are pairwise distinct since every two new vertices occur together in a triple. The number of part choices is $4^3-3\cdot3\cdot4+2\cdot3=34$ by inclusion-exclusion. Each equality of two parts allows three choices for that part, and all equal allows three. Every other triple specifies its record. Divide by four for the first choice, giving $17\cdot34/4$.
* **One hidden, at most 102.** Start with that hidden triple, with three choices at its record. The same completion argument gives $3\cdot34$.
* **Two hidden, at most 72.** Start with a hidden triple, then choose its common vertex with the second hidden triple in three ways. This vertex belongs to at most two hidden types. Through it each such table has at most $n$ triples, each supplied by at most $n$ records. The remaining two triples meet at one last point, with at most $4n$ choices since two parts are already excluded. There are two ways to pair the two remaining vertices of each hidden triple to form their two visible partners. Divide by two for the initial ordering. This gives $3\cdot3\cdot2\cdot4\cdot2/2=72$.
* **Three hidden.** Start with an ordered pair as in the previous case. The third hidden triple uses one of two remaining points from each of the first two, hence four choices of a pair and at most one completing hidden triple for that pair. It has at most $n$ supplying records. The fourth triple is fixed and visible. Divide by six for the ordering, giving $3\cdot3\cdot2\cdot4/6=12$.

## 5. Sampling and erasure

Activate each record of $\mathcal C$ independently with probability $p=1/(16n)$. Assign independent uniform priorities in $[0,1]$. Keep an active record provisionally if it beats all other active records sharing at least two of its vertices. There are at most $15n$ such neighbours by §2. Conditional on activation the survival probability is at least
$$
          \int_0^1(1-pt)^{15n}\,dt\ \ge\ 1-\exp(-1)>5/8 .
$$
Indeed $15n\log(1-t/(16n))\ge-15nt/(16n-t)\ge-t$. From the provisional family remove one record per remaining unwanted Pasch in §4. By (4) the expected final size is at least
$$
        \left(5/8-331/16^3\right)p|\mathcal C|>\tfrac12 p|\mathcal C|.
$$
The strict gap is absolute. Properties 1, 2 and 4 now hold, by §3. Only activation is used to prove the analytic bound.

For each visible type and each prescribed nonnegative unit test $\phi$ on that type,
$$
        n^{-2}\sum_{\rm final}\phi
        \le n^{-2}\sum_{\rm active}\phi
        \le \tfrac1{16} n^{-3}\sum_{\rm full\ type}\phi+o(1) .      \tag{5}
$$
The expectation bound uses injectivity on $\mathcal C$. The simultaneous upper deviation follows from the independent Bernoulli exponential estimate with variance budget $O(n^2)$ and a union bound. At each fixed tolerance failure has probability at most $\exp(-c n^2)$, so take the tolerance to zero slowly enough that the expected loss on failure is $o(p|\mathcal C|)$, using the bound $|\mathcal C|$ on size. Thus (2) and (5) hold together.

For clarity, include the nonnegative catalogue from [crossing integrals §§2–3](crossing-integrals.md), putting an additional unused colour with zero coefficient in every separating functional. The pointwise maximum of the linear combination is then nonnegative. One-sided comparison (5) suffices to realize all the splitting tests inside the constant density $1/16$, allowing unused mass. In particular the uncoloured projection has a reference between zero and $1/16$ for the required tests. The proof of (2)–(3) in that note uses the cap only on the four replacement densities, so the fourth power here is valid even though the cap is below one. This proves (3). The catalogue may include additional simultaneous orientations and fixed patterns, at the same cap.

## 6. Intrinsic version on a single board

Join the two copies of each axis and form the partial table $L$ of order $2n$ consisting of
$$
                              xyz,\ xbc,\ ayc,\ abz                \tag{6}
$$
on every retained record. The four triples are a Pasch and use exactly the twelve cross-axis pairs of the record. Distinct records cannot conflict on a pair. This table has density at least $d^3/64$. It satisfies (3) with $8^{-4}$ in place of $16^{-4}$ at order $2n$. Indeed the four types are disjoint boxes, so (5) for $L$ holds with constant $2/16$ after normalizing the three axes of size $2n$. Pull back the required tests before sampling.

Every entry of $L$ belongs to **exactly one Pasch**. Two entries from the same record inside a Pasch force its other two entries there too. Each remaining entry has to use one vertex from each of the initial entries away from their common vertex, and that pair is already covered in the record. A Pasch from four different records would have been erased in §5. Thus the four-tuples in (6) are recovered from $L$ alone. The six-point supports of distinct recovered Pasches meet in at most one point. No label identifying the records need be supplied.

Take a partition into lower and upper halves of each axis such that each Pasch uses one point from each half on each axis, and all entries have an even number of upper points. Our construction has this property. Switch **all** the recovered Pasches simultaneously to the opposite four triples on their six points. Delete the all-upper triple in each switch. The remaining triples are exactly the hidden projections (1). By §3 any witness is in just one of these three types. For unordered witnesses on at most seven points this gives
$$
                 N(\text{switched and retained})\le 3N(M).         \tag{7}
$$
In particular BES is equivalent to forcing a witness after this prescribed switch and deletion on every dense sequence of these intrinsically partitioned tables with the stated hereditary linear (H) estimate. The implication from BES applies to the positive-density retained table directly. Conversely a dense free sequence supplies a counterexample by (2) and (7).

The estimate (7) also shows why the switched conclusion cannot be strengthened to cubic supersaturation on this restricted input. Use a colour of [three stars](three-stars.md) for $M$. The retained table has positive density and subcubic count. Its witnesses, if any, are all on six points. This last example concerns the single-board version and does not impose property 4 with the hidden alternative removed.

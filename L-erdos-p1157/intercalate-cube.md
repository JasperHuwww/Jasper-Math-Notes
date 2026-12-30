# A sixteen-point obstruction and a strict half gap with many intercalates

**Update, 2026-12-30.** For the finite bound $\delta+\eta>103/1000$ in this notation see [label transport §7](label-transport.md). For an asymptotic one-pivot gap with positive intercalate density see [triangle switches](triangle-switches.md).

[PROOF, local draft, unrefereed] This is a finite argument in full Latin hosts. It also applies to partial Latin squares embedded at the same order in such a host. No stability theorem for approximate groups or density theorem for vector spaces is needed.

## 1. Statement

Write $H_s:X\to Y$ for the bijections of a full Latin square, one per symbol $s\in Z$, and colour its edges with signs $f_s(x)$. For uniform independent $s,t,x$ set $p=H_t^{-1}H_s$ and
$$
\delta=\Pr(p^2 x\ne x),\qquad
\eta=\Pr\big(p^2 x=x,\ f_s(x)f_s(px)f_t(x)f_t(px)=+1\big).
$$
A return $p^2 x=x$ is an intercalate, including the trivial $s=t$. Both quantities use normalized mass $n^{-3}$. They do not depend on the choice of the symbol part. Each nontrivial intercalate has four samples in each orientation, and the trivial mass is $1/n$.

For every such square and any signs,
$$
\boxed{7\le 2600\delta+960\eta.} \tag{1}
$$
In particular, for families with $\limsup\delta<7/2920$, there exist $\epsilon,c>0$ such that, for all sufficiently large orders, **every** marked subset of size at least $(1/2-\epsilon)n^2$ has at least $cn^3$ configurations on at most seven vertices. Two-colour Ramsey also has a direct finite estimate in §5. The high-intercalate assumption is substantial. The result gives no unconditional gap in [half-cap](half-cap.md).

## 2. A small real matrix obstruction

Let $V=\mathbb F_2^4$. On the formal columns $v\in V$, take a family of different labels $u\in V$, each acting by $v\mapsto v+u$, with an arbitrary sign $s_u(v)$ at each position. Suppose that for every distinct pair of labels $u,t$ and every $v$ one has
$$
s_u(v)s_u(v+u+t)s_t(v)s_t(v+u+t)=-1. \tag{2}
$$
There can be at most nine labels.

Indeed let $C_u e_v=s_u(v)e_{v+u}$ on $\mathbb R^{16}$. The square of $C_t^*C_u$ is $-I$ by (2), so this matrix is skew-symmetric. If there are ten labels, left multiply all their matrices by the transpose of one of them. The other nine matrices $A_i$ are orthogonal, skew-symmetric and pairwise anticommute since $A_i^* A_j$ is skew-symmetric for $i\ne j$.

The $256$ ordered products of even subsets of the nine matrices, including the identity, are orthogonal in the trace inner product. The inner product for distinct subsets reduces up to sign to the trace of a nonempty even product, which changes sign under conjugation by one of its factors. Hence they span all real $16$ by $16$ matrices. The product of all nine commutes with every $A_i$ and therefore with every real matrix, so it is a real scalar matrix. But its square is $(-1)^{9\cdot10/2}I=-I$, impossible. This proves the assertion.

## 3. Generating the formal columns

Take independent uniform symbols $o,g_1,\ldots,g_4$ and put
$$
P_s=H_o^{-1}H_s,\qquad P_i'=P_{g_i}.
$$
Use normalized Hamming distance $d$ on permutations, invariant under left and right composition. For uniform independent $o,s,t$,
$$
\mathbb E d(P_s^2,I)=\delta,\qquad
\mathbb E d(P_sP_t,P_tP_s)\le 3\delta. \tag{3}
$$
Indeed $P_s^{-1}P_t=H_s^{-1}H_t$ differs from its inverse in mean distance $\delta$, and replacing each inverse of a single $P$ by the permutation itself costs another $\delta$ on each side.

For $u\in V$ define $Q_u$ to be the product of $P_i'$ for the nonzero coordinates in increasing order, with the rightmost permutation acting first. With an independent uniform $b\in X$ put $y_v=Q_v b$. Except with probability at most $104\delta$, all of
$$
P_i' y_v=y_{v+e_i}\qquad (i=1,\ldots,4,\ v\in V)
\tag{4}
$$
hold. For $v_i=0$, commute $P_i'$ past the preceding factors until it reaches its position in $Q_{v+e_i}$. There are $6\cdot4=24$ commutations across these tests, each costing at most $3\delta$ in probability by (3) and bi-invariance. For $v_i=1$ it suffices to check $(P_i')^2 y_{v+e_i}=y_{v+e_i}$ and use the case with bit zero. The $32$ tests cost $32\delta$ since $b$ is independent. This proves (4). It implies $Q_u y_v=y_{v+u}$ for all $u,v$. No injectivity of $v\mapsto y_v$ is needed.

## 4. Fitting actual labels to the formal translations

Take another independent uniform $a\in X$. Define $r_u\in Z$ by
$$
 P_{r_u} a=Q_u a .
$$
Existence and uniqueness follow from the Latin property. We have $r_0=o,\ r_{e_i}=g_i$. Conditional on $o,a$, every nonzero $u$ gives a uniform $r_u$. Indeed fix all generators except one in the product and varying it gives a bijection of its output at $a$ with $X$. For two distinct nonzero labels choose a generator in their symmetric difference. It appears in only one, so the two $r$'s are jointly independent uniform given $o,a$. For the pair $0,u$ the two symbols are independent uniform unconditionally. These assertions are pairwise only.

For a label of weight $k\ge2$,
$$
 \mathbb E d(P_{r_u},Q_u)\le 3(k+1)\delta. \tag{5}
$$
To justify the sampling here, introduce an independent uniform symbol $t$. Given all original choices, $P_t a$ is uniform over $X$. Compare
$$
P_{r_u}P_t a,\qquad P_t P_{r_u} a=P_t Q_u a,\qquad Q_u P_t a.
$$
The first comparison costs at most $3\delta$ since $(o,r_u,t,a)$ has the independent uniform law for $u\ne0$. For the second, $a$ is independent of the generators and of $o,t$. Commuting $P_t$ across the $k$ factors costs at most $3k\delta$. This proves (5). In particular we did not condition a commutator estimate on an adaptively chosen starting vertex.

Delete a label if $P_{r_u} y_v\ne Q_u y_v$ for any $v$. Conditional on all data used in (5), the starting $b$ of the formal column array is independent, so each $y_v$ is uniform. The expected number deleted is at most
$$
 16\cdot3\delta\sum_{k=2}^4\binom4k(k+1)=1872\delta.
$$
For each unordered pair $u,t$ of labels, and one representative $v$ of each of the eight pairs $\{v,v+u+t\}$, check the event defining $\eta$ on $(r_u,r_t,y_v)$. Delete one endpoint label for every positive test, allowing redundant deletions. The expected further cost is at most $\binom{16}2\cdot8\eta=960\eta$ by pairwise uniformity and the independent choice of $b$. These expectations are unconditional, even when (4) fails.

When (4) holds, surviving labels satisfy $H_{r_u}y_v=H_o y_{v+u}$. Hence $H_{r_t}^{-1} H_{r_u}$ sends $y_v$ to $y_{v+u+t}$ and back. The formal signs $s_u(v)=f_{r_u}(y_v)$ therefore satisfy (2). The representative test gives both orders, even if some sampled vertices coincide. By §2 at least seven labels were deleted. Charging seven instead on the exceptional event of (4) gives
$$
7\le 7\cdot104\delta+1872\delta+960\eta,
$$
as asserted.

## 5. Two colours and a single colour

Let $M_i$ denote the probability of a monochromatic ordered box in part $i$, including the trivial sample. By (1) of [line powers](line-powers.md), the probability $B_i$ of a matched pair of equal signs and a remaining pair of equal signs is at most $2M_i$. On an even intercalate, either all signs are the same or the two red cells meet at a vertex of one part and the two blue cells meet at another vertex of that same part. Every ordering in at least one orientation is counted by $B_i$, and the multiplicities of intercalates agree across orientations. Thus
$$
 \eta\le2\sum_i M_i,\qquad
 \sum_i M_i\ge (7-2600\delta)/1920.
$$
In particular the number of unordered monochromatic configurations is at least $n^3(\sum_i M_i-3/n)/12$ by [parity counting §7](parity-counting.md).

For the single-colour statement assume red density $1/2+o(1)$ and $o(n^3)$ red configurations. By [half-cap §7](half-cap.md) in each orientation, almost every ordered pair of red edges through a vertex has exactly one red cross. Thus the mass of intercalates with two or four red edges is $o(1)$ by the same multiplicity argument. It remains to bound those with no red edges.

On a uniform input triple of vertices let $I$ be the number of red signs on the three pairs, interpreted using their unique completing edges. The three signs are jointly asymptotically fair and independent by cut counting on the three shadows. This sample is also a uniform ordered box, obtained by matching the two edges through a designated input vertex and taking the edge on the other two vertices as the first cross. Let $J$ be the event that the box is a nontrivial intercalate. Denote the subprobability masses on $J$ of exactly $j$ red edges among **four** by $q_j$. The four triples of edges of an intercalate occur equally often as the input edges. In particular
$$
 \Pr(I=0,J)=q_0+q_1/4,\qquad
 \Pr(I=1,J)=3q_1/4+q_2/2 .
$$
The two left sides are respectively at most $1/8+o(1)$ and at least $3/8-\delta-o(1)$. Since $q_2=o(1)$ this proves
$$
 \eta=q_0+o(1)\le\delta/3+o(1).
$$
Substitution in (1) gives $7\le2920\delta+o(1)$. If the stated fixed gap and cubic count failed, one could select a sequence of red densities at least $1/2-o(1)$ with $o(n^3)$ configurations. The half bound would force density tending to $1/2$, contradicting this last inequality.

## 6. Scope

For elementary abelian two-group tables, $\delta=0$, so (1) gives a positive absolute density of even intercalates for every two-colouring. The proof uses the entire array of signs and works without any degree hypotheses. Relabellings and changing $o(n^2)$ entries while retaining the Latin property preserve the asymptotic conclusion, since each entry participates in $O(n)$ rooted intercalates. In a partial system a missing cell need not have an available label at all. The argument does not assign arbitrary labels there.

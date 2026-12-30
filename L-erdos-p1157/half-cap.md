# A half-density bound on every large rectangle, and three-colour Ramsey for Steiner triple systems

**Update, 2026-12-30.** Both density upper bounds are sharp for subcubic counts, including the one-third threshold inside full Steiner triple systems. The zero-count problem remains open. See [three stars](three-stars.md).

[PROOF, local research draft, unrefereed] 2026-12-27. This argument is self-contained. In particular it uses neither the geometric work on twisted fields nor any conjectured inverse theorem. The authors of [Shapira–Tyomkyn, p. 2](https://arxiv.org/pdf/1910.13546#page=2) single out $(c,r,k)=(3,3,4)$ following Theorem 1.3. For density comparison see [Gishboliner–Solymosi, Corollary 1.3](https://arxiv.org/pdf/2606.25931#page=2), which gives $4/9+O(1/n)$ for $k=4$. No literature priority claim is intended.

**Earlier work verified against the text of 11 December 2026.** See Peiwei Wu and Qian Peng, [Shadow densities and improved bounds for the Brown–Erdős–Sós $(k+3,k)$-problem](https://doi.org/10.5281/zenodo.25067086), version 3.0.0, Lemma 1 (pp. 2–3), Proposition 1 (p. 4) and Theorem 1. Lemma 1 already allows $R=o(n^3)$ reciprocal crossings for linear systems and gives the almost-everywhere shadow cap. Proposition 1 gives the one-third bound and tripartite equality model in the free case. Its argument also allows $o(n^3)$ configurations after an $o(1)$ error in their (4), since two or more covered crosses of an angle witness a configuration with bounded multiplicity. We treat these bounds and the equality model as overlapping prior work. Appendix A also discusses two-link overlays and missing outer pairs. The present note keeps a finite-partition proof, a one-orientation version for partial Latin squares and the simultaneous three-colour argument. We found no statement of the latter in this version. No priority claim is made for those refinements.

## Results

A configuration is an unordered set of four distinct triples with union of size at most seven. All triple systems here are linear, i.e. every vertex pair is in at most one triple. Along any sequence with $o(n^3)$ configurations the following hold.

1. For a partial Latin square of order $n$, at most $(1/2+o(1))n^2$ cells are occupied. More generally the number of occupied cells in **every** $U\times V$ is at most $|U||V|/2+o(n^2)$, uniformly in the two sets. Only boxes in a single orientation are needed.
2. For an arbitrary linear triple system on $n$ vertices, its linear density $3|H|/\binom n2$ is at most $1/3+o(1)$, equivalently $|H|\le n^2/18+o(n^2)$.
3. For some absolute $c>0$, any three-colouring of the triples of any sufficiently large Steiner triple system on $n$ vertices has at least $cn^3$ monochromatic configurations. In fact coverage of all but $o(n^2)$ pairs suffices.

The bounds in 1 and 2 give supersaturation above either threshold by taking a contradicting sequence. The $1/2$ bound alone does not give the two-colour Latin Ramsey statement. The general Brown–Erdős–Sós target is $o(n^2)$ triples.

## 1. One occupied diagonal in a partial Latin square

Take row, column and letter sets of size $n$. Write $F(a,c)$ for the $0,1$ occupancy matrix. Two occupied cells $(a,d),(b,c)$ with the same letter $s$ form an ordered matched pair. Let
$$
Q=\sum_{s,(a,d),(b,c)} F(a,c) F(b,d)
$$
over these pairs, including repetitions. Any contribution from distinct cells uses four distinct triples on at most seven vertices. There are at most $n^2$ repetitions, and a fixed set of four triples can contribute only a bounded number of times.

We prove the stronger analytic assertion
$$
Q=o(n^3)\quad\Longrightarrow\quad
\max_{U,V}\sum_{a\in U,c\in V}(F(a,c)-1/2)=o(n^2).
\tag{1}
$$
This is a one-sided rectangle bound. There is no assertion of a lower bound.

Suppose along a subsequence some rectangle has excess at least $\delta n^2$ for a fixed $0<\delta<1/2$. For a row partition $\mathcal P$ write $P$ for the matrix obtained by averaging $F$ over each part separately **at each individual column**. Start with the partition by $U$ and its complement. Use unnormalized $L^1,L^2$ and cut norms, the last being the maximum absolute rectangle sum. Put
$$
h=\delta/2,\qquad \tau=h^3/64,\qquad
\epsilon(m)=\frac{h^3}{64}\left(\frac{\delta}{4m}\right)^2.
$$
There are a starting partition with $m$ parts refining the initial partition, and a finer partition, with averages $P,P'$ such that
$$
\|P'-P\|_1\le (\tau\delta/8)n^2,\qquad
\|F-P'\|_{\rm cut}\le \epsilon(m)n^2,
\tag{2}
$$
and $m$ is bounded solely in terms of $\delta$.

Here are the details. At a stage with $m$ starting parts fix the tolerance $\epsilon(m)$. While the cut test fails, split every current part by the row side of a witnessing rectangle. The new averaging space contains the indicator of the rectangle, of $L^2$ norm at most $n$. Orthogonal projection increases the normalized squared norm of the average by at least $\epsilon(m)^2$. Thus the stage ends after at most $\lceil\epsilon(m)^{-2}\rceil$ splits, each at most doubling the number of parts. Make the end the next start. Total energy is at most one and the gain in a whole stage is $n^{-2}\|P'-P\|_2^2$. Within $\lfloor(8/(\tau\delta))^2\rfloor+1$ stages a gain at most $(\tau\delta/8)^2$ occurs. Cauchy–Schwarz gives (2).

Some starting part $X\subseteq U$, of size $r$, satisfies
$$
r\ge\delta n/(4m),\qquad
\sum_{a\in X,c\in V}(F(a,c)-1/2)\ge h rn,\qquad
\sum_{a\in X,c}|P'-P|(a,c)\le\tau rn.
\tag{3}
$$
Indeed parts failing the respective tests have total excess at most $(\delta/4)n^2$, $hn^2$ and $(\delta/8)n^2$, using the crude upper bound $rn$ per part for the first and third tests.

Write $p(c)=P(a,c)$ on $X$. Keep
$$
Y=\{c\in V:p(c)\ge 1/2+h/2\}.
$$
The second inequality of (3) implies $|Y|\ge hn$, since each other column contributes at most $h/2$ to the sum of column excesses and each kept column at most $1/2$. There are at least $hrn/2$ occupied cells in $X\times Y$.

For each $s$ let $A_s,C_s$ be the row and column endpoints of the $s$-matching restricted to $X\times Y$. They have the same size $\lambda_s$. There are
$$
T=\sum_s \lambda_s^2\ \ge\ h^2 r^2 n/4
$$
ordered matched pairs in this restriction. For each pair the two diagonal occupancies sum to at most one plus their product. Summing and reversing the ordered pair gives
$$
2\sum_s\sum_{A_s\times C_s} F \ \le\ T+Q. \tag{4}
$$
The rectangle on the left is exact. Given an endpoint row and an endpoint column, the matching recovers both edges uniquely.

Replace $F$ on the left by $P$ before multiplying by two. The error from $F-P'$ is at most $\epsilon(m)n^3$ by the cut norm, one rectangle for each symbol. The error from $P'-P$ is at most $\tau r^2n$. Indeed a fixed column occurs in at most $r$ of the $C_s$, one per occupied cell of that column in the $r$ rows. Thus
$$
\sum_s\sum_{A_s\times C_s} F
\ \ge\ (1/2+h/2)T-\epsilon(m)n^3-\tau r^2n.
$$
Combining with (4) and using (3) gives
$$
Q\ge hT-2\epsilon(m)n^3-2\tau r^2 n
\ge (3h^3/16)r^2n .
$$
This contradicts $Q=o(n^3)$, since $m$ was bounded independently of $n$. This proves (1).

## 2. Passing from triples to the symmetric shadow

For an arbitrary linear triple system $H$ on $[n]$, let $F(x,y)$ indicate that the distinct vertices $x,y$ lie together in a triple. Form a partial Latin square with three **copies** of $[n]$. In each occupied ordered cell $(x,y)$ put the unique third vertex. This is a partial Latin square by linearity, with occupancy $F$.

For two matched cells arising from distinct original triples through $s$, the four remaining endpoints are all distinct. If both crossed pairs are occupied, their completing triples are distinct from the original two by linearity and distinct from each other since the two crossed pairs are disjoint. The four triples together have at most $5+2=7$ vertices. Conversely a fixed configuration can account for only a bounded number of choices of the two ordered, oriented original triples. Pairs from one original triple contribute only $O(n^2)$. Consequently $o(n^3)$ configurations in $H$ imply $Q=o(n^3)$ for this square and hence (1) for its symmetric shadow.

For symmetric matrices below write $\mathbb E$ for independent uniform averages over the indicated vertices, and put
$$
d_F(x)=\mathbb E_y F(x,y),\quad d=\mathbb E_x d_F(x),\quad
D=\mathbb E_x d_F(x)^2,\quad
T_F=\mathbb E_{x,y,z} F(x,y)F(x,z)F(y,z).
$$
We also have
$$
T_F\le D/4+o(1). \tag{5}
$$
Indeed fix a vertex $s$ and an unordered pair of distinct triples incident to $s$. Of the four possible pairs joining one of the two remaining vertices of each triple, at most one can be occupied, except for $o(n^3)$ choices of this angle. If two are occupied, their completing triples are distinct even when the pairs overlap. Otherwise the completing triple would contain two vertices of an original triple, violating linearity. Such a violation yields four triples on at most seven vertices, and any configuration witnesses only boundedly many violations.

Each triangle of the shadow which is not an original triple has three distinct completing triples and gives exactly three such incidences of an angle with an occupied joining pair, one per vertex of the triangle. Thus
$$
3\big(n^3T_F/6-|H|\big)
\le \sum_s \binom{\deg_H(s)}2+o(n^3).
$$
Since $2\deg_H(s)=n d_F(s)$ and $|H|=O(n^2)$ this is (5).

## 3. Bounded symmetric models and the density bound

For one shadow, or any fixed number of shadows $F_i$ satisfying (1), there are symmetric matrices $W_i$ with
$$
0\le W_i\le1/2,\qquad \|F_i-W_i\|_{\rm cut}=o(n^2). \tag{6}
$$
In the case of three shadows partitioning all but $o(n^2)$ ordered pairs we can also require
$$
\mathbb E_{x,y}\left|1-\sum_i W_i(x,y)\right|=o(1). \tag{7}
$$
To prove this fix $\epsilon>0$. Find a common partition into boundedly many parts so that all block averages approximate their matrices to cut error $\epsilon n^2$. The same energy proof as in §1 works, now splitting by both sides of any bad rectangle, at most quadrupling the number of parts per step, and using the sum of the energies. On each block the excess above $1/2$ of the average times the block size is at most $o(n^2)$ by (1), uniformly. Truncating the averages at $1/2$ therefore costs $o(n^2)$ in $L^1$ for each fixed $\epsilon$. Before truncation the sum of the averages in (7) is at most one with total deficit $o(n^2)$, so (7) persists. Let $\epsilon$ decrease sufficiently slowly. This proves both assertions.

The edge, two-edge path and triangle densities for $W$ differ by $o(1)$ from $d,D,T_F$. Indeed telescope one edge at a time and fix the other vertex, leaving a product of two $[0,1]$ tests against the replaced edge. The cut norm bounds this by layer cake. For $W$ put
$$
J(W)=\mathbb E_{x,y,z} W(x,y)(1/2-W(x,z))(1/2-W(y,z)).
$$
The crucial inequality is now just nonnegativity. By expansion and (5),
$$
0\le J(W)=d/4-D+T_F+o(1)\le d/4-3D/4+o(1). \tag{8}
$$
Since $D\ge d^2$, this proves $d\le1/3+o(1)$. Here $d=6|H|/n^2$. In case $d\to1/3$, equality is forced in the limit throughout (8), and $D-d^2\to0$. In particular
$$
J(W)\to0,\qquad \mathbb E_x(d_W(x)-1/3)^2\to0. \tag{9}
$$

## 4. The three-colour equality case is impossible

Suppose a sequence of almost complete linear triple systems has three-colourings with only $o(n^3)$ monochromatic configurations. Each colour has linear density at most $1/3+o(1)$ by §3. Since the densities sum to $1-o(1)$, all three tend to $1/3$. Take the common models of (6)–(7) and define
$$
B_i=1-2W_i,\qquad K_i(x,y)=\mathbb E_z B_i(x,z)B_i(y,z).
$$
They are symmetric with values in $[0,1]$. By (7) and (9),
$$
\left\|\sum_i B_i-1\right\|_{L^1}=o(1),\qquad
\|d_{B_i}-1/3\|_{L^2}=o(1),\qquad
\mathbb E (1-B_i)K_i=8J(W_i)=o(1)
$$
with normalized norms. For two distinct colours $i,j$ this implies
$$
\mathbb E K_i K_j=o(1).
$$
In fact pointwise
$$
K_i K_j\le (1-B_i)K_i+(1-B_j)K_j+
\left(\sum_\ell B_\ell-1\right)_+ .
$$
But reversing the averages and using the degree estimate gives
$$
\begin{aligned}
\mathbb E_{x,y} K_i(x,y)K_j(x,y)
&=\mathbb E_{z,w}\left(\mathbb E_x B_i(x,z)B_j(x,w)\right)^2\\
&\ge\left(\mathbb E_x d_{B_i}(x)d_{B_j}(x)\right)^2
=1/81+o(1).
\end{aligned}
$$
This is a contradiction. It gives the claimed absolute positive supersaturation constant by the sequential formulation.

## 5. Checks on the boundary and remaining target

The model $W=1/2$ across three equally sized parts and zero within parts attains the limiting equalities in (8) for a single colour. Thus the last step uses three colours in an essential way. In particular no claim of a strict improvement below $1/3$ for a single system follows just from (8). Replacing $1/2$ by a smaller uniform cap would require a new input.

This finite argument was suggested by the crossed marginal calculation in [compact-colours.md](compact-colours.md). The only regularity needed in §1 is a row partition with each column kept separate. An ordinary two-sided regular pair chosen before one knows its size would leave an uncontrolled error in the count of restricted matchings. The proof of (2) fixes its tolerance from the starting size, and the column multiplicity bound in (4) pays for changing the averages.

## 6. Stability at the single-colour threshold

The borderline for general linear triple systems and the borderline for balanced partial Latin squares are equivalent at the level of sequences. Suppose $d\to1/3$ and there are $o(n^3)$ configurations. There is a partition into three classes of size $n/3+o(n)$ each, with all but $o(n^2)$ triples crossing the classes. The crossing triples, after padding, give partial Latin squares of density $1/2+o(1)$ with few configurations. In particular this implication preserves exact freeness. Conversely a sequence of half-dense partial Latin squares with few configurations, regarded as tripartite linear systems, attains the general threshold. The padding factor tends to one.

To prove this take $B=1-2W$ from §3. It satisfies
$$
d_B=1/3+o_{L^2}(1),\qquad \mathbb E B(x,y)B(x,z)(1-B(y,z))=o(1).
$$
Permuting variables gives the same estimate with any one missing edge. It follows that
$$
\mathbb E B(x,y) B(x,z)(1-B(x,z))=o(1).
$$
Indeed insert $1=B(y,z)+(1-B(y,z))$ and bound each term by a permuted estimate. Averaging over $y$ and using the degree estimate now gives $\mathbb E B(1-B)=o(1)$. Rounding at $1/2$ and deleting the diagonal gives a simple graph $D_0$ with normalized $L^1$ error $o(1)$, the same asymptotic degrees and the same vanishing density of induced two-edge paths.

For all but $o(n)$ choices of pivot $v$, its neighbourhood has size $n/3+o(n)$, misses only $o(n^2)$ internal ordered pairs, and sends only $o(n^2)$ edges outside. The latter two statements follow by taking the pivot as the middle or the end of the forbidden induced path and using Markov. Fix one such neighbourhood. Outside it choose a second good pivot with $o(n)$ neighbours in the first neighbourhood, possible by the boundary bound. Its neighbourhood minus the first gives the second part with the same estimates. The remaining part has size $n/3+o(n)$ and is almost complete by the degree and boundary estimates. Thus $W$ agrees in normalized $L^1$ up to $o(1)$ with the half-weight complete three-partite model. By (6), the true shadow has $o(n^2)$ edges within classes, forcing the crossing assertion by linearity. On each pair of parts its cut distance from the constant $1/2$ is $o(n^2)$.

## 7. A further constraint on a half-dense partial Latin square

Suppose now that all three parts have size $n$, there are $(1/2+o(1))n^2$ triples and $o(n^3)$ configurations. Each two-part occupancy matrix has cut distance $o(n^2)$ from $1/2$. Indeed apply (1) to each orientation, then use the total density and split the complement of any rectangle into two rectangles to get the matching lower bound.

For each choice of a first part, all but $o(n^3)$ angles at its vertices have **exactly one** of their two possible crosses occupied. To see this sum the first-diagonal count over all matched pairs as in (4), now with no restriction. The cut estimate gives half the total matched mass up to $o(n^3)$ by one rectangle per matching. Both crosses are occupied only $o(n^3)$ times, hence neither is occupied only $o(n^3)$ times either.

Here is a two-matching reformulation. For all but $o(n^2)$ ordered pairs of distinct vertices $a,b$ of the first part, overlay their two disjoint link matchings in the other two parts, ignoring isolated vertices. Apart from $o(n)$ edges the components are paths of lengths **one or three**, with $(1/4+o(1))n$ paths of each length. This holds for every choice of first part.

Indeed a degree-two vertex in the overlay is a matched angle at that vertex. Its number of occupied crosses is precisely the number of its neighbours of degree two in the overlay. With only $o(n)$ exceptions for a typical pair, this number is one, by the preceding conclusion in the other two orientations. A cycle has every vertex exceptional. A length-two path has one exception and a path of length $l\ge4$ has $l-3$ exceptions, so the total number of edges in bad components is at most four times the exception count. The two link sizes are each $(1/2+o(1))n$ for typical pairs and the number of common neighbours in either part is $(1/4+o(1))n$. For the latter, the first two moments of the common-neighbour fraction are $1/4+o(1)$ and $1/16+o(1)$ by counting a two-edge path and a four-cycle in the appropriate shadow, telescoping as in §3. Each three-edge path contributes exactly one common neighbour in either part. This gives both path counts.

These structural statements do not rule out the borderline. A proof excluding such a sequence would give a **strict** gap below both thresholds by compactness of the density interval.

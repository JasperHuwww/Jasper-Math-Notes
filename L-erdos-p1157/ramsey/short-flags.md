# Short families and a collision test for linear triples

[COMPUTER-ASSISTED, provisional, high priority independent review] Return from [strength-four charging](nine-five.md) to the setting of [Wu–Peng transfer](wp-transfer.md). Let $H$ be a **linear** triple system on $n$ vertices. Let $N_k$ count unordered families of $k$ distinct triples spanning at most $k+3$ points. For each of the indicated fixed $k$, if $N_k=o(n^3)$ then $|H|/n^2$ is at most the new entry plus $o(1)$.

| $k$ | Earlier local bound | New bound | Active $(m,A,R)$ |
|---:|---:|---:|---:|
| 7 | $19/225$ | $19/225$ | $(5,9,2)$ |
| 8 | $25/288$ | $25/288$ | $(6,12,2)$ |
| 9 | $4/45$ | $43/486$ | $(6,13,4)$ |
| 10 | $14/153$ | $29/324$ | $(6,13,4)$ |
| 11 | $8/87$ | $73/810$ | $(7,16,6)$ |
| 12 | $56/603$ | $377/4140$ | $(7,16,1)$ |

The comparisons are to [transfer §1](wp-transfer.md) through eleven, then [cross trees §3](cross-trees.md). The last comparison uses the implication from small total count to small triangle-containing count. This note does not improve the four-block threshold, linearize general simple triple systems, or establish an asymptotically vanishing threshold.

## 1. Charging rule

Discard $o(n^3)$ angles as in [nine-five §1](nine-five.md), with two old points required at each insertion, span $a+3$ at size $a$, and at most $k-1$ blocks in the closure of a retained angle. The proof there applies verbatim with these parameters, by [many.tex](many.tex). An angle is an unordered pair of intersecting blocks. Link all three angles of every loose triangle. In a retained component $K$, let $m,A,C$ denote the number of blocks represented, its number of angles and the sum of the numbers of projection components at its roots. There are $2A+C$ distinct used incidences $(E,z)$ with $z\notin E$. At root $E$ the projection consists of $D\setminus E$ for $\{E,D\}\in K$. Its used points $R_E$ satisfy
$$
                  |R_E|\ge d_K(E)+1,                                \tag{1}
$$
where $d_K(E)$ counts the incident angles in $K$. This follows from the connected projection span bound of [old points §2](old-points.md). Different angle components at the same $E$ have disjoint used points. Distinguish $R_E$ from the set reached by *all* blocks in this family meeting $E$.

Use sources only at $2m\ge k+1$, $2A\ge3m$. A possible request $(E,z)$ must satisfy both tests below.
* The point $z$ is outside $E$ and is in no block of the family meeting $E$.
* Some subfamily of $a\le\lfloor(k+1)/2\rfloor$ blocks, spanning exactly $a+3$ points, includes a member angle at $E$ and uses $z$.

Select every such request satisfying
$$
                          2d_K(E)+4>k.                               \tag{2}
$$
At $k=11$ allow the single exception in §3. At $k=12$ also allow equality in (2) if $m\ge8$. Count each selected pair once, writing $R$ for their number in a source.

## 2. A collision constraint

Suppose two distinct sources with families $\mathcal B_1,\mathcal B_2$ make the same request $(E,z)$. Their union must have size $u\le k-1$. Indeed the two short subfamilies give at most $k$ blocks spanning at most their number plus three points. If only $E$ is shared use the extra shared point $z$. If $j'\ge2$ are shared use the hereditary span lower bound $j'+3$. From the indicated angles in the short families explore all blocks in the two components, adding at most one point per step. Reaching size $k$ would put a retained angle into a witness.

Let $B=\mathcal B_1\cap\mathcal B_2$ and $j=|B|=m_1+m_2-u\ge2$. The support intersection contains $V(B)\cup\{z\}$. Put $h=|V(B)\cup\{z\}|-(j+3)\ge0$. The support union thus has size at most $u+3-h$. By (1) it contains $E$, $z$, and the disjoint point sets $R_E$ of the two sources. Consequently
$$
         d_{K_1}(E)+d_{K_2}(E)+4+h\le u+1\le k.                     \tag{3}
$$
This immediately excludes a collision of two requests passing (2).

**Tight intersection lemma.** If $|V(B)|=j+3$ then at most one of $K_1,K_2$ has a member angle on the blocks of $B$.

Here are details. In linear triples, adding a block with two old points never merges old angle components, and a component descended from an old component can never acquire an old block not already represented in that component. A new triangle through the inserted block and two old blocks attaches to the old angle on the latter two. If two such triangles share a new angle, their three old blocks already form a loose triangle. Indeed one old block meets the inserted block at one old point and the other two meet it at the other point. The latter two meet the first in distinct points by linearity. Thus all attachments using the same new angle are to one old component. A new angle without any triangle is isolated. These facts give both assertions, as in [cross trees §1](cross-trees.md).

The inherited exploration order on $B$ has an intersecting first pair and each subsequent block has exactly two old points within $B$, by equality in the hereditary bound. By induction on that order at most one component on $B$ can represent all its blocks. Now if $K_i$ has a member angle in $B$, begin with the whole of $B$ and explore $K_i$ from that angle. Every new block meets at least two old points and the span equality for $B$ and $\mathcal B_i$ forces exactly two throughout. Thus already on $B$ the ancestor of $K_i$ must represent all blocks of $B$ by the nonmerger and old-block assertions. The unique possible ancestor cannot belong to two distinct ambient components. This proves the lemma.

At $k=12$ the only remaining possibility is two degree-four requests. Then (3) forces $u=11,h=0$. Each family has at most $11-8=3$ blocks outside $B$. Each has at least one member angle on $B$ since $E$ has degree four. This contradicts the tight intersection lemma.

## 3. A seven-block exception at eleven

For $k=11$ additionally use the following request, including all its images under isomorphism. The family in block order $0,\ldots,6$ is
$$
                012,\ 034,\ 135,\ 236,\ 147,\ 248,\ 259 .
$$
Here $E=259$, $z=7$. The component comprises all intersecting pairs except the last pair of blocks. It has $16$ angles, degree three at $E$, and five other requests satisfying (2). The possible request at $E$ uses the tight family on indices $0,1,2,4,6$ spanning eight points. The extra point $7$ lies only on the block $147$, disjoint from $E$.

Against a request satisfying (2), (3) forces the other degree to be four, $u=10$ and $h=0$. That other family has just $10-7=3$ blocks outside $B$ and hence has a member angle on $B$. The only choices of $B$ within this exceptional family containing $E$, with $j\ge3$ and $h=0$, have indices
$$
        01246,\quad 012346,\quad 012456,\quad 0123456 .
$$
Here the digits denote block indices. They all contain a member angle, contradicting the tight intersection lemma. The condition $j\ge3$ follows from the minimum source size six.

Against another exception, $u=14-j\le10$ gives $j\ge4$, while the two disjoint used point sets and $E,z$ use at least twelve points. Thus $u\ge9$ and $j=4$ or $5$. The intersection of the supports has size at most $10+10-12=8$. In every subfamily of four or five containing $E$ with $|V(B)\cup\{z\}|\le8$ at least three pairs are in the exceptional component. There are nine such subfamilies in total, checked by direct subsets in [the arithmetic checker](check_short_flags.py). But at most one geometric angle on the other exceptional family lies outside its component. Thus the two disjoint components cannot both occur. This proves collision exclusion in all cases. Omitting §3 and using (2) alone gives $13/144$ at eleven.

## 4. Donors and the scalar bound

A requested pair used by an outside neighbour has donor component of size at most $k-m$ by [nine-five §3](nine-five.md). Specifically the new neighbour adds one point to the source support, and at every later insertion the part of the donor seen so far meets the source support only inside $E\cup\{z\}$. A first other source block in the donor would meet $E\cup\{z\}$ in at least two points, impossible by linearity and the geometric absence test. The donor cannot be a source since $2m\ge k+1$. If its size is at most one the pair must be unused.

For $b\ge1$ put $\lambda_b=\max 2A/(2A+C)$ over unadjusted components of size at most $b$, with empty maximum zero. Move a requested pair together with its original allocation at most $\lambda_{k-m}$ to the source, as in nine-five §4. Unused or discarded pairs carry zero. The requested pairs are distinct by §§2–3. The rate on the enlarged source budget is bounded by
$$
                \frac{2A+\lambda_{k-m}R}{2A+C+R}.                    \tag{4}
$$
For nonsources take $R=0$. Use the maximum of (4), say $\rho$. The degree sum gives $9|H|^2/n-3|H|\le\rho (n-3)|H|+o(n^3)$, proving the bound $\rho/9$.

## 5. Checks and provenance

[Full growth through size ten](check_short_flags.cpp) extends the initial angle $012,034$ by one new point on each uncovered pair with a common neighbour. This is necessary at each exploration step in a linear triple system. It uses the incidence key described in [nine-five §5](nine-five.md), with sixteen bits per mask. At sizes $2,\ldots,10$ the layer sizes are $1,1,2,3,14,72,564,5633,66698$. Restrict the angle components to those representing the entire layer family. The spanning counts are $1,1,2,3,12,42,217,1222,7691$. This agrees with the older layers in [transfer §6](wp-transfer.md).

[Growth through size eleven](check_twelve_flags.cpp) uses an additional pruning rule. Every proper prefix in an exploration ordered by visiting adjacent angles already contains a component representing every block seen so far. The adjacency witnesses are contained in the prefix. Thus discard families without any spanning component before continuing. This gives the same spanning counts through ten, then $50446$ spanning cases at size eleven out of $151683$ generated families. In each relevant component the code verifies $C=m$ directly from the used points, and checks all short subfamilies by cardinality, actual span, membership of an angle at the root and geometric absence. The unique extra profile used at eleven is checked against the exact isomorphism key of §3. A possible second component with sixteen angles there would require more than the twenty-one available pairs.

The program output has columns $k,m,A,C$, possible request count, count passing (2), count at equality in (2), number of occurrences. Pass this output on standard input to [check_short_flags.py](check_short_flags.py) to verify (4) and the displayed table by rational arithmetic. The active data are shown with the bounds above. C++ assertions must be enabled. The two programs share code, and their matching counts are a pruning check, not an independent formal verification.

# From one separated metric chart to an exact local group

[PROOF, provisional hand proof using the local Breuillard–Green–Tao theorem] This removes the derived-length restriction of [soluble charts](soluble-charts.md). Only §2 of that note is needed. A finite gap between distances for short words suffices. The resulting tolerance depends on the density.

## 1. Statement

Let $0<\delta\le1$. For a partial Latin table $A$ of order at most $n$ and $|A|\ge\delta n^2$, suppose a group with bi-invariant metric has three lists of coordinates, each internally one-separated, with
$$
          \operatorname{dist}(X_x Z_z,Y_i)\le\epsilon
                              \qquad ((x,i,z)\in A).                \tag{1}
$$
Neither the group nor the lists have to be fixed in the sequence. Let $C_Y(A)$ count rectangles on two distinct rows $x,x'$ and two distinct symbols $z,z'$ all in $A$, with equal labels on one specified diagonal. There is $\epsilon_0(\delta)>0$ such that uniformly for $\epsilon\le\epsilon_0(\delta)$,
$$
                           C_Y(A)=\omega_\delta(n^2).               \tag{2}
$$
The following very small explicit tolerance suffices:
$$
 \tau=2^{-23}\delta^7,\qquad \beta=2^{-36}\delta^{11},\qquad
 J=\left\lceil \tau^{-1200}\beta^{-1202}\right\rceil,\qquad
 \epsilon_0(\delta)=10^{-9}16^{-J}.                              \tag{3}
$$
This specifies a tolerance, not an effective lower bound on $C_Y(A)/n^2$. The conclusion gives $\omega(n^2)$ unordered four-edge sets on at most seven vertices. It holds in every orientation by permuting the equation and taking inverses. It also applies on any fixed positive-density mark at its own tolerance. In particular with $\epsilon=o(1)$ it applies simultaneously to a largest colour class of any fixed finite colouring, with all four actual cells in that colour.

The argument converts (1) on a dense subtable to **exact** equations in a finite discrete local group with sufficiently many well-defined products. All long progression operations are performed there. There is no summation of a fixed metric error over an unbounded progression.

## 2. Finite constants in the covers

Use the construction of [soluble charts §2](soluble-charts.md) with $\xi=2^{-10}\delta^3$. For clarity the large symbol neighbourhoods there have total degree at least $\delta n^2/4$, hence their squared degrees sum to at least $\delta^2 n^3/16$. The bound on poor pairs therefore gives a neighbourhood of size $a\ge\delta n/4$ with at most $a^2/8$ poor pairs as required. The retained $U$ has at least $\delta n/8$ rows. The number of walks for each ordered pair in $U$ is at least $(\delta n/8)(\xi n)^2=\tau n^3$.

All subsequent counts are finite. There are at most $n/\tau$ centres of radius $8\epsilon$ for $UU^{-1}$. The Cauchy count of pairs of representations of inner differences to accuracy $16\epsilon$ is at least $|U|^4\tau/n\ge 2\beta n^3$. A pair has at most $n$ representations on the other side since $32\epsilon<1$. Thus at least $\beta n^2$ pairs have at least $\beta n$ representations each. Choose $a_*$, normalize by $a_*^{-1}$ on the left and obtain $R$ with $|R|\ge\beta n$. The set $B=R\cup R^{-1}\cup\{1\}$ has at least $\beta n$ representations per element in the indicated sense. Write $B^j$ for the ambient group power, including shorter words.

For every $1\le j\le1201$ the chain encoding there gives a cover
$$
      B^j\text{ by at most }\tau^{-(j-1)}\beta^{-j}n
                   \text{ balls of radius }48j\epsilon .          \tag{4}
$$
In detail each fixed word has at least $(\beta n)^j$ encodings among at most $n^2(n/\tau)^{j-1}$ records. A shared record puts the two products at distance at most $2(16j+8(j-1))\epsilon$, proving (4) by maximal selection. All recoveries use either $32\epsilon<1$ or $16\epsilon<1$.

Restrict to the high-degree symbols there, retaining at least $\delta |R|n/4$ cells. The set $P$ of disjoint representatives has at most $4n/(\delta|R|)$ members. Assign each symbol to one of them as in (4) of that note, then keep one choice $z_0$ retaining $\gg_\delta n^2$ cells. Thus the normalized row coordinates $r$ lie in $R$, the symbols after right multiplication by $z_0^{-1}$ are within $2\epsilon$ of elements $b_z\in B^2$, and the corresponding doubly normalized label coordinates are within $3\epsilon$ of $r b_z$. Choose one such representative $c_i\in B^3$ for each used label. On the retained cells
$$
                    \operatorname{dist}(r b_z,c_i)\le6\epsilon. \tag{5}
$$
Each of the three new lists is separated by at least $1-6\epsilon$.

## 3. A gap on short words

Put $\|g\|=\operatorname{dist}(g,1)$. Any subset of
$B^{1200}\cap\{\|g\|\le1/4\}$ with pairwise distances greater than $2\cdot48\cdot1201\epsilon$ has size at most $J$. Indeed multiply it on the right by $R$, using all pairs. Products for different elements of $R$ are separated by at least $1/2$ by bi-invariance. For a common right factor the original distances are preserved. Apply (4) at $j=1201$ and divide by $|R|\ge\beta n$. This is where the macroscopic vertex separation matters.

For $\epsilon>0$ take the $J+1$ radii $u_j=10^6\epsilon\,16^j$, $0\le j\le J$. We have $8u_J\le 1/4$ by (3). Some $u=u_j$ satisfies
$$
           \{g\in B^{1200}:u<\|g\|\le8u\}=\varnothing.            \tag{6}
$$
Otherwise a witness in each annulus would violate the packing bound, since the norms alone have gaps greater than $2\cdot48\cdot1201\epsilon$. For $\epsilon=0$ take $u=0$. One may use the gap (6) directly instead of (3) whenever the covers (4) hold, $10^6\epsilon\le u$ and $8u\le1/4$.

## 4. The exact local multiplication

Use the classes on $B^{400}$ defined by distance at most $u$. This is an equivalence relation by the gap applied to differences in $B^{800}$. Denote the class of $x$ by $[x]$. Inversion is well-defined. Define
$$
             [x][y]=[z]\quad\Longleftrightarrow\quad
                    \operatorname{dist}(xy,z)\le u ,
                \qquad x,y,z\in B^{400}.                         \tag{7}
$$
The right hand side is insensitive to all three representative choices. Changing them increases the distance to at most $4u$, which by (6) must be at most $u$. Two answers are at distance at most $2u$, hence agree as classes. Identity and inverse products always exist. When both bracketings of a triple exist, the two answers are each within $2u$ of the ambient triple product by (7). Their distance is at most $4u$, hence they agree as classes. With the discrete topology this gives a symmetric local group as in [Breuillard–Green–Tao, Definition B.1](https://arxiv.org/pdf/1110.5008#page=78). In these verifications the longest gap test has length $400+400+400$.

Let $D=[B]$ and $\mathcal A=D^2=[B^2]$. Every product of at most 200 elements of $\mathcal A$ is well-defined in the sense of [Definitions 1.1 and B.4](https://arxiv.org/pdf/1110.5008#page=3). Indeed fix length-two representatives and use the exact ambient product class for each subinterval. Rule (7) gives all splits. In particular $\mathcal A^j=[B^{2j}]$ for $j\le200$. Every $[B^j]$ for $j\le400$ has $O_{\delta,j}(n)$ elements by (4) and $2\cdot48\cdot400\epsilon\le u$. We also have $|D|\ge|R|\ge\beta n$.

Choose a maximal list $X\subseteq\mathcal A^2$ with disjoint $xD$. Each has $|D|$ elements by cancellation inside the well-defined products, and all are in $[B^5]$. Hence $|X|=O_\delta(1)$. Maximality gives $\mathcal A^2\subseteq X D D^{-1}=X\mathcal A$. Symmetrize $X$ within $\mathcal A^3$. This checks the precise [local approximate group hypothesis, Definition 1.2](https://arxiv.org/pdf/1110.5008#page=3) with a constant depending only on $\delta$.

The retained cells from §2 now have
$$
                     [r][b_z]=[c_i]                              \tag{8}
$$
by (5). The three maps are injective on their respective axes by the last separation bound in §2. Both inputs lie in $\mathcal A$. The label lies in $\mathcal A^2$.

## 5. A long abelian list with exact products in the local group

Apply [Breuillard–Green–Tao, Theorem 2.10 and Definitions 2.6, 2.9](https://arxiv.org/pdf/1110.5008#page=13) to $\mathcal A$. It gives in $\mathcal A^4$ a coset nilprogression of size $\gg_\delta n$, with bounded rank and normal-form constant. Denote the genuine finite subgroup by $H$, its quotient map on the normalising neighbourhood by $\pi:W\to W/H$, and the progression downstairs by $Q$. We need only the following consequence.

There are distinct $a_j\in\mathcal A^4$ indexed by a finite abelian group of order $m$ or by the interval $0,\ldots,m-1$, with $m\to\infty$, such that
$$
                   a_i a_j=a_{i'}a_{j'}
                    \quad\text{if }i+j=i'+j'.                   \tag{9}
$$
Use abelian addition in the first case and integer addition in the second.

* If $|H|\to\infty$, take a growing abelian subgroup of $H$. Here is an elementary qualitative justification. If every abelian subgroup has size at most $b$, every prime divisor is at most $b$ by Cauchy's theorem. In a Sylow subgroup $P$, a maximal abelian normal subgroup $U$ is self-centralizing. Otherwise the nontrivial normal subgroup $C_P(U)/U$ of $P/U$ meets its centre nontrivially by the class equation. A lift of such a central element together with $U$ generates a larger normal abelian subgroup. Therefore $|P|\le |U|\,|\operatorname{Aut}(U)|\le b\cdot b!$, bounding the whole group. Also $H$ is in the progression since the identity belongs to $Q$.
* If $|H|$ is bounded, $|Q|$ diverges. By the volume bound and bounded rank some side $N_i$ diverges. Take the positive powers of that generator up to $2m$ with $2m\le N_i/C$, where $C$ is the normal-form constant and $m\to\infty$. These powers, including exponent zero, are all distinct by local properness. Lift the generator to $a\in W$. Its successive powers up to $2m$ are well-defined in the local group and lie in $\pi^{-1}(Q)$. To see this, the product of two classes in $W/H$ is defined when some representatives have product in $W$, by the construction of [Lemma B.12](https://arxiv.org/pdf/1110.5008#page=83). All representatives then have product in $W$ since one can change the first by left multiplication by $H$, the second by right multiplication by $H$, and $HW=WH=W$, with $W^6$ well-defined. Thus powers can be lifted successively. Every split gives the same answer by induction on the sum of exponents using associativity of the defined products. Restrict to $a_j=a^j$, $0\le j<m$.

The two subsequence cases establish the assertion, since any bounded subsequence of maximal list lengths would contradict one of them. Even when $m$ exceeds the initial product horizon, the power argument uses the exact local products from the progression. It does not assert that ambient representatives of all these powers are exact powers of one ambient element.

## 6. Counting in translates

For each retained cell and every pair $j,k$ from the list, place a mark at $(j,k)$ on the board named by
$$
                        \ell=[r]a_j^{-1},\qquad h=a_k^{-1}[b_z].
$$
Both names are in $\mathcal A^5$, so there are $O_\delta(n^2)$ boards. At fixed name and position the cell is unique since its inputs are $\ell a_j,a_k h$ and (8) is injectively labelled. There are $\gg_\delta n^2 m^2$ marks, hence $\gg_\delta n^2$ boards of density bounded below. All cancellations and reassociations at this step use at most $18$ factors of $\mathcal A$.

Each such board contains $\gg_\delta m^3$ squares with opposite index sums equal, with both axes changing. For the interval embed in the cyclic group of order $2m$, where the congruence implies integer equality on these sums. For the finite abelian group use the square count in [neighbour octahedra §4](neighbour-octahedra.md), an application of [partite removal, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6). In that argument a diagonal $d=0$ at the four independent variables forces all four board tests to coincide and gives edge-disjoint tetrahedra. The removal conclusion yields a positive fraction of tetrahedra, giving the square bound after division by the group order.

By (8)–(9) these are actual rectangles, and opposite equal index sums give equal original labels. The distinct indices give distinct rows and symbols by cancellation. Each specified ordered rectangle has at most $m^2$ descriptions since its first two indices fix the board and then all other indices are recovered. This proves $C_Y(A)\gg_\delta n^2 m$ and (2).

## 7. Implication and boundary

An immediate contrapositive is that at $N=O(n^2)$, if a fixed-density chart at $\epsilon<10^{-9}$ exists, **every** radius $10^6\epsilon\le u\le1/32$ must have a witness $g\in B^{1200}$ with $u<\|g\|\le8u$, for sufficiently large orders, whenever the indicated interval is nonempty. This uses (4) only through length 400 in the presence of the prescribed gap. It gives a finite obstruction in a normalized row set derived from the chart.

The construction uses no connected Lie model and no control of covering numbers at radii below the chart error. It uses a fixed positive density to bound the number of short, mutually separated differences close to the identity. [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) produces a mark whose guaranteed density decreases with the requested precision. The tolerance (3) is not sufficient with that dependence. Consequently this proves a criterion for the general Latin problem and does not settle it, even in the half-density regime with an exceptional-pair graph.

## 8. Quantitative growth and a bounded relation in every dense table of low count

With one more finite group input one may replace the divergent factor in (2) by
$$
                       \exp(c\sqrt{\log n})                       \tag{10}
$$
for some absolute $c>0$ and all $n$ sufficiently large in terms of $\delta$. Indeed if $|H|\ge\sqrt n$ use [Pyber's theorem as stated in Solymosi, Theorem 4](https://arxiv.org/pdf/1309.0133#page=4), which gives an abelian subgroup of order at least $\exp(c_0\sqrt{\log |H|})$ for absolute $c_0>0$. Otherwise $|Q|\gg_\delta\sqrt n$ and the volume bound gives a side of length at least $n^{c_\delta}$ for some $c_\delta>0$ at sufficiently large $n$. Decrease the absolute exponent in the first case to absorb the constant of §6. The proof of (2) does not depend on Pyber's quantitative theorem.

Here is a condition entirely in the partial Latin table. In the free group on its three disjoint vertex parts let each cell give a relator $x z i^{-1}$. A collision at budget $b$ means that the difference $a (a')^{-1}$ of **distinct** generators on the same axis is a product of at most $b$ conjugates of these relators or their inverses. Put
$$
                         b(\delta)=\lceil 1/\epsilon_0(\delta)\rceil .
$$
If there is no such collision at budget $b(\delta)$, the count in (2) follows, including (10) with the cited input. Indeed use as norm the minimum number of conjugated factors needed, truncated at $b(\delta)$, and divide by $b(\delta)$. Take the truncated value when no expression exists. Concatenation, inversion and conjugation show this gives a bi-invariant metric, and the no-collision hypothesis gives separation. This is the free-group metric construction used in [Gowers–Long](https://arxiv.org/pdf/1904.08732). The gap test also applies using this construction at smaller budgets whenever (6) and its scale requirements are met.

Consequently any sequence at density at least $\delta$ with $N=O(n^2)$ contains $\gg_\delta n^2$ **cell-disjoint** collision witnesses of budget $b(\delta/2)$ for large $n$. Reapply the preceding assertion after each deletion while density is at least $\delta/2$. Delete just the distinct cells supplying relators in the expression, at most $b(\delta/2)$ at a time. Conjugating words introduce no extra required cells. One may require every letter in a witness to occur on those cells by retracting the other generators to the identity. Both endpoints must occur, by exponent sum in the free group. The resulting witnesses are consequently supported on boundedly many vertices, but no bound of seven follows from this argument.

## 9. A density test with the order limit first

For a sequence of hosts with $N=O(n^2)$ put $a(b)=\limsup_n \max |A|/n^2$, where the maximum is over all marks having (1) with $\epsilon\le 1/b$, including any choice of metric group and separated coordinates. For $b>16\cdot 10^9$ we obtain
$$
          a(b)\le
          \left(\frac{2^{70872}}{\log_{16}(b/10^9)-1}\right)^{1/21622}.
                                                                    \tag{11}
$$
Indeed $J=\lceil 2^{70872}\delta^{-21622}\rceil$. If $\delta$ exceeds the right hand side but is less than $a(b)$, then $J\le\log_{16}(b/10^9)$ and (2) applies on a subsequence at fixed $\delta$, a contradiction. This is an upper bound uniform over marks and model choices at each **fixed** $b$. There is no uniform onset in $n$ as $b$ increases. A hypothetical lower bound decaying more slowly than (11) in the iterated order of limits would suffice to contradict quadratic count. The current general inverse theorem does not give it.

## 10. Checks

[DATA] [Finite checks](code/check_codex_local_discretization.py) passed for 20 rational constant comparisons, 150 model gap extractions, 12,500 rounded product tests, 37,800 comparisons where both local bracketings exist, 241,200 subintervals of length-200 words and 7,104 proper squares on group and interval boards. In 12,096 local triples only one bracketing existed. The proof needs associativity when both exist and separately needs well-defined products on the specified core. The finite computations do not verify the structure or removal theorem.

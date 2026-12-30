# Sharp five-block counts via Pasches

[PROOF, provisional, dependent on the analytic argument in items 829 and 845] The structural estimate in §1 is unconditional. The application gives a logarithmic asymptotic including the square-root correction for dense subsets of bounded Latin products, and the same result for a fixed number of colours on such subsets. Compare [grid entropy §4](grid-entropy.md) for a different configuration.

## 1. The source of all supercubic counts

Let $A$ be any linear triple system on $N$ vertices. Write $P(A)$ for its number of Pasches (four edges on six points) and $F_k(A)$ for the number of unordered sets of five distinct edges spanning exactly $k$ points. Then
$$
     \sum_{k\le8}F_k(A)=O(N^3+NP(A)).                            \tag{1}
$$
In fact the number without a Pasch is $O(N^3)$, while the contribution with a Pasch to $F_8$ is
$$
     \sum_{Q\ {\rm Pasch}}\left(\sum_{v\in V(Q)}(\deg_A v-2)
                           -2b_Q\right),                          \tag{2}
$$
where $b_Q\le3$ counts external edges on two points of $Q$. Those edges contribute exactly $\sum_Q b_Q$ to $F_7$. In particular nonisolated minimum degree $s$ gives $F_8\ge(6s-18)P(A)$.

Every five-set in question contains a loose triangle. If a point has degree at least three, its three incident edges use seven points, so four through it are impossible. A fourth edge meets at least two of the three petals at different points and gives a loose triangle. If all degrees are at most two, at least $15-8=7$ points have degree two. The intersection graph on five edges has at least seven edges, hence a triangle (a triangle-free graph on five vertices has at most six edges). Its intersections must be distinct.

The three intersections determine the triangle by linearity. On its six points the unused pairs are the three pairs of leaves and a matching from intersections to opposite leaves. Thus the only possible further internal edge is the leaf triple, giving a Pasch. If there is no such edge, both remaining edges use an external point. They cannot both use two external points since there are at most two available and linearity forbids their sharing both. Choose a remaining edge determined by an internal pair, then the last by a pair among the resulting seven points. This gives boundedly many completions per ordered triple of intersections.

A linear four-set on six points has all degrees two, by the bound $\sum_v\binom{\deg v}{2}\le6$ and the degree sum twelve. All pairs of edges meet, and every three form a loose triangle with a unique possible closing edge. Two different Pasches in five edges would share three, so the Pasch is unique. Its uncovered pairs form a matching of size three. Thus the fifth edge can meet the core in zero, one or two points, with the last case possible in a one-set system. Counting incidences proves (2) and (1), since every vertex degree is at most $(N-1)/2$.

## 2. Intercalate descriptions

Let $B$ be the product of Latin tables $B_j$ of orders $2\le m_j\le b$, with $n=\prod m_j$. Count either in the tripartite table, or, when all factors are idempotent totally symmetric Steiner tables, in the single Steiner triple system on the $n$ points. In the latter model off-diagonal cells $(x,y)$ encode the six orderings per block $\{x,y,B(x,y)\}$.

For any table $T$ of order $m$ let $\mathcal I(T)$ consist of ordered descriptions
$$
      ((x,y),(x,v),(u,y),(u,v)),\qquad
      T(x,y)=T(u,v),\quad T(x,v)=T(u,y).
$$
Write $I(T)=|\mathcal I(T)|$. The $m^2$ constant descriptions are included. Every other description has two distinct values in each of the three roles. Descriptions multiply under products. For a tripartite table every Pasch has two vertices in each part, since every vertex has degree two within the Pasch. It gives four descriptions by independently ordering rows and columns. In a Steiner table the corresponding identity is
$$
                    I(T)=m^2+24P(T).                              \tag{3}
$$
Indeed any labelling of the four Pasch edges by the four slots identifies their six pairwise intersections with two rows, two columns and two symbols by the three perfect matchings of $K_4$. Conversely a nonconstant description uses six different points. If two roles share a point, symmetry of the three roles and relabelling the slots let us assume $x=y$. The equation $T(x,v)=T(u,x)$ forces $u=v$, then idempotence forces $u=x$. This contradicts nonconstancy. This argument concerns the global table. A particular coordinate of a nonconstant description may be constant.

## 3. Extremal count at positive density

For $0<\delta<1$ and fixed $r\ge1$ let $M_\delta$ minimize the number of monochromatic five-sets on exactly eight points over markings of at least a $\delta$ fraction of the $n^2$ cells or $n(n-1)/6$ unordered blocks, with an arbitrary $r$-colouring of the marked set. One can instead minimize the largest single-colour count or count sets on at most eight points, with the same estimates below.

For each factor maximize entropy of a law $\lambda$ on $\mathcal I(T)$ subject to uniform cell law in every slot. There is a feasible strictly positive law. Give all descriptions the same small mass, then supply any deficits on the constant descriptions. The deficits agree between slots by the row and column flips. Strict concavity gives uniqueness, and mixing in this positive law at a zero would improve entropy by order $-t\log t$ against losses $O(t)$. Thus the optimizer has full support. Write $h$ for its entropy in natural units. The derivative annihilates the kernel of the margin matrix. Averaging the resulting row-space representation over the transitive slot symmetries and centering as in [grid entropy (4)](grid-entropy.md) gives
$$
   \log\lambda(e)=-h+\sum_{s=1}^4 a(e_s),\qquad
   a(c)=\tfrac14(\log\lambda(c,c,c,c)+h),\qquad \mathbb E_c a=0,    \tag{4}
$$
with uniform cell expectation. In the Steiner case the score is invariant under reordering a triple. Permuting the three roles permutes the matchings of $K_4$ and can be implemented with a slot permutation. This bijection preserves the constraints and entropy, hence the constant-description masses for the reordered cells.

Put
$$
 H=\sum_j h_j,\quad S(c)=\sum_j a_j(c_j),\quad
 V=\sum_j\mathbb E a_j^2,\quad q=\Phi^{-1}(1-\delta),
$$
where $\Phi$ is the standard normal distribution function. As $n\to\infty$,
$$
 \log M_\delta=\log n+
 \begin{cases}
 H+O_{b,\delta,r,C}(1)& V\le C,\\
 H-4q\sqrt V+o(\sqrt V)& V\to\infty .
 \end{cases}                                                       \tag{5}
$$
The possible growth of $H$ above $2\log n$ is essential. If $D$ factors admit a nonconstant description, then $H\ge 2\log n+\gamma_b D$ and $V=O_b(D)$ with some $\gamma_b>0$. Indeed the uniform constant-description law is strictly suboptimal for each such factor. There are finitely many factor types.

### Lower bound

First $M_\delta\gg_{b,\delta,r} n^3$ by [five lift §4](five-lift.md), also directly from [general hitting §5](general-hitting.md). In detail take a largest colour. For the Steiner case keep ordered cells respecting a single partition into disjoint row, column and symbol classes. Independent uniform roles retain an expected $1/27$ fraction of the ordered marked cells. Fix such a partition attaining the expectation or more. At cell density $\rho>0$ prune vertices of positive degree below $\rho n/6$ in the three-part table until none remain. At most $3n$ steps lose at most $\rho n^2/2$ cells. Sample independent uniform $x,u,y$ and set $B(x,Py)=B(u,y)$ using the row permutation $P$ for $x,u$. The five cells in rows $x,u$ with respective columns $(y,Py,P^2y)$ and $(y,Py)$ have uniform margins and in each factor equal rows supply diagonal ratio at least $1/b$. Hitting gives $\gg n^3$ successes in the pruned set. Discard $n^2$ equal-row choices. For unequal rows a cycle of length at least three gives exactly eight points, and a two-cycle gives a Pasch which extends through any of its vertices by pruning and (2). The parameters can be recovered in boundedly many ways from any output. This proves the baseline in both models.

For the additional term, take $T_+$ such that the uniform-cell mass above $T_+$ for the score $S$ is at most $\delta-\epsilon$ for fixed $\epsilon>0$. Intersect the marking with $S\le T_+$ **before** choosing the largest remaining colour. In the Steiner case the initial ordered density is at least $\delta(1-1/n)$, so there is still fixed positive density. Partition where applicable and prune again as above. The product of the maximizing laws hits this pruned set in all four slots with probability at least a positive constant depending on $b,\epsilon,r$ by general hitting §5. The positive diagonal ratios have a common lower bound by finiteness. By (4) each success has mass at most $\exp(-H+4T_+)$. Subtract at most $n^2$ constant descriptions, pass to Pasches at bounded multiplicity, and apply (2) with the pruned degrees. Whenever the subtraction costs more than half the lower bound on descriptions, the cubic baseline already suffices. Together,
$$
                M_\delta\gg_{b,\epsilon,\delta,r}
                       \max\{n^3,n\exp(H-4T_+)\}.
$$

### Upper bound

Mark every cell with $S\ge T_-$ when that event has probability at least $\delta+\epsilon'$ for some fixed $\epsilon'>0$. This also works for unordered blocks by (4) and the loss of at most $1/n$ in density on deleting point-diagonal cells. Each successful description has probability at least $\exp(-H+4T_-)$. Hence there are at most $\exp(H-4T_-)$ descriptions even before imposing colour agreement. By (1) the upper bound is $O(n^3+n\exp(H-4T_-))$.

For bounded variance take $T_+$ positive and $T_-$ negative of sufficiently large constant magnitude by Chebyshev. For $V\to\infty$ take $T_\pm=(q\pm\eta)\sqrt V$ for any fixed $\eta>0$. The independent centered score terms for uniform cells are bounded in terms of $b$. Their absolute third moments sum to $O_b(V)$, so the central limit theorem gives both required slacks. The linear entropy gain in $D$ absorbs the cubic term in the upper bound. Let $\eta$ decrease to zero after the asymptotic bounds. This proves (5). In particular the quantile uses $\delta$ itself, even with $r$ colours.

## 4. Examples and endpoint

For the uncoloured full host, (1)–(3), the regular degrees and the cubic baseline give $\Theta_b(n\prod_j I(B_j))$. If $\prod_j I(B_j)<2n^2$ use the baseline, otherwise a constant fraction of all descriptions are nonconstant. This full-host argument uses every edge for extension and does not by itself prove the same order for a colouring at $\delta=1$.

* In a group table the number of descriptions through each cell in the first slot is $i(G)=|\{g:g^2=1\}|$, including the identity. Normalize the given cell to the identity pair by left and right translations, translating the symbol accordingly. Then the other row and column must coincide and square to the identity. The uniform description law is feasible. Formula (5) gives $\Theta_{b,\delta,r}(n^3\prod_j i(G_j))$, also for whole-host colourings by monotonicity.
* In the Fano table each point-diagonal cell has multiplicity one and each off-diagonal cell has multiplicity five. Indeed identify points with the nonzero binary triples, use addition on distinct pairs and idempotence on equal pairs. For $x\ne y$, either $u=x$ or $u$ lies outside the span of $x,y$. The latter four choices all work with $v=x+u+y$, and the other choices in the span would repeat a point. Every slot has the same diagonal status within a description. Giving a description with first cell $c$ mass $1/(49d(c))$ for multiplicity $d(c)$ is optimal by conditional entropy given that first cell, and all four margins are uniform. Thus $h=2\log 7+\frac67\log5$, and for $d$ copies $V=6d(\log5)^2/(16\cdot49)$. With $n=7^d$, (5) becomes
$$
     \log M_\delta=3\log n+
          \left(\frac{6d}{7}-q\frac{\sqrt{6d}}7\right)\log5
                       +o(\sqrt d).
$$
The leading exponent in $n$ is about $3.708932$. At full density without colours $I=217$, giving $\Theta(n^3(31/7)^d)$ and exponent about $3.764720$.

[Exact checks](check_five_entropy.py) classify linear five-sets on subsets of eight labelled points, test the intersection closure for every loose triangle when there is no Pasch, check multiplicities on several Steiner and group tables and recover $1,862$ Pasches in the square of the Fano system. They do not check the analytic transfer.

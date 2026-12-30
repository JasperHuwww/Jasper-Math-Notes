# Six edges on nine points in bounded Latin products

[PROOF, provisional hand proof] The shortest algebraic proof of **all** the claims uses just the 36-letter word in [dihedral words §§1–2](dihedral-words.md). The proofs below also show how [triple joins §§1–4](triple-joins.md) applies. The analytic input is [pinned transfer §§1–3](pinned-transfer.md). These are local results. All parameters below except the product length and the particular list of factors are fixed. No priority claim. All logarithms are natural.

## 1. The count

Take any list of full Latin tables of orders $2\le m_j\le b$, and write $n=\prod_j m_j$. A grid means six different triples on nine different vertices, with intersection graph $K_{3,3}$. Initially the row, column and symbol sets are disjoint. At every fixed density $\delta>0$ any set of at least $\delta n^2$ cells of the product table contains at least
$$
          c_{b,\delta}\, n^3 \prod_j (3-2/m_j)                     \tag{1}
$$
different unordered grids for all sufficiently large $n$. In particular this is at least $c_{b,\delta} n^{3+\log_b 2}$. The same bound holds for a marked fraction $\delta$ of the **unordered blocks** of a product Steiner triple system. For fixed colours on the marked part one may choose the largest class, adjusting $\delta$. The $n^3$ lower bound in [triangle products](triangle-products.md) at six is thereby improved on this more restrictive family. We do not obtain the optional edges of that construction from this argument.

For groups $G_j$ of these orders the sharp scale at every fixed positive density is
$$
                         n^3\prod_j k(G_j),                      \tag{2}
$$
where $k(G)$ is the number of conjugacy classes. More generally, §4 determines the logarithm of the **minimum** count through the order of the standard deviation even when grid counts at individual cells are irregular. There is also a separate constant-fraction result on colouring the entire host in §5. No group hypothesis is required there. The product hypothesis matters. Dense linear triple systems can be grid-free, see [Gishboliner and Shapira](https://arxiv.org/abs/2010.14469).

## 2. A law supported entirely on degeneracies

For a single table $B$ of order $m$ take the six slots, indexed modulo three,
$$
       P_i=(x_i,y_i,z_i),\qquad Q_i=(x_i,y_{i+1},z_{i+2}),        \tag{3}
$$
each required to be a cell. Call a solution a description, allowing repetitions. The six-slot symmetries include simultaneous cyclic shifts and $P_i\leftrightarrow Q_{-i}$, since these preserve the three matchings of pairs of slots sharing each coordinate. In particular they act transitively. Every grid in a tripartite Latin host has such a labelling. The three roles partition the edges of its intersection graph into three perfect matchings. Index the two sides by the row matching, then cyclically order the indices so that the column matching sends $Q_i$ to $P_{i+1}$. The symbol matching is forced. The number of descriptions per unordered grid is at most $6!$.

There are exactly $3m^3-2m^2$ descriptions failing to have three different values on each of the three axes. For example $x_0=x_1$ forces $z_1=z_2$ from column $y_1$, which forces $y_0=y_2$ from row $x_2$. Either of these implications also reverses by Latin uniqueness. The remaining equation is automatic, as the three pairs of slots are identical:
$$
                 P_0=Q_1,\quad P_1=Q_0,\quad P_2=Q_2.
$$
Choose $x_0,y_0,y_1$ freely, then determine $x_2$ by $B(x_2,y_0)=B(x_0,y_1)$. Two different choices of the doubled row indices can hold together only on the $m^2$ diagonal descriptions. The rotations of this calculation give the count and account also for every repeated column or repeated symbol. Outside this union all nine vertices and all six cells are distinct. There are at most $m^4$ descriptions in total, since $x_0,y_0,y_1,y_2$ determine $x_1,x_2$ using $z_0,z_2$ in column $y_2$.

Let $\mathcal D$ be just the degenerate descriptions. Within the displayed type all $P_i$ are uniform cells under the three free independent choices. For $P_2$ use that $B(x_0,y_1)$ is uniform given $y_0$. The $Q_i$ are duplicates. Rotating and subtracting the twice overcounted diagonals shows that in $\mathcal D$ every slot has exactly $3m-2$ occurrences of every cell, and every supported letter has its full diagonal.

The pair join for any two $P$ slots is connected **on $\mathcal D$ alone**. In the displayed type the pairs $01,02,12$ share a row, column and symbol respectively. Each can realize any ordered pair of cells sharing the indicated coordinate by completing the third cell with the two required coordinates. Rotations give all three choices for a fixed pair. As there is a diagonal at every letter, changing along rows and columns connects the alphabet and thus the clauses. The $Q$ side follows by symmetry. Every triple has two slots from the same side, so its join is connected. By contrast each opposite pair always shares a coordinate and has disconnected join. The argument still works after adjoining **any** other descriptions since all diagonal clauses are already present.

## 3. Multiplication and the group formula

**Shorter proof of the lifting input for (1) alone.** Let $\nu_i$ be the uniform law on the $i$-th of the three rotated degeneracy types, including its diagonals, and $\Delta$ uniform on the diagonals. Each type duplicates three slots, so $\nu_i-\Delta$ admits real lifting by the three-slot result. For completeness, the first two projections lift a balanced integer vector by alternating circuits. For the third pointed projection the earlier kernels have images $A,B$ of pairwise product the last free group, since the triple join is connected by the single loose triangle with all three roles. Their quotients are free. The argument for $k=2$ in [triple joins §4](triple-joins.md) gives exact correction by $[A,B]$ with zero counts. Restore the duplicates and include the type in the larger support. The law $\nu$ uniform on $\mathcal D$ satisfies
$$
          \nu-\Delta
              =\frac{m^3}{3m^3-2m^2}\sum_{i=0}^2(\nu_i-\Delta).
$$
This is a linear identity of signed directions, not a probability mixture. It suffices in pinned transfer. Consequently (1) and its Steiner and link consequences do not require the higher homological induction. For the full-support refinements the same independence follows from the regular dihedral action by [dihedral words §2](dihedral-words.md).

Apply pinned transfer to the uniform law on $\mathcal D$ using either lifting argument. To handle a varying list of factors, put one copy of each law from the finite menu on a common independent product alphabet, and use an independent copy of this source for each coordinate. Read just the desired component in that coordinate. The real span condition on the common source follows by telescoping the difference from the product of the diagonals. In each summand freeze all other letters at one clause in each other factor and extend the cancelling word for the changing factor by those fixed letters in their slots. This preserves cancellation and gives the summand by linear combination. The resulting product law has positive diagonal and the desired uniform cell margins. Every pullback has its original density.

Thus at least a constant fraction of $\prod_j(3m_j^3-2m_j^2)$ ordered choices land in the marked set. Each gives a distinct description by reading the factor coordinates. Only $3n^3-2n^2$ **global** descriptions can be degenerate by §2. Their fraction tends to zero since each factor gains at least two over its cube. This proves (1).

The very same proof uses **all** descriptions if in each factor their uniform distribution is uniform at one cell slot, hence at all slots. For a group table the substitutions $x\mapsto ax,y\mapsto yb,z\mapsto azb$ act transitively on cells. Normalize $x_0=y_0=1$, keeping the $m^2$ choices for undoing the normalization. Then $x_1=y_2^{-1}$ and $x_2=y_2^{-1}y_1$. The last equation is $y_1=x_2y_2$, exactly commutation of $y_1,y_2$. The number of commuting ordered pairs equals $m k(G)$ by summing centralizer sizes over conjugacy classes. Hence the total description count is $m^3 k(G)$. Multiplication and the same subtraction prove (2), and counting all descriptions gives the matching upper bound.

## 4. Sharp logarithmic count for irregular factors

Here is a refinement keeping the full grid support. In a factor let $\mathcal E$ consist of all descriptions (3). Maximize entropy over laws $\lambda$ on $\mathcal E$ uniform at each slot. A strictly positive law exists. Give each description a common sufficiently small mass, then supply the cell deficits on the respective diagonal descriptions. The deficits do not depend on the slot by transitivity. The unique entropy maximizer is positive since mixing in this positive law at a zero gains a positive term of order $-t\log t$, against losses of order $t$. Write $h$ for its entropy.

The logarithms of the masses are sums of single-slot potentials. Indeed the derivative annihilates the kernel of the margin matrix, and the constant vector lies in its row space. Average the representation over the transitive slot symmetries preserving the maximizing law to make all six potentials the same. Centering in the uniform cell measure gives a function $a$ with
$$
      \log\lambda(e)=-h+\sum_{s=1}^6 a(e_s),\qquad
      \mathbb E_{\rm cell} a=0,\qquad
      a(c)=\frac{\log\lambda(c,c,c,c,c,c)+h}{6}.                  \tag{4}
$$
The constant follows by taking expectation under $\lambda$. The diagonal formula gives uniqueness. In particular $a=0$ exactly when the uniform law on all descriptions is cell-uniform, and
$$
         \log(3m^3-2m^2)\le h\le\log|\mathcal E|,
$$
the first comparison by the law of §2. Padding the diagonal to make a positive law does **not** by itself justify counting with the unweighted total $|\mathcal E|$.

For the product set
$$
    H=\sum_j h_j,\qquad V=\sum_j\mathbb E_{\rm cell}a_j^2,\qquad
    S(c)=\sum_j a_j(c_j).
$$
For $0<\delta<1$ let $M_\delta$ be the minimum number of unordered grids in sets of density at least $\delta$. Then
$$
 \log M_\delta =
 \begin{cases}
     H+O_{b,\delta,C}(1) & V\le C,\\
     H-6\Phi^{-1}(1-\delta)\sqrt V+o(\sqrt V) & V\to\infty,
 \end{cases}                                                     \tag{5}
$$
as $n\to\infty$, with $\Phi$ the standard normal distribution function. This concerns extremal **density**, not the minimum monochromatic count in a colouring of the whole table.

For a marked set of density at least $\delta$, suppose the uniform-cell probability of $S>T$ is at most $\delta-\epsilon$. Intersect the set with $S\le T$. Under the product of the $\lambda_j$ the hit probability is at least $c(b,\epsilon)>0$ by §§2–3, since all descriptions are supported and there are only finitely many factor laws. Every successful description has probability at most $\exp(-H+6T)$ by (4). Thus there are at least $c(b,\epsilon)\exp(H-6T)$ successes before removing up to $3n^3$ degeneracies and allowing bounded multiplicity. For the upper bound mark all cells with $S\ge T'$ whenever that event has probability at least $\delta$. Every successful description has probability at least $\exp(-H+6T')$, giving at most $\exp(H-6T')$ descriptions. These are counts of distinct descriptions because the factor grid words record all the original parameters.

For bounded variance take $T$ positive and $T'$ negative of sufficiently large constant magnitude by Chebyshev. If $V\to\infty$, for fixed $\eta>0$ take
$$
        T=(q+\eta)\sqrt V,\qquad T'=(q-\eta)\sqrt V,\qquad
        q=\Phi^{-1}(1-\delta).
$$
The required probabilities hold with fixed slack by the central limit theorem. Indeed the independent centered terms for a uniform cell are uniformly bounded, and the sum of their absolute third moments divided by $V^{3/2}$ is $O_b(1/\sqrt V)$. Equivalently for each fixed frequency the product of the characteristic functions after division by $\sqrt V$ tends to $\exp(-t^2/2)$ by Taylor expansion. The subtraction is negligible throughout, since for length $d$ we have $H\ge 3\log n+d\log 2$ and $V=O_b(d)$. Let $\eta$ tend to zero **after** the asymptotic bounds. This gives (5). In particular an irregular fixed factor repeated $d$ times admits a strict exponential loss relative to $|\mathcal E|^d$ at every fixed $\delta<1$, since $h<\log|\mathcal E|$. At $\delta=1$ all descriptions are available.

## 5. Whole-host colours, Steiner systems and links

In a fixed colouring of the entire table some class has mass at least the reciprocal palette size for the common cell law of the uniform descriptions, even if it is highly nonuniform in counting measure. This law has positive diagonal and connected triple joins. Applying §§2–3 with this marginal gives a constant fraction of **all** descriptions in one colour. Degeneracies again cost $O(n^3)$. This is a sharp order of magnitude for whole-host colourings, including irregular factors.

For a product Steiner triple system use the idempotent totally symmetric Latin relation in each factor. Globally, cells off $x=y$ are precisely the six orderings per unordered block. Each point in a nondegenerate unordered grid belongs to two of its blocks, and labelling the nine intersections by the edges of $K_{3,3}$ allows a proper three-edge-colouring. For example colour the pair $P_i Q_j$ by $j-i$ modulo three. This assigns the global row, column and symbol roles consistently to the nine points. Thus every such unordered grid admits a description (3) and each description determines at most one unordered grid.

* For lower bounds choose a single partition of the points into three roles by independent uniform colours and keep a cell if its three entries respect the roles. Every ordered off-diagonal cell has survival probability $1/27$. A partition retaining at least the expected **mass** suffices. Apply the relevant hitting argument to that fixed set and keep the original sampling law. Nondegenerate descriptions now give nine genuinely different points and six distinct blocks, with at most $6!$ descriptions for a given unordered grid under this partition. For (5) do the score cutoff **before** the partition. The starting marked cell density is at least $\delta(1-1/n)$, which does not affect the fixed slack. For whole-host colouring the probability of a diagonal cell at a given slot under the uniform-description law is a product of factors each strictly below one, tending to zero by the finite menu. Thus a colour has positive mass on off-diagonal cells before partitioning.
* For the upper bound in (5), the score of a block is independent of its ordering. In each factor every permutation of the three cell coordinates preserves the Latin relation. The three matchings of (3) are permuted arbitrarily by slot relabellings $P_i\mapsto P_{ui},\, Q_j\mapsto Q_{uj+v}$ with $u\in\{1,-1\}$ and $v$ modulo three, since they act on the differences by $d\mapsto ud+v$. Combining the corresponding role permutation and slot permutation maps the description set to itself, preserving uniform constraints. Uniqueness of the entropy maximizer and the diagonal formula (4) give invariance of $a$. Therefore the upper-tail construction indeed marks unordered blocks. Its density has the required slack also after excluding the $1/n$ diagonal fraction. The description upper bound applies to all unordered grids by the labelling above.

Finally suppose a partial $S(t,r,N)$ has $\Omega(N^{t-2})$ links at $(t-2)$-sets admitting a projection as in [five cells §5](five-lift.md), now into bounded Latin products of order $O(N)$. This means $\Omega(N^2)$ distinct link blocks with one triple per block, embedded injectively by disjoint parts, with fixed constants. Applying (1) in a largest colour per link, selecting a common colour on a fixed positive fraction of links and lifting gives
$$
          \Omega(N^{t+1+\log_b2})
          \quad\text{six-block sets on at most}\quad
          (t-2)+9+6(r-t-1)=6(r-t)+t+1
$$
points. Any one output has at most $\binom{r}{t-2}$ possible link sets. There is no assertion that arbitrary designs have these projections.

## 6. Checks

[DATA] [check_triple_joins.py](check_triple_joins.py) enumerated 95,022 descriptions in 15 tables, of which 35,280 were degenerate. It checked the repeated-slot patterns, all six marginals, all 15 pair joins and all 20 triple joins on the degeneracies per table, and the commuting-pair formula in the group examples. The Fano table has 25 or 33 descriptions per fixed cell at one slot. Switching the subsquare on rows and columns $\{0,3\}$ in the order-six cyclic table gives 1,104 descriptions with per-cell counts ranging from 28 to 32. Hence irregularity and the strict entropy loss in §4 already occur at order six. A numerical scaling check on the latter example gave $\exp(h)\simeq1092.586$, standard deviation of $a$ about $0.05446$, and relative marginal residual below $10^{-12}$. The strict inequality uses the exact marginal counts, not numerical accuracy. The checker does not verify the homology proof or the analytic hitting theorem.

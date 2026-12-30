# Polynomial tolerance for the metric four-edge criterion

[PROOF, provisional hand proof using the local Breuillard–Green–Tao theorem] In [local discretization](local-discretization.md) one can replace the exponentially small tolerance by a power of the density. The argument works at arbitrary density in every bi-invariant metric group. It has two steps. The first is a sampling argument on actual products, preserving a positive density of label hits under all short shifts on a smaller row set. The second uses all subproducts of possible gap witnesses, rather than counting just one witness per scale.

## 1. Statement

Let $0<\delta\le1$ be fixed, and let $A$ be partial Latin of order at most $n$ and size at least $\delta n^2$. Suppose there are three internally one-separated lists in a group with bi-invariant metric, with
$$
          \operatorname{dist}(X_x Z_z,Y_i)\le\epsilon
                              \qquad ((x,i,z)\in A).
$$
Choose
$$
 m=\min\{j\in\mathbb N:2^j>8/\delta\},\qquad p=1600m,\qquad
 \epsilon_1(\delta)=\frac{1}{64000\,p^2\,3^{m-1}}.                 \tag{1}
$$
For $\epsilon\le\epsilon_1(\delta)$, the number of ordered rectangles of occupied row-symbol pairs with both axes changing and the same label on a specified diagonal satisfies
$$
                          C_Y(A)=\omega_\delta(n^2).               \tag{2}
$$
As in [local discretization §§5–8](local-discretization.md), one can take $C_Y(A)\ge n^2\exp(c\sqrt{\log n})$ for some absolute $c>0$ and all $n$ sufficiently large in terms of $\delta$, using Pyber's bound. Every orientation is permitted. The tolerance in (1) is of order
$$
                    \delta^{\log_2 3}/(1+\log(1/\delta))^2.
$$
Only the tolerance is quantitative in $\delta$. Other density constants, and the threshold order of the host, are allowed to depend arbitrarily on fixed $\delta$.

## 2. Initial covers and the row family

Use $\epsilon=\epsilon_1(\delta)>0$ as an upper bound even when the given errors are smaller or zero. Follow [local discretization §2](local-discretization.md) through the definition of $R$ only. This gives a set $R$ of $\gg_\delta n$ row coordinates, normalized by a common left translation which is also applied to the labels. Each row still has degree at least $\delta n/2$ in $A$. Put $B=R\cup R^{-1}\cup\{1\}$. As in that note, with $\tau=2^{-23}\delta^7,\ \beta=2^{-36}\delta^{11}$ we have
$$
          B^j\text{ covered by at most }C_j n\text{ balls of radius }
          48j\epsilon,\qquad C_j=\tau^{-(j-1)}\beta^{-j},\qquad
                                     1\le j\le 2p+1.              \tag{3}
$$
The encoding proof there works at every fixed $j$. For clarity, each element of $B$ has $\beta n$ or more representations to error $16\epsilon$ by $x^{-1}y$ from a row set $U$ with $UU^{-1}$ covered by $n/\tau$ balls of radius $8\epsilon$. For a given product, choose such representations independently. Record $x_1,y_j$ and the centres for $y_i x_{i+1}^{-1}$ in order. Fixing the factors recovers each choice by separation. A shared record puts the products within $48j\epsilon$ of one another, giving (3). All radii in (3) are less than $1/2$.

Let $Z$ be the set of symbol coordinates incident to at least $\delta |R|/4$ of these rows, and let $Y$ be the list of normalized label coordinates. With the actual cells first restricted to $R\times Z$, we have at least $\delta |R|n/4$ cells. In particular $|Z|\ge\delta n/4$. The whole product $R Z$ is covered by $C_* n$ balls of radius
$$
                                b=146\epsilon .                   \tag{4}
$$
Indeed choose a maximal set of symbols in $Z$ whose incident label sets on $R$ are pairwise disjoint. It has size at most $4n/(\delta |R|)$. Sharing a label with $z_0$ puts any such symbol within $2\epsilon$ of $B^2 z_0$. Use (3) at $j=3$. The constant $C_*$ can depend on $\delta$. This cover includes products at missing cells as well.

## 3. A set of shifts with uniform hit density

For a radius $q\ge0$ write
$$
 H_q(g)=\Pr_{z\in Z}\big(\operatorname{dist}(gz,Y)\le q\big)
$$
with uniform probability, and let $H^{\mathbf z}_q$ use a finite ordered sample from $Z$ with repetitions. Set
$$
  a=48(2p+1)\epsilon,\quad q_0=\epsilon,\quad
  q_{j+1}=q_j+4a+2b,\quad w=q_p\le1000 p^2\epsilon .
$$
We claim there is $T\subset R$ of size $\gg_\delta n$ such that, writing $D=T^{-1}T$,
$$
            \mathbb E_{r\in R} H_w(r u)\ \ge\ \delta/8
                                \qquad (u\in D^p).                \tag{5}
$$
The averaging rows throughout (5) are the original $R$, not the possibly much smaller $T$.

Here are the details of the sampling. Use a fixed net from (3) on $B^{2p+1}$ of radius $a$. Test the $2p$ radii
$$
                         q_j+a,\quad q_j+3a+2b\qquad (0\le j<p).
$$
For $\ell$ independent uniform samples from $Z$, the expected sum over all net points and these radii of the squared empirical errors is at most $2p C_{2p+1} n/\ell$. For at least half the ordered samples the sum is at most twice that. Call these samples good. Choose $\ell$ large enough depending on $\delta$ so that
$$
                   \left(\frac{4p C_{2p+1} n}{\ell |R|}\right)^{1/2}
                                 \le\delta/(16p).
$$
For every $u\in B^{2p}$ the points $r u$ for $r\in R$ choose distinct covering centres since $2a<1$. Therefore for each good sample and each tested radius the mean absolute empirical error on these chosen centres is at most $\delta/(16p)$ by Cauchy. It follows that
$$
 \begin{split}
 \mathbb E_r H_{q_j}(ru)
      &\le \mathbb E_r H^{\mathbf z}_{q_j+2a}(ru)+\delta/(16p),\\
 \mathbb E_r H^{\mathbf z}_{q_j+2a+2b}(ru)
      &\le \mathbb E_r H_{q_{j+1}}(ru)+\delta/(16p).
 \end{split}                                                       \tag{6}
$$
To see each inequality, pass to the centre at cost $a$ in radius, change the measure there, and pass back at cost another $a$. These bounds hold simultaneously for **all** such $u$ since the total squared error was controlled on the entire net.

For every good sample and $t\in R$ record the centres in (4) for all $t z_i$. At fixed $t$ the sample is recovered by separation since $2b<1$. There are at most $(C_* n)^\ell$ records for at least $|R|\,|Z|^\ell/2$ choices. Fix one record attained at $\gg_\delta n$ distinct $t$. Use these as $T$ and let $\mathbf z(t)$ denote the associated good sample. For $t,t'\in T$ we have
$$
                   t^{-1}t' z_i(t')\simeq_{2b} z_i(t)
                                 \qquad (1\le i\le\ell).
$$
Thus the empirical test at $ru$ with sample $\mathbf z(t)$ and radius $q_j+2a$ implies, slot by slot, the test at $ru t^{-1}t'$ with sample $\mathbf z(t')$ and radius $q_j+2a+2b$. Use the first inequality of (6) at the initial product and the second at the new product. Both partial multipliers are in $B^{2p}$ on a walk of length at most $p$ in $D$. Each step costs $\delta/(8p)$ in mean. Since $\mathbb E_r H_{q_0}(r)\ge\delta/4$ from the original cells, this proves (5).

## 4. A gap by simultaneous products

If $u$ ranges over a subset of $D^p$ with $\|u\|\le1/4$ and pairwise distances greater than $2w$, the events
$$
            \{(r,z)\in R\times Z:\operatorname{dist}(ruz,Y)\le w\}
$$
are disjoint. In fact the two choices of label would be within $1/2+2w<1$, hence equal, which would then give distance at most $2w$ between the multipliers. Consequently (5) bounds the size of such a subset by $8/\delta$.

Take the $m$ radii $u_j=4w\,3^j$ for $0\le j<m$, so $u_{m-1}\le1/16$ by (1). We claim one radius $u=u_j$ satisfies
$$
                  \{g\in D^{1600}:u<\|g\|\le2u\}=\varnothing.     \tag{7}
$$
Otherwise choose a witness $g_j$ at every radius. Form all $2^m$ ordered subproducts, in increasing index order. They lie in $D^{1600m}$ and have norm at most $\sum_j 2u_j<3u_{m-1}\le3/16$. For two different index subsets cancel their common suffix above the largest differing index $j$. The reverse triangle inequality gives distance greater than
$$
                 u_j-\sum_{i<j}2u_i=u_0=4w.
$$
Indeed, the two lower-index products have distance at most $\sum_{i<j}2u_i$ by changing each slot at most once, using bi-invariance. No commuting of factors is needed. This contradicts the disjointness bound since $2^m>8/\delta$, proving (7).

## 5. Multiplication and the original table

Identify elements of $D^{400}$ at distance at most $u$. This is an equivalence relation by (7) on differences, and inversion is well-defined. As in [local discretization §4](local-discretization.md) define
$$
          [x][y]=[z]\quad\Longleftrightarrow\quad
                      \operatorname{dist}(xy,z)\le u,
                        \qquad x,y,z\in D^{400}.                  \tag{8}
$$
This time it is essential to change the three representatives **one at a time**. Each change gives distance at most $2u$, hence at most $u$ by (7) at length $1200$. Two possible answers are within $2u$, so give the same class. Identity and inverse products exist. If both bracketings of a triple exist, the representative of each answer is within $2u$ of the ambient three-fold product. Apply (7) at length $1600$ to bring each of these distances back to at most $u$. The answers coincide by (7) at length $800$.

With the discrete topology this gives the symmetric local group used in [local discretization §4](local-discretization.md). Put $\mathcal A=[D^2]$. Every product of at most 200 elements of $\mathcal A$ is well-defined by the exact ambient products of length-two representatives on all subintervals. Each $[D^j]$ for $j\le400$ has $O_\delta(n)$ elements by (3), since $D^j\subseteq B^{2p+1}$ and $2a\le u$. Also $|[D]|\ge |T|$ by using $t_*^{-1}T$ for any $t_*\in T$. A maximal collection of disjoint translates $x[D]$, $x\in\mathcal A^2$, has bounded size since $[D^5]$ has order $O_\delta(n)$. Every $y[D]$ with $y\in\mathcal A^2$ overlaps a chosen translate, so $y\in x\mathcal A$ for one such $x$. This gives the local approximate group hypothesis with bounded constant after symmetrizing the list of $x$.

It remains to put a dense subtable in this local group. Restrict the original chart to $T$ as rows. These rows had degree at least $\delta n/2$ each **before** the symbol restriction to $Z$ in §2. Use all original symbols at this step. Keep symbols incident with at least $\delta |T|/4$ of these rows, retaining at least $\delta |T|n/4$ cells. Choose a maximal set of representatives with disjoint label sets there, numbering at most $4n/(\delta |T|)$. Assign each retained symbol to a representative sharing a label. Some one representative $z_0$ receives $\gg_\delta n^2$ cells. Here $z_0$ denotes its group coordinate. For every assigned symbol one has
$$
                Z_z z_0^{-1}\simeq_{2\epsilon} b_z\in T^{-1}T=D
$$
by the two cells with their common label. For a fixed $t_*\in T$ write $r_t=t_*^{-1}t\in D$. At each used label choose one cell and put $c_i=r_t b_z\in D^2$ for that cell. Its distance to $t_*^{-1}Y_i z_0^{-1}$ is at most $3\epsilon$, and on every remaining cell
$$
                     r_t b_z\simeq_{6\epsilon} c_i .
$$
The three lists have within-part separation at least $1-6\epsilon>u$ and $6\epsilon\le u$. Thus they are injective in the local group and $[r_t][b_z]=[c_i]$ exactly.

Now [local discretization §§5–6](local-discretization.md) applies unchanged. Specifically [Breuillard–Green–Tao, Theorem 2.10](https://arxiv.org/pdf/1110.5008#page=13) gives the large local coset nilprogression. A growing abelian list or a growing interval of powers in $\mathcal A^4$ supplies the translate boards. There are $O_\delta(n^2)$ boards since their names lie in $\mathcal A^5$ on each axis. A positive proportion have positive density, and the square count on them gives (2). The quantitative growth statement follows by the same finite subgroup estimate as in §8 of that note. These steps use no further approximation of ambient products.

## 6. A fixed-budget obstruction

In the free-group norm argument of [local discretization §8](local-discretization.md) one may consequently take the integer budget
$$
                      b(\delta)=64000\,(1600m)^2\,3^{m-1}.         \tag{9}
$$
If a partial Latin table of density at least $\delta$ has $N=O(n^2)$, then for all sufficiently large $n$ it contains at least $\delta n^2/(2b(\delta/2))$ cell-disjoint witnesses for collisions of distinct generators on the same axis. Each witness uses at most $b(\delta/2)$ conjugates of actual cell relators or their inverses. This follows by successively deleting the distinct relators of one witness at a time until the remaining density is below $\delta/2$. This gives a polynomial budget but does not reduce the witnesses to four cells.

For fixed $b$ let $a(b)$ be the limsup over $n$ of the maximal density of a chart at tolerance $1/b$ in a quadratic-count sequence. Writing $\alpha=\log_3 2$, we have
$$
                  a(b)=O\big(b^{-\alpha}(1+\log b)^{2\alpha}\big).
                                                                    \tag{10}
$$
Indeed $b(\delta)\ll \delta^{-1/\alpha}(1+\log(1/\delta))^2$. If $\delta<a(b)$ then $b<b(\delta)$, else (2) fails on a subsequence. For $\delta\ge1/b$ replace $\log(1/\delta)$ by $\log b$ and rearrange, and smaller $\delta$ already satisfy the bound. The order limit is taken before varying $b$. There is no uniform onset in $n$ at shrinking densities here.

[OPEN] A polynomial upper bound is still compatible with the much smaller guaranteed density at precision $1/b$ in [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9). No implication from positive ordinary octahedron density to a chart meeting (1) is established.

## 7. Verification scope

[LIT] For the local structure step the multiplication here satisfies [Definition B.1](https://arxiv.org/pdf/1110.5008#page=78) including associativity whenever both bracketings exist. The short well-defined products and the symmetrized translate list in §5 give [Definitions 1.1–1.2](https://arxiv.org/pdf/1110.5008#page=3). To use the long power in the local progression, the quotient product in [Lemma B.12](https://arxiv.org/pdf/1110.5008#page=83) uses representatives with product in the neighbourhood. The extra conditions on $W$ in [Definition 2.9](https://arxiv.org/pdf/1110.5008#page=13) give the representative freedom used in local discretization §5. In particular the 200-fold hypothesis alone is not being extended to arbitrary word lengths.

[DATA] [Checks](code/check_codex_polynomial_tolerance.py) passed for 201 rational parameter sets, 2,304 sample comparisons with their empirical errors retained, 174,251 subproduct pairs, 13,824 representative triples and 1,728 bracketing tests. Reversing the shift order caused 210 empirical implications to fail. The checks test the bookkeeping, not the asymptotic extraction or structural results.

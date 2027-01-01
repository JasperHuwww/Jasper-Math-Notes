# Simultaneously uniform owner and hole marginals on nearby triangles

[PROOF, provisional, priority independent review] We strengthen [nearby tips](nearby-tips.md) and [class growth](class-growth.md) at half density. A short random walk on pairs supplies three approximately compatible weights. A square estimate for a missing pair uses the two **actual** link transports from a common occupied position. No estimate for a three-hole integral assignment is assumed.

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets $X,Y,Z$, with projections $F,G,H$ on $XY,XZ,YZ$. Let $N$ count distinct unordered four-entry sets on at most seven vertices. Use the unpinned word costs and endpoint moment in [owner words §1](../owner-words.md). Assume
$$
      |T|/n^2\to1/2,\qquad
      R=1+\min_X n^{-8}\|J_X(T)\|_F^2=o(n),\qquad N=o(n^3/R).       \tag{1}
$$
In particular the count hypothesis follows at $N=O(n^2)$ given the moment hypothesis. For each fixed $\epsilon>0$ and all sufficiently large $n$ there is a probability law on loose triangles with meeting triple $(x,y,z)$ and owners
$$
          (a,y,z),\qquad (x,b,z),\qquad (x,y,c).
$$
All three pairs $(a,b),(a,c),(b,c)$ are holes of the **original** table. The following conditions hold together.

* All three individual owner laws are within $\epsilon$ in total variation of uniform on $T$. **All three** tip pair laws are within $\epsilon$ of uniform on their respective hole sets.
* The maximum triangle probability is $O_\epsilon(R/n^3)$. For any one of the three ordered comparison pairs $u$ (such as $(x,a)$) we have
$$
                  \sum_u\max_{q:\,u(q)=u}\Pr(q)=O(1/n),            \tag{2}
$$
where $q$ is a triangle and an empty maximum is zero. In particular arbitrary lists of $o(n)$ triangles at each ordered comparison pair cost $o(1)$ in mass.
* For each of the comparisons $x$ with $a$, $y$ with $b$, and $z$ with $c$, a word proof of length $C_\epsilon(1+\log R)^{C_\epsilon}$ is available using no relator incident with any of the four letters on the other two axes. The three prohibitions hold separately.

The proof also works in a metric setting with the block input of §2 and the Latin distance inequalities of [matching partitions (1)](matching-partitions.md), omitting the relator assertion. We use $o_*(1)$ for an error whose upper limit can be made arbitrarily small. All small parameters are fixed before $n$ grows. Constants in support and atom bounds can depend on them.

## 2. Local rectangles on all three shadows

We first obtain partitions on subsets of the three axes of size $(1-o_*(1))n$, with $O_\epsilon(R)$ parts per axis, all of size at least $c_\epsilon n/R$ and diameter at most $D=C_\epsilon(1+\log R)^{C_\epsilon}$. For any two of the parts of the table, say $X,Z$, write $g=2G-1$. We require
$$
     \sum_{A,C}|A||C|\operatorname{cut}_{A,C}(g)=o_*(n^2),
     \qquad
     \operatorname{cut}_{A,C}(g)=\max_{S\subset A,U\subset C}
            \left|\mathbb E_{a\in A,z\in C}1_S(a)1_U(z)g(a,z)\right|.   \tag{3}
$$
Here and below the blocks are denoted by $A,C$ on these two axes. We allow equality in subset notation. The estimate must hold on all three shadows at once.

Use [nearby cap §4](nearby-cap.md) to retain a mark $E$ with arbitrarily small fixed loss in $n^2$ units, and obtain initial partitions on its vertices of diameter at most 36 and count $m=O(R)$. Use the construction of [ordered partitions §§2–4](ordered-partitions.md), with the structural set $S$ before either light-degree exclusion. We explain a small modification. In the round selected by its energy test, for every pair $j,K$ choose a subset of $j$ witnessing the cut maximum of $2G_E-1$ on $j\times K$, and likewise choose a subset of $j$ for every $j,I$ for $2F_E-1$. At each $I,j,K$ **start** the refinement of $j$ in §3 of that note by splitting along both prescribed subsets. This starts its recursion at size at most four. The energy argument and the sizes $M,\xi$ can be chosen in advance starting at four, independently of the actual tests. The discarded-area and bounded-list estimates are unchanged. In particular a retained entry at $z,j$ has one partition of $j$ determined by $I(j,z),j,K(z)$, which refines the prescribed split for $j,K(z)$ regardless of $I(j,z)$.

For clarity, the following are the precise uses of the half hypothesis. For each group at $z,j,B$ with retained entries let $l$ be the number of these entries and $p$ the degree of $z$ in $G_E$ into cell $B$, divided by $|B|$. Then
$$
 \sum |B|\le n^2,\quad \sum l=|S|,\quad
      \sum(|B|p-l)\le |E\setminus S|=o_*(n^2).
$$
The proof of [nearby cap §2](nearby-cap.md) with $Y,Z$ interchanged applies to these cells. For arbitrarily small fixed $u,v>0$ choose structural losses and discrepancy sufficiently small in terms of $u,v$. A mass $v n^2$ of retained entries with $p>1/2+u$ would give $\gg n^3/m$ counted four-sets, impossible by (1). Thus $\sum |B|(p-1/2)_+=o_*(n^2)$. The signed sum is at least $|S|-n^2/2=-o_*(n^2)$ up to the stated errors. Consequently $\sum |B||p-1/2|=o_*(n^2)$ and $\sum |B|=n^2-o_*(n^2)$. In each used cell the prescribed first subset either contains the entire cell or misses it. This bounds the sum of the cut maxima in (3) on $j,K$, by summing absolute degree errors and charging all unused area once. It also proves that the underlying axes have size $n-o_*(n)$. The identical argument gives (3) on $j,I$.

Repeat with $Y$ as the common axis, using the same $E$ and the new partitions just obtained as initial partitions. This is a coarsening on all axes. The unnormalized sum of cut maxima cannot increase on coarsening, by restricting any signed test to the old rectangles. Hence we have (3) for all three shadows. The new diameter is still polylogarithmic. Passing back to ambient shadows costs at most $2|T\setminus E|$ per projection.

Discard blocks of size below a sufficiently small fixed multiple of $n/R$ and discard blocks whose average absolute one-letter degree error into either other axis exceeds a small tolerance. More explicitly, on each remaining $A$ we require
$$
             \sum_{z\in Z}\left|\mathbb E_{a\in A}G(a,z)-1/2\right|
                    \le \eta n                                    \tag{4}
$$
and its other versions, all in the ambient table. This is affordable by (3), testing the full first side and the positive or negative columns in each opposite block. Letters outside the original partitions cost their number in the sum. We can make (3), (4) and all deleted fractions arbitrarily small by choosing small initial losses and sufficiently stringent local tests. For example take a desired final block error $\eta$, make earlier total errors below $\eta^3$ up to absolute factors, then discard bad and small blocks. In the rest of the proof use $T'$ on the three retained vertex sets, extended by zeros on deleted positions. Each block's estimate (4) still holds up to $o_*(n)$ because each fixed first letter loses at most the total number of deleted letters on the other axes, by Latin uniqueness. The total change in (3) is $o_*(n^2)$. Write $F,G,H$ for these new projections until the final transfer.

A consequence for later use is
$$
   \sum_{A,C}|A||C|\,\mathbb E_{z,w\in C}\rho_A(z,w)^2=o_*(n^2),
   \qquad \rho_A(z,w)=\mathbb E_{a\in A}g(a,z)g(a,w).             \tag{5}
$$
The four-corner average is at most four times the cut norm, by fixing one row and one column in the product and splitting the remaining two signed tests into positive and negative parts.

## 3. Short transport on ordered pairs

Work on the disjoint union of the three sets of ordered same-axis pairs of retained vertices, diagonals included. A vector $K$ on this space is a triple of matrices $K_X,K_Y,K_Z$. We construct nonnegative symmetric matrices, constant on block products, with row sums at most one, satisfying
$$
 \begin{split}
      &\sum_{x\in X}\left|1-\sum_a K_X(x,a)\right|=o_*(n),
         \qquad 0\le K_X(x,a)\le O_\epsilon(R/n),\\
      &\sum_b\sum_{a,x:\ F(a,b)F(x,b)=1}
             |K_X(a,x)-K_Z(z_a,z_x)|=o_*(n^2),                    \tag{6}
 \end{split}
$$
where $z_x$ is the actual output at $(x,b)$, and likewise on the other axes. Extend all rows and columns by zeros off the retained vertex sets. The support has same-axis distances at most $C_\epsilon(1+\log R)^{C_\epsilon}$.

Let $P$ denote averaging over each block product. For each of the $3n$ individual pivots let $S_b$ be a permutation of this state space. At a pivot $b\in Y$ it exchanges each ordered pair $(a,x)$ in the domain of the matching at $b$ with $(z_a,z_x)$ on $Z$. Leave all other states fixed. This is an involution by injectivity. Use the other two orientations in the same way, including identity maps at unused pivots.

Initially take $K_0(x,a)=1/|A|$ for $x,a$ in the same block $A$, and zero otherwise on each axis. Its mass $M$ is the number of retained vertices summed across all three axes. Repeat
$$
          K_{t+1}=P\ \mathbb E_b[(K_t+S_b K_t)/2].
$$
The iterates have mass $M=(3-o_*(1))n$, are symmetric and retain the initial maximum bound. Their distance support grows by at most $2+2D$ per step. A transport through a real pivot increases distance by at most two and moving the endpoints within their blocks costs at most $2D$. We do **not** assume row sums are preserved by partial links.

For a probability vector $p$ use entropy $\mathcal H(p)=-\sum p_i\log p_i$. It increases under block averaging, and the gain at step $t$ for $p=K_t/M$ is at least
$$
                    \tfrac18\mathbb E_b\|p-S_b p\|_1^2 .
$$
Indeed the concavity gap at the midpoint of two nonnegative numbers $u,v$ in $-s\log s$ is at least $(u-v)^2/(4(u+v))$, by the second derivative in the relative difference, with zero contribution at $u=v=0$. Sum and apply Cauchy, then use concavity in the pivot. The possible gain throughout is at most $\log(3n^2\|K_0\|_\infty/M)=O_\epsilon(1+\log R)$. For any fixed $\lambda>0$, in $O_{\epsilon,\lambda}(1+\log R)$ steps some pre-step $K$ has $\mathbb E_b\|K-S_bK\|_1\le\lambda M$. This gives the second line of (6) before row trimming.

## 4. Recovering the row sums

Write $f_x=\sum_a K_X(x,a)$ and likewise on all axes. For fixed $x$, block constancy and (4) give
$$
       \sum_b \left|\sum_a K_X(x,a)F(a,b)-f_x/2\right|
                             \le o_*(n) f_x .                     \tag{7}
$$
This estimate is uniform in $x$, so high row sums pose no problem. For $(x,b,z)\in T'$ compare the inner sum with $\sum_w K_Z(z,w)H(b,w)$ using (6). The terms in these sums are paired bijectively through $b$. Summing over the entries and applying (7) twice gives
$$
                   \sum_{(x,b,z)\in T'} |f_x-f_z|=o_*(n^2)
$$
when $\lambda$ and the block errors are small. Now $f_x$ is constant on each retained block. For each fixed retained $z$, group by the blocks $A$ of $x$. To pass from $G(x,z)$ to $1/2$ against $|f_x-f_z|$ the error after summation is at most
$$
       \sum_{A,C}|A||C|\,
          |\mathbb E_{A\times C}G-1/2|\,(f_A+f_C)=o_*(n^2).
$$
Here $f_A$ is the common row sum. For the $f_A$ term use (4) in the $A$ direction, and for $f_C$ use the opposite direction. Thus the mean absolute difference of $f$ on independent retained letters from the two axes is $o_*(1)$. Repeat for all axis pairs. By Jensen each axis is close in mean to the other axis averages, and their joint mean is one by mass conservation. Hence the first line of (6) holds up to the maximum-row restriction.

Multiply each entry by $1/[(1\vee f_x)(1\vee f_a)]$ and analogously on the other axes. This enforces the row restriction and costs at most $2\sum (f_x-1)_+=o_*(n)$ in total mass. Symmetry and block constancy persist. Each change contributes at most $n$ times its size to either side of the swap estimate, so (6) still holds. In what follows $K$ denotes this trimmed triple.

## 5. A square bound for queries at holes

We claim
$$
             \sum_{a,b}\left|\sum_{x:F(x,b)=1}
                         K_X(a,x) g(a,z_x)\right|^2=o_*(n^2),
                 \qquad g=2G-1.                                  \tag{8}
$$
Here $a$ is unrestricted, even when $(a,b)$ is a hole. Expand the square and sum over each block of $a$. Both kernel factors are constant in $a$ on that block, hence the two signs can be replaced by $\rho_{A(a)}(z_x,z_{x'})$ of (5). Bound above by the sum with the absolute Gram. **Only after this replacement**, insert $2F(a,b)$ at additive cost $o_*(n^2)$. In fact the remaining summand summed over $x,x'$ is constant on $A(a)$, lies in $[0,1]$ by the row bound, and (4) controls the total error.

Now all three positions in column $b$ are occupied. Apply (6) to both factors to replace their product by
$$
                        K_Z(z_a,z_x)K_Z(z_a,z_{x'}).
$$
The total error is $o_*(n^2)$ by telescoping, since either other factor sums to at most one by the matching property and the row bounds. Drop the restrictions on $z_x,z_{x'}$ in the nonnegative upper bound and then use that $b\mapsto z_a$ is injective at fixed $a$. This leaves at most
$$
                 2\sum_{a,z,w} (K_Z^2)(z,w)|\rho_{A(a)}(z,w)|,    \tag{9}
$$
where the square is a matrix product. The matrix is symmetric, block constant and substochastic.

For each $A$ and two blocks $C,C'$ on $Z$, put $q_{AC}=\mathbb E_{z,w\in C}\rho_A(z,w)^2$. Then
$$
       \mathbb E_{z\in C,w\in C'}\rho_A(z,w)^2
            \le \sqrt{q_{AC}q_{AC'}}\le (q_{AC}+q_{AC'})/2 .
$$
To see this expand in two independent $a,a'\in A$ and apply Cauchy to the two block averages of $g(a,\cdot)g(a',\cdot)$. Thus (9) with squared Gram in place of its absolute value is at most $2\sum_{A,C}|A||C| q_{AC}=o_*(n^2)$ by (5) and the two marginal bounds on the matrix. Cauchy proves (8).

Consequently, in $\ell^1$ error $o_*(n^2)$ over **all** $a,b$,
$$
               \sum_{x:F(x,b)=1} K_X(a,x)G(a,z_x)
                                    \ \simeq\ 1/4 .                \tag{10}
$$
Indeed (8) replaces $G$ by $1/2$, and (7) and the trimmed row sums finish. The proof is invariant under any permutation of the three axes.

## 6. The same weights in all six roles

For each loose triangle $q$ of $T'$ give it mass
$$
                 4\min\{K_X(a,x),K_Y(b,y),K_Z(c,z)\}.             \tag{11}
$$
In sums over any sublist we can use **any one** of the three instead of their minimum with total absolute error $o_*(n^2)$. For example, $K_X(a,x)$ and $K_Y(y,b)$ compare by (6) at the common output $z$. The ordered pair at this pivot determines the remaining cross entry, if present. The same works for each pair of kernels.

For an owner $(a,y,z)\in T'$ use $4K_Y(y,b)$. Its mass before excluding the diagonal equals
$$
                     4\sum_{b:H(b,z)=1}K_Y(y,b) F(x_b,y),
$$
where $x_b$ is the actual first letter at $(b,z)$. This is (10) with axes $Y,Z,X$ evaluated on the occupied pair $(y,z)$. The diagonal costs $O_\epsilon(R/n)=o(1)$ per entry and every other hit yields the desired triangle by Latin uniqueness. The total $\ell^1$ error from counting measure is $o_*(n^2)$, with the same conclusion for each other owner by permutation. Total mass is $|T'|+o_*(n^2)$.

Delete triangles with any tip pair occupied in $T$. Such an owner makes a four-set on at most seven vertices. At most four choices of the original triangle lie in any one four-set. This step loses $O_\epsilon(NR/n)=o(n^2)$ in mass. The three owner estimates still hold, also relative to counting measure on the ambient table.

For each **ambient hole** $(a,b)$ of $F_T$ the mass of its surviving triangles is at most
$$
                    4\sum_{x:F(x,b)=1}K_X(a,x)G(a,z_x)
$$
by the two necessary arms. No converse is needed. By (10) the summed positive excess over counting measure on holes is $o_*(n^2)$. The total masses differ by $o_*(n^2)$ since $|T|/n^2\to1/2$, so the negative deficit also has this bound. This time one can rotate the argument to **every** tip pair without changing the law. This proves the simultaneous assertion after normalizing (11).

The atom bound follows from (6). For a fixed $(a,x)$ the maximum mass is at most $4K_X(a,x)$, which gives (2) by summing the row bounds and normalizing. All three comparisons have the required lengths because a positive minimum requires all three distances in the support. For each comparison choose a proof depending on its pair only. As in [class growth §3](class-growth.md), a specified one of the four other letters determines the whole triangle at a given comparison pair. A proof of length $L$ thus prohibits at most $4L$ triangles at the pair. Delete them at total probability cost $O_\epsilon((1+\log R)^{C_\epsilon}/n)=o(1)$ and renormalize. Retraction removes prohibited letters from the conjugators. All preceding errors can be made smaller than the final tolerance by starting at smaller fixed tolerances.

## 7. Immediate integral consequences and the remaining issue

In the two assignments of [paired rounding §6](paired-rounding.md) one may now impose a **constant** upper bound $C_\epsilon$ on uses of the third hole in each batch, at arbitrary $R=o(n)$ under (1). Indeed for each of the three hole roles trim the scaled law to degree at most one by reducing incident weights. The total weight loss is as small a fixed fraction of $n^2$ as desired by the three TV estimates. Apply §8 of that note with a sufficiently large fixed bin count to the third hole. The original owner and first two hole criteria lose only the trimmed mass in each marginal. The repeated-batch argument uses the same $O_\epsilon(R/n^3)$ atom bound, so still gives $\gg_\epsilon n/R$ batches.

If after the above trimming the scaled mass on any given tip triple is uniformly $o(1)$, the small-codegree argument of paired rounding §2 works directly with three owner and three hole roles. Every pair of hole vertices in different roles specifies all three tips. The assertion without this additional condition needs a separate argument. In particular (2) does not by itself control the tip triple mass. The proof does not give a fourth physical entry.

## 8. Finite tests

[DATA] [check_transported_pairs.py](check_transported_pairs.py) tests 544 partial Latin tables in all six orientations. It uses three steps of the exact lazy permutation and block averaging walk in each table. Of the 1,632 steps, 1,491 have positive swap discrepancy. The logarithmic entropy check is numerical. The other checks, including clipping, are rational. The 3,264 square tests (3,228 positive) compare the actual square, its block Gram expansion, the occupancy insertion with error, the two kernel swaps with error, the injective upper bound and the block four-corner estimate. The six weights agree after permuting roles on each table. There are 18,894 owner identities including diagonal subtraction, 25,506 oriented triangle visits, and 1,186 nonempty surviving hole lists. No large-order conclusion follows solely from these checks.

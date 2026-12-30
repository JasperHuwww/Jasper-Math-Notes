# Intercalates with a subcubic budget of sign errors

[PROOF, provisional hand proof] We extend [local helpers §§2–6](local-helpers.md) in one specified projection. This uses a hypothesis on the sign vectors. The strong consequence of [intercalate trace §2](intercalate-trace.md) for exact odd signings is separate.

## 1. Hypotheses and conclusions

Let an order-$n$ partial Latin table have $o(n^2)$ holes. Give its occupied positions signs $H$, filling holes arbitrarily with signs. Suppose that among fully occupied nontrivial matched rectangles only $o(n^3)$ have positive sign product. Count either or both equal diagonals with any convention of bounded multiplicity. Write $f(a,s)$ for the fraction of all rows in intercalates on labels $a,s$, with zero diagonal, and $G_0$ for the graph where $f\ge1-\theta_n$ for any $\theta_n=o(1)$ nonnegative.

We will use the following condition on the **rows** of $H$. For every fixed $\lambda,\epsilon>0$, one can set aside at most $\epsilon n$ rows so that every vector $u$ on columns with $|u|\le1$ has
$$
          \#\{i\text{ retained}: |\langle H_{i,*},u\rangle|
                      \ge\lambda n\}\le C_{\lambda,\epsilon}.       \tag{1}
$$
This is an ordinary sum, and the same retained set must work for all $u$. One can instead assume the condition on columns by transposing the entire proof. Two sufficient conditions are as follows.

* After discarding $o(n)$ rows, the distinct normalized row inner products are uniformly $o(1)$ in absolute value. Apply the signed sum and Cauchy argument of [four helpers §4](four-helpers.md).
* For every $\xi>0$ there is a matrix $J$ with $\|H-J\|_{\rm F}\le\xi n$ and $\|J\|_{\rm op}\le C_\xi\sqrt n$ in unnormalized units. Discard rows where the first error exceeds $\lambda\sqrt n/2$ in Euclidean norm, at most $4\xi^2 n/\lambda^2$ rows. All the remaining counted rows give $|(Ju)_i|\ge\lambda n/2$, and the squared norm of $Ju$ is at most $C_\xi^2 n^2$.

Let $A_0,B_0$ be arbitrary linear-size label sets, possibly overlapping, and write $q,p$ for the means of $f,G_0$ on $A_0\times B_0$. Under (1),
$$
     p\le1/\sqrt2+o(1),\qquad q+\sqrt2\,p\le 1+1/\sqrt2+o(1).      \tag{2}
$$
Under the first sufficient condition we have in addition
$$
       q+(1/\sqrt2-1/2)p\le (1+1/\sqrt2)/2+o(1),\qquad
       q\le 3/4+o(1).                                             \tag{3}
$$
The mixed bounds are useful when the density of high pairs is large. They do not assert any lower bound on $p$. We do not infer (1) from the sign budget.

## 2. Which errors matter

Let $L(x,a,s)$ now count an intercalate only if its sign product is negative. Put $f^-=\mathbb E_x L$. We have $\mathbb E |f-f^-|=o(1)$ by the budget. Use $G=1_{\{f^-\ge1-\theta'_n\}}$ for a sufficiently slow $\theta'_n\downarrow0$, so $G_0\le G$ off $o(n^2)$ pairs. The same choice can dominate any fixed finite list of vanishing thresholds. Below $p$ may be computed for this enlarged graph, since the conclusions have positive coefficients on $p$.

The assertion (3) of local helpers holds with this $L,G$. In particular use $D_{bc}$ and $D_w$ there without changes. To verify it, every helper swap used there is a genuine interchange with a minus sign, and the failures at high pairs still cost $o(n)$ per pair. For the parallel walks used in local helpers (5) there are two additional errors.

First consider the comparison at the exceptional row $x$ itself, with the column starting at $z=Ax$. Use $x',z'$ as in local helpers §2 and set $r=C^{-1}Bx$. The initial step is a collision. At steps two to four the pairs of matching edges, recorded by their letter and their **row endpoints**, are determined by
$$
                  (b,x',x),\qquad(c,x',r),\qquad(d,x,r).
$$
Each ordered failed test has at most $n$ preimages at each of these steps. In the first case choose $z'$ freely, since $z=Bx'$. In the second choose $x$, recovering $b$ from $Bx=Cr$, then $z,z'$ from $x'$. In the last choose $c$, recovering $b$ as before, then $z'=Dx$ and $x'=C^{-1}z'$. The remaining letters are read at actual positions. Thus extra failed comparisons cost $o(n^4)$ records. The path and ordinary hole charges are exactly those of four helpers §4.

Second consider all other starts $t$ compared against the walk from $z$. Remove the $o(n)$ letters that fail on more than $o(n^2)$ ordered pairs of matching edges, with a slow common tolerance. Their rooted rectangles cost $o(n^4)$ by the edge load. At fixed remaining word, each parallel step has only $o(n^2)$ failures over $(t,z)$ by prefix bijectivity. Hence except for $o(n)$ column starts there are only $o(n)$ such failures over $t$. This charges $o(n^4)$ rooted records on any $O(n^3)$ list of words, since $x\mapsto Ax$ is injective at fixed word. As in local helpers §3 the needed list is restricted by a fixed positive fraction of closed starts. All bounds apply also with the parts exchanged.

The use of local helpers §3 in §4 is in the **transposed** orientation only. Thus (1) on the rows suffices. For fixed partition size, class lower bound $\lambda_0 n$ and majority margin $\nu$, use (1) at threshold $\lambda_0\nu$. In the transposed version of local helpers (5) discard the records whose target $y$ is among the $\epsilon n$ omitted rows. The cost is at most $O_{\lambda_0,\nu}(\epsilon n^4)$ since the target map is injective at fixed word and the word list has size $O_{\lambda_0,\nu}(n^3)$. For the others (1) bounds the lists uniformly, so the exceptional rows argument by graph triangle removal and the partition argument both apply. In this application $\lambda_0,\nu$ are fixed before $\epsilon$ is chosen. Send $n$ to infinity first and $\epsilon$ to zero last. This proves the claimed local restriction.

## 3. From local swaps to a joint bound

Put $u=1/\sqrt2$. For every fixed $\zeta>0$ the following holds for sufficiently small $\epsilon>0$ independent of the lower size fraction of the pool. Let $B\subseteq B_0$ be a linear-size pool satisfying local helpers (6) at accuracy $\epsilon$ for $G$ on $A_0\times B$. Put
$$
          p_a=\mathbb E_{s\in B} G(a,s),\qquad
          q_a=\mathbb E_{s\in B} f^-(a,s).
$$
Then the fraction of $a\in A_0$ with
$$
                      p_a>1/2+\zeta,\qquad q_a>u+\zeta            \tag{4}
$$
is at most $\zeta$ for large $n$. Indeed otherwise take $p_0=1/2+\zeta$, $q_0=u+\zeta$, $q_1=u+\zeta/2$ in local helpers §§5–6. After binning $p_a$ and keeping positions where $\mathbb E_{s\in B}L(x,a,s)\ge q_1$ we have a positive density lower bound depending only on $\zeta$ and the original size fraction of $A_0$. The fourfold helper intersection fraction is at least $p_0^2(2p_0-1)/2$ off an $O_\zeta(\epsilon)$ fraction of the full rectangle denominator. Thus (8) and (9) there contradict each other, using §2 for the local restriction. This part requires no cycle dichotomy.

Partition $B_0$ by the energy increment in local helpers §5, throwing out failing pools of combined relative mass below $\zeta$ and very small parts of total relative mass below $\zeta$. At each fixed accuracy all remaining parts have linear size. On the good pools outside (4) we have $p_a\le q_a+o(1)$ by the threshold definition, and either $p_a\le 1/2+\zeta$ or $q_a\le u+\zeta$. Thus $p_a\le u+O(\zeta)+o(1)$. Also
$$
                q_a+\sqrt2\,p_a
                   \le\max(1+\sqrt2/2,(1+\sqrt2)u)+O(\zeta)+o(1).
$$
Both terms of the maximum equal $1+u$. Average back and send $\zeta$ to zero, replacing $f^-$ by $f$ in the final means. This proves (2). In particular no regularity of $f$ in cut distance is assumed.

## 4. A weaker dichotomy from row inner products

Assume now the first sufficient condition of §1. For every fixed $\gamma>0$ and all but $o(n^2)$ pairs $s,t$ we have
$$
           f^-(s,t)>1/2+\gamma\quad\Longrightarrow\quad
                                  f^-(s,t)=1-o(1).               \tag{5}
$$
In the word $stst$ almost all pairs of labels have only $o(n)$ absent matching edges and each letter has $o(n^2)$ failed sign tests. On the genuine column starts in negative intercalates this word fixes the column with path sign $-1$. There are $nf^-(s,t)$ such columns. For all but $o(n)$ rows $x$ we have a genuine word path and, against those columns, the parallel identity of four returns (4) with only $o(n)$ exceptions, by the same prefix count as in §2 and the ordinary hole bound. Collisions cost at most four columns. We may require both $x,Px$ to be retained rows, since the completed word $P$ is a permutation on rows.

Thus $H_{x,*}$ and $-u_x H_{Px,*}$ agree in more than $(1/2+\gamma/2)n$ entries. Row incoherence forces $Px=x$ and then $u_x=-1$. A genuine return on distinct letters $s,t$ is a nontrivial intercalate. This proves (5). The estimate is uniform outside the exceptional pairs by choosing the missing-edge and failed-test tolerances uniformly.

By a slow diagonal choice of the high threshold this gives
$$
                  f^-\le 1/2+G/2+o_{L^1}(1).
$$
Repeat §3. Since every retained pool is linear for fixed accuracy, outside $o(n)$ labels there $q_a\le1/2+p_a/2+o(1)$. If $p_a\le1/2+\zeta$ this gives $q_a\le3/4+O(\zeta)+o(1)$, while in the other case outside (4) both variables are bounded by $u+O(\zeta)+o(1)$. The line through $(1/2,3/4)$ and $(u,u)$ has slope $1/2-u$. Averaging its upper bound and the bound on $q_a$ proves (3). We have used no short-cycle assertions about length four with noisy tests.

## 5. A finite two-link inequality

For any partial Latin table, including arbitrary holes and without signs, let $G_t$ denote its intercalate graph at a row or column $t$, on the **full** label set. Use uniform probability units, writing $d=4I/n^3$, $M=\mathbb E_{t,i}\deg_{G_t}(i)^2$ for the average squared normalized degree, and $\tau$ for the average ordered triangle density in these graphs. Here $t$ is uniform over both parts. Then
$$
             \mathbb E_{a,b} f(a,b)^2\ \ge\ 6M-2d-4\tau
                                          \ \ge\ 6d^2-2d-4\tau. \tag{6}
$$

For independent uniform row $x$ and column $z$, at an occupied position with label $i$ let $K$ be the complete cut determined by the neighbourhood of $i$ in $G_x$. This is precisely the same cut in $G_z$, since the actual intercalate stars on this edge agree. At a hole put $K=0$. On a uniform ordered label pair evaluate $R=G_x(a,b)$, $S=G_z(a,b)$ and $K=K(a,b)$. Pointwise
$$
                         RS\ge K(R+S-1).
$$
The mean of the left side is $\mathbb E f^2$ by independence. The mean of $K$ is $2d-2M$ by reading a uniform star on either part and averaging the two expressions. Absent labels have zero stars. Similarly $\mathbb E K(R+S)=4M-4\tau$, since on a graph edge the indicator for lying across the star cut is the sum of its two adjacency bits to the centre minus twice their product. This proves (6).

## 6. Numerical consequence under row incoherence

Suppose now that the sign assumptions of §1 hold, with the **first** sufficient condition for (1) on at least one of the parts. Then
$$
 \limsup d\ \le\
 \frac{5-2\sqrt2+\sqrt{(5-2\sqrt2)^2+48\sqrt2}}{24}
                         =0.4455007\ldots .                       \tag{7}
$$
In the absence of the row hypothesis [helper components §5](helper-components.md) still gives a qualitative strict hereditary gap. We keep (7) separate for its explicit constant.

By [local triangles §§1–5](local-triangles.md) in the sign colouring, $\tau=o(1)$ since monochromatic tests have positive product. Write $h=\mathbb E G$ for the enlarged high graph in §4 and $u=1/\sqrt2$. From (5) with the slow threshold, $f\le1/2+G/2+o_{L^1}(1)$ and hence $\mathbb E f^2\le(d+h)/2+o(1)$. Equation (6) gives
$$
                             h\ge12d^2-5d-o(1).
$$
For the opposite estimate use the support-area calculation of [local helpers §9](local-helpers.md). To give the parameters explicitly, let $J$ be the symmetric block averages of $G$ at cut tolerance $\epsilon$ with a bounded number of parts. Put $K=1_{J\ge t}$, $a=\mathbb E K$, $Z(i,j)=\mathbb E_b K(i,b)K(j,b)$. By (2) applied to these blocks, $h\le u a + t+o(1)$. By (3), the $f$-mass on $K$ is at most $3a/4+o(1)$. On $Z\ge\eta$ it is at most $(2\epsilon+o(1))/(\eta t^2)$, since $\mathbb E f(i,j)G(i,b)G(j,b)=o(1)$ as there. This region has area at least $a-2\lambda-\eta/\lambda$ and meets $K$ in area at most $(3\epsilon+o(1))/(\eta t^3)$. Elsewhere off $K$ use the block bound $1/2+t/2+o_{L^1}(1)$ on the means of $f$. In limits first in $n$ and then in $\epsilon,\eta,\lambda,t$ taken to zero in that order, this gives
$$
                       d\le 1/2-h/(4u)+o(1).
$$
Combining the two bounds on $h$ gives the positive root in (7).

## 7. Check boundary

[Integer tests](code/check_codex_noisy_helpers.py) compute both sides of the two-link moment identities on 579 boards including holes. On 21 full examples the script also checks 50,876 distinct step and ordered-error keys for §2, and the inequality [label cube (4)](label-cube.md) at every integer agreement threshold in range. The signed tables on 4, 8 and 16 have respectively 64, 512 and 960 triples with perfect agreement. The tests do not check the limiting cuts, partitions or applications of removal.

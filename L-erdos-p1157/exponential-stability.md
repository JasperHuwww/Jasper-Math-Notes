# An exponential error in the iterated logarithm for linear triples

[PROOF, provisional hand proof] This replaces the height $O(\log^2(1/\epsilon))$ in the density and vertex-location arguments of [linear stability](linear-stability.md) by $O(\log(1/\epsilon))$ at the level of the final error bound. The new input is [quadratic refinement](quadratic-refinement.md). The key point for transferring the proof is that the tests of within-part pairs have sparse support in a product of two coordinates. No priority claim. The estimate does not give a strict gap.

**Further results.** [Positive cost (9)](positive-cost.md) gives (5) at $p=1$ with the exponential remainder in $t$. [Exceptional angles](exceptional-angles.md) sharpens (8) and the first-order coefficients. For the distribution of the exceptional pairs see [sparse angles](sparse-angles.md) and [critical transport](critical-transport.md).

## 1. Statement

Let $\mathcal H$ be a linear system of triples on $n$ vertices. Write $N$ for the number of unordered four-edge sets on at most seven vertices. Use
$$
     d=6|\mathcal H|/n^2,\quad \partial=(1/3-d)_+,\quad
          v=n/(1+N/n^2),\quad t=\log^*v
$$
with binary iteration stopped at one. Take any tripartition $X_1,X_2,X_3$ maximizing the number of crossing triples. Let $\sigma$ be the fraction of $n^2$ given by noncrossing triples, and $\Delta=\max_i||X_i|/n-1/3|$. There exist absolute constants $C,c>0$ with
$$
 \boxed{\quad \sigma+\Delta+(d-1/3)_+
               \le C\big(\partial+\exp(-ct)\big).\quad}            \tag{1}
$$
In particular $|\mathcal H|\le n^2/18+O(n^2\exp(-ct))$. The previous bound had $\sqrt t$ in the exponent. The new proof gives a different estimate on cuts, recorded below.

As before it suffices to exclude a sequence with
$$
    s=\sigma+\Delta+(d-1/3)_+>0,\quad t\to\infty,\quad
                       \partial=o(s),\qquad \log(1/s)=o(t).       \tag{2}
$$
Indeed use $c=1/j,C=j$ on counterexamples if (1) fails. The qualitative [half cap §6](half-cap.md), or the earlier [linear stability (1)](linear-stability.md), ensures $s\to0$. Use $F_{ij}$ for the shadows of the crossing table, $F$ for the full symmetric shadow, and $k_x$ for the crossing degree. Every part has size $n/3+O(sn)$ and every crossing shadow has density $1/2+O(s)$ because the crossing table has $(1/18+O(s))n^2$ cells.

## 2. Sparse tests and degrees

Apply quadratic refinement with $\epsilon=s$ and the original $n,v$ to the crossing table. By (11) and (14) there and $|X_i|\asymp n$,
$$
 \begin{split}
   &\sum_{x\in X_i}(k_x-|X_j|/2)^2=O(sn^3),\\
   &\|F_{ij}-P_{ij}\|_\square=O(s^3n^2),\quad 0\le P_{ij}\le1,\\
   &\sum(P_{ij}-1/2)^2=O(sn^2),\qquad
                  \sum(P_{ij}-1/2)_+^2=o(sn^2).                 \tag{3}
 \end{split}
$$
The cut norm in this note is the maximum absolute rectangle **sum**. In particular crossing cuts differ from $1/2$ by $O(\sqrt s\,n^2)$. The exceptional vertices $x$ with $k_x<(1/6-\tau)n$ for any fixed $\tau>0$ form a set $B$ of size $O_\tau(sn)$ by the first line. Triples containing two such vertices cost $O_\tau(s^2 n^2)$.

Here is the sparse use of the last line. Take any list of $O(sn^2)$ ordered pairs $(x,u)$ with no repetitions, both in $X_i$. In sums over that list and $y\in X_j$, one may replace $F_{ij}(x,y)$ by $P_{ij}^0(x,y)=\min(P_{ij}(x,y),1/2)$ at cost $o(sn^3)$ against **any** weight $w(u,y)\in[0,1]$. First fix $u$ to use the second line of (3). For truncation write $d_x$ for the multiplicity in the first position of the list. Then
$$
   \sum_{x,y}d_x(P_{ij}(x,y)-1/2)_+
     \le \Big(|X_j|\sum_x d_x^2\Big)^{1/2}
                        \Big(\sum (P_{ij}-1/2)_+^2\Big)^{1/2}
     =o(sn^3)                                                      \tag{4}
$$
since $d_x\le n$, $\sum d_x=O(sn^2)$. This also works for pairs $(x,w)$ with $w$ in the whole vertex set. It works in reverse to restore linear terms. Truncating $P_{ij}$ on the full square with only (3) would not give the needed cut error $o(sn^2)$.

Two old inputs remain valid under (2). For any fixed $\eta>0$, outside $o_\eta(sn)$ vertices, each vertex has at most $(1/6+\eta)n$ full shadow neighbours in each individual part. Use the thin-row proof in [linear stability §2](linear-stability.md) with excess bounded below in terms of $\eta$, starting on $\Omega_\eta(sn)$ rows. The number of stages of [one shadow splits §3](one-shadow-splits.md) is bounded in terms of $\eta$ and the iterated logarithm of the starting size ratio is $O_\eta(1+\log^*(1/s))=o(t)$. The upper bound on the ordered crossing count divided by the product of the square of the thin size and the column size is $O_\eta(1/(s^2v))$, giving the same contradiction as there. Also, at every pivot compare two different link edges by their four joining shadow entries. The sum is at most one with total positive excess $O(N)=o(sn^3)$ over all angles. This follows by choosing two occupied joining pairs and their distinct completions as in linear stability §2.

## 3. Location and deletion

Fix $0<\eta<.01$ and set $\tau=\eta/20$. Call vertices outside $B$ regular. For any ordered triples $(x,u,w)$ with $x,u$ regular in the same part $X_i$, all but $o_\eta(sn^2)$ have $w$ with at most $\eta n$ full shadow neighbours outside $X_i$.

To check this, take a contrary list of length $D_0\gg_\eta sn^2$ and at most $O(sn^2)$, passing to a sublist if needed. The roles $(x,u)$ and $(x,w)$ each have no repetitions by linearity. Compare $(u,w)$ at $x$ with every crossing link edge $(y,z)\in X_j\times X_l$. The total of the four joining indicators is at most the sum of $k_x$ over the list plus $o(sn^3)$. For the $u,y$ join use the lower bound given by the list sum of
$\sum_y F_{ij}(x,y)F_{ij}(u,y)$. Replace both factors by $P^0$ via (4) and use $ab\ge(a+b)/2-1/4$ on $[0,1/2]^2$. Restore linear terms by (4). This gives at least the sum of $(k_x+k_u)/2-|X_j|/4$ up to $o(sn^3)$. Adding the analogous $u,z$ join gives at least the sum of $k_x-2\tau n$ up to that error.

For $w,y$ replace only $F_{ij}(x,y)$ in the list sum with weight $F(w,y)$. Use $ab\ge b/2-(1/2-a)$ for $a\le1/2$, $0\le b\le1$ and restore the linear term in $a$. The result is at least the sum of $\frac12\sum_{y\in X_j} F(w,y)+k_x-|X_j|/2$ up to $o(sn^3)$. Together with $w,z$ this gives at least $(\eta/2-3\tau)n D_0-o(sn^3)$. Since $\eta/2>5\tau$, the angle bound fails. This proves the assertion.

Take $\eta=.005$ and let $B_0$ consist of vertices of full shadow degree at most $.19n$. This is a subset of $B$ by regularity. By the preceding assertion and the thin-row bound, apart from $o(sn^2)$ triples, two regular vertices in the same part force the third into $B_0$.

For links of $w\in B\setminus B_0$ to two regular vertices in different parts, keep only the largest type of unordered part pair at each $w$. The total discarded is $o(sn^2)$. Indeed at any $w$ with two such types of size at least $\zeta n$, three of the four joins are across parts and contribute at least $3/2$ times the product of sizes minus $O(\sqrt{s}\,n^2)$ by (3). For fixed $\zeta>0$ the angle excess is at least $\zeta^2 n^2/4$ for large orders. Thus only $o_\zeta(sn)$ vertices have two such types. Send $\zeta\downarrow0$ using $|B|=O(sn)$.

Move each $w\in B\setminus B_0$ to the part opposite its largest type, delete $B_0$ temporarily and leave all regular vertices fixed. Apart from $o(sn^2)$ triples the remaining table is crossing. This counts triples with two exceptional vertices by linearity and those with at least two regular vertices by the two conclusions about types. Put $b_0=|B_0|=O(sn)$. At most $.095nb_0$ triples meet $B_0$. The new crossing table has sizes $n/3+O(sn)$ and densities $1/2+O(s)$, so [quadratic refinement (3)](quadratic-refinement.md) applies again. Using the two smallest parts gives
$$
  (1/18-o(s))n^2\le |\mathcal H|
       \le (n-b_0)^2/18+.095nb_0+o(sn^2).
$$
Hence $b_0=o(sn)$ since $.095<1/9$. Reinsertion and maximality give $\sigma=o(s)$, and the same inequality gives $(d-1/3)_+=o(s)$. The two smaller original parts have product at most $(1/3-\Delta/4)^2 n^2$. Apply quadratic refinement (3) in the original crossing table to get $1/18-o(s)\le(1/2+O(s^{3/2}))(1/3-\Delta/4)^2$. Thus $\Delta=o(s)$, contradicting (2).

## 4. Cuts and competing partitions

For each fixed $1<p\le2$, possibly reducing $c>0$ depending on $p$, put $\lambda=\partial+\exp(-ct)$. On each crossing shadow the cut error from $1/2$ is
$$
                        O_p(\lambda^{1/p}n^2).                    \tag{5}
$$
Indeed, were this false for every $c,C$, take a sequence of counterexamples and let $s$ be the maximum normalized cut error raised to $p$. As in §1, $s\to0$, $\partial=o(s)$ and $\log(1/s)=o(t)$. By (1) the three densities are $1/2+o(s)$. Apply [quadratic refinement (15)](quadratic-refinement.md) with $\epsilon=s$ and the row-side partition of a witnessing rectangle. The positive rectangle excess is $o(s^{1/p})$ in normalized units. The same holds for a negative discrepancy by testing the other rectangles of the two-by-two partition and using the total density. This contradicts the choice of $s$. For error **linear** in $\partial$ the earlier [linear stability §5](linear-stability.md) still gives a different trade with $\exp(-c\sqrt t)$.

A more local estimate works already with $p=2$. For any rectangle of area $a n^2$ in a crossing shadow the absolute deviation **divided by $n^2$** is
$$
                         O(\sqrt{\lambda a}).            \tag{6}
$$
To see this take a contrary sequence with unbounded ratio and $c\downarrow0$, writing $b$ for the normalized absolute deviation. Then $a>0$, $b\le a$, $s=b^2/a$ satisfies $\partial=o(s)$ and $\log(1/s)=o(t)$. Again $s\to0$ since $s\le b$, and (1) gives densities $1/2+o(s)$. Apply quadratic refinement (2) to the row partition of the rectangle. In fact $\mathbb E u^2=o(s)$ here, by rerunning that estimate at an $\epsilon=o(s)$ tending to zero sufficiently slowly with $\log(1/\epsilon)=o(t)$ and still dominating all three density deviations. Cauchy gives $b=o(\sqrt{sa})$, a contradiction. The rectangle may be chosen after the maximizing partition.

For a competing partition with at most $O(\lambda n^2)$ noncrossing triples, each product of its two intersections in different original parts is $O(\lambda n^2)$. Indeed the corresponding crossing shadow on that rectangle has at most $O(\lambda n^2)$ pairs, so $a/2\le O(\lambda+\sqrt{\lambda a})$ by (6). Each original part has a large intersection in a distinct new part when $\lambda=o(1)$, giving $O(\lambda n)$ moved vertices after alignment. Likewise, if a vertex moves between two maximizing partitions, its old crossing link of size $k$ and the old link type corresponding to the new part of size $b$ have $b\ge k-O(\lambda n)$ by local optimality. For clarity here $b$ denotes a number of link edges. At the pivot compare these two link types, using (6) on each of the three cross-part joins. This gives
$$
           kb/2\le 12N_x+O(n\sqrt{\lambda kb})
$$
where $N_x$ counts four-sets using $x$, as in [linear stability §8](linear-stability.md). If $k\ge C_1\sqrt\lambda n$ for a sufficiently large absolute $C_1$, then $b\ge k/2$ and $N_x\ge k^2/96$. Consequently the simultaneous bound $672N/(\kappa^2 n^2)$ on the number of vertices of crossing degree at least $\kappa n$ ever moved still holds at $\kappa\ge C_1\sqrt\lambda$.

## 5. First order below the threshold

In [linear stability §§6–7](linear-stability.md) replace $\log^2(1/\partial)=o(t)$ by
$$
                  \partial>0,\quad\partial\to0,\quad
                               \log(1/\partial)=o(t).             \tag{7}
$$
Then the location, price, alignment and crossing-set assertions (8)–(10) of that note all hold.

Here are the changes in detail. Now $s=\partial$ is the working scale and the original crossing table has all three densities $1/2+O(s)$ by (1). In §§2–3 take fixed $\eta$ and keep the vertices of full shadow degree into each individual part at most $(1/6+\eta)n$ that have at most $\eta n$ neighbours outside some one part. Their set $L_\eta$ has crossing degree at most $\eta n$ per vertex by link disjointness. Its size is $O(sn)$ **uniformly** in $\eta<.01$ by the squared degree estimate. Every pair of regular endpoints in a common part of a triple forces the third vertex into $L_\eta$ up to $o_\eta(sn^2)$ exceptions. Move the other exceptional vertices to the part opposite their largest type after removing $L_\eta$, as in §3. Only $o_\eta(sn^2)$ noncrossing triples remain. In the original partition the noncrossing count off $L_\eta$ is at most that quantity plus $\eta n |L_\eta|$, by maximality. Take a slow diagonal $\eta\downarrow0$ and call the resulting set $L$.

Put $\ell=|L|/n$, $\alpha=\max_i |X_i\setminus L|/n-(1-\ell)/3$. Each member has triple degree at most $(1/12+o(1))n$. Off $L$ the two smaller part sizes have product at most $n^2((1-\ell)/3-\alpha/2)^2$. Applying quadratic refinement (3) there gives
$$
         12\sigma\le\ell+o(\partial),\qquad
                   \ell+6\alpha\le6\partial+o(\partial).           \tag{8}
$$
Indeed the remaining crossing table has all densities $1/2+O(\partial)$, so the error in using density $1/2$ as upper bound is $o(\partial)$.

For another partition with crossing loss $o(\partial n^2)$ we have $O(\partial n)$ moved vertices after alignment by §4, taking $\lambda=O(\partial)$. Conversely if the sum of full triple degrees of vertices moved outside $L$ is $o(\partial n^2)$, there are $O(\partial n)$ moved vertices by (3). In either case the loss equals that sum up to $o(\partial n^2)$. Triples through two moved vertices, or through $L$ and a distinct moved vertex, cost $O(\partial^2 n^2)$. Those with just one moved vertex in $L$ and no other moved vertex can change crossing status on only $o(\partial n^2)$ triples, by the one-part support of each such link. Off $L$, at most $o(\partial n^2)$ triples were originally noncrossing, and a crossing triple moving just one vertex ceases to cross. This proves the equivalence and the symmetric-difference bound for near-maximizers. The deterministic finite error (10) of linear stability uses no rate premise.

## 6. Alternative inputs and checks

One can take [paired budget](paired-budget.md) as the sole prediction estimate in this argument. At the working scale $\epsilon=s$ equation (2) there bounds each positive density deviation by $o(s)$, sufficient in both applications of the upper bound. Its conditional estimates on a trivial row partition give the degree variances in (3), taking each endpoint as needed. For the models in (3) first choose block partitions by weak approximation to error $s^3$, with at most $\exp(O(s^{-6}))$ classes per axis. The iterated logarithm distance is still $t-o(t)$ up to a bounded change of the parameter from the comparable part sizes and the angle estimates. Apply paired budget (3) to these partitions, then average the other side by Jensen. The argument for (5) uses the same input at power $p$. This version does not require the separate matching reflection or the $O(s^{3/2})$ refinement of the one-sided upper bound.

[DATA] [Local checks](code/check_codex_quadratic_refinement.py) include 500 sparse lists tested with an exact cut error and the actual positive energy, and 1,026 link tests including local optimality with the other vertices moved. The finite computations do not check the subsequence or diagonal arguments.

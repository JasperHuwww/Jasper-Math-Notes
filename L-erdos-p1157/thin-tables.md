# Sharp thin-table bounds and a simultaneous realization

[PROOF, provisional hand proof] A limit on localizing the one-direction [half cap](half-cap.md). Work with $a$ rows $X$, $n$ columns $Y$ and $n$ symbols $Z$. There are at most $an$ cells. A box at $Z$ is counted in $Q_Z^\circ$ by its ordered pair of distinct equal-symbol cells with both crosses occupied. Use the same convention at $Y$ and $X$. Write $m=|E|$ and $w=m/n$. No ambient completion is required.

## 1. Statement

Define $D(w)$ by linear interpolation of $j^2$ at integer arguments and put
$$
   L_a(w)=3D(w)-(2a+1)w,\qquad
   k=\lfloor(2a+1)/3\rfloor,\qquad
   w_*=\frac{3k(k+1)}{6k+2-2a}.
$$
The following hold.

1. For **each** of the two large parts,
$$
             Q_Z^\circ/n,\ Q_Y^\circ/n \ \ge\ (L_a(w))_+.          \tag{1}
$$
In particular either zero count implies $w\le w_*$.
2. There is an absolute $C$ such that for every $a\ge1$ there is $n_a\le\exp(Ca)$ with a table at $n=n_a$, $w=w_*$ and **no four cells on at most seven vertices**. The same holds for any multiple of $n_a$. For arbitrary $n$ one can keep at least $w_*(n-n_a)$ cells without a configuration.
3. At each rational $w\in[0,a]$, for all multiples of a suitable size, (1) is simultaneously sharp on both large parts with $Q_X^\circ=0$. Thus the linear interpolation in (1) is sharp even when imposing the whole third test. This is a result about the ordered box statistics, not an optimal unlabelled supersaturation count with Pasches allowed.

Explicitly,
$$
\begin{array}{c|c}
 a & w_*\\\hline
 3h   &2h+h/(3h+1)\\
 3h+1 &2h+1\\
 3h+2 &2h+1+(2h+1)/(3h+2).
\end{array}                                                       \tag{2}
$$
Consequently for $a\to\infty$ with $a\le c\log n$ for a sufficiently small absolute $c>0$, the largest configuration-free size is $(2/3+o(1))an$, with additive error $o(n)$ from $w_*n$. This domain matters. At $a=\Theta(n)$ and $a\le n$, [one shadow splits §3](one-shadow-splits.md) gives at most $(1/2+o(1))an$ even for $o(a^2 n)$ reciprocal crossings on just one large part. There is no positive-density counterexample to BES on comparable parts here.

## 2. A finite count with its losses

Regard $E$ as a simple bipartite graph between $Y$ and $Z$, with proper edge labels in $X$. Let $C_y,S_z$ be the sets of labels at its ends, and $d_y,d_z$ their sizes. At $z$, among its $d_z$ incident columns the sum of $|C_y\cap S_z|-1$ counts ordered partners for which the cross in column $y$ exists. Thus with $B_Z^\circ$ counting ordered pairs with neither cross,
$$
 2\sum_{y\sim z}(|C_y\cap S_z|-1)
       =d_z(d_z-1)+Q_Z^\circ(z)-B_Z^\circ(z).
$$
Define $U=\sum_{y\sim z}(a-|C_y\cup S_z|)$ over the entire graph and $\Delta_Y=\sum_y d_y^2-nD(w)$, and likewise $\Delta_Z$. Sum the equality to get
$$
  Q_Z^\circ=n L_a(w)+2\Delta_Y+\Delta_Z+2U+B_Z^\circ.             \tag{3}
$$
Both degree losses are nonnegative, as follows also by summing $(d_j-\lfloor w\rfloor)(d_j-\lfloor w\rfloor-1)$. Interchange $Y,Z$ for the other count. The last nonnegative root of $L_a$ is (2). In particular (3) gives the stability losses when near equality is nontrivial.

In a linear tripartite table, absence of the three box types suffices to forbid all four-sets on at most seven vertices. Three cells through a common vertex already span seven, and a fourth would need to meet them in all three coordinates. If it uses the common vertex it cannot also use another old vertex. If it avoids that vertex there is no available old vertex of its part. Thus the maximum degree in such a four-set is at most two. At least five vertices have degree two, and two parts have exactly two vertices each. Projection on these parts is a full rectangle with a repeated entry, necessarily on a diagonal.

## 3. States and ports

We first construct a labelled bipartite multigraph. Each vertex is a state with an active set $S\subseteq X$. It has one port of label $i$ for each $i\in S$, with a prescribed missing set $A_i\subseteq S\setminus\{i\}$. Use the same state multiset on both sides. A port at $S$ can be joined to a port at $C$ precisely when they have the same label $i$ and
$$
                        A_i(S)=X\setminus C,\qquad
                        A_i(C)=X\setminus S.                      \tag{4}
$$
Here $A_i$ is part of the state, not a function of its active set alone. In particular every edge has $S\cup C=X$. In the final simple graph, at the end with state $S$, the cross from port $i$ to $j$ is missing exactly for $j\in A_i(S)$. A tournament of missing directions on $S$ makes both the both-present and the both-absent counts zero there. A directed subgraph of a tournament keeps just the both-absent count zero.

For every allowed size $s$ use all $s$-sets of $X$ equally often. On each $S$ choose states so that the list of missing sets at a given $i$, restricted to any one size, is uniform on all subsets of that size in $S\setminus\{i\}$, with the size frequencies independent of $S,i$. Consequently for a fixed pair of sizes $(s,c)$ the number of ports of each type $(S,i,C)$ is constant on the feasible triples $|S|=s,|C|=c,S\cup C=X,i\in S\cap C$. Thus equal **total** port counts for $(s,c)$ and $(c,s)$ give (4) by arbitrary bijections between the corresponding lists. This includes $s=c$.

For a regular tournament on $2j+1$ vertices use its $j$ out-neighbours as missing sets. For a near-regular tournament on $2j$ vertices use all out-neighbours, half the vertices having $j$ and half $j-1$. Uniform multisets with these port frequencies are provided in §5. In particular the two sizes for a fixed vertex in the even case occur equally often.

* For $a=3h+1$ use just size $2h+1$, so every port needs the same size at the other end.
* For $a=3h$ use sizes $2h,2h+1$ in total numbers of states in ratio $(2h+1):h$. A small state has $h$ ports needing large states and $h$ needing small states. Every large port needs a small state.
* For $a=3h+2$ use sizes $2h+1,2h+2$ in ratio $(h+1):(2h+1)$. Every small port needs a large state. A large state has $h+1$ ports needing small states and $h+1$ needing large states.

The means are exactly (2). When two state sizes are used, multiply the two specified numbers by the product of the two initial multiset sizes (including the choices of active sets). This permits integral replication and preserves the exponential size bound.

## 4. A lift and the other densities

To remove parallel edges and all rectangles on $Y,Z$, index the labels by $0,\ldots,a-1$, put $b_i=i+2a i^2$ and let $l=8a^3+1$. Make $l$ copies of every vertex with indices modulo $l$. A base edge of label $i$ joins index $t$ at $Y$ to index $t+b_i$ at $Z$ for every $t$. All port sets are preserved. Distinct parallel edges have distinct labels, hence distinct shifts. A four-cycle would give
$$
                    b_i+b_k=b_j+b_d\pmod l
$$
for its four successive labels. Both sums are less than $l$, and reduction modulo $2a$ followed by subtraction shows equality of the ordinary sums and sums of squares of the two label pairs. Thus the two multisets agree, impossible since consecutive labels are distinct, including the last and first. This proves simplicity, $Q_X^\circ=0$ and absence of Pasches. The other counts are unchanged per state by (4). This finishes the construction in part 2 of §1, with disjoint copies on the two large parts and isolated vertices used for arbitrary $n$.

For each integer $s\ge\lceil(2a+1)/3\rceil$ through $a$ use just size $s$. Retain exactly $a-s$ out-neighbours of each vertex of a regular or near-regular tournament as its missing set. There are enough since $a-s\le\lfloor(s-1)/2\rfloor$. For this fixed-size existence assertion we may average the template over all permutations of its vertices. Every port requires a state of the same size, and there are no reciprocal misses. By (3) after lifting, both large-part counts attain (1). Disjoint copies on $Y,Z$ interpolate between successive such sizes and between $w_*$ and the first such integer. $L_a$ is affine on every interval used and nonnegative there. Below $w_*$ delete cells from a zero-count example to reach the desired rational mean after replication.

## 5. Exponential rather than factorial state size

Here is a recursive multiset of regular tournaments on any odd $s=2j+1$ in which each vertex separately has a uniform $j$-set of out-neighbours. A single vertex needs one tournament. Choose a uniform distinguished vertex $v$ and a uniform ordered partition of the others into two equal classes $P,Q$ of size $j$. For the edges between $P,Q$, fix enumerations of each by $\mathbb Z/j$ and direct $p$ to $q$ when $q-p$ belongs to a uniform subset of size $\lceil j/2\rceil$, independently of the internal choices. Thus for any fixed vertex in either class its opposite-class out-set is uniform at its prescribed size.

For odd $j$, take recursive regular tournaments on $P,Q$ using the same uniform list index for both. Let $v$ beat $P$ and lose to $Q$. Every vertex now has outdegree $j$. For each nondistinguished vertex the three pieces of its out-set, in its own class, across and at $v$, have conditionally uniform distributions at their fixed sizes and the first two are independent.

For even $j$ use the recursive list on $j+1$ vertices, deleting one fixed extra vertex in each class. Each resulting tournament has $j/2$ high vertices of outdegree $j/2$ and $j/2$ low vertices of outdegree $j/2-1$. The high set is precisely the set beaten by the deleted vertex, hence uniform. Choose the two high sets independently and, conditional on them, use the same uniform index inside their two lists. The list lengths agree by uniformity of the high set. Let $v$ beat all high vertices and lose to all low vertices, so every final outdegree is $j$. For any fixed vertex the internal out-set is uniform conditional on its high or low status, by the recursive property before deletion. It is independent of the across choice. The two independent high sets give the required symmetry for the out-set of $v$.

In both cases, averaging the uniform distinguished vertex and split makes the out-set of any fixed vertex invariant under every permutation of the other vertices. For a nondistinguished vertex the conditional law of its out-set is equivariant under relabelling the split because it uses only the uniform within-class and across-class subsets at that vertex. The statement only uses one-vertex marginals, even though the full tournament law need not be invariant. For the multiset length $T_s$ the construction gives
$$
 T_{2j+1}\le(2j+1)\binom{2j}{j}\binom{j}{\lceil j/2\rceil}
          2^j T_{j+1_{\{j\ {\rm even}\}}}.
$$
In the even case the two high sets and one common within-list index cost $\binom{j}{j/2}T_{j+1}$. In the odd case a single list index suffices. Iteration gives $\log T_s=O(s)$. Deleting one fixed vertex from the next odd construction provides the required near-regular multiset at each even size, with the uniform size frequencies and conditional distributions used in §3. Choosing all active subsets and the polynomial lift factor still costs only $\exp(O(a))$ states.

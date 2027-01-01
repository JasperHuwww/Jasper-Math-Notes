# Three actual owners and all eight words in a free table

[PROOF, provisional hand proof] The only deterministic inputs are the directed walk estimate of [clean ladders](clean-ladders.md) and the elementary counting argument below. This strengthens the sparse example of [ladder sampling §3](ladder-sampling.md). The table has density tending to zero.

## 1. Statement

Fix $k>6$ and $0<\alpha<1/3-2/k$. There are partial Latin tables $T$ on three $n$-sets with $\Theta(n^{5/3})$ entries and **no four entries on seven or fewer vertices**, with the following property simultaneously for every fixed $\delta>0$ (for sufficiently large $n$ depending on $\delta$).

Every mark $E\subseteq T$ with $|E|\ge\delta |T|$ has $\Omega_\delta(n^2)$ distinct missing targets $(x,y,z)$ with three actual owners
$$
                     (a,y,z),\quad (x,b,z),\quad(x,y,c)\in E .
$$
For each of those targets, **all eight words** on $\{x,a\}\times\{y,b\}\times\{z,c\}$ have at least $n^\alpha$ proofs each by clean punctured ladders of length $4k-1$ using entries of $E$. Each uses the three vertices of its word and no others from the six. Their internal vertices can be required pairwise disjoint across the proofs for all eight words at this one target. No owner entry is used. In particular $k=7$ allows every fixed $\alpha<1/21$ at length 27.

One may additionally require $\Omega_\delta(n^{5/3})$ of the targets to have pairwise disjoint triples of owners, and $\Omega_\delta(n)$ to have pairwise disjoint six-point sets. Constants may depend on $k,\alpha$.

In the original table all three tip pairs $(a,b),(b,c),(c,a)$ are absent. Indeed an owner of such a pair would be a fourth entry on at most seven points. This example separates a purely local inference from [owner words §5](owner-words.md) from any inference also using positive density, higher multiplicities or other global hypotheses. In particular it does not contradict a density theorem.

## 2. A small description for many completions

Let $U=X\times Y\times Z$, $M=n^3$. For $B\subseteq U$, let $V(B)$ be the set of words with at least
$$
                       t=\lceil 100 k n^\alpha\rceil
$$
clean ladder completions from $B$, disjoint in vertices outside the word. Each completion uses all slots of the ladder other than the given word. When applying the definition to unrestricted sets, require the full array itself to be partial Latin. For each partial Latin mark $E$ there is $B\subseteq E$ with
$$
        |B|\le C_k\sqrt t\, n^{3/2+1/k}=o(n^{5/3}/\log n),
        \qquad E\setminus B\subseteq V(B).                         \tag{1}
$$
Run the greedy test, keeping an entry unless it already has the indicated $t$ completions. For each kept entry choose a maximal packing of fewer than $t$ earlier completions and forbid its internal vertices. There are fewer than $6kt$ prohibitions per entry. No clean ladder in the kept list avoids the list at its latest entry. This proves (1) by clean ladders (2). The number of possible sets $V(B)$ in (1) is at most $\exp(o(n^{5/3}))$ by the polynomial gap in the exponent. We do not enumerate arbitrary marks of the sample.

## 3. A uniform test on triples of owners

For any **fixed** $V\subseteq U$, use a simple three-uniform hypergraph on the vertex set $V$. Put an edge on a loose triangle of owners when its entire eight-corner product belongs to $V$. Denote this hypergraph by $\mathcal A_V$. A set of three owners determines the meeting point and the tips uniquely, since its three pairwise intersections give the meeting point. In particular the edge can be specified by six letters as in §1. It has the following estimates.

* Maximum one-vertex degree at most $3n^3$, maximum two-vertex degree at most $6n$. For the latter, two owners fix five of the six letters in any ordering.
* For every $C\subseteq V$ of size at least $\zeta M$, $\zeta>0$ fixed, the number of edges within $C$ is $\gg_\zeta n^6$ for large $n$. Count all eight corners in $C$ by three doublings, applying Cauchy when introducing each new coordinate copy to obtain at least $\zeta^8 n^6$ assignments with repetitions. Subtract at most $3n^5$ repeated-coordinate assignments. The remaining assignments give distinct edges, since each role of an owner is determined by the axis of its tip.

Sample $D\subseteq U$ independently with $p=c n^{-4/3}$, $c>0$ fixed. Put $s=pM$. For each fixed $\gamma>0$, with failure probability at most $\exp(-\Omega_{\gamma,c}(s))$, every $I\subseteq D\cap V$ with $|I|\ge\gamma s$ has
$$
                         e(\mathcal A_V[I])\gg_{\gamma,c} n^2.     \tag{2}
$$
We include a direct proof so the error budget for the family in §2 is explicit.

## 4. Proof of the uniform test

Fix $0<\gamma\le1$, put $\zeta=\gamma/8$ and let $B_0=n^{3/2}=\sqrt M$. Suppose $I\subseteq V$ violates the conclusion in the form $e(\mathcal A_V[I])<\lambda p^3 M^2$, with $\lambda>0$ small. The next procedure is deterministic at fixed $I$. Break all ties by a fixed order. Maintain a candidate set $C$, initially $V$, and a simple graph $G$ on $C$, initially empty. Use two lists $S,T$ of accepted vertices, initially empty. At all times degrees in $G$ are at most $B_0+6n$. Stop as soon as $|C|<\zeta M$.

**Graph step.** If the maximum graph degree is at least $B_0$, take a maximum-degree vertex $v$. If $v\in I$ and $|N_G(v)\cap I|\le \xi p B_0$, put $v$ in $T$ and remove it and all its current graph neighbors. Otherwise remove just $v$. Always restrict $G$ with $C$.

**Triple step.** Otherwise choose a vertex $v$ in $C$ maximizing the number of triples $\{v,u,w\}$ in $\mathcal A_V[C]$ with $uw$ not in $G$. This number is at least $\rho M$ for some $\rho=\rho(\zeta)>0$ for large $n$. Indeed the number of triples lost to existing graph edges is at most $6n M B_0=o(M^2)$, whereas the total is $\gg_\zeta M^2$. If $v\in I$ add it to $S$ and insert all these pairs $uw$ in $G$. In either case remove $v$. The degree increase is at most $6n$ by the two-vertex bound.

The final candidate set is determined by $S,T$ alone. The tests of acceptance can be replayed by membership of the current vertex in the corresponding list. No reason for a rejection needs to be recorded. Also $|T|\le M/B_0$ and $|S|\le C_\zeta B_0$. Indeed at most $M(B_0+6n)$ inserted graph edges are ever lost to vertex removals, and at most that many survive. Each accepted triple step inserts at least $\rho M$ new edges.

Except for $S,T$, the points of $I$ lost at accepted graph steps number at most $\xi p B_0 |T|\le \xi s$. A rejected graph vertex in $I$ has more than $\xi p B_0$ current neighbors in $I$. All graph edges ever inserted with endpoints in $I$ arise from triples contained in $I$, because insertion requires $v\in I$. Such a triple can insert at most one graph edge, since $v$ is immediately removed. Charging even twice per edge gives at most
$$
             2\lambda p^3 M^2/(\xi p B_0)
$$
rejected vertices in $I$. **This last estimate alone is too large** at this sampling rate. Use the following degree restriction in the triple step instead.

First remove from $I$ all vertices with degree in $\mathcal A_V[I]$ greater than $\sqrt\lambda p^2 M$. At most $3\sqrt\lambda s$ are removed. Run the entire procedure with the remaining set $I_0$ in place of $I$. This keeps the same bound on the two list sizes. Now the total number of graph edges inserted with both endpoints in $I_0$ is at most $|S|\sqrt\lambda p^2 M$, so rejected graph vertices in $I_0$ number at most
$$
                \frac{2|S|\sqrt\lambda p^2 M}{\xi p B_0}
                          \le 2 C_\zeta \sqrt\lambda s/\xi .
$$
Take $\xi=\gamma/8$ and then $\lambda$ small enough. If $|I|\ge\gamma s$, the final candidate set contains at least $\gamma s/2$ points of $I$ for large $n$, since $B_0=o(s)$. For any fixed output of the two lists a binomial tail bounds the probability it contains at least this many sampled points by $\exp(-\Omega_\gamma(s))$, as its size is below $\gamma M/8$. The number of list choices is $\exp(O_\gamma(B_0\log M))=\exp(o(s))$. This proves (2), since $p^3M^2=c^3n^2$.

## 5. Application

The union bound on the family from (1) makes (2) simultaneous. As in [ladder sampling §3](ladder-sampling.md), choose $c$ small and remove one entry from every pair conflict and every four-set on at most seven points, retaining at least $s/4$ entries with positive probability. Apply (2) with $I=E\setminus B$, $\gamma=\delta/8$. The three owners at each counted triangle belong to $E$. Its meeting point is missing from $T$ by pair uniqueness. The eight words all belong to $V(B)$, including the three actual owners. At a fixed triangle choose $\lceil n^\alpha\rceil$ proofs per word successively, avoiding the other vertices of the six and all previous internal vertices. Each forbidden vertex off the current word kills at most one of the $t$ candidates. At most $3+8(6k-3)\lceil n^\alpha\rceil<t$ prohibitions are needed for large $n$. Any two distinct entries of the clean full ladder meet in at most one vertex. Consequently no proof uses any entry meeting the six in two vertices.

For simultaneous fixed fractions, take the conclusions for $\delta=1/j$ for a slowly diverging initial segment of the positive integers. All failure probabilities still sum to $o(1)$ by diagonal selection. The asserted counts of disjoint subfamilies are justified below.

## 6. Loads

Before deletion, with high probability every vertex has degree $O(n^{2/3})$ by a binomial tail. Also, simultaneously for every possible owner $(a,y,z)$, only $O(n^{1/3})$ letters $x\ne a$ admit both a sampled $(x,b,z)$ and a sampled $(x,y,c)$ with $b\ne y$, $c\ne z$. These two searches use disjoint entries and have probability at most $np$ each. The tests are independent over $x$. A binomial upper tail at a sufficiently large multiple of $n(np)^2=c^2 n^{1/3}$ permits a union bound over all owners and all three rotations. In the retained partial Latin table each such $x$ gives at most one triangle at that owner, by uniqueness. Thus each entry is used as owner in $O(n^{1/3})$ counted triangles. Each vertex of a six-set lies on an owner and hence has total load $O(n)$. Greedy deletion proves both disjointness conclusions. The first estimate also shows that the total number of loose triangles in the retained table is $O(n^2)$, so (2) attains the order available there.

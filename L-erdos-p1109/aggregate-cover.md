# The exact number of shared expectations needed to force band legality

Local research draft, 2026-12-27. Unreviewed. This answers a question left by [the signed obstruction](aggregate-signed.md), §5, in a smaller size range. We count arbitrary real expectations of the whole signed prime-square relation array, allowing a nonlinear statistic before expectation. The lower bound uses actual integers, uniform vertex marginals, and one common marked seed. The proof also gives an exact decision criterion for a given linear system of violation rates. [Theorem C+](aggregate-sieve.md) increases the population cutoff by a factor of order $\log N/\log\log N$.

## 1. Two thresholds

Use the list-local relaxation of [paths §7](joint-lift-paths.md). Thus $W$ consists of squarefree $i\in[1,N]$ congruent to $1\bmod4$, $L=\log N$, $l=\log L$, $k\ge3$ is fixed, $y=L^k$, and the lists are all sets $S$ of odd primes through $y$ with $\prod_{p\in S}p^2\le N^{1-\epsilon}$, for fixed $0<\epsilon<1$. Every list may use its own random population $A_S$ of exactly $M$ integers in $W$, agreeing with a common orientation $u$ on $S$. We retain the joint singleton laws with orientation sublists. Put
$$
 P=\{p:y/l^2<p\le y\},\quad m=|P|,\qquad
 H=\sum_{p\in P}{1\over p^2-1},\qquad
 q=\min\{|J|:J\text{ is a family of lists and } P\subseteq\bigcup_{S\in J} S\}.
$$
Write **clean** for a population with no distinct pair summing to zero modulo $p^2$ for any $p\in P$. No assertion about prime squares outside $P$ is part of this term.

For a population $A$, take a uniformly random ordering of its $M$ vertices. Form the array $\mathcal R(A)$ of
$$
 [i_a\equiv i_b\bmod p^2],\qquad [i_a\equiv-i_b\bmod p^2],
 \quad 1\le a<b\le M,\quad p\in P .
$$
A scalar statistic is any real function of this entire array, averaged over the ordering. It can distinguish the primes, incidences, and all multiplicities. It cannot inspect the numerical values of the vertices, the ordering by size, the orientation, or a list identifier. Require its expectation to be shared across the lists. The shared value is free. We can even require expectations conditional on $u_S$ to be common constants. The following thresholds are the same with either requirement.

**Theorem C.** For sufficiently large $N$ and
$$
 3\le M\le 1/(1000H), \tag{1}
$$
the least number of shared scalar expectations that can force

1. **at least one** list to have an almost surely clean population is $q-1$,
2. **every** list to have an almost surely clean population is $q$.

In the first lower bound, given any $d<q-1$ statistics, the populations can be chosen so that **every sample in every list has a conflict**. Consequently the weaker property of forcing even positive probability of cleanliness on some list has the same threshold $q-1$. In the second lower bound, for $d<q$ some list can have a conflict almost surely. All lower bounds hold with the same orientation and seed law fixed in advance, with a common seed in every population and every vertex marginal equal to $M/|W|$. In both upper bounds linear measurements suffice, and the implications hold at every $M\ge2$.

The maximum order of (1) is at least a constant times $y/l$, using $H\ll l/y$ by dyadic subdivision and $\pi(t)\ll t/\log t$. With $a=(1-\epsilon)L/(2k l)$, every subset of $P$ of size at most $\lfloor a\rfloor$ is listable, and a list contains at most $a(1+o(1))$ band primes since $\log p>k l-2\log l$. Hence $q=(1+o(1))m/a$. The elementary prime estimates give $m\asymp y/l$ and $q\asymp L^{k-1}$. In particular the threshold grows much faster than the number of statistics treated by [Theorem H](aggregate-helly.md), at the price of a smaller population range and a restriction on the inputs to each statistic.

## 2. A finite selection lemma with prescribed quotas

Partition the vertices of a finite simple graph into nonempty classes $V_a$ of sizes $n_a$. Let $k_a\ge1$ be integral quotas with $\sum k_a=M$, let $D$ be one plus the maximum degree, and assume
$$
 4 MD\le\min_a n_a . \tag{2}
$$
Then there is a law on independent sets of exactly $k_a$ vertices per class, with inclusion probabilities exactly $k_a/n_a$ in that class.

It suffices by convex separation to show that for every system of real vertex weights $w_i$ an admissible set has weight at least $\sum_a(k_a/n_a)\sum_{i\in V_a}w_i$. In each class subtract its $(MD+1)$st largest weight from every weight. This does not change the required comparison. At least $MD+1$ entries per class are now nonnegative, and at most $MD$ are strictly positive. Denote the shifted weights by $z_i$.

Greedily take the maximum positive weight still available in a class with remaining quota, deleting its closed neighbourhood and ignoring a class once its quota is filled. Stop when no positive eligible choice remains. Complete any deficient class using still available nonnegative vertices. At most $MD$ vertices are deleted in total, so completion succeeds. Write $Z$ for the sum of the positive selected weights.

Charge each positive vertex deleted while its class is eligible, including the selected vertex, to the selection deleting it. At that step its weight is at most the selected weight. Its multiplier $k_a/n_a$ is at most $M/\min n_a$. Thus the total weighted charge is at most $MDZ/\min n_a\le Z/4$. Every remaining positive vertex must have had its class filled during the positive stage. At all $k_a$ selections of that class it was available, so its weight is at most their average. There are at most $MD$ such vertices in the class. After multiplying by $k_a/n_a$ and summing, this second charge is at most $Z/4$. Negative weights can only decrease the shifted target. The set chosen has shifted weight at least $Z$ and proves the comparison. $\square$

## 3. Realizing a conflict at exactly one chosen prime

Fix $S,u_S$, and write $V$ for the agreeing vertices in $W$, $n=|V|$. Define the zero array $R_0$ by having neither relation at every pair and prime. For $p\in P$ define $R_p$ by splitting the $M$ positions into two nonempty parts of sizes
$$ h=\lfloor M/3\rfloor,\qquad M-h . $$
At $p$, positions in the same part agree, and positions in different parts are opposite. At every other prime of $P$ there are no relations. We regard arrays up to a common permutation of their positions. We prove that **each** of $R_0$ and $R_p$ for $p\in P\setminus S$ can be realized separately with exact uniform inclusion probabilities $M/n$ on $V$.

For any $q'\in P$ and any nonzero residue modulo $(q')^2$, its proportion in $V$ is zero if disallowed and otherwise at most $(2+o(1))/((q')^2-1)$. The same estimate holds in any slice of $V$ with a specified nonzero allowed label at a different band prime. At an unlisted prime, the proportions are $(1+o(1))/((q')^2-1)$ for every nonzero label. All estimates are uniform by [aggregate divisors §2.1 and §6.1](aggregate-divisors.md), using at most two specified primes, including specifications of listed primes. In particular every nonempty slice here has size $N^{1-o(1)}$.

To realize $R_0$, join two vertices in $V$ when either fine relation holds at some band prime. The closed neighbourhood size is at most $1+(4+o(1))n H$. Condition (2) follows from (1), and the one-class lemma gives the desired population. This is feasible even on the empty list.

To realize $R_p$, partition $V$ into cells indexed by the unordered pairs of opposite nonzero residues at $p^2$. Choose a cell with probability proportional to size. Write its two sides as $V_+,V_-$, of sizes $n_+,n_-$, each $(1/2+o(1))$ times the cell size $n_C$. Insert edges only for either relation at a prime of $P\setminus\{p\}$. By the slice estimate the maximum closed neighbourhood in the cell has size at most $1+(4+o(1))n_C H$. Again (2) holds. Choose the quota of $V_+$ to be either $h$ or $M-h$ with mean $Mn_+/n_C$, using the complementary quota on $V_-$. This is possible uniformly because $h/M\le1/3$ and both sides are asymptotically balanced. Apply §2 for either quota choice. Every cell vertex has inclusion probability $M/n_C$ after mixing the two choices, hence $M/n$ in the full experiment. The unordered partition sizes always give exactly $R_p$. The restriction $M\ge3$ permits this asymmetry even when the sides have slightly different cardinalities.

Finally, any desired mixture of these laws preserves the same marginals. Use a uniform seed $I\in W$ with its required bits pinned and all others fair as in [paths §7](joint-lift-paths.md). Given $u_S$ the seed is uniform in $V$. Mark a uniform member of the local population, then condition on the mark being $I$. On averaging over $I$ given $u_S$, this recovers the local law exactly and gives all the singleton overlap identities. In particular a list-specific mixture with coefficients independent of $u_S$ gives constant conditional expectations. We can use the same $(I,u)$ for every list.

## 4. Sharpness via convex intersection

For the given $d$ statistics let $c_p\in\mathbb R^d$ be the vector of their values averaged over permutations on $R_p$, minus the corresponding vector for $R_0$. For every list form
$$ C_S=\operatorname{conv}\{c_p:p\in P\setminus S\}. $$
Each is nonempty for large $N$. If $d<q-1$, every $d+1$ lists miss a common prime and hence their convex hulls share a point. By the finite Helly argument in [Theorem H §3](aggregate-helly.md), all the $C_S$ intersect. Realize any common point by the corresponding mixtures of $R_p$ in §3, using **no** $R_0$. This gives the first lower bound.

Suppose now that $d<q$. If $0$ belongs to the convex hull of all $c_p$, use a realizing mixture on the empty list and $R_0$ on all other lists. This gives the second lower bound. Otherwise there is a linear functional $f$ with $f(c_p)>0$ for every $p$, by strict separation from zero. Normalize the points to $c_p/f(c_p)$, lying in an affine space of dimension at most $d-1$. Any $d$ lists miss a common prime, so the normalized convex hulls have a common point $z$. If a list represents $z$ with convex weights $\lambda_p$, use weights $\lambda_p t/f(c_p)$ on $R_p$, with $t=\min_{p\in P} f(c_p)>0$, and put the rest on $R_0$. This gives the same displacement $tz$ on every list, with strictly positive probability of conflict on each. On a list maximizing $\sum_p\lambda_p/f(c_p)$ we can make that probability one by taking the common $t$ to be the reciprocal of this maximum instead. These arguments also cover a statistic that is constant across the arrays.

For the upper bounds, take a minimum cover by lists $S_1,\ldots,S_q$ and partition $P$ into nonempty groups $B_i\subseteq S_i$, assigning each prime to a covering list. Every list has at least one private prime by minimality. Let
$$
 o_p(A)=\Pr_{a\ne b\in A}(p^2\mid a+b),\qquad
 X_i(A)=\sum_{p\in B_i} o_p(A).
$$
Here the ordered pair is uniformly sampled. Sharing all $q$ expectations of the $X_i$ forces each to be zero since $X_i(A_{S_i})=0$. Thus every population is clean almost surely. With $q-1$ expectations of $X_i-X_1$ for $i>1$, their common values are nonnegative on $S_1$ and nonpositive on $S_i$. They must vanish. On each covering list $S_i$ all $X_j$ now have the same expectation as $X_i$, namely zero, so every covering list is clean almost surely. This argument uses no joint list containing both groups. [AggregateCover.lean](AggregateCover.lean) checks the finite implications for the expectations once nonnegativity, the diagonal zeros and the sharing identities are given. It completes the arithmetic-free part of the upper bounds. $\square$

## 5. Exact criterion for a given system of opposition rates

For $d$ linear measurements of $(o_p)_{p\in P}$ let $a_p\in\mathbb R^d$ be the columns of the measurement matrix. Define
$$
 \mathcal K_S=\left\{\sum_{p\in P\setminus S}x_p a_p:x_p\ge0\right\},
 \qquad \mathcal K=\bigcap_S\mathcal K_S.
$$
In the range (1), a **specified** list $D$ is forced clean almost surely if and only if
$$
 \mathcal K=\{0\}
 \quad\text{and}\quad
 0\notin\operatorname{conv}\{a_p:p\in P\setminus D\}. \tag{3}
$$
Indeed, the common vector of expected measurements lies in $\mathcal K$. Under (3) the nonnegative rates on $D$ can represent zero only if they all vanish. Conversely, every $R_p$ in §3 gives exactly the same nonzero rate
$$ \rho={2h(M-h)\over M(M-1)} $$
at its sole active prime, with all other rates zero. A nonzero vector in $\mathcal K$ has nonnegative representations on all the lists. Multiply these by the same sufficiently small positive scalar so that their sums are at most $\rho$. The mixtures of §3 with $R_0$ as filler realize these scaled rates exactly, with a conflict of positive probability on every list. If the second condition fails, realize the zero combination on $D$ by a mixture of the corresponding $R_p$ and use $R_0$ elsewhere. This proves necessity. It also shows that if no individual list is forced clean then one can make every list have positive conflict probability simultaneously, using a zero combination on each when $\mathcal K=\{0\}$.

More strongly, for the linear system there is a solution with conflicts almost surely in **every** list whenever the unnormalized hulls $\operatorname{conv}\{a_p:p\notin S,\ p\in P\}$ have a common point, by §3. We do not claim this last sufficient condition is necessary for arbitrary rates.

## 6. Scope and extensions

The necessity in (3) uses realizability at small $M$. Its sufficiency and the upper bounds in §4 hold at arbitrary sizes. The abstract cone argument alone would not have proved the lower bounds for actual integers. The construction imposes no specified values of the shared expectations. Prescribing zero for a total of nonnegative violations can immediately impose cleanliness.

The same selection argument allows any subband $P_0\subseteq P$ in place of $P$, using its own $H$ and covering number, provided $q\ge2$. For example, on $(y/2,y]$ the range reaches $M\gg y\log y$ at the upper end.

If the statistics can also read equalities and oppositions modulo $p$ throughout the band, use the larger graph forbidding either coarse relation at the other primes. To give the same coarse pattern at the active prime for every selected cell, use only unit labels there. For this variant take the common seed uniform on $W'$ of [D2](aggregate-lifts.md), using its slice estimates with $1/(p-1)$ in the coarse bound. The two sides then have distinct opposite coarse residues. The same proof works with $H$ replaced by $\sum_{p\in P}1/(p-1)\ll\log l/l$. Marginals are equal on $W'$ and zero outside it. This variant does not assert equal marginals on all of $W$.

The open issue is how large $M$ can be when one insists on realizing these isolated-conflict distributions. Avoiding every other band prime, even without any consistency constraints, already needs a genuinely large clean subset after retaining just one side of the active prime. The near-linear sizes from [S1–S2](aggregate-signed.md) use a different regime of measurements and do not provide this input.


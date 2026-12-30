# Cross-list aggregates. A barrier for arbitrary low-dimensional statistics

Local research draft, 2026-12-27. Unreviewed. This continues [joint lift paths §§7–8](joint-lift-paths.md). The populations are required to be legal **on their lists only**. This distinction matters throughout. No upper or lower bound on the actual maximum squarefree-sum set is deduced.

## 1. The relaxation and the result

Let $W$ be the squarefree integers $1\le i\le N$, $i\equiv1\bmod4$, and $w=|W|\gg N$. Write $L=\log N$, $l=\log L$, and let $P$ consist of all odd primes up to $L^k$ for fixed $k>1$. An orientation $u$ chooses one residue of every pair $\{\pm a\}$ of nonzero residues modulo $p^2$ for every $p\in P$. All labels of $W$ are nonzero. Call a subset legal on $S\subset P$ if each selected vertex agrees with $u$ at every $p\in S$. In particular no pair sum is zero modulo a listed prime square.

Fix a family of lists $\mathcal S\subseteq 2^P$, and arbitrary real statistics $F_1,\ldots,F_d$ of an $M$-element subset and the **whole** orientation. For example take
$$
 F_b(A,u)=\sum_{i\ne j\in A} K_b(i,j,u)
$$
with any real kernels, of either sign. Require the following.

1. One common law of the whole orientation $u$. For each $S$ a random $M$-element subset $A_S$ of $W$ legal on $S$.
2. For every $i$ and $T\subseteq S$, the joint law of $([i\in A_S],u_T)$ depends only on $i,T$. In particular every singleton marginal is shared.
3. For each $b$ the expectation $\mathbb E F_b(A_S,u)$ is the same across all lists.

Every genuine size-$M$ population legal at all primes induces a feasible point by using the same population throughout. The shared values in (3) are variables. Requiring a statistic to equal a prescribed value, such as a known zero, is stronger. This theorem concerns agreement of expectations. For instance, sharing the full distribution of one injectively encoded statistic could encode the entire population.

**Theorem H.** Suppose every union of at most $d+1$ lists has size at most $D$, where for some fixed $\delta>0$,
$$
 D\le(1/2-\delta)\log_2 N .
$$
For all sufficiently large $N$ and every $1\le M\le\lfloor w 2^{-D}/2\rfloor$, the relaxation is feasible for **every** such choice of statistics. All vertex marginals can equal $M/w$, with a common marked vertex in every population. The common orientation and mark law can be fixed before the statistics are chosen.

For lists with $\prod_{p\in S}p^2\le N^{1-\epsilon}$, $0<\epsilon<1$, their maximum cardinality $r$ satisfies $r\le((1-\epsilon)/2+o(1))L/l$ by $r!\le \prod_{p\in S}p$. Thus **any $d=o(l)$ global scalar expectations** allow $M=N^{1-o(1)}$. If $d\sim c l$ with $c(1-\epsilon)\log 2<1$, they allow at least $N^{1-c(1-\epsilon)(\log 2)/2-o(1)}$. This includes dense signed combinations over overlapping square divisors of $i+j$, even when the weights depend on the full orientation. A test that must agree only within a specified subfamily can be counted as one global statistic if its formula is common within that subfamily. We may impose the same formula everywhere to prove a lower bound. Joint expectations with extra orientation events must be counted separately.

## 2. A simultaneous balance lemma beyond the length of one CRT period

For each $p$ there exist two opposite orientations of **all** its pairs, indexed by a sign. Let $b_p(i)$ denote the unique sign selecting $i$. They can be chosen so that for every $T\subseteq P$ of size at most $D$, and every sign pattern $\sigma\in\{\pm1\}^T$,
$$
 \#\{i\in W:b_p(i)=\sigma_p\ (p\in T)\}
       =(1+o(1))w 2^{-|T|} . \tag{1}
$$
This remains uniform even for lists whose combined modulus is much larger than $N$.

Choose the first orientation independently fairly at every prime and pair and the second as its complement. For $U\ne\varnothing$ write $q_U=\prod_{p\in U}p$ and
$$ B_U=w^{-1}\sum_{i\in W}\prod_{p\in U} b_p(i). $$
Extend each $b_p$ by zero on the zero residue. Its sum modulo $p^2$ is zero by antisymmetry.

If $q_U^2\le N^{1/2}$ then $|B_U|\ll N^{-1/4}$ deterministically. Expand the squarefree indicator as $\sum_{a^2\mid i}\mu(a)$. Terms sharing a prime with $q_U$ vanish, as do terms with $2\mid a$. Otherwise the progression of multiples of $a^2$ congruent to 1 modulo 4 has step $4a^2$, invertible modulo $q_U^2$, and each complete period sums to zero. The unnormalized sum is bounded by
$$
 O\left(\sum_{a\le\sqrt N}\min(q_U^2,N/a^2)\right)\ll\sqrt N q_U .
$$

For other $U$ use a high moment. For any positive integer $h$ and subset $V\subseteq U$ with $q_V^2\le N$,
$$
 \mathbb E |B_U|^{2h}
 \ \le\ \exp\big(O(h+|V|h\log(2h))\big)\,(q_V^2)^{-h}. \tag{2}
$$
In the expansion a tuple of $2h$ vertices vanishes in expectation unless every pair label at each prime has even multiplicity. For each $p\in V$ pair the positions into $h$ pairs and prescribe equality or opposition in each pair modulo $p^2$. There are at most $(2h)^{h}2^h$ choices per prime. Order the positions from 1 to $2h$. At position $j$ the pairs joining it to earlier positions prescribe one residue class modulo $m_j$, the product of those prime squares. We have $m_j\le N$ and $\prod_j m_j=(q_V^2)^h$. Thus at most $\prod_j(2N/m_j)$ tuples occur for fixed choices. This counts repeated integers as well. Divide by $w^{2h}$ and use absolute values, giving (2).

Choose $h=\lceil C l\rceil$ with $C$ sufficiently large depending on $k,\delta$. The condition $q_V^2\le N$ implies $|V|=O(L/l)$ by the factorial bound. The exponential factor in (2) is therefore $N^{o(h)}$ uniformly. For $N^{1/2}<q_U^2\le N$ use $V=U$. For $q_U^2>N$ greedily take $V\subset U$ with $N/L^{2k}< q_V^2\le N$, stopping just before the product would cross $N$. With positive probability, simultaneously for $|U|\le D$,
$$
 \begin{array}{ll}
 |B_U|\le N^{-1/8} & (N^{1/2}<q_U^2\le N),\\
 |B_U|\le N^{-1/2+\delta/2} & (q_U^2>N).
 \end{array} \tag{3}
$$
Indeed the individual failure probabilities are $\le N^{-\min(1/4,\delta)h+o(h)}$, and the number of sets tested is at most $(1+|P|)^{D+1}=\exp(O_k(Ll))$.

Fix a successful choice. In the Walsh expansion of the relative error in (1), the terms are $\pm B_U$ for nonempty $U\subseteq T$. The number of terms with $q_U^2\le N$ is $N^{o(1)}$, since $|U|=O(L/l)$ and $\sum_{j\le C'L/l}\binom{D}{j}=N^{o(1)}$ for $D=O(L)$. The rest cost at most $2^D N^{-1/2+\delta/2}\le N^{-\delta/2}$. The small-modulus argument and (3) prove (1). $\square$

## 3. Patching the laws by convexity

Choose $I$ uniformly from $W$ and let $u$ be the full orientation with signs $(b_p(I))_{p\in P}$. Conditional on $u_T$, the seed $I$ is uniform among the vertices in its cell in (1). For $|T|\le D$ this cell has at least $M$ vertices. Fill a population $A$ by adjoining to $I$ a uniformly chosen $(M-1)$-subset of the rest of that cell, using no other information about $u$. Conditional on $u_T$, $A$ is a uniform $M$-subset of the cell. For every $S\subseteq T$,
$$
 \Pr(i\in A\mid u_S)=M\Pr(I=i\mid u_S). \tag{4}
$$
This follows first at $S=T$ by uniformity and then by averaging.

For each list $S$ let $C_S\subseteq\mathbb R^d$ be the attainable expectation vectors of the statistics with the fixed joint law of $(I,u)$, requiring $I\in A$, legality on $S$, the exact size and (4) for $S$. It is a compact convex set by finite mixtures. Any at most $d+1$ of the $C_S$ intersect. Take their union of primes for $T$ in the preceding construction and use the same population for all of them. Formula (4) holds in every one of the chosen lists.

For completeness, if there were a minimal empty intersection of $n>d+1$ sets, choose $v_j$ in every member except the $j$th. Affine dependence yields disjoint nonempty positive and negative index sets giving two convex combinations of the $v_j$ with the same value. For each $j$ at least one combination avoids it and hence lies in $C_j$. This contradicts emptiness. Thus all $C_S$ have a common vector. Sample their realizing populations conditionally on the shared $(I,u)$, independently if desired. Equation (4) gives the singleton and sublist conditions. This proves Theorem H. $\square$

## 4. Limits

* It is essential that one scalar means one real **expectation**. A complete joint histogram conditioned on a large list may consume many dimensions. Neither the number of nonzero coefficients nor the complexity of computing them appears in the argument.
* The chosen orientation law uses two opposite choices per prime, so the orientation bits within a prime are highly dependent. A genuine integral set can also induce an arbitrary orientation law by taking mixtures. The relaxation here does not stipulate a fair product law.
* Helly patching uses a separate population for each list. If all the pair marginals were shared then genuine tested-prime legality would follow as in [paths §7](joint-lift-paths.md).
* In particular trying a handful of signed scalar sums, even with very large weights or ad hoc arithmetic kernels, cannot settle the list problem at the desired size scale by agreement alone. Larger families of aggregate constraints are analyzed separately.


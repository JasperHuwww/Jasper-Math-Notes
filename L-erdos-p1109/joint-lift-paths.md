# Conditional balance and paths on the actual prime-square labels

Local research draft, 2026-12-27. This complements [the two-shift test](joint-character-patterns.md). There is **no** pattern assumption in this note. We prove a necessary condition on actual large sets and on any integral model of their joint selections. It does not improve the unrestricted upper bound for Erdős #1109.

## 1. Statement

Let $L=\log N$, $l=\log L$, $k\ge3$ fixed and $P$ the odd primes in $(L^k/l^2,L^k]$. Fix $0<a<1$, $0<\theta\le1$ with
$$
\beta=k-1-{2k(1-\theta)\over 1-a}>0 .
$$
Let $A\subseteq[1,N]$ have size $M\ge N^\theta$. Choose an ordered list of $r$ distinct primes $p_1,\ldots,p_r$ uniformly from $P$ with
$$
r\le {a L\over2k l},\qquad r\le L^{\beta-\epsilon}
$$
for some fixed $\epsilon>0$. Pick $i\in A$ uniformly and an independent uniform subset $B\subseteq\{1,\ldots,r\}$.

**Theorem P.** With probability $1-o(1)$ there is a path in $A$ starting at $i$, taking one step at each index in $B$ in the given order. At a step of index $j$ the current and next vertices $u,v$ satisfy
$$
v\equiv u\bmod p_h^2\quad(h\ne j),\qquad
v\equiv-u\not\equiv0\bmod p_j .
$$
If the pair sums of distinct elements of $A$ avoid the squares of the primes in $P$, then automatically $p_j^2\nmid u+v$. For the endpoint $i'$,
$$
\prod_{j\notin B}p_j^2\mid i-i',\qquad
p_j\parallel i+i'\quad(j\in B) \tag{1}
$$
under this assumption. For typical lists and starting vertices at least $(1-o(1))2^r$ different flip sets have paths, with **distinct endpoints**. This follows by Markov's inequality and by the opposite nonzero residues at an index in the symmetric difference. For instance $k=6$, $\theta=7/10$, $a=1/16$ give $\beta=1.16$, allowing the full first range of $r$.

A local law choosing at most one vertex in each component cannot supply these paths in a population of size $M$. The theorem also gives a quantitative target for a contradiction based on incompatibility of simultaneous lift choices. By (1), proving such incompatibility requires more than the coarse residues alone.

## 2. A conditional estimate by a high-degree polynomial

Fix an arbitrary modulus $Q\le N^a$. Partition $A$ into classes $A_c$ modulo $Q$, writing $M_c=|A_c|$. For any set of $m=L^{k+o(1)}$ primes from $P$ avoiding $Q$, write $\nu_{c,p}$ for the law of $i\bmod p$ for uniform $i\in A_c$, and $U_p$ for the uniform law. Ignore empty classes. Uniformly in the partition modulus we claim
$$
\sum_c{M_c\over M}\,\mathbb E_p
 \sum_{v\bmod p}{(\nu_{c,p}(v)-U_p(v))^2\over \nu_{c,p}(v)+U_p(v)}
 \le L^{-\beta+o(1)}. \tag{2}
$$

For one fixed class put $D$ equal to the prime average on the left before weighting. Take
$$
g_p(v)={\nu_{c,p}(v)-U_p(v)\over \nu_{c,p}(v)+U_p(v)},\qquad
h_p(v)=g_p(v)-\mathbb E_{U_p}g_p.
$$
These are functions chosen using **all** selected vertices of this class. Then $|h_p|\le2$, $\mathbb E_{U_p}h_p=0$, $\mathbb E_p\mathbb E_{U_p}h_p^2\le D$ and $\mathbb E_p\mathbb E_{\nu_{c,p}} h_p=D$. Define
$$
R(n)={1\over m}\sum_p h_p(c+Q n\bmod p),\qquad
s=\lfloor(1-a)L/(2kl)\rfloor .
$$
The polynomial $R^{2s}$ is a nonnegative test, with its coefficients recomputed for the chosen population. If $I_c$ is the interval of $n$ corresponding to $1\le c+Qn\le N$, Jensen gives
$$
M_c D^{2s}\le\sum_{n\in I_c}|R(n)^s|^2
 \ll (N/Q)\log N\ \mathbb E_{\rm CRT} R^{2s}. \tag{3}
$$
For the last inequality, expand $R^s$ as a trigonometric polynomial. Every reduced frequency denominator divides a product of at most $s$ primes $\le L^k$, so it is $\le N^{(1-a)/2}$. The distinct frequencies have spacing at least $N^{a-1}$. The row-sum argument of [dense §4](dense-orientation.md) gives the displayed upper bound on the interval. The squared coefficient sum, **after combining repeated frequencies**, is the complete-period mean of $R^{2s}$. On that period the inputs are independent uniform since $(Q,p)=1$.

Under this product law,
$$
\|R\|_{2s}\ll \sqrt{sD/m}+s/m .
$$
Indeed the centred summands of $mR$ have total variance at most $mD$ and absolute value $\le2$. Taylor expansion gives $\mathbb E\exp(t mR)\le\exp(Ct^2 m D)$ for $|t|\le1/4$. The same holds for $-R$. Use $x^{2s}\le (2s)!t^{-2s}\exp(t|x|)$ with $t=\min(1/4,\sqrt{s/(mD)})$, treating $D=0$ separately. This proves the estimate.

Let $T_c=C(N\log N/(Q M_c))^{1/(2s)}\ge1$ for an absolute constant $C$. Then $D\le T_c(\sqrt{sD/m}+s/m)$ implies $D\ll T_c^2 s/m$. By concavity of $x^{1-1/s}$,
$$
\sum_c (M_c/M)D_c
 \ll {s\over m}\left({N\log N\over M}\right)^{1/s}
 \le L^{1-k+2k(1-\theta)/(1-a)+o(1)} .
$$
Here $D_c$ denotes the preceding $D$ in class $c$ and there are at most $Q$ nonempty classes. This proves (2). The bound retains the variance of the score. A direct bound by its maximum would lose a square root in the final error.

## 3. Simultaneous paths via positive contractions

For a fixed list let $Q_j=\prod_{h\ne j}p_h^2$. Condition on all other primes, so $Q_j\le N^a$ and $p_j$ is uniform among the remaining primes. Use the real Euclidean space indexed by $A$, and $e=M^{-1/2}\mathbf1$. Within each $Q_j$-class split the vertices into parts $V_v$ by their residue $v\bmod p_j$. For $v\ne0$ and both $V_v,V_{-v}$ nonempty, define $T_j$ to exchange their normalized constant vectors. Set it to zero on the remaining orthogonal space. Equivalently its entries between opposite parts are $1/\sqrt{|V_v|\,|V_{-v}|}$ and all others zero. Hence $T_j$ is entrywise nonnegative, symmetric and contractive. Its support is exactly the allowed steps.

For probability laws let $H^2(\nu,U)=\sum_v(\sqrt{\nu(v)}-\sqrt{U(v)})^2$. It is bounded above by the inner divergence in (2), and
$$
1-\sum_{v\ne0}\sqrt{\nu(v)\nu(-v)}
 =\nu(0)+\tfrac12 H^2(\nu,\nu^-)
 \le 2/p+4 H^2(\nu,U_p),
$$
by the triangle inequality and $\nu(0)\le2/p+2H^2(\nu,U_p)$. Sum over classes and use (2), obtaining
$$
\mathbb E_{\rm list}(1-\langle e,T_j e\rangle)
 \ll L^{-\beta+o(1)}+ l^2/L^k .
$$
The sum of these expectations over $j\le r$ is $o(1)$.

It is important that the $T_j$ need not commute. Put $P_j=(I+T_j)/2$, so $0\preceq P_j\preceq I$. For $w_0=e$, $w_j=P_j w_{j-1}$ we have
$$
\begin{aligned}
b=1-\langle e,w_r\rangle
&=\sum_j\langle e,(I-P_j)w_{j-1}\rangle\\
&\le \left(\sum_j\langle e,(I-P_j)e\rangle\right)^{1/2}
 \left(\sum_j\langle w_{j-1},(I-P_j)w_{j-1}\rangle\right)^{1/2}\\
&\le \left(\sum_j\langle e,(I-P_j)e\rangle\right)^{1/2}
 \sqrt{1-\|w_r\|^2}.
\end{aligned}
$$
The last step uses $I-P_j\preceq I-P_j^2$. Since $1-\|w_r\|^2\le2b$, we obtain $b\le2\sum_j\langle e,(I-P_j)e\rangle$.

Expand the ordered product $P_r\cdots P_1$ as the expectation over $B$ of $T_B$, the ordered product of the selected $T_j$. Thus $\mathbb E_{\rm list,B}\langle e,T_B e\rangle\ge1-o(1)$. By entrywise nonnegativity the nonzero columns of $T_B$ correspond exactly to starting vertices with a path. If their fraction is $f$, contractivity and Cauchy–Schwarz give $\langle e,T_B e\rangle\le\sqrt f$. Thus the mean missing fraction is $o(1)$, proving Theorem P. $\square$

## 4. What counting these paths does and does not give

For a uniformly selected subset the number of flips is $r/2+o(r)$ with high probability when $r\to\infty$. Let $r=\lfloor cL/l\rfloor$ be admissible for fixed $c>0$. For typical starting vertices there are at least
$$
 N^{(k-1)c-o(1)}
$$
different endpoints across **all** lists. Indeed ignore order, retaining the chosen set of primes with its flip subset. For a fixed $i$ there are $\gg\binom{|P|}r 2^r$ realizable choices for typical $i$, excluding the empty flip set. An endpoint $i'\ne i$ determines at most $N^{o(1)}$ such choices by the divisor bound for $(i-i')(i+i')$, since every prime divides one of the two factors, with its role distinguished by the nonzero flipped residue. This uses the integer structure of the labels. For a prime not flipped but dividing both endpoints modulo $p$ there is no ambiguity since a flip requires unit residues.

This gives a population test on a large family of exact joint congruences, but $(k-1)c\le a(k-1)/(2k)<1/2<\theta$. Counting endpoints alone is insufficient to contradict the assumed population. A future step would need to exploit additional incompatibility **between** endpoints, such as a forced square divisor of an endpoint sum at a prime outside the list. The argument does not generate a commuting cube of paths or a common selection of representatives for different orders.


## 5. Upper bound with arbitrary side information

Here is a restricted upper bound that uses (2) alone. For a common $Q\le N^a$, an allowed table at $p$ may depend arbitrarily on $i\bmod Q$ and $i\bmod p$. Within each $Q$-class it chooses one member of each nonzero pair modulo $p$ and handles zero arbitrarily. Tables need not be the same at different primes or even related by inversion in the $Q$-argument. They may be selected after looking at $A$. If for a fixed positive fraction of $P$ coprime to $Q$ the table can accept a fraction $\ge1/2+\eta$ of $A$ for fixed $\eta>0$, then
$$
 |A|\le N^{1-(1-a)(k-1)/(2k)+o(1)} . \tag{5}
$$
In fact the acceptance fraction in a class is at most $1/2+1/(2p)+\|\nu_{c,p}-U_p\|_{\rm TV}$. By Cauchy–Schwarz its excess over the first two terms is bounded by the square root of half the divergence of (2). Averaging over the classes and the indicated primes proves (5) by contradiction at every larger fixed exponent. For $Q=1$ the same conclusion holds with $a=0$ by decreasing $a$. For the numerical parameters in §1 the right exponent of (5) is $39/64$. For the original problem, such a prediction need not exist because the exact table can use the second digit modulo $p^2$. The full path condition in (1) retains this second digit at all the *other* primes.


## 6. A local construction showing the remaining difficulty

Fix one list and write $q=\prod_j p_j$. Keep all $n\le N$ whose residue at $p_j^2$ belongs to $\{1,\ldots,p_j\}$ for every $j$. For odd $p_j$, a sum of two such representatives is strictly between 0 and $p_j^2$. No listed prime square divides any pair sum. Every coarse residue occurs exactly once among these representatives. All $q$ joint choices occur, each at least $\lfloor N/q^2\rfloor$ times, and the set has size $\asymp N/q$. From any vertex with all coordinates units, flipping $v$ to $p_j-v$ at just the designated coordinate and keeping the other representatives fixed realizes every ordered path. Therefore a contradiction cannot follow from a single list and its own edges alone. This construction is made separately for each list, with no assertion about avoiding other prime squares.


## 7. A simultaneous obstruction with exact population sizes

The single-list example leaves open whether compatible singleton data across lists could already exclude large populations. Here is a stronger obstruction with common orientations. Let $W$ be all squarefree integers in $[1,N]$ congruent to 1 modulo 4. Use **all** odd primes through $y=L^k$, with bits for nonzero pairs modulo $p^2$. Fix $0<\epsilon<1$. Consider every list $S$ of these primes with
$$ q_S^2=\prod_{p\in S}p^2\le N^{1-\epsilon}. $$
This includes the empty list and, for all large $N$, every singleton list. For $\epsilon=1$ the only list is empty, while $\epsilon>1$ leaves no lists. A true set of cardinality $M$ with squarefree pair sums on $W$ would extend to the following relaxation.

* Use one common law of the **entire** orientation $u$. In each list use a separate law of an $M$-element subset $A_S\subset W$ jointly with $u$. The marginal law of $u$ must be exactly the common one.
* Every selected vertex of $A_S$ must agree with the orientation on all of $S$. Thus all prime-square exclusions on the list hold simultaneously for every selected pair. No other prime is imposed on this population.
* For every vertex $i$ and every sublist $T\subseteq S$, require the full joint law of $([i\in A_S],u_T)$ to depend only on $i,T$, including the shared singleton marginals at $T=\varnothing$.

**Theorem P+.** All these requirements can hold simultaneously with $M=N^{1-o(1)}$, equal vertex marginals $M/|W|$, and even a joint coupling of all the $A_S$ and $u$ with a common vertex in every population. The obstruction also holds if one includes the actual pair sums and all their exact divisibility and path consequences *within each tested list*. It imposes no consistency of the laws of selected **pairs** across different lists.

**Uniform availability.** For any assignment $u_S$, let $V_S(u_S)$ be its agreeing vertices in $W$, with size $n_S(u_S)$. For every fixed $\epsilon$,
$$ n_S(u_S)\gg N\,2^{-|S|} \tag{6}$$
uniformly. Indeed the allowed density before imposing squarefreeness at other primes is
$$d_S={1\over4}\,2^{-|S|}\prod_{p\in S}(1-1/p^2)\gg 2^{-|S|}.$$
There are $d_S N+O(q_S^2)$ candidates by complete periods. A prime $p\notin S$, $p>2$, removes at most $d_S N/p^2+O(q_S^2)$ by CRT, since each allowed class modulo $4q_S^2$ contributes at most $N/(4q_S^2p^2)+1$. Sum this through $p\le N^{\epsilon/3}$ and use $\sum_{n\ge3}1/n^2<1/2$. Larger primes remove $O(N^{1-\epsilon/3})$ by counting multiples of their squares in the whole interval. The errors are negligible since $|S|!\le q_S$ gives $|S|=o(L)$ uniformly. This proves (6).

**A common seed and a common orientation.** Choose any integer $1\le M\le\min_{S,u_S}n_S(u_S)$, so the upper end is $N^{1-o(1)}$. Choose $I$ uniformly from $W$. Pin its one required bit at each prime, taking every other bit independently fair. This common law is fixed before specifying a list. For every $S$, conditional on $u_S$, the seed $I$ is uniform on $V_S(u_S)$. Indeed the likelihood of $u_S$ given $I=i$ is the same constant times $[i\in V_S(u_S)]$, since exactly $|S|$ bits are pinned. Given $I,u$ fill $A_S$ by adjoining a uniform $(M-1)$-subset of $V_S(u_S)\setminus\{I\}$, independently over the lists. Conditional on $u_S$ alone the result is a uniform $M$-subset of $V_S(u_S)$.

For an arbitrary event $F$ of $u_T$, $T\subseteq S$,
$$
\Pr(i\in A_S,\ F)
 =\mathbb E\left[[F]\,{M[i\in V_S(u_S)]\over n_S(u_S)}\right]
 =M\Pr(I=i,\ F). \tag{7}
$$
This identity gives exact consistency on all overlaps and the desired marginals. Each assignment in each list has the stated population and exclusions. $\square$

**Where the construction breaks.** If the same selection law were required conditional on every orientation bit including those outside the list, the preceding singleton equality would no longer follow from (7). Another decisive strengthening would share **every** pair inclusion probability $\Pr(i,j\in A_S)$ across all lists. Each excluded pair has probability zero in a list containing a witnessing prime, hence probability zero in every list. By a finite union, every $A_S$ would then avoid all tested prime squares, even in the empty list. If the prime universe is enlarged to cover all odd prime squares up to $2N$ and the lists include all those singletons, this last observation recovers a genuine stable set on $W$. The availability argument (6) only covers the specified cutoff and list sizes. In particular P+ does not give a feasible point for [the whole-test polytope](lsplus-orientations.md), which demands global legality of every local assignment.

This shows why requiring a fixed population and sharing all one-vertex information on overlaps, even with arbitrarily many such lists, does not by itself control the objective. The unresolved intermediate problem is to impose fewer than the full set of pair equalities while still forcing a contradiction. A concrete family to try shares pair totals indexed by the square divisors of $i+j$, with the same pair tested through different conditioning lists. If the totals isolate the forbidden event for each prime separately then this already enforces full global legality, so proving a useful bound there would require a genuine new arithmetic estimate.


## 8. Exact consistency on an arbitrary sparse family of vertex tests

One can even prescribe in advance a large family of pairs to be checked exactly, at the cost of allowing nonuniform vertex marginals. This also covers higher-order tuples whose entire supports are monitored.

**Theorem P++.** Fix $\lambda\in(0,1]$. Let $G$ be any monitoring graph on $W$ with at most $N^{2-\lambda}$ edges. Strengthen §7 by requiring, for every clique $K$ of $G$ and $T\subseteq S$, that the joint law of $(([i\in A_S])_{i\in K},u_T)$ depend only on $K,T$. The relaxation still permits $M\ge N^{\lambda-o(1)}$. This includes any family of vertex subsets if the union of their internal pairs has the indicated size. The graph and sets may be arithmetic and may depend on $N$.

**Proof.** Write $n_*=\min_{S,u_S}n_S(u_S)=N^{1-o(1)}$. Remove vertices of $G$ with degree greater than $\Delta=\lceil 8N^{2-\lambda}/n_*\rceil$. By the degree sum this removes at most $n_*/4$ vertices. On the remainder construct an independent set $J$ by successively picking one vertex uniformly among those still available and then deleting its closed neighbourhood. Stop after
$$
R=\lfloor n_*/(4(\Delta+1))\rfloor=N^{\lambda-o(1)}
$$
picks. At every pick, every list and every assignment still have at least $n_*/2$ agreeing vertices available, by the two deletion budgets. The conditional probability of hitting any fixed agreeing set is therefore at least $\xi=n_*/(2N)$. If $Z$ is its hit count then
$$
\mathbb E e^{-Z}\le (1-\xi(1-e^{-1}))^R,\qquad
\Pr(Z<R\xi/2)\le e^{-(1/2-e^{-1})R\xi}.
$$
The first inequality follows by conditioning one step at a time. The number of all lists and assignments is at most $2^{O(y^3)}$ since at any prime one either omits it or chooses all of its pair signs. This counts unordered lists, which suffice for the agreeing sets. The union bound succeeds since $R\xi=N^{\lambda-o(1)}$. Fix one such $J$ meeting every agreeing set at least $R\xi/2$ times.

Run the common-seed experiment of §7 on $J$ with $M=\lfloor R\xi/2\rfloor$. The likelihood and conditioning argument is unchanged, with zero marginals outside $J$. Every clique has at most one vertex in $J$, so the joint law in question is determined exactly by (7) for that vertex and the common orientation law. This proves P++. $\square$

The result is an obstruction to fixed sparse monitors with **list-local** arithmetic legality. It does not cover adaptive monitors chosen from the realized population, nor does it oblige the marginals to remain equal on all of $W$. Checking all forbidden edges individually escapes this sparse regime and imposes true tested-prime legality, as explained in §7.


### 8.1. Preserving equal marginals for bounded degree

If $\Delta(G)\le N^{1-\lambda}$ in place of the edge count bound, one can retain **exactly equal marginals on all of $W$** in P++. Here are details, since conditioning a random independent set on successful coverage need not preserve its original marginals.

Use the same random greedy procedure with $\Delta=\lceil N^{1-\lambda}\rceil$, no preliminary deletions, and $R=\lfloor n_*/(8(\Delta+1))\rfloor$. Condition its law on successful coverage of all agreeing sets by at least $R\xi/2$ points. Write $w=|W|$ and $t_i$ for the resulting inclusion probability of $i$ in $J$. Uniformly $t_i\asymp R/w$. Indeed throughout the unconditioned process there are at least $7w/8$ choices. At each step the probability of hitting the closed neighbourhood of $i$ is at most $8(\Delta+1)/(7w)$, so $i$ remains available before any particular step with probability at least $6/7$. Its inclusion probability at that step is between $6/(7w)$ and $8/(7w)$. The events of choosing $i$ at different steps are disjoint, and the coverage failure probability is $\exp(-N^{\lambda-o(1)})$ or smaller, negligible relative to $R/w$.

Choose $I$ uniformly from $W$, then choose $J$ from the successful law conditional on containing $I$, and draw the common $u$ by pinning $I$ as before. By Bayes' formula the posterior law of $I$ given $J,u_S$ is
$$
\rho_i={ [i\in J\cap V_S(u_S)]/t_i \over
                  \sum_{j\in J\cap V_S(u_S)}1/t_j } .
$$
Thus $\max_i\rho_i\ll 1/(R\xi)$. Take $M=\lfloor cR\xi\rfloor$ with sufficiently small absolute $c>0$. The vector $(M\rho_i)$ is in the box $[0,1]^W$ with sum $M$. It is a convex combination of indicators of $M$-subsets supported on $J\cap V_S(u_S)$, since an extreme point cannot have two fractional coordinates by perturbation and cannot have exactly one by the integral sum.

For each $J,u_S$, take such a law of subsets and mark a uniform member. The mark has distribution $\rho$. Conditional on the already sampled $I,J,u$, draw $A_S$ from the subset law conditional on the mark being $I$, using only $I,J,u_S$ in this step. This realizes the desired law after averaging over $I$ given $J,u_S$, and all the populations contain the common seed. Consequently (7) again holds by averaging over $J$, with a uniform $I$ on all of $W$. Every monitored clique has at most one selected member under each outcome since $J$ is independent. Even after averaging over $J$, the probabilities of individual singleton patterns and the all-zero pattern determine the full clique law jointly with $u_T$. This proves the claimed strengthening.


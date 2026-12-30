# Almost full rank can still miss a large list-local population

Local research draft, 2026-12-27. Unreviewed. This continues [labelled tuples](aggregate-labelled.md) with arbitrary signed coefficients across prime supports, without a prescribed partition. The two main ingredients are a common resampling of vertex labels and a condition on the **row space** of the measurements. The latter is a weighted form of the usual null-space condition for recovery after erasures. The estimates needed here are proved below.

## 1. Measurements and result

Use $L=\log N$, $l=\log L$, fixed $k\ge3$, $y=L^k$, $P=\{p:y/l^2<p\le y\}$, $m=|P|$ and $0<\epsilon<1$. Use every list $S$ of odd primes through $y$ with $\prod_{p\in S}p^2\le N^{1-\epsilon}$. Set $r=\max_S|S\cap P|$ and
$$
 1\le d\le {\epsilon L\over1000 k^2 l}.
$$
Fix $b\ge2$ constant. Use the same common orientation, unit support $W'$, list-local legality, exact population sizes and one-vertex overlap conditions as [D2](aggregate-lifts.md), §1. Given a population, sample one uniform ordered tuple of $b$ distinct vertices.

There are two versions of the measured alphabet.

* **Fine.** Record the labelled equalities and oppositions modulo $p^2$ among all positions. The generic pattern has no equalities or oppositions between distinct positions. For each nongeneric pattern $x$, let $Z_{p,x}$ be its indicator.
* **Both digits.** Record also the signed relations modulo $p$. Generic means no coarse pair repeated. For each nongeneric pattern $x$, let $Z_{p,x}$ be its indicator minus its probability $a_{p,x}$ on independent uniform unit draws modulo $p^2$. The centring is specific to the prime.

For every $1\le j\le d$, let $\mathcal V_j$ be a vector space of real weights on the $n_j=\binom mj$ supports $T\subseteq P$ of size $j$. For any word $w=(w_1,\ldots,w_j)$ of nongeneric patterns and any $v\in\mathcal V_j$, measure the expectation of
$$
 \sum_{T=\{p_1<\cdots<p_j\}} v_T \prod_{a=1}^j Z_{p_a,w_a} . \tag{1}
$$
This retains the **same labelled positions** at all primes. In the fine version with $b=2$ these are precisely signed combinations across products of indicators $[p^2\mid i\pm j']$ on an ordered pair $(i,j')$, without centring. Distinct signs can be used at different primes.

Let $\omega_T=\prod_{p\in T}p^{-2}$ and let $E(S,j)$ be the set of supports meeting $S$. Suppose that for some fixed $0\le\xi<1$, for every list $S$, every order $j$ and every $v\in\mathcal V_j$ we have
$$
 \sum_{T\in E(S,j)}\omega_T |v_T|
 \le \xi\sum_{T\notin E(S,j)}\omega_T |v_T|. \tag{2}
$$

**Theorem S1.** There are populations of exact common size
$$
 M\ge N^{1-o(1)}y^{-2d}
$$
such that conditional on $u_S$ all measurements (1) have common constant expectations, independent of $S,u_S$. These are shared unknown values. No prescribed zeros are imposed. The conclusion persists after multiplying by any common test of orientation bits on an overlapping sublist and taking expectations. The orientation law, seed and joint singleton laws are as in [labelled tuples](aggregate-labelled.md). The result holds for either alphabet. If simultaneous uncentred fine measurements and both-digit measurements are wanted, the weights after expanding in the chosen centred basis must be included in the tested spaces, at every resulting order.

**Theorem S2.** There exist spaces satisfying (2) with
$$
 \dim\mathcal V_j \ \ge\ n_j-O\big(s_j\log(e n_j/s_j)\big)
             =(1-o(1))n_j,\qquad
 s_j=\lceil n_j r j/m\rceil. \tag{3}
$$
The estimates are uniform for all $1\le j\le d$. With $d=o(L/l)$ the common population is $N^{1-o(1)}$, even if the dimension ratio tends to 1 at every order. The spaces in (3) are **examples**, not a claim for all spaces of that dimension. Section 5 gives an opposite example at codimension one, and others with fewer measurements.

## 2. A local inverse, with its dependence on the order

We use [labelled tuples §§2–4](aggregate-labelled.md). For either finite alphabet the generic pattern cannot be obtained by pulling back a nongeneric one along a map of $[b]$. Patterns are realizable on unit labels at all sufficiently large primes. For the fine alphabet the same interpolation proof applies by forgetting the coarse structure. Write $\nu_j$ for the exchangeable full-support measure on words obtained by mixing uniform weak compositions over nonempty subalphabets. Let $K_j$ apply a single uniform map $[b]\to[b]$ to the sample positions throughout a word. We recall the bounds, all independent of $j$:
$$
 K_j\nu_j\le C_b\nu_j,\qquad
 |K_j^{-1}\eta|\le C_b\nu_j\quad
  (|\eta|\le\nu_j,\ \eta\text{ invariant under simultaneous vertex permutations}).
$$
Dropping one letter increases the mass at most by $C_b(j+1)^2$. Also $\min_w\nu_j(w)\ge\exp(-O_b(j+1))$.

Use the cells in [labelled tuples §4](aggregate-labelled.md), with a set $R\subseteq P\setminus S$ of at most $d$ assigned primes and a word on $R$. At assigned primes the ideal tuple is the common resampling of the word. At all other primes, conditional on the assignments, the ideal local patterns are independent of one another and of this resampling. For the fine alphabet, the probability of any nongeneric outcome on unrestricted or listed primes is $O_b(1/p^2)$, since the labels are uniform on the units or on a half of them. For both digits the centring and balanced prior give
$$
 |\mathbb E_{\rm ideal} Z_{p,x}|\le C_b/p^2
 \quad\text{at every unassigned prime},\qquad |a_{p,x}|\le C_b/p. \tag{4}
$$
For an unrestricted prime the first mean is zero. For a listed prime, the distribution of coarse antipodal pairs stays uniform. Side biases of size $1/(2p)$ can affect the pattern only on a coarse collision of probability $O_b(1/p)$, and fine collisions have probability $O_b(1/p^2)$. This proves (4). In the fine case take $a_{p,x}=0$. The finite interval error per product is $N^{-\epsilon/(12k)+o(1)}$, by the same joint cell count as in the preceding manuscript.

## 3. Proof of S1

Put $t_p=C d^3/p^2$ and $g_T=\prod_{p\in T}t_p=(Cd^3)^{|T|}\omega_T$. The constant $C$ may depend on $b,\xi$. We have
$$
 \sum_{p\in P}t_p\ll C d^3 l^2/y=o(1)
$$
by summing over all integers beyond $y/l^2$. This includes $k=3$ throughout the stated width range.

The common target before projection is $g_T K_j\nu_j$ at every support $T$. Fix $S,u_S$. We first account for the missing supports $E=E(S,j)$, writing $R_j$ for the set of surviving supports. There are numbers $x_T\in[1-\xi,1+\xi]$ on $R_j$ such that simultaneously for all $v\in\mathcal V_j$,
$$
 \sum_{T\in R_j} v_T g_T x_T=\sum_{T}v_T g_T . \tag{5}
$$
Indeed, the vector of deficits on a basis of $\mathcal V_j$ must belong to the image of the box $[-\xi,\xi]^{R_j}$ under the surviving columns weighted by $g_T$. A separating linear functional would give a $v$ with $|\sum_E v_T g_T|>\xi\sum_{R_j}|v_T|g_T$, contrary to (2). Add 1 to the box coordinates. This works independently at all orders.

Now prescribe on every unlisted $T$ of size $j$ the extending assignment probabilities
$$
 c_T=g_T(x_T\nu_j+K_j^{-1}\eta_T),\qquad
 |\eta_T|\le\delta\nu_j,
$$
where the $\eta_T$ are independently adjustable and invariant under the simultaneous permutation of sampled vertices. Use the increasing prime order, put $c_\varnothing=1$, and take $\delta>0$ small enough depending only on $b,\xi$. Then
$$
 (1-\xi)g_T\nu_j/2\le c_T\le3g_T\nu_j .
$$
The one-position extension sum over all locations and all new letters divided by the parent mass is $O_\xi(\sum_{p\in P}t_p)=o(1)$ by consistency of $\nu_j$, even if the new position is inserted in the middle of a word. Iteration and downward subtraction give a probability distribution on exact assignments of size at most $d$. See [AggregateMasses.lean](AggregateMasses.lean) for the corresponding finite implication.

In the idealized calculation using uncentred indicators only on fully covered supports, the measurement before projection on each surviving support is precisely
$$ g_T(x_T K_j\nu_j+\eta_T). $$
At erased supports this idealization gives zero. At **every** $T$, including erased supports, the actual value differs from this idealization by at most
$$ \gamma g_T\nu_j(w)\quad\text{in each word }w ,\qquad
 \gamma<\delta/(2(1+\xi)). \tag{6}
$$
To check, partition positions into the assigned indicator terms, the assigned centring corrections, and the unassigned means. Drop the requirement that the latter positions are unassigned only after bounding their means by (4). For the assigned positions, the probability of coverage and the desired resampled letters at the indicator terms is bounded by $C_b$ times $g$ of the assigned support times $\nu$ of the retained subword, by the upper bound on the $c_T$ and $K_j\nu_j$. If a required assigned position belongs to $S$ the contribution is zero. As in [labelled tuples §7](aggregate-labelled.md), deleting a letter costs at most $C_b(d+1)^2$ in relative word mass. Thus all terms except full indicator coverage cost at most the following fraction of $g_T\nu_j(w)$:
$$
 C_b\left[\left(1+{C_b(d+1)^2\over C d^3}
             +{C_b(d+1)^2 l^2\over y}\right)^d-1\right].
$$
There are no binomial ratios, and no averaging over supports is used in this estimate. Make it arbitrarily small with a sufficiently large $C$ and then large $N$. The product counting error of §2 is $o(g_T\nu_j(w))$ since $g_T\ge y^{-2d}$ and $\min\nu_j\ge N^{-o(1)}$. This proves (6).

Finally suppose the projected target were separated from the actual convex hull. A separating functional is an array $v_{T,w}$ with $v_{\cdot,w}\in\mathcal V_j$ for each word of length $j$. Average the functional over simultaneous vertex permutations. This preserves separation and row-space membership. In the construction take $\eta_T(w)=\delta\nu_j(w)\operatorname{sgn}(v_{T,w})$ on the unlisted supports. By (5), the idealized gain over the target is exactly
$$
 \delta\sum_{j,w}\sum_{T\in R_j}|v_{T,w}|g_T\nu_j(w).
$$
By (2) and (6) the error on **all** supports costs at most $\gamma(1+\xi)/\delta$ times this gain. The gain is positive for any nonzero averaged functional by (2). This contradicts separation. The marking argument from [paths §8.1](joint-lift-paths.md) applies because every assignment column preserves equal inclusion probabilities. This proves S1. $\square$


## 4. Proof of S2

We give the elementary finite-dimensional argument to make the dimension and the uniformity in the erased sets explicit. Let $n=n_j$, $s=s_j$. Since a single prime belongs to $jn/m$ supports, every erased set has size at most $s$. Also $rj/m=o(1)$ uniformly, since $m\gg L^k/l$ and $r,d=O(L/l)$. Thus $s/n=o(1)$.

For an absolute $C_0$ an $a\times n$ matrix $A$ exists with $a=\lceil C_0 s\log(e n/s)\rceil$ such that
$$
 \big|\|Ax\|_2^2-\|x\|_2^2\big|\le\tfrac14\|x\|_2^2
 \quad\text{for all vectors supported on at most }3s\text{ positions}. \tag{7}
$$
For large $N$ we have $3s<n$ and $a<n$. Use independent real normal entries of variance $1/a$. For any fixed unit vector $x$, $a\|Ax\|_2^2$ is the sum of squares of $a$ independent standard normal variables. For $|u|\le1/4$ the log moment generating function of one centred square is $-u-\frac12\log(1-2u)\ll u^2$ by the Gaussian integral. Exponential Markov with a sufficiently small fixed positive or negative parameter bounds deviations of $\|Ax\|^2$ from 1 by more than $1/8$ with probability at most $2e^{-c a}$. A maximal $1/4$-separated set in the unit sphere of a fixed $3s$-space is a net of size at most $9^{3s}$ by volume comparison of balls of radius $1/8$. Use the union bound on all $\binom{n}{3s}$ coordinate spaces and these nets. The failure probability is less than one for sufficiently large $C_0$. On a space with the net bound, the symmetric error operator has norm at most $1/8$ plus half its norm, by replacing a maximizing unit vector in the quadratic form with a net point. This proves (7).

For $x\in\ker A$ and an arbitrary $E$ of size at most $s$, take $T_1,T_2,\ldots$ to be consecutive blocks of $s$ positions of $E^c$ in decreasing order of $|x_i|$, with only the last block possibly shorter. Put $D=E\cup T_1$. Then
$$
 \tfrac34\|x_D\|_2^2
 \le\|Ax_D\|_2^2
 \le\tfrac14\|x_D\|_2\sum_{j\ge2}\|x_{T_j}\|_2
 \le {\|x_D\|_2\over4\sqrt{s}}\|x_{E^c}\|_1 .
$$
Here disjoint supports in at most $3s$ positions give the cross term estimate by the symmetric operator norm from (7). Each later block maximum is at most the preceding block's average absolute value. Thus $\|x_E\|_1\le\sqrt s\|x_D\|_2\le\|x_{E^c}\|_1/3$, including the case $x_D=0$. Take
$$ \mathcal V_j=\{v:(\omega_T v_T)_T\in\ker A\}. $$
This has codimension at most $a$, and satisfies (2) with $\xi=1/3$. Choose one such space at each order. This proves S2. $\square$

## 5. Counterpoint. Codimension one can impose exact arithmetic legality

Let $o_p(A)$ be the proportion of ordered distinct vertex pairs whose sum is divisible by $p^2$, at $p\in P$. Consider the $m-1$ differences $o_p-o_{p_0}$ for one fixed $p_0\in P$, shared in expectation across all lists. For every $p$ there is a list containing both $p,p_0$ (their prime-square product is polylogarithmic). Hence every shared difference is zero. In a single population whose list contains $p_0$, the expectation of $o_{p_0}$ is zero. All the other $o_p$ then have zero expectation as well. A finite union and nonnegativity force that population to avoid **all** the primes of the band. This argument requires $M\ge2$. The conclusion is trivial at $M=1$.

The same applies across the entire tested universe through $y$ if the differences are included for those primes. Still fewer measurements suffice by partitioning into groups small enough that each group can be entirely listed. For example take size at most $\lfloor(1-\epsilon)L/(2k l)\rfloor$, so every such group has allowable product. Sharing the single total $\sum_{p\in B}o_p$ per group forces its common value to be zero. Every population then has true tested-prime legality. Thus dimension alone is not a monotone test of strength when the actual measured spaces are changed.

For $j=1$, the missing dimension in (3) is $O(r\log(e m/r))$. Even the $m-1$ differences above have no nonzero nonnegative vector in their row space. Their strength comes from a signed relation between two entries that can be erased together, followed by propagation from a zero entry on a particular list. This mechanism escapes (2). It suggests studying the poset of exposed faces under successive erasures for less localized systems. Neither exact legality at the band primes nor the obstructions S1–S2 give an upper bound on the size of an actual legal set.


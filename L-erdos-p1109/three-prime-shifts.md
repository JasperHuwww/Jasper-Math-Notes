# A shared six-label condition on translate intersections

2026-12-27. Local inverse theorem draft. This uses the [three-prime completion bound](upper-eight-eleven.md) and [the new energy alternative](three-prime-energy.md). It concerns genuine shifts of a single set. The earlier conclusion (9) in [the first spectral reduction](aggregate-spectrum.md) concerned a signed Fourier coefficient of squared sum multiplicities at a single prime. The two conclusions differ.

## 1. Parameters and conclusion

Let $A\subseteq [1,N]$ have squarefree pair sums including doubles. Write $M=|A|$, $A_h=\{x:x,x+h\in A\}$, $r_h=|A_h|$, $E=\sum_h r_h^2=\rho M^3$. For $r_h>0$ define
$$
 d_h={r_h^2\over E},\qquad
 \nu_h={1\over 2r_h}\sum_{x\in A_h}(\delta_x+\delta_{x+h}),\qquad
 \nu=\sum_h d_h\nu_h.
$$
Write $F_\mu(t)=\sum_x\mu(x)e(xt)$, $b_\mu(t)=\operatorname{Im} F_\mu(t)$. These are probability measures on $A$ except that $d$ is a probability on the differences. Either endpoint alone after averaging with $d$ has law $\nu$. For
$$
 B={N\over \rho M},\quad Q=\lceil C B^{1/3}\log(2N)\rceil,\quad
 \mathcal P=(Q/2,Q]\cap\mathbb P,\quad P=|\mathcal P|,\quad
 R=1+{Q^{12}\over NP},\quad s=c R^{-1/2},\quad \tau=s^3,
$$
take $C$ sufficiently large and $c>0$ sufficiently small, both absolute. Suppose $B\le N^{0.29}$ and $N$ is large. In particular these hypotheses hold if $M\ge N^{8/11-\delta}$ for fixed $0<\delta\le 1/1000$ by (2) of the energy note. They give $Q^{10}\le N$, $P^3/B\gg C^3$ and $P^3/B=O_C(1)$.

There exist $\gg P^3$ different **ordered pairs of labelled triples** $(T,U)$ with the following simultaneous properties.

* The six bases are distinct members of $\mathcal P$, with the primes increasing inside each triple. Every label $(p,a)$ has $0<a<p^2$, $p\nmid a$, and $|b_\nu(a/p^2)|\ge s$. Each prime uses at most $s^{-2}$ possible labels across the entire family, after the normalization below. Write $\theta_T=\sum_{(p,a)\in T}a/p^2\bmod 1$, and similarly for $U$. Then
$$
 0<\|\theta_T-\theta_U\|\le1/(2N).
$$
Writing $L$ for the product of the six prime squares, $\Delta=L(\theta_T-\theta_U\bmod1)$ with the centered representative satisfies (3) of the three-prime proof with the last three numerators negated.
* There is a common sign $\sigma=\pm1$ for each pair, equal to **minus** the product of the three signs of $b_\nu$ in either triple. For $V=T,U$,
$$
 \sigma b_\nu(\theta_V)\gg \tau.
$$
* For each pair there is one set of nonzero shifts of $d$-mass $\gg 1/R$, numbering $\gg \rho M/R$ and all satisfying $r_h\gg\rho M/R$. For every such shift the following two tests hold **together**, for $V=T,U$:
$$
 \sigma\cos(\pi h\theta_V)
 \operatorname{Im}\left(e(h\theta_V/2)\,{1\over r_h}\sum_{x\in A_h}e(x\theta_V)\right)
       \gg\tau . \tag{1}
$$
This expression is independent of the representative of $\theta_V$. Both endpoints are retained. The good shifts may vary between pairs.
* At all six local frequencies and both triple frequencies $t$ one has
$$
 \sum_h d_h\cos(2\pi h t)
     ={1\over E}\sum_h \left|\sum_{x\in A_h} e(xt)\right|^2
     \gg \tau^2 . \tag{2}
$$

At the six individual local frequencies the right side of (2) improves to $\gg s^2$. The result also gives a weighted count and the number of ordered pairs can be strengthened to $\gg P^6/B$. For $M\ge N^{8/11-\delta}$ one has $B\ll N^{3/11+12\delta}(\log(2N))^{36}$, $R\le N^{44\delta+o(1)}$, so the dictionary sizes are at most $N^{44\delta+o(1)}$ and the thresholds in (1) at least $N^{-66\delta-o(1)}$.

## 2. Positive scores with a common distribution

By the definitions,
$$
 \|\nu\|_\infty\le\sum_h d_h/r_h=M^2/E=1/(\rho M),\qquad
 \sum_h d_h\sum_x \nu_h(x)^2\le1/(\rho M).
 \tag{3}
$$
For each prime put $D_p^2=\sum_{a=1}^{p^2-1}b_\nu(a/p^2)^2$. By orthogonality $\sum_{a=0}^{p^2-1}F_\nu(a/p^2)^2=0$ since $\nu$ is supported on $A$ and opposite residues are forbidden. Taking real parts gives $D_p\ge1$. With $\nu_p$ the pushforward modulo $p^2$, set
$$
 g_p(n)=-i\sum_{a=1}^{p^2-1}{b_\nu(a/p^2)\over D_p}e(an/p^2)
       ={p^2\over 2D_p}\left(\nu_p(n)-\nu_p(-n)\right).
$$
Thus $g_p$ is real, nonnegative on $A$ and $\mathbb E_\nu g_p=D_p$. All local squared coefficient sums are one.

We need $\max_{p,n\in A}g_p(n)=o(P)$, where the maximum is over $p\in\mathcal P$ and $n\in A$. Any given residue class is a progression of length at most $\lceil N/p^2\rceil$. After parametrization, the occupied indices still occupy at most half the classes modulo every other prime square, since multiplication by $p^2$ is invertible there. The occupancy-only three-prime bound applies with at most one base omitted, by the same prime count. This gives
$$
 p^2\|\nu_p\|_\infty\ll
 B(N/Q^2)^{-3/11}(\log(2N))^{36/11}=o(P).
$$
Indeed $B\ll P^3$ and $Q^{10}\le N$ give a ratio to $P$ of $O(Q^{2-24/11}\log^{36/11}(2N))$, tending to zero since the original bound ensures $Q\ge N^{1/11-o(1)}$.

Put $G_1=\sum_p g_p$ and $G_3=\sum_{p<q<r}g_pg_qg_r$. Where $G_1\ge P/2$ one has $6G_3=(1-o(1))G_1^3$ on $A$, since three independent samples with weights $g_p/G_1$ repeat an index with probability at most $3\max g_p/G_1$. This event $G_1\ge P/2$ carries first moment at least $P/2$. Jensen gives $\mathbb E_\nu G_3\gg P^3$.

Write $w_{p,a}=|b_\nu(a/p^2)|/D_p$, $u_T=\prod_{(p,a)\in T}w_{p,a}$ and $\sigma_T=-\prod_{(p,a)\in T}\operatorname{sgn} b_\nu(a/p^2)$, omitting zero weights. Since $(-i)^3=i$, the real part of the expansion is
$$
 \sum_T u_T\sigma_T b_\nu(\theta_T)\gg P^3,\qquad
 \sum_T u_T^2\le P^3. \tag{4}
$$


## 3. Deleting small weights before averaging over shifts

Partition into $2N$ equal bins. Imprimitive triples have total contribution $O(P^{3/2}B^{1/2})$ by their internal spacing and the sampling inequality for $b_\nu$, using (3). For all-unit triples having at least one local weight less than $s$, let $x_I$ be the sum of their weights in bin $I$. Then
$$
 \sum_I x_I^2
 \ll P^3+s^2P^2 Q^{12}/N
 \ll P^3(1+c^2).
$$
Indeed the diagonal costs at most $P^3$. For distinct triples mark one small slot in each, with nine choices of positions. Pay $s^2$ for the two small weights. Partition the remaining four positions into pairs with pair weights $v_1,v_2$. Use $v_1v_2\le(v_1^2+v_2^2)/2$ and the completion count at each of these fixed pairs. The sum of squared pair weights is at most $P^2$. This gives the displayed bound. This part of (4) costs $O(P^{3/2}B^{1/2})$ as well. Choose $C$ large to make both errors small. Every remaining label has $w_{p,a}\ge s$ and hence $|b_\nu(a/p^2)|\ge s$. There are at most $s^{-2}$ per prime and every remaining triple has $u_T\ge s^3=\tau$.

We have $\sum_{u_T\ge\tau} u_T\le P^3/\tau$. Discard terms with $\sigma_T b_\nu(\theta_T)<c_1\tau$ for sufficiently small absolute $c_1>0$. The surviving family $\mathcal T$ still gives a lower bound $\gg P^3$. For each of its members
$$
 \sigma_T b_\nu(\theta_T)=\sum_h d_h\,\sigma_T b_{\nu_h}(\theta_T).
$$
In this sum retain only terms with $\sigma_T b_{\nu_h}(\theta_T)\ge c_2\tau$ for a sufficiently small $c_2>0$. Their total weighted contribution across all triples is still $\gg P^3$ since the upper bound on the loss is $c_2 P^3$. This is a one-sided deletion. Negative summands need no absolute-value estimate. The retained condition is exactly (1) by the definition of $\nu_h$.

## 4. A common shift for both triples

For each $h$, bin $I$ and sign $\sigma$, let $x_{h,I,\sigma}$ be the sum of $u_T$ over retained triples of that sign in $I$ for this shift. Cauchy–Schwarz in all three indices and the squared-supremum sampling inequality give
$$
 P^6\ll\left(\sum_h d_h\sum_{I,\sigma}x_{h,I,\sigma}^2\right)
 \left(\sum_h d_h\sum_I\sup_I|b_{\nu_h}|^2\right)
 \ll B\sum_h d_h\sum_{I,\sigma}x_{h,I,\sigma}^2 .
$$
Here the factor for the two signs is absorbed in the absolute constant. The diagonal costs at most $P^3$ by (4). Since $P^3/B\gg C^3$, with constants in the retained signal independent of sufficiently large $C$, the distinct pairs satisfy
$$
 \sum_{(T,U)} u_Tu_U\,d(H_{T,U})\gg P^6/B .
 \tag{5}
$$
The sum is over distinct same-bin, same-sign ordered pairs in $\mathcal T$ and $H_{T,U}$ denotes the shifts that passed both tests. Any pair has disjoint prime bases by $N\ge Q^{10}$. By the [original completion bound](upper-eight-eleven.md), applied only to unit triples,
$$
 \sum_{(T,U)}u_Tu_U \ll P^2Q^{12}/N\le R P^3.
$$
Thus the pairs with $d(H_{T,U})<c_3/R$ cost at most $O(c_3 P^3)$, negligible for a sufficiently small absolute $c_3$. The rest have total product weight $\gg P^6/B$, hence at least that order of cardinality. In fact (5) with the same order persists on this family.

The $d$-mass of all $h$ with $r_h<c_4\rho M/R$ is at most $c_4/R$, using $\sum r_h=M^2$. Also $d_h\le1/(\rho M)$ for every $h$. In particular $h=0$ has negligible mass here since $R\ll 1+Q^2\ll 1+N^{1/5}$ and $\rho M=N/B\ge N^{0.71}$. Removing these shifts proves the stated size and mass assertions.

Finally, put $S_h(t)=\sum_{x\in A_h}e(xt)$. Reindexing by $x-y$ in the sum of $|S_h|^2$ gives $\sum_h|S_h(t)|^2=\sum_h r_h^2 e(ht)$. Also
$$
 \left|F_\nu(t)\right|^2=
 \left|\sum_h d_h S_h(t)/r_h\right|^2
 \le \sum_h d_h |S_h(t)/r_h|^2 .
$$
The equality holds because averaging the first endpoint alone gives the same distribution. This proves (2) at every frequency where $|b_\nu|$ is large, concluding the proof.

## 5. Scope

The separate p1109 audit session checked the earlier version with the weaker $O(R^3)$ dictionary bound and proposed the two-small-slot argument now used in §3. [Finite checks](code/check_three_prime_shifts.py) cover endpoint identities, the sign of the cubic term, the two-set normalization and parameter arithmetic. They do not prove the asymptotic incidence claim.

All pairs come from one set of dictionaries and one endpoint law. For each pair, the two triple tests use the same shifts, and the frequencies carry signs determined by the six individual local tests on $\nu$. The individual tests on $\nu$ are not asserted separately for every good shift. Nor is the signed square of the sum-representation function at the same frequency controlled by this result. The incidence condition is necessary. A further upper estimate on such incidences would be needed to rule out the near-extremal regime.


# Arbitrary finite arity in the same-set problem

**Source update, round 6.** The [full Costa text and comparison](costa-v4-comparison.md) cover arbitrary finite arity in Theorem 1.1 and rational free lifting in Theorem 2.1. References below to a three-position main theorem concern the earlier paper. No priority claim.

[PROOF, provisional hand proof for independent audit] This combines the new algebraic step in [product words §§1–4](product-words.md) with the pinned argument in [pinned transfer §§1–3](pinned-transfer.md). I state the main quantifiers and recheck the analytic transition here. If correct this proves [Hązła, Conjecture 4](https://arxiv.org/pdf/1811.09947#page=3), with a varying-law extension. No priority claim, external certification or general removal theorem.

## 1. Statement

Let $p\ge1$ and let $\mu$ be a probability law on $\Omega^p$, with finite $\Omega$ and equal one-slot margins $\pi$. Draw $n$ independent columns and let $X_i$ be the word in row $i$. The following are equivalent.

* For each $\delta>0$ there is $c(\mu,\delta)>0$ such that at **every** $n$ and for every $A\subseteq\Omega^n$ of $\pi^{\otimes n}$-mass at least $\delta$,
$$
                        \Pr(X_i\in A\ \forall i)\ge c(\mu,\delta).
                                                                  \tag{1}
$$
* For every $a$ with $\pi(a)>0$, $\mu(a,\ldots,a)>0$.

Necessity follows at length one. For sufficiency discard unused letters. The case $p=1$ is immediate and one can duplicate a row for $p=2$. Assume $p\ge3$. The theorem includes all finite group and permutation masks of [permutation masks](permutation-masks.md). There is no assumption of connected pair or triple projections.

## 2. Source boundary and perturbation

The perturbation step uses [Costa, v2, Lemma 3.1 and Proposition 3.2, pp. 6–9](https://arxiv.org/pdf/2612.39308v2#page=6). Costa's main theorem treats three positions. His proposition is stated for arbitrary finite map lists. His argument in §4 is the basis of the following proof. The previous [local four-position audit](../audits/codex/round5-four-hit.md) and [round 5 synthesis](../literature/round5/01-four-positions.md) identified the relevant extension to four slots. We replace their four-position lifting input.

Let $E=\operatorname{supp}\mu$, $\Delta$ the full diagonal law of $\pi$ and $\mu_z=\Delta+z(\mu-\Delta)$. The real weights are positive on $E$ on an interval $(0,b)$ with $b>1$. The constant case is immediate. The difference $\mu-\Delta$ has zero fibre sums for every row projection, and has no support outside $E$. Use a rational basis of the margin kernel, clear denominators and apply [product words (4)](product-words.md) separately to each resulting vector. Thus $\mu-\Delta=\sum_j t_j v_j$ for real $t_j$ and exponent vectors $v_j$ of signed words cancelling freely at **all** projections. Each has total sign zero. Repeated clauses and both signs are permitted, and no new letters are needed. This also handles irrational probabilities.

For each compact subset of the positive laws on $E$, Proposition 3.2 gives a complex disc of contraction in each direction $v_j$, uniform in length and one-bounded row tests. Lemma 3.1 combines the finitely many discs to a polydisc. Use the line with coefficients $t_j$ at each real centre in $(0,b)$ to obtain a connected open neighbourhood $U$ of that interval, with
$$
          \left|\sum_{e\in E^n}\mu_z^{\otimes n}(e)
                        \prod_{i=1}^p f_i(x_i(e))\right|\le 1
              \quad(z\in U,\quad |f_i|\le1).                     \tag{2}
$$
Here $x_i$ projects a column or a word of columns. Neither the radius nor the number of copies in the lifting is asserted to be uniform in the law. This step uses no analogue of an integral equality of lattices.

## 3. The limiting zero

Suppose (1) fails at some $\delta>0$. Choose a sequence of tests $A_j$ and lengths with hit probabilities tending to zero. Write $H_j(z)$ for the polynomial obtained by sampling with the weights $\mu_z$. By (2) and normal families pass to a locally uniform limit $H$ on $U$ with $H(1)=0$.

The limit is nonzero somewhere. Take a fixed [density Hales–Jewett dimension](https://arxiv.org/pdf/0910.3926v2#page=2) $d$ for alphabet $[p]$ at density $\delta/2$. For each destination column draw a clause from $\mu$ and an independent uniform index in $[d]$. A source word $u\in[p]^d$ reads the letter in the row specified by the symbol at that index. Every fixed $u$ gives a word of law $\pi^{\otimes n}$. The pullback has expected density at least $\delta$, hence with probability at least $\delta/2$ contains a combinatorial line. A fixed line with $k$ active positions uses independent columns of law $\mu_{k/d}$ for the images of its $p$ words. The finite sum of $H_j(k/d)$ over these lines is at least $\delta/2$, and the inequality survives the limit. Thus $H$ has some finite order $q$ of vanishing at one, and $H(s)\asymp |s-1|^q$ for real $s$ near one.

## 4. Pinning, two zeros and removal

Independently assign each destination column a block number uniform in $[p]$. Pin the letter at its block number by sampling from $\pi$. For a real parameter in $(0,b)$ the conditional completions in each block form one vertex with the corresponding product law conditioned on the pins. Given the environment of blocks and pins the $p$ vertices are independent, and row $i$ is a function of the face omitting vertex $i$. The product $W$ of the $p$ hit indicators counts a simplex. For fixed $i$ let $P_i(t)$ be the conditional expectation of $W$ over vertex $i$ alone at parameter $t$, retaining all other vertices and all pins. With those other vertices sampled at $w$,
$$
   \mathbb E_w P_i(t)=H_j(((p-1)w+t)/p),\qquad
   J_j(w;t,u)=\mathbb E_w P_i(t)P_i(u).                           \tag{3}
$$
The expectation includes the random block assignment. The pins have parameter-independent probabilities. The following two assertions involve separate complex variables.

* For real $t,u$ in the positivity interval, $|J_j(w;t,u)|\le1$ throughout $w\in U$. Freeze the partition, the pins in block $i$ and both completions there, drawn independently given the pins. In the remaining blocks integrate out the pins. The two completions give the product of two tests per row, thus one bounded test per row on the outside coordinates. Apply (2), then average the frozen data.
* For real $w,u$ in the interval the same bound holds throughout $t\in U$, and likewise with $t,u$ exchanged. Fix the outside array and partition. The other completion probability is a bounded function of the **one** inside pin word. Integrate the pins with the $t$ completion. Their probabilities cancel the conditional denominators, leaving the inside law $\mu_t^{\otimes I}$ on the inside coordinates $I$, times the row tests and this bounded function of the inside row $i$. Absorb it into that row and use (2). The identities for complex weights follow from the finite formulas, or polynomial continuation. Empty blocks are allowed.

For distinct fixed real $t,u$ close to one, each limit of $J_j$ in $w$ has zeros of order at least $q$ at **both** $(p-t)/(p-1)$ and $(p-u)/(p-1)$. Indeed on the real interval the product in (3) is nonnegative and bounded by either factor. Use a fixed closed disc around one in $U$ with both zeros in its half-disc. Divide a subsequential limit by the two linear factors to power $q$ and apply the maximum principle. As in [pinned transfer §2](pinned-transfer.md), at each fixed real $s$ near one this bounds the limsup at $w=s$ by a constant times the product of the distances from $s$ to the two zeros each raised to $q$. The second complex bound gives uniform real Lipschitz estimates in $t,u$ near one. Only **after** taking this limsup let $t,u\to s$ through distinct values. This yields
$$
                       \limsup_j\mathbb E_s P_i(s)^2\le C H(s)^2.   \tag{4}
$$
The constant works for all $i$ and all fixed $s$ sufficiently close to one.

Use [partite hypergraph removal, Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on the $p$ faces of a simplex, conditional on the environment. The weighted statement follows by proportional clones, choosing one representative clone per original vertex **shared** across the faces, then rational approximation with slack as detailed in pinned transfer §3. For any requested total deletion mass $\epsilon>0$ let $\eta>0$ be the corresponding conditional density threshold. Above it delete everything at cost at most $p$, incurred with probability at most $H_j(s)/\eta$. With $D_i$ the deletion indicator on the face missing $i$, covering and Cauchy give
$$
 H_j(s)^2
    \le\left(\sum_i\mathbb E_s D_i P_i(s)\right)^2
    \le(\epsilon+p H_j(s)/\eta)\sum_i \mathbb E_s P_i(s)^2 .
$$
Pass to the limit at fixed real $s\ne1$, divide by $H(s)^2>0$, then let $s\to1$. The result $1\le p C\epsilon$ is impossible. This proves (1).

## 5. Varying laws and different tests

* Fix $a,p$ and $\tau>0$. Each independent column can have a different law $\mu_j$ on an alphabet of size at most $a$, with common margin $\pi_j$ among its slots and $\mu_j(z,\ldots,z)\ge\tau\pi_j(z)$. Then (1) holds with $c(a,p,\tau,\delta)$ for any one set of mass at least $\delta$ under the product of the margins. Use the finite source of [dense fillings §§2–3](dense-fillings.md) or [permutation masks §3](permutation-masks.md). Explicitly, subtract $t\Delta_{\pi_j}$ with $0<t<\min(1,\tau)$ and normalize the residual. Each residual is a mixture from one finite list of equal-margin laws, the vertices of the unfixed-margin polytope on the padded alphabet. Take their independent product as one fixed source law, then mix that product with its own diagonal in proportion $1-t$ to $t$. Decode one component per destination column independently, with the column's mixture weights, identically across rows. The pullback density has mean at least $\delta$, giving the stated result by the fixed-source theorem at $\delta/2$. No lower bound uniform in unbounded $a$ or vanishing $\tau$ is asserted.
* For two laws positive on the same finite clause set with the same respective slot margins, positivity bounded away from zero in one product transfers to positivity bounded away from zero in the other, for **different** tests in the different slots. Parametrize from the first law to the second. Both endpoints are now interior to a positivity interval and the nonzero limit in §3 follows already at the first endpoint. In §4 pin each block from the corresponding fixed slot marginal. Neither the common test nor equality between the margins of different slots is needed. This is a comparison for a prescribed pair of product laws, not a deletion theorem for arbitrary correlated sets.

## 6. One-sided comparison from the boundary

[PROOF, additional deduction] The different-test conclusion in §5 has a stronger version. Use possibly different finite alphabets in the $p$ slots, of sizes at most $a$. For each column $j$ let $\nu_j,\mu_j$ be laws of a tuple with matching **respective** margins $\pi_{j,i}$ (no equality between different slots is required). Assume
$$
                 \mu_j(e)\ge \tau\nu_j(e)\qquad\text{for all }e,j   \tag{5}
$$
for a fixed $\tau>0$. If under the product of the $\nu_j$ the row tests $A_i$ are simultaneously satisfied with probability at least $\delta$, they are simultaneously satisfied under the product of the $\mu_j$ with probability at least $c(a,p,\tau,\delta)>0$. For fixed repeated laws this allows any support inclusion $\operatorname{supp}\nu\subseteq\operatorname{supp}\mu$ with the matching margins.

Take $0<t<\min(1,\tau)$. In column $j$ use alphabet $E_j=\operatorname{supp}\nu_j$ and construct $p$ copies $Y_i$ of a letter of law $\nu_j$ as follows.

* With probability $t$ take all copies equal to the same letter $e$ of law $\nu_j$.
* Otherwise draw $z$ with law $(\mu_j-t\nu_j)/(1-t)$ and independently draw $Y_i$ from $\nu_j$ conditional on its $i$-th entry being $z_i$. Every requested conditional law exists almost surely and each resulting $Y_i$ has law $\nu_j$ since $z_i$ has law $\pi_{j,i}$.

This gives common margins and diagonal at least $t\nu_j$ on alphabets of size at most $a^p$, and the tuple of $i$-th entries of the respective $Y_i$ has exactly law $\mu_j$. Let $B$ be the set of whole words of tuple letters whose projections pass **all** the respective row tests. Its mass under the product of the $\nu_j$ is at least $\delta$. Apply §5 to $B$ and the new common-margin laws. If every row of tuple letters belongs to $B$, taking just its own entry in each row proves the desired event. This uses only the one-sided domination (5). The reverse conclusion can fail, for example when $\nu$ is concentrated on a diagonal and the tests are disjoint.

There is still a genuine gap to removal for arbitrary correlated product spaces. A distribution on successful whole arrays, or a family of disjoint successful arrays, need not give a product of comparison laws satisfying (5) with positive success probability.

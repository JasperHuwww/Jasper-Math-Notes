# Distinct forbidden endpoints and simultaneous sparse samples

2026-12-27. Local Stage IV result. The sample is from the actual set. The only random variables in the conclusion are the chosen endpoints. No randomness of residue labels, no independence across primes, and no Sidon hypothesis are needed. The limitation for the Sidon problem is in §6.

## 1. Statement

Let $L=\log N$, $y=L^k$ for fixed $k>1$, $\gamma=1-1/k$, and let $\mathcal P$ consist of a fixed positive proportion of the primes in $(y/2,y]$, with $P=|\mathcal P|$. Let $B\subseteq [1,N]$, $M=|B|\ge y^2$, and $W=M/y^2$. Define, for $x\in [1,N]$,
$$
 D(x)=\#\{b\in B:\text{some }p\in\mathcal P\text{ satisfies }p^2\mid x+b\}.
$$
Each endpoint counts only once even if many primes witness it. Fix $0\le a<\gamma$, $u=y^a$. At each $p$ count $n_p(z)=\#\{b\in B:b\equiv z\bmod p^2\}$. Suppose
$$
 \sum_{z\bmod p^2}\min(n_p(z),\lceil uW\rceil)\ \ge\ c M
           \qquad(p\in\mathcal P) . \tag{1}
$$
This allows individual large fibres. For some sufficiently small constant $\eta>0$ depending on $c$,
$$
 \boxed{\quad
 \#\{x:D(x)<\eta P W\}
 \le N^{1-\sigma+o(1)},\qquad
 \sigma={3(\gamma-a)\over 12-\gamma-a}.
 \quad} \tag{2}
$$
In the case $M\asymp y^2$, a positive proportion of occupied classes modulo $p^2$ suffices for (1) with $a=0$. Then $\eta PW\asymp y/\log y$ and the exponent in (2) is $(8k+4)/(11k+1)$.

For any fixed $A_0>0$ and sufficiently large constant $C=C(c,A_0,\mathcal P)$ depending on the band only through the lower proportion, take two disjoint uniform samples $T_1,T_2\subseteq B$ each of size
$$
 t=\lceil C L y\log y\rceil=o(M).
$$
With probability at least $1-N^{-A_0}$, **both** survivor sets
$$
 \mathcal D(T_i)=\{x\in [1,N]:p^2\nmid x+b
       \text{ for every }p\in\mathcal P,\ b\in T_i\}
$$
are contained in the **same deterministic** exceptional set in (2). In particular all their common survivors lie there. This is stronger at the critical sample size than applying a direct sieve only to the classes occupied by the samples. The cost is hypothesis (1) on the reservoir $B$.

## 2. First count the prime incidences

Choose a subset $B_p\subseteq B$ deterministically by keeping up to $\lceil u W\rceil$ elements from each class at $p$. Then $|B_p|\ge c M$, and each retained class has at most $2uW$ elements. Put
$$
 I(x)=\sum_{p\in\mathcal P}\sum_{b\in B_p}1_{p^2\mid x+b}.
$$
Apply [the bounded-weight deviation estimate (8)](small-band-amplifier.md) with $g_p(x)=(2uW)^{-1}\sum_{b\in B_p}1_{p^2\mid x+b}$. Its mean is $|B_p|/(2uWp^2)\asymp y^{-a}$ uniformly. It follows that
$$
 \#\{x:I(x)<4\eta PW\}\le N^{1-\sigma+o(1)}
$$
for sufficiently small $\eta>0$. This count includes repeated endpoints, so another argument is necessary.

## 3. Large repetition forces many disjoint pairs of primes

Suppose $I(x)\ge4\eta PW$ and $D(x)<\eta PW$. Form a bipartite graph of the incidences counted by $I(x)$, with primes on one side and the actual elements of $B$ on the other. Deleting any $2r$ primes removes at most $4ruW$ incidences. When $r\asymp L/\log y$ this is $o(PW)$ since $ru/P=O(y^{a-\gamma})=o(1)$. After any such deletions the number of ordered triples $(p,q,b)$ with distinct remaining primes both incident to $b$ is at least $\eta PW$: if $z_b$ denotes a remaining degree then $\sum_b z_b(z_b-1)\ge\sum_b z_b-\#\{b:z_b>0\}$.

Consequently at each such $x$ the nonnegative polynomial
$$
 Z_r(x)=
 \sum_{\substack{p_1,q_1,\ldots,p_r,q_r\in\mathcal P\\
                  \text{all distinct}}}\prod_{i=1}^r V_{p_i,q_i}(x),\quad
 V_{p,q}(x)={1\over W}\sum_{b\in B_p\cap B_q}1_{p^2q^2\mid x+b}
$$
is at least $(\eta P)^r$. This follows by successively choosing one ordered triple, then deleting only its two primes. Endpoints of different triples may coincide. No independence is asserted. The factor $W^{-1}$ normalizes each choice.

A first bound uses $r=\lfloor L/(4\log y)\rfloor$. For a fixed list of $2r$ distinct primes and selected endpoints, CRT gives at most $2N/\prod_i p_i^2q_i^2$ candidate integers, since the product is at most $N$. Thus $\sum_{x\le N}Z_r(x)\le 2N(C_0P^2/y^2)^r$ and the exceptional set here has size at most $N^{3/4+o(1)}$. This is insufficient for (2) when $\sigma>1/4$. The next step removes this bottleneck.

## 4. A longer matching beyond the CRT range

Use the same triangular majorant as in [the small-band argument](small-band-amplifier.md). Write $z_{p,q}(b)$ for the normalized Fourier coefficients of $V_{p,q}$ modulo $p^2q^2$, including the constant. Since each joint class has at most $2uW$ members and $M/W=y^2$,
$$
 \|V_{p,q}\|_\infty\le 2u,\quad
 \max_b|z_{p,q}(b)|\le \mathbb E V_{p,q}\ll y^{-2},\quad
 \sum_b |z_{p,q}(b)|^2\ll u y^{-2},\quad
 \sum_b |z_{p,q}(b)|^3\ll u y^{-4}. \tag{3}
$$
Here expectations are over a complete period. Every coefficient has an equivalent pair of local labels $a_p\bmod p^2,a_q\bmod q^2$, representing the frequency $a_p/p^2+a_q/q^2$. The bijection follows from CRT. Either or both labels may be zero.

The constant term of $Z_r$ has size at most $(C_1P^2/y^2)^r$, since frequencies of disjoint prime supports can sum to zero only if every local label is zero. For any other term seen by the kernel let $\Delta$ be the nonzero centered integer of [the completion argument](small-band-amplifier.md) with the full product of $2r$ prime squares as denominator, so $|\Delta|\le y^{4r}/(2N)$.

Freeze any $j=\lfloor r/3\rfloor$ of the ordered **pairs**, giving $2j$ frozen primes and their full labels. For each frozen label let $v_p\in\{0,1,2\}$ be its order of divisibility by $p$ truncated at two, in particular two at zero. Put $v_*=\sum v_p$. Every candidate $\Delta$ is divisible by $\prod p^{v_p}$ over these primes, so their count is at most $(2/y)^{v_*} y^{4r}/N$. For fixed $\Delta$, the product of unfrozen primes must lie in at most $2^{2j}$ residue classes modulo the product of $p^{2-v_p}$ over the frozen primes. This is the same square-root calculation after dividing out $p^{v_p}$. A zero label imposes no root condition. There are thus at most $C_2^r y^{2r-6j+v_*}$ products. Each has at most $(2r-2j)!$ allocations to ordered prime positions, each uniquely determining the unfrozen labels from $\Delta$. Again $v_*$ cancels. In contrast with disjoint prime groups, here **the factorial must be retained**.

Apply the arithmetic-geometric mean to the $j$-subsets of the $r$ pair weights, bounding the residual $r-3j$ powers by $(C_3 y^{-2})^{r-3j}$ as in §3 of the small-band note. Each paid pair costs at most $C_4 P^2 u y^{-4}$ by (3). The nonconstant contribution to the triangular average is therefore at most
$$
 {C_5^r y^{4r+4}\over N}
 (2r-2j)!\,(P^2u y^{-4})^j .
$$
For $r\asymp L/\log y$ we have $\log r=(1/k+o(1))\log y$, $P=y^{1+o(1)}$. Including the factor $N$ for the interval majorant gives
$$
 \sum_{x\le N} Z_r(x)
 \le N^{1+o(1)}
     + y^{(d_2+o(1))r},\qquad
 d_2=4+{a-2\over3}+{4\over3k}={10+a+4/k\over3}. \tag{4}
$$
Take $r=\lfloor L/(d_2\log y)\rfloor$. The lower bound in §3 shows that the repetition exception has size at most $N^{1-1/d_2+o(1)}$. This improves on the first CRT estimate whenever $d_2<4$. Moreover $1/d_2>\sigma$: the latter comparison is equivalent to
$$
 12-\gamma-a>(\gamma-a)(14+a-4\gamma).
$$
At $a=0$ the difference is $12-15\gamma+4\gamma^2\ge1$ on $[0,1]$, and its derivative in $a$ is $13-5\gamma+2a>0$. Combining with §2 proves (2).

## 5. Sampling and the complementary concentration branch

For fixed $x$, a uniform sample $T$ of size $t$ avoids all of its $D(x)$ forbidden endpoints with probability
$$
 {\binom{M-D(x)}t\over\binom Mt}\le\exp(-tD(x)/M).
$$
Equivalently, for the two disjoint samples the probability of simultaneous survival is the same expression with $2t$ in place of $t$. Outside (2), $D(x)/M\ge\eta P/y^2\gg 1/(y\log y)$. A union bound over $N$ candidates and the two marginal samples proves the stated conclusion. For two candidates $x,x'$ the exact probability that both survive the union of the samples is obtained by replacing $D(x)$ by the size of the union of their endpoint sets. In particular it would be incorrect to multiply their one-point probabilities. The estimates apply to any fixed number of comparable adjacent bands by a union bound, using the same samples and the corresponding caps.

There is also a dichotomy without (1). On a full band, if at least half the primes meet (1) at $c=1/16$, apply (2) to that subband. Otherwise for at least half the primes, fewer than $M/16$ elements lie outside the classes with occupancy exceeding $\lceil uW\rceil$, and there are at most $y^2/(16u)$ such heavy classes per prime. At least half the elements of $B$ belong to the heavy classes on at least $7/8$ of these primes by averaging. Their local heavy-set indicators have means at most $1/(4u)$. The robust occupation version of [§5 of the small-band note](small-band-amplifier.md) yields
$$
 M\le N^{1-3(\gamma+a)/(12-\gamma-a)+o(1)}. \tag{5}
$$
For $a=0$ use the uniform gap between $7/8$ and $1/4$ in that estimate. These heavy sets are actual residue sets of the same population. No model of random local subsets is involved.

## 6. Limitation

For a squarefree-sum set, every member $x\in B$ has $D(x)=0$, so (2) is consistent with $M$ of order $y^2$. Even after many samples, the deterministic exceptional set can contain the entire population. In the concentrated branch (5) is also too weak at this size. The result gives a quantitative bound for the candidate set of a sample and a separate bound for exceptionally repeated endpoints. It supplies no density gain for $B$ **within a shorter integer interval**. That is a missing ingredient for an induction on length.


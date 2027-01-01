# A scalar optimization for simultaneous descent at every positive density

[PROOF, provisional hand proof] This combines the finite conflict construction in [crossing masks §§1–3](crossing-masks.md), the mixed group comparison of [crossing threshold §5](crossing-threshold.md) and the two-arm test of [crossing overlap §1](crossing-overlap.md). It characterizes the sharp universal fraction as a supremum. We give an explicit approximation by lists of equal weights. There is no assumption on the relative growth of the two orders.

## 1. Statement

Fix $0<d\le1$. Use the assumptions of [crossing descent §1](crossing-descent.md), with (H) on all three fine axes and the uniform lower bound $d_e\ge d-o(1)$ over $M$. Define $v(d)$ to be the supremum of constants $c$ such that there is always a sequence $D\subset M$ with simultaneous (H) on all axes and $|D|\ge c|M|-o(n^2)$. Define for $0<t\le1/2$
$$
 P_t(x)=
 \begin{cases}
 0& x<t,\\
 x& t\le x\le 1-t,\\
 1& 1-t<x.
 \end{cases}
$$
With $t=(t_1,t_2,t_3)$ put
$$
      G_t(x)=\frac13\sum_{i=1}^3 P_{t_i}(x)
                                 \prod_{j\ne i}P_{t_j}(d/x).
$$
Then
$$
      v(d)=\inf_{\nu}\ \sup_{t\in(0,1/2]^3}\mathbb E_{x\sim\nu}G_t(x),
           \qquad d\le x\le\sqrt d,                                \tag{1}
$$
where $\nu$ ranges only over finitely supported probability measures on the indicated interval. The same worst-case value holds if the coarse table must be full and all fine densities must be at least $d$ and tend uniformly to $d$. In the second assertion one can use exactly $\lceil dm^2\rceil$ triples per fine table by deletion.

Write $v_K(d)$ for the right side restricted to measures given by $K$ equally weighted points, repetitions allowed. Then
$$
                    v_K(d)-2/K\le v(d)\le v_K(d).                  \tag{2}
$$
For any fixed list the inner optimization is finite. For each coordinate of $t$ one only needs the breakpoints $x,d/x,1-x,1-d/x$ from the list that lie in the parameter interval, also $1/2$, and one point between each two consecutive breakpoints including the lower gap from zero. The outer $K$ positions are real variables.

Known evaluations from these arguments include $v(d)=1$ above half, $v(1/2)=1/2$, and [the sharp curve (4)](crossing-threshold.md) for $1/3<d\le(3-\sqrt5)/2$. At $d=q^{-2}$ for integral $q\ge2$ the value is $q^{-3}$ by [crossing coded](crossing-coded.md). The formula does not presume continuity at any of the thresholds.

## 2. The size problem and slack

Put $\mathcal R_d=\{r\in[0,1]^3:r_i r_j\ge d\text{ for }i\ne j\}$ and $F_t(r)=\prod_i P_{t_i}(r_i)$. Let $V$ denote the right side of (1). Equivalently take finite laws on $\mathcal R_d$ with payoff $F_t$. For the minimizer one can first decrease each vector, since every $P$ is nondecreasing. After sorting, if the minimum $x$ is at most $\sqrt d$, decrease the other two to $d/x$. Otherwise decrease all three to $\sqrt d$. Average the resulting law over the permutations of its coordinates. This cannot increase its supremal payoff because the test list is permutation invariant. These symmetrized laws are precisely the ones used in (1).

The inequality $\sup_t\int F_t\,d\mu\ge V$ persists for every probability measure on $\mathcal R_d$. For example, decrease and symmetrize as above, and approximate its one-dimensional law by $K$ equally weighted quantiles. The distribution functions differ uniformly by at most $1/K$, including in the left limits. Each summand defining $G_t$ is the product of a nondecreasing $[0,1]$ function and a nonincreasing $[0,1]$ function. By layer cake on the two functions the error is bounded by the largest discrepancy on any interval, at most $2/K$. This also proves (2) by applying the approximation to finite laws.

A uniform slack statement will be useful. For every fixed $\epsilon>0$ there is some $0<\xi<d/10$ with the following property. For every probability law on $\mathcal R_{d-3\xi}$ there are thresholds $0<t_i<1/2$ such that the integral of
$$
 \prod_i P_{t_i,\xi}(r_i),\qquad
 P_{t,\xi}(x)=
 \begin{cases}
 0 & x<t,\\
 x & t\le x\le 1-t+\xi,\\
 1 & x>1-t+\xi
 \end{cases}                                                       \tag{3}
$$
is at least $V-\epsilon$.

Otherwise take $\xi\to0$ and a weakly convergent subsequence of bad laws on the compact cube. The limit is supported on $\mathcal R_d$. Choose thresholds with payoff above $V-\epsilon/3$ there. Perturb each threshold slightly **downward** to avoid atoms at the threshold and its complement in the corresponding marginal. The perturbed payoffs converge pointwise to the original payoffs as the perturbations vanish, including at the two boundary points by the middle branch of $P_t$. Fix such perturbed parameters with payoff above $V-2\epsilon/3$. For these fixed thresholds the integrals in (3) converge to that payoff. Indeed, outside arbitrarily small strips at the two boundaries the functions agree with the limiting test for all sufficiently small $\xi$, and the masses of the strips are small by the choice avoiding atoms. This contradicts badness. The direction of perturbation and keeping both endpoints in the middle branch are important.

## 3. A common selection on all three axes

Use this fixed $\xi$. At each incidence define its support to be the fine pivot values with normalized degree at least $\xi$. Let $r_i$ be the fraction of these values. By pair injectivity $r_i r_j\ge d_e-2\xi\ge d-3\xi$ eventually. Apply (3) to the empirical law on the entries, with the empty case immediate.

At each vertex draw a uniform fine value independently. Reject the incidence in the zero range of (3), accept unconditionally in the top range, and in the middle range require the sampled value to be in the support. Retain the entries accepted three times. The expected number is at least $(V-\epsilon)|M|$. At a tested pivot a surviving pair involving an unconditional acceptance has overlap at least $\xi^3$, since the two support fractions sum to at least $1+\xi$. For two middle cases the probability of joint acceptance at the pivot is at most the fine degree overlap divided by $\xi^2$. The concentration and diagonal argument of [crossing threshold §2](crossing-threshold.md) now gives one choice meeting the mass bound up to $o(n^2)$ and satisfying the two-arm condition on every tested axis. This proves $v(d)\ge V$. We use fixed $\epsilon$, so no estimate with a diverging inverse support cutoff is required.

## 4. A finite list of arc types

Fix a finitely supported law $\mu$ on $\mathcal R_d$. Take all sizes occurring in it, their complements, and $1/2,1$. Ignore size zero. For large fixed integer $k$ use a type at each size $x\le1/2$ for each half-open circular arc of length $x$ starting at $j/k$, $0\le j<k$. For $1/2<x<1$ use complements of the arcs of length $1-x$. Include the whole circle. Two disjoint sets conflict.

For every independent family write $p(x)$ for the fraction of types accepted at size $x$. There is a law of one threshold $t$ such that at **every** listed size
$$
                       p(x)\le\mathbb E P_t(x)+O_\mu(1/k).         \tag{4}
$$
To prove it use the following three facts.

1. For $x\le1/2$, $p(x)\le x+O(1/k)$ by the cyclic window bound of [crossing threshold §3](crossing-threshold.md). At $1/2$ one may take $k$ even.
2. If $0<x\le y<1/2$, then
$$
                      p(x)/x\le p(y)/y+O_\mu(1/k)                 \tag{5}
$$
after enlarging the independent family to include every type containing an accepted type. This enlargement preserves independence. If there are $s>0$ accepted starts at $x$, there are at least $s+\lfloor k(y-x)\rfloor$ at $y$, by adding predecessors on the cycle. There is no saturation since $s\le\lceil kx\rceil$ and $y<1/2$. This gives (5) using $s/k\le x+1/k$ and the fixed finite positive size list.
3. For $x>1/2$ below one, $p(x)\le1-p(1-x)$, since each complement is forbidden with its small type.

Use the enlarged family's profile. At each listed $x<1/2$ take as the cumulative law of $t$ the running maximum of $p(y)/y$ over $0<y\le x$, clipped at one. Use the same values between listed points and place the remaining mass at $1/2$. By (5) and the first fact the running maximum differs by $O_\mu(1/k)$ from $p(x)/x$. Thus below half $\mathbb E P_t(x)=p(x)+O_\mu(1/k)$. The value at half is always half and the two values at complementary sizes sum to one. This proves (4), also for the original family.

## 5. Realizing the upper bound

On a base entry draw $r$ from $\mu$ and independently choose uniform types of the three specified sizes. For any three independent families at the incident vertices, (4) and independent sampling of its three threshold laws bound the acceptance probability by
$$
                     \sup_t\int F_t\,d\mu+O_\mu(1/k).
$$
Take the types independently across base entries. As in [crossing masks §4](crossing-masks.md) choose a realization attaining that upper bound up to $o(1)$ simultaneously against all assignments. The number of types stays fixed. Use the conflict realization of that note. Thus every simultaneous (H) subtable satisfies this same density upper bound.

Here are details on realizing the required growing tag tables even for unrelated real sizes. For each distinct maximum $z$ of any recipe choose a quasirandom group of order $m_z$ with $m_z/m\to z$ from above for $z<1$, using $m_1=m$. All ratios can be achieved together. Start with the two group orders with incommensurable logarithms from [crossing threshold §4](crossing-threshold.md). For each $z<1$ choose integer exponents giving a ratio of powers just above $z$, with errors tending to zero and ratios below one. Multiply all ratios, including one, by a common product of powers of these two orders clearing all negative exponents. Increase the common powers if needed to leave positive exponents everywhere. Realize these sizes by direct products of the two groups. Their minimum dimensions diverge as both underlying primes increase.

Use $m$ equally spaced tags on the circle. In a recipe with sizes $x\le y\le z$ use $m_z$ consecutive positions starting at each arc's first tag as its ambient tag domain. For an arc of size $u$ within this recipe use the first $\lceil um\rceil$ positions there, including when $u=z$. Every such support differs in normalized measure by $o(1)$ from the prescribed arc. Disjoint types therefore have negligible common support. Use the multiplication table of the group of order $m_z$ on its three ambient domains, with independent random labellings for each recipe and axis. Restrict on the first two axes as just described. On the last axis use **all** $m_z$ positions, which still differ negligibly from the arc of size $z$. The number of fine triples is $\lceil xm\rceil\lceil ym\rceil\ge dm^2$. Ties in sorting are broken in advance. Use the same choices throughout a recipe.

The proof of [crossing threshold §5](crossing-threshold.md) applies to these domains. In detail, at each orientation conflicting recipe pairs cost $o(1)$ on the pivot tags where both can occur. For compatible pairs drop all restrictions inside the ambient domains by box monotonicity and nonnegativity. For a common recipe use the group estimate on its ambient group, and for distinct recipes average the two independent permutations of their ambient label lists by the two successive moment bounds there. All domain sizes are at least $dm$, and all fixed-pair errors tend to zero. This proves (H) on all fine axes. Trim each recipe to exactly $\lceil dm^2\rceil$ entries by hereditary (H). Finally choose the law within any desired tolerance of $V$ and then $k$ sufficiently large. This proves $v(d)\le V$ and finishes the proof of (1).

## 6. Scope

For one or two prescribed axes the corresponding supremum is $d$ up to and including $1/2$, and one above it. For the upper bound at $d\le1/2$ use sizes $(d,1,1)$ with the small axis a tested one and the arc construction of §§4–5. The lower bound is [crossing descent](crossing-descent.md) or [pair overlap](crossing-overlap.md). In the three-axis case (1) is a statement about retaining (H), which is a sufficient criterion for cubic counts. Its upper examples have many witnesses. It supplies no density-only criterion for general partial Latin squares.

## 7. Closed values, including the boundary at one third

With $a=(3-\sqrt5)/2$, the following values follow from (1).
$$
 v(d)=\begin{cases}
 d^{3/2}&0<d\le1/4,\\
 3/11&d=1/3,\\
 d/(1+d-d^{3/2})&1/3<d\le a,\\
 d&a<d\le 1/2,\\
 1&1/2<d\le1.
 \end{cases}                                                       \tag{6}
$$
The only open interval for this list of closed evaluations is $1/4<d<1/3$. Formula (1) applies there as well.

For $d\le1/4$ take $x=\sqrt d$ in the upper test. Each threshold accepts at most $\sqrt d$ there. Taking $t_i=d$ gives the lower bound for all $x$ since the three factors each pay at least their arguments, with product $d^2/x\ge d^{3/2}$. Above $a$ up to half use [crossing overlap §2](crossing-overlap.md) with a slightly smaller fixed floor and the upper test $x=d$. The other open ranges were proved above or in [crossing threshold §6](crossing-threshold.md).

At $d=1/3$ give $x=d$ weight $5/11$ and $x=1/2$ weight $6/11$. Let $k$ count the thresholds at most $1/3$. At $x=d$ the payoff is $k/9$. At $x=1/2$ it is respectively
$$
                        1/2,\quad 7/18,\quad 8/27,\quad 2/9
$$
for $k=0,1,2,3$, since the large size is $2/3$ and every threshold pays $1/2$ on the small size. The weighted value is at most $3/11$, with equality at the two endpoints.

For the converse mix the three thresholds all equal to $1/3$ with probability $9/11$, and all equal to $1/2$ otherwise. Below $x=1/2$ the first choice gives $x$, since $d/x>2/3$. At $x=1/2$ the mixture gives $3/11$. Above $x=1/2$ the second choice gives one and the first gives at least $d^{3/2}$, so the mixture pays at least $3/11$. This proves (6) at the endpoint. As in §1 this is a supremal guarantee. At $d=1/3$ the lower proof passes through the slack statement of §2 for every fixed accuracy. In particular no uniform overlap bound is being asserted at the discontinuities of the two test functions.

# A power number of completions in every direction

Local dense inverse statement, 2026-12-27. The separate audit session proposed putting all six slots in a single dyadic class and gaining a polylogarithmic minimum degree. A small fixed increase in the prime exponent gives polynomial degree in the same argument. The power is small. This is a necessary condition, with no arithmetic contradiction yet.

## 1. Parameters and result

Use [the shift law](three-prime-shifts.md) with $B=N/(\rho M)\le N^{0.29}$. Instead of the earlier $Q$, take
$$
 Q=\left\lceil B^{1/3}N^\kappa\right\rceil,\quad
 0<\kappa<1/300,\quad
 P=|\mathbb P\cap(Q/2,Q]|,\quad R=1+Q^{12}/(NP),\quad s=R^{-1/2}.
$$
For example $\kappa=1/400$ is admissible. Then for large $N$ there exists a nonzero shift $h$, a common subset $J_h\subset A_h$, and a nonempty family of ordered pairs of triples on six distinct primes as in [§6 of the marked result](three-prime-marked-shifts.md). All eight tests there hold on $\nu_{h,J_h}$ and the six local tests hold on $\nu_h$. Every label has $t\le w_{p,a}<2t$ for the **same** $s\le t\le1$, using a half-open dyadic partition starting at $s$ and including any endpoint one. Thresholds for the individual and triple tests are respectively $\gg t$ and $\gg t^3$. For **every** surviving edge and **any** three of its six slots, there are
$$
 \gg {N^{3\kappa}\over(\log(2N))^6} \tag{1}
$$
different completions holding those three labels and this shift fixed, with mutually disjoint sets of complementary prime bases after identifying permutations. The completions retain the same family and all its tests in their original positions. The sign of a local test follows its global sine sign. The triple signs are as in §1 of the marked result.

More generally if $B\le N^b$ with $3/11\le b\le0.29$, it suffices to have
$$
 b/3+\kappa<1/10. \tag{2}
$$
If $M\ge N^{8/11-\delta}$ for small fixed $\delta$, one can take $b=3/11+12\delta+o(1)$ by [the energy theorem](three-prime-energy.md), using strict margins. This permits $\kappa<1/110-4\delta$ when the threshold is positive and $b\le0.29$. For instance $\delta=1/10000,\ \kappa=1/120$ work. This would require $N^{0.025-o(1)}$ completions per projection.

## 2. Establishing a single weight class

Under (2), $Q^{10}\le N$ and $P^3/B\gg N^{3\kappa}/\log^3(2N)$. Also
$$
 {R\over P}\ll
 {1\over P}+ {Q^{10}(\log(2N))^{2}\over N}
 \ll N^{-\epsilon}
$$
for some $\epsilon>0$. Here and below $B\ge N^{3/11-o(1)}$ follows from the main upper bound. The progression estimate in §2 of the shift note continues to give $\max p^2\|\nu_p\|_\infty=o(P)$ using only $B\ll P^3$ and $Q^{10}\le N$. Thus [the small-coefficient test](three-prime-tail.md) still applies, now with an $o(1)$ right side.

Apply that test to the empirical scores restricted to the omitted labels, namely all nonunits and the units of $w<s$. Their total expectation under $\nu$ is $\sum_p D_p\sum_{a\ {\rm omitted}}w_{p,a}^2=o(P)$. Since $D_p\ge1$, the retained squared weight is $(1-o(1))P$. Select one dyadic class as above with
$$
 H=\sum_{(p,a)\text{ in class}} w_{p,a}^2\gg P/\log(2N).
$$
The classes are symmetric under reflection. The number of labels in the class is at most $H/t^2$, at most $1/t^2$ per prime. The total weight is at most $H/t$. Its signed linear expectation with global signs is at least $H$ since $|b_\nu|\ge w$ label by label.

## 3. Endpoint selection and incidences

Follow the maximization proof in [§6 of the marked note](three-prime-marked-shifts.md) within this class, using thresholds $c_0t$ for the original local tests and $c_2t$ in the maximization. **Also subtract $\eta H|J|/r_h$ from the objective**, for a small fixed $\eta>0$. Each of the first two losses is at most its small constant times $H$ by the total weight bound, and the extra loss is at most $\eta H$. The averaged first moment is $\gg H$. At an optimum the individual tests still hold, since the extra term is independent of the labels. Now every retained pair of score values $a=F_{h,I}(x)$ and $b'=F_{h,I}(x+h)$ satisfies $(a+b')/2\ge\eta H$, by deletion of that start.

The pair-cube argument supplies a lower bound $\gg H^3$. To control repeated primes, use the exact Newton identity at each endpoint. At a score value $a$ the absolute error between $a^3$ and the sum over ordered distinct bases is at most $3|a|P/s^2+2P/s^3$, since each local score has absolute value at most $1/s$. On a retained pair
$$
 a^3+(b')^3\ge\eta H(a^2+(b')^2),\qquad
 (a^2+(b')^2)^{1/2}\ge\sqrt2\eta H .
$$
Thus the sum of the two absolute errors divided by the combined pair cube is
$$
 O_\eta\left({P\over s^2H^2}+{P\over s^3H^3}\right)=o(1),
$$
since $H\gg P/\log(2N)$ and $s^{-2}=R\ll P N^{-\epsilon}$. This relative estimate is the reason for the extra term in the objective. An absolute error bound $O(P^2s^{-3})$ would unnecessarily require $b/3+\kappa<3/31$.

The deletion of weak signed triple tests with threshold $c_1t^3$ costs $O(c_1 H^3)$ by $(\sum w)^3\le H^3/t^3$. The triple squared weights sum to at most $H^3$, whence Cauchy–Schwarz and sampling give distinct same-bin, same-sign incidences $(e,h)$ of total weight
$$
 \sum_{(e,h)}d_h\prod_{i\in e}w_i\gg H^6/B .
$$
Here $H^3/B\gg N^{3\kappa}/\log^6(2N)$ ensures the diagonal is negligible. The original signed integer $\Delta$ is nonzero, satisfies the same congruences after reflection, and has magnitude at most $Q^{12}/(2N)$. The ambient sum of weights over all edges without shift requirements is
$$
 \ll {Q^{12}\over N}\left(\sum w_i^3\right)^2
 \ll t^2 H^2 Q^{12}/N,
$$
where the coefficient sum ranges over the class and the completion count is unchanged.

## 4. Simultaneous pruning

Set $m_0=c_3\min(1,H^4N/(Bt^2Q^{12}))$. Remove the zero shift and shifts with $r_h<c_4m_0\rho M$. Iteratively delete any edge of remaining shift mass below $m_0$ and any three-slot assignment at a fixed shift with weighted completion sum below $c_5(H^3/B)u_J$, using the projection weight $u_J$ of the earlier note. These operations preserve a positive proportion of the incidence weight for small constants. Indeed the mass deletions cost $O((m_0+c_4m_0+1/(\rho M))t^2H^2 Q^{12}/N)$, and
$$
 m_0\gg {c_3\over R\log^4(2N)}
$$
since $H\gg P/\log(2N)$, $P^3/B\gg1$ and $t\le1$. In particular $1/(\rho M)=B/N=o(m_0)$. All projection deletions cost $O(c_5H^6/B)$ by summing $u_J^2\le1$ with total at most $H^3$ per projection over assignments, and $\sum d_h=1$. The argument charges each edge or assignment at most once in its respective deletion.

Every surviving $u_J\ge t^3$, every complementary weight at most $8t^3$. Consequently the unweighted degree in every direction at every remaining incidence is $\gg H^3/B$. Complementary triples have pairwise distance strictly below $1/N$ after the fixed reflection, so distinct ones share no prime after identifying at most six permutations. This proves (1).

## 5. Arithmetic target

With $\delta=1/10000,\ \kappa=1/120$ the remaining question is whether such a minimum-degree family can occur with these six marked prime squares, the common restricted endpoint law, and the same small signed integer across all projections of each edge. Different edges need not have the same integer. The conclusion alone is not an upper bound on the degree. It does not extend to Sidon sets at the polylogarithmic scale.


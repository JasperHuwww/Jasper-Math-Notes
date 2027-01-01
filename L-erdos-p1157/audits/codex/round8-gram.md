# Round 8 — A repair for exceptional letters in the three-product argument

2027-01-01. Independent hand audit of BES §§12.1129–1136. All statements below concern a **full Latin table** with two signs. Refer to [three-gram](../../three-gram.md) for notation. This is a proposed proof, without formal verification.

**Finding.** I cannot justify the exceptional-letter estimate at the end of §8 as written. The gap concerns the standalone bound for $U$ in (10) and the analogous step for $U_X+U_Y$ in §9. I get both headline estimates (11) and (9), with the original error and the needed equality consequences, by retaining slack from (12). This repair does not assert the separate upper bound for $U$ in (10) with its stated rate.

## 1. Location of the issue and checks before it

Put $\lambda=n^{-1/6}$ and $e=Q+\lambda$. It suffices to work with $Q\le1$. A large **incidence** has $u_i(p)\ge\lambda n$. An exceptional **letter** has $|d_x|>\lambda n$. These conditions are different. On entries containing an exceptional $x$, the last display in §8 bounds $C_X^2-d_x^2$ from above using **all** $u_i$. On the matching at $x$ the total $u_X$ is small in aggregate by §7. However, the small $u_Y,u_Z$ at these same entries are on other matchings. The naive count $O(n/\lambda^2)\cdot\lambda n$ is only $O(n^2/\lambda)$ before dividing by $n^2$. A first-moment bound gives $O(1)$ after division. Neither gives $O(e)$. Even Cauchy applied directly to the mixed term gives $O(\sqrt\lambda)$ from the small squared mass. This is a missing implication, not a counterexample.

I checked the following inputs independently.

* The same-colour count with the self comparison included contributes the extra $1$ in the two-cross count. Adding two orientations and subtracting the third gives (2). For (3), take two rows. At a fixed column where they agree, count the two opposite and the two same crosses by $1$ minus the number of crosses agreeing with the common sign. On summing over columns and subtracting the symbol analogue, the terms with just one specified cross cancel in pairs by reversing a row-column incidence. Equivalently, writing $b,c$ for the signs at this column and $d,e'$ for the other crosses, the contribution is $-(b+c)(d+e')/4$. The same-row products cancel under the matching bijections, leaving half the difference of the two row inner products. Diagonal terms vanish.
* The mixed Gram expansion and the operator norm four in (4) are correct. For $Q=B=0$, (2) gives $C_i=2-a_p d_i$ and hence $U=S$ after summing, so the exact Hadamard assertion also holds. In (7), the coefficients of $B+Q$ and $S$ after Young's inequality are at most $11.5$ and $25/16+5/(2n)$ respectively. Thus every Gram or mixed product row has squared norm $O(n^{5/2})$ for $Q\le1$.
* Summing the two-cross identity on one matching bounds its total $u_i$ by $O(n^{3/2})$ plus its total $q_i$. Lines with $q_i$ sum above $n^{3/2}$ thus cost $O(Qn^2)$ in $u_i$ altogether. On the other lines the double-large count is $O(n^{3/2}/\lambda^2)=O(\lambda n^2)$. In each projection the absolute cost at large starts is $O(n^{-1/4}/\sqrt\lambda)=O(\lambda)$ in normalized units, using distinct second letters, the row norm above and Cauchy. Reversal covers large final ends. The cap $(1+\lambda)n/2$ at nonexceptional pivots and the matching bound at exceptional pivots give $2T\le H+O(e)$ as stated.

## 2. A quantitative near-parallel estimate

For the $X$ rows of $f$, put $a_{xt}=\langle f_x,f_t\rangle/n$. For every subset $W\subset X$ the number of ordered distinct pairs touching $W$ with $|a_{xt}|>0.98$ is
$$
                        O(|W|+Qn).                                      \tag{A}
$$
This uses only the actual same-hit count. No extremal hypothesis is used.

Indeed, the number of agreements on $g$ of rows $x,t$ is at most
$J_Z^X(x,t)+2\,\operatorname{dist}(f_x,f_t)$.
At each common symbol the two actual columns are tested, and each list of columns is a permutation. Call a pair costly if $J_Z^X\ge n/10$. There are at most $10Qn$ ordered costly pairs. Let $D$ consist of their endpoints.

First work on any induced vertex set $V$. Among pairs at $f$ distance at most $0.02n$, discard the costly pairs. Each remaining pair has $g$ distance from negation at most $0.14n$. Two different neighbours of a vertex in this graph therefore have $f$ distance at most $0.04n$ and $g$ distance at most $0.28n$. Their hit cost is at least $(1-0.28-0.08)n$. For any graph, the count of ordered pairs joined by a walk of length two, including returns, dominates its ordered edge count. At a nonisolated vertex use the average of its neighbours' degrees as a lower bound, then sum and apply $a/b+b/a\ge2$ per edge. This bounds the number of near-equal ordered pairs on $V$ by $O(|V|+Qn)$ even after restoring costly pairs. Apply the walk estimate again to the pairs at distance at most $0.01n$ from negation, whose two-step pairs are near-equal. This gives the same bound on $V$ for the absolute-correlation graph.

Take $V=W\cup D$. For edges from $W$ to the complement of $V$, any vertex has at most two such neighbours of each relative sign. Among three of the same relative sign some pair agrees on $g$ at least $n/3$ times, and has $f$ distance at most $0.02n$, making it costly. This proves (A). The column statement follows by interchanging $X,Y$.

## 3. Paying for the exceptional mixed terms

Write $W_X,W_Y,W_Z$ for the exceptional letters. Each has size $O(\lambda^{-2})$. Define $R_X$ as $n^{-2}$ times the number of ordered opposite comparisons at $Y$ or $Z$ whose starting $X$ letter lies in $W_X$ and **both ends are small at the pivot**. Define $R_Y$ cyclically using the column projection (pivots $X,Z$). Let $R=R_X+R_Y$. Count a comparison twice if the two projections qualify. Put
$$
       G_f=\mathcal E_f-(U_X+U_Y)/2.
$$
From (12) and its column analogue, retaining the slack instead of replacing all absolute correlations by one, we have
$$
 G_f\le B_X+B_Y+2B_Z-2(H_X+H_Y+2H_Z)-0.02R+O(e).                 \tag{B}
$$
Each ordered event in either projection has coefficient one after averaging. Those large at either end have negligible projected cost by §1. Among the small events counted by $R_X$, (A) permits at most $O(n(|W_X|+Qn))$ events with $|a_{xt}|>0.98$ since each pair has at most $2n$ choices of matching. The normalized error is $O(e)$. All other such events save at least $0.02$ each in the unnormalized count. The column argument is identical.

I obtain the companion bound
$$
        U_X+U_Y\le s_X+s_Y+4H+0.02R+O(e).                         \tag{C}
$$
On entries without exceptional letters use the expansion in §9. The pure quadratic term is $8((u_X-u_Y)^2+u_Z^2)$ after removing $q$ at normalized cost $O(Q)$. The part below the cutoff has squared mass $O(\lambda)$ and the large part costs at most four times its mass in $H$ up to $O(e)$. The mixed terms with line sums cost $O(\lambda)$.

On every remaining entry choose one exceptional letter by a fixed rule. Products involving that letter as an actual matrix index have total squared cost $O(n^{5/2}/\lambda^2)=O(\lambda n^3)$ by §1. If the chosen letter is $z$, this pays for both products. For a chosen $x$, only $C_X$ remains. Write $L_p$ and $l_p$ for the sums of large and small $u_i(p)$ over the three pivots, $q_p=\sum_i q_i(p)$. Equation (2) gives
$$
\begin{aligned}
 C_X^2-d_x^2
 &\le 4n(1+L_p+q_p)+2l_p |C_X-a_p d_x|\\
 &\le 4n(1+L_p+q_p)+4|d_x|l_p+4l_p(1+L_p+l_p+q_p).
\end{aligned}
$$
The last product costs $O(\lambda n^3)$ after summation since $l_p\le3\lambda n$ and the total first moments are $O(n^2)$. The first term contributes $4$ times the corresponding part of $H$, up to $O(e)$ after normalization. For $4|d_x|l_p$ use the following partition.

1. If $|d_x|>n/200$, there are only $O(1)$ such letters. Use $l_p\le3\lambda n$ on their $O(n)$ entries. The same estimate applies on the column side.
2. On the other entries with chosen $x$, the $X$ pivot costs $O(e)$ by the exceptional matching bound. At pivots $Y,Z$ omit partners large at the other end. There are $O(n/\lambda)$ large ends altogether. Each such end has at most $|W_X|$ partners with their $X$ letter in $W_X$, so the omitted count is $O(n/\lambda^3)=O(\lambda n^2)$.
3. All remaining terms are counted by $R_X$, and $4|d_x|/n\le0.02$. For chosen $y$ use $R_Y$. This proves (C).

Combining (B) with half of (C) and the line identities yields
$$
     \boxed{\mathcal E_f+S+2H_Z+0.01R\le4+O(Q+n^{-1/6}).}          \tag{D}
$$
The argument for $Q>1$ uses (7), $S,B\le3+Q$ and $R\le2B$. Summing the three rotated inequalities and using $2T\le H+O(e)$ proves (9). This route keeps the original cutoff for $H$.

**Equality.** If $\mathcal E_f\to4$ and $Q=o(1)$, (D) gives $S,H_Z,R=o(1)$. In particular (C) reduces to the bound required in §9 with $o(1)$ error. Both original projected upper bounds must now be tight, and so must the bound for $U_X+U_Y$. The signed slack on small events at $Z$ forces both row and column inner products to approach $-1$ outside $o(n^2)$ ordered events. At $Y$ the row product approaches $+1$ on small events and likewise for columns at $X$. Since the large $Z$ mass vanishes, this gives exactly the input to the quartet argument. It is not necessary to assume the standalone estimate in question.

**What holds separately.** Without spending any projected slack, the same expansion proves $U\le S+6H+O(Q+\sqrt\lambda)$ and $U_X+U_Y\le s_X+s_Y+4H+O(Q+\sqrt\lambda)$. For the exceptional mixed term use $\sum l_p^2\le3\lambda n\sum l_p=O(\lambda n^3)$ and $\sum d_{x(p)}^2=O(n^3)$, then apply Cauchy. All other terms are already controlled. Off the exceptional set the three-product quadratic term is at most $12\sum u_i^2$, costing $6H$ there up to $O(e)$. Thus even without (A)–(D) the basic limiting argument works with an $O(n^{-1/12})$ error in place of $O(n^{-1/6})$ when $Q\le1$. The coupled proof above retains the sharper rate for the headline bounds.

## 4. Downstream checks and limits

I traced the dependence on (11) in [one-board quartets](../../one-board-quartets.md), [majority board](../../majority-board.md) and [last board](../../last-board.md). The following are the main checks. I did not repeat the separate complete-case argument in §12.1134 or check every equivalent formulation of erased transport.

* For a vanishing tolerance, (A) gives the needed $o(n)$ incidence on small vertex sets. The cross-board version follows by two-step walks on the bipartite graph, using (A) on each side and the same three-neighbour exclusion. For the cancellation in one-board §2 it matters that the **queried column** is good. The $O(n)$ possible near-negative pairs have total Hamming errors $o(n^2)$. Removing $o(n)$ columns yields a bound uniform in every good column, and the good symbol lists lose $o(n)$ entries each. The saturation argument then has $4(H_X+H_Y)=8n^{-3}\sum (u_X-u_Y)^2+o(1)$. The upper bound on the degrees is $(1/2+o(1))n$ uniformly since $S=o(1)$. Any surviving positive mass forces $\Omega(n)$ near-parallel pairs between boards at bad letters, contradicting the cross-board bound.
* In one-board §5 one can take the correlation threshold $\delta$ and the sparse-pair frequency $\gamma$ with $\gamma/\delta^2\to0$, keeping the earlier errors negligible by a slow diagonal. There are $O(n/\delta^2)$ high-correlation pairs, so they contribute $o(n^2)$ sparse occurrences. In the remaining case (4) predicts equal opposite readings at $(1/4+o(1))n$ other columns. At least $n/8-\gamma n$ per such pair must be unretained. Summing **per pair** avoids paying for the same unretained event multiple times. For §7 the additional close-pair test at the sum of the two error tolerances is necessary. It is included in the draft. The singleton sets must stay fixed during cleaning. The bounded degrees allow removal of neighbours of bad endpoints. In §8 at most one dependence survives at each symbol quartet. This permits solving for the two symbol bits in a fixed order even when the two involved quotient cells differ.
* For majority §1 the size of the positive region of a predictor follows from a balanced row factor in (4), and from signed cut discrepancy in (5). Factor agreement localizes errors on each individual matching, where an arbitrary $o(m^2)$ exceptional set alone would not suffice. The quantitative constants also check out. With $\lambda+\Delta<1/512$ the proposed $\eta=38\lambda+\epsilon+\Delta/2$ gives $1-\lambda-4\eta>1/2$, and $9\lambda+4\eta\le512(\lambda+\Delta)$. In §2 the sign change absorbs the $q$-dependence into $p$ **only** on symbols where the other board ignores $p$. In §3 column saturation plus confinement of the Gram differences forces saturation on the original row quartets.
* For last-board §2, if $\mu>9$ is an eigenvalue of $hh^\top/n$, then $(\mu-4)^2\ge\mu$. The total squared mass of the removed singular values is therefore $o(n^2)$. Intertwining with the truncated matrix and restoring the tail using the norm-four bounds on $W,V$ is justified. Independence in (6) is the uniform product of quotient indices after filling, not the distribution of an actual matched pair. In §3 the physical blocks are $4D^\pm$, so division by $16$ gives precisely $m(1\pm a_n)/2$ on the Gram diagonal at leading order. There is no uniform product-bit conclusion as $a_n\to0$ from this argument.

These are dependency checks at the level of a hand proof. The result remains conditional on the extremal and small-witness hypotheses. No exclusion of these quotient systems in unbounded order follows.

## 5. Finite tests

[Independent Python script](round8-gram.py) uses the triples of the actual Latin table directly. With assertions enabled, 614 instances passed. These comprise all 16 and 512 colourings of the cyclic tables of orders 2 and 3, 64 seeded tests of orders 4–7, and all 22 subset twists on one choice of normalized odd board at each quotient order 1, 2 and 4. The tests include (1)–(3), the energy identity, (7), the absence of same hits on the lifts, and the exact energies of all three boards there.

For the brute-force subtests I used the exact count $n^2Q=12N_6+2N_7$ where $N_b$ counts monochromatic sets of four triples on exactly $b$ letters. Each part must have at least two letters, since a single letter forces four distinct letters in each other part. Thus the sizes are $(2,2,2)$ or a permutation of $(2,2,3)$. In the first case each of the three directions gives two matched pairs in both orders. In the second the two smaller parts form a full rectangle, and the only possible pivot is the repeated letter of the larger part. A pivot in one of the smaller parts would require all four pairs across the other two parts on just two letters each. This also explains why the upper bound $12N$ in the draft is safe. Finite tests do not certify the error terms in §§2–3.

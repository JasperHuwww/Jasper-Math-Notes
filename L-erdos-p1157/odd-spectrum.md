# A single negative threshold for all sufficiently long odd reversals

[PROOF, provisional hand proof, 2026-12-29] Use the notation of [signed six spectrum](signed-six-spectrum.md) with $Y$ the prescribed boundary part. No half-density hypothesis is used.

## 1. Statement

Let $|E|\ge\delta n^2$, $\min C=o(n^3)$. For every fixed $\delta>0$ there is $\theta>0$ depending only on $\delta$ with the following implication. Write $r_n$ for the number of eigenvalues at most $-\theta$ on $\Gamma_1$. It suffices to assume
$$
     \lim_{k\to\infty}\limsup_n
           \sum_{k<i\le r_n}\sigma_i(G)^2=0 .                     \tag{1}
$$
This includes bounded $r_n$. For every sufficiently large fixed odd $j$, the table supplies $\Omega_j(n^{j+1})$ distinct supports for integer relations of length $2j$ with two distinct boundary vertices in $Y$. The support has $2j$ different cells and $3j+1$ vertices. Both the minimum sufficient length and the lower constants here can depend on the sequence. One may instead use $\Gamma_2$ with the same threshold by exchanging $X,Z$.

More precisely, use the matching at each symbol $t\in Z$ from $X$ to $Y$. Take an initial row $p$ and a word of $j$ symbols. Traverse it forward and in reverse order from $p$, alternating matching and inverse in each walk. We count simultaneous definition with different final $Y$ vertices. For odd $j$, both walks are required. No claim is made for $j=3$ under just (1) at this one threshold.

## 2. Spectral expression

Write $\Gamma=\Gamma_1$ and let $R$ be orthogonal projection onto functions of the row in $X\times Y$. Use the arrays $B_p(U)$ of [signed six §2](signed-six-spectrum.md). For odd $j\ge3$ define
$$
      K_j(U)=\mathbb E_p\langle B_p(U),\Gamma^{j-2} B_p(U)\rangle .
$$
Thus $K_3(U)=\mathcal K(U)$. As $\Gamma 1_{\{\text{row}=p\}}=B_p(G)/n$,
$$
      K_j(G)=\operatorname{tr}(R\Gamma^j).
$$
This counts simultaneous definition in $n^{j+1}$ units. Indeed a step sends $(a,b)$ to $(r,s)$ at $t$ with $P_s a=P_b r=t$. To finish at row $p$ from that same row the initial column must be the endpoint of the reversed word. The equal-output contribution is $\operatorname{tr}(\Gamma^j)/n=o(1)$ by [crossed spectrum (6)](ramsey/crossed-spectrum.md) and [grid crosses](ramsey/grid-crosses.md). Those two inputs apply to the unweighted table by the small box assumption, for every fixed odd $j\ge3$.

Outside $O_j(n^j)$ further words with starting row, the $j$ symbols are distinct and the two alternating paths have no vertex coincidences other than the initial $p$ and the prescribed uses of each symbol. For any equality on the two matching sides compare the two sets of letter slots already used. They are initial or terminal intervals, differing except at the common start, at the two ends already treated, or when comparing a vertex position to itself. For different sets freeze all but one slot in their symmetric difference. Its path value at the comparison is injective in that symbol, by Latin uniqueness and the fixed later partial injections. This proves the claimed error. Subtract the alternating sums of the two paths starting with plus. Every symbol occurs with the same sign in both sums since $j$ is odd. The result is the difference of the two endpoints. There are boundedly many orders per support at fixed $j$. Also, a fixed cell at a specified slot leaves at most $n^{j-1}$ choices, by giving the other letters and recovering $p$ backwards. Thus there are $\Omega_j(n^2)$ cell-disjoint relations.

Let $H_k,R_k$ denote the singular head and tail of $G$. On a subsequence with convergent fixed squared singular values $a_i$, the mixed contribution tends to zero as $n\to\infty$ then $k\to\infty$. In fact it is at most
$$
                     2\sqrt k\,\sigma_{k+1}(G) .                    \tag{2}
$$
The matrix of $B_p(H_k)$ has normalized nuclear norm at most $\sqrt k$ and $B_p(R_k)$ has normalized operator norm at most $\sigma_{k+1}(G)$. On matrix inputs $\Gamma$ averages transposition and multiplication on both sides by partial permutations, and therefore contracts both norms. Use $ka_{k+1}\to0$.

By (7) of signed six applied to the eigenvalues at most $-\theta$,
$$
           K_j(R_k)\ge -\theta^{j-2}
                                 -\sum_{k<i\le k+r_n}\sigma_i(G)^2 .
                                                                    \tag{3}
$$
The tail sum vanishes in the iterated limit under (1), since its indices beyond $2k$ can be shifted back by $k$ at increasing cost and the band $(k,2k]$ has limiting mass at most $\sum_{i>k}a_i$.

## 3. Uniform control of the degree on the weighted crossings

The central estimate is that for some $d=d(\delta)>0$,
$$
 \liminf_{k\to\infty}\liminf_n K_j(H_k)\ \ge\ c_* d^{j-3}
                          \qquad(j\ge3\text{ odd}),               \tag{4}
$$
with $c_*>0$ independent of $j$. The only use of (1) will be after this estimate. The constant $c_*$ may depend on the fixed-mode profile. For uniformity over the original sequence we discuss the choice of constants below.

Let $0<c\le1$ be the lower bound for $S(G)$ from [internal reversals §2](internal-reversals.md) at density $\delta$. Set
$$
       \alpha=c/3,\quad\beta=c/100,\quad d=c^3/16 .
$$
Take the partition, bounded row average $W=\Pi G$, $q_1$ and clipped heads $V_k$ of [signed six §3](signed-six-spectrum.md) at sufficiently small accuracy $\epsilon=\epsilon(c)$. Thus $S(W)\ge99c/100$, $\sigma_1(G-W)\le 5\epsilon$ and $\|V_k-W\|_1\le6\epsilon$ for large orders at each fixed $k\ge k_1$. In particular the degree function
$$
       D(a,b)=(\Gamma 1)(a,b)=\mathbb E_t 1_{B_b}(t)G(a,t)
$$
differs in mean absolute value by at most $5\epsilon$ from $D_W$ defined using $W$. This follows by testing the operator difference on the symbol indicator for each $b$.

Recall the weighted pairs from the proof of (9) of signed six. At fixed $p,t$ group eligible labels $b$ with $p\in A_b,t\in B_b$ according to the class $C$ of $r=T_b t$. Discard classes of size below $\beta n/q_1$ and lists of size $l_C<\alpha|C|$. Each ordered pair $b,s$ from one retained list has mass $1/(n^3 l_C)$, making a subprobability. Write $a=T_s t,z=P_b p,w=P_s p$. With this law the integral of
$$
                       W(a,z)W(r,w)
$$
is at least $(S(W)-\alpha-\beta)^2\ge(97/150)^2c^2$. The pair of grid vertices linked in $\Gamma$ is $(a,b),(r,s)$. At **each fixed** $(a,b)$ this integral has mass at most
$$
                      D_W(a,b)/(\alpha n^2).
$$
Indeed choose $r$ in the class of $a$, which fixes $t=P_b r$ and $s$ at $a,t$. Drop $W(r,w)$ and extend the sum over $p$ to all $p\in A_b$. The remaining sum of $W(a,P_b p)$ is exactly $n D_W(a,b)$, independent of $r$. Multiply by $|C|/(n^3\alpha |C|)$. This degree bound holds before the change of kernel.

Prune vertices of current row sum below $d$ from $\Gamma$, retaining the induced symmetric submatrix $P$, extended by zero. The normalized sum of original degrees on removed vertices is at most $2d$ by symmetry. Thus the loss from removing $(a,b)$ costs at most $(2d+5\epsilon)/\alpha$. Only this endpoint is required to remain.

Under the weighted law each crossed position has atom at most $1/(\alpha n^2)$ by [internal reversals §2](internal-reversals.md). Thus switching both factors to $V_k$ costs at most $12\epsilon/\alpha$. Choosing $\epsilon$ small leaves at least $c^2/32$ of the integral with $(a,b)$ retained. The weights on records are bounded by $q_1/(\alpha\beta n^4)$. Return to ordinary weights using nonnegativity. For $f_p=B_p(V_k)$ and $g_p=\Gamma f_p$, we have proved
$$
         \mathbb E_p\int_{\operatorname{supp}P} f_p g_p
                   \ \ge\ m_0:=\alpha\beta c^2/(32q_1) .            \tag{5}
$$
Here the support means the surviving vertices, and the integral is in full grid units.

## 4. Extending by any even number of steps

Let $j=3+2l$, and $u_p=1_{\operatorname{supp}P} f_p g_p$. Since both factors are between zero and one and $0\le P\le\Gamma$ entrywise,
$$
 \begin{split}
 K_j(V_k)
    &=\mathbb E_p\langle g_p,\Gamma^{2l} f_p\rangle\\
    &\ge\mathbb E_p\langle u_p,P^{2l}u_p\rangle
      =\mathbb E_p\|P^l u_p\|^2
       \ge d^{2l}\left(\mathbb E_p\int u_p\right)^2 .
 \end{split}
$$
In the last inequality use $P^l1\ge d^l$ on the surviving vertices, then Cauchy. There is only one price for restricting to the row classes, independent of the number of additional steps. The lifting $U\mapsto(B_p(U))_p$ is an $L^2$ contraction by partial permutations. Hence returning from $V_k$ to $H_k$ costs at most $2\|V_k-H_k\|_2$, negligible in the iterated limit. This proves (4) with $c_*=m_0^2$.

Now choose $\theta=d/2$. By (2)–(4), on any subsequence with convergent fixed profile, at each fixed odd $j\ge3$,
$$
                 \liminf_n K_j(G)\ge c_* d^{j-3}-\theta^{j-2} .    \tag{6}
$$
In particular the bound is positive for all sufficiently large odd $j$ on that subsequence.

There is one further quantifier issue since the sufficient length just obtained can depend on the subsequence. For the actual nonnegative input, at any fixed odd $i\ge3$ and $l\ge0$,
$$
 K_{i+2l}(G)\ge b^{2l}(K_i(G)-2b)_+^2\qquad (0<b<1).               \tag{7}
$$
Indeed use $f_p=B_p(G)$, $g_p=\Gamma^{i-2} f_p$ and prune at $b$. On removed vertices $g_p\le\Gamma 1$, costing at most $2b$ in their integral, so the preceding extension proof applies. If the conclusion failed, there would be arbitrarily large fixed odd $j$ with $\liminf_n K_j(G)=0$. Taking $b$ arbitrarily small in (7) lets one choose orders tending to infinity on which $K_i(G)\to0$ simultaneously for **every** fixed odd $i\ge3$. Explicitly at the $m$-th choice take such a $j\ge2m+3$, use $b=1/(4m)$, and choose a large order with $K_j(G)<b^{2j+2}$. Extract convergence of all fixed singular values. This contradicts (6), resolving the issue.

## 5. Scope

For the unweighted grid operator the threshold in (1) is a single fixed negative number, with no need for the spectral condition at smaller absolute values. The tradeoff is the unspecified first sufficient length. The result uses neither a rate in the subcubic box hypothesis nor a spectral criterion on the positive side of $\Gamma$. In the half regime the distinct-output conclusion for every fixed odd length at least five is already available by [five reversals](five-reversals.md) under its stronger table hypotheses.

The threshold $d$ is uniform in the profile because the pruning in §3 is done **before** paying for same-class lists. Simply pruning at the unweighted lower bound in (8) of signed six would give a threshold depending on the compact profile. We have no proof of (1) without an extra hypothesis on the table.

[DATA] [Checks](code/check_codex_odd_spectrum.py) test 2,248,398 actual word starts on 54 boards, the degree estimates at 1,134 endpoints, 2,340 extension inequalities and 936 even-step comparisons, including 50 proper nonempty pruned vertex sets. These use exact integer or rational arithmetic. The tests do not establish the asymptotic graph removal input or the order of the limiting quantifiers.

**Continuation.** [Stationary reversals](stationary-reversals.md) gives another criterion using only eigenvalues arbitrarily close to $-1$ after normalizing the degrees. [Ternary reversals](ternary-reversals.md) gives an equivalent discrete obstruction to eventual positivity.

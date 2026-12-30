# Tests on growing families of overlay labels

[PROOF, local, provisional] Work in the one-colour half regime and initially assume $N=o(n^2)$ where $N$ counts actual four-edge sets on at most seven points. By [activation cap §4](activation-cap.md) we may delete $o(n)$ labels in each part so that all retained matchings have size $n/2+o(n)$ and each two distinct retained matchings have only $o(n)$ both-positive angles in their overlay, uniformly. The matchings themselves still use the original square. A diffuse marginal on a label means atoms $O(1/n)$, and on a pair it means $O(1/n^2)$.

## 1. Separation on the matched groups

Suppose $b,c,c'$ have diffuse $(b,c)$ and $(b,c')$ separately, that $c\ne c'$ are holes at $b$ in $H$, and that $g_c$ and $g_{c'}$ agree up to $o(n)$ positions in mean on $A_b=\{p:F(p,b)=1\}$. Then in probability
$$
                   \frac16-o(1)\le d(g_c,g_{c'})\le\frac13+o(1).
                                                                    \tag{1}
$$
This includes any two distinct symbol positions of the same group of [four options](../four-options.md) under these marginal bounds. The row version follows by duality.

The upper bound is [activation cap §4](activation-cap.md). For the lower bound write $r(c,d)=\langle g_c,g_d\rangle$ and $t(c,d)=\langle h(\cdot,c),h(\cdot,d)\rangle$. For every two distinct retained symbols,
$$
                        2r(c,d)+t(c,d)\le1+o(1) .                \tag{2}
$$
Indeed in the overlay of the two matchings the numbers of common rows and common middle labels are $n(1+r)/4+o(n)$ and $n(1+t)/4+o(n)$. Use (3b) of the cited note.

For fixed $r_0>2/3$, every retained $c$ has only $O_{r_0}(1)$ retained partners $d$ with $r(c,d)\ge r_0$. Otherwise take a growing list of distinct partners, ignoring $c$ itself. The average of their $g$ columns projects on $g_c$ with coefficient at least $r_0$, while the average of their $h$ columns projects on $h(\cdot,c)$ with coefficient at most $1-2r_0+o(1)<0$. Average (2) over two independent choices of partner, allowing repetitions at negligible cost. Projection gives
$$
                         2r_0^2+(2r_0-1)^2\le1+o(1),
$$
which is impossible.

For a fixed such pair at distance at least $\eta>0$, its difference set has size at least $\eta n$, so only $o(n)$ indices $b$ can have $A_b$ meeting that set in $o(n)$ positions, uniformly by the cut bound on $F$. For pairs at distance less than $\eta$, (2) gives $t(c,d)\le-1+4\eta+o(1)$. The number of $b$ with both symbols missing is then at most $(\eta+o(1))n$ by degrees. Trim the original agreement to a uniform vanishing tolerance. Sum these bounds over the $O_{r_0}(1)$ partners per $c$, using the diffuse $(b,c)$ law. Send $\eta$ to zero at fixed $r_0$, proving (1).

## 2. A lower bound from the internal indices of an outer triple

Assume $K_3^Y=o(1)$ without assuming active agreement. For a uniform triangle as in [activation cap](activation-cap.md) write $Q=Q_Y(a,b,c)$. Then
$$
                         Q\ge 1/5-o(1)\quad\text{in probability}.  \tag{3}
$$
We sharpen this in §3. Given the outer triple let $S$ be its $m$ internal indices $s$. They are distinct, and $m\to\infty$ in probability by [three reversals §3](../three-reversals.md). Put
$$
 U=\{p\in A_b:g(p,c)\ne g(a,L(p,b))\},\qquad V=P_b U,
$$
where $P_b$ is the actual matching from $A_b$ to $B_b$. We have $|U|=|V|=(1-Q)n/4+o(n)$ by the degree bound and definition. For all but negligible probability of the outer sample the following estimates hold in mean over the uniform $s\in S$:
* The $s$-matching has $n/4+o(n)$ rows in $A_b$ and $n/4+o(n)$ outside. The same holds for symbols relative to $B_b$.
* It has only $o(n)$ rows in $U$ and $o(n)$ symbols in $V$.
* Only a vanishing fraction of $S$ was deleted in the initial trimming.

The first assertion uses the diffuse $b,s$ law on a uniform triangle and cut discrepancy, the second both tests in [reverse words (6)](../reverse-words.md), and the last the diffuse $s$ marginal. The unconditional errors descend to conditional mean errors by Markov. All subsequent estimates can be taken along any sequence of outer triples on these good events with a common slowly vanishing tolerance. Discard the exceptional labels and edges meeting $U,V$ at negligible normalized cost. The two sides of the matchings now each have two regions
$$
 \begin{array}{c|c|c|c}
       & X & Z & \text{size divided by } n\\ \hline
   1 & A_b\setminus U & B_b\setminus V & (1+Q)/4+o(1)\\
   0 & X\setminus A_b & Z\setminus B_b & 1/2+o(1).
 \end{array}
$$
Each region has $n/4+o(n)$ endpoints per matching in mean. In particular $Q\ge-o(1)$.

For two independent internal labels let $P,R$ be their common row and symbol counts. By Cauchy–Schwarz on the two regions,
$$
               \min(\mathbb E P,\mathbb E R)/n
                   \ge 1/(4(1+Q))+1/8-o(1).
$$
Repetition costs $o(1)$ in normalized estimates. By the two-matching overlay bound $2\mathbb E P+\mathbb E R\le n+o(n)$, which gives (3).

## 3. A weighted version

In fact
$$
                          Q\ge0.2016-o(1)\quad\text{in probability}. \tag{4}
$$
Use the trimmed matchings of §2. Write $p_x,q_z$ for the probabilities of membership at $x,z$ in the matching of a uniform remaining internal label. Use edge measure $\mu$ giving each matched pair weight $1/n$ and averaging over that label. Its total mass is $1/2+o(1)$. For any weights $0\le w_x\le2$,
$$
         \int w_x (p_x/2+q_z-1)\,d\mu(x,z)\le o(1).              \tag{5}
$$
Indeed sample a second independent matching. Conditional on the edge at $x,z$ in the first, the probability of both its endpoints in the second is at least $p_x+q_z-1$. Given $x$ common, at most one of the symbols at $x$ in the two matchings belongs to the other matching, apart from the $o(n)$ exceptions in mean. Thus the same weighted count is at most $\sum_x w_x p_x^2/(2n)+o(1)$ by exchanging the two matchings. This proves (5). The dual estimate holds with $p_x,q_z$ exchanged. Deleting edges cannot create a both-positive comparison.

Write $a=1/4$. The four region masses of $\mu$ in order $11,10,01,00$ are
$$
                a t,\quad a(1-t),\quad a(1-t),\quad a t
$$
up to $o(1)$, with $0\le t\le Q+o(1)$. Indeed the first mass is the mean count of edges in the $s$-matching having both endpoints active at $b$, divided by $n$. By [reverse words (7), (15)](../reverse-words.md) it is at most $Q/4+o(1)$: the fraction before trimming is $(1-d_{bs})/8+o(1)$ and $Q\ge(1-d_{bs})/2-o(1)$ in mean downstairs. Equivalently, on the $b$ side the fraction of $00$ edges is at least $|U|/n-o(1)$ and matches the $11$ fraction at $b$ up to the two common-neighbour errors. The two $11$ counts together are at most the common row count $n/4+o(n)$ by the angle condition.

In (5) and its dual use weight $w_1=1$ on region one, $w_0=1+u$ on region zero, with $u=3/10$. Sum the estimates. On the right the terms from the constants have total $2a(2+u)+o(1)$. On the left the coefficient of $p_x$ at a pair of types $i,j$ is $w_i/2+w_j$. If $p_{xj}$ denotes the probability of a matching at $x$ landing in region $j$, the contribution from region $i$ of the row side is
$$
   \frac1n\sum_{x\in X_i} p_x\sum_j p_{xj}(w_i/2+w_j)
       \ \ge\ \frac{n}{|X_i|}
                \left(\sum_j \mu_{ij}\sqrt{w_i/2+w_j}\right)^2.
$$
This follows by Cauchy–Schwarz first over $j$, then over $x$. Apply the dual bound and divide by $2a$. Hence
$$
 \frac{(At+B(1-t))^2}{1+Q}+\frac{(C(1-t)+Dt)^2}{2}\le 2+u+o(1),
 \quad (A,B,C,D)=(\sqrt{1.5},\sqrt{1.8},\sqrt{1.65},\sqrt{1.95}). \tag{6}
$$
For $Q\le0.2016$ the left decreases in $t\in[0,1]$, since its derivative is at most $-2A(B-A)/1.2016+D(D-C)<0$. Replacing $t,Q$ by $0.2016$ therefore gives a lower bound up to $o(1)$. That value exceeds $2.30007$, a contradiction. Both arithmetic comparisons can be made with integer lower and upper brackets on the four square roots.


## 4. Allowing more actual configurations

For §§2–3 drop the initial $N=o(n^2)$ condition, retaining the half regime, $N=o(n^3)$ and $K_3^Y=o(1)$. Write $R=1+N/n^2$. For every fixed $\eta>0$ we have
$$
     \lim_{T\to\infty}\limsup_n
        \Pr_\tau(m\ge T R,\ Q\le0.2016-\eta)=0.                  \tag{7}
$$
In particular (4) holds if $R(D(g)+N/n^3)=o(1)$ by [nested rectangles (1)](../nested-rectangles.md), including $N=O(n^2)$. Here $D(g)$ is the normalized fourth singular sum and tends to zero by cut uniformity.

To prove (7), on a contrary subsequence retain positive triangle mass at $m\ge M$ with $R/M=o(1)$ by diagonal selection. Instead of deleting any labels initially, sample the outer triple by this restricted triangle law and sample two independent representations. Its first internal label $s$ still has atoms $O(1/n)$ and the second label has atoms at most $1/M$ conditional on the triple and the first label. Hence the pair law has atoms $O(1/(nM))$. For distinct labels the sum over ordered pairs of the numbers of common rows with both positive crosses is $O(N)$ since each actual configuration has only a bounded number of angle descriptions. The same holds for common symbols. Thus the expected number of exceptions divided by $n$ is $O(N/(n^2M)+1/M)=o(1)$, including repeated labels. Markov gives the required conditional mean estimate on typical outer triples simultaneously with the other estimates in §2. Use (5) with these errors and no initial label deletion. This proves (7).

[DATA] [check_overlay_moments.py](check_overlay_moments.py) uses rational brackets to certify both numerical comparisons in §3. It also checks the weighted error bound underlying (5), including both-positive and diagonal costs, and the two-region Cauchy–Schwarz bound on 1,500 finite families in both directions. These tests do not prove asymptotic claims.

## 5. Restricting one endpoint before overlaying the matchings

This improves both (1) and (4). For an arbitrary random partial matching from a part $I$ to a part $J$, use two independent draws. Assume that the expected number of common inputs with both crosses positive, divided by $n$, is $o(1)$, **including** the cost of repetitions. Fix $J_+\subset J$ of size $hn$, and let $I_1,I_0$ cover the inputs of the retained edges, disjoint of sizes $k_1 n,k_0 n$. Retain only edges landing in $J_+$. Write $v$ for their expected number divided by $n$, and $w$ for the part of that mass with input in $I_1$. With all three denominators bounded below,
$$
            \frac{w^2}{k_1}+\frac{(v-w)^2}{k_0}
                          \le 2(v-v^2/h)+o(1).                    \tag{8}
$$
In fact the left side lower bounds the expected normalized common input count by two Cauchy inequalities. Each common input costs at least one missing cross, apart from the stated error. For a missing cross from the first output to the second matching, drop the requirement that the input be present in the second. Its expected normalized cost is now
$$
     n^{-1}\sum_{z\in J_+}q_z(1-q_z)\le v-v^2/h ,
$$
where $q_z$ is the probability that the output $z$ is used. Interchanging the draws proves (8). This argument also works conditional on a root when only the mean normalized error over roots is small. If the sizes are constant up to uniform $o(1)$ errors, the same inequality holds for the mean $v,w$ by convexity on the left and concavity on the right.

### 5.1. The correlation at the outer triple

Let $q_0=0.210755880959\ldots$ be the unique root of $q^3+q^2-5q+1$ on $[0,1]$ (the derivative is negative up to $1$). The bounds (4) and (7) hold with $q_0$ in place of $0.2016$.

Use the same trimmed family as in §3, with input regions $1,0$ and $J_+$ the output region one. Then $h,k_1=(1+Q)/4+o(1)$, $k_0=1/2+o(1)$, $v=1/4+o(1)$ and $w=t/4+o(1)$ with $t\le Q+o(1)$. Equation (8) gives
$$
               4t^2+2(1+Q)(1-t)^2\le 8Q+o(1).
$$
For $Q\le q_0$ the unconstrained minimum in $t$ is at $(1+Q)/(3+Q)>Q$. Substitute $t=Q$ up to vanishing errors to get $Q^3+Q^2-5Q+1\le o(1)$, as required. The same calculation gives an extra lower bound on $t$ if $Q<1/3$.

### 5.2. Distinct indices in the same group

In (1) we may replace $1/6$ by
$$
                   d_0=(3-\sqrt{2})/7=0.22654091966\ldots .       \tag{9}
$$
We give the row version. Suppose the failure at some fixed margin has positive mass for rows $x,y$ agreeing on $B_b$ up to $o(n)$ errors, with $(x,b),(y,b)$ separately diffuse and both rows missing at $b$. By (1) retain distances at least $1/7$. Impose uniform vanishing agreement and degree errors and keep only rows surviving the initial deletions. Symmetrize in $x,y$ by a fair swap. Write $\delta=\mathbb E d(g^x,g^y)\le d_0-\epsilon$ for the resulting law, allowing $\delta$ to vary with $n$.

Conditional on $x$, take the matching labelled by a sampled $y$, with inputs in $Y$ and outputs in $Z$. Two independent draws repeat the same $y$ with probability $o(1)$ in mean over $x$. Indeed for fixed $x,y$ their difference set of size at least $n/7$ meets $B_b$ in $o(n)$ entries for each allowed $b$. Cut discrepancy of $H$ allows only $o(n)$ such $b$ uniformly, giving pair atoms $o(1/n)$ by $(x,b)$ diffuseness. The sum over $x$ of the largest joint atom in $y$ is $o(1)$, which bounds this repetition probability. For distinct retained rows the overlay error bound is uniform.

In (8) take $J_+$ the actual symbols at $x$, and $I_1,I_0$ the actual and missing middle labels at $x$, respectively. All sizes are $n/2+o(n)$. Average over $x$ as above. Then $v=(1-\delta)/2+o(1)$. Let $C$ be the mean normalized common input count for $x,y$. The overlay bound (3b) of [activation cap](activation-cap.md) gives $C+2v\le 1+o(1)$, so $C\le\delta+o(1)$. At each common input there is at most one edge whose output also belongs to the other matching, up to $o(n)$ exceptions per pair. **Symmetry of the ordered pair law** gives $2w\le C+o(1)$ in mean. For an arbitrary list at a single root this last step need not hold.

Since $\delta<1/3$, we have $w\le\delta/2+o(1)<v/2$. Substituting $\delta/2$ on the left of (8) gives
$$
         \frac{\delta^2+(1-2\delta)^2}{2}\le\delta(1-\delta)+o(1),
         \qquad 7\delta^2-6\delta+1\le o(1).
$$
This contradicts $\delta\le d_0-\epsilon$. Interchanging the endpoint parts gives (9) for columns.

In [finite actions §2](../finite-actions.md), four independent tests now suffice since
$$
             \tfrac34(1-2d_0)^4<d_0/2 .
$$
Use the same uniform trimming of groups at the improved distance and the same dichotomy with $d_0$ in place of $1/6$. The number of representative choices and the order bound for the full group in §4 of that note can both be replaced by $4^4=256$.

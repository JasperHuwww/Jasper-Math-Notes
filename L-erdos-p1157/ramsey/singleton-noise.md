# Noise stability of fourth-cell singleton data

[PROOF, provisional hand proof for priority independent audit] This strengthens [singleton queries](singleton-queries.md) by a different argument using the compression to binary differences. It uses only §§1–2 of that note and [fourth mask](fourth-mask.md). In particular no adaptive revealment estimate is needed here.

## 1. Statement

Use the notation and hypotheses of singleton queries §1. Conditional on $K$, write $W=\sum_{U\subseteq K} W_{K,U}$ in orthogonal product supports of the actual letters. Thus $W_{K,U}$ is centered separately at each letter in $U$. Allow arbitrary mask dependence and assume just
$$
          \lim_{d\to\infty}\limsup_n
           \mathbb E_K\sum_{|U|>d}\|W_{K,U}\|_2^2=0 .              \tag{1}
$$
This means uniform noise stability when each actual letter is refreshed independently at small probability, with the entire mask unchanged. In fact half the mean squared change at probability $q$ is the sum with weights $1-(1-q)^{|U|}$ instead of $1_{|U|>d}$, proving equivalence by splitting the sum. Then
$$
       \tau_C(f)\to0\ \text{for every fixed }C
                    \quad\Longrightarrow\quad L_W(f,g,h)=o(1).   \tag{2}
$$
Here and throughout the three tests and $W$ are pointwise bounded by one. Since $W=1$ qualifies, the condition on $f$ is necessary for vanishing on this entire class. A depth-$d$ decision tree has zero components of degree above $d$ by expanding its leaves at fixed mask, so this gives an independent proof for adaptive queries. Also any threshold on the sum of many independent balanced signs of the observed letters with the usual central limit scaling satisfies (1) by anti-concentration and the second moment of the change, even if it inspects all letters. An explicit example is in §7.

## 2. Selecting positions and removing large triple supports

Fix a degree $d$ with the tail in (1) at most $\delta$ for large $n$. Define
$$
 p_i=\mathbb E_K\sum_{\substack{U\ni i\\ |U|\le d}}\|W_{K,U}\|_2^2,
 \quad I=\{i:b_i p_i>\alpha\},\quad
 r=W-\mathbb E[W\mid K,x_{K\cap I}].
$$
We have $\sum_i p_i\le d$ and $c(I)\le d/\alpha$. The removed expectation is covered by singleton queries §2. Use Cauchy in $f$ as in fourth mask (4), with doubled fields $G,H$, pointwise bounded by one. The new walk is weighted by $r(K,s_K)r(K',s_{K'})$, bounded by four. Each one-copy mask with letters has its ordinary law.

Color positions blue with independent probability $q>0$ and red otherwise. Put $a=\mathbb E[r\mid K,\text{red letters in }K]$ for each coloring. Replace both residuals by $a$ for the **same** coloring and average the resulting integrals over colors. The absolute error in the original doubled pairing is at most
$$
       4\sqrt{\mathbb E_{\rm colors}\|r-a\|_2^2}
                      \le4\sqrt{qd+\delta}.                       \tag{3}
$$
Indeed the probability of losing a given component is $1-(1-q)^{|U|}$. We make this replacement while the fields are still pointwise bounded. For each coloring, $a$ has sup norm at most two and is obtained by deleting components of $r$.

On each pattern word use the orthogonal triple supports $D$ of fourth mask §3. They are defined from the full local triples and their centered spaces. From now on restrict both fields to $c(D)\le C$. To justify the restriction, fix the colors and condition on the complete red experiment. On blue triples the scalar depends only on the two flag words there and the frozen data. On blue supports of cost above $qC/2$ its norm is at most $4e^{-qC/32}$ by fourth mask (5). Integrating the red experiment by Cauchy preserves this bound for the pairing. For fixed $c(D)>C$ the blue cost has mean $q c(D)$ and variance at most $q c(D)/b_*$. The probability of being at most $qC/2$ is at most $4/(q C b_*)$. By orthogonality the mean norm of the low-blue projection of a unit field restricted to $c(D)>C$ is at most $2/\sqrt{q C b_*}$. This works at either end. Thus the loss in restricting the two fields in the averaged pairing is at most
$$
                  8e^{-qC/32}+16/\sqrt{q C b_*}.                  \tag{4}
$$
The fields restricted to low total cost remain fixed independently of the colors and have second norm at most one **on each pattern**. They need no pointwise bound below.

## 3. Compressing the two ends of the walk

Work on one pattern word and one coloring. Given the flags put $B=K\cup K'$ for the flagged sites and $J=\{i:v_i=v_i'\}$ for the agreement set fixed by the pattern. Conditional on the flags the local states at distinct positions are independent. Off $B$ the walk is the tensor of the zero-flag operators $T_0$ of fourth mask (3). On $B$ the moves are deterministic involutions, and the distinguished letter at each site is uniform and fixed by that move. The integral operator for these flags has norm at most four, since the two ordinary marginals are unchanged by conditioning on the flags.

Let $P_i$ be the projection to the list of differences from the first distinct value of the triple as in fourth mask §2. It preserves the split into constants and centered functions. We may project **both** fields to all these differences, with an error tending to zero at fixed $C$, in the pairing averaged over flags.

On the unflagged sites the walk preserves the centered supports and $\|(1-P_i)T_0\|,\|T_0(1-P_i)\|\le2/(b_i-2)$ by fourth mask (3). On any support $D_0\subseteq B^c$ of cost at most $C$, projecting the whole unflagged output therefore costs at most
$$
             \left(\sum_{i\in D_0}4/(b_i-2)^2\right)^{1/2}
                      \le4\sqrt{C/b_*}.
$$
This follows by the commuting projection union bound on the output and contraction at the other positions. The same estimate holds on the input by adjoints. This is a maximum over the unflagged supports because the weighted moves on $B$ act on separate factors.

For clarity, the valid order of these operations is to project first on the **unflagged** sites by the preceding estimate. Decompose each field into tensor supports of $1-P_i$ against $P_i$. After the first projection a nonempty complementary support can survive only if it is **contained in** $B$. Each such fixed support has probability at most $2/b_*$ of being contained in $B$. Thus the remaining discrepancy to full projection has expected squared norm at most $2/b_*$ per original unit field. This proves the claimed compression, with no bound of this size asserted for the flagged projection in isolation.

Finally restrict to $|D\cap B|\le L$ on both fields. For each fixed support of cost at most $C$ the expected size of this intersection is at most $2C$. Hence the additional loss in the pairing is at most $8\sqrt{2C/L}$ by orthogonality, Markov and Cauchy.


## 4. Distinct supports have negligible total pairing

Keep the flags fixed for now. Off $B$ the two centered supports have to coincide. Fix that common support, leaving its two Hilbert spaces as spectator variables with a contraction between them. On $B$ let $R,T$ be the two centered supports, each of size at most $L$. Denote by $g_R,h_T$ the norms of the corresponding fields, including spectator variables.

Write $w(s_B)=a(K,s_K)a(K',s_{K'})$. The letters $s_B$ are independent uniform on their nonzero alphabets conditional on the flags. At each position, conditional on its differences, the basepoint is uniform on $b_i-l_i+1$ choices, where $l_i\in\{1,2,3\}$ is the number of distinct letters. The distinguished letter is a fixed translate of that basepoint. Thus at either end the density of the local differences given the distinguished letter relative to their original law is at most
$$
                       \gamma_i=b_i/(b_i-l_i+1).
$$
Its second-norm distance from one is at most $\sqrt{\gamma_i-1}$ by its unit mean. Conditional on $s_i$, the bilinear pairing of two functions of the differences has norm at most $\gamma_i$ by Cauchy. If just one is centered and the other constant the bound is $\sqrt{\gamma_i-1}$, by subtracting one from the density. The latter pairing has mean zero on averaging $s_i$.

Tensor these bounds including the spectator contraction. Before multiplication by $w$, the conditional pairing indexed by $R,T$ depends only on $s_{R\cup T}$ and is centered in each position of $R\triangle T$. For $R\ne T$ its sup norm is at most
$$
                     O_L(b_*^{-1/2}) g_R h_T.                      \tag{5}
$$
This works for entangled fields since the local bounds are operator norms. Only the components $w_V$ in the orthogonal letter decomposition with $R\triangle T\subseteq V\subseteq R\cup T$ can pair with it.

Here are the summation details avoiding a factor depending on $|B|$. Put
$$
  u_{A,E}^2=\sum_{V\supseteq A\cup E,\ |V|\le2L}\|w_V\|_2^2
                      \qquad(A\cap E=\varnothing).
$$
We have $\sum_{A,E}u_{A,E}^2\le3^{2L}\|w\|_2^2$ by counting assignments within $V$. Put $A=R\setminus T$, $E=T\setminus R$ and $P=R\cap T$. Then
$$
 \sum_{A,E}\left(\sum_{P\text{ disjoint from }A\cup E}
                        g_{A\cup P}h_{E\cup P}\right)^2
                  \le 2^{2L}\sum_R g_R^2\sum_T h_T^2 .
$$
Indeed apply Cauchy in $P$, allow separate choices of $P$ disjoint just from $A$ or just from $E$, and count subsets of $R$ or of $T$. Absent norms are zero. Cauchy with $u_{A,E}$ now sums (5) with the weight included. Finally sum over the common spectator supports by Cauchy. The total off-diagonal error is $O_L(b_*^{-1/2})$, uniform over the flags, colors and patterns.

## 5. The diagonal terms

The surviving terms have the same **full** triple support $D$ at both ends. Let $R=D\cap B$. Their unweighted conditional pairing depends only on $s_R$ and is bounded by
$$
                 \Big(\prod_{i\in R}\gamma_i\Big)\|G_D\|_2\|H_D\|_2
                        \le 2\|G_D\|_2\|H_D\|_2
$$
for large $b_*$ at fixed $L$. Here $G_D,H_D$ may be taken from the original fields before compression and restriction. Conditional on the letters observed on $D\cup J$, the other letters used in the two factors of $w$ are independent, because outside $J$ at most one copy can be flagged. Thus the mean absolute value of the conditional expectation of $w$ given $s_R$ is at most
$$
 \|\mathbb E[a(K,s_K)\mid K,s_{K\cap(D\cup J)}]\|_{2\mid K}
 \ \|\mathbb E[a(K',s_{K'})\mid K',s_{K'\cap(D\cup J)}]\|_{2\mid K'} .
$$
These are the letter norms at the two fixed masks. Project first on all observed letters in $D\cup J$, then apply Cauchy. On averaging flags both masks have law $\mu$, so the bound after averaging is at most
$$
 \mathbb E_K\|\mathbb E[a(K,s_K)\mid K,s_{K\cap(D\cup J)}]\|_{2\mid K}^2
    \le \delta+\sum_{i\in (D\cup J)\setminus I}p_i
    \le \delta+\alpha C+\sum_{i\in J}p_i .                        \tag{6}
$$
Indeed each surviving component of degree at most $d$ has a position outside $I$ and lies in $D\cup J$. The other components cost at most $\delta$. Deleting the flag-dependent restriction $|D\cap B|\le L$ from this **upper bound** is legitimate by nonnegativity. The support $D$ is fixed during this averaging.

Sum with the norms of the original fields on this pattern, of total product sum at most one. Under the original independent triple law $\Pr(i\in J)=1/b_i$, hence the diagonal terms cost at most
$$
                      2(\delta+\alpha C+d/b_*).                  \tag{7}
$$
This is where conditioning forever on one worst pattern would lose the conclusion.

## 6. Order of limits and character shifts

For a target error on the squared pairing choose small $\delta$ and then $d$ from (1). Choose $q$ small in (3), $C$ large in (4), $L$ large for §3, and $\alpha$ small in (7). These parameters are fixed as $b_*\to\infty$. The remaining errors from §§3–4 tend to zero. This proves that $|L_r|$ can be made arbitrarily small. Section 2 of singleton queries applies to $I$ at this fixed cost, proving (2).

An unrestricted twist hypothesis gives another consequence. For any sequence of frequencies $\eta$ of **arbitrary** cost one may multiply a weight satisfying (1) by $\chi_\eta(e(x,v))$ if $\tau(f)\to0$. Indeed
$$
       \chi_\eta(e(x,v))
            =\chi_\eta(B(u,y))\chi_\eta(x)\chi_\eta(v).
$$
Absorb these factors into the three tests. The unrestricted twist norm of the new first test equals that of the old one. This works also for finite linear combinations with bounded total coefficient norm and a common uniform stability bound. Necessity of $\tau(f)\to0$ for vanishing on this larger class is in fourth mask §7. We have no reduction of every bounded weight to this class.

## 7. A rule with unbounded query count

Take $b^2$ copies of order $b$ and read every letter of $K$. Sum the signs of one nonzero binary functional on the read letters and return the sign of the sum with a fixed tie convention. The mask size has mean $b$ and variance at most $b$, so with probability tending to one its size $k$ lies in $[b/2,2b]$. Conditional on $k$ the signs are independent with mean $-1/b$. Their largest sum atom is $O(k^{-1/2})$ in that range. For example compare to fair signs by the pointwise likelihood ratio at most $(1+1/b)^k\le e^2$ and use the central binomial bound. After refreshing letters at probability $q$, the squared change of the sum has mean at most $2qk$. A change of sign requires the original absolute sum to be at most $\lambda\sqrt k$ or a change larger than $\lambda\sqrt k$. Its probability is at most $O(\lambda+b^{-1/2})+2q/\lambda^2+o(1)$ by the preceding estimates. This proves (1).

In fact no bounded-depth rule can even approximate this answer in mean absolute error tending to zero. Conditional on the mask and a fixed-depth transcript the unread signs still have product law. The mean of their sign after a bounded displacement is $o(1)$ uniformly in the stated range of $k$. For fair signs this follows by symmetry and the same atom bound. The likelihood ratio of the biased signs on $j\le2b$ unread positions has second moment $(1+b^{-2})^j=1+o(1)$ under the fair law, giving the comparison by Cauchy. Thus the conditional answer has mean $o(1)$ and the mean absolute prediction error is at least $1-o(1)$. This separates (1) from approximation by fixed query budgets.


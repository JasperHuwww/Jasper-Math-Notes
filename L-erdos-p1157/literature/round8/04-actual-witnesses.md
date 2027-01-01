# From common keys to actual entries

Round 8, 1 January 2027. Section 2 strengthens the sufficient test in [letter witness §4](../../letter-witness.md) by a factor of four and gives a version with mutual information. Its application uses the stated page identities. No general upper bound on the test has been established.

## 1. Which sampling law is being tested?

A missing root with three owners $(a,y,z),(x,b,z),(x,y,c)$ gives a loose triangle. Any **original** entry on $ab,ac$ or $bc$ yields a fourth distinct edge. Under full freeness all three tip pairs must be holes. The [owner-word](../../owner-words.md) packing provides the first three edges. Word equality, or even a packing of short proofs with disjoint interiors, need not insert any entry at the tips. See [letter guide §§1–4](../../letter-guide.md).

Write $F=1_{\mathrm{proj}_{XY}T}$, $f=2F-1$. Sample a pin, active with probability $p>0$. It carries a row $s$, a pivot $z$ and a subprobability vector $v$ on its matched columns. Write $(x_y,y,z)\in T$ for each positive weight. Off the active event $v=0$. Given the pin use one draw of weight $v_y$ for $\pi$ and product weights $v_yv_t$ for $\Pi$. The two draws reuse the same pin. Assume

* the $(x_y,s)$ projection of $\pi$ equals $A(x,s)/n$, of total mass $m_X$,
* the $(x_y,y,t)$ and $(x_t,t,y)$ projections of $\Pi$ are each bounded by $B(y,t)/n^2$, where $B$ is symmetric nonnegative and $\sum B=n m_Y$,
* the $(z,y,t)$ projection is bounded by the same $B(y,t)/n^2$.

For [shared pin §1](../../ramsey/shared-pin.md) these are exactly the projections with $E=(a,b,c)$, $z=M_cM_b^{-1}M_a s$, and $v_y=\mu_E(y)1_{(y,z)\in\mathrm{proj}_{YZ}T}$. In particular $B=n\mathbb E_E\mu_E\otimes\mu_E$. Given $E,x_y,y$ the letter $z$ is fixed by Latin uniqueness and the partial injection determines at most one $s$. This explains the $1/n$ saving in the second projection. For the first projection use the reversible seven slots in [letter witness §1](../../letter-witness.md). No independence of the two actual rows after projection is assumed.

Use the probability law $Q(y,t)=B(y,t)/(nm_Y)$, $b(x,Q)=f(x,y)f(x,t)$, $D(x,s)=\Pr_Q[b(x,Q)\ne b(s,Q)]$. Thus $P=A/(nm_X)$, $\eta=m_Xm_Y\mathbb E_P D$ and $r_X=\sum A^2$, $r_Y=\sum B^2$ entrywise. This normalizes away the dummy query. Let $H_*$ sum $B(y,t)/n^2$ over distinct records $(z,y,t)$ in the support of $\Pi$ with **both** crosses positive. Include diagonal records. The projection bounds give
$$
 H_*\le {\operatorname{tr} B\over n}+\sqrt{r_Y Q_*/n^3},                 \tag{1}
$$
where $Q_*$ counts ordered distinct-arm hits on this support. At most $n$ records use a given column pair. In the page application $\operatorname{tr}B\le K$. A four-set has only boundedly many descriptions.

## 2. [PROOF] Charge only a false positive at an occupied first coordinate

Let a library of $j$ independent $Q$ queries partition rows by their words. Choose a probability distribution $\lambda$ on rows and $0\le w(x)\le1$ with $w(x)\le c n\lambda(x)$, $c>0$. In each positive-mass word $C$ choose one representative with law $\lambda(\cdot\mid C)$, shared across every occurrence. Keep a draw $y$ with weight $v_y w(x_y)$ if $x_y,s$ have the same word and any additional single-draw restrictions pass. These may use the pin and library but are fixed before representative sampling. Let $R_j$ be the expected square of the retained mass per pin. Write $H_j$ for an upper bound on the retained true-hit mass, for example $H_*$ or its restriction to possible common records. A fixed minimum $\lambda$-word frequency can be imposed.

For the next query let $t_C$ be the conditional fraction of positive answers in $C$ under $\lambda$. Sum only over active words, meaning those admitted by the frequency cutoff, or all words if none is imposed. Then
$$
 {R_j\over 2}\ \le\ H_j+
 c\,m_Y\,\mathbb E_{\rm library,Q}
   \sum_{C\ {\rm active}}\lambda(C)t_C(1-t_C).                         \tag{2}
$$

**Proof.** Given the pin, library and representatives, the positive predictions of the representative of $s$ have mass at least half the retained square by splitting the columns by its sign. Every positive prediction outside a true hit requires a failure on the first or the second arm.

For the first arm, $F(x_y,y)=1$ deterministically. A failure at a positive prediction thus has **ordered** occupancy bits $(1,0)$ at $(y,t)$ on row $x_y$. Drop the other restrictions except word activity and the first weight. The projection bound and representative law bound its mean by
$$
 c\,m_Y\,\mathbb E_{\rm library,Q}
 \sum_{C\ {\rm active}} t_C
       \sum_{x\in C}\lambda(x)1_{\{F(x,y)=1,\,F(x,t)=0\}} .
$$
Swapping $y,t$ preserves $Q$, the prefix and $t_C$. Averaging the two orders changes the inner sum to $\lambda(C)(1-t_C)/2$. The second arm costs the same upper bound. This proves (2). We used only the **independent dominating query law** for the swap. Swapping the two columns while holding the first physical arm fixed in the actual experiment would be invalid.

There are two savings relative to summing two representative disagreement bounds. A positive prediction pays only one direction of disagreement. The occupancy at the first coordinate then pays only one orientation of that direction. We do not halve the true-hit term.

### 2.1. Reciprocal moments with a frequency cutoff

Put $w=1$, $\lambda$ uniform, $c=1$ and keep only words of frequency at least $a$. Set $\rho_j=\int_\pi 1_{\mathcal R_j}(1-D)^j$ for deterministic restrictions on $(x_y,s)$. At most $a n^2$ ordered pairs lie together in lighter words, costing at most $\sqrt{a r_X}$ by Cauchy. Conditional independence and Cauchy on the active pins give $R_j\ge(\rho_j-\sqrt{a r_X})_+^2/p$. Since $4t(1-t)\le h_2(t)$, the entropy increments pay the right side of (2). Clip the log loss at four bits on each step. If a smaller branch has probability below $1/16$, that branch alone pays $4\min(t,1-t)$ in expectation. Otherwise use the binary inequality of [letter entropy §2](../../letter-entropy.md). The path budget at heavy parents is at most $\log_2(1/a)+4$. Therefore
$$
 \sum_{j<l}\left({(\rho_j-\sqrt{a r_X})_+^2\over p}-2H_j\right)_+
       \le {m_Y\over2}(\log_2(1/a)+4).                                 \tag{3}
$$
With unrestricted pairs, $a=1/((1+r_X)l^2)$, independent $D_1,D_2$ from $P$ and $G_l(u)=\sum_{j<l}(1-u)^j$, this gives
$$
 {m_X^2\over p}\mathbb E G_l(D_1+D_2-D_1D_2)
 \le 2l H_*+{m_Y\over2}\big(\log_2((1+r_X)l^2)+4\big)+2m_X/p.           \tag{4}
$$
Subtracting $1/l$ inside each square costs at most $2m_X/l$. This keeps the two independent distance samples in the reciprocal moment. It does not impose their independence on the original matching.

**[CONDITIONAL] Consequence for the raw criterion.** At density bounded below, with the local page identities, $r_X\to\infty$ and $H_*\to0$,
$$
                   \liminf {p\,\eta\log_2 r_X\over m_X^3}\ge1.         \tag{5}
$$
To check the constant put $L=\log_2 r_X$ and $l=\lfloor CL\rfloor$. Jensen gives $\rho_j\ge m_X(1-\eta/(m_Xm_Y))^j$. On any subsequence with bounded $\eta L$, pass to limits $b,m,m',p_0$ of $\eta L,m_X,m_Y,p$. The masses are bounded below by the density hypothesis and $p\ge m_X$. Divide (4) by $L$ to obtain
$$
 {m^2\over p_0}\int_0^C e^{-2bu/(mm')}\,du\le m'/2 .
$$
Letting $C$ grow rules out $b=0$ and gives $b\ge m^3/p_0$. With $K=o(n)$ a fixed gap **below one in (5)** forces $Q_*=\Omega(n^3/r_Y)$ by (1), since otherwise a subsequence would have $H_*\to0$. For the provisional half-density values $p\to1/8,m_X\to1/256$ this raises the necessary coefficient of $\eta\log_2 r_X$ from $2^{-23}$ to $2^{-21}$. The logarithmic dependence remains.

### 2.2. A mutual-information replacement with no word cutoff

**[PROOF]** Take $\lambda=P_X$, the first marginal of $P$, and any fixed $c>0$. Set $w(x)=\min(1,c n P_X(x))$, $\sigma=\mathbb E_{P_X} w$, $I=I_P(X;S)$ in bits and $d_0=\eta/(m_Xm_Y)$. Keep every word. Summing (2) over lengths and using the conditional entropy chain rule gives
$$
 {m_X^2\over p}\sum_{j<l}\big(\mathbb E_P w(X)(1-D)^j\big)^2
 \le 2lH_*+{c m_Y\over 2}\big(I+l h_2(d_0)\big).                     \tag{6}
$$
Indeed the answer word $W$ of $X$ given the whole library has entropy at most $I+H(W\mid S,\mathrm{library})$ by data processing. The word of $S$ plus the disagreement vector determines $W$. Subadditivity bounds its remaining entropy by $l h_2(d_0)$. This requires no approximation of $P_X$ by uniform.

For $I\to\infty$, fixed positive lower bounds on the masses, $\sigma$ bounded below and $H_*\to0$, Jensen under $wP/\sigma$ yields
$$
                 \liminf {c p\,\eta I\over \sigma^3 m_X^3}\ge1.       \tag{7}
$$
Use the argument for (5) with $l=\lfloor CI\rfloor$. On the bounded-product subsequence $h_2(d_0)=o(1)$ and the mean distance after weighting is at most $d_0/\sigma$. At $c=1$ one has $\sigma\ge3/4$ since $a(1-a)_+\le1/4$ at $a=nP_X(x)$, and $\sigma=1-o(1)$ if $P_X$ approaches uniform in TV. Thus even without regular degrees the lower bound for $p\eta I/m_X^3$ is $27/64-o(1)$. For bounded $I$ and $\eta=o(1)$, (6) at fixed large $l$ rules out $H_*\to0$. The usual $I\le\log_2(r_X/m_X^2)$ may be wasteful when a small exceptional set dominates the second moment. Optimize $c$ using the actual first marginal before applying (7).

**Checks.** An independent integer test of the one-sided charge used subsets of the addition tables modulo 3 and 4, every nonempty positive-weight row class $C$, and three vectors of row weights $a_x$ summing to $3n$. For each matching keep weight $u_x=\min(3,a_x)$ on rows in $C$. Write $d_C=\sum_C a_x$ and $h_{yt}=\sum_C a_x1_{\{F(x,y)=F(x,t)\}}$. In unnormalized units the check was
$$
 d_C\sum_z\sum_{(x,y),(s,t)\text{ in the retained matching at }z}
 u_xu_s(1-2F(x,t)F(s,y))\le6\sum_{y,t} h_{yt}(d_C-h_{yt}).
$$
All 10,240 cases at order three and 43,076 at order four passed. Use row-major binary masks, all masks at three and multiples of 67 at four. The vectors were all threes, $(1,2,6)$ or $(1,2,3,6)$, and $(0,3,\ldots,3,6)$. This checks the charging step only.

## 3. What small actual count adds

**[PROOF]** Let $U,V$ be the two ordered cross bits under a law on actual *distinct* matched arms, conditional on any key $E$. Set $a_E=\Pr(U=1\mid E)$, $b_E=\Pr(V=1\mid E)$, $h_E=\Pr(U=V=1\mid E)$. If one physical ordered pair receives probability at most $L/n^3$ after averaging over keys and there are $q$ ordered hits, then
$$
 \mathbb E a_E b_E \le Lq/n^3+\sqrt{(\ln2)\,I(U;V\mid E)/8}.
$$
Indeed the conditional $2\times2$ table differs from its product by alternating entries $\pm(h_E-a_Eb_E)$. Apply binary log-sum and Pinsker, then Cauchy. Consequently if $Lq=o(n^3)$, either key-wise positive marginals rarely coexist or there is a fixed information cost whenever their mean product is bounded below. For the weighted pin one may instead charge $\mathbb E h_E$ by (1) divided by the retained mass. A fixed-product condition on marginal averages **before** conditioning is insufficient.

This separates a test on the original pivot law from the [clock stars §§5–7](../../ramsey/clock-stars.md). There $H_*,\eta$ are of logarithmic order but the unrestricted four-slot probability for each fixed colour is $1/16+O(1/q_{\rm clock})$. Their unrestricted hit law therefore pays a positive first term. In a hypothetical low-witness sequence a useful next estimate is an upper bound on the *conditional* information in the display for a diffuse law with nonvanishing $\mathbb E a_E b_E$. The [word transport §§7–9](../../ramsey/word-transport.md) partitions many sampled labels at once. They do not give conditional independence of the two crossed bits.

## 4. Agreement, collision and list recovery

* **[SOURCE]** [Dinur–Filmus–Harsha, Thm 1.1, p. 3](https://arxiv.org/pdf/1711.09426#page=3) record near-perfect agreement on the uniform fixed-intersection test for all $k$-subsets. At fixed $t/k$, error $\epsilon$ yields one global word agreeing on all but $O_{t/k}(\epsilon)$ of the local functions. [Low Acceptance Agreement Tests via Bounded-Degree Symplectic HDXs, v2, Thm 1.1, pp. 2–3](https://arxiv.org/pdf/2402.01078#page=2) obtain approximate agreement at low acceptance on special quotient complexes with overlap $\sqrt k$. Neither sampling law follows from the raw Gram matrices. Two disjoint sets of keys can carry incompatible global bits with perfect within-set agreement.
* **[SOURCE]** [Bavarian et al., Thm 1.2, p. 3](https://arxiv.org/pdf/1612.01041#page=3) give correlated sampling with disagreement at most $2\delta/(1+\delta)$ at TV distance $\delta$. It can synchronize representative draws for a prescribed pair of close **conditional** laws. It cannot make a missing cell available. At a single word in (2) the laws are identical so the same representative works exactly.
* **[SOURCE]** [Sakai, Eq. (11), p. 4](https://arxiv.org/pdf/1801.02876#page=4) records the optimal entropy ceiling $h_2(e)+(1-e)\log_2 L+e\log_2(M-L)$ in bits at list error $\le e\le1-L/M$ for a list of size $L<M$. With $L>1$, even perfect list recovery can leave one of the proposed letters always outside the matching. For two independent conditional draws, if a list of size $L$ carries mass $1-e$, equality of the letters has probability at least $(1-e)^2/L$ by Cauchy. A repeated arm is itself a diagonal contribution in (1). The theorem supplies no off-diagonal crossing guarantee.
* **[SOURCE]** [Atserias–Kolaitis, Thm 4, p. 33](https://arxiv.org/pdf/2009.09488#page=33) characterize universal local-to-global consistency of positive-semiring relations by acyclicity. On a join tree, normalized agreeing probability marginals glue by sampling each child conditional on the intersection. Three pair scopes on a triangle are cyclic. **[OBSTRUCTION]** On $\mathbb Z/m$, the uniform laws on $x+y+z=0$ and $x+y+z=1$ have all three pair projections identical and uniform, yet disjoint supports for $m>1$. Even compatible pair data cannot certify a specified sparse triple. A genuine join test has to use the physical owner at one pair and the other two required bits at that same owner.

## 5. Rounding while retaining rare events

**[SOURCE]** [Harris, v3, Def. 1 and Thm 2, p. 2](https://arxiv.org/pdf/2606.07820#page=2) uses a simple bipartite graph with unit fractional loads on both sides. The output covers each right vertex once and preserves every edge mean. Stable sets, excluding line-graph distance exactly two, have a product upper bound. Pairs incident on one left vertex have upper bound $0.79751x_ex_f$. This permits left collisions and supplies no positive joint lower bound. On a four-cycle with all weights $1/2$, every perfect matching has one of two opposite pairs and no adjacent pair. The exact marginals determine these joint laws. Independent products get both wrong.

**[PROOF] Prescribe a small exceptional matching first.** Suppose a fixed-rank fractional host of rank at most $r$ has $O(N)$ vertices, loads at most one and weighted pair loads $o(1)$. Choose any $h=o(N)$ disjoint legal edge instances. Delete their vertices and all incident candidate edges. The deleted fractional mass is at most $rh$. Consequently if a simultaneous additive $o(N)$ linear rounding theorem applies to the residual host, adjoining the prescribed edges increases each unit-bounded test error by at most $(r+1)h$. All pair-load bounds persist. This works even for a single prescribed joint event of negligible fractional mass if it has a legal realization. For a finite collection of required alternatives it suffices to find compatible realizations with $o(N)$ total edges. A greedy sufficient condition for $b$ requests, each specifying a family of witness tuples of at most $j$ edges, is that each family has a measure of mass $>bjrL$ with vertex loads at most $L$. Earlier choices then forbid strictly less than the available mass. Within a tuple the edges must already be disjoint or identical and merged.

For the local [nearby cap](../../ramsey/nearby-cap.md), [transported pairs §§1,7](../../ramsey/transported-pairs.md) and [arm tests §§2–3](../../ramsey/transported-tests.md), this preserves selected *admissible* assignments through linear rounding. It cannot turn a prescribed hole into a tip entry. If a $k$-position test has absolute one-pin completion sum $\le Cn$ throughout the mixtures including the prescribed edges, telescoping costs at most $kCn(r+1)h$ for this modification. The [colour comparison §§1,5,7](../../ramsey/matching-colours.md) needs mixed completion control even with no prescribed edges. Verify it anew for the pinned mixtures. The [diffuse crosses](../../ramsey/diffuse-crosses.md) condition $(1+N_{\rm hit}/n^2)(d(w)+d(v))=o(1)$ fails on an indicator of a dense original matching family, where $d(1_T)=|T|/n^2$.

## 6. Metric extraction, higher uniformity and removal

**[SOURCE]** [Gowers–Long v3, Def. 1.7 and Thm 1.9, pp. 7–9](https://arxiv.org/pdf/1904.08732#page=9) use pairs of rectangles with the same four outputs, allowing degeneracies. At $\epsilon n^5$ such pairs, for any fixed integer $b\ge1$ a positive-density subtable embeds up to error $1/b$ in a metric group with separated images on each axis. Here the count is $Kn^4$. Thus $K=o(n)$ is outside this fixed-density extraction. Even in the large-$K$ case, rounding three separated sets to a common finite group of comparable size is extra work. [Green v1, Thm 1.1, p. 1](https://arxiv.org/pdf/1911.11866#page=1) excludes a dense exact multiplication agreement for a *single* injective map from a maximal net in $SO(3)$ with nearest-point product. Its scope leaves three separate maps and the Latin conditions open. [Solymosi, Thm 5, p. 4](https://arxiv.org/pdf/1309.0133#page=4) would give a true four-set from dense exact multiplication agreement in a growing finite group. In particular a finite target of order $O(n)$, injective axis maps and minimum separation of distinct group elements exceeding the multiplication error suffice. Separation of the three images individually falls short of that condition.

**[OBSTRUCTION]** In [Conlon–Fox–Zhao, Def. 2.8 and Thm 2.17, pp. 5–7](https://arxiv.org/pdf/1305.5440#page=7) a counting transfer needs the linear forms condition, domination and discrepancy. A full doubling of one triple slot already fails for every majorant $\nu\ge c n1_T$ at fixed $c,d>0$. When both copies of each coordinate coincide on an entry, the eight-factor product contributes at least $c^8 d n^4$ to its mean. Even the pair-cylinder approximation in [Dodos–Kanellopoulos–Karageorgos, Def. 6.1 (C2)(a), p. 17](https://arxiv.org/pdf/1510.07139#page=17) has the [earlier tag obstruction](../round7/04-original-arms.md) for a uniformly bounded $L^p$ comparison, $p>1$. Ordinary removal at normalized error $o(1)$ also loses the distinction between no hit and a small positive count. The conditional charge in §2 keeps diagonal losses explicit and never replaces an arm.

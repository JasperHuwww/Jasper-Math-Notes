# Positive matching returns under a common action force cubic box counts

**Stronger and shorter proof.** Start with [commuting overlap](commuting-overlap.md). Its §§4–5 replace long recurrence by positive success in a single dispersed step and give quantitative bounds on the sum of return probabilities. The independent proof below also explains how dispersion transfers between the two spaces.

[PROOF mod DHJ, local draft, unrefereed] This works directly on a partial Latin square. Missing entries need no values. A walk can leave a matching and return after many steps. Only the permutations on its **output side** have to commute approximately, and dispersion is needed only on a fraction of the moves. The external input is the density Hales–Jewett theorem for alphabet size four, in [D. H. J. Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2).

## 1. Statement

Take three sets $S,X,Y$ of size $n$. An occupied $(s,x)$ has value $P_s x\in Y$. Each partial map $P_s$ is injective and for each $x$ their defined values are distinct. Write $G(s,x)$ for the occupied indicator, and
$$
 F_s(x,y)=1_{\{G(s,x)=1,\ P_s x=y\}} .
$$
We count ordered boxes
$$
 (s,x),\ (s,x'),\ (t,x),\ (t,x')\quad\text{occupied},\qquad
 P_s x'=P_t x,\qquad s\ne t.
\tag{1}
$$
In particular $x\ne x'$ and the four triples span at most seven points.

Use a probability distribution of pairs of permutations $(U_i,V_i)$ on $X,Y$ respectively. Independent indices always have this same original law unless a tilt is specified. The distribution can vary with $n$. A signed word $w$ acts by applying its letters in order, negative letters using the inverse. The same signs and indices are used in both actions. Let $M$ be the lazy walk on $X\times Y$ that idles with probability $1/2$ and otherwise applies a random pair or its inverse with equal probabilities. Put
$$
 \mathcal R_k=\mathbb E_s\frac1n\sum_{x,y} F_s(x,y)(M^k F_s)(x,y).
\tag{2}
$$
This is the probability that a uniform $(s,x)$ is occupied and a $k$-step walk from $(x,P_s x)$ ends on the graph of the **same** $P_s$. Intermediate visits are unrestricted. Use the following hypotheses.

* For independent $i,j$, $\mathbb E d(V_i V_j,V_j V_i)=o(1)$ in normalized Hamming distance. No commutation assumption is imposed on the $U_i$.
* For weights $0\le h(i,a)\le1$ and fixed $\alpha>0$, $C\ge1$ assume
$$
 \mathbb E_i h(i,a)1_{\{U_i a=b\}}\le C/n,\qquad
 j(a):=\mathbb E_i h(i,a)\ge\alpha
\tag{3}
$$
for every $b$ and every active $a$, meaning $G(s,a)=1$ for some $s$.
* For some $\gamma>0$, $\liminf_n\mathcal R_k\ge\gamma$ for every fixed positive integer $k$.

**Theorem.** Under these hypotheses there are $\Omega_{\gamma,\alpha,C}(n^3)$ ordered boxes (1). In fact one sufficiently large fixed $k=k(\gamma,\alpha,C)$ and a sufficiently small fixed upper bound on the mean commutation error suffice.

In particular for a sequence with $o(n^3)$ boxes, every family satisfying the first two conditions must have
$$
 \lim_{k\to\infty}\limsup_n \mathcal R_k=0.
\tag{4}
$$
Indeed $M$ is positive semidefinite and contractive, so returns decrease with $k$. A positive limit on the left would supply the hypotheses along a diagonal subsequence. See §§7–8 for further tests, including a criterion on any separate extensions of the partial matchings to permutations.

## 2. A smoothing bound

Let $T_i$ act on functions of $(x,y)$ by pullback by $(U_i,V_i)$. For families indexed by $s$ use the inner product in (2), normalized by $1/n$ on the pair space and by probability on $s$. Thus $\|F\|^2=\mathbb E G\le1$. With $g=M^k F$ one has
$$
 \mathbb E_i\|T_i g-g\|^2=4\langle g,(I-M)g\rangle\le\frac4{2k+1}.
\tag{5}
$$
This follows by expanding and maximizing $t^{2k}(1-t)$ on $[0,1]$. A word of $r$ original independent letters has mean norm error at most $2r/\sqrt{2k+1}$ by telescoping isometries. The same estimate holds for the analogous lazy walk $N$ on $Y$ alone and any starting function of norm at most one with uniform probability normalization. Each $g_s$ is nonnegative with all row and column sums at most one, being a mixture of matching indicators.

We may take $0<\alpha,\gamma\le1$. Below take $k$ sufficiently large but fixed, with all conditions on its size independent of $n$. Use $\mathcal R_k\ge\gamma/2$ for large orders.

## 3. Dispersion transfers to the output side on returning mass

Put $\tau=\gamma/8$ and $D=4C/(\alpha\tau)$. For $c\in Y$ call an index light at $c$ if
$$
 \Pr_{i'}(V_{i'} c=V_i c)\le D/n ,
$$
where $i'$ is a fresh independent draw. Let $E$ be the set of $c$ with light probability at least $\alpha/2$. Define
$$
 H(a,c)=\sum_s F_s(a,c)g_s(a,c),\qquad H_0(c)=\mathbb E_a H(a,c).
$$
These functions are bounded by one, by the Latin property. We claim
$$
 \mathbb E_c 1_E(c)H_0(c)\ge\gamma/4. \tag{6}
$$
Indeed the total mass without the restriction is $\mathcal R_k$. The mass from $g_s(a,c)<\tau$ at occupied positions is at most $\tau$. Suppose $F_s(a,c)=1$, $g_s(a,c)\ge\tau$ and $c\notin E$. The non-light indices have $h(i,a)$-weighted mass at least $\alpha/2$. Their images $V_i c$ belong to a set of size at most $n/D$. For each image $y$,
$$
 \mathbb E_i h(i,a)1_{\{V_i c=y\}}g_s(U_i a,y)
 \le (C/n)\sum_b g_s(b,y)\le C/n .
$$
Thus the mean absolute change of $g_s$ at this position under a step is at least $\alpha\tau/2-C/D=\alpha\tau/4$. The mean absolute change integrated against $F$ is at most $2/\sqrt{2k+1}$ by (5) and Cauchy–Schwarz. The exceptional occupied mass is at most $8/(\alpha\tau\sqrt{2k+1})$, which we take at most $\gamma/8$. This proves (6).

## 4. Sampling a dense formal array

Put $\beta=(\gamma/4)^2$. Take $m$ large enough for density Hales–Jewett on four letters at density $\beta/4$. We take $k$ as above also satisfying
$$
 \alpha^{-1}(2/\alpha)^m\,\frac{2(m+1)}{\sqrt{2k+1}}\le\beta/4 .
\tag{7}
$$
This is consistent because $m$ depends only on $\gamma$. Take another fixed smoothing time $l$ with $(2/\alpha)^m\,2m/\sqrt{2l+1}\le\beta/4$.

Choose independent uniform $a\in X,c\in Y$, keeping subprobability mass only where $a$ is active and $c\in E$. Given them, take the following choices independently.

* An index $i_0$ with law $h(i,a)/j(a)$ times the original law.
* $m$ indices $i_1,\ldots,i_m$, each with the original law conditioned on being light at **the initial $c$**.
* A lazy word $W$ of length $k$ for the pair action, and a lazy word $L$ of length $l$ for the output action.

For $u\subseteq[m]$ let $V[u]$ denote the product applying those directions in increasing index order, and similarly for $U[u]$. Write
$$
 c_u=V_L V[u]c,\qquad b_v=U_W U[v] U_{i_0}a .
$$
At $(u,v)$ first require the unique label $s_u$ with $P_{s_u} a=c_u$ to exist. Mark this position if also
$$
 F_{s_u}\big(b_v,\, V_W V[v] V_{i_0}c_u\big)=1 .
\tag{8}
$$
In particular successful endpoint transport is part of the mark.

**Claim.** Every fixed $(u,v)$ has marked mass at least $\beta/2$. Average (8) first over $W$, so the mark becomes
$$
 \sum_s F_s(a,c_u)\,g_s(U[v]U_{i_0}a,V[v]V_{i_0}c_u).
$$
Replacing this expression by $H(a,c_u)$ costs at most (7) in integrated absolute error. In detail, discard the restrictions on $a,c$ and dominate all tilts by $\alpha^{-1}(2/\alpha)^m$ against the original independent indices. At fixed indices and $L$ the change $c\mapsto c_u$ is bijective. The resulting average absolute error is the integral against $F$ of a word difference of $g$, bounded by (5). This step allows arbitrary overlaps $u\cap v$.

Averaging $H(a,c_u)$ over $L$ gives $(N^l H(a,\cdot))(V[u]c)$. Replacing $V[u]c$ here by $c$ costs at most $\beta/4$ by (5) on the output space after dropping the light tilts at cost $(2/\alpha)^m$. The remaining integral is
$$
 \langle 1_E,N^l H_0\rangle
 \ge \langle 1_E H_0,N^l(1_E H_0)\rangle
 \ge \big(\mathbb E 1_E H_0\big)^2\ge\beta.
$$
Inactive $a$ contribute zero. The first inequality uses entrywise nonnegativity and the second uses positive semidefiniteness and preservation of constants. This proves the claim without requiring a mixing time for either walk.

It follows that with mass at least $\beta/4$, at least a fraction $\beta/4$ of the $4^m$ cells are marked. Identify $(u,v)$ with its string of membership-bit pairs. Density Hales–Jewett gives a marked line
$$
 (u,v),\quad (u\cup d,v),\quad (u,v\cup d),\quad
 (u\cup d,v\cup d),\qquad
 d\ne\varnothing,\quad d\cap(u\cup v)=\varnothing .
\tag{9}
$$

## 5. Rearrangement on just one side

On each prospective line the two words
$$
 V[v\cup d] V_{i_0} V_L V[u],\qquad V[v] V_{i_0} V_L V[u\cup d]
$$
contain exactly the same multiset of indexed letters, with signs. They agree on $c$ except for mass $o(1)$. Indeed drop the restrictions and dominate the tilts as in §4, so $c$ is now independent uniform. Each adjacent interchange of distinct independent coordinates costs $o(1)$ in mean normalized Hamming distance by bi-invariance. Inverting one or both generators preserves the commutation distance by multiplying on the two sides. Interchanging two occurrences of the very same generator costs zero. We need no independence of the permutations on either side of the interchanged pair. All lengths are fixed. In particular overlap between $u$ and $v$ causes no problem.

Composing both outputs with $V_W$ and using (8) shows that the two off-diagonal values on a marked line coincide outside this error,
$$
 P_{s_u} b_{v\cup d}=P_{s_{u\cup d}} b_v . \tag{10}
$$
For each line fix $r\in d$. By a second rearrangement, this time only within $V[u\cup d]$, we have
$$
 c_{u\cup d}=\Pi V_{i_r} c \tag{11}
$$
except for mass $o(1)$, where $\Pi$ uses $L$ and the other directions. All these estimates are unconditional. They are not conditioned on the marks.

## 6. Three free choices

For fixed $(u,v,d)$ in (9), on samples satisfying (11) the mass of any prescribed
$$
 (s_u,s_{u\cup d},b_v)=(s,t,x)
$$
is at most $A/n^3$ where $A=(2/\alpha)^{m-1}(2D/\alpha)(C/\alpha)$. In fact first dominate the laws of the $m-1$ directions other than $i_r$ by their original laws at total cost $(2/\alpha)^{m-1}$. Keep the conditional laws of $i_r$ and $i_0$. With $a,W,L$ and the other directions fixed, we have the following bounds.

* The first label requires $V_L V[u]c=P_s a$. Since $r\notin u$, this costs at most $1/n$ over $c$.
* The second label requires $\Pi V_{i_r} c=P_t a$. Given $c\in E$, the light law costs at most $2D/(\alpha n)$ for any one value of $V_{i_r} c$.
* The position requires $U_W U[v] U_{i_0}a=x$. Given active $a$, (3) bounds the cost by $C/(\alpha n)$ over $i_0$.

The bound uses the necessary equality from (11), with no division by the mass of a good event. It also covers coincident sampled values of independent indices.

The cases $s=t$ therefore cost at most $A/n$ per line. Otherwise (10) forces $b_v\ne b_{v\cup d}$ and the triple $(s,t,x)$ determines $x'=b_{v\cup d}$ by injectivity of $P_s$. This gives exactly (1). There are at most $5^m$ prospective lines. After all exceptions the successful mass is at least $\beta/8$ for large orders. Thus the number of ordered boxes is at least
$$
 \frac{\beta}{8 A\,5^m} n^3. \tag{12}
$$
Only a fixed finite sum of constant multiples of the commutation defect was discarded. This proves the fixed-tolerance assertion too.

## 7. Almost invariant matchings and tests using only the endpoints

**Equivalent formulation of recurrence.** The positive-return hypothesis in §1 is equivalent, allowing a change of constants, to the existence of real test families $q_s$ with
$$
 \|q\|\le1,\qquad
 \mathbb E_i\|T_i q-q\|^2=o(1),\qquad
 \liminf_n\langle F,q\rangle>0 .
\tag{13}
$$
In the forward direction use $q=M^{k(n)}F$ with $k(n)$ increasing sufficiently slowly and (5). In particular $q_s$ can be taken nonnegative with row and column sums at most one. Conversely for fixed $k$ one has $\|M^k q-q\|=o(1)$ by telescoping. Hence $\|M^k F\|\ge\langle M^k F,q\rangle=\langle F,q\rangle+o(1)$. The squared norm is $\mathcal R_{2k}$. This proves the equivalence by monotonicity.

**Endpoint criterion.** At density at least $\kappa>0$ the positive-return hypothesis follows if for each fixed word length and sign pattern, using independent original indices,
$$
 \mathbb E_{s,x,w}
 G(s,x)G(s,U_w x)
 1_{\{P_s U_w x\ne V_w P_s x\}}=o(1).
\tag{14}
$$
Use zero when the two entries are not both present. Indeed for any fixed $k$ a lazy word has a mixture of these laws. Its probability of both endpoints occupied, before testing the values, is at least $\kappa^2$ by positivity and constant preservation of the lazy walk on $X$ applied to each $G(s,\cdot)$, then Jensen in $s$. Thus $\mathcal R_k\ge\kappa^2-o(1)$. The proof uses only finitely many lengths for a fixed choice of parameters. This endpoint test is inherited by every positive-density subfamily. Checking only one step in general would leave paths through missing entries uncontrolled.

## 8. Applications


**Separate extensions.** Identify $Y$ with $X$ by any bijection and extend each individual matching $P_s$ to a permutation $T_s$ of $X$. If
$$
 \mathbb E_{s,t} d(T_s T_t,T_t T_s)=o(1), \tag{15}
$$
then the conclusion holds for every fixed positive-density marking. Indeed take $i$ uniform in $S$ and $U_i=V_i=T_i$. Let $d_G(a)=\mathbb E_s G(s,a)$. Discard the rows with $d_G(a)<\kappa/2$ at cost at most $\kappa/2$ in density, and take $h(i,a)=G(i,a)$ on the retained rows and zero elsewhere. Now $C=1$ by the actual Latin property and $\alpha=\kappa/2$. Condition (14) follows by commuting $T_s$ across a fixed independent word, with expected distance at most the length times the left side of (15). Only the endpoints use the original maps. The completed permutations can assign the same output at a position missing for several labels, without any bound on this multiplicity.

In particular for each $\kappa>0$ there is a uniform $\xi>0$ such that a partial Latin square of density at least $\kappa$ with fewer than $\xi n^3$ ordered boxes, for large $n$, has commutation defect at least $\xi$ for **every** identification and every such list of extensions. The same applies to every dense subfamily of a sequence with few boxes. In word form, taking a fixed reference bijection $H:X\to Y$, (15) just asks that $P_s H^{-1}P_t$ and $P_t H^{-1}P_s$ agree almost everywhere on average when the $P$'s are extended to bijections.

**Very many intercalates.** If $\Pr[(H_t^{-1}H_s)^2 x\ne x]=o(1)$ in a full host, (3) of [the cube test](intercalate-cube.md) gives a reference $H_o$ with (15) for $T_s=H_o^{-1}H_s$. Thus every marking of any fixed positive density has $\Omega(n^3)$ ordered boxes, and one can tolerate a sufficiently small fixed defect depending on density. For density near one half the cube test gives an explicit hypothesis without using density Hales–Jewett.

**A genuinely partial test.** Take any family $(U_i,V_i)$ satisfying the first two hypotheses of §1. Require (14) on the actual entries, with no choice of values elsewhere. Even if no permutation extension has been exhibited, the conclusion follows. For example, on a finite abelian group of order $n$ take a uniform translation by the same element on both sides. A word of positive length is a uniform translation, so the endpoint test reduces to comparing $P_s x-x$ at two independent occupied positions on each line. Only one length is then needed.

## 9. Remaining gap

The theorem forces matching returns to decay for **every** dispersed action with almost commuting output in a hypothetical dense system with few boxes. In contrast, the [earlier pattern argument](pattern-compression.md) forces substantial correlations for a particular action made out of the system itself. That action need not commute on either side. No extraction of a dispersed action with both properties is proved here. Nor does the proof treat (13) with an arbitrary representation in place of permutations.

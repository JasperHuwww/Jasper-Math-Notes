# Finite compression for simultaneous four-slot histograms

[PROOF, provisional hand proof for priority audit] This note uses the new idea and estimates in [histogram return §§2–4](ramsey/histogram-return.md), and the direct finite-return argument of [mixed returns §§4–8](mixed-returns.md). It gives a second completion from those histogram inputs. We need neither a limiting coupling of the cross pair nor a disintegration over its transition algebra. We retain the marks of arbitrary fixed positive relative order subsquares.

## 1. Result

The nine-function bound of mixed returns §1 holds for **all** bounded Latin products, also on any Latin subsquare of relative order at least a fixed $\mu_0>0$. In particular both assertions in [large subtables §1](large-subtables.md) hold without (P). To state the combined conclusion, take a product of

* any number of arbitrary Latin tables of orders bounded by $b$,
* any number of binary projective Steiner tables, with no bound on their orders.

For each fixed $b,\mu_0$ there are $\epsilon,c>0$ such that in every Latin subsquare of order $n$ at least $\mu_0$ times the ambient order, selecting $(1/2-\epsilon)n^2$ or more cells gives at least $cn^3$ four-sets on at most seven points for sufficiently large $n$. The host is tripartite. Taking $\mu_0=1$ gives the full-host conclusion proposed in histogram return §1. The proof below also gives the bounded-only result without using the activated fibre extraction in [product phases](product-phases.md).

## 2. Inputs and audit of the twists

Keep the notation $A=(x,y),D=(u,v),B'=(u,y),C=(x,v)$ with $s=B(x,v)=B(u,y)$ and the unweighted switch $K$ from mixed returns. A phase of exponent $m$ means a product over positions of arbitrary local functions taking values among the $m$th roots of unity. Orientations are fixed within an estimate. A vertex residual $U$ is tested for
$$
          \sup_{\text{vertex phases }\chi\text{ of exponent }m}
                       |\mathbb E U\chi|=o(1)
                               \quad\text{for every fixed }m.       \tag{1}
$$
A matched residual $g$ is tested for
$$
          \sup_{\text{cell phases }\theta\text{ of exponent }m}
                        \|g\theta\|_\square=o(1)
                               \quad\text{for every fixed }m.       \tag{2}
$$
Use bounded residuals. The inputs needed below are as follows.

* For a pivot residual $U$ satisfying (1), $U(B(x,y))$ satisfies (2) with even the operator norm. This holds in any convention.
* If $g$ satisfies (2) then for arbitrary $|a|,|d|\le1$ and any fixed-exponent partner phase $\eta$,
$$
                     \mathbb E a(A)d(D)g(B')\eta(C)=o(1).          \tag{3}
$$
* Under (1), for any fixed $r$, $|V|\le1$, any fixed-exponent cell phase $\theta$ and $D_1,D_2$ as in mixed returns (4),
$$
              \mathbb E U(x)V(y)\theta(x,y)D_1D_2=o(1).            \tag{4}
$$
The swapped estimates hold. Each statement is uniform, also in iterated limits by taking diagonal countersequences.

Here is my check of [histogram return §§2–3](ramsey/histogram-return.md), including the slight change to (4). For either local label $r_i$ (the pivot or the orbit of the switches), the subspace $\theta_i L^2(r_i)$ has a product vector only if $\theta_i=\alpha_i(x)\beta_i(y)\gamma_i(r_i)$ for phases of bounded finite order. Indeed $r_i$ is independent of either individual vertex, so the two moduli of a nonzero product vector are constant by taking conditional second moments. With the local data fixed the phase equations modulo one have a rational solution whenever they have a real one, by fixing integer carries and solving the consistent rational system. All orders can be bounded in terms of $b,m$.

If the product vector is absent, the projection $P$ to this subspace satisfies $P\preceq D=I-c(I-P)$ with $D$ separable positive for sufficiently small $c>0$. In fact the two-sided products of the Hermitian spanning lists in histogram return §2 give a spanning family of positive products with **positive** coefficients representing $I$. Small perturbations preserve positivity of the coefficients. Also $D$ has expectation at most $\kappa<1$ on unit product vectors by compactness, hence on products of two density matrices by convexity. For $l$ such positions the product of the projections has expectation at most $\kappa^l$ on arbitrary whole-side product vectors. One can expand the first $D$ as a sum of positive products, obtaining from each two separate positive partial traces on the remaining letters. The sum of their trace products is at most $\kappa$ times the original trace product by testing the two local reduced matrices. Iterate. In particular no independence among the letters inside either side is required.

For the first input apply this estimate with the pivot label to two arbitrary operator-norm tests. If the number of nonsplitting positions stays bounded, expand those by vertex indicators and on the rest absorb the three phases. The resulting pivot test still obeys (1). Its bounded-complement projections in mixed returns (2) vanish, since an arbitrary fixed number of exceptional letters can be tested by bounded sums of product signs. Mixed returns §2 now gives the operator bound. For (4) use the orbit label instead. If $l$ positions do not split, the product $D_1D_2$ has component degree at most $2r$ and bounded $L^2$ norm. On twisting this product, the squared projection norm of a unit whole-side product test is bounded by
$$
                   \sum_{j=0}^{2r}\binom lj\kappa^{l-j}
$$
for $l\ge2r$. Split each of the $l$ positions between its twisted component-constant space and the orthogonal complement. With boundedly many failures expand those positions, and absorb the invariant phase on the remaining positions into $D_1$. This preserves the conditional norm and the image projections since they commute with component multipliers. Apply mixed returns (4). This proves the low-degree **image** version needed here.

For (3) the partner phase is included in the unitary pullback at $s$ by multiplying the row output at $x$ by $\eta_i(x,P_s x)$ locally. Normalize at a base row and column as in product phases §2. These are unitary monomial arrays generating finite groups of uniformly bounded order at fixed partner exponent. The doubled contraction on a summand with $l$ nonscalar positions is bounded as in product phases §3 by $(1-c'/2)^{l/4}$ for some $c'>0$. This uses the character multiplicities only through the lower dimension two on the complement. On all other summands freeze the boundedly many nonscalar positions, and the scalar factors give a product phase of fixed finite exponent, possibly larger than the partner exponent. Apply (2), using cut-to-operator convergence for bounded kernels and taking the maximum over the orthogonal summands. This verifies why testing just a single exponent in (2) would be insufficient.

## 3. Labels and the return law

Work on a contrary sequence for nine marks. Include any fixed vertex indicators at the outset. As in mixed returns §4 select increasing external lists of vertex labels and deterministic tags. Now a deterministic level consists of finitely many raw positions and finitely many buckets of identical labelled factors. On each bucket record the histogram of local **cells** modulo a fixed positive integer. Its three projections give vertex histogram tags. Record the corresponding raw cell or vertex at raw positions. Use the same cell tags for all three pivots. A level can be refined by splitting buckets, extracting raw positions, and taking a common multiple of the moduli. A fixed finite list of product phases on cells or vertices is measurable at such a level by splitting according to the actual local functions. Along subsequences all bounded-size buckets may be moved to the raw list. The remaining buckets grow in size. At every level the number of tags is bounded before passing to the sequence limit.

For each $F_i$ let $p_i^a$ be its mean given the level-$a$ external vertex tags on all three sides **and the whole level-$a$ cell tag**. Require $(F_i-p_i^a)h(s)$ to satisfy (2) in the iterated limit for every earlier pivot indicator $h$. Require each earlier vertex cylinder $U$ minus its mean $\bar U_j$ on deterministic **vertex** tags to satisfy (1). A witness in (2) adds two vertex sets and the cell phase to the conditioning, gaining squared norm at least the squared correlation. A witness in (1) adds the vertex phase. All vertex projections of deterministic tags belong to the external labels. At stage $j$ test exponents at most $j$ and earlier indicators at tolerance $1/j$ and recheck until simultaneous success. All partition refinements preserve monotonicity of the energies, so the construction and the Cauchy property of mixed returns §4 apply. Stabilizing a bucket as raw can be implemented by the next stage, with the same cofinal-level argument.

Write $R_4$ for the event of identical tags in all four cell slots at a fixed deterministic level $j$, $R_2$ for the agreement of $A,D$ only, and $\mathbb E_j$ for conditioning on $R_4$. By [histogram return §4](ramsey/histogram-return.md) both probabilities stay positive at each fixed level, all four individual cell laws are asymptotically uniform in total variation under either conditioning, and
$$
                  \mathbb E_j a(A)d(D)
                   =\mathbb E[a(A)d(D)\mid R_2]+o(1)              \tag{5}
$$
uniformly for two bounded tests.

For clarity, the marginal assertion follows from the finite Fourier expansion of the histogram differences. On each long bucket a character nontrivial on the group generated by the local increments has mean **absolute conditional expectation** strictly below one given any specified slot. A nontrivial value at some local outcome competes with the loop value one at that slot. For (5) expand $1_{R_4}$ after inserting $1_{R_2}$. The twisted switch on any component contracts strictly unless its weight is a gradient. Equality in the norm inequality forces this because there are loops of weight one and the component is connected. A failure on one component yields exponential decay in the bucket length after averaging the conditional norms, even with $1_{R_2}$ by finite expansion in the two endpoint tags. A gradient on every component integrates to a phase on the local cell alphabet with the same exponent, by choosing one base point per component. Its product cancels exactly on $R_2$. The surviving fraction is positive and the same for every two-end test, so it cancels in conditioning. This argument needs only two-end tests in (5).

## 4. Checking the matched marginal after reweighting

Let $U,V$ be fixed external row and column atoms, $R=UV$, $z_j=\bar U_j\bar V_j$. Let $H$ be a fixed external pivot indicator. We claim all of mixed returns (5)–(6), with $t_j$ allowed to depend on the complete cell histogram tag, and with equality of deterministic vertex tags of the two rows replaced by $R_4$. The following check of the **third** line of (5) avoids an independence assumption about the matched partner.

First fix $j$ and expand $1_{R_4}$ by Fourier on the buckets. Raw slots have only finitely many possibilities and can equally be expanded in local phase functions. Each term is a product of one product phase per slot, of fixed exponent for this level. Inserting a fine residual at a vertex at fixed $j$ is justified as follows.

* For the fresh pivot use (3) with the first input of §2 on the residual. Phases of $A,D$ are absorbed into the endpoint tests. For the actual pivot with a bounded cell weight measurable on the level-$j$ tag, use the first input alone, expanding that weight into phases.
* At $D$ against a bounded test on $A$, use (5) and then expand $1_{R_2}$ in its endpoint tags. Each term is covered by (4) with one factor constant and the other a truncation of $K f$ at arbitrarily large fixed degree. This works also after one of $U,V$ has been replaced by its finer conditional mean.
* At $C$ against an arbitrary test on $B'$, first fix **$y$**. With $x,s$ independent uniform we have $v=P_s x,\ u=P_s^{-1}y$. All four cell phases now combine into one product phase in $(x,s)$, allowed to depend on the frozen $y$. The multiplying test on $B'$ becomes just a bounded test of $s$. Thus the residual in $U(x)$ is tested by a bounded function of $s$, a bounded function of $v$ and a product phase in $(s,v)$, using $x=P_s^{-1}v$. Apply the first input of §2 with $x$ as the pivot. To replace $V(v)$ use that same argument on $(s,x)$, with $v$ as pivot. Uniformity over phases for each fixed exponent permits averaging over $y$. No independence between the partner and the return event is being asserted.

After these fine replacements lower the vertex means to level $j$ by their Cauchy property and the asymptotically uniform slot marginals. On $R_4$ all four vertex tags agree, so the fresh pivot mean is a function of the tag at $A$, and the two means on $C$ multiply to $z_j(B')$. This proves all the stated estimates. For the actual-pivot line the corresponding expectation is in the original single-cell law.

## 5. Compression on a single histogram class

For any real $|d|\le1$ on cells and $0\le t_j\le1$ depending only on the complete cell tag at level $j$, the conclusion is again
$$
   \mathbb E_j t_j R(A)R(D)(d(A)+d(D))^2
       \ge 2(1-\rho)\mathbb E t_j R z_j d^2-o_j(1).              \tag{6}
$$
Keep $\rho<1$ and the image projections $P_{\le r}$ of mixed returns §3. Only the cross term needs further proof, since §4 covers the two squares.

Use (5) with the weight at $A$ to change the conditioning to $R_2$. At raw positions equality of $A,D$ freezes the entire rectangle at a common uniform cell. Work on one such raw section, using the switch on the remaining positions. Let $\mathcal G$ be the product of the histogram groups of the remaining buckets. For each bucket take the subgroup generated by $e_D-e_A$ on local switch edges, and let $\mathcal J$ be the product of these subgroups. Put $g=|\mathcal J|$. The probability of equal endpoint histograms is $1/g+o(1)$ by Fourier inversion. For any one histogram atom $I$ and $D_0=P_{\le r}w$ with $|w|\le1$, we have at fixed level and degree
$$
                     \mathbb E 1_I |D_0|^2
                              \le g^{-1}\|D_0\|_2^2+o(1).          \tag{7}
$$
Indeed expand $1_I$ by characters of $\mathcal G$, each coefficient of modulus $1/|\mathcal G|$. The $|\mathcal G|/g$ characters annihilating $\mathcal J$ are bounded trivially. For any other character the local cell phase in some growing bucket is nonconstant on a component. Its projection to the component-constant space has squared norm $\nu<1$. The product phase on a bucket of length $l$ has squared projection onto component degree at most $2r$ bounded by
$$
                     \sum_{h=0}^{2r}\binom lh(1-\nu)^h\nu^{l-h}
                              \longrightarrow0 .
$$
Use the binomial interpretation also at $\nu=0$. The square $|D_0|^2$ has degree at most $2r$ and bounded $L^2$ norm by conditional hypercontractivity. This proves (7). No operator norm bound on the twist of the **four**-slot law is needed here.

For fixed $\alpha>0$ trim $U,V$ at an auxiliary deterministic level $h$ exactly as in mixed returns §6, giving $R'$. Put $w_I=1_I R'd$ and $D_0=P_{\le r}w_I$. Since $1_I$ is a finite sum of phases, (4) permits the two replacements in
$$
     \|D_0\|_2^4\le\|w_I\|_2^2 \mathbb E 1_I R'|D_0|^2 .
$$
Specifically take residuals of the **trimmed** cylinder indicators at still finer levels, then lower to level $h$ using the fourth moment of $D_0$. Handle the raw section by inserting its fixed vertex restrictions as in mixed returns §6. The deterministic means $\bar U_j,\bar V_j$ are constant on the cell atom $I$ in the given raw section. Therefore (7) gives
$$
      \|D_0\|_2^2\le
        \frac{(\bar U_j+\alpha)(\bar V_j+\alpha)}{g}\|w_I\|_2^2+o(1)
$$
in the limit at fixed $j,r$ with the fine and auxiliary levels sent to infinity in that order. The use of (4) here is for two projected factors, which need not themselves be images of bounded functions under one step.

With $t_I$ the value of $t_j$ in this atom, the trimmed cross term on the raw section conditioned on endpoint agreement is
$$
               (g+o(1))\sum_I t_I \langle w_I,K w_I\rangle .
$$
Apply mixed returns (3). The factors $g$ and $1/g$ cancel. The tail costs at most $g\rho^{r+1}$ because the atoms are disjoint, and the sum of the energies with weight $t_I z_j$ is the single-cell expectation of $t_j R'z_jd^2$. Average the raw sections. The two-end trim cost tends to zero as $j\to\infty$ at fixed $\alpha$ by the Cauchy property and uniform marginal limit. First take $r\to\infty$ at fixed $j$ after the preceding estimates, then $j\to\infty$ and $\alpha\downarrow0$. This gives the cross term bound, and proves (6).

## 6. The implication and the relative conclusion

Repeat mixed returns §7 with the following explicit changes. Fix the coarse external level $a$ and take $j$ sufficiently late that the return tags include its entire cell tag $I_a$. For each coarse transverse rectangle $R$ and each $I_a$, let $H_{R,I_a}$ be the union of coarse pivot atoms triggering $p_i^a+p_{i'}^a>1+\tau$ on that choice. Put the additional factor $1_{I_a}(A)$ in the corresponding summand of $W$. On return this is also the tag at $B',C,D$. Releasing return at fixed $j$ and expanding in phases, each linear matched replacement follows by (3) and (2) for the corresponding residual multiplied by the **earlier pivot indicator**. All cell phases at the matched position are included in (2). The bound on a reweighted matched marginal is unchanged. Before using §4 sum over $I_a$ and drop the pivot indicators by disjointness. This avoids multiplying the approximation error by the number of cell tags.

In (11) of mixed returns change $H_{R,I_a}(s)$ to its deterministic vertex mean by §4, with the cell multiplier $1_{I_a}(A)$. Apply (6) to each term. Discarding $z_j<\lambda$ costs at most $\lambda$ per coarse rectangle **after summing over the cell tags**, since the two deterministic vertex tags of an unconditioned cell are independent. This step does not use independence given a whole histogram. In moving to the actual pivot use the single-cell line of §4 with the same coarse tag multiplier. The total small-trigger loss is still at most $\beta+o_j(1)$ by disjointness. Thus (12) of mixed returns, and hence its single-cell implication (10), hold with the new conditioning on the entire selected cell list.

This implication needs no density assumption. For a fixed positive relative order subsquare pad the nine marks by zero and put its three vertex indicators into the initial labels. The finite sign inequality conditional on the subsquare and the relative half-density premise force all nine means to equal $1/2$ there. For complementary errors use the **ordinary unconditioned** rectangle law and linear replacement via (3) with partner phase one, exactly as in [large subtables §7](large-subtables.md). Its §3 ten-slot palette lower bound inside the subsquare supplies the contradiction. Apply the binary splitting in its §8 and the simultaneous ternary comparison to get §1 above.

This proof depends on the local operator and palette inputs, the finite sign enumeration and the half-cap and binary comparison inputs for the host application. It gives no bound independent of $b$ or $\mu_0$, no all-density assertion and no general BES theorem. In particular grouping a single growing arbitrary table as a new bucket is not permitted.

## 7. Checks

[DATA] [Checker](code/check_codex_histogram_compression.py), seed 94217. Over modulus two the local two-end and four-slot increment ranks were $(2,3)$ at order two and $(6,12)$ at order three. The checker enumerated 4,104 twists on the increment groups. The gradient sets agreed exactly with the sets induced by the two-end characters, of sizes 4 and 64. There were 16,408 strict single-slot marginal contractions. It also checked the Fourier bound including the summed finite error on 2,658 histogram atoms through length 13, and the monomial gauge on 7,920 terms in all six orientations, including the nonabelian group of order six. These checks cover finite algebra, not the asymptotic implications or existence of a numerical threshold.

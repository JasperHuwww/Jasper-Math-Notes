# All six crosses under trilinear approximation

[PROOF, provisional hand proof] We strengthen the qualitative transfer in [box concentration §4](box-concentration.md). There is no uniform integrability at the level of three-coordinate boxes in the hypothesis below. The independent probes are actual cells of the prescribed mark.

## 1. Statement

Let $A\subseteq T$ be partial Latin tables on three parts $X,Y,Z$ of size $n$, with $|A|\ge\delta n^2$ for some fixed positive $\delta$. Suppose that $T$ admits uniform trilinear approximation in the sense of [trilinear compactness (1)](trilinear-compactness.md). Then for any fixed $h\ge2$,
$$
                        \liminf_n T_h(A)>0,                       \tag{1}
$$
where $T_h$ is [box concentration (1)](box-concentration.md). This means that a positive proportion in the $n^{2h}$ denominator of ordered $h$-tuples of cells have all six crosses per pair occupied in $A$. The assertion is uniform over the marks, for the fixed sequence of containers. It also holds with fixed parameters and a common partition bound function.

Let $E\supseteq A$ be any partial table with $N(E)=o(n^3)$. It need not contain $T$ or be contained in $T$. Then every prescription of the $6\binom h2$ crosses has positive density, with ones occupied in $A$ and zeros absent even in $E$. Hence for each fixed $k$ a positive fraction of the $k$-tuples of actual probe cells of $A$ admit **all** $64^k$ answers, each with a positive fraction of all possible responding cells in $A$. This follows by the successive changes and private roles in [box concentration §4](box-concentration.md). As there, unwanted coincidences can be excluded by [five crosses §2](five-crosses.md).

For (1) it is enough that some positive-density submark admit the approximation. If (1) fails on a subsequence of vanishing counts, the obstruction to (H) constructed in [trilinear compactness (2)](trilinear-compactness.md) occurs in **all** orientations on a further subsequence, for any sequence of containers of such a submark. The proof uses the bounded vertex tests from that note, without any spectral hypothesis on the matching walks.

## 2. Passing the hypothesis to an arbitrary submark

Uniform trilinear approximation is hereditary. Otherwise on a subsequence, by [trilinear compactness §3](trilinear-compactness.md) there would be $m\to\infty$ triples of real vertex functions $u_i,v_i,w_i$ bounded by one and forming Bessel families with bound one on the three axes respectively. For
$$
                          R=\frac1m\sum_i u_i v_i w_i
$$
the mass $\mathbb E n1_A R$ would be bounded below by some $\zeta>0$. Hence $\mathbb E n1_T R^2\ge\zeta^2$ by Cauchy. At any fixed accuracy $\eta$ apply the trilinear approximation to each summand in $R^2$. The new integral is bounded in absolute value by the mean over $i,j$ of $\|P_X(u_i u_j)\|_2$, using the vertex degree bound. At each $i$ the family $(u_i u_j)_j$ has Bessel bound one by multiplication by $u_i$. Thus the mean is at most $\sqrt{M(\eta)/m}$ by taking the trace on the partition space. This gives
$$
                     \zeta^2\le\eta+\sqrt{M(\eta)/m},             \tag{2}
$$
a contradiction. The proof needs the Bessel bound on just one axis after passing to the larger table. In particular with $\zeta=(\epsilon/6)^4$, $\eta=\zeta^2/2$, the submark admits accuracy $\epsilon$ with at most $2^m$ atoms per axis for every integer $m>4M(\eta)/\zeta^4$ by the finite construction in that section.

## 3. Replacing the crosses, independently of the size of the role model

Write $F,G,H$ for the actual projections of $A$ on $XY,XZ,YZ$. Take any $[0,1]$-valued predictors $F_0,G_0,H_0$ with cut discrepancies $o(1)$. In the integral defining $T_h(A)$ one may replace all three projections on all pairs by their predictors at a total cost $o(1)$. Indeed at **fixed** $\eta$ replace each of the $h$ role weights $n1_A$ by its product-partition average from §2. When testing a single role, freeze all other roles. Every incident factor is now unary in one of the three free variables. The integral of the product of the other nonnegative role weights is at most one. The total cost is at most $h\eta$.

At this fixed tolerance, discard for every role all atoms on any axis smaller than $\beta n$, at total cost at most $3h M_A(\eta)\beta$ where $M_A$ is the partition bound from §2. The averaged role weights have vertex marginal densities at most one and are now bounded pointwise by $\beta^{-3}$. Thus the cut replacements cost $o_{\eta,\beta}(1)$ by freezing all but the two tested variables, which always come from **different** roles. A pair of tested variables never occurs together in any remaining factor. Restore the discarded atoms and then the original role weights, for the same bounds as before, now testing with the predictors. Let $n$ increase first, then $\beta,\eta$ decrease in that order. This proves the claimed replacement. The number of bins needed at accuracy $\eta$ never enters the lower bound in §4.

## 4. A lower bound for the predictor integral on the original role law

Pass to a further subsequence with slowly refined predictors as in [pattern compression §2](pattern-compression.md). In addition to cut convergence these predictors admit fixed-size step approximations to every fixed $L^1$ accuracy. Write $d\mu(e)=1/n^2$ per actual cell $e\in A$. For each of its three projections, the mass on which the corresponding predictor is less than $2a$ is at most $3a+o(1)$ for fixed $a>0$, by [two probes (2)](two-probes.md). For $a=\delta/36$, keep only cells where all three predictors are at least $2a$. Call the remaining measure $\mu'$, with total mass at least $\delta/2$ eventually.

Fix a small $\xi>0$. Partition $X,Y$ into at most $M$ bins each, bounded independently of $n$, such that the following replacements have mean absolute error at most $\xi$ on uniform vertex pairs. In $F_0(x,y)$ or $G_0(x,z)$ resample $x$ uniformly within its bin. In $H_0(y,z)$ resample $y$ uniformly within its bin. Such partitions follow by the step approximations and the triangle inequality. Refine them jointly as needed. There is **no bin restriction on $Z$**.

Let $p_I=|I|/n$, $q_J=|J|/n$. Sample the $h$ roles from the finite measure
$$
       \sum_{I,J}(p_I q_J)^{1-h}
           \left(\mu'|_{\{x\in I,\ y\in J\}}\right)^{\otimes h}.   \tag{3}
$$
Use only nonempty parts. The mass of a box $I,J$ under $\mu'$ is at most $p_I q_J$ by pair uniqueness. The total mass of (3) is at least $(\delta/2)^h$ by Jensen and at most one.

For $i\ne j$ the marginal of **the entire role $j$ and just $x_i$** in (3) is dominated by drawing $j$ in $\mu'$ and $x_i$ uniformly in the $X$ bin of $x_j$. Indeed the other $h-2$ roles cost at most $(p_I q_J)^{h-2}$. The $x_i$ marginal of the restricted role is bounded by $q_J$ against uniform measure on $I$ in the original $1/n$ units, again by the $XY$ projection. This leaves exactly the factor $1/p_I$. The same holds for $y_i$ with $q_J$.

Consequently $F_0(x_i,y_j)$ and $G_0(x_i,z_j)$ differ from their values on role $j$ in absolute mean by at most $\xi$ each. The same holds for $H_0(y_i,z_j)$. Use the bounded pair densities on role $j$ and the marginal dominations just proved. With $d=3h(h-1)$ choose $d\xi/a\le(\delta/2)^h/4$. Outside a loss of at most $(\delta/2)^h/4$ every crossed predictor is at least $a$.

Discard bins with $p_I$ or $q_J$ smaller than $\theta$, where $2M\theta\le(\delta/2)^h/4$. This costs at most another $(\delta/2)^h/4$ by the single-role domination. The remaining measure in (3) has density bounded by $\theta^{-2(h-1)}$ against the original $\mu^{\otimes h}$. Thus the desired predictor integral has lower bound
$$
                     \tfrac12(\delta/2)^h a^d\theta^{2(h-1)}.     \tag{4}
$$
This is positive independently of $n$ along the chosen subsequence. It uses no control over the conditional distribution of $z$ given the bins of $x,y$. Combining with §3 proves (1) by the subsequence principle.

## 5. Scope

For a fixed $h,\delta$ the lower bound here can be made uniform over all families sharing a trilinear partition bound. Otherwise use a sequence with $T_h\to0$, allowing a common bound for each fixed accuracy eventually by diagonal choice. Applying the same argument gives a contradiction.

The nonconcentration condition [two probes (19)](two-probes.md) implies trilinear approximation by truncating heavy boxes at high fixed density and using [box concentration §2](box-concentration.md) at a small fixed cut tolerance. The resulting bounded step model approximates on all vertex products. Conditional averaging the original measure onto that partition instead increases the error by a factor at most two, by applying the estimate also to the conditional expectations of the tests.

The reverse does not hold. Take products of the first $j$ groups in a list of growing least nontrivial representation degree, for instance the groups in [the skew example §5](qh-counterexample.md) at successive odd primes. A bounded-degree irreducible uses only finitely many initial factors, uniformly in $j$, by the tensor product decomposition. Thus the group tables satisfy trilinear approximation by [trilinear compactness §7](trilinear-compactness.md). Yet for each fixed initial product of order $m$ the table is covered, for all large $j$, by its $m^2$ quotient-cell boxes of total volume fraction $1/m$. This disproves (19). This example illustrates the distinction between the two hypotheses and does not have scarce four-cell counts.

The proof of §4 always gives a lower bound with predictor factors, even without trilinear approximation. For a general host it is §3, the passage back to actual projections on independent roles, that remains to be justified or replaced. The result gives no identification of the two independent initial roles at a shared vertex.

[DATA] [Rational tests](code/check_codex_compact_crosses.py) at four role counts include 59,356 bin marginal bounds, 588 predictor comparisons and 42 trilinear replacement bounds. They check finite normalization and inequalities only.

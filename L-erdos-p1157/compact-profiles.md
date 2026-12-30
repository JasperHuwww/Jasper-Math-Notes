# Square laws over a possibly singular three-coordinate limit

[PROOF, provisional hand proof for independent audit] The product-discrepancy condition of [independent profiles](independent-profiles.md) can be removed entirely, with a different probability model. This describes limits of the **joint** coloured statistics, rather than only testing the power-four benchmark. The result uses the sequential (H) of [one-step signs](one-step-signs.md). All normalizations below are in full ambient units even for partial Latin tables.

## 1. Statement

Consider a sequence of partial Latin tables on three sets of order $n\to\infty$ with (H) in at least one orientation. Write $\mu_n$ for mass $n^{-2}$ per occupied cell, made into a measure on three copies of $[0,1]$ by ordering the vertices on each part and spreading each cell independently and uniformly over its three intervals of length $1/n$. Write
$$
      d_3(\nu,\xi)=\sup_{|u|,|v|,|w|\le1}
           \left|\int u(x)v(y)w(s)\,d(\nu-\xi)(x,y,s)\right|
$$
with real measurable tests. Each pair marginal is bounded by Lebesgue product, including for any submark. Use the following subsequence convention.

* From every subsequence one may extract a further subsequence and order the vertices so that $\mu_n\to\mu$ in $d_3$. The measure $\mu$ can be singular. This extraction uses only [trilinear compactness (1)](trilinear-compactness.md), implied by (H) even in one orientation.
* On **any** such convergent sequence the limiting family of colour densities and ordered four-slot joint masses in the orientations satisfying (H) is as follows. Split $\mu$ into nonnegative measures $\lambda_c$ for $1\le c\le q$, with $\sum_c\lambda_c=\mu$. The colour densities are their masses. In the $Z$ orientation write
$$
  \lambda_c(dx,dy,ds)=A_s^c(dx,dy)\,ds,\qquad
  P_c(x,y)=d(\lambda_c)_{XY}/d(dx\,dy).
$$
For colours $c,d$ on the two arms and $e,f$ at the crosses use
$$
      \mathcal S_Z(c,d,e,f)=
           \int ds\int A_s^c(dx,dy)A_s^d(du,dv)\,
                                     P_e(x,v)P_f(u,y).             \tag{1}
$$
Permute the coordinates in other orientations, using the **same split**. Take the closure of this family in the finite-dimensional space of statistics. The actual sets converge to it in Hausdorff distance. Use full units $n^2,n^3$ for colours and ordered descriptions. A missing required position contributes zero.

Each conditional arm measure here has both marginals dominated by Lebesgue measure for almost every $s$, since the original $XZ,YZ$ marginals are dominated. Thus the cross pairs under the two conditionally independent arms are dominated by product, and (1) is independent of all versions. One construction of the conditional measures is to take the Radon–Nikodym derivatives in $s$ for dyadic rectangles in the other two variables. Outside a common null set they give consistent masses with the stated marginal bounds. The construction of §2 on the dyadic tree gives the desired measures and measurability follows on the generating rectangles.

The ordered statistics are ordinary cell counts. In particular at the finite level, if the $\lambda_{n,c}$ are the spread-out measures of actual colours, (1) is **exact** with those measures, including repeated positions. Independent conditional arm samples are exactly the two choices on the matching, each in units of $1/n$. An endpoint pair determines a unique host cell if present, so the two marginal densities read its actual colour indicator. For a general limit, one must retain the conditional joint arm law, even when each of the three pair marginals is uniform.

## 2. Obtaining the common space

Suppose first only that the vertex approximation property (1) of [trilinear compactness](trilinear-compactness.md) holds. At accuracies $2^{-j}$ choose the three partitions and make them nested by common refinement through each $j$. For any refinement the error is at most twice the starting one, by testing the starting error against the original functions and against their refined conditional expectations. The number of parts stays bounded at each fixed level. Order the vertices lexicographically by their nested classes up to a slowly growing level so that all fixed initial levels are eventually present. Then the partition classes become intervals. The same approximation bounds hold on the continuum for the spread-out measures, since their integrals use just the conditional means on the original vertex intervals.

Take a subsequence on which the interval endpoints and all box masses converge at every fixed level. Each step approximation converges in $L^1$ to the corresponding interval density on the limiting boxes. Indeed shrinking atoms have vanishing total mass by the one-coordinate bound, and all other box volumes stay positive. Thus $\mu_n$ is Cauchy in $d_3$. To see it has a measure limit, take limiting masses on the dyadic products. These are consistent nonnegative masses of total at most one with each pair projection dominated by product. The associated measure may be obtained by descending the finite branching tree according to the conditional child weights and mapping the resulting binary strings to the three intervals. Dyadic boundaries are null by the marginal bounds. The result $\mu$ has the required pair domination by approximation on dyadic sets. Integrals against any fixed bounded product tests converge by one-variable $L^1$ approximation and the one-variable marginal bounds. The Cauchy estimate against all such tests therefore passes to $d_3(\mu_n,\mu)\to0$.

This construction does not separately reorder the vertices according to the colours. Such a reordering might change the chosen representative of $\mu$.

## 3. Splitting nearby measures

The following elementary statement avoids a compactness assumption on a moving sequence of colourings in the **already chosen** order. If $\nu,\xi$ are positive measures of mass at most one and $d_3(\nu,\xi)$ is small enough in terms of $\eta,q$, every splitting $\nu=\sum\nu_c$ admits a splitting $\xi=\sum\xi_c$ with
$$
                         d_3(\nu_c,\xi_c)\le\eta                  \tag{2}
$$
for all colours. The result is symmetric.

Indeed the splitting densities relative to $\xi$ form a weak-star compact convex set of probability vectors. Equivalently one can take limits on a countable dense subset of $L^1(\xi)$ of all their integrals, extending by domination. If the inequalities are infeasible, already finitely many are infeasible. Separate this system from the attainable vectors as in [square profiles (4)](square-profiles.md). A convex combination of signed constraints then gives functions $g_c$ which are sums of products of three unit-bounded unary functions, with sum of absolute coefficients across the entire list at most one, satisfying
$$
           \eta <\sum_c \int g_c\,d\nu_c-\int\max_c g_c\,d\xi
                         \le\int\max_c g_c\,d(\nu-\xi).
$$
For the first inequality the support function on the $\xi$ side is attained by choosing a maximizing colour, breaking ties in a fixed order. Approximate the maximum on $[-1,1]^q$ uniformly to within $\eta/4$ by a fixed polynomial, for instance by averaging its values after independent binomial rounding of the rescaled coordinates. Each monomial after substitution has a product-test expansion of absolute coefficient sum at most one. Thus the last integral is at most $\eta/2+C_{\eta,q}d_3(\nu,\xi)$, a contradiction at sufficiently small distance.

In the direction of producing colours on an actual table one can round a split of $\mu_n$ to true colours when the **target** is a fixed split of $\mu$. Approximate its Radon–Nikodym probability vector in $L^1(\mu)$ by the conditional means on a fine fixed dyadic product partition. The same step vector times $\mu_n$ differs from that vector times $\mu$ by $o(1)$ in $d_3$ for fixed partition, by summing the errors over its boxes. Averaging the step probabilities on the individual cell cuboids costs $o(1)$, since only cuboids touching a fixed partition boundary can change. Colour independently with the resulting probabilities. For unit sign tests on the three vertex sets the normalized error exceeds a fixed $u>0$ with probability at most $2\exp(-c u^2 n^2)$ by the exponential moment bound for independent bounded summands. A union bound over $2^{3n}q$ tests suffices by multilinearity. Let the dyadic accuracies improve slowly to realize the fixed split in $d_3$. No rounding of an arbitrary highly oscillatory continuum colouring inside a vertex is asserted here.

## 4. Inheriting the crossed estimate at a fixed limit

Fix an orientation satisfying (H). We use (C) with arbitrary unit-bounded tests at the two crosses on the entire pair space, including holes, and two marked arm measures dominated by the unmarked table. This follows by the Cauchy argument for partial matchings in [mixed lifts §2](mixed-lifts.md), using order $n$ on the three parts and zero extension on undefined matching moves. Sequentially, for every $\epsilon>0$ there is $t>0$ such that at sufficiently large $n$ the absolute count is $\le\epsilon$ whenever at least one cross test has cut norm at most $t$. Here use the normalized supremum against two unit-bounded unary tests. Otherwise a subsequence contradicts (H).

The same estimate holds in (1) with arbitrary $0\le A^1,A^2\le\mu$ as arm measures and arbitrary bounded pair functions $F,G$ at the crosses, whenever the cut norm of $F$ is at most $t/2$. This assertion is uniform on the limit space. To prove it, hold the four tests **fixed**. Approximate the two arm measures in $d_3$ by actual weighted marks via the step approximation at the end of §3, omitting rounding. Approximate each crossed function by its average on the grid of actual vertex intervals in the two parts. These averages contract cut norm and converge in $L^1$ to the originals, by approximation with fixed dyadic steps and the boundary estimate.

For these approximations the integral converges to the desired one. Indeed, the cost of changing either crossed function is at most its $L^1$ error by pair domination of independent arms. Approximate both fixed crossed functions by fixed rectangle steps. For one term in the resulting expansion the integral is
$$
          \int a(s)b(s)\,ds,\qquad
          a(s)=\int u(x)v(y)\,dA_s^1(x,y),
$$
with $b$ of the same form for the other arm. Each such coefficient converges in $L^1(ds)$ by $d_3$ convergence, testing the difference by its sign in $s$. All coefficients are bounded by one. This proves convergence and hence the asserted crossed estimate. No smallness hypothesis is needed on the other cross. The argument does not try to pass a statement for moving measurable tests through weak convergence.

## 5. Continuity for moving colours

Suppose actual coloured measures $\lambda_{n,c}$ and splits $\lambda_c^{(n)}$ of $\mu$ have $d_3$ differences tending to zero. The splits on $\mu$ may now vary. For each requested statistic the two values in (1) differ by $o(1)$.

Take $\epsilon,t$ as in §4. In the actual table approximate the two crossed pair indicators by bounded step functions on vertex sets, each with cut error at most $t/4$. The partition sizes are bounded in terms of $t$ alone by the elementary energy proof of [independent profiles §2](independent-profiles.md). For signed unary tests, one can split at the two signs witnessing a failure. The step functions are constant on the original vertex rectangles. Their cut errors relative to the corresponding pair densities in the split of $\mu$ are at most $t/4+o(1)$ by (2), testing the third coordinate by one. Thus by §4 one can replace both crosses on both sides at total cost at most $4\epsilon$. For the resulting counts the last calculation in §4 compares all terms directly, even though the partition sets now vary with $n$. There are boundedly many terms and the differences in the conditional coefficients are bounded in $L^1$ by the same $d_3$ errors, uniformly over the sets. Let $\epsilon$ decrease.

Apply (2) to each actual colouring, with errors tending slowly to zero, to obtain the first direction of §1. To obtain the other, realize any fixed split as at the end of §3 and apply the same comparison. A finite net of attainable limit vectors at each fixed accuracy gives Hausdorff convergence. This proves the theorem.

The proof for full Latin tables also gives a converse. Suppose every subsequence admits a further $d_3$ limit after ordering, and on every convergent sequence actual marks converging in $d_3$ to a fixed submeasure obey (1). When the three pair projections of marks are cut-uniform at density $\alpha$, they need not converge in $d_3$ in the given order. But [compact crosses §2](compact-crosses.md) applied to their uniform trilinear approximation, and §2 above with simultaneous refinements for host and mark, give a common order and subsequence with both limits. To see the needed approximation for the host, a $d_3$ limit obtained as above can be approximated in $d_3$ by any sufficiently late fixed member of its converging sequence. This member is a finite step function. On another member, use the same cuts rounded to whole vertex intervals at negligible boundary cost and take the conditional mean, losing at most a factor two. Thus one may first extract a convergent sequence and then invoke heredity there. All three pair densities of the limiting mark are $\alpha$, so its $Z$-degree is $\alpha$ almost everywhere. Formula (1) gives exactly $\alpha^4$. The single-density converse of [parity counting §1](parity-counting.md) proves (H) in that orientation. In fact just the lower inequality at one fixed $0<\alpha<1$ suffices for this direction.

## 6. Positive mass and a quantitative special case

For any positive submeasure $\lambda\le\mu$ of mass $\delta$, each four-hit value in (1) is positive. Here $P$ denotes the two-endpoint density of $\lambda$. Discard rows $x$ with $\int P(x,y)\,dy<\delta/2$, retaining positive row measure. Group a positive-measure subset $I$ of the remaining rows of this **fixed limit** within $L^1$ distance $\epsilon$ of one such row $p$, possible by separability. Put $J=\{p\ge\delta/4\}$. Every row in $I$ has $P$-mass at least $\delta/4-\epsilon$ on $J$, and the exceptional positions of $P<\delta/8$ there have row measure at most $8\epsilon/\delta$. Restrict both arms to $I\times J$. Their joint mass is at least $|I|^2(\delta/4-\epsilon)^2$ by Jensen. For a bad first cross integrate the other coordinate of its second arm at fixed $s$: the marginal of the required row is bounded by Lebesgue measure on $I$. After integrating the first arm in $s$, its column marginal has density at most $|I|$ by $P\le1$. Thus the bad mass per cross is at most $8|I|^2\epsilon/\delta$. Choosing $\epsilon$ small before $I$ is chosen proves positivity. For a uniform bound along an actual sequence with (H), use the simultaneous compactness of the host and the marked measures after reordering as in §5. This recovers the positive-density conclusion on partial hosts.

If $\lambda$ has a density $F$ bounded by $B$ relative to independent triples, the geometric-mean argument of [independent profiles (2)](independent-profiles.md) yields
$$
                         \mathcal S_Z\ge\delta^6/B^2.              \tag{3}
$$
Indeed use $\sqrt F\ge F/\sqrt B$ in that argument. This applies when the host limit has such a bounded density, or just when the particular mark has it. For an $L^p$ host density with $p>1$ and norm at most $R$, discard the part above $B=(2R^p/\delta)^{1/(p-1)}$. This retains mass at least $\delta/2$ and gives $(\delta/2)^6/B^2$ by monotonicity. There is no assumption of absolute continuity in §§1–5 or in the qualitative positivity argument.

The submeasure hypothesis in (3) concerns the joint three-variable density. Uniform pair marginals alone do not provide this bound. This is a characterization and transfer under (H), not a deduction of (H) or BES from trilinear approximation alone.

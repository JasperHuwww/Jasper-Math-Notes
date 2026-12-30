# Localizing the two-hit tests at a common centre

[Local proof, provisional, priority independent review. This is the limit argument for ternary-surjective.md.]

## 1. Input and output

Use [ternary prices §1](ternary-prices.md) except that **each colour need occur only once** in each table. Tables may depend arbitrarily on both states and the ordered base pair. After choosing the more accurate orientation for each pair of states, reverse by transposition. Suppose along a sequence with growing binary base dimension
$$
                       s+e+\overline\Delta=o(1).                       \tag{1}
$$
Here $s$ is the monochromatic external sail probability, $e$ the prediction error in the original ordered pair law, and $\overline\Delta$ the mean pair-reading error in [ternary limits §2](ternary-limits.md). In particular one may take exact pairwise uniform readings in each state. There is no bound on state count or sizes.

A vertex is a base point with a state, weighted by the law of the state at a uniform actual point. Write $\mu_N$ for this finite probability measure along the sequence. Ignore empty states. Use a fixed Latin colour table on equal base points, chosen symmetric. In the table $T_{hi}$ with $h$ on rows, for colour $c$ set
$$
 m_c(h,i)=\#\text{entries of colour }c,\qquad
 n_c(h,i)=\#\text{columns containing }c,\qquad
 r_c(h,i)=\#\text{columns containing }c\text{ at least twice}.
$$
Finite functions will carry subscript $N$ when needed.

**Claim.** There is a probability space $(X,\mu)$, with countably generated sigma algebra, and at almost every ordered pair $h,i$ a probability distribution on surjective ternary tables, transposed on reversal. Write $m_c,n_c,r_c$ for the **means** of the displayed statistics in this distribution. There are symmetric subprobability measures $\nu_c$ on $X^3$, with each pair projection
$$
                \frac{m_c(i,j)}9\,d\mu(i)d\mu(j),                       \tag{2}
$$
and for $\mu(dh)\nu_c(di,dj,dk)$-almost every quadruple,
$$
             r_c(h,i)>0\quad\Longrightarrow\quad
                      n_c(h,j)+n_c(h,k)\le 3 .                       \tag{3}
$$
This holds in all permutations of $i,j,k$ simultaneously. Moreover the set
$$
           \{h:\ \int\sum_c r_c(h,i)\,d\mu(i)=0\}                       \tag{4}
$$
has measure zero. The same centre $h$ enters all three terms in (3). The measure $\nu_c$ need not be absolutely continuous on triples. Its pair projections suffice.

## 2. A finite inequality for every set of centres

Generate a uniform ordered base line and an actual uniform block above it. Let $i,j,k$ denote the three vertices, including states, $C$ the true colour, and retain the actual hits for the moment. The subprobability measure $\nu_{c,N}$ on the three vertices counts $C=c$ in this original law. It is symmetric. Each pair projection differs by $o(1)$ in total variation from $(m_{c,N}/9)\mu_N^2$, by the actual prediction error, the mean single-reading marginal errors and the negligible equal-base correction. Indeed any two actual hits are independent uniform inputs given their two distinct base points. The pair projection is also bounded by $M/(M-1)$ times $\mu_N^2$, where $M$ is the number of base points.

Fix $c$ and suppress it in the notation. Draw an independent centre vertex $h$ by $\mu_N$. For actual hit 1 let $U_1(h)$ indicate that its reading on the spoke picks a column with at least two copies of $c$ in $T_{hi}$. Define $W_2(h),W_3(h)$ similarly for at least one copy at hits 2 and 3. Omit centres on the transversal base line, with cost $O(1/M)$. By [ternary changes (1)](ternary-changes.md) and its relaxation [ternary limits §1](ternary-limits.md), the probability of
$$
                        C=c,\quad U_1 W_2 W_3=1                        \tag{5}
$$
is $o(1)$. Indeed the directions of the three spokes give a uniform quotient line at the centre, each line having four lifts. On all but vanishing mass of centre states and lines, three nonempty sets with one of size at least two admit a common reading triple of probability bounded below. The sum of the three spoke prediction errors is at most $3e$ in the external law.

For any set $H$ of centre vertices, with full denominator, put
$$
 B_{N,H}(i,j,k)=\int_H r_N(h,i)
                   [n_N(h,j)+n_N(h,k)-3]\,d\mu_N(h).
$$
We claim, uniformly over the choice of one deterministic $H$ at each size,
$$
                  \int (B_{N,H})_+\,d\nu_{c,N}=o(1).                  \tag{6}
$$
First use the actual readings and integrate $U_1(W_2+W_3-1)$ over $H$. Its positive part **after** integration is at most the integral of $U_1W_2W_3$, so the required expectation tends to zero by (5).

For the replacement consider just $U_1 W_2$ in the independent two-input law, without imposing the true colour or third state. Given $i,j$, the mean of this product for fixed $h$ is $r_N(h,i)n_N(h,j)/9$ up to the sum of the two single-reading marginal errors. The integral over $H$ has vanishing mean square deviation from its conditional mean, averaged over $i,j$. For exact pair laws the terms at two centres have zero covariance whenever the two spoke lines at each hit differ, by independence of the inputs and pairwise uniformity within each state. For a fixed first centre, the second has at most three exceptional base points (the same point and its translates by the two hits), costing $O(1/M)$ in full measure. For approximate laws, the absolute covariance on other pairs is bounded by a constant times the sum of the two pair errors at the respective hits. These average to $O(\overline\Delta)$, since two uniform base points outside a given hit specify uniform incident directions, and conditional on distinctness give a uniform ordered pair of directions. Dropping additional exclusions in this nonnegative error sum is harmless. The bounds hold with the indicators of $H$ present, and single-reading errors are controlled by marginalization. This proves an $o(1)$ error in mean absolute value. The same proof applies to $U_1W_3$ and $U_1$. Each error transfers to the original block law with $1_{\{C=c\}}$ by domination, even if the remaining state encodes those readings. Multiplying by nine and using the Lipschitz property of the positive part gives (6).

## 3. Common finite partitions and the limit

Here are details of the compactness argument. On the finite vertex space use the list of indicator kernels of every possible ordered table. Its length $L$ is absolute. For level $l$ refine the preceding partition until each kernel differs from its mean on ordered pairs of parts by cut norm at most $2^{-l}$, in the original probability normalization. This takes at most $L4^l$ refinements, each splitting a part into at most four pieces. Indeed if a rectangle witnesses larger discrepancy, refine by both of its sets. For the offending kernel the increase in squared norm of the projection is greater than $4^{-l}$ by Cauchy, and the sum of all squared norms is bounded by $L$. Thus the number of parts at each level is bounded independently of $N$. Start with one part and pad with empty children to use a common finite list of labels at each level.

Pass to a subsequence on which the masses of all labelled parts, all joint pair masses with each table, and all triple masses under each $\nu_{c,N}$ converge at every fixed level. The space of infinite label paths with its cylinder sigma algebra carries the resulting probability $\mu$ and the triple measures $\nu_c$ on its cube. Indeed the finite distributions are consistent, and cylinders are clopen in a compact path space, so finite additivity on their algebra gives the extension. The pair masses for each table define a measure dominated by $\mu^2$. Their densities give a probability distribution on tables almost everywhere with the stated transpose symmetry. Formula (2) holds on cylinders and hence everywhere as an equality of measures. The level averages of each bounded kernel converge in $L^1(\mu^2)$ to the kernel, since simple functions on finite-level rectangles are dense.

## 4. Passing the positive part and localizing

For a fixed cylinder set $H$ at the centre, use the corresponding set at finite size in (6). In $B_{N,H}$ replace $r_N,n_N$ by their level-$l$ block averages for $l$ at least the level of $H$. The cost in $L^1(\nu_{c,N})$ is $O_L(2^{-l})$. For example, with $F$ a cut-small difference and $0\le G\le3$,
$$
       \int\left|\int_H F(h,i)G(h,j)\,d\mu_N(h)\right|
                      d\mu_N(i)d\mu_N(j)\le6\|F\|_\square .
$$
For each fixed $j$, the sign in $i$ and the bounded weight in $h$ give the bound by integrating indicator levels. Use this estimate twice by telescoping, and use the bounded pair projections of $\nu_{c,N}$. The single-factor term is easier. Thus the same error bound holds for integrating the positive part.

For fixed $l$ the expression with block averages passes to the limit by the finite records. Vanishing parts can be dropped, since each single projection is bounded by the corresponding ambient probability up to the equal-base correction. Send $l$ to infinity using $L^1$ convergence of the averages, bounded kernels and (2). We obtain
$$
       \int\left(\int_H r(h,i)[n(h,j)+n(h,k)-3]\,d\mu(h)\right)_+
                                                    d\nu_c=0 .
$$
All finite unions of cylinders form a countable algebra, so for almost every triple the integral inside is nonpositive for all these sets at once. Approximation in measure by this algebra gives the same for every measurable set, which proves (3). This step does not replace a finite cut estimate by an assertion about arbitrary adaptive subsets at that size.

## 5. Excluding a positive set of centres with no repeated columns

Suppose (4) has positive measure. Approximate it by finite unions of cylinders and take a slow diagonal back to the finite systems. This gives sets $J_N$ of centre vertices of mass bounded below with
$$
             \int_{J_N\times X_N}\sum_c r_{c,N}(h,i)\,d\mu_N^2=o(1).
$$
Outside vanishing pair mass for $h\in J_N$, each column contains every colour once. When $i$ also belongs to $J_N$, the same holds for rows by transposition.

For completeness apply [ternary repetitions §4](ternary-repetitions.md) with the lower count one. Choose a centre vertex in $J_N$ and an ordered external transversal base line such that its centre law is good, all three transversal pair errors and the simultaneous predicted success probability with true transversal colour are vanishing, and the following two properties hold. At each hit, outside a vanishing fraction of its state mass the table to this centre has one occurrence of every colour per column. At the first hit a fixed positive fraction of the state mass gives permutation masks for every colour. Indeed the first property and the error requirements hold on all but vanishing sample mass by averaging. The second holds on a positive fraction because both endpoints lie in $J_N$ with probability bounded below and both orientations have no repetitions there outside vanishing mass. Include vanishing state-averaged marginal pair errors between the transversal and spoke readings at all hits if needed.

Fix one colour $c$. For the given centre vertex, let $X_a$ be the required centre letter at hit $a$ according to its spoke column, using a constant dummy on exceptional states. Take limits of the centre law $P$, the individual laws $p_a$ of $X_a$ before testing the colour, and the sublaw $W$ of the three required letters together with true transversal colour $c$. Then $p_1$ is positive on all letters and
$$
             \langle P,W\rangle=0,\qquad
             p_a(u)p_b(v)/9\le W_{ab}(u,v)\le p_a(u)p_b(v).
$$
For the lower bound generate from this pair and replace the actual transversal colour by its prediction. Given the two states, the transversal readings are uniform independently of the spoke readings up to vanishing averaged errors. At least one of the nine table entries gives $c$. This proves the claimed support bounds without conditioning on a third state.

Every axis line of $P$ has at most one zero by the atom estimate and its pair masses. Thus the support of $W$ cannot contain two triples agreeing in two coordinates. Fix a supported second letter and vary the first. The three third letters must all occur. Then fix a third letter and vary the first to force all second letters. The support contains a whole Latin square, which in order three is a signed plane. This contradicts the plane lower bound of ternary changes, completing the proof of the claim.


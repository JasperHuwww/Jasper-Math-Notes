# Ternary readings on a common binary pencil

Round 6, 2026-12-30. Initial logs at Ramsey 1090 and BES §12.713. Updated through 1098 and §12.715. All new deductions are provisional hand arguments. The main target is [grouped transversals §9](../../ramsey/grouped-transversals.md) with pairwise uniform readings. No local proof audit.

## 1. A simultaneous plane bound

[DEDUCTION, provisional, priority independent check] Let $R_x$, $0\ne x\in D=\mathbb F_2^d$, be jointly defined ternary variables, every distinct pair uniform on $\mathbb F_3^2$. There are absolute $\delta,\rho>0$ such that for all large $d$, at least a $\rho$ fraction of the binary lines $\{x,y,x+y\}$ satisfy
$$
 \min_{a,b,c\in\{1,-1\},\ t\in\mathbb F_3}
 \Pr(aR_x+bR_y+cR_{x+y}=t)\ \ge\ \delta.                     \tag{1}
$$
The signs and shifts can be chosen separately on every line. This tests all ternary Latin planes, even under line-dependent relabelling. The labels $R_x$ themselves must be shared across tests. The conclusion allows empty individual cells.

It suffices to exclude a system in some fixed dimension with at least one forbidden plane on every line. Indeed, laws with the required pair marginals form a compact polytope. The maximum over lines of the minimum in (1) would then have a positive minimum $\delta$. Average over fixed-dimensional subspaces in every larger space and take $\rho$ the reciprocal of the number of lines in that fixed dimension.

Suppose such systems of forbidden planes exist in arbitrarily high dimensions. Order the three roles on a line by its reduced row basis $i,j$ and $i+j$. Apply finite vector Ramsey for two-dimensional subspaces to make the forbidden equation identical on a space of arbitrarily prescribed dimension. Reduced roles compose under a reduced basis embedding. Write this space $Q\oplus H$ with the $Q$ coordinates first. For any fixed $\epsilon>0$ and chosen $Q$, take $H$ large enough that there is a realization for which every slice
$$
 f_i(u)=R_{i+u},\qquad i\in Q\setminus\{0\},\quad u\in H
$$
has each label frequency within $\epsilon$ of $1/3$. Indeed each frequency has variance at most $1/|H|$ by pairwise uniformity, so use a union bound over the fixed list. All forbidden equations still hold as exclusions simultaneously. For reduced $i,j$, the triple $f_i(u),f_j(v),f_{i+j}(u+v)$ avoids the same plane for every $u,v$.

### A common distribution from the slices

Write $F_i^r=1_{\{f_i=r\}}$ and use normalized Walsh coefficients on $H$. List for each $i$ the distinct frequencies for which some $|\widehat F_i^r|\ge\epsilon$, in any fixed order. The list has length at most $\epsilon^{-2}$ by Parseval summed over labels. Record its length and its three coefficient values at each position to mesh $\epsilon^3$. For each reduced pair $i,j$ also record the exact coincidences between the two lists by position. These data have boundedly many possibilities independently of $H$.

Choose $m\ge \max(4,1/\epsilon)$. Take $Q$ sufficiently large and apply finite vector Ramsey again to make the single-point records and the reduced-pair records constant in a reduced $m$-space with basis $e_1,\ldots,e_m$. The pair records concern only the first two reduced roles. If position $p$ of the first list equals position $q$ of the second, the three pairs from $e_1,e_2,e_3$ force $p=q$ by distinctness within a list. Call these matched positions common. Their frequencies agree across all basis lists and also the list of $e_1+e_2$, by pairing that vector with $e_3$. Every other listed frequency occurs in at most one basis list.

Define a ternary probability vector at each $u$ by $g^r(u)=m^{-1}\sum_j F_{e_j}^r(u)$. Consider the law $T$ of three independent draws **given** uniform independent $u,v$, from $g(u),g(v),g(u+v)$ respectively. This law agrees up to $O(\epsilon)$ per cell with the triple from $f_{e_1},f_{e_2},f_{e_1+e_2}$ above. Indeed a cell is the sum over frequencies of the products of the three corresponding Fourier coefficients. On the common frequencies, replacing all three entries by the corresponding means costs at most $3\epsilon^3$ per frequency. Off this set one of the first two original coefficients is smaller than $\epsilon$ in magnitude, so splitting by which one is small and using Cauchy–Schwarz costs at most $2\epsilon$. For $g$ every remaining coefficient is at most $\epsilon+1/m$ in magnitude, giving the same estimate with this threshold. Thus $T$ gives the forbidden plane mass $O(\epsilon)$. Its marginals are nearly uniform, its pairs are independent, and it is invariant under every permutation of the three roles.

### Why such a distribution is impossible

Let $\epsilon\to0$, fixing the equation on a subsequence and passing to a limit of the 27 cell probabilities. For mixed signs, symmetry would exclude two planes with nonparallel normals. But a pairwise uniform ternary law missing one signed plane is a mixture of the other two parallel uniform planes. Indeed after affine relabelling the missing plane is the zero-sum plane. The line sums $1/9$ force equal entries at any two points in the same remaining plane separated by $e_i-e_j$, by comparing the lines through their common intermediate point. These steps generate that plane. Each component gives the other nonparallel equation mass $1/3$. This uses the same elementary observation as [middle private §9](../../ramsey/middle-private.md).

For equal signs normalize the sum to have forbidden value $t$. In every approximating $T$, monochromatic triples have mass at least $1/\binom{17}3$. Sample 17 independent uniform elements $u_i$ of $H$ and independently colour each edge $ij$ given these elements with law $g(u_i+u_j)$. Every triangle has law $T$. A vertex has six neighbours of one colour, which either make a monochromatic triangle with it or span a two-coloured $K_6$ containing one, by the elementary degree argument. This already excludes $t=0$.

For $t=\pm1$ write $A=g^r$, $B=g^{r+t}$ and $C(b)=\mathbb E_z A(z)A(z+b)$. The forbidden plane bound gives $\mathbb E_b B(b) C(b)=O(\epsilon)$ for each $r$. On a subsequence some fixed $r+t$ has monochromatic mass bounded below. Hence there exist $b,c$ with
$$
                   C(b)+C(c)+C(b+c)=o(1).
$$
Indeed weight independent $b,c$ by $B(b)B(c)B(b+c)$, whose expectation is that monochromatic mass. Each weighted term has expectation $O(\epsilon)$. The four translates of $A$ by $0,b,c,b+c$ would then have total mean $4/3+o(1)$ but sum of pairwise product means $o(1)$. This contradicts $\sum a_i\le1+\sum_{i<j}a_i a_j$ for $0\le a_i\le1$. This proves (1).

## 2. Transfer to actual three-colour sails

**Quantitative follow-up.** [Track 5 §3](05-tools.md) replaces the compactness step for the scalar product by an explicit estimate. With the constants of (1) the result below gives $s+7e\ge\rho\min(\delta/9,1/54)$. The [finite checker](check_ternary.py) covers only the polystochastic arrays.

[DEDUCTION, provisional] Use a full binary projective Latin lift as in [sparse pencils §1](../../ramsey/sparse-pencils.md). At each point of the base partition the fibre into arbitrary states. In each nonempty state suppose the readings on distinct incident lines are pairwise uniform ternary. For each ordered base pair and each pair of states suppose there is a **Latin square of order three** predicting the colour from the two line readings. Tables may vary freely with the ordered pair and states. Let $e$ be the average prediction error on uniform ordered distinct base points and independent actual inputs. For all sufficiently large bases,
$$
                         s+O(e)\ge c_0>0                              \tag{2}
$$
with absolute constants, where $s$ is the normalized monochromatic sail count of grouped transversals (13). No output-state predictor or bound on the number of states is needed here. Latin dependence on the two readings is an extra assumption. General three-colour predictors remain open by this argument.

**Disjoint-support test.** Two pairwise uniform ternary laws $P,W$ with disjoint supports force one of them to be uniform on a Latin square. Scale by 9. Each cell of the first two coordinates has at most two positive symbols in $P$. Call a cell fractional if it has two. A row with exactly one fractional cell is impossible by integral symbol sums. With two fractional cells the other cell is deterministic and both fractional cells use the same two remaining symbols. Then $W$ must use the same third symbol twice in that row, impossible. The column argument is identical. So either no cell is fractional or every cell is, forcing $P$ or $W$ respectively to be Latin. Any order-three Latin square is an affine signed plane, by normalizing its first row and column, which forces the cyclic square, and noting all permutations are affine. In either case $P$ misses a plane.

Consequently, by compactness, if $P$ meets (1) and $W$ has all three pair laws within total variation $\tau$ of uniform, then $\sum_z P(z)W(z)\ge\gamma$ for some absolute $\tau,\gamma>0$. Otherwise a sequence with both tolerances tending to zero would have a disjoint limit. This finite test admits a direct enumeration by supports.

**Sampling.** Fix an external base point $h$ and one of its states $w$, weighted as in sparse pencils. The directions at $h$ are the nonzero elements of the binary quotient by $\langle h\rangle$. A uniform base transversal $B$ avoiding $h$ projects to a uniform direction line since each line has four lifts. Thus with probability at least $\rho$ the centre reading law $P$ on these three spokes meets (1).

For fixed $h,w,B$, sample a uniform actual block above $B$ with true colour $k$. Each hit, its state and its external reading determine a unique required centre reading for predicted colour $k$ by the Latin predictor in the centre-to-hit orientation. Write $W$ for the joint law of these three required readings. It is independent of the actual centre draw in state $w$. For any pair of hits replace $k$ just for this marginal by the prediction from those two transversal inputs. This changes their required pair law in total variation by at most that ordered pair's transversal error. With the replacement the law is exactly uniform. The two actual inputs are independent, and conditional on their states and transversal readings their external readings remain independently uniform. For fixed predicted colour, inverting each Latin table sends the hit reading bijectively to the required centre reading. This argument never conditions on the third state or true colour.

Average the two orientations for each such bound. The expected sum of the three pair deviations is at most $3e$ by uniform incidence sampling. Except for sample mass $3e/\tau$ all three deviations are small. Agreement of the independent centre and required triples has probability $\sum P W$. Recovering the actual spoke colours costs at most $3e$ again by the ordered pair law, giving
$$
                       s+3e\ \ge\ \gamma(\rho-3e/\tau)_+ .
$$
This is a simultaneous partition argument. It does not extrapolate a packing claim from one marked class. The $5/16$ example in [selector packing](../../ramsey/selector-packing.md) still rules out the unrestricted $1/4$ bound.

## 3. Small pencils and private tables

[OBSTRUCTION] Seven directions alone do not suffice in (1). Suppose on a Fano space every line avoids constant ternary triples. In each realization each label class has size at most four, since it is disjoint from a translate by any of its elements. A four-set is the complement of a line, since three members are independent and the fourth must be their sum. The remaining line cannot be monochromatic, excluding sizes $4,3,0$. The number of equal-label pairs has expectation $21/3=7$. Its maximum under these restrictions is seven, forcing sizes $4,2,1$ in every realization. Conversely choose this line uniformly, a uniform singleton on it and a uniform permutation of the three class labels. Two-transitivity on directions and colour symmetry give pairwise uniformity by the same count. By the plane mixture observation every line then has law $(U_1+U_2)/2$. Pure sum planes throughout are impossible since the Fano incidence matrix $N$ has $NN^\top=2I+J$ of rank six over $\mathbb F_3$, so fixed sums leave only a common additive shift.

These are shared readings at one centre. In contrast, private triples on separate base lines do not sample one common random assignment. With three private labels and a slot in $\mathbb Z_D$, the table on any line can send
$$
 ((a,u),(b,v))\longmapsto(\sigma(u,v)-a-b,\ u+v).
$$
It is Latin for every $\sigma:\mathbb Z_D^2\to\{1,2\}$ because any two slots determine the third. It realizes any plane mixture with weights integral multiples of $1/D^2$, even with line-specific selectors. Extra restrictions on slot maps or on simultaneous colours require a separate check.

## 4. A finite model with exact completion when copies are free

[SOURCE] J. Courtiel and E. R. Vaughan, [Gerechte Designs with Rectangular Regions](https://arxiv.org/pdf/1104.0637v1#page=4), v1, 4 April 2011, Theorem 4 (Hilton), statement p. 4 and constructive proof starting p. 5. The proof splits classes by equitable bipartite edge colouring. This full proof of the outline Latin square theorem is the input, rather than a general partial-completion assertion. A. A. Taranenko, [Enumeration and constructions of vertices of the polytope of polystochastic matrices](https://arxiv.org/pdf/2502.09149v1#page=5), v1, 13 February 2025, Proposition 6, p. 5, statement and incidence-matrix argument. On a given support a vertex requires positive line-sum solution and full column rank. This is a useful support test for an individual marginal. General coupled feasibility does not require each marginal to be a vertex.

[DEDUCTION] For fixed finite bases, parameters and candidate deterministic decoder tables use the following exact integer model. A type $u$ in fibre $p$ specifies its state and the **whole** vector of line readings, plus every slot needed for any local restrictions. Choose integer multiplicities $n_p(u)\ge0$ summing to $b$. For each state, pair of distinct incident lines and pair of letters require the multiplicity to be the state size divided by nine. Impose single-letter uniformity also. For independent slots prescribe the full product histogram instead. Prescribed actual point types simply fix $n$. On each ordered base line $L=(p,q,r)$ choose nonnegative integers
$$
                       T_L(u,v,z,k)
$$
counting blocks by endpoint types and unique colour. Require $\sum_{z,k}T_L(u,v,z,k)=n_p(u)n_q(v)$ and both other pair equations. Zero out every forbidden profile, including invalid selected slots or external coordinates. For exact pair prediction every ordered predictor must output $k$ on a positive entry. Decoder tables can be enumerated or chosen by one-hot variables, with row and column constraints in the Latin case. For mean error sum each entry times the number of incorrect ordered predictors and divide the total by $6|\mathcal L|b^2$, where $\mathcal L$ is the base line set.

The predicted-spoke sail numerator sums, over $L,h\notin L,u,v,z,k$ and centre types $a$, the products
$$
 T_L(u,v,z,k)n_h(a)
       \prod_{i\in L}1\{D_{h,i}(a,u_i)=k\},\qquad (u_i)=(u,v,z).
$$
Divide by $|\mathcal L|(M-3)b^3$. This equals $s$ at zero error and differs by at most $3e$ otherwise. Impose any desired upper budget on this count. If the given ordered predictions use the entire opposite point, a common predictor on the two endpoint states and readings suffices at cost at most $3e$ in average error. Conditional on these two local records the opposite-orientation guesses are independent, since the actual inputs are independent. The mode of the first conditional guess disagrees with that guess no more often than the second guess does. The latter disagreement costs at most the sum of both errors. Averaging proves the claim. This projection need not be Latin.

For free copies the three integer pair equations suffice for Latin completion on each line. Drop empty types, forget colour by summing $T$ over $k$, and apply Hilton with the three compositions given by the type sizes. Relabel copies within each class to the actual lists shared across lines. Assign the specified colour counts within each resulting type triple. Separate base lines have disjoint cross-fibre pair constraints. Thus rational normalized tables with product pair margins also work after a common enlargement clearing all denominators for $n$ and $T$. This does not certify fixed order, fixed actual entries, or any extra relation among indistinguishable copies.

For an exact fixed-copy search, refine types to individual points, and use binary variables for each candidate block and colour, with one coloured block through each required pair and all prescribed entries enforced. For a full STS include internal blocks and internal pair equations. If selected table outputs must agree across completions introduce one output variable per selected input pair, impose Latin pair equations at that level and forbid every inconsistent full block. For each same-colour candidate sail, or separately every four distinct blocks spanning at most seven actual points, use a binary count variable bounded above by each of the four block indicators and below by their sum minus three. Budget their sum. The two witness lists are different. This refinement works regardless of prediction error and requires no inference from a fractional relaxation.

[SOURCE, CONDITIONAL] For prescribed individual entries, Andrén, Casselgren and Markström, [Restricted completion of sparse partial Latin squares](https://arxiv.org/pdf/1608.07383v1#page=2), v1 submitted 26 August 2016, Theorem 1 p. 2, statement checked. For some absolute $\alpha,\beta>0$ each compatible partial square with at most $\alpha b$ entries per row, column and symbol can avoid prescribed forbidden symbols of load at most $\beta b$ per cell, row-symbol and column-symbol pair. This can complete independent lines after the palettes are fixed if all further restrictions reduce to those sparse lists. A forbidden third of the alphabet, prescribed global counts or coupled four-block exclusions do not automatically meet this test.

## 5. Source boundary and next test

[SOURCE] R. L. Graham, K. Leeb and B. L. Rothschild, [Ramsey’s theorem for a class of categories](https://fanchung.ucsd.edu/ron/papers/72_09_ramsey_categories.pdf#page=1), Advances in Mathematics 8 (1972), 417–433, statement in the opening discussion on p. 417. The finite vector-space Ramsey theorem used in §1 is the standard fixed-subspace-dimension form, also an input of the local drafts. Only the opening was inspected here. A stronger ordinary triangle input is available from Cummings, Král’, Pfender, Sperfeld, Treglown and Young, [Monochromatic triangles in three-coloured graphs](https://arxiv.org/pdf/1206.1987v1#page=3), v1, 10 June 2012, Corollary 3 p. 3, statement checked. Its limiting $1/25$ replaces $1/680$ by using arbitrarily large cliques in the auxiliary argument. No computer certificate from that paper is required here.

[UNVERIFIED] The main checks to prioritize are the overlap of frequency lists in §1 and the pairwise replacement of the true colour in §2. Ramsey 1093 already handles positive three-box bounds. Ramsey 1097 already handles single-line plane mixtures. The new issue for more general decoders is whether the required triple law admits a significant component with approximately uniform pairs, or whether the missing mass can be charged directly to predicted sails. The heavy and grouped neighbourhood estimates alone do not provide this component. No general three-colour sail theorem or four-through-fifteen full-STS result follows here.

# Round 7 • simultaneous shifts, weighted profiles and a two-count criterion

2027-01-01 CET. Local hand audit through [§12.836](../../attack-log.md) and [crossing profiles §§1–3](../../crossing-profiles.md). Sections 1–2 review existing deductions. Sections 3–5 are new deductions using those inputs. The [checks](round7-checks.py) test finite identities only. None of the arguments proves that dense arbitrary partial Latin tables have a genuine four-set.

## 1. Audit of the packing

**Verdict.** I found no obstruction to the fixed-loss conclusion in [crossing groups](../../crossing-groups.md) or to the vanishing-loss conclusion in [crossing uniform](../../crossing-uniform.md) under its displayed (1). The positive and negative directions really need separate capacity classes. All sizes of groups and palettes and the fixed loss are chosen before the host size tends to infinity.

**Prices and regularization.** Truncating a nonnegative dual price at one preserves every positive deficit. With $k=|\Gamma|$, the distinguished function $J$ in groups (2) has mean at least $\delta$ in the cheap-price branch and $J\le1$. Here $\delta$ denotes the dual slack parameter. The row partition of [crossing Hall §2](../../crossing-hall.md) applies to the bounded list including all class indicators. Each failed fine cut raises the sum of energies by the squared tolerance. Each failed coarse-to-fine $L^1$ estimate costs at least $(\tau\delta/8)^2$ divided by the list length. The sum of energies is bounded in terms of the list. At a successful stage the contributions to the mean of $J$ from small parts, low means and excessive error are bounded above by $\delta/4,\delta/2,\delta/8$ respectively. This supplies a common part of size $r\ge\delta n/(4m)$ for $m$ coarse classes. The fine cut errors sum to at most $\tau nr^2$ over all labels. In the coarse-to-fine error each column occurs at most $r$ times by Latin uniqueness, giving another $\tau nr^2$. Both bounds hold after taking the separate maxima in groups (3).

For a good column the low-price occupied mass is at least $f\eta/(1+\eta)$ by Markov. The arm bin and colour can be fixed on a positive fraction of columns before choosing the regularity tolerance, in the sense that their **number of choices** is independent of it. Equation (4) gives
$$
 b_*+\sum_a t_a\le 1/k-3h/(8f)+2\eta\le1/k-h/4 .
$$
The three average errors in (6) cost at most $3\eta$ and the summed rectangular discrepancy costs $\Delta$. The target price is tested on the transposed rectangle. Thus every large pair of candidate sets has a $\Delta$ fraction of eligible arcs in the required direction. At each step fewer than $\theta d_s$ choices per future vertex can have degree below $(\Delta/2)$ times its current set size. Deleting these choices and the finitely many used vertices leaves a positive fraction because $k\theta=(\Delta/4)^k/8$. The tournament has one constraint per unordered pair, even for noncommuting groups. Summing over the good labels gives the required order $n^{k+1}$ of cheap tuples. The capped-weight dual of [crossing trades §5](../../crossing-trades.md) then gives weights $O(n^{1-k})$ even after deleting $o(n^{k+1})$ tuples.

**Pair loads.** View the $k^2$ roles as the ordered index pairs $(i,j)$, including loops. The board vertex in that role is $(x_i,M_sx_j)$ in its designated class. Fix two distinct capacity vertices and their roles. If at least three indices occur, for each of $n$ labels at least three arms are fixed, giving at most $n^{k-2}$ assignments. With exactly two indices, either a loop fixes the label or the two directed pairs are reverses. Exchanging columns in the latter case recovers the original cells and their label. There is only one loop per index. This exhausts the possibilities and gives pair load $O_k(1/n)$ with the weight constant understood. At fixed label each nonidentity triple pins two arms, including for a rotation. Its rescaled mass is bounded. The two rotations in a mixed test are $R_s(b^{-1}a)$ and $M_sR_s(ba^{-1})M_s^{-1}$ in that order. The finite check uses the nonabelian group of order 21 and all $21^4$ word evaluations.

**Vanishing loss.** With the density notation of uniform (1), a two-pin second moment must delete the pinned arc before gluing. The remaining graph is simple as an unoriented graph. Telescoping against the cut norm gives mean-square control of the normalized extension count over pins. It does not imply a bound for every pin. The one-pin computation controls arm loads in aggregate. The two-pin normalization is $nkw\delta^{\binom{k}{2}-1}(\delta n)^{k-2}=\delta^{-2}$. Averaging over the label gives the upper envelope $c(x,y)/(\delta^2 n)$ on both capacity types, with $o(1)$ mean absolute error in the comparison. Successive downward trimming costs at most the initial total overload. Labels smaller than $\delta n/2$ have vanishing proportion, and all rescaled loads there are bounded by counting completions without restrictions. In this branch no arbitrary orbit colour requirement is available.

## 2. Rounding and the size of the test list

I checked [catalogue §§2–4](../../crossing-catalogue.md) and [integrals §§1–5](../../crossing-integrals.md), including the use of one common splitting in many slots.

* A vertex avoids proposals with probability at least $1-\alpha$ by the load bound, so the extra independent coin is feasible. Conditional on survival of a given vertex, rescaled incident loads have variance $O_d(\xi)$ from pairs sharing only that vertex and from the exceptional pairs sharing a second one. Expected total trimming is $O_d(N\sqrt\xi)$ per fixed round. The exponential concentration argument is used **before** trimming. The same total trimming error and the same count of nonisolated proposals bound all tests afterwards. For each fixed tolerance choose $\alpha$, then the finite round count, then the asymptotic host size. The result concerns absolute $o(N)$ error.
* In the completion test put $p=n^{-1/5}$. A single selection bit changes a fixed restricted average by at most $1/(np^2)$ using the marginal in the opposite coordinate. The exponent is of order $np^4=n^{1/5}$. A union bound over polynomially many settings of the other variables, including the mass test, suffices for **one** completion. The subsequent empirical approximation uses $O(\log n)$ pairs per label at fixed tolerance. Telescoping is valid because the uniform one-slot estimates hold at every setting of the other variables and every restricted slot has bounded mass. No independence of the final tests is required.
* Every binary factor uses two different slots. When one slot is removed, at least one endpoint of each binary factor is on a sampled strip. The description therefore costs $O(pn^2+n\log^2 n)$ bits at fixed accuracy and pattern. Enumerating possible descriptions, followed by slow diagonalization, gives a deterministic catalogue of size $\exp(o(n^2))$. For each colour splitting one separates the vector of all matching requirements at once. The empirical maximum used in the separation proof has integrated error at most $q(1+C)/\sqrt L$ for $q$ colours and $L$ tests. This uses only total masses. Reversing the comparison is legitimate by the same separation. Round once per sparse cell before telescoping, as detailed in the [earlier audit](round7-bottlenecks.md).
* In the four-slot box estimate, after fixing the opposite four coordinates, the other four weights are diagonal multipliers bounded by $C$. Schatten Hölder gives the factor $C^4$. For a union of shifts use the summed mass and its larger marginal bound. These steps yield the hereditary (H) estimate for the specified shifts. The repeated-label composition retains the obstruction of [composition §9](../../crossing-composition.md).

## 3. New weighted version of the profile comparison

**Claim conditional on the preceding catalogue comparison.** Assume just [uniform (1)](../../crossing-uniform.md), with occupied board $F(x,y)$, other shadows $G(x,s),H(y,s)$ and fixed density $\delta>0$. Use the selected families there. In the profile theorem replace the constant base of every nonidentity shift by
$$
                   B(x,y,s)=\delta^{-1}G(x,s)H(y,s).
$$
Allow arbitrary probability-vector splittings of this base as in [profiles §1](../../crossing-profiles.md). The same two-way $o(1)$ profile comparison holds simultaneously at all three pivots, with at least one shifted matched arm per test, uniformly over fixed original colourings. No extra cut condition on $G,H$ is required.

**Proof.** Each reference $K_g$ in uniform (2) agrees with $B$ up to $o(1)$ against products of three unary indicators. At each fixed $s$ this follows from cut uniformity of $F$ after taking a submatrix and possibly swapping and permuting its indices. The continuity step of profiles §§2–3 applies to bounded kernels even if the other matched arm is a sparse original matching. Only the transfer of arbitrary colour splits between two varying bases needs attention.

Let $P,Q$ be bounded nonnegative bases at $o(1)$ discrepancy on product boxes. Given $P=\sum_i P_i$, put $u_i=P_i/P$ on its support. Use the measure $P$ times uniform measure, with no division by its total mass. On a partition into products of axis classes let $\alpha_i$ be the weighted conditional mean of $u_i$ in each box, with any probability vector on null boxes. Refine the three axes on a witnessing rectangle whenever $P_i-\alpha_i P$ has product discrepancy above $\eta$. Cauchy and orthogonal projection in this weighted measure raise the sum of squared conditional norms by at least $\eta^2/\|P\|_\infty$ when $P$ is nonzero. Its upper bound is $\int P$. This yields boundedly many boxes at fixed $\eta$.

Split $Q_i=\alpha_i Q$. Testing $\alpha_i(P-Q)$ against a product rectangle costs at most the number of boxes times the original discrepancy, because a box intersection remains a box. Therefore $P_i-Q_i$ has product discrepancy at most $\eta+o(1)$ for fixed $\eta$. Reverse the roles for the other direction, then let $\eta$ decrease. This avoids multiplying a regularity error by the partition size. Apply the result between $K_g$ and $B$ for each shift. The previous restriction on two original matched arms remains necessary.

## 4. New criterion using only two uncoloured square counts

Fix one nonidentity shift in this catalogue family. Let $S_X,S_Y$ be the counts in profiles (1) with all four slots that shift, a singleton palette, and matching at $X,Y$ respectively. These include repetitions and use the normalization $n^3$. Write
$$
 C_G(s,t)=\mathbb E_x G(x,s)G(x,t),\qquad C_H(s,t)=\mathbb E_y H(y,s)H(y,t).
$$
Then
$$
 S_X=\delta^{-2}\mathbb E_{s,t} C_G(s,t)C_H(s,t)^2+o(1)
 \ \ge\ \delta^4+\|H-\delta\|_{\rm cut}^4-o(1),
$$
and the symmetric formula holds for $S_Y$ with $G,H$ exchanged. Here cut means the normalized supremum over binary rectangles.

Indeed the crossed $YS$ projection of the selected shift differs from $H$ in $o(n^2)$ entries by coverage and preservation of the shadows. Equivalently, the model projection $\mathbb E_x B(x,y,s)$ differs from $H$ by $o(1)$ in mean from the label degree hypothesis. Replacing the two matched arms by $B$ and using $H$ on the crosses gives the displayed formula by summing first over $x$ and the two $Y$ endpoints. For a direct lower bound put $U_s(y,v)=H(y,s)H(v,s)$. Then
$$
 \mathbb E C_G C_H^2
  =\mathbb E_x\|\mathbb E_s G(x,s)U_s\|_2^2
  \ge \|\mathbb E_s(\mathbb E_x G(x,s))U_s\|_2^2
  =\delta^2\mathbb E C_H^2+o(1).
$$
The two degrees of $H$ are $\delta+o_{L^1}(1)$ after normalization. One is the common label degree and the other equals the corresponding degree of $F$. Expand the four-cycle density of $H$ about $\delta$. Every nonempty proper subset of the four factors has a vertex of degree one, so its centered contribution is $o(1)$. The full centered term dominates the fourth power of the cut norm by two Cauchy inequalities. This proves the bound.

Consequently, under uniform (1) for these selected shifts, the following are equivalent.

1. Both $S_X,S_Y$ are $\delta^4+o(1)$ for one fixed nonidentity shift.
2. All three pair shadows are cut-uniform at density $\delta$.
3. The full **constant-base** coloured profile comparison holds for all the allowed tests at all pivots.

The inequalities prove $1\Rightarrow2$. For $2\Rightarrow3$, telescope $B$ against unary products to replace $G,H$ by $\delta$ in turn and apply §3. For $3\Rightarrow1$ take a singleton palette. The argument does not infer a property of the identity shift from the shifted counts.

## 5. A two-uniform-shadow example

Let $X=\mathbb F_2^\ell\times\mathbb F_2^\ell\times\mathbb F_2$, $n=2^{2\ell+1}$, and $A=\{(u,v,u\cdot v)\}$. Let $Y$ and the labels each consist of two disjoint copies of $A$. Take all triples
$$
                (a+b,(i,a),(i,b)),\qquad i=0,1,\quad a,b\in A.
$$
This is partial Latin by cancellation and has density $1/2$. The $YS$ shadow consists of two complete blocks. The other shadows are restrictions and duplications of the sum matrix of $1_A$. Every nonconstant normalized Fourier coefficient of $1_A$ is zero or has magnitude $2^{-\ell-1}$, by summing first in $v$. Fourier diagonalization gives cut discrepancy $o(1)$ on the full group. Restriction to a set of relative size $1/2$ and duplication preserve this estimate up to a fixed factor. Hence uniform (1) applies.

At the $X$ pivot the shifted count tends to $1/8$, compared with $1/16$ in the constant model. In fact for the original table the two blocks each have $|A\cap(x+A)|$ entries incident with $x$. This quantity is $n/2$ at zero, zero at $(0,0,1)$, and $n/4$ elsewhere by a nonconstant affine linear equation in $(u,v)$. The normalized count is exactly $1/8+1/(4n)$. Every shift retains the same label sets at each $x$ up to $o(n^2)$ total omissions, and the same $YS$ board up to that loss. Missing arms or cross cells affect at most $O(n)$ trials each by the matching property. The limiting count therefore holds even without using the catalogue once coverage is known.

This demonstrates the need for the third shadow in the constant model. The example has many genuine witnesses. It gives no counterexample to BES. The [finite checks](round7-checks.py) verify the original count at orders 8, 32, 128 and 512 and the Gram contractions on 120 small tests.

# Supersaturation under independent relabellings with uniform one-point marginals

**Update.** [Block moments](block-moments.md) improves the growth condition below to $\log r=o(m^2)$ and proves a reduction in the opposite direction for completely unrestricted cyclic shifts.

[PROOF, local draft] This strengthens the random-translation result of [central-lifts.md](central-lifts.md) for counting. It uses no (H) on the quotient. Compared with [mixed-lifts.md](mixed-lifts.md), the relabellings may have much smaller support, at the cost of the restriction $\log r=o(m)$. The proof uses a model on the **quotient** tested against functions formed from the other three slots of a box. Arbitrary single quotient-cell weights would invalidate the argument.

## 1. Statement

Let $Q$ be a partial Latin square with three parts $X,Y,Z$ each of order $m$. Let $\mathcal I$ be any nonempty collection of its three box orientations. Suppose that for each fixed $\delta>0$ every subset of $Q$ of size at least $\delta m^2$ has at least $b(\delta)m^3$ ordered boxes summed over $\mathcal I$, with a common positive lower bound. Trivial boxes can be included since they contribute at most $3m^2$. The input is a sequence with $m\to\infty$.

Replace each occupied cell $e=(x,y,z)$ by an arbitrary prescribed partial Latin square with three internal parts of order $r$, identifying the internal vertices over the same quotient vertex. In each block independently, relabel **one** prescribed part by a random permutation $\pi_e$ satisfying just
$$
\Pr(\pi_e(i)=j)=1/r\quad\text{for all }i,j.
\tag{1}
$$
The choices of part and distribution may vary by block. Deterministic initial label identifications are arbitrary.

**Theorem.** If $\log r=o(m)$, then for every fixed $\kappa>0$ with probability tending to one **every** marked subset of size at least $\kappa(mr)^2$ has $\Omega_{\kappa,b}((mr)^3)$ nontrivial ordered boxes summed over $\mathcal I$. The marks can depend on all permutations. Examples include uniform shifts of a cyclic list of labels in each arbitrary Latin block and uniform elements of arbitrary transitive permutation groups. The group need have no relation to the Latin operations.

We prove the result first for full blocks. The proof also gives a deterministic sufficient condition in §§2–5. All real tests have absolute value at most one unless stated otherwise. For an array of quotient-edge values write $\langle f,g\rangle_Q=m^{-2}\sum_{e\in Q} f_e g_e$.

## 2. Two deterministic hypotheses

**Diagonal slots.** For each orientation in $\mathcal I$ require (3) of [mixed-lifts §2](mixed-lifts.md) with an error tending to zero in place of $\Lambda$, that is
$$
(mr)^{-3}|N_L(f,g,h,k)|\le (\mathcal C(k)+o(1))^{1/8},
\quad \mathcal C(k)=\sup_{U,V,\psi}
|\mathbb E k(y,b,z,t)U(y,b)V(z,t)\psi(y,z)|.
\tag{2}
$$
Here and below the notation in each orientation is permuted to put $X$ at the pivot, and $(y,b),(z,t)$ on the sides. The matched slots are the second and third slots. We also use the symmetric bound for the first slot.

**Weights on quotient edges.** In this definition always use **nontrivial** quotient boxes with all four edges present. For each orientation and each one of the four slots include the following functions of $e$ in a class $\mathcal D$:
$$
d(e)=m^{-1}\sum_{B:B_i=e}\prod_{j\ne i} f_j(B_j).
\tag{3}
$$
Here $B$ is an ordered box and each $f_j$ is an arbitrary unit-bounded quotient-edge array. Define $\mathcal T$ to consist of the constant one, the tests (3), and their products with $u(v)w(v')$ on any two different vertex parts of $e$. Include all single products of two such vertex functions as well. These tests are bounded by one.

For three global tests $U(x,a),V(y,b),W(z,t)$ define the discrepancy
$$
\nu_e=\mathbb E_{a,b}U(x,a)V(y,b)W(z,H_{x,y,a}(b))
       -\mathbb E_a U(x,a)\,\mathbb E_b V(y,b)\,\mathbb E_t W(z,t)
$$
using the actual internal matching notation of [mixed-lifts §2](mixed-lifts.md), with $x,y,z$ fixed at $e$. The expression is symmetric in the three roles. Require, for each fixed integer $s\ge 1$,
$$
\sup_{U,V,W,\,g_1,\ldots,g_s\in\mathcal T}
|\langle \nu,g_1\cdots g_s\rangle_Q|=o(1).
\tag{4}
$$
In particular the test functions can depend on the realized host. Compared with (4) of the mixed-lifts note, only the quotient weight is restricted.

## 3. Modelling a marked class on the quotient

Here is the elementary consequence of (4) that we need. Let $p_e$ be the actual probability that the three internal vertices of a uniform block edge lie in three specified global classes, and $q_e$ the product of the three class proportions at those quotient vertices. For any $0\le h_e\le p_e$ there is $0\le h'_e\le q_e$ with
$$
\sup_{g\in\mathcal T}|\langle h-h',g\rangle_Q|\le\eta
\tag{5}
$$
for any fixed $\eta>0$ and all sufficiently large sizes, uniformly in the input and the classes.

Indeed (4) applies to $p-q$. If (5) fails, there is a convex combination $g$ of signed tests in $\mathcal T$ with
$$
\langle h,g\rangle_Q-\sup_{0\le h'\le q}\langle h',g\rangle_Q>\eta.
$$
To justify this directly, the compact box of candidates $h'$ is covered by open sets where one signed test gives error greater than $\eta$. Choose a finite subcover. The compact convex set of error vectors indexed by those tests is disjoint from the closed orthant with all coordinates at most $\eta$. Separate them by a hyperplane. Its normal pointing towards the compact set is nonnegative by unboundedness of the orthant, and can be normalized to have sum one. This gives the asserted combination.

The left side is at most $\langle p-q,g_+\rangle_Q$, where $g_+=\max(g,0)$. Approximate the positive part on $[-1,1]$ to within $\eta/3$ by a polynomial of bounded degree depending only on $\eta$. For example take $\mathbb E(2J/d-1)_+$ for $J$ binomial with parameters $d,(1+t)/2$. The error is at most $1/\sqrt d$ by the variance bound. Each power of $g$ is a convex combination of signed products of tests. Equation (4) for the finitely many degrees, using the constant test as needed, now contradicts separation. In particular at fixed tolerance only finitely many instances of (4) to fixed accuracies are needed.

## 4. Bounded partitions for the two matched edges

Use $F$ for the marked indicator on actual triples, also viewed on the three pairs via the Latin projections, with zero extension on missing pairs. For each orientation separately, use the projection argument of [mixed-lifts §3.2](mixed-lifts.md) to find a partition of each of the two full side parts into at most $K=K(\epsilon)$ classes. Conditional expectation of $F$ on the two classes and the quotient cell gives $P$, with $\mathcal C(F-P)\le\epsilon$. Keep this original partition for the two diagonals. By (2) both diagonal replacements cost at most $2(\epsilon+o(1))^{1/8}$ in normalized count. Both matched tests are still $F$. Quotient boxes with repeated matched edges can now be omitted at cost at most $1/m$ per orientation. Missing quotient diagonals have zero weight.

For one orientation, in block $e=(x,y,z)$ define
$$
f_{eij}(a)=\mathbb E_b F_e(a,b,H_{x,y,a}b)\,
 1_i(y,b)1_j(z,H_{x,y,a}b),
$$
where the indicators select the **original** side classes. For an ordered quotient box with matched edges $e=(x,y,z)$ and $e'=(x,y',z')$, the count after the diagonal replacements has internal contribution
$$
\sum_{i,j,k,l}P_{(y,z'),i l}\,P_{(y',z),k j}
                  \langle f_{eij}, f_{e'kl}\rangle_a .
\tag{6}
$$
The inner product averages over the common internal pivot, since the internal rows are independent conditional on it. Absent side classes have diagonal average zero.

For every fixed $\lambda>0$ a bounded partition of the full pivot part suffices to replace both functions in all these inner products by their conditional averages at each $x$, with total error in normalized count at most $K^4\lambda$. Here the partition may differ locally at every $x$ and its labels are taken from one common bounded list. We give details because the second function can vary arbitrarily with the other matched quotient edge.

At fixed $x$, index the functions $f_{eij}$ by a uniform row $y$ and two uniform indices in $[K]$, inserting zeros when missing. Call this list $f_s$. First form **all** the original side partitions. At each pivot start with the common refinement of all its side partitions from the other orientations, or one part if there are none. Write $R_s$ for the projection residual on the current partition of $a$. If $\mathbb E_{s,t}|\langle R_s,R_t\rangle|>\lambda$, some $R_t$ has mean absolute correlation greater than $\lambda$ with the list. Split by the level sets of $R_t$ rounded within $\lambda/2$, using at most $2+\lceil 4/\lambda\rceil$ sets with rounded values in $[-1,1]$. The mean squared projection of the old residuals on the refinement is at least $\lambda^2/4$, by Cauchy–Schwarz against this rounded witness. Thus the mean energy, at most one, forces termination after at most $\lceil4/\lambda^2\rceil$ steps. The error in any inner product is precisely the inner product of residuals. Taking the sum over indices accounts for $K^4$ and the remaining coefficients in (6) are bounded by one.

Do this independently in all requested orientations. Keep each resulting **pivot** partition for its own use in (6). Each part is a pivot in at most one orientation. Use its pivot partition as the final one if present, and otherwise take the common refinement of its side partitions. Let $J$ bound the number of final classes on each part. Every original partition is coarser than its final refinement, and the original and pivot partitions in (6) are kept unchanged. This distinction avoids a circular error estimate.

## 5. One model with enough boxes

For each triple of final classes apply (5) with $h_e$ the probability of a marked block edge in these classes. Use all resulting values $h'_e$ to define $0\le A_e(a,b,t)\le1$ on independent internal triples. On the given class triple let $A_e=h'_e/q_e$ where $q_e>0$ and use zero otherwise. The total density of $A$ differs from the original marked density by at most $J^3\eta$, by the constant test. The same array $A$ will be used in every orientation.

We check that the expression after §4 can be replaced, within small normalized error, by exactly the analogous expression for the independent model $A$. In that model $P$ is the conditional mean of $A$ given the original side classes and the quotient edge, and the matched-edge averages are conditional on the original pivot class, still at fixed quotient edge. All expectations in that model use independent uniform coordinates inside each triple.

For clarity fix $i,j,k,l$ as in (6) and a pivot class $s$ from the partition chosen for (6). Write $\alpha_i(y),\beta_j(z),\gamma_s(x)$ for the original side and pivot proportions at the indicated vertices. A diagonal coefficient on a quotient edge is the mass of marked edges in the specified side classes divided by $\alpha_i(y)\beta_j(z)$ with indices appropriate to that diagonal. A matched coefficient is the mass of marked edges in the specified side and pivot classes divided by $\gamma_s(x)$. The product of these four coefficients is multiplied by $\gamma_s(x)$ and summed over $s$. In both arrays all coefficients lie in $[0,1]$ because both full measures give uniform independent marginals on every pair. A zero denominator gives a zero coefficient.

Temporarily set a diagonal coefficient to zero if either required side proportion is below $\theta>0$, and omit pivot terms with $\gamma_s(x)<\theta$. In either array, at any fixed quotient box the total loss is at most $(4K+J)\theta$. Indeed conditional on a pivot class of positive size, either matched edge in the unmarked measure has uniform marginal on each side, even for the actual matching. Thus the four events that an incident side class is too small cost at most $4K\theta$ in total, before the diagonal factors. Small pivot classes have combined mass at most $J\theta$.

Now telescope one coefficient at a time between the two arrays. The difference in its numerator is a sum of at most $J^3$ discrepancies as in (5), since the partitions used here are all coarser than the final ones. The reciprocal with the cutoff is a product of at most two vertex weights of size at most $1/\theta$ each. The factor $\gamma_s(x)$ can be put on any *other* matched slot if replacing a matched coefficient, or on either matched slot if replacing a diagonal coefficient. All remaining factors are bounded functions on their own quotient edges. The test on the changed edge is therefore at most $\theta^{-2}$ times a test in $\mathcal T$. With normalization $m^{-3}$, (5) bounds the total error per orientation by
$$
2(4K+J)\theta+4K^4 J^4\theta^{-2}\eta .
\tag{7}
$$
This uses no restriction on the complexity or the dependence of the marked set on the relabellings.

It remains to show that the model expression has a uniform positive lower bound. For each orientation use the corresponding diagonal average $P_i^A$ and put $D_i=1_{\{P_i^A\ge\tau\}}$, with $\tau=\kappa/12$. Form the common trimmed array
$$
G=A\prod_{i\in\mathcal I}D_i .
$$
Its total density is at least $\kappa-J^3\eta-3\tau\ge\kappa/2$ when $J^3\eta\le\kappa/4$. Diagonal tests of the model are at least $\tau D_i$. The two matched coefficients can be lowered to those for $G$.

The pivot partition in (6) is the **final** one on that part, by the initialization in §4. For a fixed quotient edge and fixed pivot class, $G$ is constant in the internal pivot coordinate within that class, even with both other internal coordinates fixed.

Sample one independent internal vertex at each quotient vertex, simultaneously for all orientations. The weight $G$ on the resulting quotient edges has expected density at least $\kappa/2$. With probability at least $\kappa/4$ this density is at least $\kappa/4$, in which case the cells of weight at least $\kappa/8$ have density at least $\kappa/8$. Thus the expected sum of normalized weighted quotient counts on nontrivial boxes is at least
$$
b_* -3/m,\qquad b_*=(\kappa/4)(\kappa/8)^4 b(\kappa/8).
$$
For each such box the two sampled diagonal weights are bounded above by the respective $D_i$. Once they are replaced by $D_i$, just five independent coordinates remain. Their expected product with the two matched weights is exactly (6) with $D_i$ on the diagonals and the pivot-averaged coefficients of $G$ on the matched slots. This uses the pivot choice just specified and the measurability of $D_i$ on the original side classes. Hence the sum of the model counts is at least $\tau^2(b_*-3/m)$.

Choose $\epsilon$ small based on $\tau^2 b_*$, then $\lambda$ small after $K$ is known, then $\theta$ small after $J$ is known, then $\eta$ small in (7) and the density estimate, and finally take the sizes large. Summed over the at most three orientations the errors from (2), (6), (7) and the trivial boxes can be made less than half the positive lower bound. The total cost of allowing all boxes projecting to trivial quotient boxes, including any trivial boxes upstairs, is at most $3/m$ in normalized count. This proves the deterministic implication.

## 6. Random relabellings give the diagonal estimate

The following elementary matrix estimate will be used twice. For independent mean-zero random contractions $U_x$ on a common space of dimension at most $D$, the Hermitian dilation argument of [central-lifts §2](central-lifts.md) gives
$$
\Pr\left(\left\|m^{-1}\sum_x U_x\right\|>\rho\right)
 \le 2D \exp(-m\rho^2/2).
\tag{8}
$$
This follows by the trace exponential inequality $h''\le h$ proved there and requires no entrywise independence inside a matrix.

For fixed $x,y,a$ the expected matching permutation matrix $H_{x,y,a}$ is the uniform averaging matrix on $[r]$. This follows from (1) and the Latin property if the randomized part is the pivot. It also follows if it is the source or target, since inverse permutations have the same uniform one-point property. The same holds for the inverse matchings. Thus for a fixed quotient pivot $x$, a move acting on four internal coordinates, as in (1) of [mixed-lifts §2](mixed-lifts.md), has expectation the constant projection between those two internal spaces whenever the four blocks involved are distinct.

Restrict the simultaneous walk to quotient rectangles with distinct rows and distinct columns, an invariant region. Skip a move when one of the source rows is taken to one of the source columns. There are at most four such $x$ per source rectangle and the condition is symmetric under reversal. The skipped terms have norm at most $4/m$, by the row and column sum bounds. Every remaining defined move involves four distinct blocks. The orthogonal complement of the functions constant on each internal rectangle is invariant, and the contribution for each $x$ on this complement is a mean-zero contraction, after averaging over $a$ and before normalizing by $m$. Different $x$ use disjoint blocks. Use (8) with $D\le(mr)^4$. Since $\log(mr)=o(m)$, the norm on this complement tends to zero in probability, including the skipped contribution.

The exceptional repeated-side rectangles have mass at most $2/m$. The bounded four-corner product there costs at most $2/m$ in squared norm. On the nonexceptional region the internally constant component contributes at most $\mathcal C(k)$ by the sign insertion argument in [mixed-lifts §2](mixed-lifts.md), and the rest costs $o(1)$ in squared norm by the preceding estimate. Its Cauchy–Schwarz argument proves (2), simultaneously on all orientations by a finite union bound.

## 7. A weighted single-cell bound for a fixed test

Fix any deterministic quotient-edge weight $|\psi|\le1$. Then
$$
Z_\psi=\sup_{U,V,W}|\langle\nu,\psi\rangle_Q|
\quad\text{satisfies}\quad
\mathbb E Z_\psi=o(1)
\tag{9}
$$
uniformly in the choice of $\psi$. This is a uniform expectation bound for each fixed test, with no supremum over $\psi$ inside the expectation.

Centre $V$ separately at each $y$. Its removed mean gives zero discrepancy by the uniform marginal on $(a,t)$, and the independent term after centring is zero. Let $h(y,b,z,t)=V_{\rm centred}(y,b)W(z,t)$, of norm at most one in normalized $L^2$, with zero internal mean at each $(y,z)$. Cauchy–Schwarz against $U$ on $(x,a)$ and expansion give
$$
|\langle\nu,\psi\rangle_Q|^2
\le \langle h,T_\psi h\rangle ,
\quad
T_\psi=m^{-1}\sum_x T_{x,\psi}.
$$
Indeed, for two incident cells $e=(x,y,z),e'=(x,y',z')$ the internal term is
$$
\mathbb E_{a,b,t'} h(y,b,z',t')
 h(y',H_{x,y',a}^{-1}(t'),z,H_{x,y,a}(b)) .
$$
Here $T_{x,\psi}$ is the crossed single-cell move from $(y,z')$ to $(y',z)$ averaged over $a$, weighted by $\psi_e\psi_{e'}$ and set to zero on undefined moves. The formula follows by changing the second row variable to $t'$. There is no generic quotient weight on an arbitrary lifted cell in the Cauchy–Schwarz step.

Remove $e=e'$ at cost at most $1/m$ in operator norm after normalization, since any given quotient cell has at most one such pivot, and the move remains in that cell. On the internally centred subspace the remaining operators are independent mean-zero contractions, now by independence of just two blocks. Applying (8) with $D\le(mr)^2$ gives (9), since $Z_\psi$ is bounded and the tail bound is independent of the test. For a fixed $\psi$, changing a single block changes $Z_\psi$ by at most $2/m^2$. The scalar martingale argument of [mixed-lifts §10.1](mixed-lifts.md), revealing one block at a time, therefore gives
$$
\Pr(Z_\psi>\mathbb E Z_\psi+\rho)\le\exp(-\rho^2m^2/8).
\tag{10}
$$
The weaker tail of (8) alone would not justify the next union bound.

## 8. The required quotient tests have small nets

For each fixed $s$ and accuracy $\xi>0$, all products of $s$ tests in $\mathcal T$ admit a **deterministic** net in normalized $L^1(Q)$ of size $\exp(o(m^2))$ with error at most $\xi$ and centres bounded by one. The two vertex weights are easy, by rounding their $O(m)$ entries to a fixed grid. We give the argument for (3).

Fix a slot $i$ and partition the other three slots into three separate copies of the quotient-edge set, one for each slot. Given $e$ in slot $i$, no edge in one specified other slot can occur for two distinct boxes with $B_i=e$. In fact any two specified slots determine the box. Two matched edges or two diagonals specify the four row and column vertices. For adjacent slots the matched edge specifies the pivot and the other slot specifies a new vertex, which determines its partner in the pivot matching. The degree of any $e$ in slot $i$ is at most $m$: one can specify the pivot for a diagonal, or the other matched row for a matched slot.

Independently keep each edge in each of the three copies with probability $p=m^{-1/4}$. Estimate (3) by keeping only boxes with all three other slots retained, and normalizing by $mp^3$ instead of $m$. For each fixed $e$ the summands use disjoint random bits, so the estimate is unbiased with variance at most $1/(mp^3)$. Clip to $[-1,1]$. The expected normalized $L^1$ error is $o(1)$, and the expected total number of retained entries is at most $3m^2p$. For each tuple of input functions there is therefore a choice with at most $12m^2p$ entries and $o(1)$ error, by Markov. Round the retained values before evaluating the estimate to a grid of mesh $m^{-2}$ in $[-1,1]$, changing the clipped result by at most $3m^{-2}/p^3=o(1)$. Listing all such choices of positions and rounded values gives at most $\exp(O(m^2p\log m))$ possibilities. The list depends only on the quotient and the specified slots.

Taking products costs at most the sum of the $L^1$ errors. This proves the net assertion. Apply (9)–(10) to the centres and use $|\nu_e|\le2$ to extend the estimate to all tests. For every fixed accuracy the failure probability tends to zero. This proves (4) in probability at every fixed degree, which suffices by the finite tolerance choices in §§3–5. It is not necessary to control infinitely many degrees for a fixed finite host.

## 9. Partial blocks

Embed each prescribed partial block into an order-$2r$ full Latin square, preserving all three old vertex sets, by the elementary matching construction in [mixed-lifts §7](mixed-lifts.md). For the selected part first sample the prescribed small permutation. Independently toss a fair coin. Use that permutation from the old labels to the old targets on heads, or to the new targets via the fixed identification on tails. Independently map the new labels by a uniform bijection to the remaining half. This large permutation has uniform one-point marginals. Use independent choices across the blocks.

If the small lift admits a counterexample choose one depending only on the small permutations, in a fixed ordering to break ties. Even conditional on them, half its edges agree with the large lift in expectation. With probability at least $1/3$ at least one quarter agree, giving density at least $\kappa/16$ in the large array. Their triples are unchanged, so any box on them also occurs in the marked small lift in the same orientation. The large-lift theorem at density $\kappa/16$ now bounds the small failure probability by three times the large one, upon choosing the small count constant below eight times the large constant. This finishes the proof.

## 10. Scope

This proves the assertion for one independent uniform group shift per block for **arbitrary** input blocks and any quotient with the stated supersaturation. For uniform permutations of all labels [mixed-lifts.md](mixed-lifts.md) removes the restriction on $\log r$. A prescribed set of shifts in general need not satisfy the relative diagonal bound. Also (4) is weaker than allowing arbitrary cell weights. For additive blocks a weight depending arbitrarily on the offset can cancel the three-character phase exactly, as explained in [central-lifts §3](central-lifts.md). The quotient tests in (3) avoid this problem because in their own slot they have subexponential covering numbers on the scale $m^2$.

The proof is a transfer result. It needs a quotient and does not settle BES(7,4) for a general partial Latin square.

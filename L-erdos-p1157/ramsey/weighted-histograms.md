# Arbitrary additive thresholds on top of exact histograms

[PROOF, provisional hand proof for independent audit] This extends [exact histograms §§1–3](exact-histograms.md). All laws, bucket labels and alphabet sizes are drawn from fixed finite lists. The coefficients in the thresholds can vary at **each** position without adding buckets. The proof uses the elementary independent-sum normal limit, the lattice argument in that note, and the same palette template. It does not impose a lower bound on a variance or an upper bound on the largest individual influence.

## 1. Statement

In exact histograms §1 let $h$ denote the list of exact letter counts in the fixed number of buckets of one word $z$. A mask may now use $h$ and the outcomes of a bounded number $d$ of tests
$$
                        \sum_j f_{a,j}(z_j)\ge t_a(h),
                     \qquad 1\le a\le d.                           \tag{1}
$$
Each real function on the left is arbitrary and can depend on position and product length. Each cutoff on the right is an arbitrary function on the exact histogram lattice. Use any Boolean rule varying with $h$. Then the positive-density palette conclusion still holds, with constants also allowed to depend on $d$. This covers strict inequalities and equality by sign changes and Boolean combinations. It allows interval width zero and coefficients on unrelated scales.

As there, prove that all points of a fixed finite map template $V$ hit the mask with probability bounded below. For a finite list of fixed map laws, each evaluation has the same letter marginal $\rho$ in a bucket, and the maps include every constant of positive marginal with positive probability. The statement includes the case of one point. Argue by contradiction on a subsequence of growing buckets, freezing the bounded ones to a common word of at least the original conditional mask density. All fixed positive costs on the eventual subsequence suffice. Use the minimum positive single-letter probability $\eta>0$ over the remaining fixed laws.

## 2. Conditioning on central counts

Remove any fixed finite list of raw positions (the indices may vary along the subsequence). In each remaining bucket subtract the $\rho$-mean of each function, then subtract, at each letter, its average over the remaining positions of that bucket. Both changes to the sum are deterministic given $h$ and the raw letters. For the new coefficients $u_j$ we have
$$
                 \sum_z \rho(z) u_j(z)=0,\qquad
                 \sum_{j\text{ in bucket}} u_j(z)=0.              \tag{2}
$$
The statements below hold for vectors of a fixed number of such functions, with $\sum_j\mathbb E_\rho \|u_j\|^2$ bounded. They also hold at all points of $V$ simultaneously using the coefficient of a **map** obtained by evaluating it at those points. Condition (2) holds on that alphabet too, with its fixed map law.

Call counts central when every count is within $C\sqrt N$ of its expectation for the corresponding bucket of length $N$, with $C$ fixed. The following convergence is uniform on every such range. The sum under prescribed central counts and the sum under independent sampling have a coupling with mean square difference $o(1)$. This applies to letter counts for a single point and map counts for the joint assertion.

Indeed, in one bucket first sample independent letters, then turn the list of counts into the prescribed one by matching excesses to deficits, changing exactly half the count $\ell^1$ distance in positions. Choose the actual positions exchangeably given the input counts, by permuting a fixed list of paired old and new letters with maximal agreement. The two words have the desired laws. Given the counts let $p$ be the changed fraction, and let $d_j(\xi)$ be the difference of the coefficients at position $j$ on a pair $\xi$. Then under the uniform empirical pair law, $\sum_j d_j(\xi)=0$ for every $\xi$. Subtract the individual empirical means, which sum to zero. Sampling the pairs without replacement gives
$$
       \mathbb E\Big\|\sum_j d_j(\xi_j)\Big\|^2
               =\frac{N}{N-1}\sum_j {\rm Var}_{\xi}(d_j(\xi))
               \le \frac{4N}{N-1}p\sum_j \max_z\|u_j(z)\|^2.       \tag{3}
$$
Here vector variance is the mean squared distance from the mean. For two distinct positions the cross term is minus their same-pair centered inner product divided by $N-1$, giving the identity. The maximum sum is bounded by the fixed lower atom bound and the energy assumption. The expected changed fraction is $O_C(N^{-1/2})$. Sum over the bounded number of buckets. A one-letter alphabet needs no change. Fixed raw letters leave central ranges central after a bounded adjustment of $C$.

## 3. Limits of independent sums

For a fixed-dimensional vector of centered letter functions with bounded total energy, pass to a subsequence. The joint independent-position sum at all points of $V$ has a limit consisting of a convergent series of independent centered finite-valued vectors plus an independent centered normal vector, possibly singular. Moreover
$$
       y\in\operatorname{supp}(\text{one evaluation limit})
        \quad\Longrightarrow\quad
       (y,\ldots,y)\in\operatorname{supp}(\text{joint limit}).       \tag{4}
$$
The assertion also holds after fixed translations common to all evaluations.

For details sort the positions in decreasing order of squared letter energy. Stabilize each fixed position type, its coefficients and the total covariance matrix by subsequences. The limiting coefficients are square summable, so their independent series converges in mean square. For the tail after position $K$, the largest vector norm is $O((K+1)^{-1/2})$ by the energy and lower atom bounds. Expanding each characteristic function to order two, the total third-order error at every fixed frequency is $O((K+1)^{-1/2})$. This gives the stated normal remainder with covariance the limit of the tail covariance matrices. It also shows convergence for scalar sums normalized to variance one, with variance one in the limit.

At each finite position the support contains every constant vector from that position's marginal support. For the normal remainder let $J$ repeat a vector once per evaluation and let $\Sigma,\Sigma_1$ be the joint and one-point covariances of this remainder. The positive constant branches give
$$
                          \Sigma\succeq c J\Sigma_1 J^*
$$
for fixed $c>0$, first on every tail before taking limits, by retaining those branches in the uncentered second moment of the already centered variables. Thus the range of $\Sigma$ contains the repeated marginal range. The support statement follows for every finite partial sum plus the normal vector by independence. For the infinite sum use that the discarded centered tails are small in probability at all points, independently of the retained variables. More explicitly, choose the tail so small that positive mass in a given marginal neighbourhood implies positive mass of the partial sum plus normal in a slightly larger neighbourhood. Apply its support property, and then add a small joint tail with positive probability. This proves (4).

For a **scalar** unit-variance sum the limiting law is atomless unless only finitely many limiting coefficients are nonzero and the normal remainder vanishes. A nonzero normal part suffices by convolution. For infinitely many nonconstant finite-valued summands, each contains a fair choice between two distinct ordered values with probability at least a fixed positive constant, by the finite lower atom bound. In the first $m$ such summands the number $r$ of these independent fair choices tends to infinity in probability. Condition on everything but those choices, including the independent remaining series. A fixed sum requires an antichain of subsets since every selected difference is positive. Its fair probability is at most $\binom{r}{\lfloor r/2\rfloor}/2^r$ by counting intersections with a uniformly random increasing maximal chain. This tends to zero. In the remaining atomic case the scalar sum differs in mean square by $o(1)$ from a nonconstant function of a fixed finite list of leading letters, namely their limiting sum. No atom of that function has mass greater than $1-\eta$, by conditioning on all but one nonconstant letter.

## 4. Resolving threshold ties

We give details because replacing a discontinuity by a continuity assumption would exclude arbitrary cutoff rules in (1). Work first with a single threshold. The analysis uses the marginal letter law. Fix a central range for the **original** histogram, losing at most $\delta/8$ outside it. Choose a fixed number $R$ of stages so that $d(1-\eta/2)^R<\delta/8$ (there is nothing to resolve for $d=0$).

Start with no raw positions. Given the current raw list, center as in (2) on the rest and shift the cutoff accordingly, using the original total histogram and the raw letters. If the remaining energy is zero, the test is determined. Otherwise divide both sides by the positive square root of the energy. These choices do not depend on the values at the raw positions, apart from the cutoff shift. Pass to subsequences for the scalar limit of §3. If this limit is atomless, keep the residual statistic and its cutoff, and stop processing this threshold.

If the limit has atoms, take the fixed finite list of leading letters from §3 and the finite-valued limiting sum $H$ on them. Choose $\alpha>0$ smaller than one third of the least separation of its distinct values. On branches where $H$ is farther than $\alpha$ from the current cutoff, declare the comparison with $H$ to be the answer. The probability of a wrong declaration is $o(1)$ by the mean square approximation. It is also $o(1)$ under any prescribed central letter counts by (3), or under central map counts at each point, as detailed below. Otherwise expose the entire leading list as additional raw positions and repeat for the original inequality on these unresolved branches. The new positions are taken into the raw list for all branches, including declared ones. Recenter and renormalize on the remainder. This is a deterministic schedule of index lists for that inequality.

For every fixed original central histogram and any values of the earlier raw positions, the next fixed list of letters has law within $o(1)$ of independent letter sampling, uniformly. This follows by sampling without replacement from the remaining counts. At most one value of $H$ is within $\alpha$ of the cutoff given the earlier data. Hence the conditional fraction of still unresolved branches at an atomic step is at most $1-\eta/2$ for large lengths. After $R$ such steps discard the unresolved branches. If an atomless comparison was reached, it is retained, not discarded. Do this for every threshold and take the union of the finite raw lists. The total discarded mass on central histograms is less than $\delta/8$.

For clarity, the following uniformity facts hold after taking this final union and fixing its values.

* The probability of error in any declared comparison still tends to zero under central counts of the remaining letters or of the remaining maps at any fixed evaluation. In the atomic case the centered remainder after the leading list has energy $o(1)$, so additional finitely many fixed terms have total size $o(1)$. Its coefficient sum over positions in each bucket is bounded in sup norm, by (2) before the deletion of the fixed positions. Recenter by subtracting the new bucket average. The sum of that average evaluated on central counts is $O_C(N^{-1/2})$ per bucket since the average has marginal mean zero and sup norm $O(1/N)$. Apply (3) to the recentered remainder. At an evaluation of central map counts the induced letter counts are central as well, since the template is fixed. The error estimate is uniform over the allowed histograms and cutoff distances.
* For every retained atomless statistic, fixing additional raw letters still leaves an atomless scalar limit after subsequences. Indeed its previous independent-sampling law is a mixture over this finite additional list with weights bounded below. An atom in a conditional limiting law would give an atom in the previous limit. Subtract the contributions of the fixed letters into the cutoff. Recenter the rest within buckets as in (2), again shifting the cutoff by the corresponding exact histogram term. The recentering changes the random statistic by $o(1)$ in mean square under independent sampling, by the same bounded sum of removed coefficients. The remaining vector, containing all retained comparisons, satisfies the energy bound of §2. Its joint limit has property (4), and each scalar marginal is atomless.

These arguments allow the raw lists of two different inequalities to overlap. No step requires the conditional law of the unexposed letters to be independent under prescribed histogram counts.

## 5. Selecting one common open test and counting

Take a fixed assignment of all raw letters and a fixed vector of truth values of the $d$ tests giving a positive lower bound for successful, central, undiscarded words on a subsequence. The declarations can be required to agree with those truth values, losing only $o(1)$. Fix also which tests were declared and which are still tested by atomless statistics, among finitely many choices. Keep only the remaining histograms compatible with that branch, with the declarations, and with the Boolean mask rule on the chosen truth vector. All these conditions are now deterministic functions of the remaining histogram. For a positive total marginal mass of these central histograms the conditional probability of the indicated atomless inequalities is bounded below by some $\beta>0$, by averaging. This uses the law of the remaining letters after the fixed raw assignment.

Let $\nu$ be the limiting law of the vector of the indicated residual statistics at a single point. By §§2–4 convergence under prescribed central letter counts is uniform for all axis-parallel orthants including their varying cutoffs. One can first use a finite grid with small marginal mass between successive endpoints and small tails, then bracket the events by grid orthants. Atomless marginals guarantee this even when the joint law is singular. Therefore for each of the selected histograms the corresponding orthant has $\nu$-mass at least $\beta/2$ for large lengths. Using a still finer fixed grid and dropping boundary strips and tails, one of finitely many bounded open boxes of positive $\nu$-mass is wholly inside the prescribed inequalities with the chosen truth values. Keep a positive mass of histograms using the same box. If there are no such statistics the open test is vacuous.

These histograms have positive counting density in the central product box by the multinomial bound of exact histograms §3. Force the raw assignment by constant maps, at fixed positive cost. Apply exact histograms §§2–3 to the remaining buckets, selecting **central map counts** for which every evaluation has one of the retained histograms. Their total probability is bounded below and the central constant may have enlarged by a fixed factor. Given any such counts, the remaining vector at all points has the same weak limit as for independent map sampling by (3). By (4), the open box at all points simultaneously has strictly positive limiting lower probability, uniformly over these counts. On this event the retained tests are satisfied. Errors in the declarations have probability $o(1)$ uniformly, so all points hit the mask with probability bounded below. This contradicts the contrary sequence and proves §1.

## 6. Consequences and limits

For products of bounded Latin factors, the exact cell mask palette result and both vertex-mask gap results in [exact histograms §§4–5](exact-histograms.md) extend to (1). In the latter results each vertex bit may use this rule on the vertex letters of its own axis. For the palette application these letters are projections of cells, so their histograms are determined by the cell histograms and the left sides in (1) lift letter by letter. A fixed family of finite-order cell phases is still allowed, by bounded bucket refinement. In the one-orientation version the vertex bits use the transverse axes only. In the nine-function version they may use all three axes. The margin can depend on the fixed mask parameters and lower density. In particular arbitrary weighted majority conditions with ties decided by count data are admissible without any regularity hypothesis on the weights.

This does not treat arbitrary positive-density ordered-word sets. Nor can one encode an arbitrary word as a single real weighted sum and then use an arbitrary subset of its values in (1). The number of comparisons is bounded and the cutoffs may depend on exact counts only.

